-- =====================================================================
-- 2026-12-21: «التأسيس» لمعلم التحصيلي (المرحلة الأولى من أدوات حصص التحصيلي)
--   1) _foundation_who: المراجع ومالك المشروع «staff» (كل الدروس ومنها المسودات)، والمعلم المسند له التحصيلي «teacher»
--      (الدروس المعتمدة فقط، بإجاباتها وتفسيراتها ليشرح بها، ولا تُحفظ له إجابات ولا تقدم).
--   2) foundation_map و foundation_lesson و foundation_answer: المسودات للمراجع فقط، ومفتاح «teacher» للواجهة.
--   3) teacher_foundation_class: إتقان طلاب المعلم في مفاهيم مادة (قراءة فقط).
-- لا جداول جديدة ولا تغيير في البيانات. آمن للتكرار.
-- =====================================================================
create or replace function public._foundation_who() returns text
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if public.is_student() then
    if not exists (select 1 from course_enrollments e join courses c on c.id = e.course_id
                   where e.user_id = auth.uid() and c.kind = 'tahsili') then
      raise exception 'لم يُفتح لك قسم التحصيلي بعد' using errcode = '42501';
    end if;
    return 'student';
  end if;
  -- المراجع ومالك المشروع: كل الدروس ومنها المسودات
  if public.is_reviewer() then return 'staff'; end if;
  -- المعلم ومن في حكمه: الدروس المعتمدة فقط، بشرط أن يكون التحصيلي مسندًا له
  if public.is_member() then
    if (public.my_role() = 'viewer' or public._staff_scoped())
       and not exists (select 1 from courses c where c.kind = 'tahsili' and public._course_ok(c.id)) then
      raise exception 'التأسيس لمعلمي التحصيلي' using errcode = '42501';
    end if;
    return 'teacher';
  end if;
  raise exception 'لا تملك صلاحية' using errcode = '42501';
end $$;

