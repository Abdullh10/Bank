-- =====================================================================
-- 2026-12-17: «الترتيب في الشعبة» في صفحة تقدم الطلاب (للمعلم والمراجع ومالك المشروع)
-- الترتيب نفسه الذي يراه الطالب في قائمة التميّز (student_leaderboard):
--   النقاط ثم نسبة الصحة ثم أيام التدريب، بين كل طلاب الشعبة المسجلين في المقرر،
--   ولا يدخل الترتيب إلا المؤهل (30 إجابة محتسبة فأكثر، 3 أيام تدريب فأكثر، والإجابات السريعة جدًا ≤ 40%).
-- تُعاد صفوف الطلاب الذين يراهم الحساب فقط (المعلم: طلابه المسندون عبر _visible_student)،
-- لكن الترتيب يُحسب بين كل طلاب الشعبة حتى يطابق ما يراه الطالب نفسه.
-- دالة قراءة فقط: لا تغيير في الجداول ولا في البيانات. آمن للتكرار.
-- =====================================================================
create or replace function public.teacher_section_ranks(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course()); v_vis uuid[]; v_ids uuid[];
begin
  perform public._require_member();
  perform public._require_course(v_course);
  if public.my_role() not in ('admin', 'viewer', 'reviewer') then raise exception 'للمعلم والمراجع ومالك المشروع' using errcode = '42501'; end if;
  select array_agg(e.user_id) into v_vis from course_enrollments e join profiles p on p.user_id = e.user_id
    where e.course_id = v_course and p.role = 'student' and public._visible_student(e.user_id);
  -- كل طلاب الشعب التي فيها طالب ظاهر للحساب (وإن لم يكونوا مسندين له)، لأن الترتيب داخل الشعبة كاملة
  select array_agg(e.user_id) into v_ids from course_enrollments e join profiles p on p.user_id = e.user_id
    where e.course_id = v_course and p.role = 'student' and nullif(trim(p.section), '') is not null
      and trim(p.section) in (select trim(p2.section) from profiles p2 where p2.user_id = any(coalesce(v_vis, '{}')));
  return (with rws as materialized (
      select r.*, trim(p.section) sec,
        (r.valid >= 30 and r.days_any >= 3 and (r.attempts = 0 or 100.0 * r.rushed / r.attempts <= 40)) elig
      from public._rank_rows(v_course, coalesce(v_ids, '{}')) r join public.profiles p on p.user_id = r.user_id),
    ranked as materialized (
      select w.*, case when w.elig then row_number() over (partition by w.sec, w.elig
        order by w.score desc, (w.correct::numeric / nullif(w.valid, 0)) desc nulls last, w.days_any desc, w.user_id) end rnk
      from rws w),
    secs as (select sec, count(*)::int students, (count(*) filter (where elig))::int eligible from ranked group by sec)
    select coalesce(jsonb_agg(jsonb_build_object('username', split_part(u.email, '@', 1), 'section', x.sec,
        'rank', x.rnk, 'of', s.eligible, 'classSize', s.students, 'score', x.score,
        'needValid', greatest(0, 30 - x.valid), 'needDays', greatest(0, 3 - x.days_any),
        'fast', x.attempts > 0 and 100.0 * x.rushed / x.attempts > 40) order by x.sec, x.rnk nulls last), '[]')
    from ranked x join secs s on s.sec = x.sec join auth.users u on u.id = x.user_id
    where x.user_id = any(coalesce(v_vis, '{}')));
end $$;
revoke execute on function public.teacher_section_ranks(bigint) from anon, public;
grant execute on function public.teacher_section_ranks(bigint) to authenticated;
