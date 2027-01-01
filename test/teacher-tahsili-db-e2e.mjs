// اختبار «إسناد مواد التحصيلي للمعلمين» (supabase/teacher-tahsili-subjects-2027-01-01.sql) على قاعدة PostgreSQL محلية
// فيها schema.sql وseed-tahsili وseed-foundation.sql. كل شيء داخل معاملة واحدة تُلغى في النهاية.
// الفكرة: معلم الفيزياء يُسأل بكل دالة وبالقراءة المباشرة عن مواد غيره فيُمنع أو لا يرى شيئًا، ويبقى غير المقيَّد والطالب والمالك كما كانوا.
// التشغيل: PGURL=postgres://postgres@localhost:54329/t1 PG_MODULE=<مسار وحدة pg> node test/teacher-tahsili-db-e2e.mjs
import { createRequire } from 'module';
import { randomUUID } from 'crypto';
const pg = createRequire(process.env.PG_MODULE + '/')('pg');
const c = new pg.Client({ connectionString: process.env.PGURL });
await c.connect();
let pass = 0, fail = 0;
const ok = (name, cond, info = '') => { cond ? pass++ : fail++; console.log(`${cond ? 'PASS' : 'FAIL'} ${name}${info !== '' ? ' — ' + info : ''}`); };
const as = async (uid, sql, args = []) => {
  await c.query('savepoint s');
  try {
    await c.query('set local role authenticated');
    await c.query(`select set_config('request.jwt.claim.sub', $1, true)`, [uid]);
    const r = await c.query(sql, args);
    await c.query('reset role'); await c.query('release savepoint s');
    return r.rows;
  } catch (e) { await c.query('rollback to savepoint s'); await c.query('reset role'); throw e; }
};
const one = async (uid, sql, args) => (await as(uid, `select to_jsonb(${sql}) r`, args))[0].r;
const no = async (uid, sql, re = /غير مسندة/, args = []) => { try { await as(uid, `select ${sql}`, args); return false; } catch (e) { if (!re.test(e.message)) console.log('   رسالة غير متوقعة:', e.message); return re.test(e.message); } };
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

