-- إسناد مواد التحصيلي للمعلمين (2027-01-01)
-- معلم الفيزياء يُسند له من «التحصيلي» الفيزياء وحدها، فلا يرى من دروس التأسيس وأسئلة التجميعات والمؤشرات إلا مادته.
-- المواد بأرقامها في البرنامج: 1 الأحياء، 2 الكيمياء، 3 الفيزياء، 4 الرياضيات. لا صفوف للمعلم = المواد كلها (كما كان).
-- آمن للتكرار، ولا يغيّر إسنادًا قائمًا ولا بيانات الطلاب.

create table if not exists public.teacher_tahsili_subjects (
  teacher_id uuid not null references public.profiles(user_id) on delete cascade,
  number smallint not null check (number between 1 and 4),
  created_at timestamptz not null default now(),
  primary key (teacher_id, number)
);
alter table public.teacher_tahsili_subjects enable row level security;
revoke all on public.teacher_tahsili_subjects from public, anon, authenticated;

-- مواد التحصيلي المسندة للمعلم الحالي؛ null = لا تقييد (غير المعلم، أو معلم لم تُحدد له مواد)
create or replace function public._tahsili_scope() returns smallint[]
language sql stable security definer set search_path = public, pg_temp as $$
  select array_agg(t.number order by t.number) from teacher_tahsili_subjects t
    join profiles p on p.user_id = t.teacher_id and p.role = 'viewer' where t.teacher_id = auth.uid()
$$;

-- هل يُفتح هذا الفصل من المقرر للحساب الحالي؟ التقييد للتحصيلي وحده؛ بقية المقررات كما هي
create or replace function public._num_ok(p_course bigint, p_number int) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(p_number = any(public._tahsili_scope()), true)
    or not exists (select 1 from courses where id = p_course and kind = 'tahsili')
$$;

create or replace function public._lesson_ok(p_lesson bigint) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select public._course_ok(c.course_id) and public._num_ok(c.course_id, c.number)
    from lessons l join chapters c on c.id = l.chapter_id where l.id = p_lesson), false)
$$;

create or replace function public._objective_ok(p_objective bigint) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select public._lesson_ok(o.lesson_id) from objectives o where o.id = p_objective), false)
$$;

create or replace function public._require_tahsili_subject(p_number int) returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if p_number <> all(public._tahsili_scope()) then raise exception 'هذه المادة غير مسندة لك في التحصيلي' using errcode = '42501'; end if;
end $$;

-- دراسة أثر مرتبطة بأهداف مادة أخرى لا تظهر للمعلم المقيَّد
create or replace function public._impact_ok(s public.impact_studies) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select public._tahsili_scope() is null or not exists (select 1 from jsonb_array_elements(s.items) e
    join objectives o on o.code = e->>'objective' join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
    where c.course_id = s.course_id and not public._num_ok(c.course_id, c.number))
$$;

-- القراءة المباشرة للجداول
drop policy if exists chapters_read on public.chapters;
create policy chapters_read on public.chapters for select to authenticated using (public.is_member() and public._course_ok(course_id) and public._num_ok(course_id, number));
drop policy if exists lessons_read on public.lessons;
create policy lessons_read on public.lessons for select to authenticated using (public.is_member() and public._lesson_ok(id));
drop policy if exists objectives_read on public.objectives;
create policy objectives_read on public.objectives for select to authenticated using (public.is_member() and public._lesson_ok(lesson_id));
drop policy if exists questions_read on public.questions;
create policy questions_read on public.questions for select to authenticated using (public.is_member() and (not excluded or public.is_reviewer()) and public._objective_ok(objective_id));
drop policy if exists supplements_read on public.supplements;
create policy supplements_read on public.supplements for select to authenticated using (public.is_member() and public._objective_ok(objective_id));
drop policy if exists answers_read on public.question_answers;
create policy answers_read on public.question_answers for select to authenticated using (public.is_member()
  and public._objective_ok((select q.objective_id from public.questions q where q.id = question_id)));

