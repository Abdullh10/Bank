-- =====================================================================
-- منصة بنك أسئلة كيمياء 2-1 — هيكل قاعدة البيانات على Supabase
-- يُنفذ مرة واحدة في SQL Editor قبل ملفات البيانات (seed).
-- الأمان: القراءة العامة للبنية والأسئلة دون إجابات؛ الإجابات للمسجلين فقط؛
-- كل التعديلات عبر دوال محمية تتحقق من الدور وتسجل في سجل التعديلات.
-- =====================================================================

-- ---------- الأدوار والملفات الشخصية ----------
create table if not exists public.profiles (
  user_id uuid primary key references auth.users(id) on delete cascade,
  email text,
  display_name text not null default '',
  -- كل حساب جديد «بانتظار التفعيل» ولا يرى الإجابات حتى يحدد المشرف دوره (حماية لو بقي التسجيل الذاتي مفعّلًا).
  role text not null default 'pending' check (role in ('admin', 'reviewer', 'viewer', 'supervisor', 'principal', 'student', 'pending')),
  created_at timestamptz not null default now()
);

alter table public.profiles add column if not exists section text;
alter table public.profiles add column if not exists grade text;
-- حساب طالب أنشأه المشرف (لا حساب سجّل نفسه): وحده يظهر في «حسابات الطلاب» ويمكن إدارته
alter table public.profiles add column if not exists managed boolean not null default false;
update public.profiles set managed = true where role = 'student' and not managed;
alter table public.profiles add column if not exists profile_confirmed boolean not null default false;
alter table public.profiles alter column role set default 'pending';
alter table public.profiles drop constraint if exists profiles_role_check;
alter table public.profiles add constraint profiles_role_check check (role in ('admin', 'reviewer', 'viewer', 'supervisor', 'principal', 'student', 'pending'));

-- كل مستخدم جديد في Authentication يحصل على ملف بدور «بانتظار التفعيل».
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  insert into public.profiles (user_id, email, display_name)
  values (new.id, new.email, coalesce(new.raw_user_meta_data->>'display_name', split_part(new.email, '@', 1)))
  on conflict (user_id) do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

create or replace function public.my_role() returns text
language sql stable security definer set search_path = public, pg_temp as $$
  select role from public.profiles where user_id = auth.uid()
$$;
create or replace function public.is_reviewer() returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select role in ('reviewer', 'admin') from public.profiles where user_id = auth.uid()), false)
$$;
create or replace function public.is_member() returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select exists (select 1 from public.profiles where user_id = auth.uid() and role in ('viewer', 'reviewer', 'supervisor', 'principal', 'admin'))
$$;
-- الأدوار (2026-10-13):
--   admin      مالك المشروع: كل شيء، وتعديل المحتوى، وإدارة الحسابات.
--   reviewer   مراجع علمي: اعتماد الأهداف والأسئلة وإعادتها، وكتابة الملاحظات؛ لا يعدّل نص المحتوى.
--   viewer     معلم: اطلاع وإنشاء اختبارات ومتابعة تقدم الطلاب.
--   supervisor مشرف تربوي: اطلاع على الأهداف والأسئلة وإنشاء اختبارات ولوحة المؤشرات؛ دون تعديل ولا أسماء طلاب.
--   principal  مدير المدرسة: اطلاع على الأسئلة ولوحة المؤشرات فقط.
create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select role = 'admin' from public.profiles where user_id = auth.uid()), false)
$$;

-- ---------- البنية ----------
create table if not exists public.courses (
  id bigint primary key,
  code text not null unique,
  title text not null,
  subject text not null,
  grade text not null,
  term text not null,
  country text not null,
  structure_source text,
  content_source text
);
-- تعدد المقررات (2026-10-13): حالة المقرر وترتيبه في صفحة المقررات
alter table public.courses add column if not exists status text not null default 'ready';
alter table public.courses add column if not exists sort_order int not null default 100;
alter table public.courses add column if not exists eta text;
alter table public.courses drop constraint if exists courses_status_check;
alter table public.courses add constraint courses_status_check check (status in ('ready', 'preparing'));
-- نوع المقرر (2026-10-29): مقرر دراسي، أو «الاستعداد للتحصيلي» (فصوله المواد الأربع ودروسه وحداتها، وأسئلته بأربعة بدائل دائمًا)
alter table public.courses add column if not exists kind text not null default 'course';
alter table public.courses drop constraint if exists courses_kind_check;
alter table public.courses add constraint courses_kind_check check (kind in ('course', 'tahsili'));
update public.courses set sort_order = 20 where id = 1 and sort_order = 100;
insert into public.courses (id, code, title, subject, grade, term, country, status, sort_order) values
  (2, 'كيمياء 1', 'الكيمياء 1', 'الكيمياء', 'الأول الثانوي', 'الأول', 'السعودية', 'preparing', 10),
  (3, 'كيمياء 2-2', 'الكيمياء 2-2', 'الكيمياء', 'الثاني الثانوي', 'الثاني', 'السعودية', 'preparing', 30),
  (4, 'كيمياء 3', 'الكيمياء 3', 'الكيمياء', 'الثالث الثانوي', 'الأول', 'السعودية', 'preparing', 40)
on conflict (id) do nothing;

-- المقرر الافتراضي: أول مقرر جاهز في الترتيب (تستعمله الدوال حين لا يُحدد مقرر، فتبقى الواجهة القديمة تعمل)
create or replace function public._default_course() returns bigint
language sql stable security definer set search_path = public, pg_temp as $$
  select id from public.courses order by (status = 'ready') desc, sort_order, id limit 1
$$;

-- إسناد المقررات للطلاب: الطالب يتدرب على المقررات المسندة له فقط
create table if not exists public.course_enrollments (
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  course_id bigint not null references public.courses(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (user_id, course_id)
);
create index if not exists idx_enroll_course on public.course_enrollments(course_id);
alter table public.course_enrollments enable row level security;
revoke all on public.course_enrollments from anon, authenticated;
-- مرة واحدة: الطلاب الحاليون كلهم في كيمياء 2-1 (لا يتكرر بعد أول إسناد)
insert into public.course_enrollments (user_id, course_id)
  select p.user_id, 1 from public.profiles p
  where p.role = 'student' and exists (select 1 from public.courses where id = 1)
    and not exists (select 1 from public.course_enrollments)
on conflict do nothing;

create table if not exists public.chapters (
  id bigint primary key,
  course_id bigint not null references public.courses(id) on delete cascade,
  number int not null,
  title text not null,
  description text,
  unique (course_id, number)
);

create table if not exists public.lessons (
  id bigint primary key,
  chapter_id bigint not null references public.chapters(id) on delete cascade,
  number int not null,
  title text not null,
  summary text,
  source_note text,
  unique (chapter_id, number)
);

-- الهدف الأصلي لا يُعدّل: الصياغة المقترحة والمعتمدة في حقول مستقلة.
create table if not exists public.objectives (
  id bigint primary key,
  lesson_id bigint not null references public.lessons(id) on delete cascade,
  code text not null unique,
  original_code text,
  number int not null,
  original_text text not null,
  proposed_text text,
  split_into jsonb not null default '[]',
  approved_text text,
  revision_reason text,
  revision_type text,
  ai_review_status text,
  thinking_level text,
  knowledge_type text,
  concepts jsonb not null default '[]',
  source_page int,
  memo_pages jsonb not null default '[]',
  memo_coverage text,
  memo_note text,
  duplicate_of text,
  review_status text not null default 'pending' check (review_status in ('pending', 'approved', 'returned')),
  reviewed_by uuid,
  reviewed_at timestamptz,
  required_mcq int not null default 7,
  required_essay int not null default 3
);

create table if not exists public.supplements (
  objective_id bigint primary key references public.objectives(id) on delete cascade,
  memo_basis text,
  supplement text not null,
  key_points jsonb not null default '[]',
  misconceptions jsonb not null default '[]',
  scientific_notes text,
  confidence text,
  origin text not null default 'ai_agent',
  review_status text not null default 'pending' check (review_status in ('pending', 'approved', 'returned'))
);

-- الأسئلة: الحقول العامة هنا، والإجابات في جدول منفصل محمي.
create table if not exists public.questions (
  id bigint generated by default as identity primary key,
  objective_id bigint not null references public.objectives(id) on delete cascade,
  type text not null check (type in ('mcq', 'essay')),
  number int not null,
  stem text not null,
  stimulus jsonb,
  options jsonb,
  thinking_level text,
  question_kind text,
  difficulty text check (difficulty in ('سهل', 'متوسط', 'صعب')),
  source_ref text,
  status text not null default 'generated' check (status in ('generated', 'in_review', 'needs_revision', 'approved')),
  excluded boolean not null default false,
  origin text not null default 'ai_generated',
  reviewed_by uuid,
  reviewed_at timestamptz,
  updated_at timestamptz not null default now()
);
-- صور السؤال (2026-10-28): مصفوفة [{src, alt}] حتى 4 صور، تُعرض بعد نص السؤال.
--   src: مسار ثابت في الموقع (qimg/…) أو ملف في مخزن Supabase «question-media». يُتحقق منه في _validate_question.
alter table public.questions add column if not exists images jsonb;
-- سنة ورود السؤال في اختبار التحصيل الدراسي (2026-10-29): لأسئلة التجميعات، وتظهر للطالب. فارغة إن لم تُعرف السنة.
alter table public.questions add column if not exists exam_year smallint;
alter table public.questions drop constraint if exists questions_exam_year_check;
alter table public.questions add constraint questions_exam_year_check check (exam_year is null or exam_year between 2000 and 2100);
create index if not exists idx_q_obj on public.questions(objective_id);

create table if not exists public.question_answers (
  question_id bigint primary key references public.questions(id) on delete cascade,
  correct_index int,
  explanation text,
  distractor_notes jsonb,
  model_answer text,
  answer_elements jsonb,
  solution_steps jsonb,
  marks jsonb,
  rubric jsonb,
  common_errors jsonb,
  auto_check jsonb,
  reviewer_notes text
);

create table if not exists public.revisions (
  id bigint generated by default as identity primary key,
  entity text not null,
  entity_id bigint not null,
  action text not null,
  before_json jsonb,
  after_json jsonb,
  note text,
  user_id uuid,
  user_name text,
  at timestamptz not null default now()
);
create index if not exists idx_rev_entity on public.revisions(entity, entity_id);

-- ---------- أمان مستوى الصفوف ----------
-- (الوصول للمحتوى كله مقصور على الحسابات المفعّلة: viewer و reviewer و admin)
alter table public.profiles enable row level security;
alter table public.courses enable row level security;
alter table public.chapters enable row level security;
alter table public.lessons enable row level security;
alter table public.objectives enable row level security;
alter table public.supplements enable row level security;
alter table public.questions enable row level security;
alter table public.question_answers enable row level security;
alter table public.revisions enable row level security;

drop policy if exists profiles_self on public.profiles;
create policy profiles_self on public.profiles for select to authenticated using (user_id = auth.uid() or public.is_reviewer());

drop policy if exists courses_read on public.courses;
create policy courses_read on public.courses for select to authenticated using (public.is_member());
drop policy if exists chapters_read on public.chapters;
create policy chapters_read on public.chapters for select to authenticated using (public.is_member());
drop policy if exists lessons_read on public.lessons;
create policy lessons_read on public.lessons for select to authenticated using (public.is_member());
drop policy if exists objectives_read on public.objectives;
create policy objectives_read on public.objectives for select to authenticated using (public.is_member());
drop policy if exists supplements_read on public.supplements;
create policy supplements_read on public.supplements for select to authenticated using (public.is_member());
-- الأسئلة المستبعدة لا يراها إلا المراجع
drop policy if exists questions_read on public.questions;
create policy questions_read on public.questions for select to authenticated using (public.is_member() and (not excluded or public.is_reviewer()));
-- الإجابات للمستخدمين المسجلين فقط (المعلمون والمراجعون)
drop policy if exists answers_read on public.question_answers;
create policy answers_read on public.question_answers for select to authenticated using (public.is_member());
drop policy if exists revisions_read on public.revisions;
create policy revisions_read on public.revisions for select to authenticated using (public.is_reviewer());

-- لا توجد سياسات insert/update/delete: الكتابة المباشرة ممنوعة، وتتم عبر الدوال أدناه فقط.
revoke all on all tables in schema public from anon, authenticated;
grant usage on schema public to anon, authenticated;
-- المنصة مغلقة: لا يقرأ البيانات إلا حساب مفعّل؛ الزائر (anon) لا يملك أي صلاحية قراءة.
grant select on public.courses, public.chapters, public.lessons, public.objectives, public.supplements, public.questions to authenticated;
grant select on public.question_answers, public.revisions, public.profiles to authenticated;

-- ---------- دوال مساعدة ----------
create or replace function public._log(p_entity text, p_id bigint, p_action text, p_before jsonb, p_after jsonb, p_note text)
returns void language sql security definer set search_path = public, pg_temp as $$
  insert into public.revisions (entity, entity_id, action, before_json, after_json, note, user_id, user_name)
  values (p_entity, p_id, p_action, p_before, p_after, nullif(trim(coalesce(p_note, '')), ''), auth.uid(),
          (select display_name from public.profiles where user_id = auth.uid()));
$$;

create or replace function public._require_reviewer() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if not public.is_reviewer() then raise exception 'لا تملك صلاحية تنفيذ هذا الإجراء' using errcode = '42501'; end if;
end $$;

create or replace function public._require_admin() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if not public.is_admin() then raise exception 'تعديل المحتوى لمالك المشروع فقط؛ اكتب ملاحظتك بدلًا من ذلك' using errcode = '42501'; end if;
end $$;

create or replace function public._require_member() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if not public.is_member() then raise exception 'حسابك بانتظار التفعيل من المشرف' using errcode = '42501'; end if;
end $$;

-- ---------- التدريب الفوري: تصحيح إجابة دون كشف بقية الإجابات ----------
create or replace function public.check_answer(p_question bigint, p_choice int) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare r record;
begin
  perform public._require_member();
  if p_choice is null or p_choice < 0 or p_choice > 3 then raise exception 'اختيار غير صالح'; end if;
  select q.id, a.correct_index, a.explanation, a.distractor_notes into r
    from public.questions q join public.question_answers a on a.question_id = q.id
    where q.id = p_question and q.type = 'mcq' and not q.excluded and p_choice < jsonb_array_length(q.options);
  if not found then raise exception 'السؤال غير موجود أو الاختيار غير صالح'; end if;
  return jsonb_build_object('correct', p_choice = r.correct_index, 'correctIndex', r.correct_index,
    'explanation', r.explanation, 'distractorNote', nullif(r.distractor_notes->>p_choice, ''));
end $$;

-- ---------- الأهداف ----------
create or replace function public.review_objective(p_code text, p_action text, p_approved_text text default null, p_note text default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; v_status text; v_text text;
begin
  perform public._require_reviewer();
  select * into o from public.objectives where code = p_code;
  if not found then raise exception 'الهدف غير موجود'; end if;
  v_status := case p_action when 'approve' then 'approved' when 'return' then 'returned' when 'reset' then 'pending' end;
  if v_status is null then raise exception 'إجراء غير صالح'; end if;
  if p_action = 'return' and coalesce(trim(p_note), '') = '' then raise exception 'اكتب سبب الإعادة للمراجعة'; end if;
  v_text := o.approved_text;
  if p_action = 'approve' then
    -- المراجع يعتمد الصياغة الحالية فقط؛ تغيير الصياغة لمالك المشروع
    v_text := trim(coalesce(case when public.is_admin() then nullif(p_approved_text, '') end, o.approved_text, o.proposed_text, o.original_text));
    if length(v_text) < 8 then raise exception 'الصياغة المعتمدة غير صالحة'; end if;
  end if;
  update public.objectives set review_status = v_status, approved_text = v_text, reviewed_by = auth.uid(), reviewed_at = now() where id = o.id;
  perform public._log('objective', o.id, p_action, jsonb_build_object('reviewStatus', o.review_status, 'approvedText', o.approved_text),
    jsonb_build_object('reviewStatus', v_status, 'approvedText', v_text), p_note);
end $$;

create or replace function public.patch_objective(p_code text, p jsonb)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; v_text text;
begin
  perform public._require_admin();
  select * into o from public.objectives where code = p_code;
  if not found then raise exception 'الهدف غير موجود'; end if;
  if p ? 'approved_text' then
    v_text := regexp_replace(trim(coalesce(p->>'approved_text', '')), '\s+', ' ', 'g');
    if length(v_text) < 8 then raise exception 'صياغة الهدف قصيرة جدًا'; end if;
  end if;
  if p->>'thinking_level' is not null and p->>'thinking_level' not in ('تذكر', 'فهم', 'تطبيق', 'تحليل', 'تقويم', 'إبداع') then raise exception 'مستوى التفكير غير صالح'; end if;
  if (p ? 'required_mcq' and coalesce((p->>'required_mcq')::int, -1) not between 0 and 30)
     or (p ? 'required_essay' and coalesce((p->>'required_essay')::int, -1) not between 0 and 30) then raise exception 'العدد المطلوب من الأسئلة غير صالح'; end if;
  update public.objectives set
    approved_text = case when p ? 'approved_text' then v_text else approved_text end,
    thinking_level = case when p ? 'thinking_level' then p->>'thinking_level' else thinking_level end,
    knowledge_type = case when p ? 'knowledge_type' then p->>'knowledge_type' else knowledge_type end,
    concepts = case when jsonb_typeof(p->'concepts') = 'array' then p->'concepts' else concepts end,
    required_mcq = coalesce((p->>'required_mcq')::int, required_mcq),
    required_essay = coalesce((p->>'required_essay')::int, required_essay)
  where id = o.id;
  perform public._log('objective', o.id, 'edit', public._objective_json(o), p, null);
end $$;

create or replace function public.review_supplement(p_code text, p_action text, p_supplement text default null, p_note text default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; s public.supplements; v_status text; v_text text;
begin
  perform public._require_reviewer();
  select * into o from public.objectives where code = p_code;
  select * into s from public.supplements where objective_id = o.id;
  if not found then raise exception 'لا يوجد محتوى مكمّل لهذا الهدف'; end if;
  v_status := case p_action when 'approve' then 'approved' when 'return' then 'returned' when 'reset' then 'pending' end;
  if v_status is null then raise exception 'إجراء غير صالح'; end if;
  if nullif(trim(p_supplement), '') is not null and trim(p_supplement) <> s.supplement and not public.is_admin() then
    raise exception 'تعديل نص المحتوى لمالك المشروع فقط؛ اكتب ملاحظتك بدلًا من ذلك' using errcode = '42501';
  end if;
  v_text := coalesce(nullif(trim(p_supplement), ''), s.supplement);
  update public.supplements set review_status = v_status, supplement = v_text where objective_id = o.id;
  perform public._log('supplement', o.id, p_action, jsonb_build_object('reviewStatus', s.review_status, 'supplement', s.supplement),
    jsonb_build_object('reviewStatus', v_status, 'supplement', v_text), p_note);
end $$;

-- ---------- الأسئلة ----------
-- التحقق من الحقول قبل الحفظ (نفس قواعد الخادم).
create or replace function public._validate_question(p_type text, p jsonb) returns void
language plpgsql immutable as $$
declare errs text[] := '{}';
begin
  if length(trim(coalesce(p->>'stem', ''))) < 8 then errs := array_append(errs, 'نص السؤال قصير جدًا'); end if;
  if p ? 'difficulty' and p->>'difficulty' is not null and p->>'difficulty' not in ('سهل', 'متوسط', 'صعب') then errs := array_append(errs, 'درجة الصعوبة غير صالحة'); end if;
  if p ? 'thinking_level' and p->>'thinking_level' is not null and p->>'thinking_level' not in ('تذكر', 'فهم', 'تطبيق', 'تحليل', 'تقويم', 'إبداع') then errs := array_append(errs, 'مستوى التفكير غير صالح'); end if;
  if p ? 'exam_year' and jsonb_typeof(p->'exam_year') not in ('null', 'number') then errs := array_append(errs, 'سنة الورود رقم');
  elsif p ? 'exam_year' and jsonb_typeof(p->'exam_year') = 'number' and (p->>'exam_year')::numeric not between 2000 and 2100 then errs := array_append(errs, 'سنة الورود بين 2000 و2100'); end if;
  -- الصور: مصدر من الموقع نفسه (qimg/) أو من مخزن question-media فقط، ونص بديل قصير
  if p ? 'images' and jsonb_typeof(p->'images') is distinct from 'null' then
    if jsonb_typeof(p->'images') <> 'array' or jsonb_array_length(p->'images') > 4 then errs := array_append(errs, 'الصور قائمة من 4 صور على الأكثر');
    elsif exists (select 1 from jsonb_array_elements(p->'images') x
        where jsonb_typeof(x) <> 'object'
          or coalesce(x->>'src', '') !~ '^(qimg/[A-Za-z0-9._/-]+\.(png|jpe?g|webp|gif|svg)|https://[a-z0-9]+\.supabase\.co/storage/v1/object/public/question-media/[A-Za-z0-9._/-]+\.(png|jpe?g|webp|gif))$'
          or (x->>'src') like '%..%' or length(coalesce(x->>'alt', '')) > 1000) then
      errs := array_append(errs, 'مصدر صورة غير مسموح أو وصفها طويل');
    end if;
  end if;
  if p_type = 'mcq' then
    -- ثلاثة بدائل (أ ب ج) أو أربعة (أ ب ج د) حسب المقرر
    if jsonb_typeof(p->'options') is distinct from 'array' or jsonb_array_length(p->'options') not in (3, 4) then errs := array_append(errs, 'يجب أن يكون لسؤال الاختيار ثلاثة بدائل أو أربعة');
    elsif exists (select 1 from jsonb_array_elements_text(p->'options') x where trim(x) = '') then errs := array_append(errs, 'لا يجوز ترك بديل فارغ'); end if;
    if coalesce((p->>'correct_index')::int, -1) < 0 or coalesce((p->>'correct_index')::int, -1) >= coalesce(jsonb_array_length(case when jsonb_typeof(p->'options') = 'array' then p->'options' end), 3) then errs := array_append(errs, 'حدد الإجابة الصحيحة'); end if;
    if trim(coalesce(p->>'explanation', '')) = '' then errs := array_append(errs, 'تفسير الإجابة الصحيحة مطلوب'); end if;
  else
    if trim(coalesce(p->>'model_answer', '')) = '' then errs := array_append(errs, 'الإجابة النموذجية مطلوبة'); end if;
    if coalesce(jsonb_array_length(case when jsonb_typeof(p->'marks') = 'array' then p->'marks' end), 0) = 0 then errs := array_append(errs, 'توزيع الدرجات مطلوب'); end if;
    if coalesce(jsonb_array_length(case when jsonb_typeof(p->'rubric') = 'array' then p->'rubric' end), 0) = 0 then errs := array_append(errs, 'سلم التصحيح مطلوب'); end if;
  end if;
  if array_length(errs, 1) > 0 then raise exception '%', array_to_string(errs, '؛ ') using errcode = '22023'; end if;
end $$;

-- أسئلة «الاستعداد للتحصيلي» بأربعة بدائل دائمًا كالاختبار الحقيقي (2026-10-29)
create or replace function public._check_tahsili_options(p_objective bigint, p_type text, p jsonb) returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from objectives o join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
                 join courses c on c.id = ch.course_id where o.id = p_objective and c.kind = 'tahsili') then return; end if;
  -- التحصيلي اختيار من متعدد فقط: لا أسئلة مقالية فيه
  if p_type <> 'mcq' then
    raise exception 'أسئلة هذا القسم اختيار من متعدد فقط (لا مقالي فيه)' using errcode = '22023';
  end if;
  if jsonb_typeof(p->'options') = 'array' and jsonb_array_length(p->'options') <> 4 then
    raise exception 'أسئلة هذا القسم بأربعة بدائل (أ ب ج د)' using errcode = '22023';
  end if;
end $$;

create or replace function public._question_json(p_id bigint) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select to_jsonb(q) || coalesce(to_jsonb(a) - 'question_id', '{}'::jsonb)
  from public.questions q left join public.question_answers a on a.question_id = q.id where q.id = p_id
$$;

create or replace function public.update_question(p_id bigint, p jsonb, p_auto_check jsonb default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare q public.questions; v_before jsonb;
begin
  perform public._require_admin();
  select * into q from public.questions where id = p_id;
  if not found then raise exception 'السؤال غير موجود'; end if;
  perform public._validate_question(q.type, p);
  perform public._check_tahsili_options(q.objective_id, q.type, p);
  v_before := public._question_json(p_id);
  -- أي تعديل بشري ينقل السؤال إلى «قيد المراجعة»
  update public.questions set stem = trim(p->>'stem'), stimulus = nullif(p->'stimulus', 'null'::jsonb),
    images = case when p ? 'images' then nullif(nullif(p->'images', 'null'::jsonb), '[]'::jsonb) else images end,
    exam_year = case when p ? 'exam_year' then (p->>'exam_year')::smallint else exam_year end,
    options = case when q.type = 'mcq' then p->'options' else options end,
    thinking_level = p->>'thinking_level', question_kind = p->>'question_kind', difficulty = p->>'difficulty',
    source_ref = p->>'source_ref',
    status = case when status in ('approved', 'generated') then 'in_review' else status end, updated_at = now()
  where id = p_id;
  update public.question_answers set
    correct_index = case when q.type = 'mcq' then (p->>'correct_index')::int else correct_index end,
    explanation = case when q.type = 'mcq' then p->>'explanation' else explanation end,
    distractor_notes = case when q.type = 'mcq' then p->'distractor_notes' else distractor_notes end,
    model_answer = case when q.type = 'essay' then p->>'model_answer' else model_answer end,
    answer_elements = case when q.type = 'essay' then p->'answer_elements' else answer_elements end,
    solution_steps = case when q.type = 'essay' then p->'solution_steps' else solution_steps end,
    marks = case when q.type = 'essay' then p->'marks' else marks end,
    rubric = case when q.type = 'essay' then p->'rubric' else rubric end,
    common_errors = case when q.type = 'essay' then p->'common_errors' else common_errors end,
    auto_check = coalesce(p_auto_check, auto_check),
    reviewer_notes = case when p ? 'reviewer_notes' then p->>'reviewer_notes' else reviewer_notes end
  where question_id = p_id;
  perform public._log('question', p_id, 'edit', v_before, p, null);
end $$;

create or replace function public.create_question(p_code text, p_type text, p jsonb, p_auto_check jsonb default null)
returns bigint language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; v_id bigint; v_num int;
begin
  perform public._require_admin();
  select * into o from public.objectives where code = p_code;
  if not found then raise exception 'الهدف غير موجود'; end if;
  if p_type not in ('mcq', 'essay') then raise exception 'نوع غير صالح'; end if;
  perform public._check_tahsili_options(o.id, p_type, p);
  perform public._validate_question(p_type, p);
  select coalesce(max(number), 0) + 1 into v_num from public.questions where objective_id = o.id and type = p_type;
  insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
  values (o.id, p_type, v_num, trim(p->>'stem'), nullif(p->'stimulus', 'null'::jsonb), nullif(nullif(p->'images', 'null'::jsonb), '[]'::jsonb), (p->>'exam_year')::smallint,
    case when p_type = 'mcq' then p->'options' end,
    p->>'thinking_level', p->>'question_kind', p->>'difficulty', p->>'source_ref', 'in_review', 'human')
  returning id into v_id;
  insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, model_answer, answer_elements, solution_steps, marks, rubric, common_errors, auto_check)
  values (v_id, (p->>'correct_index')::int, p->>'explanation', p->'distractor_notes', p->>'model_answer', p->'answer_elements',
    p->'solution_steps', p->'marks', p->'rubric', p->'common_errors', p_auto_check);
  perform public._log('question', v_id, 'create', null, p, null);
  return v_id;
end $$;

create or replace function public.set_question_status(p_id bigint, p_status text, p_note text default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare q public.questions; a public.question_answers;
begin
  perform public._require_reviewer();
  select * into q from public.questions where id = p_id;
  if not found then raise exception 'السؤال غير موجود'; end if;
  if p_status not in ('generated', 'in_review', 'needs_revision', 'approved') then raise exception 'حالة غير صالحة'; end if;
  if p_status = 'needs_revision' and coalesce(trim(p_note), '') = '' then raise exception 'اكتب ملاحظة توضح المطلوب تعديله'; end if;
  select * into a from public.question_answers where question_id = p_id;
  if p_status = 'approved' and coalesce((a.auto_check->>'passed')::boolean, false) = false then
    raise exception 'لا يمكن الاعتماد قبل اجتياز التحقق الآلي؛ عدّل السؤال أولًا';
  end if;
  update public.questions set status = p_status, reviewed_by = auth.uid(), reviewed_at = now() where id = p_id;
  if coalesce(trim(p_note), '') <> '' then update public.question_answers set reviewer_notes = trim(p_note) where question_id = p_id; end if;
  perform public._log('question', p_id, 'status', jsonb_build_object('status', q.status), jsonb_build_object('status', p_status), p_note);
end $$;

create or replace function public.exclude_question(p_id bigint, p_excluded boolean, p_note text default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare q public.questions;
begin
  perform public._require_admin();
  select * into q from public.questions where id = p_id;
  if not found then raise exception 'السؤال غير موجود'; end if;
  if p_excluded and coalesce(trim(p_note), '') = '' then raise exception 'اكتب سبب الاستبعاد'; end if;
  update public.questions set excluded = p_excluded where id = p_id;
  perform public._log('question', p_id, case when p_excluded then 'exclude' else 'restore' end,
    jsonb_build_object('excluded', q.excluded), jsonb_build_object('excluded', p_excluded), p_note);
end $$;

create or replace function public.duplicate_question(p_id bigint, p_auto_check jsonb default null)
returns bigint language plpgsql security definer set search_path = public, pg_temp as $$
declare q public.questions; v_id bigint; v_num int;
begin
  perform public._require_admin();
  select * into q from public.questions where id = p_id;
  if not found then raise exception 'السؤال غير موجود'; end if;
  select max(number) + 1 into v_num from public.questions where objective_id = q.objective_id and type = q.type;
  insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
  select objective_id, type, v_num, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, 'in_review', 'human'
    from public.questions where id = p_id returning id into v_id;
  insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, model_answer, answer_elements, solution_steps, marks, rubric, common_errors, auto_check)
  select v_id, correct_index, explanation, distractor_notes, model_answer, answer_elements, solution_steps, marks, rubric, common_errors, p_auto_check
    from public.question_answers where question_id = p_id;
  perform public._log('question', v_id, 'duplicate', null, jsonb_build_object('from', p_id), null);
  return v_id;
end $$;

-- ---------- المؤشرات (تُحسب من البيانات الفعلية) ----------
drop function if exists public._stats_data();
create or replace function public._stats_data(p_course bigint default null) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  with crs as (select coalesce(p_course, public._default_course()) id),
  ch as (select * from public.chapters where course_id = (select id from crs)),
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

grant execute on function public.my_role(), public.is_reviewer(), public.is_member(),
  public.review_objective(text, text, text, text), public.patch_objective(text, jsonb),
  public.review_supplement(text, text, text, text), public.update_question(bigint, jsonb, jsonb),
  public.create_question(text, text, jsonb, jsonb), public.set_question_status(bigint, text, text),
  public.exclude_question(bigint, boolean, text), public.duplicate_question(bigint, jsonb) to authenticated;
revoke execute on function public._log(text, bigint, text, jsonb, jsonb, text), public._require_reviewer(),
  public._question_json(bigint), public.handle_new_user() from anon, authenticated, public;

-- =====================================================================
-- دوال القراءة: ترجع نفس شكل JSON الذي كانت ترجعه الواجهة البرمجية المحلية.
-- الإجابات تُضمَّن فقط للمستخدم المسجل (is_member)، والمستبعد لا يظهر إلا للمراجع.
-- =====================================================================
create or replace function public._objective_json(o public.objectives) returns jsonb
language sql stable as $$
  select jsonb_build_object('id', o.id, 'code', o.code, 'originalCode', o.original_code, 'number', o.number,
    'originalText', o.original_text, 'proposedText', o.proposed_text, 'splitInto', o.split_into,
    'approvedText', o.approved_text, 'revisionReason', o.revision_reason, 'revisionType', o.revision_type,
    'aiReviewStatus', o.ai_review_status, 'thinkingLevel', o.thinking_level, 'knowledgeType', o.knowledge_type,
    'concepts', o.concepts, 'memoPages', o.memo_pages, 'memoCoverage', o.memo_coverage, 'memoNote', o.memo_note,
    'duplicateOf', o.duplicate_of, 'reviewStatus', o.review_status, 'reviewedAt', o.reviewed_at,
    'requiredMcq', o.required_mcq, 'requiredEssay', o.required_essay)
$$;

create or replace function public._q_public(q public.questions, a public.question_answers, p_answers boolean) returns jsonb
language sql stable as $$
  select jsonb_build_object('id', q.id, 'objectiveId', q.objective_id, 'type', q.type, 'number', q.number, 'stem', q.stem,
    'stimulus', q.stimulus, 'images', q.images, 'examYear', q.exam_year, 'options', coalesce(q.options, '[]'), 'thinkingLevel', q.thinking_level,
    'questionKind', q.question_kind, 'difficulty', q.difficulty, 'sourceRef', q.source_ref,
    'status', q.status, 'excluded', q.excluded, 'origin', q.origin)
  || case when p_answers then jsonb_build_object('correctIndex', a.correct_index, 'explanation', a.explanation,
    'distractorNotes', coalesce(a.distractor_notes, '[]'), 'modelAnswer', a.model_answer,
    'answerElements', coalesce(a.answer_elements, '[]'), 'solutionSteps', coalesce(a.solution_steps, '[]'),
    'marks', coalesce(a.marks, '[]'), 'rubric', coalesce(a.rubric, '[]'), 'commonErrors', coalesce(a.common_errors, '[]'),
    'autoCheck', a.auto_check, 'reviewerNotes', a.reviewer_notes, 'reviewedAt', q.reviewed_at, 'updatedAt', q.updated_at)
  else '{}'::jsonb end
$$;

drop function if exists public._chapters_data();
create or replace function public._chapters_data(p_course bigint default null) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(jsonb_agg(to_jsonb(c) || jsonb_build_object(
    'lessons', (select count(*) from lessons l where l.chapter_id = c.id),
    'objectives', (select count(*) from objectives o join lessons l on l.id = o.lesson_id where l.chapter_id = c.id),
    'approved', (select count(*) filter (where o.review_status = 'approved') from objectives o join lessons l on l.id = o.lesson_id where l.chapter_id = c.id),
    'reviewed', (select count(*) filter (where o.review_status <> 'pending') from objectives o join lessons l on l.id = o.lesson_id where l.chapter_id = c.id),
    'questions', (select count(*) from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
       where l.chapter_id = c.id and not q.excluded)) order by c.number), '[]')
  from chapters c where c.course_id = coalesce(p_course, public._default_course())
$$;

drop function if exists public.get_chapter(int);
create or replace function public.get_chapter(p_number int, p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare c public.chapters;
begin
  perform public._require_member();
  select * into c from chapters where number = p_number and course_id = coalesce(p_course, public._default_course());
  if not found then raise exception 'الفصل غير موجود' using errcode = 'P0002'; end if;
  return to_jsonb(c) || jsonb_build_object('lessons', (select coalesce(jsonb_agg(to_jsonb(l) || jsonb_build_object('objectives',
    (select coalesce(jsonb_agg(public._objective_json(o) || jsonb_build_object(
        'mcq', (select count(*) from questions q where q.objective_id = o.id and q.type = 'mcq' and not q.excluded),
        'essay', (select count(*) from questions q where q.objective_id = o.id and q.type = 'essay' and not q.excluded)) order by o.number), '[]')
     from objectives o where o.lesson_id = l.id)) order by l.number), '[]') from lessons l where l.chapter_id = c.id));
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

-- بنك الأسئلة مع التصفية؛ الفلاتر اختيارية: chapter, lesson, objective, type, level, difficulty, status, q, excluded
create or replace function public.get_bank(f jsonb default '{}') returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_ans boolean := public.is_member() and not public._restricted(); v_rev boolean := public.is_reviewer();
begin
  perform public._require_member();
  -- البنك كاملًا بإجاباته لمالك المشروع والمراجع فقط؛ غيرهما يستلم الأسئلة دون إجابات
  return (select coalesce(jsonb_agg(public._q_public(q, a, v_ans) || jsonb_build_object('objectiveCode', o.code,
      'objectiveText', coalesce(o.approved_text, o.original_text),
      'lesson', jsonb_build_object('number', l.number, 'title', l.title),
      'chapter', jsonb_build_object('number', c.number, 'title', c.title))
      order by c.number, l.number, o.number, q.type desc, q.number), '[]')
    from questions q left join question_answers a on a.question_id = q.id
      join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
    where c.course_id = coalesce((f->>'course')::bigint, public._default_course())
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

create or replace function public.get_question(p_id bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_reviewer();
  return (select public._q_public(q, a, true) from questions q left join question_answers a on a.question_id = q.id where q.id = p_id);
end $$;

create or replace function public.get_revisions(p_limit int default 100, p_question bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_reviewer();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', r.id, 'entity', r.entity, 'entity_id', r.entity_id, 'action', r.action,
      'note', r.note, 'at', r.at, 'user', r.user_name, 'before_json', r.before_json, 'after_json', r.after_json) order by r.id desc), '[]')
    from (select * from revisions where p_question is null or (entity = 'question' and entity_id = p_question)
          order by id desc limit least(greatest(coalesce(p_limit, 100), 1), 500)) r);
end $$;

create or replace function public.get_me() returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select case when auth.uid() is null then null else
    (select jsonb_build_object('id', user_id, 'username', split_part(coalesce((select u.email from auth.users u where u.id = profiles.user_id), email), '@', 1), 'displayName', display_name, 'role', role,
       'section', section, 'grade', grade, 'profileConfirmed', profile_confirmed,
       -- مقررات الطالب المسندة (الجاهزة) لعرضها في الترويسة
       'courses', (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'code', c.code, 'grade', c.grade, 'term', c.term, 'kind', c.kind) order by c.sort_order), '[]')
         from course_enrollments e join courses c on c.id = e.course_id and c.status = 'ready' where e.user_id = profiles.user_id))
     from profiles where user_id = auth.uid()) end