try {
  await c.query('begin');
  const ADMIN = randomUUID(), PHYS = randomUUID(), FREE = randomUUID(), STU = randomUUID();
  await c.query(`insert into auth.users (id, email) select u, 'tts-' || left(u::text, 8) || '@chem21.local' from unnest($1::uuid[]) u`, [[ADMIN, PHYS, FREE, STU]]);
  await c.query(`update public.profiles set role = 'admin' where user_id = $1`, [ADMIN]);
  await c.query(`update public.profiles set role = 'viewer' where user_id = any($1)`, [[PHYS, FREE]]);
  await c.query(`update public.profiles set role = 'student', managed = true, staff = false, section = '3/1', display_name = 'طالب' where user_id = $1`, [STU]);
  const T = Number((await c.query(`update public.courses set status = 'ready' where kind = 'tahsili' returning id`)).rows[0].id);
  const other = Number((await c.query(`select min(id) id from public.courses where kind = 'course' and status = 'ready'`)).rows[0].id);
  await c.query(`insert into public.course_enrollments (user_id, course_id) values ($1, $2)`, [STU, T]);
  await c.query(`update public.foundation_lessons set status = 'approved'`);
  await c.query(`update public.questions set status = 'approved' where id in (select question_id from public.question_concepts)`);

  // ---------- الإسناد ----------
  const set = (id, t, cs = [T, other]) => one(ADMIN, 'public.admin_set_teacher($1, $2, $3, $4)', [id, cs, [STU], t]);
  ok('إسناد الفيزياء وحدها', same((await set(PHYS, [3])).tahsili, [3]));
  ok('المواد الأربع = بلا تقييد', same((await set(FREE, [1, 2, 3, 4])).tahsili, []));
  ok('بلا مادة واحدة: مرفوض', await no(ADMIN, 'public.admin_set_teacher($1, $2, $3, $4)', /مادة واحدة على الأقل/, [PHYS, [T], [STU], []]));
  ok('رقم مادة غير معروف: مرفوض', await no(ADMIN, 'public.admin_set_teacher($1, $2, $3, $4)', /غير معروفة/, [PHYS, [T], [STU], [7]]));
  ok('المعلم لا يسند لنفسه', await no(PHYS, 'public.admin_set_teacher($1, $2, $3, $4)', /./, [PHYS, [T], [STU], [1, 2, 3, 4]]));
  ok('لا قراءة ولا كتابة مباشرة للإسناد', await no(PHYS, '* from public.teacher_tahsili_subjects', /permission denied/));
  await as(ADMIN, 'select public.admin_set_teacher($1, $2, $3)', [PHYS, [T, other], [STU]]);
  ok('الواجهة القديمة (بلا مواد) لا تمحو التقييد', same((await one(ADMIN, 'public.admin_get_teacher($1)', [PHYS])).tahsili, [3]));
  ok('حساب المعلم يعرف مواده', same((await one(PHYS, 'public.get_me()')).tahsili, [3]) && (await one(FREE, 'public.get_me()')).tahsili === null && (await one(STU, 'public.get_me()')).tahsili === null);
  const staff = await one(ADMIN, 'public.admin_list_staff()');
  ok('قائمة الفريق تعرض المواد', same(staff.find(x => x.id === PHYS).tahsili, [3]) && same(staff.find(x => x.id === FREE).tahsili, []));
  ok('سُجل التغيير', (await c.query(`select 1 from public.revisions where entity = 'teacher_tahsili' and after_json->>'teacher' = $1`, [PHYS])).rowCount === 1);

  // ---------- عيّنة من كل مادة ----------
  const smp = {};
  for (const n of [1, 2, 3, 4]) {
    smp[n] = (await c.query(`select q.id q, o.code, o.id oid, l.id lesson, qc.concept_id concept, a.correct_index ci from public.question_concepts qc join public.questions q on q.id = qc.question_id
      join public.question_answers a on a.question_id = q.id join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id join public.chapters ch on ch.id = l.chapter_id
      join public.foundation_lessons fl on fl.concept_id = qc.concept_id
      where ch.course_id = $1 and ch.number = $2 and q.type = 'mcq' and not q.excluded limit 1`, [T, n])).rows[0];
  }
  // إجابات الطالب: 6 في الكيمياء (كلها خطأ) و4 في الفيزياء (كلها صحيحة)
  const ids = async (n, k) => (await c.query(`select q.id, q.objective_id o from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id join public.chapters ch on ch.id = l.chapter_id
    where ch.course_id = $1 and ch.number = $2 and q.type = 'mcq' and not q.excluded order by q.objective_id, q.id limit $3`, [T, n, k])).rows.map(r => r.id);
  const sid = (await c.query(`insert into public.practice_sessions (user_id, settings, question_ids, total, created_at) values ($1, '{}', $2, 10, now() - interval '1 hour') returning id`, [STU, [...await ids(2, 6), ...await ids(3, 4)]])).rows[0].id;
  await c.query(`update public.profiles set rank_since = null where user_id = $1`, [STU]);
  await c.query(`update public.rank_terms set started_at = now() - interval '1 day' where started_at > now() - interval '1 day'`);
  let k = 0;
  for (const [n, cnt, right] of [[2, 6, false], [3, 4, true]]) for (const q of await ids(n, cnt))
    await c.query(`insert into public.practice_answers (session_id, question_id, choice, correct, answered_at) values ($1, $2, 0, $3, now() - interval '1 hour' + $4 * interval '20 seconds')`, [sid, q, right, ++k]);

  // ---------- المحتوى ----------
  const bank = await one(PHYS, 'public.get_bank($1)', [JSON.stringify({ course: T })]);
  const bankAll = await one(FREE, 'public.get_bank($1)', [JSON.stringify({ course: T })]);
  ok('البنك: الفيزياء وحدها', bank.length > 0 && bank.every(q => q.chapter.number === 3), bank.length);
  ok('البنك: غير المقيَّد يرى المواد الأربع', new Set(bankAll.map(q => q.chapter.number)).size === 4, bankAll.length);
  ok('البنك: لا حيلة بطلب مادة أخرى', same(await one(PHYS, 'public.get_bank($1)', [JSON.stringify({ course: T, chapter: 2 })]), []));
  ok('المواد: واحدة', same((await one(PHYS, 'public.get_chapters($1)', [T])).map(x => x.number), [3]));
  const st = await one(PHYS, 'public.get_stats($1)', [T]);
  ok('الإحصاء: الفيزياء وحدها', st.chapters === 1 && st.questions.n === bank.length && st.byChapter.length === 1);
  const crs = (await one(PHYS, 'public.get_courses()')).find(x => x.id === T), crsF = (await one(FREE, 'public.get_courses()')).find(x => x.id === T);
  ok('بطاقة المقرر: عدد أسئلة مادته', crs.questions === bank.length && crs.chapters === 1 && crsF.questions === bankAll.length && crsF.chapters === 4);
  ok('مادته تُفتح', (await one(PHYS, 'public.get_chapter(3, $1)', [T])).number === 3 && !!(await one(PHYS, 'public.get_objective($1)', [smp[3].code])).objective);
  const lessons = await one(PHYS, 'public.staff_course_lessons($1)', [T]);
  ok('دروس المهام: مادته فقط', same(lessons.map(x => x.number), [3]));
  for (const n of [1, 2, 4]) {
    const s = smp[n];
    ok(`مادة ${n}: المادة والهدف مغلقان`, await no(PHYS, `public.get_chapter(${n}, $1)`, /غير موجود/, [T]) && await no(PHYS, 'public.get_objective($1)', /غير موجود/, [s.code]));
    ok(`مادة ${n}: لا مفتاح إجابة ولا تحقق`, same(await one(PHYS, 'public.get_exam_answers($1)', [[s.q]]), []) && await no(PHYS, 'public.check_answer($1, 0)', /غير موجود/, [s.q]));
    ok(`مادة ${n}: التأسيس والتجميعات والإتقان مغلقة`, await no(PHYS, `public.foundation_map(${n}::smallint)`) && await no(PHYS, `public.teacher_bank_present(${n}::smallint)`)
      && await no(PHYS, `public.teacher_bank_present(${n}::smallint, 1)`) && await no(PHYS, `public.teacher_foundation_class(${n}::smallint)`));
    ok(`مادة ${n}: درس المفهوم وأسئلته مغلقة`, await no(PHYS, 'public.foundation_lesson($1)', /غير مسندة/, [s.concept]) && await no(PHYS, 'public.foundation_answer($1, null, $2, 0)', /غير مسندة/, [s.concept, s.q]));
    const omr = JSON.stringify({ title: 'اختبار', models: [{ label: 'أ', items: [{ q: s.q }] }] });
    ok(`مادة ${n}: لا ورقة اختبار ولا مجموعة استعداد`, await no(PHYS, 'public.omr_save_exam($1, $2)', /غير مسندة/, [omr, T])
      && await no(PHYS, 'public.prep_save(null, $1, $2)', /./, [JSON.stringify({ title: 'مجموعة', lessons: [String(s.lesson)] }), T]));
    const task = JSON.stringify({ kind: 'task', course: T, title: 'مهمة', lesson: s.lesson, n: 5, due: new Date(Date.now() + 864e5), target: { mode: 'all' } });
    ok(`مادة ${n}: لا مهمة`, await no(PHYS, 'public.staff_send_comm($1)', /اختر درسًا/, [task]));
    ok(`مادة ${n}: غير المقيَّد يفتحها`, !!(await one(FREE, `public.foundation_map(${n}::smallint)`)).concepts.length && !!(await one(FREE, 'public.foundation_lesson($1)', [s.concept])).content);
  }
  const s3 = smp[3];
  ok('الفيزياء: التأسيس والتجميعات والإتقان مفتوحة', !!(await one(PHYS, 'public.foundation_map(3::smallint)')).concepts.length && (await one(PHYS, 'public.teacher_bank_present(3::smallint)')).units.length > 0
    && (await one(PHYS, 'public.teacher_foundation_class(3::smallint)')).students.length === 1 && !!(await one(PHYS, 'public.foundation_lesson($1)', [s3.concept])).content);
  ok('الفيزياء: التحقق ومفتاح الإجابة', (await one(PHYS, 'public.check_answer($1, $2)', [s3.q, s3.ci])).correct === true && (await one(PHYS, 'public.get_exam_answers($1)', [[s3.q]])).length === 1);
  ok('الفيزياء: ورقة ومجموعة ومهمة', (await one(PHYS, 'public.omr_save_exam($1, $2)', [JSON.stringify({ title: 'اختبار', models: [{ label: 'أ', items: [{ q: s3.q }] }] }), T])) > 0
    && (await one(PHYS, 'public.prep_save(null, $1, $2)', [JSON.stringify({ title: 'مجموعة', lessons: [String(s3.lesson)] }), T])) > 0
    && (await one(PHYS, 'public.staff_send_comm($1)', [JSON.stringify({ kind: 'task', course: T, title: 'مهمة', lesson: s3.lesson, n: 5, due: new Date(Date.now() + 864e5), target: { mode: 'all' } })])).n === 1);

  // ---------- القراءة المباشرة للجداول (RLS) ----------
  for (const [t, join] of [['chapters ch', ''], ['lessons l', 'join chapters ch on ch.id = l.chapter_id'], ['objectives o', 'join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id']]) {
    const r = await as(PHYS, `select distinct ch.number n from ${t} ${join} where ch.course_id = ${T}`);
    ok(`قراءة مباشرة ${t.split(' ')[0]}: الفيزياء وحدها`, r.length === 1 && r[0].n === 3);
  }
  const direct = async (uid, n) => Object.values((await as(uid, `select (select count(*) from questions where id = $1)::int a, (select count(*) from question_answers where question_id = $1)::int b, (select count(*) from objectives where id = $2)::int c`, [smp[n].q, smp[n].oid]))[0]).join();
  ok('قراءة مباشرة للأسئلة والإجابات', (await direct(PHYS, 2)) === '0,0,0' && (await direct(PHYS, 3)) === '1,1,1' && (await direct(FREE, 2)) === '1,1,1');

  // ---------- الطلاب والمؤشرات ----------
  const tp = await one(PHYS, 'public.teacher_progress(null, $1)', [T]), tpF = await one(FREE, 'public.teacher_progress(null, $1)', [T]);
  ok('التقدم: إجابات مادته فقط', tp.students[0].answered === 4 && tp.students[0].correct === 4 && tpF.students[0].answered === 10, `${tp.students[0].answered}/${tpF.students[0].answered}`);
  const d = await one(PHYS, 'public.get_dashboard($1)', [T]), dF = await one(FREE, 'public.get_dashboard($1)', [T]);
  ok('اللوحة: مادته فقط', d.practice.answers === 4 && d.byChapter.length === 1 && d.bank.chapters === 1 && dF.practice.answers === 10 && dF.byChapter.length === 4);
  const q = (await one(PHYS, 'public.teacher_training_quality($1)', [T]))[0], qF = (await one(FREE, 'public.teacher_training_quality($1)', [T]))[0];
  ok('جودة التدريب: مادته فقط', q.attempts === 4 && q.accuracy === 100 && qF.attempts === 10, `${q.attempts}/${qF.attempts}`);
  ok('الملخص والمتميزون والترتيب تعمل', !!(await one(PHYS, 'public.staff_home_summary($1)', [T])).students && !!(await one(PHYS, 'public.dashboard_honors($1)', [T])).sections && Array.isArray(await one(PHYS, 'public.teacher_section_ranks($1)', [T])));
  // دراسة أثر على الكيمياء أنشأها معلم آخر
  const study = code => JSON.stringify({ title: 'دراسة', preDate: '2026-12-01', preMax: 10, postMax: 10, items: [{ max: 1, objective: code }] });
  const sc = await one(FREE, 'public.impact_save(null, $1, $2)', [study(smp[2].code), T]), sp = await one(FREE, 'public.impact_save(null, $1, $2)', [study(s3.code), T]);
  ok('قياس الأثر: دراسات مادته فقط', same((await one(PHYS, 'public.impact_list($1)', [T])).map(x => x.id), [sp]) && await no(PHYS, 'public.impact_get($1)', /غير موجودة/, [sc]) && !!(await one(PHYS, 'public.impact_get($1)', [sp])).study);
  ok('قياس الأثر: لا هدف من مادة أخرى', await no(PHYS, 'public.impact_save(null, $1, $2)', /غير موجودة في المقرر/, [study(smp[2].code), T]));

  // ---------- لا أثر على غير التحصيلي ولا على الطالب والمالك ----------
  ok('مقرره الدراسي كما هو', (await one(PHYS, 'public.get_chapters($1)', [other])).length === (await one(ADMIN, 'public.get_chapters($1)', [other])).length);
  ok('المالك يرى المواد الأربع', (await one(ADMIN, 'public.get_chapters($1)', [T])).length === 4);
  ok('الطالب: كل المواد', !!(await one(STU, 'public.foundation_map(2::smallint)')).concepts.length && !!(await one(STU, 'public.foundation_lesson($1)', [smp[1].concept])).content);
  ok('الطالب: نقاطه من كل المواد', JSON.stringify(await one(STU, 'public.student_leaderboard($1)', [T])).length > 2);

  // ---------- تغيير الإسناد ----------
  await set(PHYS, [3, 4]);
  ok('مادتان', same((await one(PHYS, 'public.get_chapters($1)', [T])).map(x => x.number), [3, 4]));
  await set(PHYS, null, [other]);
  ok('إلغاء التحصيلي يمحو التقييد ويغلقه', await no(PHYS, 'public.get_chapters($1)', /./, [T]) && (await c.query('select 1 from public.teacher_tahsili_subjects where teacher_id = $1', [PHYS])).rowCount === 0);
  await set(FREE, null);
  ok('معلم بلا تحديد: المواد كلها', (await one(FREE, 'public.get_chapters($1)', [T])).length === 4);
} catch (e) { fail++; console.log('FAIL توقف الاختبار —', e.message, e.where || '', e.stack.split('\n')[1]); }
finally { await c.query('rollback').catch(() => {}); await c.end(); }
console.log(`\n${pass} ناجح، ${fail} فاشل`);
process.exit(fail ? 1 : 0);