create or replace function public.foundation_map(p_subject smallint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_me uuid := case when v_who = 'student' then auth.uid() end;
begin
  return (with m as (select * from public._foundation_mastery(coalesce(v_me, '00000000-0000-0000-0000-000000000000'::uuid), p_subject)),
    qn as (select qc.concept_id, count(*)::int n from question_concepts qc join questions q on q.id = qc.question_id
           where q.status = 'approved' and not q.excluded group by 1),
    cs as (select c.*, m.state, m.n answered, m.n5, m.c5, m.last_at, coalesce(qn.n, 0) qcount,
             l.status lstatus, (l.content->>'minutes')::int minutes, p.stage, p.completed_at
           from foundation_concepts c join m on m.concept_id = c.id left join qn on qn.concept_id = c.id
           left join foundation_lessons l on l.concept_id = c.id
           left join foundation_progress p on p.concept_id = c.id and p.user_id = v_me
           where c.subject = p_subject),
    -- الجاهزية: متوسط موزون للمفاهيم الأساسية بوزن عدد أسئلتها في التجميعات (المفهوم الأكثر ورودًا يؤثر أكثر)
    rd as (select sum(qcount * case state when 'mastered' then 1 when 'review' then .5 when 'learning' then .25 else 0 end) s,
                  sum(qcount) w, count(*) filter (where state = 'mastered') mastered, count(*) total
           from cs where scope = 'core' and qcount > 0)
    select jsonb_build_object(
      'preview', v_who <> 'student', 'teacher', v_who = 'teacher',
      'concepts', coalesce((select jsonb_agg(jsonb_build_object(
          'id', cs.id, 'title', cs.title, 'summary', cs.summary, 'scope', cs.scope, 'books', to_jsonb(cs.books), 'tahsili', to_jsonb(cs.tahsili),
          'prereqs', (select coalesce(jsonb_agg(pr.prereq_id order by pr.prereq_id), '[]') from foundation_prereqs pr where pr.concept_id = cs.id),
          'lesson', case when cs.lstatus = 'approved' or (v_who = 'staff' and cs.lstatus is not null) then cs.lstatus end,
          'minutes', cs.minutes, 'questions', cs.qcount,
          'state', cs.state, 'answered', cs.answered, 'last5', cs.n5, 'correct5', cs.c5,
          'stage', coalesce(cs.stage, 0), 'completed', cs.completed_at is not null) order by cs.sort, cs.id) from cs), '[]'),
      'units', (select coalesce(jsonb_agg(jsonb_build_object('number', l.number, 'title', l.title) order by l.number), '[]')
                from lessons l where l.chapter_id = 500 + p_subject),
      'readiness', (select jsonb_build_object('pct', case when rd.w > 0 then round(100 * rd.s / rd.w) else 0 end,
                      'mastered', rd.mastered, 'total', rd.total) from rd),
      'resume', (select jsonb_build_object('id', cs.id, 'title', cs.title, 'stage', cs.stage) from cs
                 where cs.stage > 0 and cs.completed_at is null and cs.lstatus = 'approved' order by cs.stage desc limit 1)));
end $$;

create or replace function public.foundation_lesson(p_concept text) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_me uuid := case when v_who = 'student' then auth.uid() end;
  c foundation_concepts; l foundation_lessons; v_content jsonb; v_n int; v_ids bigint[];
begin
  select * into c from foundation_concepts where id = p_concept;
  if not found then raise exception 'المفهوم غير موجود'; end if;
  select * into l from foundation_lessons where concept_id = p_concept;
  if not found or (v_who <> 'staff' and l.status <> 'approved') then raise exception 'درس هذا المفهوم لم يُنشر بعد'; end if;
  -- الطالب لا يرى الإجابات ولا التفسيرات قبل أن يجيب: تأتيه من foundation_answer
  v_content := l.content;
  if v_who = 'student' then
    v_content := jsonb_set(v_content, '{warm}', public._foundation_strip(v_content->'warm'));
    v_content := jsonb_set(v_content, '{check}', (select coalesce(jsonb_agg(public._foundation_strip(x) order by o), '[]')
                                                  from jsonb_array_elements(v_content->'check') with ordinality t(x, o)));
  end if;
  -- أسئلة «انطلق إلى التحصيلي»: من التجميعات المعتمدة المرتبطة بالمفهوم، ما لم يُجب عنه الطالب أولًا
  v_n := least(greatest(coalesce((v_content->'tahsili'->>'count')::int, 2), 1), 5);
  select coalesce(array_agg(id), '{}') into v_ids from (
    select q.id from question_concepts qc join questions q on q.id = qc.question_id
     where qc.concept_id = p_concept and q.type = 'mcq' and q.status = 'approved' and not q.excluded
     order by exists (select 1 from practice_answers a join practice_sessions s on s.id = a.session_id where s.user_id = v_me and a.question_id = q.id)
           or exists (select 1 from foundation_answers f where f.user_id = v_me and f.question_id = q.id),
              qc.is_primary desc, random()
     limit v_n) t;
  return jsonb_build_object(
    'concept', jsonb_build_object('id', c.id, 'title', c.title, 'summary', c.summary, 'books', to_jsonb(c.books), 'tahsili', to_jsonb(c.tahsili)),
    'status', l.status, 'version', l.version, 'preview', v_who <> 'student', 'teacher', v_who = 'teacher', 'content', v_content,
    'progress', (select jsonb_build_object('stage', p.stage, 'completed', p.completed_at is not null) from foundation_progress p where p.user_id = v_me and p.concept_id = p_concept),
    'prereqs', (select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'title', x.title, 'state', m.state,
                  'lesson', exists (select 1 from foundation_lessons fl where fl.concept_id = x.id and (fl.status = 'approved' or v_who = 'staff')))), '[]')
                from foundation_prereqs pr join foundation_concepts x on x.id = pr.prereq_id
                join public._foundation_mastery(coalesce(v_me, '00000000-0000-0000-0000-000000000000'::uuid), c.subject) m on m.concept_id = x.id
                where pr.concept_id = p_concept),
    'next', (select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'title', x.title)), '[]')
             from foundation_prereqs pr join foundation_concepts x on x.id = pr.concept_id where pr.prereq_id = p_concept),
    'bank', (select coalesce(jsonb_agg(public._student_q(q) order by array_position(v_ids, q.id)), '[]') from questions q where q.id = any(v_ids)));