$$;

grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.get_question(bigint), public.get_revisions(int, bigint) to authenticated;

-- حفظ نتيجة التحقق الآلي فقط (بعد الإنشاء أو النسخ)؛ لا يغير محتوى السؤال ولا حالته.
create or replace function public.set_auto_check(p_id bigint, p_auto_check jsonb) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if jsonb_typeof(p_auto_check->'passed') is distinct from 'boolean' then raise exception 'نتيجة تحقق غير صالحة'; end if;
  update public.question_answers set auto_check = p_auto_check where question_id = p_id;
end $$;
grant execute on function public.set_auto_check(bigint, jsonb) to authenticated;

-- =====================================================================
-- إغلاق المنصة: المحتوى للحسابات المفعّلة فقط.
-- =====================================================================
drop function if exists public.get_stats();
create or replace function public.get_stats(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  return public._stats_data(p_course);
end $$;

drop function if exists public.get_chapters();
create or replace function public.get_chapters(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  return public._chapters_data(p_course);
end $$;

-- سحب أي صلاحية سابقة من الزائر (Supabase يمنح anon تنفيذ الدوال الجديدة افتراضيًا).
revoke select on all tables in schema public from anon;
revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.check_answer(bigint, int), public.get_stats(bigint), public.get_chapters(bigint), public.get_chapter(int, bigint),
  public.get_objective(text), public.get_bank(jsonb) to authenticated;
-- الدوال الداخلية لا تُستدعى من الواجهة
revoke execute on function public._stats_data(bigint), public._chapters_data(bigint), public._default_course(), public._require_member(), public._require_reviewer(),
  public._log(text, bigint, text, jsonb, jsonb, text), public._question_json(bigint), public.handle_new_user() from authenticated;

-- =====================================================================
-- حساب الطالب: تدريب فقط. الطالب لا يمر بـ is_member فلا يصل إلى أي دالة للمعلمين،
-- ويرى السؤال دون إجابته حتى يجيب، سؤالًا سؤالًا، داخل جلسة تدريب مسجلة باسمه.
-- =====================================================================
create or replace function public.is_student() returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select role = 'student' from public.profiles where user_id = auth.uid()), false)
$$;
create or replace function public._require_student() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if not public.is_student() then raise exception 'هذه الصفحة لحسابات الطلاب' using errcode = '42501'; end if;
end $$;
create or replace function public._level_group(p text) returns text
language sql immutable as $$
  select case when p in ('تذكر', 'فهم') then 'basic' when p = 'تطبيق' then 'apply' else 'higher' end
$$;

create table if not exists public.practice_sessions (
  id bigint generated by default as identity primary key,
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  created_at timestamptz not null default now(),
  finished_at timestamptz,
  settings jsonb not null default '{}',
  question_ids bigint[] not null,
  time_limit_sec int,
  score int,
  total int not null
);
create index if not exists idx_ps_user on public.practice_sessions(user_id, created_at desc);
create table if not exists public.practice_answers (
  session_id bigint not null references public.practice_sessions(id) on delete cascade,
  question_id bigint not null references public.questions(id) on delete cascade,
  choice int not null,
  correct boolean not null,
  answered_at timestamptz not null default now(),
  primary key (session_id, question_id)
);
alter table public.practice_sessions enable row level security;
alter table public.practice_answers enable row level security;
-- لا قراءة ولا كتابة مباشرة؛ كل شيء عبر الدوال أدناه.
revoke all on public.practice_sessions, public.practice_answers from anon, authenticated;

-- الطالب يؤكد اسمه وشعبته مرة واحدة عند أول دخول؛ بعدها يعدّلهما المشرف فقط.
create or replace function public.student_confirm_profile(p_name text, p_section text) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare pr public.profiles;
begin
  perform public._require_student();
  select * into pr from public.profiles where user_id = auth.uid();
  if pr.profile_confirmed then raise exception 'البيانات مثبتة؛ تواصل مع المشرف لتعديلها'; end if;
  if length(trim(coalesce(p_name, ''))) < 3 then raise exception 'اكتب اسمك كاملًا'; end if;
  if pr.section is null and length(trim(coalesce(p_section, ''))) < 1 then raise exception 'اكتب الشعبة'; end if;
  -- الشعبة التي حددها المشرف تبقى كما هي؛ يكتبها الطالب فقط إن لم تُحدد
  update public.profiles set display_name = trim(p_name), section = coalesce(section, trim(p_section)), profile_confirmed = true where user_id = auth.uid();
end $$;

-- الدروس المتاحة للتدريب مع عدد أسئلة الاختيار المعتمدة في كل مجموعة مستوى.
create or replace function public.student_catalog() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_student();
  -- فصول المقررات المسندة للطالب فقط (والجاهزة)، مرتبة حسب المقرر ثم الفصل
  return (select coalesce(jsonb_agg(jsonb_build_object('number', c.number, 'title', c.title, 'course', cr.code, 'courseId', cr.id, 'kind', cr.kind, 'lessons',
    (select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'number', l.number, 'title', l.title,
        'basic', (select count(*) from questions q join objectives o on o.id = q.objective_id where o.lesson_id = l.id and q.type = 'mcq' and q.status = 'approved' and not q.excluded and public._level_group(q.thinking_level) = 'basic'),
        'apply', (select count(*) from questions q join objectives o on o.id = q.objective_id where o.lesson_id = l.id and q.type = 'mcq' and q.status = 'approved' and not q.excluded and public._level_group(q.thinking_level) = 'apply'),
        'higher', (select count(*) from questions q join objectives o on o.id = q.objective_id where o.lesson_id = l.id and q.type = 'mcq' and q.status = 'approved' and not q.excluded and public._level_group(q.thinking_level) = 'higher'),
        'answered', (select count(*) from practice_answers a join practice_sessions s on s.id = a.session_id join questions q on q.id = a.question_id join objectives o on o.id = q.objective_id
                     where s.user_id = auth.uid() and o.lesson_id = l.id),
        'correct', (select count(*) filter (where a.correct) from practice_answers a join practice_sessions s on s.id = a.session_id join questions q on q.id = a.question_id join objectives o on o.id = q.objective_id
                     where s.user_id = auth.uid() and o.lesson_id = l.id)) order by l.number), '[]')
     from lessons l where l.chapter_id = c.id)) order by cr.sort_order, c.number), '[]')
    from chapters c join courses cr on cr.id = c.course_id and cr.status = 'ready'
    where exists (select 1 from course_enrollments e where e.user_id = auth.uid() and e.course_id = c.course_id));
end $$;

-- السؤال كما يراه الطالب: دون الإجابة ولا التفسير ولا أي بيانات مراجعة.
create or replace function public._student_q(q public.questions) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('id', q.id, 'stem', q.stem, 'stimulus', q.stimulus, 'images', q.images, 'examYear', q.exam_year, 'options', q.options,
    'group', public._level_group(q.thinking_level), 'difficulty', q.difficulty,
    'lesson', (select l.title from objectives o join lessons l on l.id = o.lesson_id where o.id = q.objective_id))
$$;

-- بدء جلسة: p = {lessons:[id], count, levels:'graded'|'basic'|'apply'|'higher', timed:bool, retry:session_id}
create or replace function public.student_start(p jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_count int; v_levels text; v_ids bigint[] := '{}'; v_lessons bigint[]; v_retry bigint; v_limit int; v_sid bigint; v_today int;
  v_wrong bigint[]; v_alts bigint[] := '{}'; v_alt bigint; w record; v_timed boolean := coalesce((p->>'timed')::boolean, false);
  v_basic int; v_apply int; v_higher int;
begin
  perform public._require_student();
  -- قفل لكل طالب حتى لا تتجاوز الطلبات المتزامنة الحد اليومي
  perform pg_advisory_xact_lock(hashtext('practice:' || auth.uid()::text));
  select count(*) into v_today from practice_sessions where user_id = auth.uid() and created_at > now() - interval '1 day';
  if v_today >= 40 then raise exception 'وصلت إلى الحد اليومي للتدريب (40 جلسة)؛ عد غدًا'; end if;
  v_retry := nullif(p->>'retry', '')::bigint;
  if v_retry is not null then
    -- «أعد الأخطاء»: سؤال آخر من الهدف نفسه لكل خطأ (دون تكرار)، ثم الأسئلة الأصلية نفسها في آخر الجلسة.
    if not exists (select 1 from practice_sessions where id = v_retry and user_id = auth.uid()) then raise exception 'الجلسة غير موجودة'; end if;
    select coalesce(array_agg(a.question_id order by random()), '{}') into v_wrong
      from practice_answers a join questions q on q.id = a.question_id
      where a.session_id = v_retry and not a.correct and q.status = 'approved' and not q.excluded;
    if cardinality(v_wrong) = 0 then raise exception 'لا توجد أخطاء في هذه الجلسة'; end if;
    for w in select q.id, q.objective_id from questions q where q.id = any(v_wrong) loop
      -- السؤال البديل: ما لم يُجب عنه الطالب من قبل أولًا
      select q2.id into v_alt from questions q2
        where q2.objective_id = w.objective_id and q2.type = 'mcq' and q2.status = 'approved' and not q2.excluded
          and not (q2.id = any(v_wrong)) and not (q2.id = any(v_alts))
        order by exists (select 1 from practice_answers a join practice_sessions ps on ps.id = a.session_id
                         where ps.user_id = auth.uid() and a.question_id = q2.id), random() limit 1;
      if v_alt is not null then v_alts := v_alts || v_alt; end if;
      v_alt := null;
    end loop;
    v_ids := v_alts || v_wrong;
  else
    v_count := least(greatest(coalesce((p->>'count')::int, 10), 3), 30);
    v_levels := coalesce(p->>'levels', 'graded');
    if v_levels not in ('graded', 'basic', 'apply', 'higher') then v_levels := 'graded'; end if;
    -- الدروس من المقررات المسندة للطالب فقط
    select array_agg(distinct l.id) into v_lessons from jsonb_array_elements_text(coalesce(p->'lessons', '[]')) x
      join lessons l on l.id = x::bigint join chapters c on c.id = l.chapter_id
      join course_enrollments e on e.course_id = c.course_id and e.user_id = auth.uid();
    if coalesce(array_length(v_lessons, 1), 0) = 0 then raise exception 'اختر درسًا واحدًا على الأقل'; end if;
    -- متدرّج: 40% تطبيق و20% تفكير عليا (مقربة للأسفل) والباقي أساسي، ويُكمل النقص من بقية المجموعات
    -- الأسئلة التي لم يُجب عنها الطالب من قبل أولًا (s = 0)، ثم المكررة؛ ونسب المستويات محفوظة داخل كل منهما
    v_apply := floor(v_count * .4); v_higher := floor(v_count * .2); v_basic := v_count - v_apply - v_higher;
    -- المكررة: الأقدم مراجعةً أولًا (مراجعة متباعدة، وتُحتسب في «النخبة» بعد 7 أيام)
    with seen as (select a.question_id, max(a.answered_at) la from practice_answers a join practice_sessions ps on ps.id = a.session_id where ps.user_id = auth.uid() group by 1),
    pool as (
      select q.id, public._level_group(q.thinking_level) g,
        case q.difficulty when 'سهل' then 1 when 'متوسط' then 2 else 3 end d, random() r,
        (q.id in (select question_id from seen))::int s,
        coalesce((select la from seen where seen.question_id = q.id), '-infinity'::timestamptz) la
      from questions q join objectives o on o.id = q.objective_id
      where o.lesson_id = any(v_lessons) and q.type = 'mcq' and q.status = 'approved' and not q.excluded
        and (v_levels = 'graded' or public._level_group(q.thinking_level) = v_levels)),
    ranked as (select *, row_number() over (partition by g order by s, la, r) rn from pool),
    quota as (select * from ranked where v_levels <> 'graded'
              or (g = 'basic' and rn <= v_basic) or (g = 'apply' and rn <= v_apply) or (g = 'higher' and rn <= v_higher)),
    picked as (
      (select id, d, r, s, la, 0 pri from quota order by s, la, r limit v_count)
      union all
      (select id, d, r, s, la, 1 from pool where id not in (select id from quota) order by s, la, r limit v_count)),
    final as (select id, d, r from picked order by s, pri, la, r limit v_count)
    -- الترتيب من السهل إلى الأصعب ليبني الثقة ثم يرفع التحدي
    select coalesce(array_agg(id order by d, r), '{}') into v_ids from final;
    if coalesce(array_length(v_ids, 1), 0) = 0 then raise exception 'لا توجد أسئلة بهذه الاختيارات؛ غيّر الدروس أو المستوى'; end if;
  end if;
  if v_timed then
    select sum(case when public._level_group(thinking_level) = 'basic' then 60 else 105 end) into v_limit from questions where id = any(v_ids);
  end if;
  -- تُخزن الإعدادات المعروفة فقط (لا يُحفظ جسم الطلب كما هو)
  insert into practice_sessions (user_id, settings, question_ids, time_limit_sec, total)
  values (auth.uid(), jsonb_build_object('lessons', to_jsonb(v_lessons), 'count', v_count, 'levels', v_levels, 'timed', v_timed, 'retry', v_retry),
    v_ids, v_limit, cardinality(v_ids)) returning id into v_sid;
  return jsonb_build_object('id', v_sid, 'timeLimit', v_limit, 'retry', v_retry is not null,
    'questions', (select jsonb_agg(public._student_q(q) order by array_position(v_ids, q.id)) from questions q where q.id = any(v_ids)));
end $$;

-- الإجابة على سؤال واحد: تُسجل مرة واحدة، وتُرجع التصحيح والتفسير لهذا السؤال فقط.
create or replace function public.student_answer(p_session bigint, p_question bigint, p_choice int) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.practice_sessions; a public.question_answers; v_ok boolean;
begin
  perform public._require_student();
  select * into s from practice_sessions where id = p_session and user_id = auth.uid();
  if not found then raise exception 'الجلسة غير موجودة'; end if;
  if s.finished_at is not null then raise exception 'انتهت هذه الجلسة'; end if;
  if not (p_question = any(s.question_ids)) then raise exception 'السؤال ليس من هذه الجلسة'; end if;
  if p_choice is null or p_choice < 0 or p_choice >= (select jsonb_array_length(options) from questions where id = p_question) then raise exception 'اختيار غير صالح'; end if;
  if exists (select 1 from practice_answers where session_id = p_session and question_id = p_question) then raise exception 'أجبت عن هذا السؤال'; end if;
  -- حد يومي للإجابات يمنع جمع مفاتيح الإجابة آليًا
  if (select count(*) from practice_answers pa join practice_sessions ps on ps.id = pa.session_id
      where ps.user_id = auth.uid() and pa.answered_at > now() - interval '1 day') >= 400 then
    raise exception 'وصلت إلى الحد اليومي للإجابات (400)؛ عد غدًا';
  end if;
  select * into a from question_answers where question_id = p_question;
  v_ok := p_choice = a.correct_index;
  insert into practice_answers (session_id, question_id, choice, correct) values (p_session, p_question, p_choice, v_ok);
  return jsonb_build_object('correct', v_ok, 'correctIndex', a.correct_index, 'explanation', a.explanation,
    'distractorNotes', coalesce(a.distractor_notes, '[]'));
end $$;

-- إنهاء الجلسة: النتيجة وتحليلها حسب الدرس ومجموعة المستوى.
create or replace function public.student_finish(p_session bigint) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.practice_sessions; v_score int; r record;
begin
  perform public._require_student();
  select * into s from practice_sessions where id = p_session and user_id = auth.uid();
  if not found then raise exception 'الجلسة غير موجودة'; end if;
  select count(*) filter (where correct) into v_score from practice_answers where session_id = p_session;
  if s.finished_at is null then update practice_sessions set finished_at = now(), score = v_score where id = p_session; end if;
  -- مهام المعلم المفتوحة: تُحتسب فور انتهاء الجلسة (لتصل مكافأة المهمة المنجزة إلى رصيد الطالب دون انتظار فتح الصندوق)
  for r in select cr.comm_id from comm_recipients cr join comms c on c.id = cr.comm_id
           where cr.student_id = auth.uid() and cr.status = 'open' and c.kind = 'task' and c.status = 'active' loop
    perform public._comm_refresh(r.comm_id, auth.uid());
  end loop;
  return public._session_summary(p_session);
end $$;

create or replace function public._session_summary(p_session bigint) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('id', s.id, 'createdAt', s.created_at, 'finishedAt', s.finished_at, 'total', s.total,
    'answered', (select count(*) from practice_answers where session_id = s.id),
    'score', (select count(*) filter (where correct) from practice_answers where session_id = s.id),
    'wrong', (select count(*) filter (where not correct) from practice_answers where session_id = s.id),
    'byLesson', (select coalesce(jsonb_agg(jsonb_build_object('lesson', t.title, 'n', t.n, 'correct', t.c) order by t.title), '[]') from
       (select l.title, count(*) n, count(*) filter (where a.correct) c from practice_answers a join questions q on q.id = a.question_id
          join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id where a.session_id = s.id group by l.id, l.title) t),
    'byGroup', (select coalesce(jsonb_agg(jsonb_build_object('group', t.g, 'n', t.n, 'correct', t.c)), '[]') from
       (select public._level_group(q.thinking_level) g, count(*) n, count(*) filter (where a.correct) c from practice_answers a
          join questions q on q.id = a.question_id where a.session_id = s.id group by 1) t))
  from practice_sessions s where s.id = p_session
$$;

create or replace function public.student_history() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_student();
  return (select coalesce(jsonb_agg(public._session_summary(id) order by created_at desc), '[]')
          from (select id, created_at from practice_sessions where user_id = auth.uid() order by created_at desc limit 30) t);
end $$;

-- =====================================================================
-- لوحة المعلم: تقدم الطلاب حسب الشعبة (للمعلم والمراجع والمشرف). لا يرى الطلاب بيانات بعضهم.
-- =====================================================================
drop function if exists public.teacher_progress(text);
create or replace function public.teacher_progress(p_section text default null, p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  if public.my_role() not in ('admin', 'viewer', 'reviewer') then raise exception 'تقدم الطلاب بالأسماء للمعلم ومالك المشروع؛ المؤشرات العامة في «لوحة المؤشرات»' using errcode = '42501'; end if;
  -- طلاب المقرر المختار، وإجاباتهم على أسئلة هذا المقرر فقط
  return (with en as (select user_id from course_enrollments where course_id = v_course),
    cq as (select q.id, q.objective_id from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
           join chapters c on c.id = l.chapter_id where c.course_id = v_course),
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
            from ans join profiles pr on pr.user_id = ans.user_id
            where pr.role = 'student' and (p_section is null or pr.section = p_section)
            group by ans.objective_id having count(*) >= 5 order by 3, 2 desc limit 15) t
      join objectives o on o.id = t.objective_id join lessons l on l.id = o.lesson_id)));
end $$;

-- إدارة الطلاب للمشرف: عرض وتعديل الاسم والشعبة والدور (إنشاء الحساب نفسه عبر دالة الحافة admin-users).
create or replace function public.admin_list_students() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from profiles where user_id = auth.uid() and role = 'admin') then raise exception 'للمشرف فقط' using errcode = '42501'; end if;
  return (with st as (
      select ps.user_id, count(distinct ps.id) sessions, count(a.question_id) answered, count(*) filter (where a.correct) correct, max(ps.created_at) last_active
      from practice_sessions ps left join practice_answers a on a.session_id = ps.id group by ps.user_id)
    select coalesce(jsonb_agg(jsonb_build_object('id', pr.user_id, 'username', split_part(u.email, '@', 1), 'name', pr.display_name,
      'grade', pr.grade, 'section', pr.section, 'role', pr.role, 'confirmed', pr.profile_confirmed, 'createdAt', pr.created_at,
      'sessions', coalesce(st.sessions, 0), 'answered', coalesce(st.answered, 0), 'correct', coalesce(st.correct, 0), 'lastActive', st.last_active)
      order by pr.grade nulls last, pr.section nulls last, pr.display_name), '[]')
    from profiles pr join auth.users u on u.id = pr.user_id left join st on st.user_id = pr.user_id
    where pr.managed and pr.role in ('student', 'pending'));
end $$;

drop function if exists public.admin_update_student(uuid, text, text, text);
create or replace function public.admin_update_student(p_id uuid, p_name text, p_section text, p_role text, p_grade text default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from profiles where user_id = auth.uid() and role = 'admin') then raise exception 'للمشرف فقط' using errcode = '42501'; end if;
  if p_role not in ('student', 'pending') then raise exception 'الدور غير صالح'; end if;
  if not exists (select 1 from profiles where user_id = p_id and managed and role in ('student', 'pending')) then raise exception 'الحساب ليس حساب طالب'; end if;
  update profiles set display_name = coalesce(nullif(trim(p_name), ''), display_name), section = nullif(trim(p_section), ''),
    grade = nullif(trim(p_grade), ''), role = p_role where user_id = p_id;
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.is_student(), public.student_confirm_profile(text, text), public.student_catalog(), public.student_start(jsonb),
  public.student_answer(bigint, bigint, int), public.student_finish(bigint), public.student_history(),
  public.teacher_progress(text, bigint), public.admin_list_students(), public.admin_update_student(uuid, text, text, text, text) to authenticated;
revoke execute on function public._require_student(), public._student_q(public.questions), public._session_summary(bigint) from authenticated;

-- تستدعيها دالة الحافة admin-users بتوكن المشرف نفسه (لا بمفتاح الخدمة) بعد إنشاء حساب الطالب.
drop function if exists public.admin_init_student(uuid, text, text);
create or replace function public.admin_init_student(p_id uuid, p_name text, p_section text, p_grade text default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from profiles where user_id = auth.uid() and role = 'admin') then raise exception 'للمشرف فقط' using errcode = '42501'; end if;
  if not exists (select 1 from profiles where user_id = p_id and role in ('pending', 'student')) then raise exception 'الحساب ليس حساب طالب جديد'; end if;
  update profiles set role = 'student', managed = true, display_name = coalesce(nullif(trim(p_name), ''), display_name),
    section = nullif(trim(p_section), ''), grade = nullif(trim(p_grade), ''), profile_confirmed = false where user_id = p_id;
end $$;
create or replace function public.admin_is_student(p_id uuid) returns boolean
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from profiles where user_id = auth.uid() and role = 'admin') then raise exception 'للمشرف فقط' using errcode = '42501'; end if;
  return exists (select 1 from profiles where user_id = p_id and managed and role in ('pending', 'student'));
end $$;
revoke execute on function public.admin_init_student(uuid, text, text, text), public.admin_is_student(uuid) from anon, public;
grant execute on function public.admin_init_student(uuid, text, text, text), public.admin_is_student(uuid) to authenticated;

-- فهارس وتشديد إضافي
create index if not exists idx_pa_question on public.practice_answers(question_id);
create index if not exists idx_pa_session_time on public.practice_answers(session_id, answered_at);
revoke all on all sequences in schema public from anon, authenticated;

-- 2026-10-12: لا يُستخدم مصطلح «مسارات» في المنصة
update public.courses set grade = trim(regexp_replace(grade, '\s*\(?مسارات\)?', '', 'g')) where grade like '%مسارات%';

-- =====================================================================
-- 2026-10-13: حسابات الفريق بأدوار مختلفة، وملاحظات المراجعة، ولوحة المؤشرات
-- =====================================================================
-- حساب فريق أنشأه مالك المشروع (مراجع، معلم، مشرف تربوي، مدير مدرسة) يُميَّز عن حسابات الطلاب
alter table public.profiles add column if not exists staff boolean not null default false;

-- ---------- ملاحظات المراجعة: يكتبها المراجع على هدف أو سؤال أو محتوى مكمّل دون تعديل المحتوى نفسه ----------
create table if not exists public.review_notes (
  id bigint generated by default as identity primary key,
  objective_id bigint not null references public.objectives(id) on delete cascade,
  question_id bigint references public.questions(id) on delete cascade,
  entity text not null check (entity in ('objective', 'question', 'supplement')),
  body text not null,
  author uuid,
  author_name text,
  created_at timestamptz not null default now(),
  resolved_at timestamptz,
  resolved_by_name text,
  response text
);
-- source: staff = ملاحظة فريق، student = بلاغ طالب عن مشكلة في سؤال (لا يُعرض اسم الطالب)
alter table public.review_notes add column if not exists source text not null default 'staff';
create index if not exists idx_notes_obj on public.review_notes(objective_id);
create index if not exists idx_notes_open on public.review_notes(created_at desc) where resolved_at is null;
alter table public.review_notes enable row level security;
revoke all on public.review_notes from anon, authenticated;

create or replace function public._note_json(n public.review_notes) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('id', n.id, 'entity', n.entity, 'body', n.body, 'author', n.author_name, 'mine', n.author = auth.uid(),
    'source', n.source, 'createdAt', n.created_at, 'resolvedAt', n.resolved_at, 'resolvedBy', n.resolved_by_name, 'response', n.response,
    'objectiveCode', o.code, 'objectiveText', coalesce(o.approved_text, o.original_text),
    'questionId', n.question_id, 'questionType', q.type, 'questionNumber', q.number, 'questionStem', left(q.stem, 160))
  from public.objectives o left join public.questions q on q.id = n.question_id where o.id = n.objective_id
$$;

create or replace function public.add_note(p_code text, p_entity text, p_body text, p_question bigint default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; n public.review_notes;
begin
  perform public._require_reviewer();
  select * into o from public.objectives where code = p_code;
  if not found then raise exception 'الهدف غير موجود'; end if;
  if p_entity not in ('objective', 'question', 'supplement') then raise exception 'نوع الملاحظة غير صالح'; end if;
  if p_entity = 'question' and not exists (select 1 from public.questions where id = p_question and objective_id = o.id) then raise exception 'السؤال غير موجود في هذا الهدف'; end if;
  if length(trim(coalesce(p_body, ''))) < 3 then raise exception 'اكتب الملاحظة'; end if;
  if length(p_body) > 2000 then raise exception 'الملاحظة طويلة جدًا (2000 حرف كحد أقصى)'; end if;
  insert into public.review_notes (objective_id, question_id, entity, body, author, author_name)
  values (o.id, case when p_entity = 'question' then p_question end, p_entity, trim(p_body), auth.uid(),
    (select display_name from public.profiles where user_id = auth.uid()))
  returning * into n;
  return public._note_json(n);
end $$;

-- p_code: ملاحظات هدف واحد (كلها)، أو بدونه: كل الملاحظات حسب الحالة open | resolved | all
create or replace function public.get_notes(p_code text default null, p_status text default 'open') returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_reviewer();
  return (select coalesce(jsonb_agg(public._note_json(n) order by n.created_at desc), '[]') from (
    select n.* from public.review_notes n join public.objectives o on o.id = n.objective_id
    where (p_code is null or o.code = p_code)
      and (p_code is not null or coalesce(p_status, 'open') = 'all'
           or (coalesce(p_status, 'open') = 'open' and n.resolved_at is null)
           or (p_status = 'resolved' and n.resolved_at is not null))
    order by n.created_at desc limit 500) n);
end $$;

-- مالك المشروع يغلق الملاحظة (بعد تنفيذها أو مع رد) أو يعيد فتحها
create or replace function public.resolve_note(p_id bigint, p_resolved boolean, p_response text default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if not public.is_admin() then raise exception 'إغلاق الملاحظات لمالك المشروع' using errcode = '42501'; end if;
  update public.review_notes set
    resolved_at = case when p_resolved then now() end,
    resolved_by_name = case when p_resolved then (select display_name from public.profiles where user_id = auth.uid()) end,
    response = coalesce(nullif(trim(p_response), ''), response)
  where id = p_id;
  if not found then raise exception 'الملاحظة غير موجودة'; end if;
end $$;

-- يحذف كاتب الملاحظة ملاحظته ما دامت مفتوحة، ومالك المشروع أي ملاحظة، والمراجع بلاغات الطلاب غير الصحيحة
create or replace function public.delete_note(p_id bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_reviewer();
  delete from public.review_notes where id = p_id and (public.is_admin() or (author = auth.uid() and resolved_at is null) or source = 'student');
  if not found then raise exception 'لا يمكن حذف هذه الملاحظة' using errcode = '42501'; end if;
end $$;

-- ---------- لوحة المؤشرات: أرقام مجمّعة فقط (لا أسماء طلاب) لكل الحسابات المفعّلة من الفريق ----------
drop function if exists public.get_dashboard();
create or replace function public.get_dashboard(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_now timestamptz := now(); v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  -- كل الأرقام للمقرر المختار: طلابه المسندون، وإجاباتهم على أسئلته
  return (with cq as (select q.id, q.thinking_level, l.chapter_id from questions q join objectives o on o.id = q.objective_id
              join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id where c.course_id = v_course),
    stu as (select p.* from profiles p join course_enrollments e on e.user_id = p.user_id and e.course_id = v_course where p.role = 'student'),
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
       where c.course_id = v_course),
    'byGroup', (select coalesce(jsonb_agg(jsonb_build_object('group', g, 'answers', n, 'correct', c)), '[]') from
       (select public._level_group(thinking_level) g, count(*) n, count(*) filter (where correct) c from ans group by 1) t),
    'notes', case when public.is_reviewer() then (select jsonb_build_object('open', count(*) filter (where n.resolved_at is null), 'n', count(*))
       from review_notes n join objectives o on o.id = n.objective_id join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
       where c.course_id = v_course) end
  ));
end $$;

-- ---------- حسابات الفريق (لمالك المشروع) ----------
create or replace function public.admin_list_staff() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', pr.user_id, 'username', split_part(u.email, '@', 1), 'name', pr.display_name,
      'role', pr.role, 'createdAt', pr.created_at, 'lastSignIn', u.last_sign_in_at, 'self', pr.user_id = auth.uid())
      order by case pr.role when 'admin' then 0 when 'reviewer' then 1 when 'supervisor' then 2 when 'principal' then 3 when 'viewer' then 4 else 5 end, pr.display_name), '[]')
    from profiles pr join auth.users u on u.id = pr.user_id
    where pr.role in ('admin', 'reviewer', 'viewer', 'supervisor', 'principal') or (pr.role = 'pending' and (pr.staff or not pr.managed)));
end $$;

-- تستدعيها دالة الحافة admin-users بتوكن مالك المشروع بعد إنشاء حساب الفريق
create or replace function public.admin_init_staff(p_id uuid, p_name text, p_role text) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if p_role not in ('reviewer', 'viewer', 'supervisor', 'principal') then raise exception 'الدور غير صالح'; end if;
  if not exists (select 1 from profiles where user_id = p_id and role = 'pending' and not managed) then raise exception 'الحساب ليس حسابًا جديدًا'; end if;
  update profiles set role = p_role, staff = true, display_name = coalesce(nullif(trim(p_name), ''), display_name) where user_id = p_id;
end $$;

-- تغيير الاسم أو الدور (أو الإيقاف بدور pending). لا يُمنح دور المالك من الواجهة، ولا يُعدَّل حساب مالك.
create or replace function public.admin_update_staff(p_id uuid, p_name text, p_role text) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if p_role not in ('reviewer', 'viewer', 'supervisor', 'principal', 'pending') then raise exception 'الدور غير صالح'; end if;
  if p_id = auth.uid() then raise exception 'لا يمكن تعديل حسابك من هنا'; end if;
  if not exists (select 1 from profiles where user_id = p_id and role <> 'admin' and role <> 'student' and (staff or not managed)) then raise exception 'الحساب ليس حساب فريق'; end if;
  update profiles set display_name = coalesce(nullif(trim(p_name), ''), display_name), role = p_role, staff = true where user_id = p_id;
end $$;

-- يُسمح بإعادة كلمة المرور وتغيير اسم المستخدم والحذف لأي حساب عدا حسابات المالك
create or replace function public.admin_can_manage(p_id uuid) returns boolean
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return exists (select 1 from profiles where user_id = p_id and role <> 'admin' and user_id <> auth.uid());
end $$;