-- حفظ الإسناد: p_tahsili مواد التحصيلي (null = تبقى كما هي، والأربع كلها = بلا تقييد)
drop function if exists public.admin_set_teacher(uuid, bigint[], uuid[]);
create or replace function public.admin_set_teacher(p_id uuid, p_courses bigint[], p_students uuid[], p_tahsili smallint[] default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_c int; v_s int; v_has boolean; v_before smallint[]; v_new smallint[];
  v_names constant text[] := array['الأحياء', 'الكيمياء', 'الفيزياء', 'الرياضيات'];
begin
  perform public._require_admin();
  if not exists (select 1 from profiles where user_id = p_id and role = 'viewer') then raise exception 'الحساب ليس حساب معلم'; end if;
  p_courses := coalesce(p_courses, '{}'); p_students := coalesce(p_students, '{}');
  if cardinality(p_students) > 2000 then raise exception 'عدد الطلاب كبير'; end if;
  v_has := exists (select 1 from courses where id = any(p_courses) and kind = 'tahsili');
  if exists (select 1 from unnest(p_tahsili) x where x is null or x not between 1 and 4) then raise exception 'مادة غير معروفة في التحصيلي' using errcode = '22023'; end if;
  if v_has and cardinality(p_tahsili) = 0 then raise exception 'اختر مادة واحدة على الأقل من التحصيلي' using errcode = '22023'; end if;
  delete from teacher_courses where teacher_id = p_id;
  insert into teacher_courses (teacher_id, course_id) select p_id, c.id from courses c where c.id = any(p_courses);
  get diagnostics v_c = row_count;
  delete from teacher_students where teacher_id = p_id;
  insert into teacher_students (teacher_id, student_id)
    select p_id, p.user_id from profiles p where p.user_id = any(p_students) and p.role = 'student' and p.managed and not p.staff;
  get diagnostics v_s = row_count;
  select coalesce(array_agg(number order by number), '{}') into v_before from teacher_tahsili_subjects where teacher_id = p_id;
  v_new := case when not v_has then '{}' when p_tahsili is null then v_before
    else (select array_agg(distinct x order by x) from unnest(p_tahsili) x) end;
  if cardinality(v_new) = 4 then v_new := '{}'; end if;
  if v_new is distinct from v_before then
    delete from teacher_tahsili_subjects where teacher_id = p_id;
    insert into teacher_tahsili_subjects (teacher_id, number) select p_id, x from unnest(v_new) x;
    perform public._log('teacher_tahsili', 0, 'set', jsonb_build_object('teacher', p_id, 'subjects', to_jsonb(v_before)), jsonb_build_object('teacher', p_id, 'subjects', to_jsonb(v_new)),
      'مواد التحصيلي للمعلم ' || coalesce((select display_name from profiles where user_id = p_id), '') || ': ' ||
      case when not v_has then 'أُلغي إسناد التحصيلي' else coalesce((select string_agg(v_names[x], '، ' order by x) from unnest(v_new) x), 'المواد كلها') end);
  end if;
  return jsonb_build_object('courses', v_c, 'students', v_s, 'tahsili', case when v_has then to_jsonb(v_new) end);
end $$;

-- ---------- الدوال التي يصل إليها المعلم: التعديل الوحيد هو شرط المادة المسندة ----------

create or replace function public.get_bank(f jsonb default '{}') returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_ans boolean := public.is_member() and not public._restricted(); v_rev boolean := public.is_reviewer();
  v_course bigint := coalesce((f->>'course')::bigint, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  -- البنك كاملًا بإجاباته لمالك المشروع والمراجع فقط؛ غيرهما يستلم الأسئلة دون إجابات
  return (select coalesce(jsonb_agg(public._q_public(q, a, v_ans) || jsonb_build_object('objectiveCode', o.code,
      'objectiveText', coalesce(o.approved_text, o.original_text),
      'lesson', jsonb_build_object('number', l.number, 'title', l.title),
      'chapter', jsonb_build_object('number', c.number, 'title', c.title))
      order by c.number, l.number, o.number, q.type desc, q.number), '[]')
    from questions q left join question_answers a on a.question_id = q.id
      join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
    where c.course_id = v_course and public._num_ok(c.course_id, c.number)
      and (f->>'chapter' is null or c.number = (f->>'chapter')::int)
      and (f->>'lesson' is null or l.number = (f->>'lesson')::int)
      and (f->>'objective' is null or o.code = f->>'objective')
      and (f->>'type' is null or q.type = f->>'type')
      and (f->>'level' is null or q.thinking_level = f->>'level')
      and (f->>'difficulty' is null or q.difficulty = f->>'difficulty')
      and (f->>'status' is null or q.status = f->>'status')
      and (f->>'q' is null or position(f->>'q' in q.stem) > 0 or position(f->>'q' in coalesce(q.options::text, '')) > 0)
      and (not q.excluded or (v_rev and f->>'excluded' = '1')));
end $$;

create or replace function public.get_chapter(p_number int, p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare c public.chapters; v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  select * into c from chapters where number = p_number and course_id = v_course and public._num_ok(course_id, number);
  if not found then raise exception 'الفصل غير موجود' using errcode = 'P0002'; end if;
  return to_jsonb(c) || jsonb_build_object('lessons', (select coalesce(jsonb_agg(to_jsonb(l) || jsonb_build_object('objectives',
    (select coalesce(jsonb_agg(public._objective_json(o) || jsonb_build_object(
        'mcq', (select count(*) from questions q where q.objective_id = o.id and q.type = 'mcq' and not q.excluded),
        'essay', (select count(*) from questions q where q.objective_id = o.id and q.type = 'essay' and not q.excluded)) order by o.number), '[]')
     from objectives o where o.lesson_id = l.id)) order by l.number), '[]') from lessons l where l.chapter_id = c.id));
end $$;

create or replace function public._chapters_data(p_course bigint default null) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(jsonb_agg(to_jsonb(c) || jsonb_build_object(
    'lessons', (select count(*) from lessons l where l.chapter_id = c.id),
    'objectives', (select count(*) from objectives o join lessons l on l.id = o.lesson_id where l.chapter_id = c.id),
    'approved', (select count(*) filter (where o.review_status = 'approved') from objectives o join lessons l on l.id = o.lesson_id where l.chapter_id = c.id),
    'reviewed', (select count(*) filter (where o.review_status <> 'pending') from objectives o join lessons l on l.id = o.lesson_id where l.chapter_id = c.id),
    'questions', (select count(*) from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
       where l.chapter_id = c.id and not q.excluded)) order by c.number), '[]')
  from chapters c where c.course_id = coalesce(p_course, public._default_course()) and public._num_ok(c.course_id, c.number)
$$;

create or replace function public._stats_data(p_course bigint default null) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  with crs as (select coalesce(p_course, public._default_course()) id),
  ch as (select * from public.chapters where course_id = (select id from crs) and public._num_ok(course_id, number)),
  ls as (select * from public.lessons where chapter_id in (select id from ch)),
  o as (select * from public.objectives where lesson_id in (select id from ls)),
  q as (select * from public.questions where not excluded and objective_id in (select id from o)),
  cov as (
    select ob.id, ob.required_mcq, ob.required_essay,
      count(qq.id) filter (where qq.type = 'mcq') mcq, count(qq.id) filter (where qq.type = 'essay') essay,
      count(qq.id) filter (where qq.type = 'mcq' and qq.status = 'approved') amcq,
      count(qq.id) filter (where qq.type = 'essay' and qq.status = 'approved') aessay
    from o ob left join q qq on qq.objective_id = ob.id group by ob.id, ob.required_mcq, ob.required_essay)
  select jsonb_build_object(
    'course', (select to_jsonb(c) from public.courses c where c.id = (select id from crs)),
    'chapters', (select count(*) from ch),
    'lessons', (select count(*) from ls),
    'objectives', (select jsonb_build_object('n', count(*), 'reviewed', count(*) filter (where review_status <> 'pending'),
        'approved', count(*) filter (where review_status = 'approved'), 'returned', count(*) filter (where review_status = 'returned')) from o),
    'questions', (select jsonb_build_object('mcq', count(*) filter (where type = 'mcq'), 'essay', count(*) filter (where type = 'essay'),
        'reviewed', count(*) filter (where status <> 'generated'), 'approved', count(*) filter (where status = 'approved'),
        'needs_revision', count(*) filter (where status = 'needs_revision'), 'n', count(*)) from q),
    'levels', (select coalesce(jsonb_agg(jsonb_build_object('level', level, 'n', n) order by n desc), '[]') from
        (select coalesce(thinking_level, 'غير مصنف') level, count(*) n from o group by 1) t),
    'coverage', (select jsonb_build_object('complete', count(*) filter (where mcq >= required_mcq and essay >= required_essay),
        'approved_complete', count(*) filter (where amcq >= required_mcq and aessay >= required_essay),
        'started', count(*) filter (where mcq + essay > 0)) from cov),
    'byChapter', (select coalesce(jsonb_agg(jsonb_build_object('number', c.number, 'title', c.title, 'questions',
        (select count(*) from q join o ob on ob.id = q.objective_id join ls l2 on l2.id = ob.lesson_id where l2.chapter_id = c.id)) order by c.number), '[]')
        from ch c),
    'supplements', (select jsonb_build_object('n', count(*), 'approved', count(*) filter (where review_status = 'approved'))
        from public.supplements where objective_id in (select id from o))
  )
$$;

create or replace function public.get_courses() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_admin boolean := public.is_admin();
begin
  perform public._require_member();
  return (with vis as (select c.* from courses c where public._course_ok(c.id) and public._course_listed(c.id)),
    chs as (select ch.course_id, count(*) n from chapters ch join vis on vis.id = ch.course_id where public._num_ok(ch.course_id, ch.number) group by 1),
    obs as (select ch.course_id, count(*) n from objectives o join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
            join vis on vis.id = ch.course_id where public._num_ok(ch.course_id, ch.number) group by 1),
    qs as (select ch.course_id, count(*) n, count(*) filter (where q.status = 'approved') a
           from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
           join vis on vis.id = ch.course_id where not q.excluded and public._num_ok(ch.course_id, ch.number) group by 1),
    sts as (select e.course_id, count(*) n from course_enrollments e join profiles p on p.user_id = e.user_id and p.role = 'student'
            join vis on vis.id = e.course_id where public._visible_student(e.user_id) group by 1),
    tcs as (select t.course_id, count(*) n from teacher_courses t join profiles p on p.user_id = t.teacher_id and p.role = 'viewer'
            join vis on vis.id = t.course_id where v_admin group by 1)
    select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'code', c.code, 'title', c.title, 'grade', c.grade, 'term', c.term,
      'status', c.status, 'eta', c.eta, 'sortOrder', c.sort_order, 'kind', c.kind, 'subjectId', c.subject_id,
      'chapters', coalesce(chs.n, 0), 'objectives', coalesce(obs.n, 0), 'questions', coalesce(qs.n, 0), 'approved', coalesce(qs.a, 0),
      'students', coalesce(sts.n, 0), 'teachers', case when v_admin then coalesce(tcs.n, 0) end)
      order by c.sort_order, c.id), '[]')
    from vis c left join chs on chs.course_id = c.id left join obs on obs.course_id = c.id left join qs on qs.course_id = c.id
      left join sts on sts.course_id = c.id left join tcs on tcs.course_id = c.id);