end $$;

create or replace function public.foundation_answer(p_concept text, p_item text, p_question bigint, p_choice int) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); l foundation_lessons; q jsonb; v_ok boolean; v_grp text; a question_answers; qq questions;
begin
  select * into l from foundation_lessons where concept_id = p_concept;
  if not found or (v_who <> 'staff' and l.status <> 'approved') then raise exception 'درس هذا المفهوم لم يُنشر بعد'; end if;
  if p_choice is null or p_choice < 0 or p_choice > 3 then raise exception 'اختيار غير صالح'; end if;
  if v_who = 'student' and (select count(*) from foundation_answers where user_id = auth.uid() and answered_at > now() - interval '1 day') >= 300 then
    raise exception 'وصلت إلى الحد اليومي لأسئلة التأسيس (300)؛ عد غدًا';
  end if;
  if p_item is not null then
    q := case when l.content->'warm'->>'id' = p_item then l.content->'warm'
              else (select x from jsonb_array_elements(l.content->'check') x where x->>'id' = p_item) end;
    if q is null then raise exception 'السؤال ليس من هذا الدرس'; end if;
    v_ok := p_choice = (q->>'correct')::int;
    v_grp := public._level_group(coalesce(q->>'level', 'فهم'));
    if v_who = 'student' then
      insert into foundation_answers (user_id, concept_id, item, choice, correct, grp, counts)
      -- تُحتسب أول إجابة فقط عن سؤال الدرس: إعادة الأسئلة نفسها بعد معرفة مفتاحها لا تصنع إتقانًا
      values (auth.uid(), p_concept, p_item, p_choice, v_ok, v_grp, p_item <> (l.content->'warm'->>'id')
        and not exists (select 1 from foundation_answers f where f.user_id = auth.uid() and f.concept_id = p_concept and f.item = p_item));
    end if;
    return jsonb_build_object('correct', v_ok, 'correctIndex', (q->>'correct')::int, 'explanation', q->>'explanation', 'distractorNotes', coalesce(q->'why', '[]'));
  end if;
  select q2.* into qq from questions q2 join question_concepts qc on qc.question_id = q2.id
   where q2.id = p_question and qc.concept_id = p_concept and q2.status = 'approved' and not q2.excluded;
  if not found then raise exception 'السؤال ليس من أسئلة هذا المفهوم'; end if;
  if p_choice >= jsonb_array_length(qq.options) then raise exception 'اختيار غير صالح'; end if;
  select * into a from question_answers where question_id = p_question;
  v_ok := p_choice = a.correct_index;
  if v_who = 'student' then
    insert into foundation_answers (user_id, concept_id, question_id, choice, correct, grp, counts)
    values (auth.uid(), p_concept, p_question, p_choice, v_ok, public._level_group(qq.thinking_level),
      not exists (select 1 from foundation_answers f where f.user_id = auth.uid() and f.question_id = p_question));
  end if;
  return jsonb_build_object('correct', v_ok, 'correctIndex', a.correct_index, 'explanation', a.explanation, 'distractorNotes', coalesce(a.distractor_notes, '[]'));
end $$;

-- إتقان طلاب المعلم في مفاهيم مادة: حالة كل طالب في كل مفهوم بدأه، والدروس التي أكملها (الإكمال منفصل عن الإتقان).
-- المعلم يرى طلابه المسندين له فقط (_visible_student)، والمراجع ومالك المشروع يرون كل طلاب التحصيلي.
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
        'username', st.username, 'name', st.display_name, 'section', st.section,
        'states', coalesce((select jsonb_object_agg(m.concept_id, m.state) from m where m.user_id = st.user_id), '{}'),
        'done', coalesce((select jsonb_agg(d.concept_id order by d.concept_id) from d where d.user_id = st.user_id), '[]'))
      order by st.section nulls last, st.display_name, st.username), '[]'))
    from st);
end $$;
revoke execute on function public.teacher_foundation_class(smallint) from anon, public;
grant execute on function public.teacher_foundation_class(smallint) to authenticated;
