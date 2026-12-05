-- OMR تحديث 2026-12-08 (يُطبَّق بعد omr-2026-12-07.sql). لا تغيير في الجداول.
-- • التظليل المزدوج لا يُحيل الورقة للمراجعة: يُحسب خطأً وتُعتمد الدرجة مباشرة، ويظهر ملاحظةً في النتائج.
-- • صورة الورقة تُحفظ مع الدرجة المعتمدة (آليًا أو بعد المراجعة) ليفتحها المعلم من النتائج.
-- • المعلم يستطيع إحالة ورقة معتمدة إلى المراجعة (لتعديل قراءتها) فتستبدل درجتها عند الاعتماد.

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
  -- التظليل المزدوج يُحسب خطأً ويُعتمد مباشرة (يظهر ملاحظةً في النتائج)؛ الملتبس وحده يُحال للمراجعة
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
  -- صورة الورقة تُحفظ للمحالة وللمعتمدة (ليفتحها المعلم من النتائج متى شاء)، ولا تُحفظ للمكررة
  if v_status not in ('needs_review', 'auto_accepted') or length(coalesce(v_crop, '')) > 400000 or coalesce(v_crop, '') !~ '^data:image/(jpeg|webp|png);base64,' then v_crop := null; end if;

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

create or replace function public.omr_resolve_scan(p_scan uuid, p_action text, p jsonb default '{}') returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.omr_scans; e public.omr_exams; r public.omr_results; old public.omr_results; v_student uuid; v_model smallint; v_answers smallint[];
  v_note text := nullif(trim(coalesce(p->>'note', '')), '');
begin
  select * into s from omr_scans where id = p_scan for update;
  if not found then raise exception 'المسح غير موجود' using errcode = 'P0002'; end if;
  e := public._omr_exam(s.exam_id);
  if s.status <> 'needs_review' then raise exception 'تم البت في هذه الورقة من قبل'; end if;
  if p_action = 'reject' then
    -- ورقة معتمدة أحالها المعلم ثم أبقى درجتها: تعود كما كانت (بصورتها وربطها بدرجتها)
    select * into old from omr_results where scan_id = p_scan and status = 'final';
    if 'teacher' = any(s.reasons) and old.id is not null then
      update omr_scans set status = case when old.method = 'auto' then 'auto_accepted' else 'approved' end, result_id = old.id,
        reasons = array_remove(s.reasons, 'teacher'), resolved_by = auth.uid(), resolved_at = now(), resolve_note = v_note where id = p_scan;
      return jsonb_build_object('status', 'kept', 'resultId', old.id);
    end if;
    update omr_scans set status = 'rejected', crop = null, resolved_by = auth.uid(), resolved_at = now(), resolve_note = v_note where id = p_scan;
    perform public._log('omr_scan', e.id, 'reject', jsonb_build_object('scan', p_scan, 'reasons', to_jsonb(s.reasons)), null, v_note);
    return jsonb_build_object('status', 'rejected');
  end if;
  if p_action <> 'approve' then raise exception 'إجراء غير معروف'; end if;
  if e.status <> 'open' then raise exception 'الاختبار مغلق'; end if;
  v_student := coalesce(nullif(p->>'student', '')::uuid, s.student_id);
  v_model := coalesce(nullif(p->>'model', '')::smallint, s.model_index);
  if v_student is null or not public._omr_in_roster(e, v_student) then raise exception 'حدد طالبًا من قائمة هذا الاختبار'; end if;
  if v_model is null or not exists (select 1 from omr_exam_models where exam_id = e.id and model_index = v_model) then raise exception 'حدد نموذج الاختبار'; end if;
  if p ? 'answers' then
    select array_agg(x::smallint order by o) into v_answers from jsonb_array_elements_text(p->'answers') with ordinality t(x, o);
  else v_answers := s.answers; end if;
  if coalesce(cardinality(v_answers), 0) <> e.n_items then raise exception 'عدد الإجابات لا يطابق عدد الأسئلة'; end if;
  if exists (select 1 from omr_model_items i where i.exam_id = e.id and i.model_index = v_model and (v_answers[i.position] < -1 or v_answers[i.position] > i.n_options)) then
    raise exception 'حدد إجابة أو «فارغ» أو «مزدوج» لكل سؤال قبل الاعتماد';
  end if;
  select * into old from omr_results where exam_id = e.id and student_id = v_student and status = 'final' for update;
  if found then
    if not coalesce((p->>'replace')::boolean, false) then raise exception 'للطالب درجة معتمدة في هذا الاختبار؛ اختر استبدالها صراحةً'; end if;
    update omr_results set status = 'void', voided_by = auth.uid(), voided_at = now(), void_reason = coalesce(v_note, 'استُبدلت بعد المراجعة') where id = old.id;
  end if;
  r := public._omr_make_result(e, v_student, v_model, v_answers, p_scan, 'manual');
  update omr_scans set status = 'approved', student_id = v_student, model_index = v_model, result_id = r.id,
    resolved_by = auth.uid(), resolved_at = now(), resolve_note = v_note where id = p_scan;
  perform public._log('omr_result', r.id, 'approve', case when old.id is not null then jsonb_build_object('replaced', old.id, 'score', old.score) end,
    jsonb_build_object('scan', p_scan, 'student', v_student, 'model', v_model, 'score', r.score, 'readAnswers', to_jsonb(s.answers), 'answers', to_jsonb(v_answers)), v_note);
  return jsonb_build_object('status', 'approved', 'resultId', r.id, 'score', r.score, 'max', r.max_score);