end $$;

create or replace function public.get_exam_answers(p_ids bigint[]) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_ids bigint[];
begin
  perform public._require_member();
  if public.my_role() = 'principal' then raise exception 'منشئ الاختبارات غير متاح لهذا الحساب' using errcode = '42501'; end if;
  select coalesce(array_agg(distinct x), '{}') into v_ids from unnest(p_ids) x;
  if cardinality(v_ids) > 100 then raise exception 'الاختبار الواحد 100 سؤال كحد أقصى'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', q.id, 'correctIndex', a.correct_index, 'explanation', a.explanation,
      'distractorNotes', coalesce(a.distractor_notes, '[]'), 'modelAnswer', a.model_answer, 'answerElements', coalesce(a.answer_elements, '[]'),
      'solutionSteps', coalesce(a.solution_steps, '[]'), 'marks', coalesce(a.marks, '[]'), 'rubric', coalesce(a.rubric, '[]'),
      'commonErrors', coalesce(a.common_errors, '[]'))), '[]')
    from questions q join question_answers a on a.question_id = q.id
    where q.id = any(v_ids) and not q.excluded and public._objective_ok(q.objective_id));
end $$;

create or replace function public.check_answer(p_question bigint, p_choice int) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare r record;
begin
  perform public._require_member();
  if p_choice is null or p_choice < 0 or p_choice > 3 then raise exception 'اختيار غير صالح'; end if;
  select q.id, a.correct_index, a.explanation, a.distractor_notes into r
    from public.questions q join public.question_answers a on a.question_id = q.id
    where q.id = p_question and q.type = 'mcq' and not q.excluded and p_choice < jsonb_array_length(q.options)
      and public._objective_ok(q.objective_id);
  if not found then raise exception 'السؤال غير موجود أو الاختيار غير صالح'; end if;
  return jsonb_build_object('correct', p_choice = r.correct_index, 'correctIndex', r.correct_index,
    'explanation', r.explanation, 'distractorNote', nullif(r.distractor_notes->>p_choice, ''));
end $$;

create or replace function public.get_objective(p_code text) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
-- المعلم لا يرى الإجابات في صفحة الهدف؛ يصله مفتاح الإجابة مع الاختبار الذي ينشئه (get_exam_answers)
declare o public.objectives; l public.lessons; c public.chapters; s public.supplements;
  v_ans boolean := public.is_member() and coalesce(public.my_role(), '') <> 'viewer'; v_rev boolean := public.is_reviewer();
begin
  perform public._require_member();
  select * into o from objectives where code = p_code;
  if not found then raise exception 'الهدف غير موجود' using errcode = 'P0002'; end if;
  select * into l from lessons where id = o.lesson_id;
  select * into c from chapters where id = l.chapter_id;
  if not public._course_ok(c.course_id) or not public._num_ok(c.course_id, c.number) then raise exception 'الهدف غير موجود' using errcode = 'P0002'; end if;
  select * into s from supplements where objective_id = o.id;
  return jsonb_build_object(
    'objective', public._objective_json(o) || jsonb_build_object('lesson', jsonb_build_object('number', l.number, 'title', l.title),
       'chapter', jsonb_build_object('number', c.number, 'title', c.title), 'courseId', c.course_id),
    'supplement', case when s.objective_id is null then null else jsonb_build_object('memoBasis', s.memo_basis, 'supplement', s.supplement,
       'keyPoints', s.key_points, 'misconceptions', s.misconceptions, 'scientificNotes', s.scientific_notes,
       'confidence', s.confidence, 'origin', s.origin, 'reviewStatus', s.review_status) end,
    'questions', (select coalesce(jsonb_agg(public._q_public(q, a, v_ans) order by q.type desc, q.number), '[]')
       from questions q left join question_answers a on a.question_id = q.id where q.objective_id = o.id and (v_rev or not q.excluded)),
    'lessonNav', (select jsonb_agg(code order by number) from objectives where lesson_id = o.lesson_id),
    'answersIncluded', v_ans);
end $$;