-- الطلاب: حسابات الفريق الموقوفة لا تظهر في قائمة الطلاب
create or replace function public.admin_list_students() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from profiles where user_id = auth.uid() and role = 'admin') then raise exception 'للمشرف فقط' using errcode = '42501'; end if;
  return (with st as (
      select ps.user_id, count(distinct ps.id) sessions, count(a.question_id) answered, count(*) filter (where a.correct) correct, max(ps.created_at) last_active
      from practice_sessions ps left join practice_answers a on a.session_id = ps.id group by ps.user_id)
    select coalesce(jsonb_agg(jsonb_build_object('id', pr.user_id, 'username', split_part(u.email, '@', 1), 'name', pr.display_name,
      'grade', pr.grade, 'section', pr.section, 'role', pr.role, 'confirmed', pr.profile_confirmed, 'createdAt', pr.created_at,
      'sessions', coalesce(st.sessions, 0), 'answered', coalesce(st.answered, 0), 'correct', coalesce(st.correct, 0), 'lastActive', st.last_active,
      'courses', (select coalesce(jsonb_agg(e.course_id order by e.course_id), '[]') from course_enrollments e where e.user_id = pr.user_id))
      order by pr.grade nulls last, pr.section nulls last, pr.display_name), '[]')
    from profiles pr join auth.users u on u.id = pr.user_id left join st on st.user_id = pr.user_id
    where pr.managed and not pr.staff and pr.role in ('student', 'pending'));
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.is_admin(), public.add_note(text, text, text, bigint), public.get_notes(text, text),
  public.resolve_note(bigint, boolean, text), public.delete_note(bigint), public.get_dashboard(bigint),
  public.admin_list_staff(), public.admin_init_staff(uuid, text, text), public.admin_update_staff(uuid, text, text),
  public.admin_can_manage(uuid) to authenticated;
revoke execute on function public._require_admin(), public._note_json(public.review_notes) from authenticated;

-- =====================================================================
-- 2026-10-13: تعدد المقررات (المرحلة 0) — صفحة المقررات وإسنادها للطلاب
-- =====================================================================
-- المقررات كما تظهر في الصفحة الأولى، مع أرقام كل مقرر
create or replace function public.get_courses() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'code', c.code, 'title', c.title, 'grade', c.grade, 'term', c.term,
      'status', c.status, 'eta', c.eta, 'sortOrder', c.sort_order, 'kind', c.kind,
      'chapters', (select count(*) from chapters ch where ch.course_id = c.id),
      'objectives', (select count(*) from objectives o join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id where ch.course_id = c.id),
      'questions', (select count(*) from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
                    where ch.course_id = c.id and not q.excluded),
      'approved', (select count(*) from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
                    where ch.course_id = c.id and not q.excluded and q.status = 'approved'),
      'students', (select count(*) from course_enrollments e join profiles p on p.user_id = e.user_id where e.course_id = c.id and p.role = 'student'))
    order by c.sort_order, c.id), '[]') from courses c);
end $$;

-- إسناد مقرر لطلاب: add يضيف، set يجعله مقررهم الوحيد (نقل)، remove يلغيه. السجل السابق لا يُحذف أبدًا.
create or replace function public.admin_enroll(p_ids uuid[], p_course bigint, p_mode text default 'add') returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_n int;
begin
  perform public._require_admin();
  if p_mode not in ('add', 'set', 'remove') then raise exception 'إجراء غير صالح'; end if;
  if not exists (select 1 from courses where id = p_course) then raise exception 'المقرر غير موجود'; end if;
  if coalesce(array_length(p_ids, 1), 0) = 0 then raise exception 'لم يُحدد أي طالب'; end if;
  if p_mode = 'remove' then
    delete from course_enrollments where course_id = p_course and user_id = any(p_ids);
    get diagnostics v_n = row_count; return v_n;
  end if;
  if p_mode = 'set' then delete from course_enrollments where user_id = any(p_ids) and course_id <> p_course; end if;
  insert into course_enrollments (user_id, course_id)
    select user_id, p_course from profiles where user_id = any(p_ids) and role in ('student', 'pending') and managed and not staff
  on conflict do nothing;
  get diagnostics v_n = row_count;
  return (select count(*) from course_enrollments where course_id = p_course and user_id = any(p_ids));
end $$;

-- بعد إنشاء حسابات جديدة: إسنادها بأسماء المستخدمين (دالة الإنشاء لا تُرجع المعرّفات)
create or replace function public.admin_enroll_usernames(p_usernames text[], p_course bigint) returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_ids uuid[];
begin
  perform public._require_admin();
  select coalesce(array_agg(u.id), '{}') into v_ids from auth.users u
    where split_part(u.email, '@', 1) = any(select lower(trim(x)) from unnest(p_usernames) x);
  if cardinality(v_ids) = 0 then return 0; end if;
  return public.admin_enroll(v_ids, p_course, 'add');
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.get_courses(), public.admin_enroll(uuid[], bigint, text), public.admin_enroll_usernames(text[], bigint) to authenticated;
revoke execute on function public._default_course() from authenticated;

-- =====================================================================
-- 2026-10-16: حماية البنك من النسخ والنشر (المعلم والمشرف التربوي والمدير)
--   البنك كاملًا بإجاباته لمالك المشروع والمراجع فقط. غيرهما يستلم الأسئلة دون إجابات (get_bank)،
--   والإجابات في صفحة الهدف الواحد، ومفتاح الاختبار لأسئلة الاختبار المختارة فقط (get_exam_answers).
-- =====================================================================
create or replace function public._restricted() returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select role in ('viewer', 'supervisor', 'principal') from public.profiles where user_id = auth.uid()), false)
$$;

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
    from questions q join question_answers a on a.question_id = q.id where q.id = any(v_ids) and not q.excluded);
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.get_exam_answers(bigint[]) to authenticated;
revoke execute on function public._restricted() from authenticated;

-- =====================================================================
-- 2026-10-18: نطاق المعلم — يرى مقرراته الجاهزة وطلابه المسندين له فقط
--   المعلم (دور viewer) وحده يتقيّد: المقررات التي يسندها له مالك المشروع (الجاهزة فقط)، وتقدم طلابه المسندين وحدهم.
--   كل الأدوار الأخرى (المالك، المراجع، المشرف التربوي، المدير، الطالب) لا يتغير شيء في ما ترى ولا في سلوكها.
--   لا يُحذف ولا يُعدَّل أي شيء من جلسات التدريب وإجابات الطلاب ونتائجهم؛ كل الإضافات قراءة وتقييد فقط.
--   الإغلاق في قاعدة البيانات نفسها (السياسات والدوال) لا في الواجهة فقط.
-- =====================================================================
create table if not exists public.teacher_courses (
  teacher_id uuid not null references public.profiles(user_id) on delete cascade,
  course_id bigint not null references public.courses(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (teacher_id, course_id)
);
create table if not exists public.teacher_students (
  teacher_id uuid not null references public.profiles(user_id) on delete cascade,
  student_id uuid not null references public.profiles(user_id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (teacher_id, student_id)
);
create index if not exists idx_teacher_students_student on public.teacher_students(student_id);
alter table public.teacher_courses enable row level security;
alter table public.teacher_students enable row level security;
revoke all on public.teacher_courses, public.teacher_students from anon, authenticated;

-- علامات التنفيذ لمرة واحدة (تبقى الترقية آمنة عند إعادة تنفيذ schema.sql)
create table if not exists public.schema_flags (key text primary key, at timestamptz not null default now());
alter table public.schema_flags enable row level security;
revoke all on public.schema_flags from anon, authenticated;
-- مرة واحدة: كل معلم حالي يبقى يرى ما كان يراه قبل التقييد تمامًا (كل المقررات الجاهزة وكل الطلاب المسجلين في أي مقرر)،
-- فلا يتغير شيء عليه حتى يضيّق المالك الإسناد من «حسابات الفريق». المعلم الجديد لاحقًا يبدأ بلا إسناد.
do $$ begin
  if not exists (select 1 from public.schema_flags where key = 'teacher_scope_2026_10_18') then
    insert into public.teacher_courses (teacher_id, course_id)
      select p.user_id, c.id from public.profiles p cross join public.courses c where p.role = 'viewer' and c.status = 'ready' on conflict do nothing;
    insert into public.teacher_students (teacher_id, student_id)
      select t.user_id, s.user_id from public.profiles t cross join public.profiles s
       where t.role = 'viewer' and s.role = 'student'
         and exists (select 1 from public.course_enrollments e where e.user_id = s.user_id) on conflict do nothing;
    insert into public.schema_flags (key) values ('teacher_scope_2026_10_18');
  end if;
end $$;

-- هل يستطيع الحساب الحالي قراءة هذا المقرر؟ المعلم وحده مقيّد بما أُسند له (الجاهز فقط)؛ غيره كما كان.
create or replace function public._course_ok(p_course bigint) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select case when (select role from public.profiles where user_id = auth.uid()) = 'viewer'
    then exists (select 1 from public.teacher_courses t join public.courses c on c.id = t.course_id
                 where t.teacher_id = auth.uid() and t.course_id = p_course and c.status = 'ready')
    else true end
$$;
create or replace function public._require_course(p_course bigint) returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if public.my_role() = 'viewer' and (p_course is null or not public._course_ok(p_course)) then
    raise exception 'هذا المقرر غير متاح لحسابك' using errcode = '42501';
  end if;
end $$;
-- المقرر الافتراضي لكل حساب: أول مقرر متاح له (الجاهز أولًا)؛ لا شيء إن لم يُسند له مقرر
create or replace function public._default_course() returns bigint
language sql stable security definer set search_path = public, pg_temp as $$
  select c.id from public.courses c where public._course_ok(c.id) order by (c.status = 'ready') desc, c.sort_order, c.id limit 1
$$;
-- مقرر الصف/الهدف/السؤال (للسياسات)
create or replace function public._course_of_lesson(p_lesson bigint) returns bigint
language sql stable security definer set search_path = public, pg_temp as $$
  select c.course_id from public.lessons l join public.chapters c on c.id = l.chapter_id where l.id = p_lesson
$$;
create or replace function public._course_of_objective(p_obj bigint) returns bigint
language sql stable security definer set search_path = public, pg_temp as $$
  select c.course_id from public.objectives o join public.lessons l on l.id = o.lesson_id join public.chapters c on c.id = l.chapter_id where o.id = p_obj
$$;
create or replace function public._course_of_question(p_q bigint) returns bigint
language sql stable security definer set search_path = public, pg_temp as $$
  select c.course_id from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id
    join public.chapters c on c.id = l.chapter_id where q.id = p_q
$$;
-- الطلاب الذين يراهم الحساب الحالي: المعلم طلابه المسندون فقط، وغيره من الطاقم كل الطلاب
create or replace function public._visible_student(p_student uuid) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select case when (select role from public.profiles where user_id = auth.uid()) = 'viewer'
    then exists (select 1 from public.teacher_students ts where ts.teacher_id = auth.uid() and ts.student_id = p_student)
    else true end
$$;

-- سياسات القراءة المباشرة للجداول: تُقيَّد بالمقررات المتاحة للحساب
drop policy if exists courses_read on public.courses;
create policy courses_read on public.courses for select to authenticated
  using (public.is_member() and public._course_ok(id));
drop policy if exists chapters_read on public.chapters;
create policy chapters_read on public.chapters for select to authenticated using (public.is_member() and public._course_ok(course_id));
drop policy if exists lessons_read on public.lessons;
create policy lessons_read on public.lessons for select to authenticated using (public.is_member() and public._course_ok(public._course_of_lesson(id)));
drop policy if exists objectives_read on public.objectives;
create policy objectives_read on public.objectives for select to authenticated using (public.is_member() and public._course_ok(public._course_of_lesson(lesson_id)));
drop policy if exists supplements_read on public.supplements;
create policy supplements_read on public.supplements for select to authenticated using (public.is_member() and public._course_ok(public._course_of_objective(objective_id)));
drop policy if exists questions_read on public.questions;
create policy questions_read on public.questions for select to authenticated
  using (public.is_member() and (not excluded or public.is_reviewer()) and public._course_ok(public._course_of_objective(objective_id)));
drop policy if exists answers_read on public.question_answers;
create policy answers_read on public.question_answers for select to authenticated using (public.is_member() and public._course_ok(public._course_of_question(question_id)));

-- المقررات في الصفحة الأولى: المعلم يرى مقرراته المسندة فقط، وأعداد طلابه هو
create or replace function public.get_courses() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'code', c.code, 'title', c.title, 'grade', c.grade, 'term', c.term,
      'status', c.status, 'eta', c.eta, 'sortOrder', c.sort_order, 'kind', c.kind,
      'chapters', (select count(*) from chapters ch where ch.course_id = c.id),
      'objectives', (select count(*) from objectives o join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id where ch.course_id = c.id),
      'questions', (select count(*) from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
                    where ch.course_id = c.id and not q.excluded),
      'approved', (select count(*) from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
                    where ch.course_id = c.id and not q.excluded and q.status = 'approved'),
      'students', (select count(*) from course_enrollments e join profiles p on p.user_id = e.user_id
                    where e.course_id = c.id and p.role = 'student' and public._visible_student(e.user_id)))
    order by c.sort_order, c.id), '[]')
    from courses c where public._course_ok(c.id));
end $$;

create or replace function public.get_stats(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  return public._stats_data(v_course);
end $$;

create or replace function public.get_chapters(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  return public._chapters_data(v_course);
end $$;

create or replace function public.get_chapter(p_number int, p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare c public.chapters; v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  select * into c from chapters where number = p_number and course_id = v_course;
  if not found then raise exception 'الفصل غير موجود' using errcode = 'P0002'; end if;
  return to_jsonb(c) || jsonb_build_object('lessons', (select coalesce(jsonb_agg(to_jsonb(l) || jsonb_build_object('objectives',
    (select coalesce(jsonb_agg(public._objective_json(o) || jsonb_build_object(
        'mcq', (select count(*) from questions q where q.objective_id = o.id and q.type = 'mcq' and not q.excluded),
        'essay', (select count(*) from questions q where q.objective_id = o.id and q.type = 'essay' and not q.excluded)) order by o.number), '[]')
     from objectives o where o.lesson_id = l.id)) order by l.number), '[]') from lessons l where l.chapter_id = c.id));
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
  if not public._course_ok(c.course_id) then raise exception 'الهدف غير موجود' using errcode = 'P0002'; end if;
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
    where c.course_id = v_course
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
    where q.id = any(v_ids) and not q.excluded and public._course_ok(public._course_of_objective(q.objective_id)));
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
      and public._course_ok(public._course_of_objective(q.objective_id));
  if not found then raise exception 'السؤال غير موجود أو الاختيار غير صالح'; end if;
  return jsonb_build_object('correct', p_choice = r.correct_index, 'correctIndex', r.correct_index,
    'explanation', r.explanation, 'distractorNote', nullif(r.distractor_notes->>p_choice, ''));
end $$;

-- تقدم الطلاب: المعلم يرى طلابه المسندين فقط وعلى مقرر متاح له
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
           join chapters c on c.id = l.chapter_id where c.course_id = v_course),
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

-- لوحة المؤشرات: مقرر متاح للحساب، وطلاب المعلم المسندون فقط في الأرقام
create or replace function public.get_dashboard(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_now timestamptz := now(); v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_member();
  perform public._require_course(v_course);
  -- كل الأرقام للمقرر المختار: طلابه المسندون، وإجاباتهم على أسئلته
  return (with cq as (select q.id, q.thinking_level, l.chapter_id from questions q join objectives o on o.id = q.objective_id
              join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id where c.course_id = v_course),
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
       where c.course_id = v_course),
    'byGroup', (select coalesce(jsonb_agg(jsonb_build_object('group', g, 'answers', n, 'correct', c)), '[]') from
       (select public._level_group(thinking_level) g, count(*) n, count(*) filter (where correct) c from ans group by 1) t),
    'notes', case when public.is_reviewer() then (select jsonb_build_object('open', count(*) filter (where n.resolved_at is null), 'n', count(*))
       from review_notes n join objectives o on o.id = n.objective_id join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
       where c.course_id = v_course) end
  ));
end $$;

-- ---------- إسناد المقررات والطلاب للمعلم (لمالك المشروع) ----------
create or replace function public.admin_list_staff() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', pr.user_id, 'username', split_part(u.email, '@', 1), 'name', pr.display_name,
      'role', pr.role, 'createdAt', pr.created_at, 'lastSignIn', u.last_sign_in_at, 'self', pr.user_id = auth.uid(),
      'assignedCourses', case when pr.role = 'viewer' then (select count(*) from teacher_courses t where t.teacher_id = pr.user_id) end,
      'assignedStudents', case when pr.role = 'viewer' then (select count(*) from teacher_students t where t.teacher_id = pr.user_id) end)
      order by case pr.role when 'admin' then 0 when 'reviewer' then 1 when 'supervisor' then 2 when 'principal' then 3 when 'viewer' then 4 else 5 end, pr.display_name), '[]')
    from profiles pr join auth.users u on u.id = pr.user_id
    where pr.role in ('admin', 'reviewer', 'viewer', 'supervisor', 'principal') or (pr.role = 'pending' and (pr.staff or not pr.managed)));
end $$;

create or replace function public.admin_get_teacher(p_id uuid) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if not exists (select 1 from profiles where user_id = p_id and role = 'viewer') then raise exception 'الحساب ليس حساب معلم'; end if;
  return jsonb_build_object(
    'courses', (select coalesce(jsonb_agg(course_id order by course_id), '[]') from teacher_courses where teacher_id = p_id),
    'students', (select coalesce(jsonb_agg(student_id), '[]') from teacher_students where teacher_id = p_id));
end $$;

-- يستبدل إسناد المعلم كاملًا: المقررات والطلاب. الطلاب المسندون حسابات طلاب مُدارة فقط.
create or replace function public.admin_set_teacher(p_id uuid, p_courses bigint[], p_students uuid[]) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_c int; v_s int;
begin
  perform public._require_admin();
  if not exists (select 1 from profiles where user_id = p_id and role = 'viewer') then raise exception 'الحساب ليس حساب معلم'; end if;
  p_courses := coalesce(p_courses, '{}'); p_students := coalesce(p_students, '{}');
  if cardinality(p_students) > 2000 then raise exception 'عدد الطلاب كبير'; end if;
  delete from teacher_courses where teacher_id = p_id;
  insert into teacher_courses (teacher_id, course_id) select p_id, c.id from courses c where c.id = any(p_courses);
  get diagnostics v_c = row_count;
  delete from teacher_students where teacher_id = p_id;
  insert into teacher_students (teacher_id, student_id)
    select p_id, p.user_id from profiles p where p.user_id = any(p_students) and p.role = 'student' and p.managed and not p.staff;
  get diagnostics v_s = row_count;
  return jsonb_build_object('courses', v_c, 'students', v_s);
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.admin_get_teacher(uuid), public.admin_set_teacher(uuid, bigint[], uuid[]), public.admin_list_staff() to authenticated;
-- سياسات RLS تستدعي هذه الدوال بدور المستخدم: تُمنح للمستخدم المسجل (تكشف له فقط أن المقرر متاح أم لا ورقم مقرر السؤال)
grant execute on function public._course_ok(bigint), public._course_of_lesson(bigint), public._course_of_objective(bigint), public._course_of_question(bigint) to authenticated;
-- الدوال الداخلية الأخرى لا تُستدعى من الواجهة
revoke execute on function public._require_course(bigint), public._default_course(), public._visible_student(uuid) from authenticated;

-- =====================================================================
-- 2026-10-18: قائمة التميّز — ترتيب المتدربين في الشعبة
--   النقاط تكافئ التدريب الجاد والمنتظم لا التخمين: صافي الإجابات (+1 صحيحة، −1/(عدد البدائل − 1) خاطئة: −½ لثلاثة بدائل و−⅓ لأربعة، 2026-10-26، مضروبًا في معامل المستوى: أساسي ×1، تطبيق ×1.1، تفكير عليا ×1.2)،
--   إجابات أسرع من 3 ثوانٍ لا تُحسب، وأول 50 إجابة صالحة في اليوم فقط، و+3 لكل يوم تدريب جاد (حتى 20)،
--   والمحاولة الثانية لسؤال سبق أن أجاب عنه: +½ صحيحة و−½ خاطئة (بلا معامل مستوى، وما بعدها لا يُحتسب؛ 2026-10-26 بدل +1 لتصحيح الخطأ).
--   شرط دخول الترتيب: 30 إجابة صالحة في 3 أيام على الأقل.
--   إضافات قراءة فقط: لا تعدّل ولا تحذف أي شيء من جلسات التدريب وإجابات الطلاب.
-- =====================================================================
alter table public.profiles add column if not exists rank_since timestamptz;
create table if not exists public.rank_terms (
  id bigint generated by default as identity primary key,
  started_at timestamptz not null,
  started_by uuid,
  note text
);
alter table public.rank_terms enable row level security;
revoke all on public.rank_terms from anon, authenticated;
-- بداية أول فصل: من أول جلسة تدريب موجودة (فلا يضيع شيء مما تدرّب عليه الطلاب)
insert into public.rank_terms (started_at, note)
  select coalesce((select min(created_at) from public.practice_sessions), now()), 'بداية احتساب نقاط التميّز'
  where not exists (select 1 from public.rank_terms);

-- حد «قريب من التخمين» للمقرر بالنسبة المئوية: 1.2 × احتمال الإصابة عشوائيًا (2026-10-26)
--   ثلاثة بدائل (كيمياء 2-1) → 40%، وأربعة بدائل (كيمياء 1 و3) → 30% كما كان
create or replace function public._guess_floor(p_course bigint) returns numeric
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(round(120 * avg(1.0 / jsonb_array_length(q.options))), 30)
  from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id
  join public.chapters c on c.id = l.chapter_id
  where c.course_id = p_course and q.type = 'mcq' and jsonb_array_length(q.options) > 1
$$;
revoke execute on function public._guess_floor(bigint) from anon, public;

-- نقاط كل طالب في المقرر (داخلية): تُستدعى من الدوال المحمية أدناه فقط
drop function if exists public._rank_rows(bigint, uuid[]);
create or replace function public._rank_rows(p_course bigint, p_ids uuid[])
returns table (user_id uuid, attempts int, valid int, correct int, rushed int, days_any int, days_active int, repeats int, net numeric, score numeric, weeks_kept int, repeat_net numeric,
  elite boolean, elite_have int, elite_need int, elite_n int, elite_bonus int, elite_cur_k int)
language sql stable security definer set search_path = public, pg_temp as $$
  with term as (select max(started_at) s from public.rank_terms),
  gf as (select public._guess_floor(p_course) f),
  cq as (select q.id, public._level_group(q.thinking_level) g, jsonb_array_length(q.options) k,
           (q.type = 'mcq' and q.status = 'approved' and not q.excluded) ok from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id
         join public.chapters c on c.id = l.chapter_id where c.course_id = p_course),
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

-- قائمة التميّز للطالب: أفضل 5 في شعبته (بالاسم كاملًا) وترتيبه هو
-- تهنئة دخول «النخبة» تظهر مرة واحدة لكل فصل دراسي (تُحفظ في الحساب لا في الجهاز)
alter table public.profiles add column if not exists elite_seen_at timestamptz;
create or replace function public.student_leaderboard(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare me public.profiles; v_course bigint; v_ids uuid[]; v_res jsonb;
  v_rules jsonb := jsonb_build_object('minValid', 30, 'minDays', 3, 'rushSecs', 3, 'dailyCap', 50, 'dayBonus', 3, 'dayCap', 20, 'dayMin', 10, 'dayAcc', 50, 'weekBonus', 2, 'weekValid', 30, 'weekDays', 3, 'repeatPts', 0.5, 'rushMaxPct', 40,
    'elitePct', 80, 'eliteGapDays', 7, 'eliteBlock', 250, 'eliteReward', 100, 'eliteAcc', 80, 'eliteDailyCap', 50);
begin
  perform public._require_student();
  select * into me from profiles where user_id = auth.uid();
  select c.id into v_course from course_enrollments e join courses c on c.id = e.course_id and c.status = 'ready'
    where e.user_id = auth.uid() and (p_course is null or c.id = p_course) order by c.sort_order, c.id limit 1;
  if v_course is not null then v_rules := v_rules || jsonb_build_object('guessFloor', public._guess_floor(v_course)); end if;
  if v_course is null or coalesce(trim(me.section), '') = '' then
    return jsonb_build_object('available', false, 'reason', case when v_course is null then 'course' else 'section' end, 'rules', v_rules);
  end if;
  select array_agg(p.user_id) into v_ids from profiles p join course_enrollments e on e.user_id = p.user_id and e.course_id = v_course
    where p.role = 'student' and p.section = me.section;
  with rws as materialized (
    select r.*, p.display_name nm,
      (r.valid >= 30 and r.days_any >= 3 and (r.attempts = 0 or 100.0 * r.rushed / r.attempts <= 40)) elig
    from public._rank_rows(v_course, v_ids) r join public.profiles p on p.user_id = r.user_id),
  ranked as materialized (
    select w.*, case when w.elig then row_number() over (partition by w.elig order by w.score desc, (w.correct::numeric / nullif(w.valid, 0)) desc nulls last, w.days_any desc, w.user_id) end rnk
    from rws w),
  st as (select count(*) filter (where elig)::int n from ranked),
  med as (select score from ranked, st where elig and rnk = ceil(st.n / 2.0)::int),
  mine as (select m.*, case when m.rnk is null then null when m.rnk <= ceil(st.n / 2.0) then 'top' when m.rnk <= ceil(st.n * 0.75) then 'q3' else 'q4' end band
           from ranked m, st where m.user_id = auth.uid())
  select jsonb_build_object('available', true, 'courseId', v_course, 'section', me.section, 'rules', v_rules,
    'n', (select n from st), 'classSize', cardinality(v_ids),
    'me', jsonb_build_object('eligible', coalesce((select elig from mine), false), 'rank', (select case when band = 'top' then rnk end from mine), 'band', (select band from mine),
      'score', coalesce((select score from mine), 0), 'net', coalesce((select net from mine), 0), 'valid', coalesce((select valid from mine), 0),
      'attempts', coalesce((select attempts from mine), 0), 'correct', coalesce((select correct from mine), 0), 'activeDays', coalesce((select days_any from mine), 0),
      'repeats', coalesce((select repeats from mine), 0), 'repeatNet', coalesce((select repeat_net from mine), 0),
      'fast', coalesce((select attempts >= 10 and 100.0 * rushed / nullif(attempts, 0) > 40 from mine), false),
      'needValid', greatest(0, 30 - coalesce((select valid from mine), 0)), 'needDays', greatest(0, 3 - coalesce((select days_any from mine), 0)),
      'elite', coalesce((select elite from mine), false), 'eliteHave', coalesce((select elite_have from mine), 0), 'eliteNeed', coalesce((select elite_need from mine), 0),
      'eliteN', coalesce((select elite_n from mine), 0), 'eliteBonus', coalesce((select elite_bonus from mine), 0), 'eliteCurK', coalesce((select elite_cur_k from mine), 0),
      'eliteNew', coalesce((select elite from mine), false) and (me.elite_seen_at is null
        or me.elite_seen_at < greatest((select max(started_at) from rank_terms), coalesce(me.rank_since, '-infinity'::timestamptz))),
      'pointsToMedian', (select case when band in ('q3', 'q4') then greatest(0.1, round((select score from med) - mine.score + 0.1, 1)) end from mine)),
    'top', (select coalesce(jsonb_agg(jsonb_build_object('rank', t.rnk, 'name', t.nm, 'score', t.score, 'elite', t.elite, 'me', t.user_id = auth.uid()) order by t.rnk), '[]')
      from (select x.rnk, x.score, x.user_id, x.elite,
              trim(regexp_replace(x.nm, '\s+', ' ', 'g')) nm
            from ranked x where x.elig and x.rnk <= 5) t))
  into v_res;
  return v_res;
end $$;

create or replace function public.student_elite_seen() returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_student();
  update profiles set elite_seen_at = now() where user_id = auth.uid();
end $$;
revoke execute on function public.student_elite_seen() from anon, public;
grant execute on function public.student_elite_seen() to authenticated;

-- جودة التدريب للمعلم والمالك والمراجع: طلاب المعلم المسندون فقط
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
      'activeDays', r.days_any,
      -- يحتاج متابعة: إجابات سريعة جدًا، أو نسبة صحة قريبة من التخمين (_guess_floor: 40% لثلاثة بدائل، 30% لأربعة)
      'quality', case when r.attempts >= 10 and 100.0 * r.rushed / r.attempts > 40 then 'watch'
                      when r.valid >= 30 and 100.0 * r.correct / r.valid <= public._guess_floor(v_course) then 'watch'
                      when r.valid >= 30 then 'serious' else 'low' end)), '[]')
    from public._rank_rows(v_course, coalesce(v_ids, '{}')) r join auth.users u on u.id = r.user_id);
end $$;

