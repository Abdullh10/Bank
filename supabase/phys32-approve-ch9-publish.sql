-- اعتماد الفصل 9 وإتاحة مقرر فيزياء 3-2 (المقرر 104) بقرار مالك المشروع (2026-12-12). آمن للتكرار.
-- يظهر المقرر بعد الإتاحة للمعلم المسند إليه فقط، وللطالب المسجَّل فيه فقط.

-- 1) اعتماد الفصل 9
with done as (
  update public.questions q set status = 'approved', reviewed_at = now(),
         reviewed_by = (select user_id from public.profiles where role = 'admin' order by user_id limit 1)
  from public.question_answers a, public.objectives o, public.lessons l, public.chapters ch
  where a.question_id = q.id and o.id = q.objective_id and l.id = o.lesson_id and ch.id = l.chapter_id
    and ch.course_id = 104 and ch.number in (9) and q.status = 'generated' and not q.excluded
    and coalesce((a.auto_check->>'passed')::boolean, false)
  returning q.id)
insert into public.revisions (entity, entity_id, action, before_json, after_json, note, user_id, user_name)
select 'question', d.id, 'status', '{"status": "generated"}'::jsonb, '{"status": "approved"}'::jsonb,
       'اعتماد مالك المشروع لأسئلة فيزياء 3-2 (الفصل 9) بعد التحقق المستقل (2026-12-12)',
       p.user_id, p.display_name
from done d left join lateral (select user_id, display_name from public.profiles where role = 'admin' order by user_id limit 1) p on true;

-- 2) الإتاحة
update public.courses set status = 'ready' where id = 104 and code = 'فيزياء 3-2' returning id, code, status;

-- التحقق: يجب أن يكون الناتج approved في الفصول 1–9: 290، 240، 340، 260، 260، 200، 470، 340، 400، ولا generated
select ch.number as chapter, q.status, count(*) from public.questions q join public.objectives o on o.id = q.objective_id
  join public.lessons l on l.id = o.lesson_id join public.chapters ch on ch.id = l.chapter_id
where ch.course_id = 104 group by 1, 2 order by 1, 2;