create or replace function public.get_dashboard(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_now timestamptz := now(); v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  -- كل الأرقام للمقرر المختار: طلابه المسندون، وإجاباتهم على أسئلته
  return (with cq as (select q.id, q.thinking_level, l.chapter_id from questions q join objectives o on o.id = q.objective_id
              join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id where c.course_id = v_course and public._num_ok(c.course_id, c.number)),
    stu as (select p.* from profiles p join course_enrollments e on e.user_id = p.user_id and e.course_id = v_course where p.role = 'student' and public._visible_student(p.user_id)),
    ans as (select s.user_id, s.id session_id, s.created_at, a.answered_at, a.correct, cq.thinking_level, cq.chapter_id
            from practice_answers a join practice_sessions s on s.id = a.session_id join cq on cq.id = a.question_id
            where s.user_id in (select user_id from stu))
  select jsonb_build_object(
    'generatedAt', v_now,
    'bank', public._stats_data(v_course),
    'questionLevels', (select coalesce(jsonb_agg(jsonb_build_object('group', g, 'n', n)), '[]') from
       (select public._level_group(q.thinking_level) g, count(*) n from questions q join cq on cq.id = q.id where not q.excluded group by 1) t),
    'students', (select jsonb_build_object('n', count(*), 'confirmed', count(*) filter (where profile_confirmed),
       'active', count(*) filter (where exists (select 1 from ans where ans.user_id = stu.user_id)),
       'active7', count(*) filter (where exists (select 1 from ans where ans.user_id = stu.user_id and ans.answered_at > v_now - interval '7 days')))
       from stu),
    'practice', (select jsonb_build_object('sessions', count(distinct session_id), 'answers', count(*), 'correct', count(*) filter (where correct),
       'answers7', count(*) filter (where answered_at > v_now - interval '7 days')) from ans),
    'bySection', (select coalesce(jsonb_agg(jsonb_build_object('section', t.section, 'students', t.students, 'active', t.active,
         'active7', t.active7, 'answers', t.answers, 'correct', t.correct) order by t.section), '[]') from (
       select coalesce(stu.section, 'بدون شعبة') section, count(distinct stu.user_id) students,
         count(distinct ans.user_id) active,
         count(distinct ans.user_id) filter (where ans.answered_at > v_now - interval '7 days') active7,
         count(ans.user_id) answers, count(ans.user_id) filter (where ans.correct) correct
       from stu left join ans on ans.user_id = stu.user_id group by 1) t),
    -- آخر 8 أسابيع (بتوقيت الرياض): عدد الإجابات والطلاب النشطين
    'weekly', (select coalesce(jsonb_agg(jsonb_build_object('week', to_char(w.wk, 'YYYY-MM-DD'), 'answers', coalesce(x.answers, 0),
         'students', coalesce(x.students, 0), 'correct', coalesce(x.correct, 0)) order by w.wk), '[]')
       from generate_series(date_trunc('week', (v_now at time zone 'Asia/Riyadh')) - interval '7 weeks',
                            date_trunc('week', (v_now at time zone 'Asia/Riyadh')), interval '1 week') w(wk)
       left join (select date_trunc('week', answered_at at time zone 'Asia/Riyadh') wk, count(*) answers,
                    count(*) filter (where correct) correct, count(distinct user_id) students
                  from ans where answered_at > v_now - interval '9 weeks' group by 1) x on x.wk = w.wk),
    'byChapter', (select coalesce(jsonb_agg(jsonb_build_object('number', c.number, 'title', c.title, 'answers', coalesce(x.n, 0), 'correct', coalesce(x.c, 0)) order by c.number), '[]')
       from chapters c left join (select chapter_id, count(*) n, count(*) filter (where correct) c from ans group by chapter_id) x on x.chapter_id = c.id
       where c.course_id = v_course and public._num_ok(c.course_id, c.number)),
    'byGroup', (select coalesce(jsonb_agg(jsonb_build_object('group', g, 'answers', n, 'correct', c)), '[]') from
       (select public._level_group(thinking_level) g, count(*) n, count(*) filter (where correct) c from ans group by 1) t),
    'notes', case when public.is_reviewer() then (select jsonb_build_object('open', count(*) filter (where n.resolved_at is null), 'n', count(*))
       from review_notes n join objectives o on o.id = n.objective_id join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
       where c.course_id = v_course) end
  ));
end $$;

create or replace function public._rank_rows(p_course bigint, p_ids uuid[])
returns table (user_id uuid, attempts int, valid int, correct int, rushed int, days_any int, days_active int, repeats int, net numeric, score numeric, weeks_kept int, repeat_net numeric,
  elite boolean, elite_have int, elite_need int, elite_n int, elite_bonus int, elite_cur_k int)
language sql stable security definer set search_path = public, pg_temp as $$
  with term as (select max(started_at) s from public.rank_terms),
  gf as (select public._guess_floor(p_course) f),
  cq as (select q.id, public._level_group(q.thinking_level) g, jsonb_array_length(q.options) k,
           (q.type = 'mcq' and q.status = 'approved' and not q.excluded) ok from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id
         join public.chapters c on c.id = l.chapter_id where c.course_id = p_course and public._num_ok(c.course_id, c.number)),
  raw as (
    select s.user_id, a.session_id, a.question_id, a.correct, a.answered_at, cq.g, cq.k, cq.ok,
      extract(epoch from (a.answered_at - coalesce(lag(a.answered_at) over (partition by a.session_id order by a.answered_at), s.created_at))) as secs
    from public.practice_answers a join public.practice_sessions s on s.id = a.session_id join cq on cq.id = a.question_id
    where s.user_id = any(p_ids)),
  win as (select r.* from raw r join public.profiles p on p.user_id = r.user_id
          where r.answered_at >= greatest((select s from term), coalesce(p.rank_since, '-infinity'::timestamptz))),
  ranked as (select w.*, row_number() over (partition by w.user_id, w.question_id order by w.answered_at) rn,
                   lag(w.answered_at) over (partition by w.user_id, w.question_id order by w.answered_at) prev from win w),
  first as (select * from ranked where rn = 1),
  valid as (select f.*, (f.answered_at at time zone 'Asia/Riyadh')::date d,
              row_number() over (partition by f.user_id, (f.answered_at at time zone 'Asia/Riyadh')::date order by f.answered_at) dn
            from first f where f.secs >= 3),
  -- المحاولة الثانية لكل سؤال فقط (والأسرع من 3 ثوانٍ لا تُحتسب): +½ صحيحة و−½ خاطئة
  rep as (select r.user_id, count(*)::int n, sum(case when r.correct then 0.5 else -0.5 end) net from ranked r
          where r.rn = 2 and r.secs >= 3 group by 1),
  wk as (select v.user_id, (date_trunc('week', v.d + 1) - interval '1 day')::date w, count(*) n, count(distinct v.d) dys, count(*) filter (where v.correct) c
         from valid v group by 1, 2),
  -- تجميعات لكل طالب بمرور واحد على كل مجموعة (بدل استعلامات فرعية مترابطة لكل طالب فتتضاعف التكلفة مع عدد الطلاب)
  fa as (select f.user_id, count(*)::int attempts, (count(*) filter (where f.secs < 3))::int rushed from first f group by 1),
  va as (select v.user_id, count(*)::int valid, (count(*) filter (where v.correct))::int correct, count(distinct v.d)::int days_any,
           coalesce(sum((case v.g when 'higher' then 1.2 when 'apply' then 1.1 else 1.0 end) * (case when v.correct then 1 else -1.0 / greatest(v.k - 1, 1) end)) filter (where v.dn <= 50), 0) net
         from valid v group by 1),
  da as (select z.user_id, count(*)::int n from (select v.user_id, v.d from valid v group by v.user_id, v.d
           having count(*) >= 10 and 2 * count(*) filter (where v.correct) >= count(*)) z group by 1),
  wc as (select wk.user_id, count(*)::int n from wk where wk.n >= 30 and wk.dys >= 3 and 100.0 * wk.c / wk.n > (select f from gf) group by 1),
  -- «النخبة» (2026-11-10، العتبة 80% منذ 2026-11-11): من حلّ 80% من أسئلة المقرر المعتمدة يُكافأ على إعادة حلّها بعد 7 أيام فأكثر من آخر محاولة في السؤال نفسه
  -- (لا الأسرع من 3 ثوانٍ، وأول 50 في اليوم)؛ كل 250 إجابة محتسبة = 100 نقطة إن كانت صحتها في الدفعة 80% فأكثر
  pn as (select count(*) filter (where ok)::int n from cq),
  eh as (select f.user_id, count(*)::int have from first f where f.ok group by 1),
  el as (select z.user_id, z.answered_at t from (select f.user_id, f.answered_at, row_number() over (partition by f.user_id order by f.answered_at) k from first f where f.ok) z, pn
         where pn.n > 0 and z.k = ceil(0.80 * pn.n)),
  ec as (select r.user_id, r.correct, r.answered_at,
           row_number() over (partition by r.user_id, (r.answered_at at time zone 'Asia/Riyadh')::date order by r.answered_at) dn
         from ranked r join el on el.user_id = r.user_id
         where r.answered_at > el.t and r.prev is not null and r.answered_at - r.prev >= interval '7 days' and r.secs >= 3),
  eb as (select e.user_id, e.correct, (row_number() over (partition by e.user_id order by e.answered_at) - 1) / 250 b from ec e where e.dn <= 50),
  ea as (select x.user_id, sum(x.c)::int n, (count(*) filter (where x.c = 250 and x.k >= 200))::int blocks,
           coalesce(max(x.k) filter (where x.c < 250), 0)::int cur_k
         from (select eb.user_id, eb.b, count(*) c, count(*) filter (where eb.correct) k from eb group by 1, 2) x group by 1),
  agg as (
    select u.user_id, coalesce(wc.n, 0) weeks_kept, coalesce(fa.attempts, 0) attempts, coalesce(va.valid, 0) valid, coalesce(va.correct, 0) correct,
      coalesce(fa.rushed, 0) rushed, coalesce(va.days_any, 0) days_any, coalesce(da.n, 0) days_active, coalesce(rep.n, 0) repeats, coalesce(rep.net, 0) repeat_net, coalesce(va.net, 0) net,
      (el.user_id is not null) elite, coalesce(eh.have, 0) elite_have, ceil(0.80 * (select n from pn))::int elite_need,
      coalesce(ea.n, 0) elite_n, 100 * coalesce(ea.blocks, 0) elite_bonus, coalesce(ea.cur_k, 0) elite_cur_k
    from unnest(p_ids) as u(user_id)
      left join fa on fa.user_id = u.user_id left join va on va.user_id = u.user_id left join da on da.user_id = u.user_id
      left join wc on wc.user_id = u.user_id left join rep on rep.user_id = u.user_id
      left join eh on eh.user_id = u.user_id left join el on el.user_id = u.user_id left join ea on ea.user_id = u.user_id)
  select user_id, attempts, valid, correct, rushed, days_any, days_active, repeats, round(net, 1),
    round(greatest(net + 3 * least(days_active, 20) + repeat_net + 2 * weeks_kept, 0) + elite_bonus, 1), weeks_kept, repeat_net,
    elite, elite_have, elite_need, elite_n, elite_bonus, elite_cur_k
  from agg
$$;

create or replace function public.teacher_progress(p_section text default null, p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  if public.my_role() not in ('admin', 'viewer', 'reviewer') then raise exception 'تقدم الطلاب بالأسماء للمعلم ومالك المشروع؛ المؤشرات العامة في «لوحة المؤشرات»' using errcode = '42501'; end if;
  -- طلاب المقرر المختار، وإجاباتهم على أسئلة هذا المقرر فقط
  return (with en as (select e.user_id from course_enrollments e where e.course_id = v_course and public._visible_student(e.user_id)),
    cq as (select q.id, q.objective_id from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
           join chapters c on c.id = l.chapter_id where c.course_id = v_course and public._num_ok(c.course_id, c.number)),
    ans as (select ps.user_id, ps.id session_id, ps.created_at, a.question_id, a.correct, cq.objective_id
            from practice_sessions ps join practice_answers a on a.session_id = ps.id join cq on cq.id = a.question_id)
  select jsonb_build_object(
    'sections', (select coalesce(jsonb_agg(distinct p.section), '[]') from profiles p join en on en.user_id = p.user_id where p.role = 'student' and p.section is not null),
    'students', (with st as (
        select user_id, count(distinct session_id) sessions, count(*) answered, count(*) filter (where correct) correct, max(created_at) last_active
        from ans group by user_id)
      select coalesce(jsonb_agg(jsonb_build_object('name', pr.display_name, 'username', split_part(u.email, '@', 1), 'section', pr.section, 'grade', pr.grade,
        'sessions', coalesce(st.sessions, 0), 'answered', coalesce(st.answered, 0), 'correct', coalesce(st.correct, 0), 'lastActive', st.last_active)
        order by pr.section, pr.display_name), '[]')
      from profiles pr join en on en.user_id = pr.user_id join auth.users u on u.id = pr.user_id left join st on st.user_id = pr.user_id
      where pr.role = 'student' and (p_section is null or pr.section = p_section)),
    -- الأهداف الأضعف في الشعبة (5 إجابات على الأقل لكل هدف) — تكشف المفاهيم البديلة
    'weakObjectives', (select coalesce(jsonb_agg(jsonb_build_object('code', o.code, 'text', coalesce(o.approved_text, o.original_text), 'lesson', l.title,
        'n', t.n, 'pct', t.pct) order by t.pct, t.n desc), '[]')
      from (select ans.objective_id, count(*) n, round(100.0 * count(*) filter (where ans.correct) / count(*)) pct
            from ans join profiles pr on pr.user_id = ans.user_id join en on en.user_id = ans.user_id
            where pr.role = 'student' and (p_section is null or pr.section = p_section)
            group by ans.objective_id having count(*) >= 5 order by 3, 2 desc limit 15) t
      join objectives o on o.id = t.objective_id join lessons l on l.id = o.lesson_id)));
end $$;

create or replace function public.staff_course_lessons(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_comm_staff();
  perform public._require_course(v_course);
  return (select coalesce(jsonb_agg(jsonb_build_object('number', c.number, 'title', c.title, 'lessons',
      (select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'number', l.number, 'title', l.title) order by l.number), '[]') from lessons l where l.chapter_id = c.id)) order by c.number), '[]')
    from chapters c where c.course_id = v_course and public._num_ok(c.course_id, c.number));
