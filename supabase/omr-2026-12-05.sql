-- OMR تحديث 2026-12-05 (يُطبَّق بعد omr-2026-12-04.sql). إضافي: لا جداول ولا أعمدة جديدة.
-- 1) ورقة جديدة لطالب له درجة معتمدة: لا يُربط المسح بالدرجة السابقة (كان result_id يشير إليها)،
--    وتُعاد الدرجتان (المعتمدة والجديدة) ليختار المعلم فورًا: استبدال أو احتفاظ.
-- 2) قائمة المراجعة تُعيد درجة القراءة الجديدة بجانب الدرجة المعتمدة.
-- 3) سحب تنفيذ _omr_code_of عن العموم توحيدًا مع بقية الدوال الداخلية.
-- التوقيعات العامة لم تتغير، فتبقى الصلاحيات الممنوحة عليها كما هي.

-- مقارنة الدرجتين لورقة طالب له درجة معتمدة: الدرجة المعتمدة، ودرجة القراءة الجديدة، وهل يمكن الاستبدال مباشرة
-- (القراءة نظيفة: السبب الوحيد للإحالة أن للطالب درجة سابقة). الأسئلة المزدوجة أو الملتبسة لا تُحسب صحيحة.
create or replace function public._omr_compare(e public.omr_exams, old public.omr_results, p_status text, p_reasons text[],
  p_student uuid, p_model smallint, p_answers smallint[])
returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if p_status <> 'needs_review' or old.id is null then return '{}'; end if;
  return jsonb_build_object(
    'existing', jsonb_build_object('id', old.id, 'score', old.score, 'model', old.model_index),
    'newScore', (select x.score from public._omr_score(e, p_model, p_answers) x where p_model is not null),
    'replaceable', p_reasons = array['already_graded'] and p_student is not null and p_model is not null);
end $$;

