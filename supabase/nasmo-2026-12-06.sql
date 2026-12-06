-- برنامج «نسمو» (2026-12-06): نوع مقرر جديد nasmo، والمقرر 6، وأسئلته اختيار من متعدد بأربعة بدائل فقط.
-- آمن للتكرار. نفّذه مرة واحدة في SQL Editor قبل supabase/seed-nasmo/*.sql (أو أعد تنفيذ schema.sql كاملًا).
begin;
alter table public.courses drop constraint if exists courses_kind_check;
alter table public.courses add constraint courses_kind_check check (kind in ('course', 'tahsili', 'nasmo'));

create or replace function public._check_tahsili_options(p_objective bigint, p_type text, p jsonb) returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from objectives o join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
                 join courses c on c.id = ch.course_id where o.id = p_objective and c.kind in ('tahsili', 'nasmo')) then return; end if;
  -- التحصيلي وبرنامج «نسمو» اختيار من متعدد فقط: لا أسئلة مقالية فيهما
  if p_type <> 'mcq' then
    raise exception 'أسئلة هذا القسم اختيار من متعدد فقط (لا مقالي فيه)' using errcode = '22023';
  end if;
  if jsonb_typeof(p->'options') = 'array' and jsonb_array_length(p->'options') <> 4 then
    raise exception 'أسئلة هذا القسم بأربعة بدائل (أ ب ج د)' using errcode = '22023';
  end if;
end $$;

insert into public.courses (id, code, title, subject, grade, term, country, content_source, status, sort_order, kind) values
  (6, 'نسمو', 'نسمو · التدريب على المسابقات الدولية', 'الكيمياء', 'الثانوية', 'الأول', 'السعودية',
   'How to Get an A in Chemistry? Problems — Attila Villányi (مترجمة ومكيّفة)', 'preparing', 95, 'nasmo')
on conflict (id) do update set kind = 'nasmo';
commit;
