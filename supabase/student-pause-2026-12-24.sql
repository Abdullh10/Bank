-- =====================================================================
-- 2026-12-24: علامة «نخبة» في تقدم الطلاب، والإيقاف المؤقت لحسابات الطلاب كلهم بزر واحد مع ذكر السبب
-- 1) teacher_training_quality: أُضيف elite لكل طالب (من حلّ 80% من أسئلة المقرر المعتمدة؛ الحساب نفسه في قائمة التميّز).
-- 2) student_pause: صف واحد (موقوف؟ والسبب ومتى ومن). المالك فقط يوقف ويعيد التفعيل، والسبب مطلوب ويظهر للطالب.
--    • الإيقاف مستقل عن حالة كل حساب: من أوقفه المالك منفردًا («موقوف» في قائمة الطلاب) يبقى موقوفًا بعد إعادة التفعيل.
--    • يُفرض في قاعدة البيانات: كل دوال الطالب تمر بـ _require_student أو _foundation_who، فتُرفض حتى في صفحة مفتوحة من قبل.
--    • لا يُحذف شيء: سجل التدريب والنقاط والرسائل تبقى، ولا يتأثر حساب المعلم ولا غيره من الفريق.
-- آمن للتكرار، وإعادة تنفيذه لا تغيّر حالة الإيقاف القائمة.
-- =====================================================================
create or replace function public.teacher_training_quality(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course()); v_ids uuid[];
begin
  perform public._require_member();
  perform public._require_course(v_course);
  if public.my_role() not in ('admin', 'viewer', 'reviewer') then raise exception 'للمعلم ومالك المشروع' using errcode = '42501'; end if;
  select array_agg(e.user_id) into v_ids from course_enrollments e join profiles p on p.user_id = e.user_id
    where e.course_id = v_course and p.role = 'student' and public._visible_student(e.user_id);
  return (select coalesce(jsonb_agg(jsonb_build_object('username', split_part(u.email, '@', 1), 'score', r.score, 'valid', r.valid, 'attempts', r.attempts,
      'accuracy', case when r.valid > 0 then round(100.0 * r.correct / r.valid) end, 'fastPct', case when r.attempts > 0 then round(100.0 * r.rushed / r.attempts) end,
      'activeDays', r.days_any, 'elite', r.elite,
      -- يحتاج متابعة: إجابات سريعة جدًا، أو نسبة صحة قريبة من التخمين (_guess_floor: 40% لثلاثة بدائل، 30% لأربعة)
      'quality', case when r.attempts >= 10 and 100.0 * r.rushed / r.attempts > 40 then 'watch'
                      when r.valid >= 30 and 100.0 * r.correct / r.valid <= public._guess_floor(v_course) then 'watch'
                      when r.valid >= 30 then 'serious' else 'low' end)), '[]')
    from public._rank_rows(v_course, coalesce(v_ids, '{}')) r join auth.users u on u.id = r.user_id);
end $$;

create table if not exists public.student_pause (
  id int primary key default 1 check (id = 1),
  active boolean not null default false,
  reason text,
  paused_at timestamptz,
  paused_by uuid,
  check (not active or length(trim(coalesce(reason, ''))) >= 3)
);
insert into public.student_pause (id) values (1) on conflict (id) do nothing;
alter table public.student_pause enable row level security;
-- لا قراءة ولا كتابة مباشرة؛ كل شيء عبر الدوال أدناه.
revoke all on public.student_pause from anon, authenticated;

-- الرمز PT403 يميّز الإيقاف المؤقت عن بقية الأخطاء، فتعرض الواجهة شاشة السبب
create or replace function public._check_student_pause() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_reason text;
begin
  select reason into v_reason from public.student_pause where active;
  if found then raise exception 'حسابات الطلاب موقوفة مؤقتًا. السبب: %', v_reason using errcode = 'PT403'; end if;
end $$;

create or replace function public._require_student() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if not public.is_student() then raise exception 'هذه الصفحة لحسابات الطلاب' using errcode = '42501'; end if;
  perform public._check_student_pause();
end $$;

create or replace function public._foundation_who() returns text
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if public.is_student() then
    perform public._check_student_pause();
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
       'scope', case when role in ('reviewer', 'supervisor') then (select coalesce(jsonb_agg(s.subject_id order by s.subject_id), '[]') from staff_subjects s where s.user_id = profiles.user_id) end)
     from profiles where user_id = auth.uid()) end
$$;

create or replace function public.admin_get_student_pause() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select jsonb_build_object('active', sp.active, 'reason', sp.reason, 'at', sp.paused_at,
      'by', (select display_name from profiles where user_id = sp.paused_by),
      'students', (select count(*) from profiles where role = 'student' and managed))
    from student_pause sp where sp.id = 1);
end $$;

-- إيقاف (أو تعديل سبب إيقاف قائم) وإعادة تفعيل
create or replace function public.admin_set_student_pause(p_active boolean, p_reason text default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare sp public.student_pause; v_reason text := nullif(trim(coalesce(p_reason, '')), '');
begin
  perform public._require_admin();
  if p_active is null then raise exception 'حدد الإيقاف أو إعادة التفعيل'; end if;
  select * into sp from student_pause where id = 1 for update;
  if p_active then
    if v_reason is null or length(v_reason) < 3 then raise exception 'اكتب سبب الإيقاف؛ سيظهر للطلاب'; end if;
    if length(v_reason) > 300 then raise exception 'السبب طويل؛ الحد 300 حرف'; end if;
    update student_pause set active = true, reason = v_reason,
      paused_at = case when sp.active then sp.paused_at else now() end, paused_by = auth.uid() where id = 1;
    if not sp.active or sp.reason is distinct from v_reason then
      perform public._log('students', 1, case when sp.active then 'pause_reason' else 'pause_all' end, null, null, v_reason);
    end if;
  elsif sp.active then
    update student_pause set active = false, paused_by = auth.uid() where id = 1;
    perform public._log('students', 1, 'resume_all', jsonb_build_object('reason', sp.reason, 'since', sp.paused_at), null, null);
  end if;
  return public.admin_get_student_pause();
end $$;

revoke all on function public._check_student_pause(), public._require_student(), public._foundation_who() from public, anon, authenticated;
revoke all on function public.admin_get_student_pause(), public.admin_set_student_pause(boolean, text), public.teacher_training_quality(bigint) from public, anon;
grant execute on function public.admin_get_student_pause(), public.admin_set_student_pause(boolean, text), public.teacher_training_quality(bigint) to authenticated;
grant execute on function public.get_me() to anon, authenticated;