end $$;

create or replace function public.staff_send_comm(p jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare g public.grade_settings; v_role text := public.my_role(); v_course bigint := coalesce(nullif(p->>'course', '')::bigint, public._default_course());
  v_kind text := p->>'kind'; v_title text := trim(coalesce(p->>'title', '')); v_body text := nullif(trim(coalesce(p->>'body', '')), '');
  v_mode text := coalesce(p#>>'{target,mode}', 'all'); v_section text := nullif(trim(coalesce(p#>>'{target,section}', '')), ''); v_grade text := nullif(trim(coalesce(p#>>'{target,grade}', '')), '');
  v_list uuid[] := '{}'; v_ids uuid[]; v_n int; v_lesson bigint; v_nq int; v_acc int; v_due timestamptz; v_max int; v_today timestamptz; v_aud jsonb; v_busy int; v_id bigint; v_reward int := 0; v_week timestamptz; v_used int; v_cap int;
  v_scoped boolean := v_kind in ('task', 'survey');
  bad constant text := '[\x01-\x08\x0b\x0c\x0e-\x1f‪-‮⁦-⁩]';
begin
  perform public._require_comm_staff();
  if v_scoped then
    perform public._require_course(v_course);
    if v_course is null or not exists (select 1 from courses where id = v_course) then raise exception 'اختر المقرر أولًا'; end if;
  else v_course := coalesce(v_course, 0); end if;
  select * into g from grade_settings where id = 1;
  if v_kind not in ('message', 'task', 'survey') then raise exception 'نوع غير صالح'; end if;
  if length(v_title) < 2 or length(v_title) > 80 then raise exception 'العنوان بين 2 و80 حرفًا'; end if;
  if length(coalesce(v_body, '')) > 500 then raise exception 'النص طويل (500 حرف كحد أقصى)'; end if;
  if v_title ~ bad or coalesce(v_body, '') ~ bad then raise exception 'النص يحوي رموزًا غير مسموحة'; end if;
  v_max := case when v_role = 'admin' then 1000 else g.comm_max_recipients end;
  v_today := date_trunc('day', now() at time zone 'Asia/Riyadh') at time zone 'Asia/Riyadh';
  if v_role = 'viewer' and (select count(*) from comms where sender_id = auth.uid() and created_at >= v_today) >= g.comm_daily_limit then
    raise exception 'بلغت الحد اليومي للإرسال (% في اليوم)', g.comm_daily_limit;
  end if;
  if v_mode not in ('all', 'section', 'students') then raise exception 'المستلمون غير صالحين'; end if;
  if v_mode = 'section' and v_section is null then raise exception 'اختر الشعبة'; end if;
  if v_mode = 'students' then
    select coalesce(array_agg(x::uuid), '{}') into v_list from jsonb_array_elements_text(coalesce(p#>'{target,students}', '[]')) x;
    if cardinality(v_list) = 0 then raise exception 'اختر طالبًا واحدًا على الأقل'; end if;
  end if;
  select array_agg(pr.user_id) into v_ids from profiles pr
    where pr.role = 'student' and pr.managed and public._visible_student(pr.user_id)
      and (not v_scoped or exists (select 1 from course_enrollments e where e.user_id = pr.user_id and e.course_id = v_course))
      and (v_grade is null or pr.grade = v_grade) and (v_section is null or pr.section = v_section)
      and (v_mode in ('all', 'section') or (v_mode = 'students' and pr.user_id = any(v_list)));
  v_n := coalesce(cardinality(v_ids), 0);
  if v_n = 0 then raise exception '%', case when v_kind = 'task' then 'لا يوجد طلاب مطابقون مسجلون في مقرر هذا الدرس'
    when v_kind = 'survey' then 'لا يوجد طلاب مطابقون مسجلون في هذا المقرر' else 'لا يوجد طلاب مطابقون؛ تأكد من إسناد الطلاب لك من «حسابات الفريق»' end; end if;
  if v_mode = 'students' and v_n <> cardinality(v_list) then raise exception '%', case when v_kind = 'task' then 'بعض الطلاب المحددين ليسوا من طلابك أو غير مسجلين في مقرر هذا الدرس'
    when v_kind = 'survey' then 'بعض الطلاب المحددين ليسوا من طلابك أو غير مسجلين في هذا المقرر' else 'بعض الطلاب المحددين ليسوا من طلابك' end; end if;
  if v_n > v_max then raise exception 'عدد المستلمين % يتجاوز الحد (%)', v_n, v_max; end if;
  if v_kind = 'message' and v_body is null and length(v_title) < 3 then raise exception 'اكتب الرسالة'; end if;
  if v_kind = 'task' then
    v_lesson := nullif(p->>'lesson', '')::bigint; v_nq := nullif(p->>'n', '')::int; v_acc := coalesce(nullif(p->>'minAccuracy', '')::int, 0); v_due := nullif(p->>'due', '')::timestamptz;
    if v_lesson is null or not exists (select 1 from lessons l join chapters ch on ch.id = l.chapter_id where l.id = v_lesson and ch.course_id = v_course and public._num_ok(ch.course_id, ch.number)) then raise exception 'اختر درسًا من هذا المقرر'; end if;
    if v_nq is null or v_nq < 5 or v_nq > 200 then raise exception 'عدد الأسئلة بين 5 و200'; end if;
    if v_acc < 0 or v_acc > 100 then raise exception 'نسبة الصحة بين 0 و100'; end if;
    if v_due is null or v_due < now() + interval '1 hour' or v_due > now() + interval '60 days' then raise exception 'الموعد بعد ساعة على الأقل وخلال 60 يومًا'; end if;
    v_reward := coalesce(nullif(p->>'reward', '')::int, 0);
    v_cap := case when v_role = 'admin' then 500 else g.teacher_coupon_max end;
    if v_reward < 0 or v_reward > v_cap then raise exception 'مكافأة المهمة بين 0 و% نقطة للطالب', v_cap; end if;
    if v_reward > 0 then
      -- مكافأة مرتبطة بإنجاز حقيقي لا بتخمين: 10 أسئلة على الأقل وصحة 50% فأكثر
      if v_nq < 10 or v_acc < 50 then raise exception 'المهمة ذات المكافأة تتطلب 10 أسئلة على الأقل ونسبة صحة 50%% فأكثر'; end if;
      if v_role = 'viewer' then
        v_week := (date_trunc('week', (now() at time zone 'Asia/Riyadh') + interval '1 day') - interval '1 day') at time zone 'Asia/Riyadh';
        v_used := public._quota_used(auth.uid(), v_week);
        if v_used + v_reward * v_n > g.teacher_weekly_quota then
          raise exception 'مكافآت المهمة (% نقطة) تتجاوز حصتك الأسبوعية (استهلكت % من %)', v_reward * v_n, v_used, g.teacher_weekly_quota;
        end if;
      end if;
    end if;
    select count(*) into v_busy from unnest(v_ids) u(id) where (select count(*) from comm_recipients cr join comms c on c.id = cr.comm_id
      where cr.student_id = u.id and cr.status = 'open' and c.kind = 'task' and c.status = 'active' and c.due_at > now()) >= g.comm_active_tasks;
    if v_busy > 0 then raise exception 'لدى % من الطلاب % مهام نشطة بالفعل؛ انتظر إنجازها أو ألغِ مهمة', v_busy, g.comm_active_tasks; end if;
  end if;
  v_aud := jsonb_build_object('mode', v_mode, 'grade', v_grade, 'section', v_section, 'n', v_n);
  if exists (select 1 from comms where sender_id = auth.uid() and title = v_title and coalesce(body, '') = coalesce(v_body, '') and audience = v_aud
             and status = 'active' and created_at > now() - interval '1 hour') then
    raise exception 'أرسلت الرسالة نفسها للمستلمين أنفسهم قبل قليل';
  end if;
  -- الاستبانة: مفتوحة من 3 إلى 30 يومًا (10 افتراضيًا) ثم تُغلق وتختفي من صندوق الطالب
  if v_kind = 'survey' and coalesce(nullif(p->>'days', '')::int, 10) not between 3 and 30 then raise exception 'مدة الاستبانة بين 3 و30 يومًا'; end if;
  insert into comms (kind, sender_id, sender_name, course_id, title, body, audience, n_recipients, lesson_id, n_questions, min_accuracy, due_at, reward_points, expires_at)
  values (v_kind, auth.uid(), (select display_name from profiles where user_id = auth.uid()), v_course, v_title, v_body,
    case when v_mode = 'students' then v_aud || jsonb_build_object('students', to_jsonb(v_list)) else v_aud end, v_n, v_lesson, v_nq, v_acc, v_due, v_reward,
    case when v_kind = 'survey' then now() + make_interval(days => coalesce(nullif(p->>'days', '')::int, 10)) else now() + interval '60 days' end)
  returning id into v_id;
  insert into comm_recipients (comm_id, student_id) select v_id, u from unnest(v_ids) u;
  return jsonb_build_object('id', v_id, 'n', v_n);
end $$;

create or replace function public.prep_save(p_id bigint, p jsonb, p_course bigint default null) returns bigint
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint; v_lessons bigint[]; v_secs text[]; v_id bigint;
begin
  perform public._require_comm_staff();
  if p_id is not null then v_course := (public._prep_own(p_id)).course_id;
  else v_course := coalesce(p_course, public._default_course()); perform public._require_course(v_course); end if;
  if length(trim(coalesce(p->>'title', ''))) < 2 then raise exception 'اكتب عنوانًا للمجموعة'; end if;
  select coalesce(array_agg(distinct l.id), '{}') into v_lessons from jsonb_array_elements_text(coalesce(p->'lessons', '[]')) x
    join lessons l on l.id = x::bigint join chapters c on c.id = l.chapter_id and c.course_id = v_course and public._num_ok(c.course_id, c.number);
  if cardinality(v_lessons) <> jsonb_array_length(coalesce(p->'lessons', '[]')) then raise exception 'بعض الدروس ليست من هذا المقرر'; end if;
  if cardinality(v_lessons) = 0 then raise exception 'اختر درسًا واحدًا على الأقل'; end if;
  select array_agg(distinct trim(x)) into v_secs from jsonb_array_elements_text(coalesce(p->'sections', '[]')) x where trim(x) <> '';
  if p_id is null then
    insert into exam_prep_sets (course_id, title, note, lesson_ids, sections, created_by)
    values (v_course, trim(p->>'title'), nullif(trim(coalesce(p->>'note', '')), ''), v_lessons, v_secs, auth.uid()) returning id into v_id;
  else
    update exam_prep_sets set title = trim(p->>'title'), note = nullif(trim(coalesce(p->>'note', '')), ''), lesson_ids = v_lessons, sections = v_secs, updated_at = now()
      where id = p_id returning id into v_id;
  end if;
  return v_id;
end $$;

create or replace function public.impact_save(p_id bigint, p jsonb, p_course bigint default null) returns bigint
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint; v_id bigint; v_items jsonb := coalesce(p->'items', '[]'::jsonb); it jsonb; v_bad text[];
begin
  perform public._require_member();
  if public.my_role() not in ('admin', 'viewer') then raise exception 'إنشاء دراسات الأثر لمالك المشروع والمعلم' using errcode = '42501'; end if;
  if p_id is not null then
    select course_id into v_course from impact_studies where id = p_id;
    if v_course is null then raise exception 'الدراسة غير موجودة' using errcode = 'P0002'; end if;
    if public.my_role() = 'viewer' and not exists (select 1 from impact_studies where id = p_id and created_by = auth.uid()) then
      raise exception 'يعدّل الدراسة من أنشأها أو مالك المشروع' using errcode = '42501'; end if;
  else v_course := coalesce(p_course, public._default_course()); end if;
  perform public._require_course(v_course);
  if coalesce(trim(p->>'title'), '') = '' then raise exception 'اكتب عنوان الدراسة' using errcode = '22023'; end if;
  if nullif(p->>'preDate', '') is null then raise exception 'تاريخ الاختبار القبلي مطلوب' using errcode = '22023'; end if;
  if nullif(p->>'postDate', '') is not null and (p->>'postDate')::date <= (p->>'preDate')::date then
    raise exception 'تاريخ البعدي بعد تاريخ القبلي' using errcode = '22023'; end if;
  if coalesce((p->>'preMax')::numeric, 0) <= 0 or coalesce((p->>'postMax')::numeric, 0) <= 0 then
    raise exception 'الدرجة العظمى لكل اختبار أكبر من صفر' using errcode = '22023'; end if;
  if jsonb_typeof(v_items) <> 'array' or jsonb_array_length(v_items) > 100 then raise exception 'أسئلة الاختبار 100 على الأكثر' using errcode = '22023'; end if;
  for it in select * from jsonb_array_elements(v_items) loop
    if coalesce((it->>'max')::numeric, 0) <= 0 then raise exception 'درجة كل سؤال أكبر من صفر' using errcode = '22023'; end if;
    if nullif(trim(it->>'objective'), '') is not null and not exists (
        select 1 from objectives o join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
        where c.course_id = v_course and public._num_ok(c.course_id, c.number) and o.code = trim(it->>'objective')) then
      v_bad := v_bad || trim(it->>'objective'); end if;
  end loop;
  if v_bad is not null then raise exception 'رموز أهداف غير موجودة في المقرر: %', array_to_string(v_bad, '، ') using errcode = '22023'; end if;
  v_items := (select coalesce(jsonb_agg(jsonb_build_object('max', (e->>'max')::numeric, 'objective', nullif(trim(e->>'objective'), ''))), '[]')
              from jsonb_array_elements(v_items) e);
  if p_id is null then
    insert into impact_studies (course_id, title, note, pre_date, post_date, pre_max, post_max, same_test, items, created_by)
    values (v_course, trim(p->>'title'), nullif(trim(p->>'note'), ''), (p->>'preDate')::date, nullif(p->>'postDate', '')::date,
      (p->>'preMax')::numeric, (p->>'postMax')::numeric, coalesce((p->>'sameTest')::boolean, true), v_items, auth.uid())
    returning id into v_id;
  else
    -- تغيير عدد الأسئلة يُبطل درجات الأسئلة المدخلة سابقًا (تبقى المجاميع)
    update impact_scores set pre_items = null, post_items = null
      where study_id = p_id and jsonb_array_length(v_items) <> (select jsonb_array_length(items) from impact_studies where id = p_id);
    update impact_studies set title = trim(p->>'title'), note = nullif(trim(p->>'note'), ''), pre_date = (p->>'preDate')::date,
      post_date = nullif(p->>'postDate', '')::date, pre_max = (p->>'preMax')::numeric, post_max = (p->>'postMax')::numeric,
      same_test = coalesce((p->>'sameTest')::boolean, true), items = v_items, updated_at = now() where id = p_id;
    v_id := p_id;
  end if;
  return v_id;
end $$;

create or replace function public.impact_list(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  if public.my_role() not in ('admin', 'viewer', 'reviewer', 'supervisor', 'principal') then raise exception 'لا تملك صلاحية عرض قياس الأثر' using errcode = '42501'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'title', s.title, 'preDate', s.pre_date, 'postDate', s.post_date,
      'items', jsonb_array_length(s.items), 'updatedAt', s.updated_at,
      'mine', s.created_by = auth.uid(),
      'nPre', (select count(*) from impact_scores x where x.study_id = s.id and x.pre is not null and public._visible_student(x.user_id)),
      'nPost', (select count(*) from impact_scores x where x.study_id = s.id and x.post is not null and public._visible_student(x.user_id)),
      'nPaired', (select count(*) from impact_scores x where x.study_id = s.id and x.pre is not null and x.post is not null and public._visible_student(x.user_id)))
    order by s.pre_date desc, s.id desc), '[]')
    from impact_studies s where s.course_id = v_course and public._impact_ok(s));
end $$;

create or replace function public._impact_study(p_id bigint, p_manage boolean) returns public.impact_studies
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare s public.impact_studies; r text := public.my_role();
begin
  perform public._require_member();
  select * into s from impact_studies where id = p_id;
  if not found or not public._impact_ok(s) then raise exception 'الدراسة غير موجودة' using errcode = 'P0002'; end if;
  perform public._require_course(s.course_id);
  if p_manage and r not in ('admin', 'viewer') then raise exception 'إدخال بيانات قياس الأثر لمالك المشروع والمعلم' using errcode = '42501'; end if;
  if not p_manage and r not in ('admin', 'viewer', 'reviewer', 'supervisor', 'principal') then raise exception 'لا تملك صلاحية عرض قياس الأثر' using errcode = '42501'; end if;
  return s;
end $$;

create or replace function public.impact_get(p_id bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare s public.impact_studies; v_named boolean; v_from timestamptz; v_to timestamptz;
begin
  s := public._impact_study(p_id, false);
  v_named := public.my_role() in ('admin', 'viewer', 'reviewer');
  v_from := (s.pre_date::timestamp at time zone 'Asia/Riyadh');
  v_to := coalesce((s.post_date::timestamp at time zone 'Asia/Riyadh'), now());
  return (with stu as (
      select p.user_id, p.display_name, p.section, split_part(u.email, '@', 1) username
      from course_enrollments e join profiles p on p.user_id = e.user_id and p.role = 'student' join auth.users u on u.id = p.user_id
      where e.course_id = s.course_id and public._visible_student(p.user_id)
      union
      select p.user_id, p.display_name, p.section, split_part(u.email, '@', 1)
      from impact_scores x join profiles p on p.user_id = x.user_id join auth.users u on u.id = p.user_id
      where x.study_id = p_id and public._visible_student(p.user_id)),
    cq as (select q.id, o.code from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
           join chapters c on c.id = l.chapter_id where c.course_id = s.course_id and public._num_ok(c.course_id, c.number)),
    raw as (select ps.user_id, a.question_id, cq.code, a.correct, a.answered_at,
              extract(epoch from (a.answered_at - coalesce(lag(a.answered_at) over (partition by a.session_id order by a.answered_at), ps.created_at))) secs
            from practice_answers a join practice_sessions ps on ps.id = a.session_id join cq on cq.id = a.question_id
            where ps.user_id in (select user_id from stu)),
    first as (select * from (select r.*, row_number() over (partition by r.user_id, r.question_id order by r.answered_at) rn from raw r) z where rn = 1),
    win as (select f.*, f.answered_at >= v_from and f.answered_at < v_to inw, f.answered_at < v_from bef from first f),
    us as (select w.user_id,
             count(*) filter (where w.inw)::int attempts,
             count(*) filter (where w.inw and w.secs >= 3)::int valid,
             count(*) filter (where w.inw and w.secs >= 3 and w.correct)::int correct,
             count(*) filter (where w.inw and w.secs < 3)::int rushed,
             count(distinct (w.answered_at at time zone 'Asia/Riyadh')::date) filter (where w.inw and w.secs >= 3)::int days,
             count(*) filter (where w.bef and w.secs >= 3)::int before
           from win w group by 1),
    ob as (select w.user_id, jsonb_object_agg(w.code, w.n) m from (select user_id, code, count(*) n from win where inw and secs >= 3
                 and code in (select e->>'objective' from jsonb_array_elements(s.items) e) group by 1, 2) w group by 1)
    select jsonb_build_object(
      'study', jsonb_build_object('id', s.id, 'courseId', s.course_id, 'title', s.title, 'note', s.note, 'preDate', s.pre_date, 'postDate', s.post_date,
        'preMax', s.pre_max, 'postMax', s.post_max, 'sameTest', s.same_test, 'items', s.items,
        'mine', s.created_by = auth.uid(), 'canEdit', public.my_role() = 'admin' or (public.my_role() = 'viewer' and s.created_by = auth.uid()),
        'canImport', public.my_role() in ('admin', 'viewer'), 'named', v_named, 'usageTo', v_to),
      'objectives', (select coalesce(jsonb_object_agg(o.code, coalesce(o.approved_text, o.original_text)), '{}') from objectives o
                     where o.code in (select e->>'objective' from jsonb_array_elements(s.items) e)),
      'rows', (select coalesce(jsonb_agg(jsonb_build_object(
          'key', md5(s.id::text || st.user_id::text),
          'name', case when v_named then st.display_name end, 'username', case when v_named then st.username end,
          'section', st.section, 'pre', x.pre, 'post', x.post, 'prior', x.prior, 'preItems', to_jsonb(x.pre_items), 'postItems', to_jsonb(x.post_items),
          'usage', jsonb_build_object('attempts', coalesce(us.attempts, 0), 'valid', coalesce(us.valid, 0), 'correct', coalesce(us.correct, 0),
            'rushed', coalesce(us.rushed, 0), 'days', coalesce(us.days, 0), 'before', coalesce(us.before, 0)),
          'objUsage', coalesce(ob.m, '{}'))
        order by st.section nulls last, st.display_name), '[]')
        from stu st left join impact_scores x on x.study_id = p_id and x.user_id = st.user_id
          left join us on us.user_id = st.user_id left join ob on ob.user_id = st.user_id)));
end $$;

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
      if not public._objective_ok(v_q.objective_id) then raise exception 'البند % من مادة غير مسندة لك', v_pos; end if;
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

create or replace function public.foundation_map(p_subject smallint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_me uuid := case when v_who = 'student' then auth.uid() end;
begin
  perform public._require_tahsili_subject(p_subject);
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

create or replace function public.teacher_bank_present(p_subject smallint, p_unit int default null, p_concept text default null,
  p_order text default 'book', p_limit int default 30) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_course bigint := (select id from courses where kind = 'tahsili' order by id limit 1);
  v_lim int := least(greatest(coalesce(p_limit, 30), 1), 60);
begin
  perform public._require_tahsili_subject(p_subject);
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

create or replace function public.teacher_foundation_class(p_subject smallint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := (select id from courses where kind = 'tahsili' order by id limit 1);
begin
  perform public._require_member();
  perform public._require_course(v_course);
  perform public._require_tahsili_subject(p_subject);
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

create or replace function public.foundation_lesson(p_concept text) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_me uuid := case when v_who = 'student' then auth.uid() end;
  c foundation_concepts; l foundation_lessons; v_content jsonb; v_n int; v_ids bigint[];
begin
  select * into c from foundation_concepts where id = p_concept;
  if not found then raise exception 'المفهوم غير موجود'; end if;
  perform public._require_tahsili_subject(c.subject);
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
  perform public._require_tahsili_subject((select subject from foundation_concepts where id = p_concept));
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

create or replace function public.get_me() returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select case when auth.uid() is null then null else
    (select jsonb_build_object('id', user_id, 'username', split_part(coalesce((select u.email from auth.users u where u.id = profiles.user_id), email), '@', 1), 'displayName', display_name, 'role', role,
       'section', section, 'grade', grade, 'profileConfirmed', profile_confirmed,
       -- الإيقاف المؤقت لحسابات الطلاب: السبب ووقته (للطالب فقط، وفارغ حين لا إيقاف)
       'paused', case when role = 'student' then (select jsonb_build_object('reason', sp.reason, 'at', sp.paused_at) from student_pause sp where sp.active) end,
       -- مقررات الطالب المسندة (الجاهزة) لعرضها في الترويسة
       'courses', (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'code', c.code, 'grade', c.grade, 'term', c.term, 'kind', c.kind, 'subjectId', c.subject_id) order by c.sort_order), '[]')
         from course_enrollments e join courses c on c.id = e.course_id and c.status = 'ready' where e.user_id = profiles.user_id),
       'scope', case when role in ('reviewer', 'supervisor') then (select coalesce(jsonb_agg(s.subject_id order by s.subject_id), '[]') from staff_subjects s where s.user_id = profiles.user_id) end,
       -- مواد التحصيلي المسندة للمعلم (أرقامها في البرنامج)؛ فارغ = المواد كلها
       'tahsili', case when role = 'viewer' then to_jsonb(public._tahsili_scope()) end)
     from profiles where user_id = auth.uid()) end
$$;

create or replace function public.admin_get_teacher(p_id uuid) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if not exists (select 1 from profiles where user_id = p_id and role = 'viewer') then raise exception 'الحساب ليس حساب معلم'; end if;
  return jsonb_build_object(
    'tahsili', (select coalesce(jsonb_agg(number order by number), '[]') from teacher_tahsili_subjects where teacher_id = p_id),
    'courses', (select coalesce(jsonb_agg(course_id order by course_id), '[]') from teacher_courses where teacher_id = p_id),
    'students', (select coalesce(jsonb_agg(student_id), '[]') from teacher_students where teacher_id = p_id));
end $$;

create or replace function public.admin_list_staff() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', pr.user_id, 'username', split_part(u.email, '@', 1), 'name', pr.display_name,
      'role', pr.role, 'createdAt', pr.created_at, 'lastSignIn', u.last_sign_in_at, 'self', pr.user_id = auth.uid(),
      'assignedCourses', case when pr.role = 'viewer' then (select count(*) from teacher_courses t where t.teacher_id = pr.user_id) end,
      'assignedStudents', case when pr.role = 'viewer' then (select count(*) from teacher_students t where t.teacher_id = pr.user_id) end,
      'tahsili', case when pr.role = 'viewer' and exists (select 1 from teacher_courses t join courses k on k.id = t.course_id and k.kind = 'tahsili' where t.teacher_id = pr.user_id)
        then (select coalesce(jsonb_agg(x.number order by x.number), '[]') from teacher_tahsili_subjects x where x.teacher_id = pr.user_id) end,
      'subjects', case when pr.role in ('reviewer', 'supervisor') then (select coalesce(jsonb_agg(s.subject_id order by s.subject_id), '[]') from staff_subjects s where s.user_id = pr.user_id) end)
      order by case pr.role when 'admin' then 0 when 'reviewer' then 1 when 'supervisor' then 2 when 'principal' then 3 when 'viewer' then 4 else 5 end, pr.display_name), '[]')
    from profiles pr join auth.users u on u.id = pr.user_id
    where pr.role in ('admin', 'reviewer', 'viewer', 'supervisor', 'principal') or (pr.role = 'pending' and (pr.staff or not pr.managed)));
end $$;

revoke all on function public._tahsili_scope(), public._require_tahsili_subject(int), public._impact_ok(public.impact_studies) from public, anon, authenticated;
revoke all on function public._num_ok(bigint, int), public._lesson_ok(bigint), public._objective_ok(bigint) from public, anon;
grant execute on function public._num_ok(bigint, int), public._lesson_ok(bigint), public._objective_ok(bigint) to authenticated;
revoke all on function public.admin_set_teacher(uuid, bigint[], uuid[], smallint[]) from public, anon;
grant execute on function public.admin_set_teacher(uuid, bigint[], uuid[], smallint[]) to authenticated;