-- بدء فصل دراسي جديد: تُصفَّر النقاط (لا يُحذف شيء من سجل التدريب)
create or replace function public.admin_get_rank_term() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return jsonb_build_object('startedAt', (select max(started_at) from rank_terms), 'terms', (select count(*) from rank_terms));
end $$;
create or replace function public.admin_start_new_term(p_note text default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  insert into rank_terms (started_at, started_by, note) values (now(), auth.uid(), nullif(trim(coalesce(p_note, '')), ''));
  return public.admin_get_rank_term();
end $$;

-- نقل الطالب إلى صف آخر يصفّر نقاطه (يبدأ احتسابه من لحظة النقل)؛ باقي السلوك كما كان
create or replace function public.admin_update_student(p_id uuid, p_name text, p_section text, p_role text, p_grade text default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from profiles where user_id = auth.uid() and role = 'admin') then raise exception 'للمشرف فقط' using errcode = '42501'; end if;
  if p_role not in ('student', 'pending') then raise exception 'الدور غير صالح'; end if;
  if not exists (select 1 from profiles where user_id = p_id and managed and role in ('student', 'pending')) then raise exception 'الحساب ليس حساب طالب'; end if;
  update profiles set display_name = coalesce(nullif(trim(p_name), ''), display_name), section = nullif(trim(p_section), ''),
    rank_since = case when grade is not null and nullif(trim(p_grade), '') is not null and grade is distinct from nullif(trim(p_grade), '') then now() else rank_since end,
    grade = nullif(trim(p_grade), ''), role = p_role where user_id = p_id;
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.student_leaderboard(bigint), public.teacher_training_quality(bigint), public.admin_get_rank_term(),
  public.admin_start_new_term(text), public.admin_update_student(uuid, text, text, text, text) to authenticated;
revoke execute on function public._rank_rows(bigint, uuid[]) from authenticated;

-- =====================================================================
-- 2026-10-19: الرصيد — استبدال نقاط التميّز بدرجات
--   كل 50 نقطة (يضبطها المالك) = درجة تُضاف إلى رصيد الطالب ويرصدها المعلم.
--   نقاط الترتيب لا تنقص أبدًا: «المتاح» = نقاط الفصل − ما استُبدل منها في الفصل نفسه.
--   شروط: ألا يكون «يحتاج متابعة»، وسقف أسبوعي (افتراضيًا درجتان)، ومفتاح إيقاف بسبب.
--   مكافأة «يوم تدريب جاد» (+3) تشترط الآن صحة 50% فأكثر في ذلك اليوم حتى لا تُنال بالتخمين.
--   إضافات فقط: لا تعدّل ولا تحذف شيئًا من جلسات التدريب وإجابات الطلاب.
-- =====================================================================
create table if not exists public.grade_settings (
  id int primary key default 1 check (id = 1),
  points_per_grade int not null default 50 check (points_per_grade between 1 and 10000),
  weekly_cap int not null default 2 check (weekly_cap between 0 and 50),
  enabled boolean not null default true,
  disabled_reason text,
  updated_at timestamptz not null default now(),
  updated_by uuid
);
alter table public.grade_settings add column if not exists teacher_coupon_max int not null default 200 check (teacher_coupon_max between 1 and 500);
alter table public.grade_settings add column if not exists teacher_weekly_quota int not null default 300 check (teacher_weekly_quota between 0 and 100000);
insert into public.grade_settings (id) values (1) on conflict (id) do nothing;
create table if not exists public.grade_redemptions (
  id bigint generated by default as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  course_id bigint not null,
  grades int not null check (grades > 0),
  points int not null check (points > 0),
  status text not null default 'pending' check (status in ('pending', 'recorded', 'cancelled')),
  created_at timestamptz not null default now(),
  recorded_at timestamptz, recorded_by uuid,
  cancelled_at timestamptz, cancelled_by uuid, cancel_reason text
);
create index if not exists grade_redemptions_user_idx on public.grade_redemptions (user_id, created_at);
create index if not exists grade_redemptions_course_idx on public.grade_redemptions (course_id, status);
-- كوبونات النقاط: يصدرها المعلم أو المالك، ويدخل الطالب الكود فتزيد نقاطه المتاحة (لا تدخل في نقاط الترتيب)
create table if not exists public.point_coupons (
  id bigint generated by default as identity primary key,
  code text not null unique,
  points int not null check (points between 1 and 500),
  note text,
  created_by uuid not null,
  created_by_name text,
  created_at timestamptz not null default now(),
  expires_at timestamptz not null,
  status text not null default 'active' check (status in ('active', 'redeemed', 'cancelled')),
  redeemed_by uuid, redeemed_course bigint, redeemed_at timestamptz,
  cancelled_at timestamptz
);
create index if not exists point_coupons_user_idx on public.point_coupons (redeemed_by, redeemed_at);
create table if not exists public.coupon_attempts (id bigint generated by default as identity primary key, user_id uuid not null, at timestamptz not null default now());
create index if not exists coupon_attempts_idx on public.coupon_attempts (user_id, at);
alter table public.point_coupons enable row level security;
alter table public.coupon_attempts enable row level security;
revoke all on public.point_coupons, public.coupon_attempts from anon, authenticated;
alter table public.grade_settings enable row level security;
alter table public.grade_redemptions enable row level security;
revoke all on public.grade_settings, public.grade_redemptions from anon, authenticated;

-- أيام التدريب الصالحة لطالب في نافذة الفصل الحالية (نفس قواعد _rank_rows)
create or replace function public._rank_days(p_course bigint, p_user uuid)
returns table (d date, valid int, correct int)
language sql stable security definer set search_path = public, pg_temp as $$
  with term as (select max(started_at) s from public.rank_terms),
  cq as (select q.id from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id
         join public.chapters c on c.id = l.chapter_id where c.course_id = p_course),
  raw as (
    select a.question_id, a.correct, a.answered_at,
      extract(epoch from (a.answered_at - coalesce(lag(a.answered_at) over (partition by a.session_id order by a.answered_at), s.created_at))) as secs
    from public.practice_answers a join public.practice_sessions s on s.id = a.session_id
    where s.user_id = p_user and a.question_id in (select id from cq)),
  win as (select r.* from raw r join public.profiles p on p.user_id = p_user
          where r.answered_at >= greatest((select s from term), coalesce(p.rank_since, '-infinity'::timestamptz))),
  first as (select * from (select w.*, row_number() over (partition by w.question_id order by w.answered_at) rn from win w) x where rn = 1)
  select (f.answered_at at time zone 'Asia/Riyadh')::date, count(*)::int, (count(*) filter (where f.correct))::int
  from first f where f.secs >= 3 group by 1
$$;

-- حالة رصيد الطالب (داخلية)
drop function if exists public._grade_state(uuid, bigint);
create or replace function public._grade_state(p_user uuid, p_course bigint)
returns table (score numeric, valid int, attempts int, correct int, rushed int, days_any int, elig boolean, watch boolean, spent int, week_used int, weeks_kept int, bonus int)
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare r record; v_since timestamptz; v_week timestamptz;
begin
  select * into r from public._rank_rows(p_course, array[p_user]);
  select greatest((select max(started_at) from rank_terms), coalesce(p.rank_since, '-infinity'::timestamptz)) into v_since from profiles p where p.user_id = p_user;
  v_week := (date_trunc('week', (now() at time zone 'Asia/Riyadh') + interval '1 day') - interval '1 day') at time zone 'Asia/Riyadh';
  score := coalesce(r.score, 0); valid := coalesce(r.valid, 0); attempts := coalesce(r.attempts, 0); correct := coalesce(r.correct, 0);
  rushed := coalesce(r.rushed, 0); days_any := coalesce(r.days_any, 0); weeks_kept := coalesce(r.weeks_kept, 0);
  elig := valid >= 30 and days_any >= 3 and (attempts = 0 or 100.0 * rushed / attempts <= 40);
  watch := (attempts >= 10 and 100.0 * rushed / attempts > 40) or (valid >= 30 and 100.0 * correct / valid <= public._guess_floor(p_course));
  select coalesce(sum(g.points), 0)::int into spent from grade_redemptions g
    where g.user_id = p_user and g.course_id = p_course and g.status <> 'cancelled' and g.created_at >= v_since;
  select coalesce(sum(c.points), 0)::int into bonus from point_coupons c
    where c.redeemed_by = p_user and c.redeemed_course = p_course and c.status = 'redeemed' and c.redeemed_at >= v_since;
  -- مكافآت المهام المنجزة في الموعد (لا تدخل نقاط الترتيب، كالكوبونات)
  bonus := bonus + coalesce((select sum(cr.reward_pts) from comm_recipients cr join comms cm on cm.id = cr.comm_id
    where cr.student_id = p_user and cr.status = 'done' and cr.reward_pts > 0 and cm.course_id = p_course and cr.done_at >= v_since), 0)::int;
  select coalesce(sum(g.grades), 0)::int into week_used from grade_redemptions g
    where g.user_id = p_user and g.status <> 'cancelled' and g.created_at >= v_week;
  return next;
end $$;

create or replace function public._student_course(p_course bigint) returns bigint
language sql stable security definer set search_path = public, pg_temp as $$
  select c.id from course_enrollments e join courses c on c.id = e.course_id and c.status = 'ready'
  where e.user_id = auth.uid() and (p_course is null or c.id = p_course) order by c.sort_order, c.id limit 1
$$;

-- رصيد الطالب: النقاط المتاحة والدرجات وسجل الاستبدال
create or replace function public.student_balance(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint; s record; g public.grade_settings; v_pending int; v_recorded int; v_streak int := 0;
  v_today date := (now() at time zone 'Asia/Riyadh')::date; v_wstart date; v_wv int := 0; v_wd int := 0; v_wc int := 0; v_tv int := 0; v_tc int := 0; v_avail numeric; v_blocked text; v_ready int; v_left int;
begin
  perform public._require_student();
  v_course := public._student_course(p_course);
  select * into g from grade_settings where id = 1;
  if v_course is null then return jsonb_build_object('available', false, 'reason', 'course'); end if;
  select * into s from public._grade_state(auth.uid(), v_course);
  v_avail := greatest(s.score + s.bonus - s.spent, 0);
  v_ready := floor(v_avail / g.points_per_grade)::int;
  v_left := greatest(g.weekly_cap - s.week_used, 0);
  v_blocked := case when not g.enabled then 'disabled' when s.watch then 'watch'
    when v_left = 0 then 'weeklyCap' when v_ready < 1 then 'insufficient' end;
  select coalesce(sum(grades) filter (where status = 'pending'), 0), coalesce(sum(grades) filter (where status = 'recorded'), 0)
    into v_pending, v_recorded from grade_redemptions where user_id = auth.uid() and course_id = v_course;
  v_wstart := (date_trunc('week', v_today + 1) - interval '1 day')::date;
  select coalesce(sum(valid), 0), coalesce(sum(correct), 0) into v_tv, v_tc from public._rank_days(v_course, auth.uid()) where d = v_today;
  select coalesce(sum(valid), 0), count(*), coalesce(sum(correct), 0) into v_wv, v_wd, v_wc from public._rank_days(v_course, auth.uid()) where d >= v_wstart;
  select coalesce(max(n) filter (where last_d >= v_today - 1), 0) into v_streak from (
    select max(d) last_d, count(*)::int n from (
      select d, d - (row_number() over (order by d))::int grp from public._rank_days(v_course, auth.uid()) where valid >= 10 and 2 * correct >= valid) z group by grp) y;
  return jsonb_build_object('available', true, 'courseId', v_course,
    'settings', jsonb_build_object('rate', g.points_per_grade, 'weeklyCap', g.weekly_cap, 'enabled', g.enabled, 'reason', g.disabled_reason),
    'points', round(v_avail, 1), 'score', s.score, 'spent', s.spent, 'bonus', s.bonus, 'ready', v_ready,
    'toNext', round(g.points_per_grade - (v_avail - v_ready * g.points_per_grade), 1),
    'pending', v_pending, 'recorded', v_recorded, 'weekUsed', s.week_used, 'weekLeft', v_left,
    'eligible', s.elig, 'blocked', v_blocked, 'needValid', greatest(0, 30 - s.valid), 'needDays', greatest(0, 3 - s.days_any),
    'streak', v_streak, 'weeksKept', s.weeks_kept,
    'week', jsonb_build_object('valid', v_wv, 'days', v_wd, 'accuracy', round(100.0 * v_wc / nullif(v_wv, 0)), 'floor', public._guess_floor(v_course), 'kept', v_wv >= 30 and v_wd >= 3 and coalesce(100.0 * v_wc / nullif(v_wv, 0) > public._guess_floor(v_course), false)), 'today', jsonb_build_object('valid', v_tv, 'correct', v_tc, 'done', v_tv >= 10 and 2 * v_tc >= v_tv),
    'history', (select coalesce(jsonb_agg(jsonb_build_object('id', h.id, 'grades', h.grades, 'points', h.points, 'status', h.status, 'at', h.created_at,
        'recordedAt', h.recorded_at, 'reason', h.cancel_reason) order by h.created_at desc), '[]')
      from (select * from grade_redemptions where user_id = auth.uid() order by created_at desc limit 30) h));
end $$;

-- استبدال النقاط بدرجات: خصم فوري، وللمعلم حق الإلغاء بسبب
create or replace function public.student_redeem(p_grades int default 1, p_course bigint default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint; s record; g public.grade_settings; v_cost int; v_avail numeric;
begin
  perform public._require_student();
  if p_grades is null or p_grades < 1 or p_grades > 10 then raise exception 'عدد الدرجات غير صالح'; end if;
  v_course := public._student_course(p_course);
  if v_course is null then raise exception 'لم يُسند لك مقرر جاهز بعد'; end if;
  perform pg_advisory_xact_lock(hashtextextended('grade:' || auth.uid()::text, 0));
  select * into g from grade_settings where id = 1;
  if not g.enabled then raise exception 'الاستبدال متوقف مؤقتًا%', case when coalesce(g.disabled_reason, '') <> '' then ': ' || g.disabled_reason else '' end; end if;
  select * into s from public._grade_state(auth.uid(), v_course);
  if s.watch then raise exception 'تدريبك يحتاج متابعة؛ تأنَّ في الإجابة ثم عاود الاستبدال'; end if;
  if s.week_used + p_grades > g.weekly_cap then raise exception 'سقف الاستبدال هذا الأسبوع % درجات (استبدلت %)', g.weekly_cap, s.week_used; end if;
  v_cost := p_grades * g.points_per_grade;
  v_avail := greatest(s.score + s.bonus - s.spent, 0);
  if v_avail < v_cost then raise exception 'نقاطك المتاحة % لا تكفي (المطلوب %)', v_avail, v_cost; end if;
  insert into grade_redemptions (user_id, course_id, grades, points) values (auth.uid(), v_course, p_grades, v_cost);
  return public.student_balance(v_course);
end $$;

-- المعلم: رصيد درجات طلابه المسندين
create or replace function public._require_grade_staff(p_write boolean) returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  if public.my_role() not in ('admin', 'viewer') and (p_write or public.my_role() <> 'reviewer') then raise exception 'للمعلم ومالك المشروع' using errcode = '42501'; end if;
end $$;

create or replace function public.teacher_grade_balances(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_grade_staff(false);
  perform public._require_course(v_course);
  return (select coalesce(jsonb_agg(x order by (x->>'pending')::int desc, x->>'name'), '[]') from (
    select jsonb_build_object('userId', p.user_id, 'username', split_part(u.email, '@', 1), 'name', p.display_name, 'grade', p.grade, 'section', p.section,
      'pending', coalesce(sum(g.grades) filter (where g.status = 'pending'), 0), 'recorded', coalesce(sum(g.grades) filter (where g.status = 'recorded'), 0),
      'lastAt', max(g.created_at), 'oldestPending', min(g.created_at) filter (where g.status = 'pending'),
      'items', (select coalesce(jsonb_agg(jsonb_build_object('id', h.id, 'grades', h.grades, 'points', h.points, 'status', h.status, 'at', h.created_at,
          'recordedAt', h.recorded_at, 'reason', h.cancel_reason) order by h.created_at desc), '[]')
        from (select * from grade_redemptions h2 where h2.user_id = p.user_id and h2.course_id = v_course order by h2.created_at desc limit 20) h)) x
    from grade_redemptions g join profiles p on p.user_id = g.user_id join auth.users u on u.id = g.user_id
    where g.course_id = v_course and g.status <> 'cancelled' and public._visible_student(g.user_id)
    group by p.user_id, u.email, p.display_name, p.grade, p.section) q);
end $$;

-- رصد درجات عدة طلاب دفعة واحدة (المعروضون بعد التصفية): pending → recorded، لطلاب المعلم المسندين فقط
create or replace function public.teacher_record_grades_many(p_users uuid[], p_course bigint default null) returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course()); v_n int;
begin
  perform public._require_grade_staff(true);
  perform public._require_course(v_course);
  if p_users is null or cardinality(p_users) = 0 then return 0; end if;
  update grade_redemptions g set status = 'recorded', recorded_at = now(), recorded_by = auth.uid()
    where g.status = 'pending' and g.course_id = v_course and g.user_id = any(p_users) and public._visible_student(g.user_id);
  get diagnostics v_n = row_count;
  return v_n;
end $$;

-- رصد درجات طالب (أو كل طلابه إن لم يُحدَّد): pending → recorded
create or replace function public.teacher_record_grades(p_user uuid default null, p_course bigint default null) returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course()); v_n int;
begin
  perform public._require_grade_staff(true);
  perform public._require_course(v_course);
  update grade_redemptions g set status = 'recorded', recorded_at = now(), recorded_by = auth.uid()
    where g.status = 'pending' and g.course_id = v_course and (p_user is null or g.user_id = p_user) and public._visible_student(g.user_id);
  get diagnostics v_n = row_count;
  return v_n;
end $$;

-- إلغاء استبدال لم يُرصد بعد مع ذكر السبب؛ تعود النقاط للطالب
create or replace function public.teacher_cancel_redemption(p_id bigint, p_reason text) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare g public.grade_redemptions;
begin
  perform public._require_grade_staff(true);
  if length(trim(coalesce(p_reason, ''))) < 3 then raise exception 'اكتب سبب الإلغاء'; end if;
  select * into g from grade_redemptions where id = p_id for update;
  if not found or not public._visible_student(g.user_id) then raise exception 'الاستبدال غير موجود'; end if;
  if g.status <> 'pending' then raise exception 'لا يمكن إلغاء درجة رُصدت أو أُلغيت سابقًا'; end if;
  update grade_redemptions set status = 'cancelled', cancelled_at = now(), cancelled_by = auth.uid(), cancel_reason = trim(p_reason) where id = p_id;
end $$;

-- إعدادات المالك: عدد النقاط للدرجة، السقف الأسبوعي، الإيقاف المؤقت بسببه
create or replace function public.admin_get_grade_settings() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select jsonb_build_object('rate', points_per_grade, 'weeklyCap', weekly_cap, 'enabled', enabled, 'reason', disabled_reason,
    'couponMax', teacher_coupon_max, 'couponQuota', teacher_weekly_quota) from grade_settings where id = 1);
end $$;
drop function if exists public.admin_set_grade_settings(int, int, boolean, text);
create or replace function public.admin_set_grade_settings(p_rate int, p_weekly int, p_enabled boolean, p_reason text default null, p_coupon_max int default null, p_coupon_quota int default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if p_rate is null or p_rate < 1 then raise exception 'عدد النقاط غير صالح'; end if;
  if p_weekly is null or p_weekly < 0 then raise exception 'السقف الأسبوعي غير صالح'; end if;
  if not p_enabled and length(trim(coalesce(p_reason, ''))) < 3 then raise exception 'اكتب سبب إيقاف الاستبدال'; end if;
  if p_coupon_max is not null and (p_coupon_max < 1 or p_coupon_max > 500) then raise exception 'حد كوبون المعلم بين 1 و500'; end if;
  if p_coupon_quota is not null and p_coupon_quota < 0 then raise exception 'حصة المعلم الأسبوعية غير صالحة'; end if;
  update grade_settings set teacher_coupon_max = coalesce(p_coupon_max, teacher_coupon_max), teacher_weekly_quota = coalesce(p_coupon_quota, teacher_weekly_quota),
    points_per_grade = p_rate, weekly_cap = p_weekly, enabled = p_enabled,
    disabled_reason = case when p_enabled then null else trim(p_reason) end, updated_at = now(), updated_by = auth.uid() where id = 1;
  return public.admin_get_grade_settings();
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.student_balance(bigint), public.student_redeem(int, bigint), public.teacher_grade_balances(bigint),
  public.teacher_record_grades(uuid, bigint), public.teacher_record_grades_many(uuid[], bigint), public.teacher_cancel_redemption(bigint, text),
  public.admin_get_grade_settings(), public.admin_set_grade_settings(int, int, boolean, text, int, int) to authenticated;
revoke execute on function public._rank_days(bigint, uuid), public._grade_state(uuid, bigint), public._student_course(bigint), public._require_grade_staff(boolean) from authenticated;

-- =====================================================================
-- 2026-10-19: الإبلاغ عن مشكلة في سؤال (من الطالب إلى مالك المشروع والمراجع العلمي فقط)
--   يصل البلاغ إلى «الملاحظات» (source = 'student') دون اسم الطالب. للمالك تعديل السؤال وإغلاق الملاحظة، وله وللمراجع حذف البلاغ الخاطئ.
--   حماية: بلاغ واحد مفتوح لكل طالب على السؤال الواحد، و20 بلاغًا كحد أقصى في اليوم.
-- =====================================================================
create or replace function public.student_report_question(p_question bigint, p_reason text, p_body text default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare q public.questions; o public.objectives; v_label text; v_detail text := nullif(trim(coalesce(p_body, '')), '');
begin
  perform public._require_student();
  v_label := case p_reason when 'answer' then 'الإجابة الصحيحة غير صحيحة' when 'wording' then 'خطأ في صياغة السؤال أو البدائل'
    when 'figure' then 'خطأ في الجدول أو الشكل' when 'other' then 'مشكلة أخرى' end;
  if v_label is null then raise exception 'اختر نوع المشكلة'; end if;
  if v_detail is null and p_reason = 'other' then raise exception 'اكتب وصف المشكلة'; end if;
  if length(coalesce(v_detail, '')) > 500 then raise exception 'الوصف طويل (500 حرف كحد أقصى)'; end if;
  select * into q from questions where id = p_question;
  if not found then raise exception 'السؤال غير موجود'; end if;
  if not exists (select 1 from course_enrollments e where e.user_id = auth.uid() and e.course_id = public._course_of_question(p_question)) then
    raise exception 'السؤال خارج مقرراتك';
  end if;
  if exists (select 1 from review_notes where author = auth.uid() and source = 'student' and question_id = p_question and resolved_at is null) then
    raise exception 'سبق أن أبلغت عن هذا السؤال؛ شكرًا لك، وهو قيد المراجعة';
  end if;
  if (select count(*) from review_notes where author = auth.uid() and source = 'student' and created_at > now() - interval '1 day') >= 20 then
    raise exception 'بلغت الحد اليومي للبلاغات';
  end if;
  select * into o from objectives where id = q.objective_id;
  insert into review_notes (objective_id, question_id, entity, body, author, author_name, source)
  values (o.id, q.id, 'question', 'بلاغ طالب: ' || v_label || coalesce(' — ' || v_detail, ''), auth.uid(), 'طالب', 'student');
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.student_report_question(bigint, text, text) to authenticated;

-- =====================================================================
-- 2026-10-19: كوبونات النقاط
--   يصدر المعلم أو المالك كودًا بقيمة نقاط (حتى 500 للمالك، وحتى حد المعلم المضبوط، وللمعلم حصة أسبوعية).
--   الكود عام لطلاب مُصدِره فقط (طلاب المعلم المسندون)، ويُستخدم مرة واحدة، وله صلاحية. النقاط تزيد «المتاح للاستبدال» ولا تدخل الترتيب.
--   إدخال الكود: بعد 5 محاولات خاطئة يُقفل الإدخال 15 دقيقة. كل شيء يُسجَّل (المُصدِر والمستخدم والوقت).
-- =====================================================================
create or replace function public._coupon_code() returns text
language plpgsql volatile set search_path = public, pg_temp as $$
declare a constant text := 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; b bytea := uuid_send(gen_random_uuid()); r text := ''; i int;
begin
  for i in 0..7 loop r := r || substr(a, (get_byte(b, i) % 31) + 1, 1); end loop;
  return substr(r, 1, 4) || '-' || substr(r, 5, 4);
end $$;

create or replace function public._coupon_json(c public.point_coupons) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('id', c.id, 'code', c.code, 'points', c.points, 'note', c.note, 'createdAt', c.created_at, 'expiresAt', c.expires_at,
    'status', case when c.status = 'active' and c.expires_at <= now() then 'expired' else c.status end,
    'redeemedAt', c.redeemed_at, 'redeemedBy', (select p.display_name from profiles p where p.user_id = c.redeemed_by), 'createdBy', c.created_by_name)
$$;

create or replace function public.staff_create_coupon(p_points int, p_note text, p_days int default 7) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare g public.grade_settings; v_role text := public.my_role(); v_week timestamptz; v_used int; c public.point_coupons; v_code text; i int := 0;
begin
  perform public._require_member();
  if v_role not in ('admin', 'viewer') then raise exception 'للمعلم ومالك المشروع' using errcode = '42501'; end if;
  select * into g from grade_settings where id = 1;
  if p_points is null or p_points < 1 or p_points > 500 then raise exception 'قيمة الكوبون بين 1 و500 نقطة'; end if;
  if length(trim(coalesce(p_note, ''))) < 3 then raise exception 'اكتب سبب المكافأة (يراه الطالب)'; end if;
  if length(p_note) > 120 then raise exception 'السبب طويل (120 حرفًا كحد أقصى)'; end if;
  if p_days is null or p_days < 1 or p_days > 30 then raise exception 'الصلاحية من 1 إلى 30 يومًا'; end if;
  if v_role = 'viewer' then
    if p_points > g.teacher_coupon_max then raise exception 'الحد الأقصى لكوبون المعلم % نقطة', g.teacher_coupon_max; end if;
    v_week := (date_trunc('week', (now() at time zone 'Asia/Riyadh') + interval '1 day') - interval '1 day') at time zone 'Asia/Riyadh';
    v_used := public._quota_used(auth.uid(), v_week);
    if v_used + p_points > g.teacher_weekly_quota then raise exception 'تجاوزت حصتك الأسبوعية (% من % نقطة)', v_used, g.teacher_weekly_quota; end if;
  end if;
  loop
    v_code := public._coupon_code(); i := i + 1;
    begin
      insert into point_coupons (code, points, note, created_by, created_by_name, expires_at)
      values (v_code, p_points, trim(p_note), auth.uid(), (select display_name from profiles where user_id = auth.uid()), now() + make_interval(days => p_days))
      returning * into c;
      exit;
    exception when unique_violation then if i > 5 then raise; end if;
    end;
  end loop;
  return public._coupon_json(c);
end $$;

create or replace function public.staff_list_coupons() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare g public.grade_settings; v_role text := public.my_role(); v_week timestamptz; v_used int;
begin
  perform public._require_member();
  if v_role not in ('admin', 'viewer') then raise exception 'للمعلم ومالك المشروع' using errcode = '42501'; end if;
  select * into g from grade_settings where id = 1;
  v_week := (date_trunc('week', (now() at time zone 'Asia/Riyadh') + interval '1 day') - interval '1 day') at time zone 'Asia/Riyadh';
  v_used := public._quota_used(auth.uid(), v_week);
  return jsonb_build_object('max', case when v_role = 'admin' then 500 else g.teacher_coupon_max end,
    'quota', case when v_role = 'admin' then null else g.teacher_weekly_quota end, 'used', v_used,
    'items', (select coalesce(jsonb_agg(public._coupon_json(c) order by c.created_at desc), '[]')
      from (select * from point_coupons where (v_role = 'admin' or created_by = auth.uid()) order by created_at desc limit 100) c));
end $$;

create or replace function public.staff_cancel_coupon(p_id bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  if public.my_role() not in ('admin', 'viewer') then raise exception 'للمعلم ومالك المشروع' using errcode = '42501'; end if;
  update point_coupons set status = 'cancelled', cancelled_at = now()
    where id = p_id and status = 'active' and (created_by = auth.uid() or public.my_role() = 'admin');
  if not found then raise exception 'لا يمكن إلغاء هذا الكوبون'; end if;
end $$;

-- الطالب يدخل الكود: يرجع ok=false برسالة عامة عند الخطأ (لا يُكشف سبب الرفض)، ويسجَّل الفشل للقفل المؤقت
create or replace function public.student_redeem_coupon(p_code text, p_course bigint default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint; v_code text; c public.point_coupons; v_ok boolean := false; v_bal jsonb;
begin
  perform public._require_student();
  v_course := public._student_course(p_course);
  if v_course is null then raise exception 'لم يُسند لك مقرر جاهز بعد'; end if;
  perform pg_advisory_xact_lock(hashtextextended('coupon:' || auth.uid()::text, 0));
  if (select count(*) from coupon_attempts where user_id = auth.uid() and at > now() - interval '15 minutes') >= 5 then
    return jsonb_build_object('ok', false, 'locked', true, 'error', 'محاولات كثيرة خاطئة؛ حاول بعد 15 دقيقة');
  end if;
  v_code := upper(regexp_replace(coalesce(p_code, ''), '[^A-Za-z0-9]', '', 'g'));
  if length(v_code) = 8 then v_code := substr(v_code, 1, 4) || '-' || substr(v_code, 5, 4); end if;
  select * into c from point_coupons where code = v_code for update;
  if found and c.status = 'active' and c.expires_at > now() then
    -- كوبون المعلم لطلابه المسندين فقط؛ كوبون المالك لأي طالب
    v_ok := coalesce((select p.role = 'admin' from profiles p where p.user_id = c.created_by), false)
      or exists (select 1 from teacher_students ts where ts.teacher_id = c.created_by and ts.student_id = auth.uid());
  end if;
  if not v_ok then
    insert into coupon_attempts (user_id) values (auth.uid());
    return jsonb_build_object('ok', false, 'error', 'الكود غير صحيح أو منتهي أو مستخدم');
  end if;
  update point_coupons set status = 'redeemed', redeemed_by = auth.uid(), redeemed_course = v_course, redeemed_at = now() where id = c.id;
  v_bal := public.student_balance(v_course);
  return jsonb_build_object('ok', true, 'points', c.points, 'note', c.note, 'balance', v_bal);
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.staff_create_coupon(int, text, int), public.staff_list_coupons(), public.staff_cancel_coupon(bigint),
  public.student_redeem_coupon(text, bigint) to authenticated;
revoke execute on function public._coupon_code(), public._coupon_json(public.point_coupons) from authenticated;

-- =====================================================================
-- 2026-10-20: رسائل ومهام المعلم للطالب
--   المعلم (طلابه المسندون فقط) أو المالك يرسل «رسالة» أو «مهمة» (حل N سؤالًا في درس بصحة P% قبل موعد).
--   الطالب يقرأ فقط ويرد بزر جاهز («فهمت» / «أحتاج مساعدة»)؛ لا نص حر منه. إنجاز المهمة يُحسب من تدريبه
--   بنفس قواعد نقاط التميّز (أول إجابة لكل سؤال، وما أسرع من 3 ثوانٍ لا يُحتسب) ويُجمَّد عند الإكمال أو انتهاء الموعد.
--   الرسائل غير قابلة للتعديل (إلغاء فقط) وتبقى سجلًّا يراه المالك. الحدود قابلة للضبط من المالك.
-- =====================================================================
alter table public.grade_settings add column if not exists comm_daily_limit int not null default 20 check (comm_daily_limit between 1 and 500);
alter table public.grade_settings add column if not exists comm_active_tasks int not null default 3 check (comm_active_tasks between 1 and 20);
alter table public.grade_settings add column if not exists comm_max_recipients int not null default 300 check (comm_max_recipients between 1 and 1000);

create table if not exists public.comms (
  id bigint generated by default as identity primary key,
  kind text not null check (kind in ('message', 'task')),
  sender_id uuid not null,
  sender_name text,
  course_id bigint not null,
  title text not null,
  body text,
  audience jsonb not null default '{}',
  n_recipients int not null default 0,
  created_at timestamptz not null default now(),
  expires_at timestamptz not null default (now() + interval '60 days'),
  status text not null default 'active' check (status in ('active', 'cancelled')),
  cancelled_by uuid, cancelled_at timestamptz,
  lesson_id bigint, n_questions int, min_accuracy int, due_at timestamptz
);
alter table public.comms add column if not exists reward_points int not null default 0 check (reward_points between 0 and 500);
-- 2026-11-03: نوع ثالث «استبانة»
alter table public.comms drop constraint if exists comms_kind_check;
alter table public.comms add constraint comms_kind_check check (kind in ('message', 'task', 'survey'));
create index if not exists comms_sender_idx on public.comms (sender_id, created_at desc);
create table if not exists public.comm_recipients (
  comm_id bigint not null references public.comms(id) on delete cascade,
  student_id uuid not null references auth.users(id) on delete cascade,
  read_at timestamptz,
  reply_code smallint check (reply_code in (1, 2)),
  valid_cnt int not null default 0, correct_cnt int not null default 0,
  status text not null default 'open' check (status in ('open', 'done', 'missed')),
  done_at timestamptz,
  primary key (comm_id, student_id)
);
alter table public.comm_recipients add column if not exists reward_pts int not null default 0;
create index if not exists comm_rec_student_idx on public.comm_recipients (student_id, comm_id desc);
create index if not exists comm_rec_unread_idx on public.comm_recipients (student_id) where read_at is null;
alter table public.comms enable row level security;
alter table public.comm_recipients enable row level security;
revoke all on public.comms, public.comm_recipients from anon, authenticated;

-- تقدم مهمة لطالب: أول إجابة لكل سؤال من الدرس داخل نافذة المهمة، وما أسرع من 3 ثوانٍ لا يُحتسب (كنقاط التميّز)
create or replace function public._task_progress(p_user uuid, p_lesson bigint, p_from timestamptz, p_to timestamptz)
returns table (valid int, correct int)
language sql stable security definer set search_path = public, pg_temp as $$
  with raw as (
    select a.question_id, a.correct, a.answered_at,
      extract(epoch from (a.answered_at - coalesce(lag(a.answered_at) over (partition by a.session_id order by a.answered_at), s.created_at))) secs
    from public.practice_sessions s join public.practice_answers a on a.session_id = s.id
    where s.user_id = p_user and s.created_at >= p_from - interval '1 day' and s.created_at <= p_to),
  win as (select r.* from raw r where r.answered_at >= p_from and r.answered_at <= p_to
          and r.question_id in (select q.id from public.questions q join public.objectives o on o.id = q.objective_id where o.lesson_id = p_lesson)),
  first as (select * from (select w.*, row_number() over (partition by w.question_id order by w.answered_at) rn from win w) x where rn = 1)
  select (count(*) filter (where secs >= 3))::int, (count(*) filter (where secs >= 3 and correct))::int from first
$$;

-- يحسب مهمة مفتوحة ويجمّد نتيجتها: إنجاز، أو انتهاء الموعد (لطالب واحد أو لكل المستلمين المفتوحين)
create or replace function public._comm_refresh(p_comm bigint, p_student uuid default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare c public.comms; r record; pr record;
begin
  select * into c from comms where id = p_comm and kind = 'task' and status = 'active';
  if not found then return; end if;
  for r in select student_id from comm_recipients where comm_id = p_comm and status = 'open' and (p_student is null or student_id = p_student) loop
    select * into pr from public._task_progress(r.student_id, c.lesson_id, c.created_at, c.due_at);
    if pr.valid >= c.n_questions and coalesce(100.0 * pr.correct / nullif(pr.valid, 0), 0) >= coalesce(c.min_accuracy, 0) then
      update comm_recipients set status = 'done', done_at = now(), valid_cnt = pr.valid, correct_cnt = pr.correct, reward_pts = coalesce(c.reward_points, 0) where comm_id = p_comm and student_id = r.student_id;
    elsif now() > c.due_at then
      update comm_recipients set status = 'missed', valid_cnt = pr.valid, correct_cnt = pr.correct where comm_id = p_comm and student_id = r.student_id;
    else
      update comm_recipients set valid_cnt = pr.valid, correct_cnt = pr.correct where comm_id = p_comm and student_id = r.student_id;
    end if;
  end loop;
end $$;

-- ما استهلكه المرسِل من حصته الأسبوعية (كوبونات + مكافآت مهامه المحتملة؛ ما فات موعده دون إنجاز يعود للحصة)
create or replace function public._quota_used(p_user uuid, p_since timestamptz) returns int
language sql stable security definer set search_path = public, pg_temp as $$
  select (coalesce((select sum(points) from point_coupons where created_by = p_user and status <> 'cancelled' and created_at >= p_since), 0)
    + coalesce((select sum(c.reward_points * (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status <> 'missed'))
                from comms c where c.sender_id = p_user and c.kind = 'task' and c.status = 'active' and c.reward_points > 0 and c.created_at >= p_since), 0))::int
$$;

-- ---------- الطالب ----------
create or replace function public.student_comm_summary() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_student();
  return jsonb_build_object(
    'unread', (select count(*) from comm_recipients cr join comms c on c.id = cr.comm_id where cr.student_id = auth.uid() and cr.read_at is null and c.status = 'active' and c.expires_at > now()),
    'task', (select jsonb_build_object('id', c.id, 'title', c.title, 'dueAt', c.due_at, 'n', c.n_questions, 'lessonId', c.lesson_id)
             from comm_recipients cr join comms c on c.id = cr.comm_id
             where cr.student_id = auth.uid() and cr.status = 'open' and c.kind = 'task' and c.status = 'active' and c.due_at > now()
             order by c.due_at limit 1));
end $$;

create or replace function public.student_inbox() returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare r record;
begin
  perform public._require_student();
  for r in select cr.comm_id from comm_recipients cr join comms c on c.id = cr.comm_id
           where cr.student_id = auth.uid() and cr.status = 'open' and c.kind = 'task' and c.status = 'active' and c.expires_at > now() loop
    perform public._comm_refresh(r.comm_id, auth.uid());
  end loop;
  return jsonb_build_object(
    'unread', (select count(*) from comm_recipients cr join comms c on c.id = cr.comm_id where cr.student_id = auth.uid() and cr.read_at is null and c.status = 'active' and c.expires_at > now()),
    'items', (select coalesce(jsonb_agg(x.j order by x.at desc), '[]') from (
      select c.created_at at, jsonb_build_object('id', c.id, 'kind', c.kind, 'title', c.title, 'body', c.body, 'sender', c.sender_name, 'createdAt', c.created_at,
        'read', cr.read_at is not null, 'reply', cr.reply_code,
        'task', case when c.kind = 'task' then jsonb_build_object('lessonId', c.lesson_id, 'lesson', (select l.title from lessons l where l.id = c.lesson_id),
          'n', c.n_questions, 'minAccuracy', c.min_accuracy, 'dueAt', c.due_at, 'status', cr.status, 'valid', cr.valid_cnt, 'correct', cr.correct_cnt,
          'reward', c.reward_points, 'rewardGot', cr.reward_pts) end,
        'survey', case when c.kind = 'survey' then jsonb_build_object('done', cr.status = 'done', 'closesAt', c.expires_at) end) j
      from comm_recipients cr join comms c on c.id = cr.comm_id
      where cr.student_id = auth.uid() and c.status = 'active' and c.expires_at > now()
      order by c.created_at desc limit 50) x));
end $$;

create or replace function public.student_comms_mark_read() returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_student();
  update comm_recipients set read_at = now() where student_id = auth.uid() and read_at is null;
end $$;

create or replace function public.student_comm_reply(p_id bigint, p_code int) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_student();
  if p_code not in (1, 2) then raise exception 'رد غير صالح'; end if;
  update comm_recipients cr set reply_code = p_code, read_at = coalesce(cr.read_at, now())
    where cr.comm_id = p_id and cr.student_id = auth.uid() and exists (select 1 from comms c where c.id = p_id and c.status = 'active');
  if not found then raise exception 'الرسالة غير موجودة'; end if;
end $$;

-- ---------- المعلم والمالك ----------
create or replace function public._require_comm_staff() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  if public.my_role() not in ('admin', 'viewer') then raise exception 'للمعلم ومالك المشروع' using errcode = '42501'; end if;
end $$;

create or replace function public.staff_course_lessons(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_comm_staff();
  perform public._require_course(v_course);
  return (select coalesce(jsonb_agg(jsonb_build_object('number', c.number, 'title', c.title, 'lessons',
      (select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'number', l.number, 'title', l.title) order by l.number), '[]') from lessons l where l.chapter_id = c.id)) order by c.number), '[]')
    from chapters c where c.course_id = v_course);
end $$;

create or replace function public.staff_my_students(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_comm_staff();
  -- الرسائل لا ترتبط بمقرر: كل طلاب المعلم المسندين (وللمالك كل الطلاب)؛ والمهمة وحدها تشترط تسجيل الطالب في مقرر الدرس
  return (select coalesce(jsonb_agg(jsonb_build_object('id', p.user_id, 'name', coalesce(nullif(trim(p.display_name), ''), split_part(u.email, '@', 1)), 'section', p.section, 'grade', p.grade,
      'enrolled', exists (select 1 from course_enrollments e where e.user_id = p.user_id and e.course_id = v_course)) order by p.section, p.display_name), '[]')
    from profiles p join auth.users u on u.id = p.user_id
    where p.role = 'student' and p.managed and public._visible_student(p.user_id));
end $$;

-- p = {kind, title, body, course, target:{mode:'all'|'section'|'students', section, students:[uuid]}, lesson, n, minAccuracy, due}
create or replace function public.staff_send_comm(p jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare g public.grade_settings; v_role text := public.my_role(); v_course bigint := coalesce(nullif(p->>'course', '')::bigint, public._default_course());
  v_kind text := p->>'kind'; v_title text := trim(coalesce(p->>'title', '')); v_body text := nullif(trim(coalesce(p->>'body', '')), '');
  v_mode text := coalesce(p#>>'{target,mode}', 'all'); v_section text := nullif(trim(coalesce(p#>>'{target,section}', '')), ''); v_grade text := nullif(trim(coalesce(p#>>'{target,grade}', '')), '');
  v_list uuid[] := '{}'; v_ids uuid[]; v_n int; v_lesson bigint; v_nq int; v_acc int; v_due timestamptz; v_max int; v_today timestamptz; v_aud jsonb; v_busy int; v_id bigint; v_reward int := 0; v_week timestamptz; v_used int; v_cap int;
  bad constant text := '[\x01-\x08\x0b\x0c\x0e-\x1f‪-‮⁦-⁩]';
begin
  perform public._require_comm_staff();
  if v_kind = 'task' then perform public._require_course(v_course); else v_course := coalesce(v_course, 0); end if;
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
      and (v_kind <> 'task' or exists (select 1 from course_enrollments e where e.user_id = pr.user_id and e.course_id = v_course))
      and (v_grade is null or pr.grade = v_grade) and (v_section is null or pr.section = v_section)
      and (v_mode in ('all', 'section') or (v_mode = 'students' and pr.user_id = any(v_list)));
  v_n := coalesce(cardinality(v_ids), 0);
  if v_n = 0 then raise exception '%', case when v_kind = 'task' then 'لا يوجد طلاب مطابقون مسجلون في مقرر هذا الدرس' else 'لا يوجد طلاب مطابقون؛ تأكد من إسناد الطلاب لك من «حسابات الفريق»' end; end if;
  if v_mode = 'students' and v_n <> cardinality(v_list) then raise exception '%', case when v_kind = 'task' then 'بعض الطلاب المحددين ليسوا من طلابك أو غير مسجلين في مقرر هذا الدرس' else 'بعض الطلاب المحددين ليسوا من طلابك' end; end if;
  if v_n > v_max then raise exception 'عدد المستلمين % يتجاوز الحد (%)', v_n, v_max; end if;
  if v_kind = 'message' and v_body is null and length(v_title) < 3 then raise exception 'اكتب الرسالة'; end if;
  if v_kind = 'task' then
    v_lesson := nullif(p->>'lesson', '')::bigint; v_nq := nullif(p->>'n', '')::int; v_acc := coalesce(nullif(p->>'minAccuracy', '')::int, 0); v_due := nullif(p->>'due', '')::timestamptz;
    if v_lesson is null or not exists (select 1 from lessons l join chapters ch on ch.id = l.chapter_id where l.id = v_lesson and ch.course_id = v_course) then raise exception 'اختر درسًا من هذا المقرر'; end if;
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

create or replace function public.staff_list_comms(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_role text := public.my_role();
begin
  perform public._require_comm_staff();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'kind', c.kind, 'title', c.title, 'body', c.body, 'sender', c.sender_name, 'mine', c.sender_id = auth.uid(),
      'createdAt', c.created_at, 'status', c.status, 'n', c.n_recipients, 'audience', c.audience,
      'read', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.read_at is not null),
      'help', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.reply_code = 2),
      'ack', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.reply_code = 1),
      'task', case when c.kind = 'task' then jsonb_build_object('lesson', (select l.title from lessons l where l.id = c.lesson_id), 'n', c.n_questions, 'minAccuracy', c.min_accuracy, 'dueAt', c.due_at, 'reward', c.reward_points,
         'done', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'done'),
         'open', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'open'),
         'missed', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'missed')) end,
      'survey', case when c.kind = 'survey' then jsonb_build_object('closesAt', c.expires_at, 'open', c.expires_at > now(),
         'responses', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'done')) end)
    order by c.created_at desc), '[]')
    from (select * from comms where (v_role = 'admin' or sender_id = auth.uid()) order by created_at desc limit 50) c);