create or replace function public.omr_submit_scan(p jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_id uuid := (p->>'id')::uuid; e public.omr_exams; s public.omr_scans; sh public.omr_sheets; r public.omr_results; old public.omr_results;
  v_student uuid; v_model smallint; v_marked smallint := nullif(p->>'modelMarked', '')::smallint; v_code text := nullif(trim(coalesce(p->>'code', '')), '');
  v_answers smallint[]; v_reasons text[] := '{}'; v_status text; v_crop text := p->>'crop'; v_name text; sc record;
  allowed constant text[] := array['quality', 'blur', 'glare', 'dark', 'perspective', 'qr_mismatch', 'template', 'id_unreadable', 'model_unreadable'];
begin
  if v_id is null then raise exception 'معرّف المسح مفقود'; end if;
  e := public._omr_exam((p->>'exam')::bigint);
  -- إعادة إرسال المسح نفسه (بعد انقطاع الإنترنت مثلًا): النتيجة المحفوظة كما هي
  select * into s from omr_scans where id = v_id;
  if found then
    if s.exam_id <> e.id then raise exception 'معرّف المسح مستخدم'; end if;
    if s.status = 'needs_review' then select * into old from omr_results where exam_id = e.id and student_id = s.student_id and status = 'final'; end if;
    return jsonb_build_object('id', s.id, 'status', s.status, 'reasons', to_jsonb(s.reasons), 'resultId', s.result_id, 'replayed', true,
      'student', s.student_id, 'model', s.model_index,
      'score', (select score from omr_results where id = s.result_id), 'max', e.n_items * e.mcq_mark)
      || public._omr_compare(e, old, s.status, s.reasons, s.student_id, s.model_index, s.answers);
  end if;
  if e.status <> 'open' then raise exception 'الاختبار مغلق؛ أعد فتحه لمواصلة المسح'; end if;

  select array_agg(x::smallint order by o) into v_answers from jsonb_array_elements_text(coalesce(p->'answers', '[]')) with ordinality t(x, o);
  if coalesce(cardinality(v_answers), 0) <> e.n_items then raise exception 'عدد الإجابات المقروءة لا يطابق عدد أسئلة الاختبار'; end if;
  select coalesce(array_agg(distinct x), '{}') into v_reasons from jsonb_array_elements_text(coalesce(p->'reasons', '[]')) x where x = any(allowed);

  -- الهوية والنموذج
  if nullif(p->>'sheet', '') is not null then
    select * into sh from omr_sheets where token = p->>'sheet' and exam_id = e.id;
    if not found then v_reasons := array_append(v_reasons, 'unknown_sheet');
    elsif sh.status <> 'issued' then v_reasons := array_append(v_reasons, 'void_sheet');
    else
      v_student := sh.student_id; v_model := sh.model_index;
      if v_marked is not null and v_marked <> sh.model_index then v_reasons := array_append(v_reasons, 'model_mismatch'); end if;
    end if;
  elsif v_code is not null then
    if v_code !~ '^[1-9][0-9]{4}$' then v_reasons := array_append(v_reasons, 'bad_code');
    else
      v_student := public._omr_student_by_code(v_code);
      if v_student is null then v_reasons := array_append(v_reasons, 'unknown_student'); end if;
    end if;
    v_model := coalesce(nullif(p->>'model', '')::smallint, v_marked);
  else
    v_reasons := array_append(v_reasons, 'no_identity');
    v_model := coalesce(nullif(p->>'model', '')::smallint, v_marked);
  end if;
  if v_student is not null and not public._omr_in_roster(e, v_student) then v_reasons := array_append(v_reasons, 'not_in_roster'); v_student := null; end if;
  if v_model is null or not exists (select 1 from omr_exam_models where exam_id = e.id and model_index = v_model) then
    v_reasons := array_append(v_reasons, 'unknown_model'); v_model := null;
  end if;

  -- الإجابات: مزدوج، ملتبس، أو تظليل في موضع غير مطبوع
  if -1 = any(v_answers) then v_reasons := array_append(v_reasons, 'double'); end if;
  if -2 = any(v_answers) then v_reasons := array_append(v_reasons, 'ambiguous'); end if;
  if exists (select 1 from unnest(v_answers) x where x < -2 or x > 5) then raise exception 'قراءة غير صالحة'; end if;
  if v_model is not null and exists (select 1 from omr_model_items i where i.exam_id = e.id and i.model_index = v_model and v_answers[i.position] > i.n_options) then
    v_reasons := array_append(v_reasons, 'outside_options');
  end if;

  -- ورقة مُصححة سابقًا لهذا الطالب
  if v_student is not null then
    select * into old from omr_results where exam_id = e.id and student_id = v_student and status = 'final';
    if found then
      if cardinality(v_reasons) = 0 and old.model_index = v_model and old.answers = v_answers then
        v_status := 'duplicate';
      else v_reasons := array_append(v_reasons, 'already_graded'); end if;
    end if;
  end if;

  if v_status is null then v_status := case when cardinality(v_reasons) = 0 then 'auto_accepted' else 'needs_review' end; end if;
  if v_status = 'auto_accepted' then
    begin
      r := public._omr_make_result(e, v_student, v_model, v_answers, v_id, 'auto');
    exception when unique_violation then
      -- مسح متزامن لورقة الطالب نفسه من جهاز آخر
      v_status := 'needs_review'; v_reasons := array_append(v_reasons, 'already_graded'); r := null;
      select * into old from omr_results where exam_id = e.id and student_id = v_student and status = 'final';
    end;
  end if;
  if v_status <> 'needs_review' or length(coalesce(v_crop, '')) > 400000 or coalesce(v_crop, '') !~ '^data:image/(jpeg|webp|png);base64,' then v_crop := null; end if;

  insert into omr_scans (id, exam_id, sheet_id, student_id, model_index, code, answers, reading, status, reasons, crop, result_id, scanned_by, scanned_at)
  values (v_id, e.id, sh.id, v_student, v_model, v_code, v_answers, coalesce(p->'reading', '{}'), v_status, v_reasons, v_crop,
          -- المحالة للمراجعة لا تُربط بأي درجة حتى يُبت فيها (لا بالدرجة السابقة)
          case when v_status = 'duplicate' then old.id when v_status = 'auto_accepted' then r.id end,
          auth.uid(), coalesce(nullif(p->>'scannedAt', '')::timestamptz, now()));
  select coalesce(nullif(trim(display_name), ''), '') into v_name from profiles where user_id = v_student;
  if v_status = 'duplicate' then r := old; end if;
  return jsonb_build_object('id', v_id, 'status', v_status, 'reasons', to_jsonb(v_reasons), 'student', v_student, 'name', v_name,
    'model', v_model, 'resultId', r.id, 'score', r.score, 'nCorrect', r.n_correct, 'max', e.n_items * e.mcq_mark)
    || public._omr_compare(e, old, v_status, v_reasons, v_student, v_model, v_answers);
end $$;

create or replace function public.omr_review_list(p_exam bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam);
begin
  return (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'reasons', to_jsonb(s.reasons), 'answers', to_jsonb(s.answers),
      'student', s.student_id, 'name', (select display_name from profiles where user_id = s.student_id), 'code', s.code,
      'model', s.model_index, 'reading', s.reading, 'crop', s.crop, 'scannedAt', s.scanned_at,
      'existing', (select jsonb_build_object('id', r.id, 'score', r.score, 'answers', to_jsonb(r.answers), 'model', r.model_index)
                   from omr_results r where r.exam_id = e.id and r.student_id = s.student_id and r.status = 'final'),
      'newScore', (select x.score from public._omr_score(e, s.model_index, s.answers) x where s.model_index is not null))
      order by s.received_at), '[]')
    from omr_scans s where s.exam_id = e.id and s.status = 'needs_review');
end $$;

revoke all on function public._omr_compare(public.omr_exams, public.omr_results, text, text[], uuid, smallint, smallint[]) from public, anon, authenticated;
revoke all on function public._omr_code_of(text) from public, anon, authenticated;

-- تصحيح الربط في المسوح المحالة أو المرفوضة سابقًا بسبب درجة سابقة (كانت تشير إلى الدرجة القديمة)
update public.omr_scans set result_id = null
 where status in ('needs_review', 'rejected') and 'already_graded' = any(reasons) and result_id is not null;
