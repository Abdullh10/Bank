-- لوحة المؤشرات: «المتميزون» — أفضل 3 طلاب في كل شعبة، وطلاب «النخبة» (2026-12-07)
-- الترتيب نفسه الذي يراه الطالب في قائمة التميّز (student_leaderboard): النقاط ثم نسبة الصحة ثم أيام التدريب،
-- ولا يدخل الترتيب إلا المؤهل (30 إجابة محتسبة فأكثر، 3 أيام تدريب فأكثر، والإجابات السريعة جدًا ≤ 40%).
-- الأسماء تظهر للمالك والمراجع والمعلم (طلابه المسندون فقط عبر _visible_student)؛
-- المشرف التربوي ومدير المدرسة يرون لوحة المؤشرات دون أسماء، فلا تُتاح لهم هذه الدالة.
create or replace function public.dashboard_honors(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course()); v_ids uuid[];
begin
  perform public._require_member();
  perform public._require_course(v_course);
  if public.my_role() not in ('admin', 'viewer', 'reviewer') then raise exception 'للمعلم والمراجع ومالك المشروع' using errcode = '42501'; end if;
  select array_agg(e.user_id) into v_ids from course_enrollments e join profiles p on p.user_id = e.user_id
    where e.course_id = v_course and p.role = 'student' and public._visible_student(e.user_id);
  return (with rws as materialized (
      select r.*, nullif(trim(p.section), '') sec, trim(regexp_replace(p.display_name, '\s+', ' ', 'g')) nm,
        (r.valid >= 30 and r.days_any >= 3 and (r.attempts = 0 or 100.0 * r.rushed / r.attempts <= 40)) elig
      from public._rank_rows(v_course, coalesce(v_ids, '{}')) r join public.profiles p on p.user_id = r.user_id),
    ranked as materialized (
      select w.*, case when w.elig and w.sec is not null then row_number() over (partition by w.sec, w.elig
        order by w.score desc, (w.correct::numeric / nullif(w.valid, 0)) desc nulls last, w.days_any desc, w.user_id) end rnk
      from rws w),
    secs as (select sec, count(*)::int students, (count(*) filter (where elig))::int eligible, (count(*) filter (where elite))::int elite
             from ranked where sec is not null group by sec)
    select jsonb_build_object(
      'courseId', v_course,
      'sections', (select coalesce(jsonb_agg(jsonb_build_object('section', s.sec, 'students', s.students, 'eligible', s.eligible, 'elite', s.elite,
          'top', (select coalesce(jsonb_agg(jsonb_build_object('rank', x.rnk, 'name', x.nm, 'score', x.score, 'elite', x.elite,
                    'accuracy', case when x.valid > 0 then round(100.0 * x.correct / x.valid) end, 'days', x.days_any) order by x.rnk), '[]')
                  from ranked x where x.sec = s.sec and x.rnk <= 3))
        order by s.sec), '[]') from secs s),
      'elite', (select coalesce(jsonb_agg(jsonb_build_object('name', x.nm, 'section', x.sec, 'score', x.score, 'have', x.elite_have, 'need', x.elite_need,
          'bonus', x.elite_bonus) order by x.sec nulls last, x.score desc, x.nm), '[]') from ranked x where x.elite),
      'eliteNeed', (select max(elite_need) from ranked)));
end $$;
revoke execute on function public.dashboard_honors(bigint) from anon, public;
grant execute on function public.dashboard_honors(bigint) to authenticated;