end $$;

create or replace function public.staff_comm_detail(p_id bigint) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare c public.comms;
begin
  perform public._require_comm_staff();
  select * into c from comms where id = p_id and (sender_id = auth.uid() or public.my_role() = 'admin');
  if not found then raise exception 'الرسالة غير موجودة'; end if;
  perform public._comm_refresh(p_id);
  return (select coalesce(jsonb_agg(jsonb_build_object('name', p.display_name, 'username', split_part(u.email, '@', 1), 'section', p.section,
      'read', cr.read_at is not null, 'reply', cr.reply_code, 'status', cr.status, 'valid', cr.valid_cnt, 'correct', cr.correct_cnt) order by p.section, p.display_name), '[]')
    from comm_recipients cr join profiles p on p.user_id = cr.student_id join auth.users u on u.id = cr.student_id where cr.comm_id = p_id);
end $$;

create or replace function public.staff_cancel_comm(p_id bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_comm_staff();
  update comms set status = 'cancelled', cancelled_by = auth.uid(), cancelled_at = now()
    where id = p_id and status = 'active' and (sender_id = auth.uid() or public.my_role() = 'admin');
  if not found then raise exception 'لا يمكن إلغاء هذه الرسالة'; end if;
end $$;

create or replace function public.admin_get_comm_settings() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select jsonb_build_object('daily', comm_daily_limit, 'activeTasks', comm_active_tasks, 'maxRecipients', comm_max_recipients) from grade_settings where id = 1);
end $$;
create or replace function public.admin_set_comm_settings(p_daily int, p_active int, p_max int) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if p_daily is null or p_daily < 1 or p_daily > 500 then raise exception 'الحد اليومي بين 1 و500'; end if;
  if p_active is null or p_active < 1 or p_active > 20 then raise exception 'عدد المهام النشطة بين 1 و20'; end if;
  if p_max is null or p_max < 1 or p_max > 1000 then raise exception 'عدد المستلمين بين 1 و1000'; end if;
  update grade_settings set comm_daily_limit = p_daily, comm_active_tasks = p_active, comm_max_recipients = p_max, updated_at = now(), updated_by = auth.uid() where id = 1;
  return public.admin_get_comm_settings();
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.student_comm_summary(), public.student_inbox(), public.student_comms_mark_read(), public.student_comm_reply(bigint, int),
  public.staff_course_lessons(bigint), public.staff_my_students(bigint), public.staff_send_comm(jsonb), public.staff_list_comms(bigint),
  public.staff_comm_detail(bigint), public.staff_cancel_comm(bigint), public.admin_get_comm_settings(), public.admin_set_comm_settings(int, int, int) to authenticated;
revoke execute on function public._task_progress(uuid, bigint, timestamptz, timestamptz), public._comm_refresh(bigint, uuid), public._require_comm_staff(), public._quota_used(uuid, timestamptz) from authenticated;

-- =====================================================================
-- 2026-10-28: مخزن صور الأسئلة (Supabase Storage)
--   القراءة عامة (الصور تُعرض داخل المنصة المغلقة بأسماء عشوائية لا تُخمَّن)، والرفع والحذف لمالك المشروع فقط.
--   صيغ مسموحة: PNG وJPEG وWebP وGIF (لا SVG في الرفع؛ SVG للصور الثابتة في qimg/ فقط) بحد 1 ميغابايت.
--   يُتخطى هذا الجزء في قاعدة لا يوجد فيها مخطط storage (مثل بيئة الاختبار المحلية).
-- =====================================================================
do $$
begin
  if not exists (select 1 from information_schema.schemata where schema_name = 'storage') then return; end if;
  insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
  values ('question-media', 'question-media', true, 1048576, array['image/png', 'image/jpeg', 'image/webp', 'image/gif'])
  on conflict (id) do update set public = true, file_size_limit = excluded.file_size_limit, allowed_mime_types = excluded.allowed_mime_types;
  drop policy if exists "question-media admin insert" on storage.objects;
  drop policy if exists "question-media admin update" on storage.objects;
  drop policy if exists "question-media admin delete" on storage.objects;
  create policy "question-media admin insert" on storage.objects for insert to authenticated
    with check (bucket_id = 'question-media' and public.is_admin());
  create policy "question-media admin update" on storage.objects for update to authenticated
    using (bucket_id = 'question-media' and public.is_admin()) with check (bucket_id = 'question-media' and public.is_admin());
  create policy "question-media admin delete" on storage.objects for delete to authenticated
    using (bucket_id = 'question-media' and public.is_admin());
end $$;

-- =====================================================================
-- 2026-10-29: قسم «الاستعداد للتحصيلي» (البنية)
--   مقرر من نوع tahsili: فصوله المواد الأربع بالنسب الرسمية (25% لكل مادة)، ودروسه الوحدات، وأهدافه الموضوعات.
--   يبقى «قيد الإعداد» حتى يكتمل محتواه؛ ويُسند للطلاب من «الحسابات» كأي مقرر. نقاطه منفصلة عن المقرر الدراسي.
--   المعرفات: الفصول 501–504، والوحدات 50000 + 100×المادة + الوحدة، والموضوعات 5000000 + 10000×المادة + 100×الوحدة + الموضوع
--   (لا تتقاطع مع المقررات الأخرى، وتتسع لـ 99 وحدة لكل مادة). المحتوى من data/tahsili عبر scripts/build-tahsili-seed.js.
-- =====================================================================
insert into public.courses (id, code, title, subject, grade, term, country, status, sort_order, kind) values
  (5, 'التحصيلي', 'الاستعداد للتحصيلي', 'الأحياء والكيمياء والفيزياء والرياضيات', 'الثالث الثانوي', 'الأول', 'السعودية', 'preparing', 90, 'tahsili')
on conflict (id) do update set kind = 'tahsili';
insert into public.chapters (id, course_id, number, title, description) values
  (501, 5, 1, 'الأحياء والبيئة', '25% من أسئلة الاختبار'),
  (502, 5, 2, 'الكيمياء', '25% من أسئلة الاختبار'),
  (503, 5, 3, 'الفيزياء', '25% من أسئلة الاختبار'),
  (504, 5, 4, 'الرياضيات', '25% من أسئلة الاختبار')
on conflict (id) do nothing;

-- =====================================================================
-- 2026-10-30: قسم «قياس الأثر»
--   دراسة أثر = اختبار قبلي (ورقي أو غيره) ← فترة استخدام المنصة ← اختبار بعدي، تُدخل درجاتهما بملف Excel.
--   المنصة تربط كل طالب باستخدامه الفعلي بين تاريخي الاختبارين (من سجل التدريب)، ويُحسب التحليل في الواجهة (public/impact-stats.js).
--   الإنشاء والإدخال: مالك المشروع والمعلم (لطلابه المسندين). القراءة: المراجع والمشرف والمدير أيضًا، دون أسماء.
-- =====================================================================
create table if not exists public.impact_studies (
  id bigint generated by default as identity primary key,
  course_id bigint not null references public.courses(id) on delete cascade,
  title text not null,
  note text,
  pre_date date not null,
  post_date date,
  pre_max numeric not null default 100 check (pre_max > 0),
  post_max numeric not null default 100 check (post_max > 0),
  same_test boolean not null default true,
  -- أسئلة الاختبار (اختياري): [{max, objective}] بالترتيب نفسه في القبلي والبعدي، لتحليل الأهداف وجودة الاختبار
  items jsonb not null default '[]',
  created_by uuid references public.profiles(user_id) on delete set null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create table if not exists public.impact_scores (
  study_id bigint not null references public.impact_studies(id) on delete cascade,
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  pre numeric, post numeric, prior numeric,
  pre_items numeric[], post_items numeric[],
  updated_at timestamptz not null default now(),
  primary key (study_id, user_id)
);
alter table public.impact_studies enable row level security;
alter table public.impact_scores enable row level security;
revoke all on public.impact_studies, public.impact_scores from anon, authenticated;

create or replace function public._impact_study(p_id bigint, p_manage boolean) returns public.impact_studies
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare s public.impact_studies; r text := public.my_role();
begin
  perform public._require_member();
  select * into s from impact_studies where id = p_id;
  if not found then raise exception 'الدراسة غير موجودة' using errcode = 'P0002'; end if;
  perform public._require_course(s.course_id);
  if p_manage and r not in ('admin', 'viewer') then raise exception 'إدخال بيانات قياس الأثر لمالك المشروع والمعلم' using errcode = '42501'; end if;
  if not p_manage and r not in ('admin', 'viewer', 'reviewer', 'supervisor', 'principal') then raise exception 'لا تملك صلاحية عرض قياس الأثر' using errcode = '42501'; end if;
  return s;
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
    from impact_studies s where s.course_id = v_course);
end $$;

-- إنشاء دراسة أو تعديلها (p_id = null للإنشاء). المعلم يعدّل دراساته فقط.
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
        where c.course_id = v_course and o.code = trim(it->>'objective')) then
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

create or replace function public.impact_delete(p_id bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._impact_study(p_id, true);
  if public.my_role() = 'viewer' and not exists (select 1 from impact_studies where id = p_id and created_by = auth.uid()) then
    raise exception 'يحذف الدراسة من أنشأها أو مالك المشروع' using errcode = '42501'; end if;
  delete from impact_studies where id = p_id;
end $$;

-- إدخال درجات مرحلة (pre أو post أو prior) من ملف: [{username, total, items: [..]}]. الصف الذي درجته فارغة يمسح درجة تلك المرحلة.
-- يُقبل طلاب المقرر الذين يراهم الحساب فقط، ويُعاد من لم يُعرف.
create or replace function public.impact_import(p_id bigint, p_phase text, p_rows jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.impact_studies; r jsonb; v_user uuid; v_items numeric[]; v_total numeric; v_max numeric; n int := 0; v_unknown text[] := '{}'; v_errors text[] := '{}';
  v_k int; i int; v_name text;
begin
  s := public._impact_study(p_id, true);
  if p_phase not in ('pre', 'post', 'prior') then raise exception 'المرحلة غير صالحة' using errcode = '22023'; end if;
  if jsonb_typeof(p_rows) <> 'array' or jsonb_array_length(p_rows) > 2000 then raise exception 'الملف 2000 صف على الأكثر' using errcode = '22023'; end if;
  v_max := case p_phase when 'pre' then s.pre_max when 'post' then s.post_max else 100 end;
  v_k := jsonb_array_length(s.items);
  for r in select * from jsonb_array_elements(p_rows) loop
    v_name := lower(trim(coalesce(r->>'username', '')));
    if v_name = '' then continue; end if;
    select u.id into v_user from auth.users u join profiles p on p.user_id = u.id
      join course_enrollments e on e.user_id = u.id and e.course_id = s.course_id
      where split_part(u.email, '@', 1) = v_name and p.role = 'student' and public._visible_student(u.id);
    if v_user is null then v_unknown := v_unknown || v_name; continue; end if;
    v_items := null; v_total := nullif(r->>'total', '')::numeric;
    if p_phase <> 'prior' and v_k > 0 and jsonb_typeof(r->'items') = 'array' and jsonb_array_length(r->'items') > 0 then
      if jsonb_array_length(r->'items') <> v_k then v_errors := v_errors || (v_name || ': عدد الأسئلة ' || jsonb_array_length(r->'items') || ' والمطلوب ' || v_k); continue; end if;
      select array_agg(nullif(x, '')::numeric order by o) into v_items from jsonb_array_elements_text(r->'items') with ordinality t(x, o);
      for i in 1..v_k loop
        if v_items[i] is not null and (v_items[i] < 0 or v_items[i] > (s.items->(i - 1)->>'max')::numeric) then
          v_errors := v_errors || (v_name || ': درجة السؤال ' || i || ' خارج المدى'); v_items := null; exit; end if;
      end loop;
      if v_items is null then continue; end if;
      -- كل الأسئلة فارغة = غائب
      if (select bool_and(x is null) from unnest(v_items) x) then v_items := null; v_total := null;
      elsif v_total is null then v_total := (select sum(coalesce(x, 0)) from unnest(v_items) x);
      elsif abs(v_total - (select sum(coalesce(x, 0)) from unnest(v_items) x)) > 0.001 then
        v_errors := v_errors || (v_name || ': المجموع لا يساوي مجموع درجات الأسئلة'); continue; end if;
    end if;
    if v_total is not null and (v_total < 0 or v_total > v_max) then v_errors := v_errors || (v_name || ': الدرجة خارج المدى 0–' || v_max); continue; end if;
    insert into impact_scores (study_id, user_id) values (p_id, v_user) on conflict do nothing;
    update impact_scores set
      pre = case when p_phase = 'pre' then v_total else pre end, pre_items = case when p_phase = 'pre' then v_items else pre_items end,
      post = case when p_phase = 'post' then v_total else post end, post_items = case when p_phase = 'post' then v_items else post_items end,
      prior = case when p_phase = 'prior' then v_total else prior end, updated_at = now()
      where study_id = p_id and user_id = v_user;
    n := n + 1;
  end loop;
  delete from impact_scores where study_id = p_id and pre is null and post is null and prior is null;
  update impact_studies set updated_at = now() where id = p_id;
  return jsonb_build_object('saved', n, 'unknown', to_jsonb(v_unknown), 'errors', to_jsonb(v_errors));
end $$;

-- بيانات الدراسة كاملة للتحليل: كل طلاب المقرر الذين يراهم الحساب (من له درجات ومن ليس له)، مع استخدامهم للمنصة
-- بين تاريخي الاختبارين وقبله. الأسماء لمالك المشروع والمعلم والمراجع فقط؛ المشرف والمدير يستلمان أرقامًا دون هوية.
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
           join chapters c on c.id = l.chapter_id where c.course_id = s.course_id),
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

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.impact_list(bigint), public.impact_save(bigint, jsonb, bigint), public.impact_delete(bigint),
  public.impact_import(bigint, text, jsonb), public.impact_get(bigint) to authenticated;
revoke execute on function public._impact_study(bigint, boolean) from authenticated;

-- =====================================================================
-- 2026-11-01: قسم «الاستعداد للاختبار»
-- يحدد المعلم نطاقًا من الدروس، فيتدرّب طلابه على كل أسئلته دون نقاط.
-- إجاباته في جدول مستقل (exam_prep_answers) لا تقرؤه النقاط ولا الترتيب ولا الرصيد ولا المهام ولا قياس الأثر ولا لوحات المتابعة.
-- =====================================================================
create table if not exists public.exam_prep_sets (
  id bigint generated by default as identity primary key,
  course_id bigint not null references public.courses(id) on delete cascade,
  title text not null check (length(trim(title)) between 2 and 120),
  note text check (length(note) <= 500),
  lesson_ids bigint[] not null default '{}',
  sections text[],                       -- null أو فارغ = كل الشعب
  visible boolean not null default false,
  created_by uuid references public.profiles(user_id) on delete set null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists idx_prep_sets_course on public.exam_prep_sets(course_id);
-- الجولة الحالية للطالب في المجموعة («ابدأ من جديد» تزيدها فيبدأ العد من الصفر)
create table if not exists public.exam_prep_runs (
  set_id bigint not null references public.exam_prep_sets(id) on delete cascade,
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  cycle int not null default 1,
  started_at timestamptz not null default now(),
  primary key (set_id, user_id)
);
create table if not exists public.exam_prep_answers (
  id bigint generated by default as identity primary key,
  set_id bigint not null references public.exam_prep_sets(id) on delete cascade,
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  cycle int not null,
  question_id bigint not null references public.questions(id) on delete cascade,
  choice int not null,
  correct boolean not null,
  answered_at timestamptz not null default now()
);
create index if not exists idx_prep_ans on public.exam_prep_answers(set_id, user_id, cycle, question_id, answered_at desc);
create index if not exists idx_prep_ans_day on public.exam_prep_answers(user_id, answered_at);
alter table public.exam_prep_sets enable row level security;
alter table public.exam_prep_runs enable row level security;
alter table public.exam_prep_answers enable row level security;
revoke all on public.exam_prep_sets, public.exam_prep_runs, public.exam_prep_answers from anon, authenticated;

-- أسئلة المجموعة: الاختيار من متعدد المعتمدة غير المستبعدة في دروسها (تُحسب حيّة، فالسؤال المعتمد لاحقًا يدخل تلقائيًا)
create or replace function public._prep_questions(p_set bigint) returns table (id bigint)
language sql stable security definer set search_path = public, pg_temp as $$
  select q.id from exam_prep_sets s join lessons l on l.id = any(s.lesson_ids) join chapters c on c.id = l.chapter_id and c.course_id = s.course_id
    join objectives o on o.lesson_id = l.id join questions q on q.objective_id = o.id
  where s.id = p_set and q.type = 'mcq' and q.status = 'approved' and not q.excluded
$$;
-- هل المجموعة متاحة لهذا الطالب الآن؟ ظاهرة، وهو مسجل في مقررها الجاهز، ومن طلاب المعلم الذي أنشأها (مجموعة المالك لكل الطلاب)، وفي شعبها
create or replace function public._prep_open(s public.exam_prep_sets, p_user uuid) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select s.visible
    and exists (select 1 from course_enrollments e join courses c on c.id = e.course_id and c.status = 'ready' where e.user_id = p_user and e.course_id = s.course_id)
    and (s.created_by is null or (select role from profiles where user_id = s.created_by) is distinct from 'viewer'
         or exists (select 1 from teacher_students ts where ts.teacher_id = s.created_by and ts.student_id = p_user))
    and (coalesce(cardinality(s.sections), 0) = 0 or (select section from profiles where user_id = p_user) = any(s.sections))
$$;
-- ملخص تقدم الطالب في جولته الحالية: المغطى، وما آخر إجابة عنه صحيحة، وما آخر إجابة عنه خاطئة
create or replace function public._prep_progress(p_set bigint, p_user uuid) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  with qs as (select id from public._prep_questions(p_set)),
  cyc as (select coalesce((select cycle from exam_prep_runs where set_id = p_set and user_id = p_user), 1) c),
  last as (select distinct on (a.question_id) a.question_id, a.correct from exam_prep_answers a
           where a.set_id = p_set and a.user_id = p_user and a.cycle = (select c from cyc) and a.question_id in (select id from qs)
           order by a.question_id, a.answered_at desc, a.id desc)
  select jsonb_build_object('n', (select count(*) from qs), 'covered', (select count(*) from last),
    'correct', (select count(*) filter (where correct) from last), 'wrong', (select count(*) filter (where not correct) from last),
    'cycle', (select c from cyc),
    'lastAt', (select max(answered_at) from exam_prep_answers where set_id = p_set and user_id = p_user))
$$;

create or replace function public._prep_set_json(s public.exam_prep_sets) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('id', s.id, 'courseId', s.course_id, 'title', s.title, 'note', s.note, 'lessons', to_jsonb(s.lesson_ids),
    'sections', to_jsonb(coalesce(s.sections, '{}')), 'visible', s.visible, 'createdAt', s.created_at, 'updatedAt', s.updated_at,
    'author', (select display_name from profiles where user_id = s.created_by),
    'canEdit', public.my_role() = 'admin' or s.created_by = auth.uid(),
    'n', (select count(*) from public._prep_questions(s.id)),
    'notIncluded', (select count(*) from lessons l join objectives o on o.lesson_id = l.id join questions q on q.objective_id = o.id
                    where l.id = any(s.lesson_ids) and not q.excluded and (q.type <> 'mcq' or q.status <> 'approved')),
    'lessonTitles', (select coalesce(jsonb_agg(l.title order by c.number, l.number), '[]') from lessons l join chapters c on c.id = l.chapter_id where l.id = any(s.lesson_ids)))
$$;

-- ---------- المعلم والمالك ----------
create or replace function public.prep_list(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_comm_staff();
  perform public._require_course(v_course);
  -- المعلم يرى مجموعاته فقط، والمالك يرى كل مجموعات المقرر
  return (select coalesce(jsonb_agg(public._prep_set_json(s) || jsonb_build_object(
      'students', (select count(distinct a.user_id) from exam_prep_answers a where a.set_id = s.id and public._visible_student(a.user_id))) order by s.created_at desc), '[]')
    from exam_prep_sets s where s.course_id = v_course and (public.my_role() = 'admin' or s.created_by = auth.uid()));
end $$;

create or replace function public._prep_own(p_id bigint) returns public.exam_prep_sets
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare s public.exam_prep_sets;
begin
  perform public._require_comm_staff();
  select * into s from exam_prep_sets where id = p_id;
  if not found then raise exception 'المجموعة غير موجودة' using errcode = 'P0002'; end if;
  perform public._require_course(s.course_id);
  if public.my_role() <> 'admin' and s.created_by is distinct from auth.uid() then raise exception 'يعدّل المجموعة من أنشأها أو مالك المشروع' using errcode = '42501'; end if;
  return s;
end $$;

-- p = {title, note, lessons:[id], sections:[text]}
create or replace function public.prep_save(p_id bigint, p jsonb, p_course bigint default null) returns bigint
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_course bigint; v_lessons bigint[]; v_secs text[]; v_id bigint;
begin
  perform public._require_comm_staff();
  if p_id is not null then v_course := (public._prep_own(p_id)).course_id;
  else v_course := coalesce(p_course, public._default_course()); perform public._require_course(v_course); end if;
  if length(trim(coalesce(p->>'title', ''))) < 2 then raise exception 'اكتب عنوانًا للمجموعة'; end if;
  select coalesce(array_agg(distinct l.id), '{}') into v_lessons from jsonb_array_elements_text(coalesce(p->'lessons', '[]')) x
    join lessons l on l.id = x::bigint join chapters c on c.id = l.chapter_id and c.course_id = v_course;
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

create or replace function public.prep_set_visible(p_id bigint, p_visible boolean) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._prep_own(p_id);
  update exam_prep_sets set visible = coalesce(p_visible, false), updated_at = now() where id = p_id;
end $$;

create or replace function public.prep_delete(p_id bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._prep_own(p_id);
  delete from exam_prep_sets where id = p_id;
end $$;

-- مشاركة الطلاب في المجموعة (طلاب المعلم المسندون فقط) وأضعف الدروس
create or replace function public.prep_stats(p_id bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare s public.exam_prep_sets := public._prep_own(p_id);
begin
  return jsonb_build_object('set', public._prep_set_json(s),
    'students', (select coalesce(jsonb_agg(jsonb_build_object('name', coalesce(nullif(trim(p.display_name), ''), split_part(u.email, '@', 1)),
        'username', split_part(u.email, '@', 1), 'section', p.section) || public._prep_progress(s.id, p.user_id)
        order by p.section nulls last, p.display_name), '[]')
      from profiles p join auth.users u on u.id = p.user_id
      where p.role = 'student' and public._visible_student(p.user_id)
        and exists (select 1 from course_enrollments e where e.user_id = p.user_id and e.course_id = s.course_id)
        and (coalesce(cardinality(s.sections), 0) = 0 or p.section = any(s.sections))
        -- مجموعة المعلم تصل لطلابه المسندين فقط (والمالك يرى من وصلته)
        and (s.created_by is null or (select role from profiles where user_id = s.created_by) is distinct from 'viewer'
             or exists (select 1 from teacher_students ts where ts.teacher_id = s.created_by and ts.student_id = p.user_id))),
    'lessons', (select coalesce(jsonb_agg(jsonb_build_object('lesson', t.title, 'n', t.n, 'correct', t.c) order by t.c::numeric / t.n), '[]') from
       (select l.title, count(*) n, count(*) filter (where a.correct) c from exam_prep_answers a join questions q on q.id = a.question_id
          join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
          where a.set_id = s.id and public._visible_student(a.user_id) group by l.id, l.title) t));
end $$;

-- ---------- الطالب ----------
create or replace function public.student_prep_list() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_student();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'title', s.title, 'note', s.note, 'course', cr.code, 'courseId', cr.id,
      'lessonTitles', (select coalesce(jsonb_agg(l.title order by c.number, l.number), '[]') from lessons l join chapters c on c.id = l.chapter_id where l.id = any(s.lesson_ids)))
      || public._prep_progress(s.id, auth.uid()) order by cr.sort_order, s.created_at desc), '[]')
    from exam_prep_sets s join courses cr on cr.id = s.course_id
    where public._prep_open(s, auth.uid()));
end $$;

create or replace function public._prep_student_set(p_set bigint) returns public.exam_prep_sets
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare s public.exam_prep_sets;
begin
  perform public._require_student();
  select * into s from exam_prep_sets where id = p_set;
  if not found or not public._prep_open(s, auth.uid()) then raise exception 'أُغلق هذا القسم أو لم يعد متاحًا لك' using errcode = '42501'; end if;
  return s;
end $$;

-- جولة من 20 سؤالًا: «next» ما لم يُجب عنه في الجولة الحالية، و«wrong» ما آخر إجابة عنه خاطئة
create or replace function public.student_prep_start(p_set bigint, p_mode text default 'next') returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.exam_prep_sets := public._prep_student_set(p_set); v_cycle int; v_ids bigint[];
begin
  v_cycle := coalesce((select cycle from exam_prep_runs where set_id = s.id and user_id = auth.uid()), 1);
  with last as (select distinct on (a.question_id) a.question_id, a.correct from exam_prep_answers a
                where a.set_id = s.id and a.user_id = auth.uid() and a.cycle = v_cycle order by a.question_id, a.answered_at desc, a.id desc),
  pool as (select q.id, l.number ln, c.number cn, case q.difficulty when 'سهل' then 1 when 'متوسط' then 2 else 3 end d, random() r
           from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
           where q.id in (select public._prep_questions(s.id))
             and case when p_mode = 'wrong' then q.id in (select question_id from last where not correct)
                      else q.id not in (select question_id from last) end
           order by c.number, l.number, d, r limit 20)
  select coalesce(array_agg(id order by cn, ln, d, r), '{}') into v_ids from pool;
  if cardinality(v_ids) = 0 then
    raise exception '%', case when p_mode = 'wrong' then 'لا توجد أخطاء لمراجعتها؛ أحسنت' else 'أنهيت كل أسئلة المجموعة؛ راجع أخطاءك أو ابدأ من جديد' end;
  end if;
  return jsonb_build_object('set', jsonb_build_object('id', s.id, 'title', s.title), 'mode', p_mode,
    'progress', public._prep_progress(s.id, auth.uid()),
    'questions', (select jsonb_agg(public._student_q(q) order by array_position(v_ids, q.id)) from questions q where q.id = any(v_ids)));
end $$;

create or replace function public.student_prep_answer(p_set bigint, p_question bigint, p_choice int) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.exam_prep_sets := public._prep_student_set(p_set); a public.question_answers; v_ok boolean; v_cycle int;
begin
  if not exists (select 1 from public._prep_questions(s.id) x where x.id = p_question) then raise exception 'السؤال ليس من هذه المجموعة'; end if;
  if p_choice is null or p_choice < 0 or p_choice >= (select jsonb_array_length(options) from questions where id = p_question) then raise exception 'اختيار غير صالح'; end if;
  -- حد يومي يمنع جمع مفاتيح الإجابة آليًا (مستقل عن حد التدريب)
  perform pg_advisory_xact_lock(hashtext('prep:' || auth.uid()::text));
  if (select count(*) from exam_prep_answers where user_id = auth.uid() and answered_at > now() - interval '1 day') >= 800 then
    raise exception 'وصلت إلى الحد اليومي لأسئلة الاستعداد (800)؛ عد غدًا';
  end if;
  insert into exam_prep_runs (set_id, user_id) values (s.id, auth.uid()) on conflict do nothing;
  select cycle into v_cycle from exam_prep_runs where set_id = s.id and user_id = auth.uid();
  select * into a from question_answers where question_id = p_question;
  v_ok := p_choice = a.correct_index;
  insert into exam_prep_answers (set_id, user_id, cycle, question_id, choice, correct) values (s.id, auth.uid(), v_cycle, p_question, p_choice, v_ok);
  return jsonb_build_object('correct', v_ok, 'correctIndex', a.correct_index, 'explanation', a.explanation,
    'distractorNotes', coalesce(a.distractor_notes, '[]'));
end $$;

create or replace function public.student_prep_restart(p_set bigint) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.exam_prep_sets := public._prep_student_set(p_set);
begin
  insert into exam_prep_runs (set_id, user_id, cycle) values (s.id, auth.uid(), 2)
    on conflict (set_id, user_id) do update set cycle = exam_prep_runs.cycle + 1, started_at = now();
  return public._prep_progress(s.id, auth.uid());
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.prep_list(bigint), public.prep_save(bigint, jsonb, bigint), public.prep_set_visible(bigint, boolean),
  public.prep_delete(bigint), public.prep_stats(bigint), public.student_prep_list(), public.student_prep_start(bigint, text),
  public.student_prep_answer(bigint, bigint, int), public.student_prep_restart(bigint) to authenticated;
revoke execute on function public._prep_questions(bigint), public._prep_open(public.exam_prep_sets, uuid), public._prep_progress(bigint, uuid),
  public._prep_set_json(public.exam_prep_sets), public._prep_own(bigint), public._prep_student_set(bigint) from authenticated;

-- =====================================================================
-- 2026-11-03: استبانة الطلاب (نوع «survey» في «رسائل ومهام»)
-- أداة ثابتة «itqan-v1»: 16 عبارة ليكرت خماسية + عبارة انتباه + سؤالان مفتوحان، مقتبسة ومعدّلة عن
-- Davis (1989) وPintrich et al. (1991) وRovai et al. (2009). الإجابات سرية مرتبطة بالطالب:
-- المعلم يرى النتائج مجمّعة دون أسماء (من 5 إجابات فأكثر)، والمالك وحده يربطها بقياس الأثر.
-- =====================================================================
create table if not exists public.survey_responses (
  comm_id bigint not null references public.comms(id) on delete cascade,
  student_id uuid not null references auth.users(id) on delete cascade,
  version text not null default 'itqan-v1',
  answers smallint[] not null,
  open1 text check (length(open1) <= 300),
  open2 text check (length(open2) <= 300),
  duration_s int,
  submitted_at timestamptz not null default now(),
  primary key (comm_id, student_id)
);
alter table public.survey_responses enable row level security;
revoke all on public.survey_responses from anon, authenticated;

-- إرسال الإجابة: مرة واحدة ولا تُعدَّل. answers = 17 قيمة من 1 إلى 5 بترتيب الأداة (العبارة العاشرة عبارة الانتباه)
create or replace function public.student_submit_survey(p_id bigint, p_answers int[], p_open1 text default null, p_open2 text default null, p_duration int default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare c public.comms; bad constant text := '[\x01-\x08\x0b\x0c\x0e-\x1f‪-‮⁦-⁩]';
  v_o1 text := nullif(trim(coalesce(p_open1, '')), ''); v_o2 text := nullif(trim(coalesce(p_open2, '')), '');
begin
  perform public._require_student();
  select * into c from comms where id = p_id and kind = 'survey';
  if not found or not exists (select 1 from comm_recipients where comm_id = p_id and student_id = auth.uid()) then raise exception 'الاستبانة غير موجودة'; end if;
  if c.status <> 'active' or c.expires_at <= now() then raise exception 'أُغلقت هذه الاستبانة'; end if;
  if exists (select 1 from survey_responses where comm_id = p_id and student_id = auth.uid()) then raise exception 'أرسلت إجابتك من قبل؛ شكرًا لك'; end if;
  if coalesce(cardinality(p_answers), 0) <> 17 or exists (select 1 from unnest(p_answers) x where x is null or x not between 1 and 5) then
    raise exception 'أجب عن كل العبارات';
  end if;
  if length(coalesce(v_o1, '')) > 300 or length(coalesce(v_o2, '')) > 300 then raise exception 'الإجابة المفتوحة 300 حرف كحد أقصى'; end if;
  if coalesce(v_o1, '') ~ bad or coalesce(v_o2, '') ~ bad then raise exception 'النص يحوي رموزًا غير مسموحة'; end if;
  insert into survey_responses (comm_id, student_id, answers, open1, open2, duration_s)
  values (p_id, auth.uid(), p_answers::smallint[], v_o1, v_o2, case when p_duration between 0 and 86400 then p_duration end);
  update comm_recipients set status = 'done', done_at = now(), read_at = coalesce(read_at, now()) where comm_id = p_id and student_id = auth.uid();
end $$;

-- نتائج الاستبانة للمرسل والمالك: دون أسماء ولا معرّفات، بترتيب عشوائي، ولا تُعرض إلا بعد إغلاق الاستبانة ومن 5 إجابات فأكثر
-- (العرض أثناء فتحها يسمح بمقارنة النتائج قبل إجابة طالب معيّن وبعدها فيُستدل على إجابته)؛
-- والشعبة تُخفى إذا قلّت إجاباتها عن 5 (حتى لا يُستدل على الطالب).
create or replace function public.survey_results(p_id bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare c public.comms; v_n int; v_show boolean;
begin
  perform public._require_comm_staff();
  select * into c from comms where id = p_id and kind = 'survey' and (sender_id = auth.uid() or public.my_role() = 'admin');
  if not found then raise exception 'الاستبانة غير موجودة'; end if;
  select count(*) into v_n from survey_responses where comm_id = p_id;
  v_show := v_n >= 5 and not (c.status = 'active' and c.expires_at > now());
  return jsonb_build_object('id', c.id, 'title', c.title, 'createdAt', c.created_at, 'closesAt', c.expires_at, 'open', c.status = 'active' and c.expires_at > now(),
    'sent', c.n_recipients, 'responses', v_n,
    'sectionsSent', (select coalesce(jsonb_object_agg(t.section, t.n), '{}') from (select coalesce(p.section, '—') section, count(*) n from comm_recipients cr
       join profiles p on p.user_id = cr.student_id where cr.comm_id = p_id group by 1) t),
    'rows', case when v_show then (select coalesce(jsonb_agg(jsonb_build_object('a', to_jsonb(r.answers), 'd', r.duration_s,
        's', case when (select count(*) from survey_responses r2 join profiles p2 on p2.user_id = r2.student_id where r2.comm_id = p_id and p2.section is not distinct from pr.section) >= 5 then pr.section end)
        order by random()), '[]') from survey_responses r join profiles pr on pr.user_id = r.student_id where r.comm_id = p_id) else '[]' end,
    'open1', case when v_show then (select coalesce(jsonb_agg(open1 order by random()), '[]') from survey_responses where comm_id = p_id and open1 is not null) else '[]' end,
    'open2', case when v_show then (select coalesce(jsonb_agg(open2 order by random()), '[]') from survey_responses where comm_id = p_id and open2 is not null) else '[]' end);
end $$;

-- الربط بقياس الأثر (للمالك فقط): إجابات الطالب بالمفتاح نفسه الذي يستعمله impact_get (دون اسم)
create or replace function public.impact_survey(p_study bigint, p_comm bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  if public.my_role() <> 'admin' then raise exception 'ربط الاستبانة بقياس الأثر لمالك المشروع' using errcode = '42501'; end if;
  if not exists (select 1 from impact_studies where id = p_study) then raise exception 'الدراسة غير موجودة' using errcode = 'P0002'; end if;
  if not exists (select 1 from comms where id = p_comm and kind = 'survey') then raise exception 'الاستبانة غير موجودة' using errcode = 'P0002'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('key', md5(p_study::text || r.student_id::text), 'a', to_jsonb(r.answers), 'd', r.duration_s)), '[]')
    from survey_responses r where r.comm_id = p_comm);
end $$;

-- قائمة الاستبانات للربط (للمالك)
create or replace function public.impact_survey_list() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  if public.my_role() <> 'admin' then return '[]'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'title', c.title, 'createdAt', c.created_at,
      'responses', (select count(*) from survey_responses r where r.comm_id = c.id)) order by c.created_at desc), '[]')
    from comms c where c.kind = 'survey');
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.student_submit_survey(bigint, int[], text, text, int), public.survey_results(bigint),
  public.impact_survey(bigint, bigint), public.impact_survey_list() to authenticated;

