// اختبار «التأسيس» (supabase/foundation-2026-12-12.sql) على قاعدة PostgreSQL محلية فيها schema.sql
// وseed-tahsili وseed-foundation.sql. كل شيء داخل معاملة واحدة تُلغى في النهاية، فلا يبقى أثر في القاعدة.
// التشغيل: PGURL=postgres://postgres@localhost:5433/t1 PG_MODULE=<مسار وحدة pg> node test/foundation-db-e2e.mjs
import { createRequire } from 'module';
import { randomUUID } from 'crypto';
const pg = createRequire(process.env.PG_MODULE + '/')('pg');
const c = new pg.Client({ connectionString: process.env.PGURL });
await c.connect();
let pass = 0, fail = 0;
const ok = (name, cond, info = '') => { cond ? pass++ : fail++; console.log(`${cond ? 'PASS' : 'FAIL'} ${name}${info ? ' — ' + info : ''}`); };
const as = async (uid, sql, args = []) => {
  await c.query('savepoint s');
  try {
    await c.query('set local role authenticated');
    await c.query(`select set_config('request.jwt.claim.sub', $1, true)`, [uid]);
    const r = await c.query(sql, args);
    await c.query('release savepoint s'); await c.query('reset role');
    return r.rows;
  } catch (e) { await c.query('rollback to savepoint s'); await c.query('reset role'); throw e; }
};
const one = async (uid, sql, args) => (await as(uid, sql, args))[0].r;
const refused = async (uid, sql, re, args) => { try { await as(uid, sql, args); return false; } catch (e) { return re.test(e.message); } };
const C = 'chem.stoich.limiting';
const stateOf = async (uid) => (await one(uid, 'select public.foundation_map(2::smallint) r')).concepts.find((x) => x.id === C);

