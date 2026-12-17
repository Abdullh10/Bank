// اختبار teacher_section_ranks («الترتيب في الشعبة» في صفحة تقدم الطلاب) على قاعدة PostgreSQL محلية فيها schema.sql والبيانات.
// يتحقق أن الترتيب يطابق قائمة التميّز التي يراها الطالب (student_leaderboard) ولوحة المؤشرات (dashboard_honors).
// كل شيء داخل معاملة واحدة تُلغى في النهاية، فلا يبقى أثر في القاعدة.
// التشغيل: PGURL=postgres://postgres@localhost:54329/sbtest PG_MODULE=<مسار وحدة pg> node test/section-rank-db-e2e.mjs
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
const refused = async (uid, re) => { try { await as(uid, 'select public.teacher_section_ranks(1)'); return false; } catch (e) { return re.test(e.message); } };

try {
  await c.query('begin');
  // فصل دراسي بدأ قبل 30 يومًا (داخل المعاملة فقط) لتُحتسب إجابات الأيام الماضية
  await c.query('delete from public.rank_terms');
  await c.query(`insert into public.rank_terms (started_at, note) values (now() - interval '30 days', 'section rank test')`);

  const OWNER = randomUUID(), T = randomUUID(), SUP = randomUUID();
  // الشعبة 7أ: خمسة طلاب بصحة متدرجة + طالب سريع جدًا (غير مؤهل) + طالب قليل الإجابات (غير مؤهل)
  // الشعبة 7ب: ثلاثة طلاب، أحدهم «نخبة» (حلّ 80% من أسئلة المقرر)؛ وطالب بلا شعبة
  const A = Array.from({ length: 5 }, () => randomUUID()), FAST = randomUUID(), FEW = randomUUID();
  const B = Array.from({ length: 3 }, () => randomUUID()), NOSEC = randomUUID();
  const students = [...A, FAST, FEW, ...B, NOSEC];
  const all = [OWNER, T, SUP, ...students];
  await c.query(`insert into auth.users (id, email) select u, 'srk-' || left(u::text, 8) || '@chem21.local' from unnest($1::uuid[]) u`, [all]);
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

  const [{ teacher_section_ranks: r }] = await as(OWNER, 'select public.teacher_section_ranks(1)');
  const by = name => r.find(x => x.username === name);
  const names = Object.fromEntries((await c.query(`select p.display_name n, split_part(u.email, '@', 1) un from profiles p join auth.users u on u.id = p.user_id where p.user_id = any($1)`, [students])).rows.map(x => [x.n, x.un]));
  const row = n => by(names[n]);
  ok('owner: every student with a section listed, no-section student omitted', r.length === 10 && !row('بلا شعبة  1'), String(r.length));
  ok('7أ: ranks 1..5 by points, of = 5 eligible, class size 7', [1, 2, 3, 4, 5].every(k => row(`طالب أ  ${k}`).rank === k && row(`طالب أ  ${k}`).of === 5 && row(`طالب أ  ${k}`).classSize === 7),
    [1, 2, 3, 4, 5].map(k => `${row(`طالب أ  ${k}`).rank}/${row(`طالب أ  ${k}`).of}`).join(' '));
  ok('scores descending with rank', row('طالب أ  1').score >= row('طالب أ  2').score && row('طالب أ  2').score >= row('طالب أ  3').score);
  ok('rushed student: not ranked, flagged fast', row('سريع  1').rank == null && row('سريع  1').fast === true);
  ok('too-few student: not ranked, needs more answers', row('قليل  1').rank == null && row('قليل  1').needValid >= 10 && !row('قليل  1').fast, JSON.stringify(row('قليل  1')));
  ok('7ب: own ranking (separate from 7أ)', ['طالب ب  1', 'طالب ب  2', 'طالب ب  3'].every(n => row(n).of === 3) && new Set(['طالب ب  1', 'طالب ب  2', 'طالب ب  3'].map(n => row(n).rank)).size === 3);

  // يطابق top-3 في لوحة المؤشرات
  const [{ dashboard_honors: h }] = await as(OWNER, 'select public.dashboard_honors(1)');
  const top = h.sections.find(x => x.section === '7أ').top.map(x => x.name);
  ok('matches dashboard honors top 3', top.join('|') === ['طالب أ 1', 'طالب أ 2', 'طالب أ 3'].join('|'));
  // يطابق ما يراه الطالب نفسه في قائمة التميّز
  const [{ student_leaderboard: lb }] = await as(A[1], 'select public.student_leaderboard(1)');
  ok('matches student leaderboard rank', lb.me.rank === row('طالب أ  2').rank && lb.n === row('طالب أ  2').of, `${lb.me.rank}/${lb.n}`);

  // المعلم: طلابه المسندون فقط، والترتيب بين كل طلاب الشعبة (أسند له طالبا 7أ رقم 4 و5 فقط)
  await c.query(`insert into public.teacher_students (teacher_id, student_id) select $1, unnest($2::uuid[])`, [T, [A[3], A[4]]]);
  const [{ teacher_section_ranks: rt }] = await as(T, 'select public.teacher_section_ranks(1)');
  const tu = new Set(rt.map(x => x.username));
  ok('teacher: only assigned students returned', rt.length === 5 && tu.has(names['طالب أ  4']) && !tu.has(names['طالب أ  1']), String(rt.length));
  ok('teacher: rank computed within the whole section', rt.find(x => x.username === names['طالب أ  4']).rank === 4 && rt.find(x => x.username === names['طالب أ  4']).of === 5);
  ok('supervisor refused', await refused(SUP, /للمعلم/));
  ok('student refused', await refused(A[0], /./));
  let anonDenied = false;
  try { await c.query('savepoint s'); await c.query('set local role anon'); await c.query('select public.teacher_section_ranks(1)'); } catch (e) { anonDenied = /permission denied/.test(e.message); }
  await c.query('rollback to savepoint s'); await c.query('reset role');
  ok('anon has no execute permission', anonDenied);
} catch (e) {
  fail++; console.log('ERROR', e.message);
} finally {
  await c.query('rollback'); await c.end();
}
console.log(`\n${pass}/${pass + fail} passed`);
process.exit(fail ? 1 : 0);