-- =====================================================================
-- 2026-11-06: إعادة فتح الاستبانة بعد إغلاقها لزيادة الاستجابات
-- يعيد فتحها لمن أُرسلت إليهم أصلًا (3–30 يومًا)؛ من أجاب لا يجيب مرة ثانية، والنتائج تُخفى حتى الإغلاق التالي.
-- =====================================================================
create or replace function public.staff_reopen_survey(p_id bigint, p_days int default 7) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare c public.comms;
begin
  perform public._require_comm_staff();
  select * into c from comms where id = p_id and kind = 'survey' and (sender_id = auth.uid() or public.my_role() = 'admin');
  if not found then raise exception 'الاستبانة غير موجودة'; end if;
  if c.status = 'active' and c.expires_at > now() then raise exception 'الاستبانة مفتوحة بالفعل'; end if;
  if p_days is null or p_days not between 3 and 30 then raise exception 'مدة إعادة الفتح بين 3 و30 يومًا'; end if;
  if not exists (select 1 from comm_recipients where comm_id = p_id and status = 'open') then raise exception 'أجاب كل من أُرسلت إليهم؛ لا حاجة لإعادة الفتح'; end if;
  update comms set status = 'active', cancelled_by = null, cancelled_at = null, expires_at = now() + make_interval(days => p_days) where id = p_id;
  -- يظهر من جديد «جديدة» لمن لم يُجب، فيلفت انتباهه في صندوقه
  update comm_recipients set read_at = null where comm_id = p_id and status = 'open';
  return jsonb_build_object('closesAt', now() + make_interval(days => p_days),
    'pending', (select count(*) from comm_recipients where comm_id = p_id and status = 'open'));
end $$;
revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.staff_reopen_survey(bigint, int) to authenticated;

-- =====================================================================
-- 2026-11-15: المواد الدراسية (تعدد المواد: المرحلتان 2 و3)
--   الهرمية: المادة ← الصف ← الفصل الدراسي ← المقرر. المادة لون وأيقونة فقط؛ كل الصفحات تبقى تعمل على «المقرر الحالي».
--   المقرر الدراسي (kind = 'course') ينتمي إلى مادة؛ البرامج المشتركة بين المواد (التحصيلي) بلا مادة (subject_id = null).
--   المادة الجديدة لا تظهر لغير مالك المشروع حتى يصير فيها مقرر «متاح»؛ والمقرر الجديد يُنشأ «قيد الإعداد» دائمًا.
--   لا يُحذف شيء ولا تتغير معرّفات مقررات الكيمياء؛ كل ما هنا إضافة، وآمن لإعادة التنفيذ.
-- =====================================================================
create table if not exists public.subjects (
  id text primary key,
  name text not null,
  icon text,
  color text,
  sort_order int not null default 100,
  created_at timestamptz not null default now()
);
alter table public.subjects drop constraint if exists subjects_id_check;
alter table public.subjects add constraint subjects_id_check check (id ~ '^[a-z][a-z0-9-]{1,30}$');
create unique index if not exists subjects_name_key on public.subjects (name);
alter table public.subjects enable row level security;
revoke all on public.subjects from anon, authenticated;
insert into public.subjects (id, name, icon, color, sort_order) values ('chem', 'الكيمياء', 'flask', 'teal', 10)
on conflict (id) do nothing;

-- مادة المقرر (فارغة للبرامج المشتركة مثل التحصيلي)
alter table public.courses add column if not exists subject_id text references public.subjects(id);
create index if not exists idx_courses_subject on public.courses (subject_id);
update public.courses set subject_id = 'chem' where subject_id is null and kind = 'course' and subject = 'الكيمياء';

-- مزامنة: المقرر الدراسي يأخذ مادته من اسمها إن لم تُحدد (ملفات البيانات القديمة تكتب subject نصًا)،
-- ويبقى نص subject مطابقًا لاسم المادة دائمًا.
create or replace function public._courses_subject_sync() returns trigger
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  if new.kind = 'course' then
    if new.subject_id is null then select s.id into new.subject_id from public.subjects s where s.name = new.subject; end if;
    if new.subject_id is not null then new.subject := coalesce((select s.name from public.subjects s where s.id = new.subject_id), new.subject); end if;
  end if;
  return new;
end $$;
drop trigger if exists courses_subject_sync on public.courses;
create trigger courses_subject_sync before insert or update of subject, subject_id, kind on public.courses
  for each row execute function public._courses_subject_sync();

-- مقرر واحد لكل (مادة، صف، فصل دراسي)؛ يُنشأ الفهرس فقط إن لم تكن في البيانات الحالية خانة مكررة
do $$ begin
  if not exists (select 1 from pg_indexes where schemaname = 'public' and indexname = 'courses_subject_slot_key')
     and not exists (select 1 from public.courses where kind = 'course' and subject_id is not null
                     group by subject_id, grade, term having count(*) > 1) then
    create unique index courses_subject_slot_key on public.courses (subject_id, grade, term) where kind = 'course' and subject_id is not null;
  end if;
end $$;

-- معرّفات المقررات الجديدة تُولَّد تلقائيًا بدءًا من 101 (1–100 محجوزة للمقررات التي تُضاف بملفات البيانات في المستودع)
do $$
declare v_seq text; v_max bigint; v_last bigint;
begin
  if (select attidentity from pg_attribute where attrelid = 'public.courses'::regclass and attname = 'id') = '' then
    alter table public.courses alter column id add generated by default as identity;
  end if;
  v_seq := pg_get_serial_sequence('public.courses', 'id');
  select greatest(coalesce(max(id), 0), 100) into v_max from public.courses;
  execute format('select last_value from %s', v_seq) into v_last;
  if v_last < v_max then perform setval(v_seq, v_max, true); end if;
end $$;

-- هل المقرر ظاهر لغير المالك؟ المقرر «قيد الإعداد» في مادة ليس فيها مقرر متاح بعد لا يظهر إلا للمالك
-- (فلا تظهر مادة جديدة للفريق قبل جاهزيتها). المقررات بلا مادة (التحصيلي) كما كانت.
create or replace function public._course_listed(p_course bigint) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select public.is_admin() or exists (select 1 from public.courses c where c.id = p_course and (c.status = 'ready' or c.subject_id is null
    or exists (select 1 from public.courses r where r.subject_id = c.subject_id and r.status = 'ready')))
$$;

-- المقررات في الصفحة الأولى ومبدّل المقرر: أُضيفت مادة كل مقرر (subjectId) وعدد معلميه (للمالك)، والأعداد بتجميع واحد لكل جدول
create or replace function public.get_courses() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_admin boolean := public.is_admin();
begin
  perform public._require_member();
  return (with vis as (select c.* from courses c where public._course_ok(c.id) and public._course_listed(c.id)),
    chs as (select ch.course_id, count(*) n from chapters ch join vis on vis.id = ch.course_id group by 1),
    obs as (select ch.course_id, count(*) n from objectives o join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
            join vis on vis.id = ch.course_id group by 1),
    qs as (select ch.course_id, count(*) n, count(*) filter (where q.status = 'approved') a
           from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
           join vis on vis.id = ch.course_id where not q.excluded group by 1),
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

-- المواد مع أرقامها. المالك يرى كل المواد (حتى التي بلا مقررات)؛ غيره يرى مواد المقررات المتاحة التي يصل إليها فقط
-- (المعلم: مقرراته المسندة الجاهزة؛ الطالب: مقرراته المسندة الجاهزة).
create or replace function public.get_subjects() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_role text := public.my_role(); v_admin boolean := public.my_role() = 'admin'; v_student boolean := public.my_role() = 'student';
begin
  if auth.uid() is null then raise exception 'يلزم تسجيل الدخول' using errcode = '28000'; end if;
  if v_role is null or v_role = 'pending' then raise exception 'حسابك بانتظار التفعيل من المشرف' using errcode = '42501'; end if;
  return (with vis as (
      select c.id, c.subject_id, c.status from courses c
      where c.kind = 'course' and c.subject_id is not null
        and (v_admin or (c.status = 'ready' and case when v_student
              then exists (select 1 from course_enrollments e where e.user_id = auth.uid() and e.course_id = c.id)
              else public._course_ok(c.id) end))),
    qs as (select vis.subject_id, count(*) n, count(*) filter (where q.status = 'approved') a
           from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
           join vis on vis.id = ch.course_id where not q.excluded group by 1),
    sts as (select vis.subject_id, count(distinct e.user_id) n from course_enrollments e join profiles p on p.user_id = e.user_id and p.role = 'student'
            join vis on vis.id = e.course_id where not v_student and public._visible_student(e.user_id) group by 1),
    tcs as (select vis.subject_id, count(distinct t.teacher_id) n from teacher_courses t join profiles p on p.user_id = t.teacher_id and p.role = 'viewer'
            join vis on vis.id = t.course_id where not v_student group by 1),
    cs as (select subject_id, count(*) n, count(*) filter (where status = 'ready') r from vis group by 1)
    select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'name', s.name, 'icon', s.icon, 'color', s.color, 'sort', s.sort_order,
        'courses', coalesce(cs.n, 0), 'ready', coalesce(cs.r, 0), 'questions', coalesce(qs.n, 0), 'approved', coalesce(qs.a, 0),
        'students', case when v_student then null else coalesce(sts.n, 0) end, 'teachers', case when v_student then null else coalesce(tcs.n, 0) end)
        order by s.sort_order, s.name), '[]')
    from subjects s left join cs on cs.subject_id = s.id left join qs on qs.subject_id = s.id
      left join sts on sts.subject_id = s.id left join tcs on tcs.subject_id = s.id
    where v_admin or cs.n > 0);
end $$;

-- ---------- إدارة المواد والمقررات (لمالك المشروع) ----------
-- إضافة مادة أو تعديلها: p = {mode: 'create'|'update', id, name, icon, color, sort}
create or replace function public.admin_save_subject(p jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_mode text := coalesce(p->>'mode', 'create');
  v_id text := lower(trim(coalesce(p->>'id', '')));
  v_name text := regexp_replace(trim(coalesce(p->>'name', '')), '\s+', ' ', 'g');
  v_icon text := trim(coalesce(p->>'icon', ''));
  v_color text := trim(coalesce(p->>'color', ''));
  v_sort int;
  v_before jsonb; v_after jsonb;
begin
  perform public._require_admin();
  if v_mode not in ('create', 'update') then raise exception 'إجراء غير صالح' using errcode = '22023'; end if;
  if v_id !~ '^[a-z][a-z0-9-]{1,30}$' then raise exception 'رمز المادة: حروف إنجليزية صغيرة وأرقام وشرطة (2–31 حرفًا) يبدأ بحرف، مثل phys' using errcode = '22023'; end if;
  if char_length(v_name) not between 2 and 40 then raise exception 'اسم المادة بين 2 و40 حرفًا' using errcode = '22023'; end if;
  if v_icon not in ('flask', 'atom', 'leaf', 'sigma', 'globe', 'book', 'dna', 'calc') then raise exception 'أيقونة غير متاحة' using errcode = '22023'; end if;
  if v_color not in ('teal', 'indigo', 'green', 'amber', 'rose', 'violet') then raise exception 'لون غير متاح' using errcode = '22023'; end if;
  begin v_sort := coalesce(nullif(p->>'sort', '')::int, 100); exception when others then raise exception 'الترتيب رقم صحيح' using errcode = '22023'; end;
  if v_sort not between 0 and 999 then raise exception 'الترتيب بين 0 و999' using errcode = '22023'; end if;
  if exists (select 1 from subjects where name = v_name and id <> v_id) then raise exception 'توجد مادة بهذا الاسم' using errcode = '22023'; end if;
  select to_jsonb(s) into v_before from subjects s where s.id = v_id;
  if v_mode = 'create' then
    if v_before is not null then raise exception 'رمز المادة مستخدم؛ اختر رمزًا آخر' using errcode = '22023'; end if;
    insert into subjects (id, name, icon, color, sort_order) values (v_id, v_name, v_icon, v_color, v_sort);
  else
    if v_before is null then raise exception 'المادة غير موجودة' using errcode = 'P0002'; end if;
    update subjects set name = v_name, icon = v_icon, color = v_color, sort_order = v_sort where id = v_id;
    update courses set subject = v_name where subject_id = v_id and subject is distinct from v_name;
  end if;
  select to_jsonb(s) into v_after from subjects s where s.id = v_id;
  perform public._log('subject', 0, case v_mode when 'create' then 'create' else 'edit' end, v_before, v_after, 'المادة: ' || v_name);
  return jsonb_build_object('id', v_id, 'name', v_name, 'icon', v_icon, 'color', v_color, 'sort', v_sort);
end $$;

-- إضافة مقرر في مادة: p = {subjectId, grade, term, code, title?, contentSource?}. يُنشأ «قيد الإعداد» دائمًا ولا يراه غير المالك.
create or replace function public.admin_save_course(p jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_subject text := trim(coalesce(p->>'subjectId', ''));
  v_grade text := trim(coalesce(p->>'grade', ''));
  v_term text := trim(coalesce(p->>'term', ''));
  v_code text := regexp_replace(trim(coalesce(p->>'code', '')), '\s+', ' ', 'g');
  v_title text := nullif(regexp_replace(trim(coalesce(p->>'title', '')), '\s+', ' ', 'g'), '');
  v_src text := nullif(trim(coalesce(p->>'contentSource', '')), '');
  v_name text; v_id bigint; v_gi int; v_ti int;
begin
  perform public._require_admin();
  select name into v_name from subjects where id = v_subject;
  if v_name is null then raise exception 'المادة غير موجودة' using errcode = '22023'; end if;
  v_gi := array_position(array['الأول الثانوي', 'الثاني الثانوي', 'الثالث الثانوي'], v_grade);
  v_ti := array_position(array['الأول', 'الثاني', 'الثالث'], v_term);
  if v_gi is null then raise exception 'الصف غير صالح' using errcode = '22023'; end if;
  if v_ti is null then raise exception 'الفصل الدراسي غير صالح' using errcode = '22023'; end if;
  if char_length(v_code) not between 2 and 40 then raise exception 'اسم المقرر بين 2 و40 حرفًا' using errcode = '22023'; end if;
  if v_title is not null and char_length(v_title) > 80 then raise exception 'العنوان طويل' using errcode = '22023'; end if;
  if v_src is not null and char_length(v_src) > 300 then raise exception 'مصدر المحتوى طويل (300 حرف كحد أقصى)' using errcode = '22023'; end if;
  if exists (select 1 from courses where kind = 'course' and subject_id = v_subject and grade = v_grade and term = v_term) then
    raise exception 'يوجد مقرر لهذه المادة في الصف والفصل نفسيهما' using errcode = '22023';
  end if;
  if exists (select 1 from courses where code = v_code) then raise exception 'يوجد مقرر بهذا الاسم؛ اختر اسمًا آخر' using errcode = '22023'; end if;
  insert into courses (code, title, subject, subject_id, grade, term, country, content_source, status, sort_order, kind)
    values (v_code, coalesce(v_title, v_code), v_name, v_subject, v_grade, v_term, 'السعودية', v_src, 'preparing', 100 + v_gi * 10 + v_ti, 'course')
    returning id into v_id;
  perform public._log('course', v_id, 'create', null,
    jsonb_build_object('id', v_id, 'code', v_code, 'subjectId', v_subject, 'grade', v_grade, 'term', v_term, 'status', 'preparing'), 'مقرر جديد: ' || v_code);
  return jsonb_build_object('id', v_id, 'code', v_code, 'subjectId', v_subject, 'grade', v_grade, 'term', v_term, 'status', 'preparing');
end $$;

-- إسناد معلم لمادة: add يسند له كل مقررات المادة الحالية، remove يلغي إسناد مقرراتها. يرجع عدد مقررات المادة المسندة له بعد التنفيذ.
-- (الإسناد يتوسع إلى صفوف teacher_courses؛ المقرر الذي يُضاف للمادة لاحقًا يُسند من جديد.)
create or replace function public.admin_assign_teacher_subject(p_teacher uuid, p_subject text, p_mode text default 'add') returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_n int; v_name text;
begin
  perform public._require_admin();
  if p_mode not in ('add', 'remove') then raise exception 'إجراء غير صالح' using errcode = '22023'; end if;
  if not exists (select 1 from profiles where user_id = p_teacher and role = 'viewer') then raise exception 'الحساب ليس حساب معلم' using errcode = '22023'; end if;
  select name into v_name from subjects where id = p_subject;
  if v_name is null then raise exception 'المادة غير موجودة' using errcode = '22023'; end if;
  if p_mode = 'add' then
    insert into teacher_courses (teacher_id, course_id)
      select p_teacher, c.id from courses c where c.subject_id = p_subject and c.kind = 'course' on conflict do nothing;
  else
    delete from teacher_courses t using courses c where t.teacher_id = p_teacher and c.id = t.course_id and c.subject_id = p_subject;
  end if;
  select count(*) into v_n from teacher_courses t join courses c on c.id = t.course_id where t.teacher_id = p_teacher and c.subject_id = p_subject;
  perform public._log('teacher_subject', 0, p_mode, null, jsonb_build_object('teacher', p_teacher, 'subject', p_subject, 'courses', v_n),
    (case p_mode when 'add' then 'إسناد مادة ' else 'إلغاء إسناد مادة ' end) || v_name || ' للمعلم ' || coalesce((select display_name from profiles where user_id = p_teacher), ''));
  return v_n;
end $$;

-- معلمو المنصة مع مقرراتهم المسندة (لتبويب «المعلمون» في صفحة المادة)
create or replace function public.admin_list_teachers() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', pr.user_id, 'name', pr.display_name, 'username', split_part(u.email, '@', 1),
      'courses', (select coalesce(jsonb_agg(t.course_id order by t.course_id), '[]') from teacher_courses t where t.teacher_id = pr.user_id))
      order by pr.display_name), '[]')
    from profiles pr join auth.users u on u.id = pr.user_id where pr.role = 'viewer');
end $$;

-- إجماليات رئيسية المالك دون تكرار: الطالب المسند لأكثر من مادة يُعد مرة واحدة، وكذلك المعلم
create or replace function public.admin_platform_totals() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return jsonb_build_object(
    'students', (select count(distinct e.user_id) from course_enrollments e join profiles p on p.user_id = e.user_id and p.role = 'student'),
    'teachers', (select count(distinct t.teacher_id) from teacher_courses t join profiles p on p.user_id = t.teacher_id and p.role = 'viewer'));
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.get_courses(), public.get_subjects(), public.admin_save_subject(jsonb), public.admin_save_course(jsonb),
  public.admin_assign_teacher_subject(uuid, text, text), public.admin_list_teachers(), public.admin_platform_totals() to authenticated;
revoke execute on function public._courses_subject_sync(), public._course_listed(bigint) from authenticated;

-- =====================================================================
-- 2026-11-19: تعدد المواد — المرحلة 4
--   (1) المراجع العلمي والمشرف التربوي بنطاق مواد: صفوف staff_subjects تقيّده بمقررات هذه المواد في قاعدة البيانات نفسها
--       (السياسات والدوال المحمية عبر _course_ok)؛ ومن لا نطاق له يرى كل شيء كما كان (متوافق مع السابق).
--       المقيَّد لا يرى البرامج المشتركة بلا مادة (التحصيلي) ولا سجل تعديلات المواد والمقررات.
--   (2) الاستبانة تنتمي إلى مقرر (comms.course_id الموجود أصلًا) ومنه إلى مادته: تُرسل لطلاب المقرر المسجلين فيه،
--       وتُعرض عباراتها باسم المادة، وتُصفّى النتائج بالمادة والمقرر. الاستبانات السابقة تُنقل إلى مقرر الكيمياء الذي ينتمي إليه طلابها.
--   (3) الطالب: مادة كل مقرر في get_me (لتبويبات المواد).
--   (4) لوحة مقارنة المواد للمالك: أرقام مجمّعة فقط (admin_compare_subjects).
--   كل ما هنا إضافة أو استبدال لدوال، وآمن لإعادة التنفيذ؛ لا يُحذف شيء من بيانات الطلاب.
-- =====================================================================
create table if not exists public.staff_subjects (
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  subject_id text not null references public.subjects(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (user_id, subject_id)
);
alter table public.staff_subjects enable row level security;
revoke all on public.staff_subjects from anon, authenticated;

-- هل الحساب الحالي مراجع أو مشرف مقيَّد بمواد؟
create or replace function public._staff_scoped() returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select exists (select 1 from public.profiles p join public.staff_subjects s on s.user_id = p.user_id
                 where p.user_id = auth.uid() and p.role in ('reviewer', 'supervisor'))
$$;

-- هل يستطيع الحساب الحالي قراءة هذا المقرر؟ المعلم: مقرراته المسندة الجاهزة. المراجع والمشرف المقيَّدان: مقررات موادهما فقط.
create or replace function public._course_ok(p_course bigint) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select case (select role from public.profiles where user_id = auth.uid())
    when 'viewer' then exists (select 1 from public.teacher_courses t join public.courses c on c.id = t.course_id
                               where t.teacher_id = auth.uid() and t.course_id = p_course and c.status = 'ready')
    when 'reviewer' then not exists (select 1 from public.staff_subjects s where s.user_id = auth.uid())
      or exists (select 1 from public.courses c join public.staff_subjects s on s.subject_id = c.subject_id and s.user_id = auth.uid() where c.id = p_course)
    when 'supervisor' then not exists (select 1 from public.staff_subjects s where s.user_id = auth.uid())
      or exists (select 1 from public.courses c join public.staff_subjects s on s.subject_id = c.subject_id and s.user_id = auth.uid() where c.id = p_course)
    else true end
$$;
create or replace function public._require_course(p_course bigint) returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if (public.my_role() = 'viewer' or public._staff_scoped()) and (p_course is null or not public._course_ok(p_course)) then
    raise exception 'هذا المقرر غير متاح لحسابك' using errcode = '42501';
  end if;
end $$;

-- سجل التعديلات للمقيَّد: الأسئلة والأهداف والمحتوى المكمّل في مقرراته فقط
create or replace function public._revision_ok(p_entity text, p_id bigint) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select not public._staff_scoped() or case p_entity
    when 'question' then public._course_ok(public._course_of_question(p_id))
    when 'objective' then public._course_ok(public._course_of_objective(p_id))
    when 'supplement' then public._course_ok(public._course_of_objective(p_id))
    else false end
$$;
drop policy if exists revisions_read on public.revisions;
create policy revisions_read on public.revisions for select to authenticated using (public.is_reviewer() and public._revision_ok(entity, entity_id));

-- ---------- أدوات المراجعة: كل دالة تعمل على عنصر بعينه تتحقق من نطاق مقرره ----------
create or replace function public.review_objective(p_code text, p_action text, p_approved_text text default null, p_note text default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; v_status text; v_text text;
begin
  perform public._require_reviewer();
  select * into o from public.objectives where code = p_code;
  if not found or not public._course_ok(public._course_of_lesson(o.lesson_id)) then raise exception 'الهدف غير موجود'; end if;
  v_status := case p_action when 'approve' then 'approved' when 'return' then 'returned' when 'reset' then 'pending' end;
  if v_status is null then raise exception 'إجراء غير صالح'; end if;
  if p_action = 'return' and coalesce(trim(p_note), '') = '' then raise exception 'اكتب سبب الإعادة للمراجعة'; end if;
  v_text := o.approved_text;
  if p_action = 'approve' then
    -- المراجع يعتمد الصياغة الحالية فقط؛ تغيير الصياغة لمالك المشروع
    v_text := trim(coalesce(case when public.is_admin() then nullif(p_approved_text, '') end, o.approved_text, o.proposed_text, o.original_text));
    if length(v_text) < 8 then raise exception 'الصياغة المعتمدة غير صالحة'; end if;
  end if;
  update public.objectives set review_status = v_status, approved_text = v_text, reviewed_by = auth.uid(), reviewed_at = now() where id = o.id;
  perform public._log('objective', o.id, p_action, jsonb_build_object('reviewStatus', o.review_status, 'approvedText', o.approved_text),
    jsonb_build_object('reviewStatus', v_status, 'approvedText', v_text), p_note);
end $$;

create or replace function public.review_supplement(p_code text, p_action text, p_supplement text default null, p_note text default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; s public.supplements; v_status text; v_text text;
begin
  perform public._require_reviewer();
  select * into o from public.objectives where code = p_code;
  if found and not public._course_ok(public._course_of_lesson(o.lesson_id)) then raise exception 'الهدف غير موجود'; end if;
  select * into s from public.supplements where objective_id = o.id;
  if not found then raise exception 'لا يوجد محتوى مكمّل لهذا الهدف'; end if;
  v_status := case p_action when 'approve' then 'approved' when 'return' then 'returned' when 'reset' then 'pending' end;
  if v_status is null then raise exception 'إجراء غير صالح'; end if;
  if nullif(trim(p_supplement), '') is not null and trim(p_supplement) <> s.supplement and not public.is_admin() then
    raise exception 'تعديل نص المحتوى لمالك المشروع فقط؛ اكتب ملاحظتك بدلًا من ذلك' using errcode = '42501';
  end if;
  v_text := coalesce(nullif(trim(p_supplement), ''), s.supplement);
  update public.supplements set review_status = v_status, supplement = v_text where objective_id = o.id;
  perform public._log('supplement', o.id, p_action, jsonb_build_object('reviewStatus', s.review_status, 'supplement', s.supplement),
    jsonb_build_object('reviewStatus', v_status, 'supplement', v_text), p_note);
end $$;

create or replace function public.set_question_status(p_id bigint, p_status text, p_note text default null)
returns void language plpgsql security definer set search_path = public, pg_temp as $$
declare q public.questions; a public.question_answers;
begin
  perform public._require_reviewer();
  select * into q from public.questions where id = p_id;
  if not found or not public._course_ok(public._course_of_objective(q.objective_id)) then raise exception 'السؤال غير موجود'; end if;
  if p_status not in ('generated', 'in_review', 'needs_revision', 'approved') then raise exception 'حالة غير صالحة'; end if;
  if p_status = 'needs_revision' and coalesce(trim(p_note), '') = '' then raise exception 'اكتب ملاحظة توضح المطلوب تعديله'; end if;
  select * into a from public.question_answers where question_id = p_id;
  if p_status = 'approved' and coalesce((a.auto_check->>'passed')::boolean, false) = false then
    raise exception 'لا يمكن الاعتماد قبل اجتياز التحقق الآلي؛ عدّل السؤال أولًا';
  end if;
  update public.questions set status = p_status, reviewed_by = auth.uid(), reviewed_at = now() where id = p_id;
  if coalesce(trim(p_note), '') <> '' then update public.question_answers set reviewer_notes = trim(p_note) where question_id = p_id; end if;
  perform public._log('question', p_id, 'status', jsonb_build_object('status', q.status), jsonb_build_object('status', p_status), p_note);
end $$;

create or replace function public.get_question(p_id bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_reviewer();
  if not exists (select 1 from questions q where q.id = p_id and public._course_ok(public._course_of_objective(q.objective_id))) then
    raise exception 'السؤال غير موجود' using errcode = 'P0002';
  end if;
  return (select public._q_public(q, a, true) from questions q left join question_answers a on a.question_id = q.id where q.id = p_id);
end $$;

create or replace function public.get_revisions(p_limit int default 100, p_question bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_reviewer();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', r.id, 'entity', r.entity, 'entity_id', r.entity_id, 'action', r.action,
      'note', r.note, 'at', r.at, 'user', r.user_name, 'before_json', r.before_json, 'after_json', r.after_json) order by r.id desc), '[]')
    from (select * from revisions where (p_question is null or (entity = 'question' and entity_id = p_question)) and public._revision_ok(entity, entity_id)
          order by id desc limit least(greatest(coalesce(p_limit, 100), 1), 500)) r);
end $$;

create or replace function public.add_note(p_code text, p_entity text, p_body text, p_question bigint default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare o public.objectives; n public.review_notes;
begin
  perform public._require_reviewer();
  select * into o from public.objectives where code = p_code;
  if not found or not public._course_ok(public._course_of_lesson(o.lesson_id)) then raise exception 'الهدف غير موجود'; end if;
  if p_entity not in ('objective', 'question', 'supplement') then raise exception 'نوع الملاحظة غير صالح'; end if;
  if p_entity = 'question' and not exists (select 1 from public.questions where id = p_question and objective_id = o.id) then raise exception 'السؤال غير موجود في هذا الهدف'; end if;
  if length(trim(coalesce(p_body, ''))) < 3 then raise exception 'اكتب الملاحظة'; end if;
  if length(p_body) > 2000 then raise exception 'الملاحظة طويلة جدًا (2000 حرف كحد أقصى)'; end if;
  insert into public.review_notes (objective_id, question_id, entity, body, author, author_name)
  values (o.id, case when p_entity = 'question' then p_question end, p_entity, trim(p_body), auth.uid(),
    (select display_name from public.profiles where user_id = auth.uid()))
  returning * into n;
  return public._note_json(n);
end $$;

create or replace function public.get_notes(p_code text default null, p_status text default 'open') returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_scoped boolean := public._staff_scoped();
begin
  perform public._require_reviewer();
  return (select coalesce(jsonb_agg(public._note_json(n) order by n.created_at desc), '[]') from (
    select n.* from public.review_notes n join public.objectives o on o.id = n.objective_id
    where (p_code is null or o.code = p_code)
      and (not v_scoped or public._course_ok(public._course_of_lesson(o.lesson_id)))
      and (p_code is not null or coalesce(p_status, 'open') = 'all'
           or (coalesce(p_status, 'open') = 'open' and n.resolved_at is null)
           or (p_status = 'resolved' and n.resolved_at is not null))
    order by n.created_at desc limit 500) n);
end $$;

create or replace function public.delete_note(p_id bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_reviewer();
  delete from public.review_notes n where n.id = p_id and (public.is_admin() or (n.author = auth.uid() and n.resolved_at is null) or n.source = 'student')
    and public._course_ok(public._course_of_objective(n.objective_id));
  if not found then raise exception 'لا يمكن حذف هذه الملاحظة' using errcode = '42501'; end if;
end $$;

-- ---------- إدارة النطاق (لمالك المشروع) ----------
-- يستبدل نطاق المراجع أو المشرف: p_subjects فارغة = كل المواد (دون تقييد)
create or replace function public.admin_set_staff_subjects(p_user uuid, p_subjects text[]) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_role text; v_list text[]; v_before text[];
begin
  perform public._require_admin();
  select role into v_role from profiles where user_id = p_user;
  if v_role is null or v_role not in ('reviewer', 'supervisor') then raise exception 'النطاق بالمواد للمراجع العلمي والمشرف التربوي فقط' using errcode = '22023'; end if;
  select coalesce(array_agg(distinct x order by x), '{}') into v_list from unnest(coalesce(p_subjects, '{}')) x where x is not null and x <> '';
  if exists (select 1 from unnest(v_list) x where not exists (select 1 from subjects s where s.id = x)) then raise exception 'مادة غير موجودة' using errcode = '22023'; end if;
  select coalesce(array_agg(subject_id order by subject_id), '{}') into v_before from staff_subjects where user_id = p_user;
  delete from staff_subjects where user_id = p_user and not (subject_id = any(v_list));
  insert into staff_subjects (user_id, subject_id) select p_user, x from unnest(v_list) x on conflict do nothing;
  if v_before is distinct from v_list then
    perform public._log('staff_subjects', 0, 'set', jsonb_build_object('user', p_user, 'subjects', to_jsonb(v_before)), jsonb_build_object('user', p_user, 'subjects', to_jsonb(v_list)),
      'نطاق ' || coalesce((select display_name from profiles where user_id = p_user), '') || ': ' ||
      coalesce((select string_agg(s.name, '، ' order by s.sort_order) from subjects s where s.id = any(v_list)), 'كل المواد'));
  end if;
  return jsonb_build_object('user', p_user, 'subjects', to_jsonb(v_list));
end $$;

-- حسابات الفريق: أُضيف نطاق المواد للمراجع والمشرف
create or replace function public.admin_list_staff() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', pr.user_id, 'username', split_part(u.email, '@', 1), 'name', pr.display_name,
      'role', pr.role, 'createdAt', pr.created_at, 'lastSignIn', u.last_sign_in_at, 'self', pr.user_id = auth.uid(),
      'assignedCourses', case when pr.role = 'viewer' then (select count(*) from teacher_courses t where t.teacher_id = pr.user_id) end,
      'assignedStudents', case when pr.role = 'viewer' then (select count(*) from teacher_students t where t.teacher_id = pr.user_id) end,
      'subjects', case when pr.role in ('reviewer', 'supervisor') then (select coalesce(jsonb_agg(s.subject_id order by s.subject_id), '[]') from staff_subjects s where s.user_id = pr.user_id) end)
      order by case pr.role when 'admin' then 0 when 'reviewer' then 1 when 'supervisor' then 2 when 'principal' then 3 when 'viewer' then 4 else 5 end, pr.display_name), '[]')
    from profiles pr join auth.users u on u.id = pr.user_id
    where pr.role in ('admin', 'reviewer', 'viewer', 'supervisor', 'principal') or (pr.role = 'pending' and (pr.staff or not pr.managed)));
