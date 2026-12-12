-- OMR تحديث 2026-12-06 (يُطبَّق بعد omr-2026-12-05.sql). إضافي: جدول جديد، ولا تغيير في الجداول القائمة.
-- نسخة ورقة الأسئلة (نسخة الطالب ومفتاح الإجابة لكل نموذج) تُحفظ مع الاختبار عند «حفظ للتصحيح الآلي»،
-- فتُطبع أو تُحمَّل لاحقًا من صفحة الاختبار حتى لو أُغلقت صفحة الإنشاء. جدول مستقل حتى لا تُحمَّل النسخة مع كل مسح.

create table if not exists public.omr_exam_papers (
  exam_id bigint primary key references public.omr_exams(id) on delete cascade,
  paper jsonb not null check (jsonb_typeof(paper) = 'object'),
  created_at timestamptz not null default now()
);
alter table public.omr_exam_papers enable row level security;
revoke all on public.omr_exam_papers from anon, authenticated;

-- p = {title, mcqMark, essayMax, sections:[text], header:{}, seed, models:[{label, items:[{q: questionId, order:[رقم البديل الأصلي لكل موضع]}]}],
--      paper: نسخة ورقة الأسئلة كما أُنشئت (اختيارية، تُحفظ كما هي لإعادة طباعتها)}
create or replace function public.omr_save_exam(p jsonb, p_course bigint default null) returns bigint
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course()); v_id bigint; v_models jsonb := coalesce(p->'models', '[]');
  v_n int; v_m int; mi int; it jsonb; v_pos int; v_q public.questions; v_ans int; v_order smallint[]; v_nopt int; v_set bigint[]; v_first bigint[];
  v_secs text[]; v_mark numeric := coalesce(nullif(p->>'mcqMark', '')::numeric, 1);
begin
  perform public._require_comm_staff();
  perform public._require_course(v_course);
  if length(trim(coalesce(p->>'title', ''))) < 2 then raise exception 'اكتب عنوانًا للاختبار'; end if;
  v_m := jsonb_array_length(v_models);
  if v_m < 1 or v_m > 4 then raise exception 'عدد النماذج من 1 إلى 4'; end if;
  v_n := jsonb_array_length(coalesce(v_models->0->'items', '[]'));
  if v_n < 1 then raise exception 'لا توجد أسئلة اختيار من متعدد في الاختبار'; end if;
  if v_n > 100 then raise exception 'الحد الأقصى 100 سؤال اختيار في ورقة الإجابة'; end if;
  if v_mark <= 0 or v_mark > 100 then raise exception 'درجة السؤال غير صالحة'; end if;
  select array_agg(distinct trim(x)) into v_secs from jsonb_array_elements_text(coalesce(p->'sections', '[]')) x where trim(x) <> '';

  insert into omr_exams (course_id, title, n_items, mcq_mark, essay_max, sections, header, seed, created_by)
  values (v_course, trim(p->>'title'), v_n, v_mark, greatest(coalesce(nullif(p->>'essayMax', '')::numeric, 0), 0), v_secs,
          coalesce(p->'header', '{}'), nullif(p->>'seed', '')::bigint, auth.uid())
  returning id into v_id;
  if jsonb_typeof(p->'paper') = 'object' then
    if octet_length((p->'paper')::text) > 3000000 then raise exception 'نسخة ورقة الأسئلة كبيرة جدًا للحفظ'; end if;
    insert into omr_exam_papers (exam_id, paper) values (v_id, p->'paper');
  end if;

  for mi in 1 .. v_m loop
    if jsonb_array_length(coalesce(v_models->(mi - 1)->'items', '[]')) <> v_n then raise exception 'النماذج يجب أن تتساوى في عدد الأسئلة'; end if;
    insert into omr_exam_models (exam_id, model_index, label)
    values (v_id, mi, coalesce(nullif(trim(v_models->(mi - 1)->>'label'), ''), (array['أ', 'ب', 'ج', 'د'])[mi]));
    v_set := '{}';
    v_pos := 0;
    for it in select * from jsonb_array_elements(v_models->(mi - 1)->'items') loop
      v_pos := v_pos + 1;
      select * into v_q from questions where id = (it->>'q')::bigint;
      if not found then raise exception 'سؤال غير موجود في البند %', v_pos; end if;
      if v_q.type <> 'mcq' then raise exception 'البند % ليس سؤال اختيار من متعدد', v_pos; end if;
      if v_q.excluded then raise exception 'البند % سؤال مستبعد من البنك', v_pos; end if;
      if public._course_of_question(v_q.id) <> v_course then raise exception 'البند % ليس من هذا المقرر', v_pos; end if;
      select correct_index into v_ans from question_answers where question_id = v_q.id;
      if v_ans is null then raise exception 'البند % بلا إجابة صحيحة في البنك', v_pos; end if;
      v_nopt := jsonb_array_length(v_q.options);
      if v_nopt < 2 or v_nopt > 5 then raise exception 'عدد بدائل البند % غير مدعوم', v_pos; end if;
      select array_agg(x::smallint order by o) into v_order from jsonb_array_elements_text(it->'order') with ordinality t(x, o);
      if v_order is null then v_order := (select array_agg(g::smallint order by g) from generate_series(0, v_nopt - 1) g); end if;
      if cardinality(v_order) <> v_nopt or (select array_agg(x order by x) from unnest(v_order) x) <> (select array_agg(g::smallint order by g) from generate_series(0, v_nopt - 1) g) then
        raise exception 'ترتيب بدائل البند % غير صالح', v_pos;
      end if;
      if v_q.id = any(v_set) then raise exception 'السؤال مكرر في النموذج (البند %)', v_pos; end if;
      v_set := v_set || v_q.id;
      insert into omr_model_items (exam_id, model_index, position, question_id, option_order, n_options, correct_original, correct_position)
      values (v_id, mi, v_pos, v_q.id, v_order, v_nopt, v_ans, array_position(v_order, v_ans::smallint));
    end loop;
    if mi = 1 then v_first := (select array_agg(x order by x) from unnest(v_set) x);
    elsif (select array_agg(x order by x) from unnest(v_set) x) <> v_first then raise exception 'النماذج يجب أن تحتوي الأسئلة نفسها'; end if;
  end loop;
  perform public._log('omr_exam', v_id, 'create', null, jsonb_build_object('title', trim(p->>'title'), 'items', v_n, 'models', v_m), null);
  return v_id;
end $$;

-- قراءة نسخة ورقة الأسئلة: لمن يملك الاختبار (أو المدير) فقط؛ null للاختبارات المحفوظة قبل هذا التحديث
create or replace function public.omr_get_paper(p_exam bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam);
begin
  return (select paper from omr_exam_papers where exam_id = e.id);
end $$;

revoke all on function public.omr_get_paper(bigint) from public, anon;
grant execute on function public.omr_get_paper(bigint) to authenticated;