try {
  await c.query('begin');
  const ADMIN = randomUUID(), STU = randomUUID(), OUT = randomUUID(), TEACH = randomUUID(), T2 = randomUUID();
  await c.query(`insert into auth.users (id, email) select u, 'fnd-' || left(u::text, 8) || '@chem21.local' from unnest($1::uuid[]) u`,
    [[ADMIN, STU, OUT, TEACH, T2]]);
  await c.query(`update public.profiles set role = 'admin' where user_id = $1`, [ADMIN]);
  await c.query(`update public.profiles set role = 'viewer' where user_id = any($1)`, [[TEACH, T2]]);
  // معلم التحصيلي: مسند له المقرر وطالبه؛ والمعلم الآخر بلا تحصيلي
  await c.query(`update public.courses set status = 'ready' where kind = 'tahsili'`);
  await c.query(`insert into public.teacher_courses (teacher_id, course_id) select $1, id from public.courses where kind = 'tahsili'`, [TEACH]);
  await c.query(`insert into public.teacher_students (teacher_id, student_id) values ($1, $2)`, [TEACH, STU]);
  await c.query(`update public.profiles set role = 'student', managed = true where user_id = any($1)`, [[STU, OUT]]);
  await c.query(`insert into public.course_enrollments (user_id, course_id) select $1, id from public.courses where kind = 'tahsili'`, [STU]);
  // أسئلة المفهوم معتمدة داخل المعاملة فقط
  await c.query(`update public.questions set status = 'approved' where id in (select question_id from public.question_concepts where concept_id = $1)`, [C]);
  await c.query(`update public.foundation_lessons set status = 'draft' where concept_id = $1`, [C]);

  // --- الوصول ---
  ok('غير المسجل في التحصيلي لا يرى الخريطة', await refused(OUT, 'select public.foundation_map(2::smallint)', /التحصيلي/));
  ok('لا قراءة مباشرة للجداول', await refused(STU, 'select * from public.foundation_lessons', /permission denied/));
  ok('لا قراءة مباشرة لربط الأسئلة', await refused(STU, 'select * from public.question_concepts', /permission denied/));
  ok('الطالب لا يرى درسًا مسودة', await refused(STU, 'select public.foundation_lesson($1)', /لم يُنشر/, [C]));
  ok('الطالب لا يعتمد درسًا', await refused(STU, `select public.foundation_set_status($1, 'approved')`, /للمراجع/, [C]));
  ok('المعلم لا يعتمد درسًا', await refused(TEACH, `select public.foundation_set_status($1, 'approved')`, /للمراجع/, [C]));
  const tm = await one(TEACH, 'select public.foundation_map(2::smallint) r');
  ok('معلم التحصيلي يرى الخريطة (عرض المعلم)', tm.preview === true && tm.teacher === true);
  ok('معلم التحصيلي لا يرى المسودات', !tm.concepts.find((x) => x.id === C).lesson);
  ok('معلم التحصيلي لا يفتح درسًا مسودة', await refused(TEACH, 'select public.foundation_lesson($1)', /لم يُنشر/, [C]));
  ok('معلم بلا تحصيلي لا يرى التأسيس', await refused(T2, 'select public.foundation_map(2::smallint)', /لمعلمي التحصيلي/));
  ok('معلم بلا تحصيلي لا يرى إتقان الطلاب', await refused(T2, 'select public.teacher_foundation_class(2::smallint)', /./));
  ok('الطالب لا يرى إتقان الصف', await refused(STU, 'select public.teacher_foundation_class(2::smallint)', /./));
  ok('الطالب لا يعرض أسئلة البنك بإجاباتها', await refused(STU, 'select public.teacher_bank_present(2::smallint, 5)', /للمعلم/));
  ok('معلم بلا تحصيلي لا يعرض أسئلة البنك', await refused(T2, 'select public.teacher_bank_present(2::smallint, 5)', /لمعلمي التحصيلي/));
  const units = await one(TEACH, 'select public.teacher_bank_present(2::smallint) r');
  ok('أسئلة البنك: قائمة الوحدات بعدد أسئلتها', units.units.some((u) => u.number === 5 && u.questions > 0));
  const bq = await one(TEACH, `select public.teacher_bank_present(2::smallint, null, $1, 'weak', 5) r`, [C]);
  ok('أسئلة البنك: أسئلة المفهوم بمفاتيحها', bq.questions.length > 0 && bq.questions.length <= 5 && bq.questions.every((q) => Number.isInteger(q.correctIndex)));
  ok('أسئلة البنك: ترتيب غير صالح مرفوض', await refused(TEACH, `select public.teacher_bank_present(2::smallint, 5, null, 'x')`, /ترتيب/));
  const list = await one(ADMIN, 'select public.foundation_admin_list() r');
  ok('قائمة المراجعة فيها الدروس العشرة', list.length >= 10, String(list.length));
  await one(ADMIN, `select public.foundation_set_status($1, 'approved') r`, [C]);

  // --- الدرس ---
  const staffView = await one(ADMIN, 'select public.foundation_lesson($1) r', [C]);
  ok('المراجع يرى مفاتيح الإجابات', 'correct' in staffView.content.check[0]);
  const L = await one(STU, 'select public.foundation_lesson($1) r', [C]);
  const leaks = JSON.stringify(L.content).match(/"(correct|explanation|why)"/g);
  ok('الطالب لا يستلم مفاتيح ولا تفسيرات قبل الإجابة', !leaks, leaks?.join(','));
  ok('الدرس يحمل أسئلة من البنك', L.bank.length === 2);
  ok('الدرس يحمل المتطلبات السابقة', L.prereqs.length >= 1);
  const TL = await one(TEACH, 'select public.foundation_lesson($1) r', [C]);
  ok('المعلم يرى الدرس المعتمد بمفاتيحه وتفسيراته', TL.teacher === true && 'correct' in TL.content.check[0] && 'explanation' in TL.content.check[0]);
  const ta = await one(TEACH, `select public.foundation_answer($1, 'c1', null, 0) r`, [C]);
  const tb = await one(TEACH, 'select public.foundation_answer($1, null, $2, 0) r', [C, TL.bank[0].id]);
  ok('إجابة المعلم تعيد المفتاح ولا تُحفظ', Number.isInteger(ta.correctIndex) && Number.isInteger(tb.correctIndex)
    && (await c.query('select count(*)::int n from public.foundation_answers where user_id = $1', [TEACH])).rows[0].n === 0);

  // --- الإجابات ---
  const warm = await one(STU, `select public.foundation_answer($1, 'warm', null, 0) r`, [C]);
  ok('سؤال التشخيص يُصحَّح ويعيد التفسير', typeof warm.correct === 'boolean' && warm.explanation);
  ok('سؤال التشخيص لا يدخل في الإتقان', (await stateOf(STU)).answered === 0);
  ok('بند غير موجود مرفوض', await refused(STU, `select public.foundation_answer($1, 'zz', null, 0)`, /ليس من هذا الدرس/, [C]));
  const unlinked = (await c.query('select min(id) id from public.questions where id not in (select question_id from public.question_concepts)')).rows[0].id;
  ok('سؤال غير مرتبط بالمفهوم مرفوض', await refused(STU, 'select public.foundation_answer($1, null, $2, 0)', /ليس من أسئلة/, [C, unlinked]));
  for (const it of ['c1', 'c2', 'c3']) {
    const key = staffView.content.check.find((q) => q.id === it).correct;
    await one(STU, 'select public.foundation_answer($1, $2, null, $3) r', [C, it, key]);
  }
  const before3 = (await stateOf(STU)).answered;
  await one(STU, 'select public.foundation_answer($1, $2, null, $3) r', [C, 'c1', staffView.content.check[0].correct]);
  ok('إعادة سؤال الدرس نفسه لا تُحتسب مرة ثانية', (await stateOf(STU)).answered === before3, String(before3));
  ok('إكمال الدرس لا يعني الإتقان', (await stateOf(STU)).state === 'learning');
  await one(STU, 'select public.foundation_save($1, 7) r', [C]);
  const s1 = await stateOf(STU);
  ok('حفظ التقدم: المرحلة والإكمال', s1.stage === 7 && s1.completed === true && s1.state === 'learning');
  ok('الموظف لا يُسجَّل له تقدم', (await one(ADMIN, 'select public.foundation_save($1, 3) r', [C])).saved === false
    || (await c.query('select count(*)::int n from public.foundation_progress where user_id = $1', [ADMIN])).rows[0].n === 0);

  // --- تحدٍّ سريع: جلسة تدريب عادية مقيدة بأسئلة المفهوم ---
  // mixed: نعيد السحب (الجلسة بلا إجابات لا تُحتسب) حتى تجمع مستويين، لأن السحب العشوائي قد يجعل آخر 5 إجابات بمستوى واحد
  const groupsOf = async (qs) => new Set((await c.query('select public._level_group(thinking_level) g from public.questions where id = any($1)', [qs.map((q) => q.id)])).rows.map((r) => r.g)).size;
  const answerSession = async (n, right, mixed = false) => {
    let p = await one(STU, 'select public.foundation_practice($1, $2) r', [C, n]);
    for (let t = 0; mixed && t < 50 && (await groupsOf(p.questions)) < 2; t++) p = await one(STU, 'select public.foundation_practice($1, $2) r', [C, n]);
    const linked = (await c.query('select question_id from public.question_concepts where concept_id = $1', [C])).rows.map((r) => String(r.question_id));
    ok(`جلسة التحدي أسئلتها من المفهوم فقط (${p.questions.length})`, p.questions.every((q) => linked.includes(String(q.id))));
    for (const q of p.questions) {
      const k = (await c.query('select correct_index from public.question_answers where question_id = $1', [q.id])).rows[0].correct_index;
      await one(STU, 'select public.student_answer($1, $2, $3) r', [p.id, q.id, right ? k : (k + 1) % q.options.length]);
    }
    return p.id;
  };
  // المعاملة واحدة فكل الأوقات now(): نؤخر ما سبق ليكون ترتيب «آخر 5 إجابات» محددًا
  const age = async (mins) => {
    await c.query(`update public.practice_answers a set answered_at = answered_at - make_interval(mins => $2) from public.practice_sessions s
                   where s.id = a.session_id and s.user_id = $1`, [STU, mins]);
    await c.query('update public.foundation_answers set answered_at = answered_at - make_interval(mins => $2) where user_id = $1', [STU, mins]);
  };
  await age(120);
  await answerSession(5, true);
  await age(60);
  // آخر خمس إجابات صحيحة لكنها من جلسة واحدة: لا إتقان بعد
  ok('خمس صحيحة من جلسة واحدة لا تكفي للإتقان', (await stateOf(STU)).state === 'learning');
  await answerSession(2, true, true);
  ok('أداء صحيح من جلستين وبمستويين: «متقن»', (await stateOf(STU)).state === 'mastered');
  // نقصر الوزن على أسئلة المفهوم (داخل المعاملة) لأن مفهومًا صغيرًا بين مئات الأسئلة يُقرَّب إلى 0%
  await c.query(`update public.questions set status = 'in_review' where status = 'approved' and id in (select question_id from public.question_concepts where concept_id <> $1)
    and id not in (select question_id from public.question_concepts where concept_id = $1)`, [C]);
  const rd = (await one(STU, 'select public.foundation_map(2::smallint) r')).readiness;
  ok('الجاهزية تحسب المفهوم المتقن', rd.mastered === 1 && rd.pct === 100, JSON.stringify(rd));

  // خطأ في آخر إجابتين بعد أداء جيد: «يحتاج مراجعة» (نجعل وقتهما بعد ما سبق لأن المعاملة واحدة)
  await age(30);
  const wrong = await answerSession(2, false);
  ok('خطأ متكرر بعد إتقان: «يحتاج مراجعة»', (await stateOf(STU)).state === 'review');

  // مضي 21 يومًا على المتقن: «يحتاج مراجعة»
  await c.query('delete from public.practice_answers where session_id = $1', [wrong]);
  ok('بعد حذف الخطأ يعود «متقن»', (await stateOf(STU)).state === 'mastered');
  await age(22 * 24 * 60);
  ok('متقن مضى عليه 21 يومًا: «يحتاج مراجعة»', (await stateOf(STU)).state === 'review');

  // --- إتقان طلابي: المعلم يرى طالبه المسند بحالته وإكماله، والمعلم لا يرى غير طلابه ---
  const cl = await one(TEACH, 'select public.teacher_foundation_class(2::smallint) r');
  const me = cl.students.find((x) => x.username === 'fnd-' + STU.slice(0, 8));
  ok('إتقان طلابي: الطالب المسند بحالته وإكماله', me && me.states[C] === 'review' && me.done.includes(C), JSON.stringify(me));
  await c.query('delete from public.teacher_students where teacher_id = $1', [TEACH]);
  ok('إتقان طلابي: لا يظهر طالب غير مسند', !(await one(TEACH, 'select public.teacher_foundation_class(2::smallint) r')).students.length);
  ok('مالك المشروع يرى طلاب التحصيلي', (await one(ADMIN, 'select public.teacher_foundation_class(2::smallint) r')).students.some((x) => x.username === me?.username));
} catch (e) {
  fail++; console.log('FAIL exception — ' + e.message);
} finally {
  await c.query('rollback');
  await c.end();
}
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