end $$;

-- تغيير الدور إلى غير المراجع والمشرف يلغي نطاق المواد (فلا يعود نطاق قديم منسي إن أُعيد الدور لاحقًا)
create or replace function public.admin_update_staff(p_id uuid, p_name text, p_role text) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform public._require_admin();
  if p_role not in ('reviewer', 'viewer', 'supervisor', 'principal', 'pending') then raise exception 'الدور غير صالح'; end if;
  if p_id = auth.uid() then raise exception 'لا يمكن تعديل حسابك من هنا'; end if;
  if not exists (select 1 from profiles where user_id = p_id and role <> 'admin' and role <> 'student' and (staff or not managed)) then raise exception 'الحساب ليس حساب فريق'; end if;
  update profiles set display_name = coalesce(nullif(trim(p_name), ''), display_name), role = p_role, staff = true where user_id = p_id;
  if p_role not in ('reviewer', 'supervisor') then delete from staff_subjects where user_id = p_id; end if;
end $$;

-- الحساب الحالي: أُضيفت مادة كل مقرر للطالب (subjectId) ونطاق المواد للمراجع والمشرف (scope؛ فارغ = كل المواد)
create or replace function public.get_me() returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select case when auth.uid() is null then null else
    (select jsonb_build_object('id', user_id, 'username', split_part(coalesce((select u.email from auth.users u where u.id = profiles.user_id), email), '@', 1), 'displayName', display_name, 'role', role,
       'section', section, 'grade', grade, 'profileConfirmed', profile_confirmed,
       -- مقررات الطالب المسندة (الجاهزة) لعرضها في الترويسة
       'courses', (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'code', c.code, 'grade', c.grade, 'term', c.term, 'kind', c.kind, 'subjectId', c.subject_id) order by c.sort_order), '[]')
         from course_enrollments e join courses c on c.id = e.course_id and c.status = 'ready' where e.user_id = profiles.user_id),
       'scope', case when role in ('reviewer', 'supervisor') then (select coalesce(jsonb_agg(s.subject_id order by s.subject_id), '[]') from staff_subjects s where s.user_id = profiles.user_id) end)
     from profiles where user_id = auth.uid()) end
$$;

-- ---------- الاستبانة لكل مقرر ومادته ----------
-- اسم مادة المقرر (فارغ للبرامج المشتركة)
create or replace function public._course_subject_name(p_course bigint) returns text
language sql stable security definer set search_path = public, pg_temp as $$
  select s.name from public.courses c join public.subjects s on s.id = c.subject_id where c.id = p_course
$$;

-- مرة واحدة: الاستبانات السابقة (أُرسلت قبل ربطها بمقرر) تُنقل إلى مقرر الكيمياء الأكثر تسجيلًا بين من أُرسلت إليهم،
-- وإلا فأول مقرر كيمياء؛ ولا تتغير الإجابات ولا النتائج.
do $$ begin
  if not exists (select 1 from public.schema_flags where key = 'survey_course_2026_11_19') then
    update public.comms c set course_id = coalesce(
        (select e.course_id from public.comm_recipients cr join public.course_enrollments e on e.user_id = cr.student_id
           join public.courses k on k.id = e.course_id and k.subject_id = 'chem'
         where cr.comm_id = c.id group by e.course_id order by count(*) desc, e.course_id limit 1),
        (select k.id from public.courses k where k.subject_id = 'chem' order by (k.status = 'ready') desc, k.sort_order, k.id limit 1))
      where c.kind = 'survey'
        and not exists (select 1 from public.courses k where k.id = c.course_id and k.subject_id is not null)
        and exists (select 1 from public.courses k where k.subject_id = 'chem');
    insert into public.schema_flags (key) values ('survey_course_2026_11_19');
  end if;
end $$;

-- الإرسال: الاستبانة كالمهمة تتطلب مقررًا متاحًا لحساب المرسل، وتصل لطلابه المسجلين في ذلك المقرر فقط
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
    if v_lesson is null or not exists (select 1 from lessons l join chapters ch on ch.id = l.chapter_id where l.id = v_lesson and ch.course_id = v_course) then raise exception 'اختر درسًا من هذا المقرر'; end if;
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

-- المُرسَل: أُضيف مقرر كل رسالة ومادتها، والتصفية p_filter = {subject, course, kind}. (p_course يبقى للتوافق ولا يُصفّي)
drop function if exists public.staff_list_comms(bigint);
create or replace function public.staff_list_comms(p_course bigint default null, p_filter jsonb default '{}') returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_role text := public.my_role(); v_subj text := nullif(p_filter->>'subject', ''); v_crs bigint := nullif(p_filter->>'course', '')::bigint; v_kind text := nullif(p_filter->>'kind', '');
begin
  perform public._require_comm_staff();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'kind', c.kind, 'title', c.title, 'body', c.body, 'sender', c.sender_name, 'mine', c.sender_id = auth.uid(),
      'createdAt', c.created_at, 'status', c.status, 'n', c.n_recipients, 'audience', c.audience,
      'courseId', nullif(c.course_id, 0), 'course', k.code, 'subjectId', k.subject_id, 'subject', s.name,
      'read', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.read_at is not null),
      'help', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.reply_code = 2),
      'ack', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.reply_code = 1),
      'task', case when c.kind = 'task' then jsonb_build_object('lesson', (select l.title from lessons l where l.id = c.lesson_id), 'n', c.n_questions, 'minAccuracy', c.min_accuracy, 'dueAt', c.due_at, 'reward', c.reward_points,
         'done', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'done'),
         'open', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'open'),
         'missed', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'missed')) end,
      'survey', case when c.kind = 'survey' then jsonb_build_object('closesAt', c.expires_at, 'open', c.expires_at > now(),
         'responses', (select count(*) from comm_recipients cr where cr.comm_id = c.id and cr.status = 'done')) end)
    order by c.created_at desc), '[]')
    from (select * from comms x where (v_role = 'admin' or x.sender_id = auth.uid())
            and (v_kind is null or x.kind = v_kind) and (v_crs is null or x.course_id = v_crs)
            and (v_subj is null or exists (select 1 from courses k2 where k2.id = x.course_id and k2.subject_id = v_subj))
          order by x.created_at desc limit 50) c
      left join courses k on k.id = c.course_id left join subjects s on s.id = k.subject_id);
end $$;

-- صندوق الطالب: أُضيف اسم مادة الاستبانة (تُعرض عباراتها به)
create or replace function public.student_inbox() returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare r record;
begin
  perform public._require_student();
  for r in select cr.comm_id from comm_recipients cr join comms c on c.id = cr.comm_id
           where cr.student_id = auth.uid() and cr.status = 'open' and c.kind = 'task' and c.status = 'active' and c.expires_at > now() loop
    perform public._comm_refresh(r.comm_id, auth.uid());
  end loop;
  return jsonb_build_object(
    'unread', (select count(*) from comm_recipients cr join comms c on c.id = cr.comm_id where cr.student_id = auth.uid() and cr.read_at is null and c.status = 'active' and c.expires_at > now()),
    'items', (select coalesce(jsonb_agg(x.j order by x.at desc), '[]') from (
      select c.created_at at, jsonb_build_object('id', c.id, 'kind', c.kind, 'title', c.title, 'body', c.body, 'sender', c.sender_name, 'createdAt', c.created_at,
        'read', cr.read_at is not null, 'reply', cr.reply_code,
        'task', case when c.kind = 'task' then jsonb_build_object('lessonId', c.lesson_id, 'lesson', (select l.title from lessons l where l.id = c.lesson_id),
          'n', c.n_questions, 'minAccuracy', c.min_accuracy, 'dueAt', c.due_at, 'status', cr.status, 'valid', cr.valid_cnt, 'correct', cr.correct_cnt,
          'reward', c.reward_points, 'rewardGot', cr.reward_pts) end,
        'survey', case when c.kind = 'survey' then jsonb_build_object('done', cr.status = 'done', 'closesAt', c.expires_at,
          'subject', public._course_subject_name(c.course_id), 'course', (select k.code from courses k where k.id = c.course_id)) end) j
      from comm_recipients cr join comms c on c.id = cr.comm_id
      where cr.student_id = auth.uid() and c.status = 'active' and c.expires_at > now()
      order by c.created_at desc limit 50) x));
end $$;

-- نتائج الاستبانة: أُضيف مقررها ومادتها (تُعرض العبارات باسم المادة)
create or replace function public.survey_results(p_id bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare c public.comms; v_n int; v_show boolean;
begin
  perform public._require_comm_staff();
  select * into c from comms where id = p_id and kind = 'survey' and (sender_id = auth.uid() or public.my_role() = 'admin');
  if not found then raise exception 'الاستبانة غير موجودة'; end if;
  select count(*) into v_n from survey_responses where comm_id = p_id;
  v_show := v_n >= 5 and not (c.status = 'active' and c.expires_at > now());
  return jsonb_build_object('id', c.id, 'title', c.title, 'createdAt', c.created_at, 'closesAt', c.expires_at, 'open', c.status = 'active' and c.expires_at > now(),
    'sent', c.n_recipients, 'responses', v_n,
    'courseId', nullif(c.course_id, 0), 'course', (select k.code from courses k where k.id = c.course_id), 'subject', public._course_subject_name(c.course_id),
    'sectionsSent', (select coalesce(jsonb_object_agg(t.section, t.n), '{}') from (select coalesce(p.section, '—') section, count(*) n from comm_recipients cr
       join profiles p on p.user_id = cr.student_id where cr.comm_id = p_id group by 1) t),
    'rows', case when v_show then (select coalesce(jsonb_agg(jsonb_build_object('a', to_jsonb(r.answers), 'd', r.duration_s,
        's', case when (select count(*) from survey_responses r2 join profiles p2 on p2.user_id = r2.student_id where r2.comm_id = p_id and p2.section is not distinct from pr.section) >= 5 then pr.section end)
        order by random()), '[]') from survey_responses r join profiles pr on pr.user_id = r.student_id where r.comm_id = p_id) else '[]' end,
    'open1', case when v_show then (select coalesce(jsonb_agg(open1 order by random()), '[]') from survey_responses where comm_id = p_id and open1 is not null) else '[]' end,
    'open2', case when v_show then (select coalesce(jsonb_agg(open2 order by random()), '[]') from survey_responses where comm_id = p_id and open2 is not null) else '[]' end);
end $$;

-- قائمة الاستبانات للربط بقياس الأثر (للمالك): أُضيف مقررها ومادتها
create or replace function public.impact_survey_list() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform public._require_member();
  if public.my_role() <> 'admin' then return '[]'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'title', c.title, 'createdAt', c.created_at,
      'courseId', nullif(c.course_id, 0), 'course', k.code, 'subjectId', k.subject_id, 'subject', s.name,
      'responses', (select count(*) from survey_responses r where r.comm_id = c.id)) order by c.created_at desc), '[]')
    from comms c left join courses k on k.id = c.course_id left join subjects s on s.id = k.subject_id where c.kind = 'survey');
end $$;

-- ---------- لوحة مقارنة المواد (لمالك المشروع، أرقام مجمّعة فقط) ----------
create index if not exists idx_pa_answered on public.practice_answers (answered_at);
create or replace function public.admin_compare_subjects() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_now timestamptz := now();
begin
  perform public._require_admin();
  return (with cs as (select c.id, coalesce(c.subject_id, '') sid, c.status from courses c where c.subject_id is not null or c.kind <> 'course'),
    qmap as (select q.id, cs.sid, q.status, q.excluded from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
             join chapters ch on ch.id = l.chapter_id join cs on cs.id = ch.course_id),
    qs as (select sid, count(*) filter (where not excluded) n, count(*) filter (where not excluded and status = 'approved') a from qmap group by 1),
    st as (select cs.sid, count(distinct e.user_id) n from course_enrollments e join profiles p on p.user_id = e.user_id and p.role = 'student' join cs on cs.id = e.course_id group by 1),
    tc as (select cs.sid, count(distinct t.teacher_id) n from teacher_courses t join profiles p on p.user_id = t.teacher_id and p.role = 'viewer' join cs on cs.id = t.course_id group by 1),
    sec as (select cs.sid, count(distinct coalesce(p.grade, '') || '|' || coalesce(p.section, '')) n from course_enrollments e join profiles p on p.user_id = e.user_id and p.role = 'student'
            join cs on cs.id = e.course_id where p.section is not null group by 1),
    ans as (select qmap.sid, s.user_id, a.correct, a.answered_at from practice_answers a join practice_sessions s on s.id = a.session_id join qmap on qmap.id = a.question_id),
    act as (select sid, count(*) all_n, count(*) filter (where correct) all_c,
              count(*) filter (where answered_at > v_now - interval '30 days') n30, count(*) filter (where answered_at > v_now - interval '30 days' and correct) c30,
              count(*) filter (where answered_at > v_now - interval '7 days') n7,
              count(distinct user_id) filter (where answered_at > v_now - interval '30 days') u30,
              count(distinct user_id) filter (where answered_at > v_now - interval '7 days') u7,
              count(distinct user_id) uall from ans group by 1),
    imp as (select cs.sid, count(distinct i.id) studies,
              count(*) filter (where x.pre is not null and x.post is not null) paired,
              avg(100.0 * x.pre / i.pre_max) filter (where x.pre is not null and x.post is not null) pre,
              avg(100.0 * x.post / i.post_max) filter (where x.pre is not null and x.post is not null) post
            from impact_studies i join cs on cs.id = i.course_id left join impact_scores x on x.study_id = i.id group by 1),
    sv as (select cs.sid, count(distinct c.id) n, count(r.comm_id) responses
           from comms c join cs on cs.id = c.course_id left join survey_responses r on r.comm_id = c.id where c.kind = 'survey' group by 1),
    svs as (select cs.sid, sum(c.n_recipients) sent from comms c join cs on cs.id = c.course_id where c.kind = 'survey' group by 1),
    crs as (select sid, count(*) n, count(*) filter (where status = 'ready') r from cs group by 1),
    rows as (
      select s.id sid, s.name, s.icon, s.color, s.sort_order so from subjects s
      union all select '', 'برامج مشتركة', null, null, 10000 where exists (select 1 from cs where sid = ''))
    select coalesce(jsonb_agg(jsonb_build_object('id', nullif(r.sid, ''), 'name', r.name, 'icon', r.icon, 'color', r.color, 'shared', r.sid = '',
        'courses', coalesce(crs.n, 0), 'ready', coalesce(crs.r, 0),
        'questions', coalesce(qs.n, 0), 'approved', coalesce(qs.a, 0),
        'students', coalesce(st.n, 0), 'teachers', coalesce(tc.n, 0), 'sections', coalesce(sec.n, 0),
        'answers7', coalesce(act.n7, 0), 'answers30', coalesce(act.n30, 0), 'answersAll', coalesce(act.all_n, 0),
        'active7', coalesce(act.u7, 0), 'active30', coalesce(act.u30, 0), 'activeAll', coalesce(act.uall, 0),
        'accuracy30', round(100.0 * act.c30 / nullif(act.n30, 0), 1), 'accuracyAll', round(100.0 * act.all_c / nullif(act.all_n, 0), 1),
        'impact', case when imp.studies > 0 then jsonb_build_object('studies', imp.studies, 'paired', imp.paired,
            'pre', round(imp.pre, 1), 'post', round(imp.post, 1), 'gain', round(imp.post - imp.pre, 1)) end,
        'surveys', case when sv.n > 0 then jsonb_build_object('n', sv.n, 'responses', sv.responses, 'sent', coalesce(svs.sent, 0)) end)
        order by r.so, r.name), '[]')
    from rows r left join crs on crs.sid = r.sid left join qs on qs.sid = r.sid left join st on st.sid = r.sid left join tc on tc.sid = r.sid
      left join sec on sec.sid = r.sid left join act on act.sid = r.sid left join imp on imp.sid = r.sid left join sv on sv.sid = r.sid left join svs on svs.sid = r.sid);
end $$;

revoke execute on all functions in schema public from anon, public;
grant execute on function public.get_me() to anon, authenticated;
grant execute on function public.review_objective(text, text, text, text), public.review_supplement(text, text, text, text),
  public.set_question_status(bigint, text, text), public.get_question(bigint), public.get_revisions(int, bigint),
  public.add_note(text, text, text, bigint), public.get_notes(text, text), public.delete_note(bigint),
  public.admin_set_staff_subjects(uuid, text[]), public.admin_list_staff(), public.admin_update_staff(uuid, text, text),
  public.staff_send_comm(jsonb), public.staff_list_comms(bigint, jsonb), public.student_inbox(), public.survey_results(bigint),
  public.impact_survey_list(), public.admin_compare_subjects() to authenticated;
-- سياسات RLS تستدعي هذه الدوال بدور المستخدم
grant execute on function public._course_ok(bigint), public._revision_ok(text, bigint) to authenticated;
revoke execute on function public._staff_scoped(), public._require_course(bigint), public._course_subject_name(bigint) from authenticated;

-- =====================================================================
-- 2026-12-04: التصحيح الآلي للاختبارات الورقية بكاميرا الجوال (OMR)
--   الاختبار المحفوظ «مجمّد»: نماذجه وترتيب أسئلته وبدائله ومفتاحه لقطة ثابتة لحظة الحفظ،
--   فلا تتغير الدرجات إن عُدّل مفتاح السؤال في البنك لاحقًا.
--   الربط بمعرّف السؤال الأصلي (questions.id) لا برقمه في النموذج؛ وتحليل الأسئلة يجمع النماذج كلها على السؤال الأصلي وبديله الأصلي.
--   الدرجة تُحسب هنا في قاعدة البيانات من المفتاح المجمّد (الجهاز يرسل القراءة فقط).
--   لا اعتماد لورقة مجهولة الطالب أو النموذج، ولا ورقة ملتبسة: تُحال للمراجعة البشرية.
--   لا درجتان للطالب في الاختبار نفسه (قيد فريد)، ولا تُحتسب القراءة نفسها مرتين (معرّف المسح من الجهاز).
--   الصلاحيات: المعلم (viewer) لاختباراته وطلابه المسندين فقط، ومالك المشروع (admin) للكل.
--   إضافات فقط: لا يُعدَّل ولا يُحذف شيء من الجداول أو الدوال القائمة.
-- =====================================================================

create table if not exists public.omr_exams (
  id bigint generated by default as identity primary key,
  course_id bigint not null references public.courses(id) on delete cascade,
  title text not null check (length(trim(title)) between 2 and 160),
  template text not null default 'ITQ-OMR-A4-v1',
  n_items int not null check (n_items between 1 and 100),
  mcq_mark numeric not null default 1 check (mcq_mark > 0 and mcq_mark <= 100),
  essay_max numeric not null default 0 check (essay_max >= 0 and essay_max <= 1000),
  sections text[],
  header jsonb not null default '{}',
  seed bigint,
  status text not null default 'open' check (status in ('open', 'closed')),
  created_by uuid references public.profiles(user_id) on delete set null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists idx_omr_exams_course on public.omr_exams(course_id, created_by);

create table if not exists public.omr_exam_models (
  exam_id bigint not null references public.omr_exams(id) on delete cascade,
  model_index smallint not null check (model_index between 1 and 4),
  label text not null,
  primary key (exam_id, model_index)
);

-- بند النموذج: الموضع المطبوع ← السؤال الأصلي، وترتيب بدائله (option_order[k] = رقم البديل الأصلي من 0 المطبوع في الموضع k)،
-- ولقطة المفتاح: البديل الصحيح الأصلي وموضعه المطبوع (من 1).
create table if not exists public.omr_model_items (
  exam_id bigint not null,
  model_index smallint not null,
  position smallint not null check (position between 1 and 100),
  question_id bigint not null references public.questions(id) on delete restrict,
  option_order smallint[] not null,
  n_options smallint not null check (n_options between 2 and 5),
  correct_original smallint not null,
  correct_position smallint not null,
  primary key (exam_id, model_index, position),
  unique (exam_id, model_index, question_id),
  foreign key (exam_id, model_index) references public.omr_exam_models(exam_id, model_index) on delete cascade
);
create index if not exists idx_omr_items_q on public.omr_model_items(question_id);

-- الورقة الشخصية: رمز عشوائي (في QR) يُحلّ هنا إلى الطالب والنموذج؛ لا بيانات شخصية في الرمز
create table if not exists public.omr_sheets (
  id bigint generated by default as identity primary key,
  exam_id bigint not null references public.omr_exams(id) on delete cascade,
  student_id uuid not null references public.profiles(user_id) on delete cascade,
  model_index smallint not null,
  token text not null unique,
  status text not null default 'issued' check (status in ('issued', 'void')),
  created_by uuid,
  created_at timestamptz not null default now(),
  foreign key (exam_id, model_index) references public.omr_exam_models(exam_id, model_index) on delete cascade
);
create unique index if not exists omr_sheets_one_active on public.omr_sheets(exam_id, student_id) where status = 'issued';

-- الدرجة الرسمية: واحدة معتمدة لكل طالب في الاختبار
create table if not exists public.omr_results (
  id bigint generated by default as identity primary key,
  exam_id bigint not null references public.omr_exams(id) on delete cascade,
  student_id uuid not null references public.profiles(user_id) on delete cascade,
  model_index smallint not null,
  scan_id uuid,
  answers smallint[] not null,            -- الموضع المطبوع المختار لكل بند (0 = فارغ)
  n_correct int not null,
  score numeric not null,
  max_score numeric not null,
  essay_score numeric,
  method text not null check (method in ('auto', 'manual')),
  status text not null default 'final' check (status in ('final', 'void')),
  created_by uuid,
  created_at timestamptz not null default now(),
  voided_by uuid, voided_at timestamptz, void_reason text
);
create unique index if not exists omr_results_one_final on public.omr_results(exam_id, student_id) where status = 'final';

create table if not exists public.omr_result_items (
  result_id bigint not null references public.omr_results(id) on delete cascade,
  position smallint not null,
  question_id bigint not null references public.questions(id) on delete restrict,
  chosen_original smallint,              -- البديل الأصلي المختار (null = فارغ)
  correct boolean not null,
  primary key (result_id, position)
);
create index if not exists idx_omr_result_items_q on public.omr_result_items(question_id);

-- كل مسح: معرّفه من الجهاز (فإعادة الإرسال بعد انقطاع الإنترنت لا تكرر شيئًا)
--   answers: لكل بند 0 فارغ، 1..5 الموضع المظلل، -1 تظليل مزدوج، -2 قراءة ملتبسة
create table if not exists public.omr_scans (
  id uuid primary key,
  exam_id bigint not null references public.omr_exams(id) on delete cascade,
  sheet_id bigint references public.omr_sheets(id) on delete set null,
  student_id uuid references public.profiles(user_id) on delete set null,
  model_index smallint,
  code text,
  answers smallint[],
  reading jsonb not null default '{}',
  status text not null check (status in ('auto_accepted', 'needs_review', 'approved', 'rejected', 'duplicate')),
  reasons text[] not null default '{}',
  crop text,                              -- صورة منطقة الإجابات (للمراجعة فقط، تُحذف عند البت فيها)
  result_id bigint references public.omr_results(id) on delete set null,
  scanned_by uuid,
  scanned_at timestamptz,
  received_at timestamptz not null default now(),
  resolved_by uuid, resolved_at timestamptz, resolve_note text
);
create index if not exists idx_omr_scans_exam on public.omr_scans(exam_id, status);

alter table public.omr_exams enable row level security;
alter table public.omr_exam_models enable row level security;
alter table public.omr_model_items enable row level security;
alter table public.omr_sheets enable row level security;
alter table public.omr_results enable row level security;
alter table public.omr_result_items enable row level security;
alter table public.omr_scans enable row level security;
-- لا قراءة ولا كتابة مباشرة: كل شيء عبر الدوال المحمية أدناه
revoke all on public.omr_exams, public.omr_exam_models, public.omr_model_items,
  public.omr_sheets, public.omr_results, public.omr_result_items, public.omr_scans from anon, authenticated;

-- ---------- دوال مساعدة ----------
-- رقم الطالب في الورقة الموحدة = أرقام اسم المستخدم (st + 5 أرقام، مثل st12345 ← 12345).
-- من لا يطابق اسمه هذا النمط لا رقم له في الورقة الموحدة (تُستعمل له الورقة الشخصية).
create or replace function public._omr_code_of(p_username text) returns text
language sql immutable set search_path = public, pg_temp as $$
  select case when lower(p_username) ~ '^st[1-9][0-9]{4}$' then substr(lower(p_username), 3) end
$$;

-- الطالب صاحب الرقم المقروء (طالب فعلي فقط، لا معلم ولا مدير)
create or replace function public._omr_student_by_code(p_code text) returns uuid
language sql stable security definer set search_path = public, pg_temp as $$
  select p.user_id from auth.users u join profiles p on p.user_id = u.id
  where p.role = 'student' and lower(split_part(u.email, '@', 1)) = 'st' || p_code
  limit 1
$$;

-- الاختبار مع التحقق من الصلاحية: المعلم لاختباراته فقط في مقرراته، والمالك للكل
create or replace function public._omr_exam(p_id bigint) returns public.omr_exams
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare e public.omr_exams;
begin
  perform public._require_comm_staff();
  select * into e from omr_exams where id = p_id;
  if not found then raise exception 'الاختبار غير موجود' using errcode = 'P0002'; end if;
  perform public._require_course(e.course_id);
  if public.my_role() <> 'admin' and e.created_by is distinct from auth.uid() then
    raise exception 'هذا الاختبار لمعلم آخر' using errcode = '42501';
  end if;
  return e;
end $$;

-- طلاب الاختبار: طلاب المعلم المسندون المسجلون في مقرر الاختبار (وفي شعبه إن حُددت)
create or replace function public._omr_in_roster(e public.omr_exams, p_student uuid) returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select exists (select 1 from profiles p where p.user_id = p_student and p.role = 'student' and public._visible_student(p.user_id)
      and exists (select 1 from course_enrollments en where en.user_id = p.user_id and en.course_id = e.course_id)
      and (coalesce(cardinality(e.sections), 0) = 0 or p.section = any(e.sections)))
$$;

-- حساب الدرجة من المفتاح المجمّد. answers: الموضع المطبوع لكل بند (0 فارغ)
create or replace function public._omr_score(e public.omr_exams, p_model smallint, p_answers smallint[])
returns table (n_correct int, score numeric)
language sql stable security definer set search_path = public, pg_temp as $$
  select count(*) filter (where p_answers[i.position] = i.correct_position)::int,
         count(*) filter (where p_answers[i.position] = i.correct_position) * e.mcq_mark
  from omr_model_items i where i.exam_id = e.id and i.model_index = p_model
$$;

-- إنشاء الدرجة الرسمية وبنودها (تحليل الأسئلة بالسؤال الأصلي والبديل الأصلي)
create or replace function public._omr_make_result(e public.omr_exams, p_student uuid, p_model smallint, p_answers smallint[], p_scan uuid, p_method text)
returns public.omr_results
language plpgsql security definer set search_path = public, pg_temp as $$
declare r public.omr_results; s record;
begin
  select * into s from public._omr_score(e, p_model, p_answers);
  insert into omr_results (exam_id, student_id, model_index, scan_id, answers, n_correct, score, max_score, method, created_by)
  values (e.id, p_student, p_model, p_scan, p_answers, s.n_correct, s.score, e.n_items * e.mcq_mark, p_method, auth.uid())
  returning * into r;
  insert into omr_result_items (result_id, position, question_id, chosen_original, correct)
  select r.id, i.position, i.question_id,
    case when p_answers[i.position] between 1 and i.n_options then i.option_order[p_answers[i.position]] end,
    p_answers[i.position] = i.correct_position
  from omr_model_items i where i.exam_id = e.id and i.model_index = p_model;
  return r;
end $$;

-- ---------- حفظ الاختبار (تجميده) ----------
-- p = {title, mcqMark, essayMax, sections:[text], header:{}, seed, models:[{label, items:[{q: questionId, order:[رقم البديل الأصلي لكل موضع]}]}]}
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

-- ---------- القراءة ----------
create or replace function public.omr_list_exams(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course());
begin
  perform public._require_comm_staff();
  perform public._require_course(v_course);
  return (select coalesce(jsonb_agg(jsonb_build_object('id', e.id, 'title', e.title, 'items', e.n_items, 'status', e.status,
      'createdAt', e.created_at, 'author', (select display_name from profiles where user_id = e.created_by),
      'models', (select count(*) from omr_exam_models m where m.exam_id = e.id),
      'sheets', (select count(*) from omr_sheets s where s.exam_id = e.id and s.status = 'issued'),
      'results', (select count(*) from omr_results r where r.exam_id = e.id and r.status = 'final'),
      'review', (select count(*) from omr_scans s where s.exam_id = e.id and s.status = 'needs_review'))
      order by e.created_at desc), '[]')
    from omr_exams e where e.course_id = v_course and (public.my_role() = 'admin' or e.created_by = auth.uid()));
end $$;

create or replace function public._omr_models_json(e public.omr_exams) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(jsonb_agg(jsonb_build_object('index', m.model_index, 'label', m.label,
      'items', (select jsonb_agg(jsonb_build_object('position', i.position, 'q', i.question_id, 'order', to_jsonb(i.option_order),
          'n', i.n_options, 'correct', i.correct_position) order by i.position)
        from omr_model_items i where i.exam_id = e.id and i.model_index = m.model_index))
      order by m.model_index), '[]')
  from omr_exam_models m where m.exam_id = e.id
$$;

create or replace function public._omr_roster_json(e public.omr_exams) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', p.user_id, 'name', coalesce(nullif(trim(p.display_name), ''), split_part(u.email, '@', 1)),
      'username', split_part(u.email, '@', 1), 'section', p.section, 'code', public._omr_code_of(split_part(u.email, '@', 1)),
      'sheet', (select jsonb_build_object('id', s.id, 'token', s.token, 'model', s.model_index) from omr_sheets s
                where s.exam_id = e.id and s.student_id = p.user_id and s.status = 'issued'),
      'result', (select jsonb_build_object('id', r.id, 'score', r.score, 'model', r.model_index) from omr_results r
                 where r.exam_id = e.id and r.student_id = p.user_id and r.status = 'final'))
      order by p.section nulls last, p.display_name), '[]')
  from profiles p join auth.users u on u.id = p.user_id
  where public._omr_in_roster(e, p.user_id)
$$;

create or replace function public.omr_get_exam(p_id bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_id);
begin
  return jsonb_build_object('id', e.id, 'courseId', e.course_id, 'title', e.title, 'template', e.template, 'items', e.n_items,
    'mcqMark', e.mcq_mark, 'essayMax', e.essay_max, 'sections', to_jsonb(coalesce(e.sections, '{}')), 'header', e.header,
    'status', e.status, 'createdAt', e.created_at,
    'models', public._omr_models_json(e),
    'roster', public._omr_roster_json(e),
    'review', (select count(*) from omr_scans s where s.exam_id = e.id and s.status = 'needs_review'),
    'results', (select count(*) from omr_results r where r.exam_id = e.id and r.status = 'final'));
end $$;

-- ---------- أوراق الإجابة ----------
-- إصدار أوراق شخصية: p_model = 0 توزيع النماذج بالتناوب على القائمة بترتيبها، أو رقم نموذج ثابت.
-- يعطي الطالب الذي له ورقة سارية ورقته نفسها (لا يُصدر غيرها إلا بعد إلغائها).
create or replace function public.omr_issue_sheets(p_exam bigint, p_students uuid[], p_model int default 0) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam); v_m int; v_i int := 0; v_sid uuid; v_model int;
begin
  if e.status <> 'open' then raise exception 'الاختبار مغلق'; end if;
  select count(*) into v_m from omr_exam_models where exam_id = e.id;
  if p_model < 0 or p_model > v_m then raise exception 'النموذج غير موجود'; end if;
  if cardinality(coalesce(p_students, '{}')) > 300 then raise exception 'الحد الأقصى 300 طالب في المرة الواحدة'; end if;
  foreach v_sid in array coalesce(p_students, '{}') loop
    if not public._omr_in_roster(e, v_sid) then raise exception 'طالب خارج قائمة هذا الاختبار'; end if;
    if exists (select 1 from omr_sheets where exam_id = e.id and student_id = v_sid and status = 'issued') then continue; end if;
    v_model := case when p_model > 0 then p_model else (v_i % v_m) + 1 end;
    v_i := v_i + 1;
    insert into omr_sheets (exam_id, student_id, model_index, token, created_by)
    values (e.id, v_sid, v_model, translate(encode(_omr_random_bytes(9), 'base64'), '+/', 'Zx'), auth.uid());
  end loop;
  return public._omr_roster_json(e);
