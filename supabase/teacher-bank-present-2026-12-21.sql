-- =====================================================================
-- 2026-12-21: المرحلة الثانية من أدوات حصص التحصيلي
--   1) teacher_bank_present: أسئلة التجميعات المعتمدة لوحدة أو مفهوم بإجاباتها وتفسيراتها، للعرض في الحصة.
--      لمعلم التحصيلي والمراجع ومالك المشروع فقط (الطالب مرفوض). مع كل سؤال عدد من أجاب عنه من طلاب المعلم ومن أخطأ.
--      بلا معامِلات الوحدة والمفهوم تعيد قائمة الوحدات بعدد أسئلتها.
--   2) teacher_foundation_class: يضيف معرّف الطالب (لإرسال رسالة لمن يحتاج مراجعة عبر staff_send_comm الموجودة).
-- لا جداول جديدة ولا تغيير في البيانات. آمن للتكرار.
-- =====================================================================
create or replace function public.teacher_bank_present(p_subject smallint, p_unit int default null, p_concept text default null,
  p_order text default 'book', p_limit int default 30) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_course bigint := (select id from courses where kind = 'tahsili' order by id limit 1);
  v_lim int := least(greatest(coalesce(p_limit, 30), 1), 60);
begin
  if v_who = 'student' then raise exception 'للمعلم والمراجع ومالك المشروع' using errcode = '42501'; end if;
  if p_order not in ('book', 'weak', 'year') then raise exception 'ترتيب غير صالح'; end if;
  -- قائمة الوحدات: رقمها وعنوانها وعدد أسئلتها المعتمدة
  if p_unit is null and p_concept is null then
    return jsonb_build_object('units', (select coalesce(jsonb_agg(jsonb_build_object('number', l.number, 'title', l.title, 'questions', (
        select count(*) from objectives o join questions q on q.objective_id = o.id
         where o.lesson_id = l.id and q.type = 'mcq' and q.status = 'approved' and not q.excluded)) order by l.number), '[]')
      from lessons l where l.chapter_id = 500 + p_subject));
  end if;
  if p_concept is not null and not exists (select 1 from foundation_concepts where id = p_concept and subject = p_subject) then
    raise exception 'المفهوم ليس من هذه المادة';
  end if;
  return (with st as materialized (
      select e.user_id from course_enrollments e join profiles p on p.user_id = e.user_id
       where e.course_id = v_course and p.role = 'student' and public._visible_student(e.user_id)),
    qs as (
      select q.id, q.exam_year, q.objective_id, q.number, q as qrow from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
       where l.chapter_id = 500 + p_subject and q.type = 'mcq' and q.status = 'approved' and not q.excluded
         and (p_unit is null or l.number = p_unit)
         and (p_concept is null or exists (select 1 from question_concepts qc where qc.question_id = q.id and qc.concept_id = p_concept))),
    -- أداء طلاب المعلم: أول إجابة لكل طالب في كل سؤال (التدريب وأسئلة التأسيس)
    firsts as (
      select distinct on (x.user_id, x.question_id) x.user_id, x.question_id, x.correct from (
        select s.user_id, a.question_id, a.correct, a.answered_at from practice_answers a join practice_sessions s on s.id = a.session_id
         where s.user_id in (select user_id from st) and a.question_id in (select id from qs)
        union all
        select f.user_id, f.question_id, f.correct, f.answered_at from foundation_answers f
         where f.user_id in (select user_id from st) and f.question_id in (select id from qs)) x
      order by x.user_id, x.question_id, x.answered_at),
    agg as (select question_id, count(*)::int n, count(*) filter (where not correct)::int wrong from firsts group by 1),
    pick as (
      select qs.id, qs.exam_year, qs.objective_id, qs.number, qs.qrow, coalesce(agg.n, 0) cn, coalesce(agg.wrong, 0) cw from qs left join agg on agg.question_id = qs.id
      order by case when p_order = 'weak' then coalesce(agg.wrong, 0) end desc nulls last,
               case when p_order = 'weak' and coalesce(agg.n, 0) > 0 then agg.wrong::numeric / agg.n end desc nulls last,
               case when p_order = 'year' then qs.exam_year end desc nulls last,
               qs.objective_id, qs.number, qs.id
      limit v_lim)
    select jsonb_build_object('students', (select count(*) from st), 'total', (select count(*) from qs),
      'unit', (select jsonb_build_object('number', l.number, 'title', l.title) from lessons l where l.chapter_id = 500 + p_subject and l.number = p_unit),
      'concept', (select jsonb_build_object('id', c.id, 'title', c.title) from foundation_concepts c where c.id = p_concept),
      'questions', coalesce((select jsonb_agg(public._student_q(pick.qrow)
        || jsonb_build_object('correctIndex', a.correct_index, 'explanation', a.explanation, 'distractorNotes', coalesce(a.distractor_notes, '[]'),
             'classAnswered', pick.cn, 'classWrong', pick.cw)
        order by case when p_order = 'weak' then pick.cw end desc nulls last,
                 case when p_order = 'weak' and pick.cn > 0 then pick.cw::numeric / pick.cn end desc nulls last,
                 case when p_order = 'year' then pick.exam_year end desc nulls last, pick.objective_id, pick.number, pick.id)
        from pick left join question_answers a on a.question_id = pick.id), '[]')));
end $$;
revoke execute on function public.teacher_bank_present(smallint, int, text, text, int) from anon, public;
grant execute on function public.teacher_bank_present(smallint, int, text, text, int) to authenticated;

create or replace function public.teacher_foundation_class(p_subject smallint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := (select id from courses where kind = 'tahsili' order by id limit 1);
begin
  perform public._require_member();
  perform public._require_course(v_course);
  if public.my_role() not in ('admin', 'viewer', 'reviewer') then raise exception 'للمعلم والمراجع ومالك المشروع' using errcode = '42501'; end if;
  return (with st as materialized (
      select e.user_id, split_part(coalesce(u.email, p.email), '@', 1) username, p.display_name, nullif(trim(p.section), '') section
        from course_enrollments e join profiles p on p.user_id = e.user_id left join auth.users u on u.id = e.user_id
       where e.course_id = v_course and p.role = 'student' and public._visible_student(e.user_id)),
    m as materialized (select st.user_id, x.concept_id, x.state from st cross join lateral public._foundation_mastery(st.user_id, p_subject) x where x.state <> 'new'),
    d as (select fp.user_id, fp.concept_id from foundation_progress fp join st on st.user_id = fp.user_id
            join foundation_concepts c on c.id = fp.concept_id where c.subject = p_subject and fp.completed_at is not null)
    select jsonb_build_object('students', coalesce(jsonb_agg(jsonb_build_object(
        'id', st.user_id, 'username', st.username, 'name', st.display_name, 'section', st.section,
        'states', coalesce((select jsonb_object_agg(m.concept_id, m.state) from m where m.user_id = st.user_id), '{}'),
        'done', coalesce((select jsonb_agg(d.concept_id order by d.concept_id) from d where d.user_id = st.user_id), '[]'))
      order by st.section nulls last, st.display_name, st.username), '[]'))
    from st);
end $$;
revoke execute on function public.teacher_foundation_class(smallint) from anon, public;
grant execute on function public.teacher_foundation_class(smallint) to authenticated;
