// اختبار dashboard_honors (لوحة المؤشرات: أفضل 3 في كل شعبة وطلاب النخبة) على قاعدة PostgreSQL محلية فيها schema.sql والبيانات.
// كل شيء داخل معاملة واحدة تُلغى في النهاية، فلا يبقى أثر في القاعدة.
// التشغيل: PGURL=postgres://postgres@localhost:54329/sbtest PG_MODULE=<مسار وحدة pg> node test/honors-db-e2e.mjs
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
const refused = async (uid, re) => { try { await as(uid, 'select public.dashboard_honors(1)'); return false; } catch (e) { return re.test(e.message); } };

try {
  await c.query('begin');
  // فصل دراسي بدأ قبل 30 يومًا (داخل المعاملة فقط) لتُحتسب إجابات الأيام الماضية
  await c.query('delete from public.rank_terms');
  await c.query(`insert into public.rank_terms (started_at, note) values (now() - interval '30 days', 'honors test')`);

  const OWNER = randomUUID(), T = randomUUID(), SUP = randomUUID();
  // الشعبة 7أ: خمسة طلاب بصحة متدرجة + طالب سريع جدًا (غير مؤهل) + طالب قليل الإجابات (غير مؤهل)
  // الشعبة 7ب: ثلاثة طلاب، أحدهم «نخبة» (حلّ 80% من أسئلة المقرر)؛ وطالب بلا شعبة
  const A = Array.from({ length: 5 }, () => randomUUID()), FAST = randomUUID(), FEW = randomUUID();
  const B = Array.from({ length: 3 }, () => randomUUID()), NOSEC = randomUUID();
  const students = [...A, FAST, FEW, ...B, NOSEC];
  const all = [OWNER, T, SUP, ...students];
  await c.query(`insert into auth.users (id, email) select u, 'hon-' || left(u::text, 8) || '@chem21.local' from unnest($1::uuid[]) u`, [all]);
  await c.query(`update public.profiles set role = 'admin', display_name = 'المالك' where user_id = $1`, [OWNER]);
  await c.query(`update public.profiles set role = 'viewer', display_name = 'معلم ب' where user_id = $1`, [T]);
  await c.query(`update public.profiles set role = 'supervisor', display_name = 'مشرف' where user_id = $1`, [SUP]);
  const setStu = (ids, sec, prefix) => c.query(`update public.profiles p set role = 'student', managed = true, section = $2,
    display_name = $3 || '  ' || x.k from unnest($1::uuid[]) with ordinality x(u, k) where p.user_id = x.u`, [ids, sec, prefix]);
  await setStu(A, '7أ', 'طالب أ'); await setStu([FAST], '7أ', 'سريع'); await setStu([FEW], '7أ', 'قليل');
  await setStu(B, '7ب', 'طالب ب'); await setStu([NOSEC], null, 'بلا شعبة');
  await c.query(`insert into public.course_enrollments (user_id, course_id) select unnest($1::uuid[]), 1`, [students]);
  await c.query(`insert into public.teacher_courses (teacher_id, course_id) values ($1, 1)`, [T]);
  await c.query(`insert into public.teacher_students (teacher_id, student_id) select $1, unnest($2::uuid[])`, [T, B]);

  // أسئلة المقرر المعتمدة بترتيب ثابت
  const qs = (await c.query(`select q.id, (q.options -> 0 ->> 'correct')::boolean c0 from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id
    join chapters ch on ch.id = l.chapter_id where ch.course_id = 1 and q.type = 'mcq' and q.status = 'approved' and not q.excluded order by q.id`)).rows.map(r => r.id);
  let sid = 9_000_000;
  // n إجابة على أول n سؤال، موزعة على 4 أيام، بفاصل gap ثانية؛ الصحيحة أولًا بنسبة acc
  const practice = async (u, n, acc, gap = 20, base = qs) => {
    const id = ++sid, ids = base.slice(0, n);
    await c.query(`insert into public.practice_sessions (id, user_id, created_at, question_ids, total) values ($1, $2, now() - interval '20 days', $3, $4)`, [id, u, ids, ids.length]);
    await c.query(`insert into public.practice_answers (session_id, question_id, choice, correct, answered_at)
      select $1, q, 0, (k - 1) < $3::int * $4::numeric, now() - interval '20 days' + ((k - 1) % 4) * interval '2 days' + ((k - 1) / 4) * ($5::text || ' seconds')::interval
      from unnest($2::bigint[]) with ordinality x(q, k)`, [id, ids, n, acc, String(gap)]);
  };
  // 7أ: الصحة 90/80/70/60/50% على 160 سؤالًا
  for (const [i, u] of A.entries()) await practice(u, 160, 0.9 - i * 0.1);
  await practice(FAST, 160, 1, 1);      // كلها في أقل من 3 ثوانٍ: غير مؤهل
  await practice(FEW, 20, 1);           // أقل من 30 إجابة: غير مؤهل
  await practice(B[0], 160, 0.7);
  await practice(B[1], 160, 0.6);
  await practice(NOSEC, 160, 1);
  // النخبة: يحل 80% من أسئلة المقرر (لا يحسب له في اليوم إلا 50، فترتيبه في الشعبة يبقى معقولًا)
  await practice(B[2], Math.ceil(0.8 * qs.length), 0.75, 20);

  const [{ dashboard_honors: h }] = await as(OWNER, 'select public.dashboard_honors(1)');
  const sec = s => h.sections.find(x => x.section === s);
  const a = sec('7أ'), b = sec('7ب');
  ok('owner: sections listed (no section excluded)', a && b && !h.sections.some(x => x.section == null), h.sections.map(x => x.section).join());
  ok('7أ: top 3 by points, in order', a.top.map(x => x.name).join('|') === 'طالب أ 1|طالب أ 2|طالب أ 3', a.top.map(x => `${x.rank}.${x.name}=${x.score}`).join(' '));
  ok('7أ: ranks 1..3 and scores descending', a.top.map(x => x.rank).join() === '1,2,3' && a.top[0].score >= a.top[1].score && a.top[1].score >= a.top[2].score);
  ok('7أ: rushed and too-few students not ranked; counts', !a.top.some(x => /سريع|قليل/.test(x.name)) && a.students === 7 && a.eligible === 5, JSON.stringify({ s: a.students, e: a.eligible }));
  ok('names normalized (single spaces)', a.top[0].name === 'طالب أ 1');
  ok('accuracy shown', a.top[0].accuracy === 90, String(a.top[0].accuracy));
  ok('7ب: elite student flagged in top list', b.top.some(x => x.elite && x.name === 'طالب ب 3') && b.elite === 1, b.top.map(x => `${x.name}${x.elite ? '★' : ''}`).join(' '));
  ok('elite list: only the elite student, with section', h.elite.length === 1 && h.elite[0].name === 'طالب ب 3' && h.elite[0].section === '7ب' && h.elite[0].have >= h.elite[0].need, JSON.stringify(h.elite));
  ok('eliteNeed = 80% of approved questions', h.eliteNeed === Math.ceil(0.8 * qs.length), `${h.eliteNeed}`);

  const [{ dashboard_honors: ht }] = await as(T, 'select public.dashboard_honors(1)');
  ok('teacher: only assigned students (section 7ب)', ht.sections.length === 1 && ht.sections[0].section === '7ب' && ht.sections[0].students === 3, ht.sections.map(x => `${x.section}:${x.students}`).join());
  ok('teacher: elite list limited to own students', ht.elite.length === 1);
  ok('supervisor refused (dashboard without names)', await refused(SUP, /للمعلم/));
  ok('student refused', await refused(A[0], /./));
  let anonDenied = false;
  try { await c.query('savepoint s'); await c.query('set local role anon'); await c.query('select public.dashboard_honors(1)'); } catch (e) { anonDenied = /permission denied/.test(e.message); }
  await c.query('rollback to savepoint s'); await c.query('reset role');
  ok('anon has no execute permission', anonDenied);
} catch (e) {
  fail++; console.log('ERROR', e.message);
} finally {
  await c.query('rollback'); await c.end();
}
console.log(`\n${pass}/${pass + fail} passed`);
process.exit(fail ? 1 : 0);
