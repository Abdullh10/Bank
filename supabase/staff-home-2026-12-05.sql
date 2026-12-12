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