end $$;

-- إلغاء ورقة شخصية (مثل ورقة تالفة) قبل إصدار بديلتها؛ مسح الورقة الملغاة لا يُعتمد
create or replace function public.omr_void_sheet(p_sheet bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare s public.omr_sheets;
begin
  select * into s from omr_sheets where id = p_sheet;
  if not found then raise exception 'الورقة غير موجودة' using errcode = 'P0002'; end if;
  perform public._omr_exam(s.exam_id);
  update omr_sheets set status = 'void' where id = p_sheet;
  perform public._log('omr_sheet', p_sheet, 'void', null, null, null);
end $$;

-- ---------- المسح ----------
-- حزمة المسح: النماذج بمفاتيحها والطلاب بأرقامهم وأوراقهم (يحفظها الجهاز لمواصلة المسح عند انقطاع الإنترنت)
create or replace function public.omr_package(p_exam bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam);
begin
  return jsonb_build_object('id', e.id, 'title', e.title, 'template', e.template, 'items', e.n_items, 'mcqMark', e.mcq_mark, 'status', e.status,
    'models', public._omr_models_json(e), 'roster', public._omr_roster_json(e));
end $$;

-- p = {id: uuid, exam, sheet: token|null, code: text|null, model: int|null (من الرمز أو المظلل), modelMarked: int|null,
--      answers:[int], reasons:[text], reading:{}, crop: text|null, scannedAt}
create or replace function public.omr_submit_scan(p jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_id uuid := (p->>'id')::uuid; e public.omr_exams; s public.omr_scans; sh public.omr_sheets; r public.omr_results;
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
    return jsonb_build_object('id', s.id, 'status', s.status, 'reasons', to_jsonb(s.reasons), 'resultId', s.result_id, 'replayed', true,
      'student', s.student_id, 'model', s.model_index,
      'score', (select score from omr_results where id = s.result_id), 'max', e.n_items * e.mcq_mark);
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
    select * into r from omr_results where exam_id = e.id and student_id = v_student and status = 'final';
    if found then
      if cardinality(v_reasons) = 0 and r.model_index = v_model and r.answers = v_answers then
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
    end;
  end if;
  if v_status <> 'needs_review' or length(coalesce(v_crop, '')) > 400000 or coalesce(v_crop, '') !~ '^data:image/(jpeg|webp|png);base64,' then v_crop := null; end if;

  insert into omr_scans (id, exam_id, sheet_id, student_id, model_index, code, answers, reading, status, reasons, crop, result_id, scanned_by, scanned_at)
  values (v_id, e.id, sh.id, v_student, v_model, v_code, v_answers, coalesce(p->'reading', '{}'), v_status, v_reasons, v_crop,
          case when v_status = 'duplicate' then (select id from omr_results where exam_id = e.id and student_id = v_student and status = 'final') else r.id end,
          auth.uid(), coalesce(nullif(p->>'scannedAt', '')::timestamptz, now()));
  select coalesce(nullif(trim(display_name), ''), '') into v_name from profiles where user_id = v_student;
  if v_status = 'duplicate' then select * into r from omr_results where exam_id = e.id and student_id = v_student and status = 'final'; end if;
  return jsonb_build_object('id', v_id, 'status', v_status, 'reasons', to_jsonb(v_reasons), 'student', v_student, 'name', v_name,
    'model', v_model, 'resultId', r.id, 'score', r.score, 'nCorrect', r.n_correct, 'max', e.n_items * e.mcq_mark);
end $$;

-- ---------- المراجعة البشرية ----------
create or replace function public.omr_review_list(p_exam bigint) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam);
begin
  return (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'reasons', to_jsonb(s.reasons), 'answers', to_jsonb(s.answers),
      'student', s.student_id, 'name', (select display_name from profiles where user_id = s.student_id), 'code', s.code,
      'model', s.model_index, 'reading', s.reading, 'crop', s.crop, 'scannedAt', s.scanned_at,
      'existing', (select jsonb_build_object('id', r.id, 'score', r.score, 'answers', to_jsonb(r.answers), 'model', r.model_index)
                   from omr_results r where r.exam_id = e.id and r.student_id = s.student_id and r.status = 'final'))
      order by s.received_at), '[]')
    from omr_scans s where s.exam_id = e.id and s.status = 'needs_review');
end $$;

-- p_action: approve (p = {student, model, answers:[0..n], replace: bool, note}) أو reject (p = {note})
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
  if exists (select 1 from omr_model_items i where i.exam_id = e.id and i.model_index = v_model and (v_answers[i.position] < 0 or v_answers[i.position] > i.n_options)) then
    raise exception 'حدد إجابة واحدة أو «فارغ» لكل سؤال قبل الاعتماد';
  end if;
  select * into old from omr_results where exam_id = e.id and student_id = v_student and status = 'final' for update;
  if found then
    if not coalesce((p->>'replace')::boolean, false) then raise exception 'للطالب درجة معتمدة في هذا الاختبار؛ اختر استبدالها صراحةً'; end if;
    update omr_results set status = 'void', voided_by = auth.uid(), voided_at = now(), void_reason = coalesce(v_note, 'استُبدلت بعد المراجعة') where id = old.id;
  end if;
  r := public._omr_make_result(e, v_student, v_model, v_answers, p_scan, 'manual');
  update omr_scans set status = 'approved', student_id = v_student, model_index = v_model, result_id = r.id, crop = null,
    resolved_by = auth.uid(), resolved_at = now(), resolve_note = v_note where id = p_scan;
  perform public._log('omr_result', r.id, 'approve', case when old.id is not null then jsonb_build_object('replaced', old.id, 'score', old.score) end,
    jsonb_build_object('scan', p_scan, 'student', v_student, 'model', v_model, 'score', r.score, 'readAnswers', to_jsonb(s.answers), 'answers', to_jsonb(v_answers)), v_note);
  return jsonb_build_object('status', 'approved', 'resultId', r.id, 'score', r.score, 'max', r.max_score);
end $$;

-- ---------- النتائج ----------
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
        'method', r.method, 'createdAt', r.created_at,
        'items', (select jsonb_agg(jsonb_build_array(ri.question_id, ri.chosen_original, ri.correct) order by ri.position) from omr_result_items ri where ri.result_id = r.id))
        order by p.section nulls last, p.display_name), '[]')
      from omr_results r join profiles p on p.user_id = r.student_id join auth.users u on u.id = r.student_id
      where r.exam_id = e.id and r.status = 'final' and public._visible_student(r.student_id)),
    'missing', (select coalesce(jsonb_agg(x->>'name'), '[]') from jsonb_array_elements(public._omr_roster_json(e)) x where x->'result' = 'null'::jsonb));
end $$;

-- إلغاء درجة معتمدة (لإعادة المسح مثلًا) مع ذكر السبب
create or replace function public.omr_void_result(p_result bigint, p_reason text) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare r public.omr_results;
begin
  select * into r from omr_results where id = p_result;
  if not found then raise exception 'الدرجة غير موجودة' using errcode = 'P0002'; end if;
  perform public._omr_exam(r.exam_id);
  if length(trim(coalesce(p_reason, ''))) < 3 then raise exception 'اكتب سبب الإلغاء'; end if;
  if r.status <> 'final' then raise exception 'الدرجة ملغاة من قبل'; end if;
  update omr_results set status = 'void', voided_by = auth.uid(), voided_at = now(), void_reason = trim(p_reason) where id = p_result;
  perform public._log('omr_result', p_result, 'void', jsonb_build_object('score', r.score, 'student', r.student_id), null, trim(p_reason));
end $$;

-- درجة الأسئلة المقالية (تُدخل يدويًا)
create or replace function public.omr_set_essay(p_result bigint, p_score numeric) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare r public.omr_results; e public.omr_exams;
begin
  select * into r from omr_results where id = p_result and status = 'final';
  if not found then raise exception 'الدرجة غير موجودة' using errcode = 'P0002'; end if;
  e := public._omr_exam(r.exam_id);
  if p_score is not null and (p_score < 0 or p_score > e.essay_max) then raise exception 'درجة المقالي من 0 إلى %', e.essay_max; end if;
  update omr_results set essay_score = p_score where id = p_result;
  perform public._log('omr_result', p_result, 'essay', jsonb_build_object('essay', r.essay_score), jsonb_build_object('essay', p_score), null);
end $$;

create or replace function public.omr_set_status(p_exam bigint, p_status text) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam);
begin
  if p_status not in ('open', 'closed') then raise exception 'حالة غير صالحة'; end if;
  update omr_exams set status = p_status, updated_at = now() where id = e.id;
end $$;

-- حذف اختبار لم تُرصد فيه أي درجة (وإلا يُغلق بدل الحذف)
create or replace function public.omr_delete_exam(p_exam bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam);
begin
  if exists (select 1 from omr_results where exam_id = e.id) then raise exception 'في الاختبار درجات مرصودة؛ أغلقه بدل حذفه'; end if;
  delete from omr_exams where id = e.id;
  perform public._log('omr_exam', e.id, 'delete', jsonb_build_object('title', e.title), null, null);
end $$;

-- بايتات عشوائية للرمز السري للورقة (gen_random_uuid مدمجة في PostgreSQL 13+ ولا تحتاج امتدادًا)
create or replace function public._omr_random_bytes(n int) returns bytea
language plpgsql volatile set search_path = public, pg_temp as $$
declare b bytea := '';
begin
  while length(b) < n loop b := b || decode(replace(gen_random_uuid()::text, '-', ''), 'hex'); end loop;
  return substring(b from 1 for n);
end $$;

revoke execute on function public._omr_student_by_code(text), public._omr_exam(bigint), public._omr_in_roster(public.omr_exams, uuid),
  public._omr_score(public.omr_exams, smallint, smallint[]), public._omr_make_result(public.omr_exams, uuid, smallint, smallint[], uuid, text),
  public._omr_models_json(public.omr_exams), public._omr_roster_json(public.omr_exams), public._omr_random_bytes(int) from public, anon, authenticated;
revoke execute on function public.omr_save_exam(jsonb, bigint), public.omr_list_exams(bigint), public.omr_get_exam(bigint),
  public.omr_issue_sheets(bigint, uuid[], int), public.omr_void_sheet(bigint), public.omr_package(bigint),
  public.omr_submit_scan(jsonb), public.omr_review_list(bigint), public.omr_resolve_scan(uuid, text, jsonb), public.omr_results(bigint),
  public.omr_void_result(bigint, text), public.omr_set_essay(bigint, numeric), public.omr_set_status(bigint, text), public.omr_delete_exam(bigint) from public, anon;
grant execute on function public.omr_save_exam(jsonb, bigint), public.omr_list_exams(bigint), public.omr_get_exam(bigint),
  public.omr_issue_sheets(bigint, uuid[], int), public.omr_void_sheet(bigint), public.omr_package(bigint),
  public.omr_submit_scan(jsonb), public.omr_review_list(bigint), public.omr_resolve_scan(uuid, text, jsonb), public.omr_results(bigint),
  public.omr_void_result(bigint, text), public.omr_set_essay(bigint, numeric), public.omr_set_status(bigint, text), public.omr_delete_exam(bigint) to authenticated;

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

-- OMR تحديث 2026-12-07 (يُطبَّق بعد omr-2026-12-06.sql). لا تغيير في الجداول.
-- الاختبار المغلق يبقى محفوظًا دائمًا (لا شيء يحذفه تلقائيًا)، والحذف قرار صريح من المعلم:
--  • اختبار بلا درجات: يُحذف مباشرة كما كان.
--  • اختبار فيه درجات: يجب إغلاقه أولًا، ثم تأكيد الحذف بكتابة كلمة «حذف».
-- الحذف نهائي: يزيل الاختبار ونماذجه وأوراقه ومسوحه ودرجاته ونسخة ورقة الأسئلة (on delete cascade)،
-- ويبقى في سجل التعديلات أثر بعنوان الاختبار وعدد ما حُذف.

drop function if exists public.omr_delete_exam(bigint);
create or replace function public.omr_delete_exam(p_exam bigint, p_confirm text default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam); v_results int; v_sheets int; v_scans int;
begin
  select count(*) into v_results from omr_results where exam_id = e.id;
  select count(*) into v_sheets from omr_sheets where exam_id = e.id;
  select count(*) into v_scans from omr_scans where exam_id = e.id;
  if v_results > 0 then
    if e.status <> 'closed' then raise exception 'في الاختبار درجات مرصودة؛ أغلقه أولًا ثم احذفه'; end if;
    if trim(coalesce(p_confirm, '')) <> 'حذف' then raise exception 'اكتب كلمة «حذف» لتأكيد الحذف النهائي'; end if;
  end if;
  delete from omr_exams where id = e.id;
  perform public._log('omr_exam', e.id, 'delete',
    jsonb_build_object('title', e.title, 'status', e.status, 'results', v_results, 'sheets', v_sheets, 'scans', v_scans), null, null);
end $$;

revoke all on function public.omr_delete_exam(bigint, text) from public, anon;
grant execute on function public.omr_delete_exam(bigint, text) to authenticated;

-- رئيسية المعلم، المرحلة 2 (2026-12-05). دالة قراءة فقط؛ لا تغيير في الجداول ولا في البيانات.
-- staff_home_summary: كل أرقام «بانتظارك» و«طلابي» في استدعاء واحد بدل خمسة، وأرقام صغيرة بدل القوائم الكاملة.
-- الصلاحيات نفسها في الدوال الأصلية:
--   • طلبات المساعدة وأوراق المسح: للمعلم والمالك (_require_comm_staff)؛ المعلم لرسائله واختباراته فقط.
--   • الدرجات بانتظار الرصد: للمعلم والمالك والمراجع (_require_grade_staff)؛ المعلم لطلابه المسندين فقط (_visible_student).
--   • الطلاب وجودة التدريب: تُستدعى teacher_progress و teacher_training_quality نفساهما، فلا تختلف قواعدهما.
-- كل جزء مستقل: إن رُفض أو تعذّر يُحذف مفتاحه من النتيجة، ولا تفشل الدالة كلها.
create or replace function public.staff_home_summary(p_course bigint default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_course bigint := coalesce(p_course, public._default_course()); v_role text; v_out jsonb := '{}'; v_p jsonb; v_q jsonb;
begin
  perform public._require_member();
  perform public._require_course(v_course);
  v_role := public.my_role();
  if v_role not in ('admin', 'viewer', 'reviewer') then raise exception 'للمعلم ومالك المشروع' using errcode = '42501'; end if;

  -- طلبات المساعدة في رسائل ومهام آخر 14 يومًا (غير الملغاة)
  if v_role in ('admin', 'viewer') then
    v_out := v_out || jsonb_build_object('help', (select count(*) from comms c join comm_recipients cr on cr.comm_id = c.id
      where (v_role = 'admin' or c.sender_id = auth.uid()) and c.status <> 'cancelled' and c.created_at >= now() - interval '14 days' and cr.reply_code = 2));
    -- أوراق المسح التي تحتاج مراجعة في الاختبارات المفتوحة لهذا المقرر
    v_out := v_out || (select jsonb_build_object('omr', jsonb_build_object('review', coalesce(sum(t.n), 0), 'exams', count(*),
        'examId', case when count(*) = 1 then min(t.id) end, 'title', case when count(*) = 1 then min(t.title) end))
      from (select e.id, e.title, count(*) n from omr_exams e join omr_scans s on s.exam_id = e.id and s.status = 'needs_review'
            where e.course_id = v_course and e.status = 'open' and (v_role = 'admin' or e.created_by = auth.uid()) group by e.id, e.title) t);
  end if;

  -- الدرجات المستبدلة بانتظار الرصد
  v_out := v_out || (select jsonb_build_object('grades', jsonb_build_object('pending', coalesce(sum(g.grades), 0), 'students', count(distinct g.user_id)))
    from grade_redemptions g where g.course_id = v_course and g.status = 'pending' and public._visible_student(g.user_id));

  -- الطلاب: من teacher_progress نفسها (المسندون، ومن تدرّب هذا الأسبوع، ومن بدأ، وأضعف 3 أهداف)
  begin
    v_p := public.teacher_progress(null, v_course);
    v_out := v_out || jsonb_build_object('students', jsonb_build_object(
        'n', jsonb_array_length(v_p->'students'),
        'active7', (select count(*) from jsonb_array_elements(v_p->'students') s where (s->>'lastActive')::timestamptz >= now() - interval '7 days'),
        'started', (select count(*) from jsonb_array_elements(v_p->'students') s where (s->>'answered')::int > 0)),
      'weak', (select coalesce(jsonb_agg(jsonb_build_object('code', w->>'code', 'text', w->>'text', 'pct', (w->>'pct')::int) order by o), '[]')
        from jsonb_array_elements(v_p->'weakObjectives') with ordinality x(w, o) where o <= 3));
  exception when others then null;
  end;

  -- طلاب «يحتاجون متابعة» من teacher_training_quality نفسها
  begin
    v_q := public.teacher_training_quality(v_course);
    v_out := v_out || jsonb_build_object('watch', (select count(*) from jsonb_array_elements(v_q) q where q->>'quality' = 'watch'));
  exception when others then null;
  end;

  return v_out;
end $$;

revoke all on function public.staff_home_summary(bigint) from public, anon;
grant execute on function public.staff_home_summary(bigint) to authenticated;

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

-- =====================================================================
-- 2026-12-13: حُذف برنامج «نسمو» (المقرر 6) ومحتواه بطلب المالك؛ نوع المقرر nasmo لم يعد مقبولًا (courses_kind_check)
-- =====================================================================

-- =====================================================================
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

-- =====================================================================
-- 2026-12-12: «التأسيس» داخل قسم الاستعداد للتحصيلي، وقياس الإتقان لكل مفهوم
-- إضافة فقط: لا يُعدَّل أي جدول أو سؤال قائم. آمن للتكرار (if not exists / create or replace).
-- المحتوى (المفاهيم، وربط الأسئلة، والدروس) يأتي من data/tahsili عبر scripts/build-foundation-seed.js.
-- الدرس لا يراه الطالب حتى يعتمده المراجع من المنصة (status = 'approved').
-- الإتقان لا يُخزن: يُحسب عند الطلب من إجابات الطالب، فلا يختلف عنها أبدًا.
-- =====================================================================

create table if not exists public.foundation_concepts (
  id text primary key check (id ~ '^[a-z0-9]+(\.[a-z0-9-]+)+$'),
  subject smallint not null check (subject between 1 and 4),
  title text not null check (length(trim(title)) between 2 and 160),
  summary text check (length(summary) <= 600),
  scope text not null check (scope in ('core', 'stub')),
  books text[] not null default '{}',
  tahsili text[] not null default '{}',          -- «الوحدة:الموضوع» في قسم التحصيلي
  sort int not null default 0,
  updated_at timestamptz not null default now()
);
create table if not exists public.foundation_prereqs (
  concept_id text not null references public.foundation_concepts(id) on delete cascade,
  prereq_id text not null references public.foundation_concepts(id) on delete cascade,
  primary key (concept_id, prereq_id),
  check (concept_id <> prereq_id)
);
create table if not exists public.question_concepts (
  question_id bigint not null references public.questions(id) on delete cascade,
  concept_id text not null references public.foundation_concepts(id) on delete cascade,
  is_primary boolean not null default false,
  primary key (question_id, concept_id)
);
create index if not exists idx_qc_concept on public.question_concepts(concept_id);
create table if not exists public.foundation_lessons (
  concept_id text primary key references public.foundation_concepts(id) on delete cascade,
  content jsonb not null,
  status text not null default 'draft' check (status in ('draft', 'approved')),
  version int not null default 1,
  updated_at timestamptz not null default now(),
  approved_at timestamptz,
  approved_by uuid references public.profiles(user_id) on delete set null
);
create table if not exists public.foundation_progress (
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  concept_id text not null references public.foundation_concepts(id) on delete cascade,
  stage smallint not null default 0 check (stage between 0 and 7),
  started_at timestamptz not null default now(),
  completed_at timestamptz,
  updated_at timestamptz not null default now(),
  primary key (user_id, concept_id)
);
-- إجابات الطالب داخل الدرس: أسئلة الدرس المكتوبة (item) أو أسئلة البنك في مرحلة «انطلق إلى التحصيلي» (question_id)
create table if not exists public.foundation_answers (
  id bigint generated by default as identity primary key,
  user_id uuid not null references public.profiles(user_id) on delete cascade,
  concept_id text not null references public.foundation_concepts(id) on delete cascade,
  item text check (item ~ '^[a-z0-9-]{1,40}$'),
  question_id bigint references public.questions(id) on delete cascade,
  choice int not null,
  correct boolean not null,
  grp text not null check (grp in ('basic', 'apply', 'higher')),
  counts boolean not null default true,          -- سؤال «اكتشف ما تعرفه» تشخيصي لا يدخل في الإتقان
  answered_at timestamptz not null default now(),
  check ((item is null) <> (question_id is null))
);
create index if not exists idx_fa_user on public.foundation_answers(user_id, concept_id, answered_at desc);
create index if not exists idx_fa_day on public.foundation_answers(user_id, answered_at);

alter table public.foundation_concepts enable row level security;
alter table public.foundation_prereqs enable row level security;
alter table public.question_concepts enable row level security;
alter table public.foundation_lessons enable row level security;
alter table public.foundation_progress enable row level security;
alter table public.foundation_answers enable row level security;
-- لا قراءة ولا كتابة مباشرة لأي دور: كل شيء عبر الدوال المحمية أدناه
revoke all on public.foundation_concepts, public.foundation_prereqs, public.question_concepts, public.foundation_lessons,
  public.foundation_progress, public.foundation_answers from anon, authenticated;

-- ---------- صلاحيات ----------
-- الطالب المسجل في قسم التحصيلي (المقرر 5)، أو عضو الفريق للمعاينة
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
  if public.is_member() then return 'staff'; end if;
  raise exception 'لا تملك صلاحية' using errcode = '42501';
end $$;

-- ---------- الإتقان ----------
-- كل إجابات الطالب المرتبطة بمفاهيم: من جلسات التدريب (عبر ربط السؤال بالمفهوم) ومن داخل الدروس
create or replace function public._foundation_events(p_user uuid)
returns table (concept_id text, correct boolean, grp text, skey text, at timestamptz)
language sql stable security definer set search_path = public, pg_temp as $$
  select qc.concept_id, a.correct, public._level_group(q.thinking_level), 'p' || s.id, a.answered_at
    from practice_answers a join practice_sessions s on s.id = a.session_id
    join questions q on q.id = a.question_id join question_concepts qc on qc.question_id = a.question_id
   where s.user_id = p_user
  union all
  select f.concept_id, f.correct, f.grp, 'f' || f.concept_id || ((f.answered_at at time zone 'Asia/Riyadh')::date)::text, f.answered_at
    from foundation_answers f where f.user_id = p_user and f.counts
$$;

-- حالة كل مفهوم (المعيار في docs/tahsili-foundation-plan.md):
--   new       لا إجابات.
--   mastered  آخر 5 إجابات: 4 صحيحة أو أكثر، من جلستين مختلفتين على الأقل، وبمستويي تفكير مختلفين على الأقل.
--   review    كان أداؤه جيدًا ثم أخطأ في آخر إجابتين، أو متقن مضى على آخر إجابة له 21 يومًا.
--   learning  غير ذلك.
create or replace function public._foundation_mastery(p_user uuid, p_subject smallint)
returns table (concept_id text, state text, n int, n5 int, c5 int, last_at timestamptz)
language sql stable security definer set search_path = public, pg_temp as $$
  with ev as (select e.* from public._foundation_events(p_user) e join foundation_concepts c on c.id = e.concept_id where c.subject = p_subject),
  r as (select ev.*, row_number() over (partition by ev.concept_id order by ev.at desc) rn from ev),
  a as (select r.concept_id, count(*)::int n,
          (count(*) filter (where rn <= 5))::int n5, (count(*) filter (where rn <= 5 and r.correct))::int c5,
          count(distinct skey) filter (where rn <= 5) s5, count(distinct r.grp) filter (where rn <= 5) g5,
          coalesce(bool_and(not r.correct) filter (where rn <= 2), false) last2wrong,
          count(*) filter (where rn > 2 and r.correct) cbefore, max(r.at) last_at
        from r group by r.concept_id)
  select c.id, case
      when a.n is null then 'new'
      when a.n5 = 5 and a.c5 >= 4 and a.s5 >= 2 and a.g5 >= 2 then case when a.last_at < now() - interval '21 days' then 'review' else 'mastered' end
      when a.n >= 4 and a.n5 >= 2 and a.last2wrong and a.cbefore >= 3 then 'review'
      else 'learning' end,
    coalesce(a.n, 0), coalesce(a.n5, 0), coalesce(a.c5, 0), a.last_at
  from foundation_concepts c left join a on a.concept_id = c.id
  where c.subject = p_subject
$$;

-- ---------- خريطة التأسيس ----------
-- p_subject: المادة في قسم التحصيلي (2 = الكيمياء). للطالب: حالاته وتقدمه، ودروس معتمدة فقط. للفريق: معاينة كل الدروس.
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
      'preview', v_who = 'staff',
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

-- ---------- الدرس ----------
create or replace function public._foundation_strip(q jsonb) returns jsonb
language sql immutable as $$ select q - 'correct' - 'explanation' - 'why' $$;

create or replace function public.foundation_lesson(p_concept text) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_me uuid := case when v_who = 'student' then auth.uid() end;
  c foundation_concepts; l foundation_lessons; v_content jsonb; v_n int; v_ids bigint[];
begin
  select * into c from foundation_concepts where id = p_concept;
  if not found then raise exception 'المفهوم غير موجود'; end if;
  select * into l from foundation_lessons where concept_id = p_concept;
  if not found or (v_who = 'student' and l.status <> 'approved') then raise exception 'درس هذا المفهوم لم يُنشر بعد'; end if;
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
    'status', l.status, 'version', l.version, 'preview', v_who = 'staff', 'content', v_content,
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

-- إجابة سؤال داخل الدرس: سؤال الدرس (p_item) أو سؤال من التجميعات (p_question). تُحفظ للطالب فقط، وتُرجع التصحيح والتفسير.
create or replace function public.foundation_answer(p_concept text, p_item text, p_question bigint, p_choice int) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); l foundation_lessons; q jsonb; v_ok boolean; v_grp text; a question_answers; qq questions;
begin
  select * into l from foundation_lessons where concept_id = p_concept;
  if not found or (v_who = 'student' and l.status <> 'approved') then raise exception 'درس هذا المفهوم لم يُنشر بعد'; end if;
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

-- حفظ موضع الطالب في الدرس (يستأنف منه)، وتسجيل الإكمال عند بلوغ بطاقة الإتقان
create or replace function public.foundation_save(p_concept text, p_stage int) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who();
begin
  if v_who <> 'student' then return jsonb_build_object('saved', false); end if;
  if not exists (select 1 from foundation_lessons where concept_id = p_concept and status = 'approved') then raise exception 'درس هذا المفهوم لم يُنشر بعد'; end if;
  if p_stage is null or p_stage < 0 or p_stage > 7 then raise exception 'مرحلة غير صالحة'; end if;
  insert into foundation_progress (user_id, concept_id, stage, completed_at)
  values (auth.uid(), p_concept, p_stage, case when p_stage = 7 then now() end)
  on conflict (user_id, concept_id) do update set stage = excluded.stage, updated_at = now(),
    completed_at = coalesce(foundation_progress.completed_at, excluded.completed_at);
  return jsonb_build_object('saved', true);
end $$;

-- «تحدي سريع» أو «تدرّب على هذا المفهوم»: جلسة تدريب عادية من أسئلة المفهوم، فتعمل بواجهة التدريب نفسها وتُحتسب كأي جلسة
create or replace function public.foundation_practice(p_concept text, p_count int) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_who text := public._foundation_who(); v_ids bigint[]; v_sid bigint; v_count int := least(greatest(coalesce(p_count, 5), 3), 15);
begin
  if v_who <> 'student' then raise exception 'التدريب لحسابات الطلاب'; end if;
  perform pg_advisory_xact_lock(hashtext('practice:' || auth.uid()::text));
  if (select count(*) from practice_sessions where user_id = auth.uid() and created_at > now() - interval '1 day') >= 40 then
    raise exception 'وصلت إلى الحد اليومي للتدريب (40 جلسة)؛ عد غدًا';
  end if;
  with seen as (select a.question_id, max(a.answered_at) la from practice_answers a join practice_sessions s on s.id = a.session_id where s.user_id = auth.uid() group by 1)
  select coalesce(array_agg(id order by d, r), '{}') into v_ids from (
    select q.id, case q.difficulty when 'سهل' then 1 when 'متوسط' then 2 else 3 end d, random() r
      from question_concepts qc join questions q on q.id = qc.question_id
     where qc.concept_id = p_concept and q.type = 'mcq' and q.status = 'approved' and not q.excluded
     order by (q.id in (select question_id from seen)), coalesce((select la from seen where seen.question_id = q.id), '-infinity'::timestamptz), random()
     limit v_count) t;
  if cardinality(v_ids) = 0 then raise exception 'لا توجد أسئلة معتمدة لهذا المفهوم بعد'; end if;
  insert into practice_sessions (user_id, settings, question_ids, total)
  values (auth.uid(), jsonb_build_object('concept', p_concept, 'count', v_count), v_ids, cardinality(v_ids)) returning id into v_sid;
  return jsonb_build_object('id', v_sid, 'timeLimit', null, 'retry', false, 'concept', p_concept,
    'questions', (select jsonb_agg(public._student_q(q) order by array_position(v_ids, q.id)) from questions q where q.id = any(v_ids)));
end $$;

-- ---------- المراجعة والاعتماد ----------
create or replace function public.foundation_admin_list() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if not public.is_reviewer() then raise exception 'للمراجع ومالك المشروع' using errcode = '42501'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'subject', c.subject, 'title', c.title, 'scope', c.scope,
      'status', l.status, 'version', l.version, 'updatedAt', l.updated_at, 'approvedAt', l.approved_at,
      'questions', (select count(*) from question_concepts qc where qc.concept_id = c.id),
      'learners', (select count(distinct p.user_id) from foundation_progress p where p.concept_id = c.id))
    order by c.subject, c.sort, c.id), '[]')
    from foundation_concepts c left join foundation_lessons l on l.concept_id = c.id);
end $$;

create or replace function public.foundation_set_status(p_concept text, p_status text) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  if not public.is_reviewer() then raise exception 'للمراجع ومالك المشروع' using errcode = '42501'; end if;
  if p_status not in ('draft', 'approved') then raise exception 'حالة غير صالحة'; end if;
  update foundation_lessons set status = p_status,
    approved_at = case when p_status = 'approved' then now() end, approved_by = case when p_status = 'approved' then auth.uid() end
   where concept_id = p_concept;
  if not found then raise exception 'لا يوجد درس لهذا المفهوم'; end if;
  return jsonb_build_object('id', p_concept, 'status', p_status);
end $$;

revoke execute on function public._foundation_who(), public._foundation_events(uuid), public._foundation_mastery(uuid, smallint),
  public._foundation_strip(jsonb) from anon, public, authenticated;
revoke execute on function public.foundation_map(smallint), public.foundation_lesson(text), public.foundation_answer(text, text, bigint, int),
  public.foundation_save(text, int), public.foundation_practice(text, int), public.foundation_admin_list(), public.foundation_set_status(text, text) from anon, public;
grant execute on function public.foundation_map(smallint), public.foundation_lesson(text), public.foundation_answer(text, text, bigint, int),
  public.foundation_save(text, int), public.foundation_practice(text, int), public.foundation_admin_list(), public.foundation_set_status(text, text) to authenticated;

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

-- OMR تحديث 2026-12-23 (يُطبَّق بعد omr-2026-12-08.sql). لا تغيير في الجداول، وآمن للتكرار.
-- حذف جميع نتائج الاختبار لإعادة تصحيحه من الصفر:
--  • يحذف كل درجات الاختبار (المعتمدة والملغاة، ومعها درجات المقالي وبنود تحليل الأسئلة) وكل المسوح وصورها وما ينتظر المراجعة.
--  • يبقى الاختبار ونماذجه ومفتاحه وورقة أسئلته وأوراق الإجابة الصادرة برموزها، فتُمسح الأوراق المطبوعة نفسها من جديد.
--  • الصلاحية كبقية دوال الاختبار (المعلم لاختباره، والمالك للكل)، والاختبار مفتوح (المغلق درجاته محفوظة حتى يُعاد فتحه)،
--    والتأكيد بكتابة كلمة «حذف». ويبقى في سجل التعديلات عدد ما حُذف.

create or replace function public.omr_clear_results(p_exam bigint, p_confirm text default null) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare e public.omr_exams := public._omr_exam(p_exam); v_results int; v_essays int; v_void int; v_scans int; v_review int;
begin
  -- الأقفال بترتيب omr_resolve_scan نفسه (المسوح ثم الاختبار) لتجنب التعارض. وقفل الاختبار ينتظر المسوح الجاري رصدها
  -- ويوقف الجديدة (مفتاحها الأجنبي يقفل صف الاختبار) حتى ينتهي الحذف، فلا تنجو درجة نصفها محذوف.
  perform 1 from omr_scans where exam_id = e.id order by id for update;
  select * into e from omr_exams where id = e.id for update;
  if not found then raise exception 'الاختبار غير موجود' using errcode = 'P0002'; end if;
  if e.status <> 'open' then raise exception 'الاختبار مغلق؛ أعد فتحه لحذف نتائجه وإعادة تصحيحه'; end if;
  if trim(coalesce(p_confirm, '')) <> 'حذف' then raise exception 'اكتب كلمة «حذف» لتأكيد حذف جميع النتائج'; end if;
  select count(*) filter (where status = 'final'), count(*) filter (where status = 'final' and essay_score is not null), count(*) filter (where status = 'void')
    into v_results, v_essays, v_void from omr_results where exam_id = e.id;
  select count(*), count(*) filter (where status = 'needs_review') into v_scans, v_review from omr_scans where exam_id = e.id;
  delete from omr_scans where exam_id = e.id;
  delete from omr_results where exam_id = e.id; -- ومعها omr_result_items
  if v_results + v_void + v_scans > 0 then
    perform public._log('omr_exam', e.id, 'clear_results',
      jsonb_build_object('title', e.title, 'results', v_results, 'essays', v_essays, 'void', v_void, 'scans', v_scans, 'review', v_review), null, null);
  end if;
  return jsonb_build_object('results', v_results, 'essays', v_essays, 'void', v_void, 'scans', v_scans, 'review', v_review);
end $$;

revoke all on function public.omr_clear_results(bigint, text) from public, anon;
grant execute on function public.omr_clear_results(bigint, text) to authenticated;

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

-- ============================================================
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
