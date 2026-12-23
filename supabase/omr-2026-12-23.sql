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