end $$;

create or replace function public.omr_results(p_exam bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam);
begin
  return jsonb_build_object(
    'exam', jsonb_build_object('id', e.id, 'title', e.title, 'items', e.n_items, 'mcqMark', e.mcq_mark, 'essayMax', e.essay_max, 'status', e.status),
    'models', (select coalesce(jsonb_agg(jsonb_build_object('index', model_index, 'label', label) order by model_index), '[]') from omr_exam_models where exam_id = e.id),
    'questions', (select coalesce(jsonb_agg(jsonb_build_object('id', q.id, 'stem', q.stem, 'options', q.options,
        'correct', (select i.correct_original from omr_model_items i where i.exam_id = e.id and i.question_id = q.id limit 1),
        'positions', (select jsonb_object_agg(i.model_index, i.position) from omr_model_items i where i.exam_id = e.id and i.question_id = q.id),
        'objective', (select o.code from objectives o where o.id = q.objective_id))
        order by (select i.position from omr_model_items i where i.exam_id = e.id and i.model_index = 1 and i.question_id = q.id)), '[]')
      from questions q where q.id in (select question_id from omr_model_items where exam_id = e.id and model_index = 1)),
    'results', (select coalesce(jsonb_agg(jsonb_build_object('id', r.id, 'student', r.student_id,
        'name', coalesce(nullif(trim(p.display_name), ''), split_part(u.email, '@', 1)), 'section', p.section, 'username', split_part(u.email, '@', 1), 'code', public._omr_code_of(split_part(u.email, '@', 1)),
        'model', r.model_index, 'score', r.score, 'max', r.max_score, 'nCorrect', r.n_correct, 'essay', r.essay_score,
        'method', r.method, 'createdAt', r.created_at, 'answers', to_jsonb(r.answers),
        'image', exists (select 1 from omr_scans s where s.id = r.scan_id and s.crop is not null),
        'items', (select jsonb_agg(jsonb_build_array(ri.question_id, ri.chosen_original, ri.correct) order by ri.position) from omr_result_items ri where ri.result_id = r.id))
        order by p.section nulls last, p.display_name), '[]')
      from omr_results r join profiles p on p.user_id = r.student_id join auth.users u on u.id = r.student_id
      where r.exam_id = e.id and r.status = 'final' and public._visible_student(r.student_id)),
    'missing', (select coalesce(jsonb_agg(x->>'name'), '[]') from jsonb_array_elements(public._omr_roster_json(e)) x where x->'result' = 'null'::jsonb));
end $$;

-- ورقة الطالب كما صُوّرت وقُرئت (للدرجة المعتمدة)
create or replace function public.omr_result_sheet(p_result bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare r public.omr_results; e public.omr_exams; s public.omr_scans;
begin
  select * into r from omr_results where id = p_result;
  if not found then raise exception 'الدرجة غير موجودة' using errcode = 'P0002'; end if;
  e := public._omr_exam(r.exam_id);
  select * into s from omr_scans where id = r.scan_id;
  return jsonb_build_object('id', r.id, 'status', r.status, 'answers', to_jsonb(r.answers), 'model', r.model_index, 'score', r.score, 'max', r.max_score,
    'method', r.method, 'scan', s.id, 'crop', s.crop, 'read', to_jsonb(s.answers), 'scannedAt', s.scanned_at,
    'reviewing', exists (select 1 from omr_scans x where x.exam_id = e.id and x.student_id = r.student_id and x.status = 'needs_review'));
end $$;

-- إحالة ورقة معتمدة إلى المراجعة: تبقى الدرجة الحالية حتى يُعتمد بديلها (استبدال) أو تُرفض الإحالة
create or replace function public.omr_reopen_result(p_result bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare r public.omr_results; e public.omr_exams; s public.omr_scans;
begin
  select * into r from omr_results where id = p_result;
  if not found or r.status <> 'final' then raise exception 'الدرجة غير موجودة أو ملغاة' using errcode = 'P0002'; end if;
  e := public._omr_exam(r.exam_id);
  if e.status <> 'open' then raise exception 'الاختبار مغلق؛ أعد فتحه للمراجعة'; end if;
  select * into s from omr_scans where id = r.scan_id for update;
  if not found then raise exception 'لا توجد ورقة ممسوحة لهذه الدرجة'; end if;
  if exists (select 1 from omr_scans where exam_id = e.id and student_id = r.student_id and status = 'needs_review') then raise exception 'ورقة هذا الطالب في المراجعة بالفعل'; end if;
  update omr_scans set status = 'needs_review', result_id = null, resolved_by = null, resolved_at = null,
    reasons = array_append(array_remove(reasons, 'teacher'), 'teacher') where id = s.id;
  perform public._log('omr_scan', e.id, 'reopen', jsonb_build_object('scan', s.id, 'result', r.id, 'score', r.score), null, null);
end $$;

revoke all on function public.omr_result_sheet(bigint), public.omr_reopen_result(bigint) from public, anon;
grant execute on function public.omr_result_sheet(bigint), public.omr_reopen_result(bigint) to authenticated;
