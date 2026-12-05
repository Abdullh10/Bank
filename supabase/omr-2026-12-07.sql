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
