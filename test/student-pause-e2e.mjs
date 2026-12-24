// اختبار «نخبة» في تقدم الطلاب والإيقاف المؤقت لحسابات الطلاب، بالمتصفح وعلى قاعدة PostgreSQL محلية (كما في test/omr-e2e.mjs).
// التشغيل: PGURL=postgres://postgres@localhost:54329/sbtest PG_MODULE=<مجلد فيه pg> node test/student-pause-e2e.mjs <مجلد الإخراج>
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const { chromium } = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright');
const pg = createRequire(process.env.PG_MODULE + '/')('pg');
const pool = new pg.Pool({ connectionString: process.env.PGURL });
const OUT = process.argv[2] || fs.mkdtempSync(path.join(os.tmpdir(), 'pause-e2e-'));
fs.mkdirSync(OUT, { recursive: true });
let pass = 0, failN = 0; const errors = [];
const ok = (n, v, extra = '') => { v ? pass++ : failN++; console.log(`${v ? 'PASS' : 'FAIL'} ${n}${extra ? ' — ' + extra : ''}`); };
const q = (sql, p) => pool.query(sql, p).then(r => r.rows);
const die = e => { console.log('ERROR', e.message, '| page errors:', errors.join(' | ')); process.exit(1); };
process.on('uncaughtException', die); process.on('unhandledRejection', die);

await q(`delete from revisions where entity = 'students'`);
const [O, T, S1, S2, S3] = [1, 2, 3, 4, 5].map(i => `eeeeeeee-0000-0000-0000-00000000000${i}`), ALL = [O, T, S1, S2, S3];
await q('delete from auth.users where id = any($1)', [ALL]);
await q('insert into auth.users (id, email) select unnest($1::uuid[]), unnest($2::text[])', [ALL, ['pzo', 'pzt', 'pz1', 'pz2', 'pz3'].map(x => x + '@chem21.local')]);
await q(`update public.profiles set role = 'admin', display_name = 'مالك التجربة' where user_id = $1`, [O]);
await q(`update public.profiles set role = 'viewer', display_name = 'معلم التجربة' where user_id = $1`, [T]);
for (const [u, n, r] of [[S1, 'فهد المتميز', 'student'], [S2, 'سعد المبتدئ', 'student'], [S3, 'خالد الموقوف', 'pending']])
  await q(`update public.profiles set role = $3, managed = true, profile_confirmed = true, section = '1', grade = 'ثاني ثانوي', display_name = $2 where user_id = $1`, [u, n, r]);
await q('insert into public.course_enrollments (user_id, course_id) select unnest($1::uuid[]), 1 on conflict do nothing', [[S1, S2, S3]]);
await q('insert into public.teacher_courses (teacher_id, course_id) values ($1, 1)', [T]);
await q('insert into public.teacher_students (teacher_id, student_id) select $1, unnest($2::uuid[])', [T, [S1, S2]]);
await q(`update public.student_pause set active = false, reason = null where id = 1`);
// S1 حلّ 80% من الأسئلة المعتمدة بالضبط، وS2 أقل بسؤال واحد
const ids = (await q(`select q.id from questions q join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id
  where c.course_id = 1 and q.type = 'mcq' and q.status = 'approved' and not q.excluded order by q.id`)).map(r => r.id);
const need = Math.ceil(0.8 * ids.length);
await q(`insert into public.rank_terms (started_at, note) select now() - interval '1 day', 'pause test' where not exists (select 1 from public.rank_terms)`);
for (const [u, n] of [[S1, need], [S2, need - 1]]) {
  const [{ id }] = await q(`insert into public.practice_sessions (user_id, question_ids, total) values ($1, $2, $3) returning id`, [u, ids.slice(0, n), n]);
  await q(`insert into public.practice_answers (session_id, question_id, choice, correct, answered_at) select $1, x.q, 0, x.k % 4 > 0, now() + x.k * interval '10 seconds' from unnest($2::bigint[]) with ordinality x(q, k)`, [id, ids.slice(0, n)]);
}

async function asRole(uid, sql, params) {
  const c = await pool.connect();
  try {
    await c.query('begin'); await c.query(`set local role ${uid ? 'authenticated' : 'anon'}`);
    await c.query(`select set_config('request.jwt.claim.sub', $1, true)`, [uid || '']);
    const r = await c.query(sql, params); await c.query('commit');
    return { data: r.rows[0]?.r ?? null, error: null };
  } catch (e) { await c.query('rollback'); return { data: null, error: { message: e.message, code: e.code } }; } finally { c.release(); }
}
const call = (uid, expr) => asRole(uid, `select to_jsonb(public.${expr}) r`);

// ---------- قاعدة البيانات ----------
const setP = (uid, a, r) => asRole(uid, 'select public.admin_set_student_pause($1, $2) r', [a, r]);
for (const [n, u] of [['teacher', T], ['student', S1], ['anon', null]]) {
  const a = await setP(u, true, 'تجربة سبب'), b = await call(u, 'admin_get_student_pause()');
  ok(`db: ${n} cannot pause or read the pause settings`, !!a.error && !!b.error);
}
ok('db: students cannot read the table directly', !!(await asRole(S1, 'select active r from public.student_pause')).error);
ok('db: a reason is required', /سبب/.test((await setP(O, true, '  ')).error?.message || '') && !(await q('select active from student_pause'))[0].active);
ok('db: a reason over 300 characters is refused', !!(await setP(O, true, 'س'.repeat(301))).error);
const [ses] = await q('select id from practice_sessions where user_id = $1', [S2]);
await setP(O, true, 'فترة الاختبارات');
// كل دالة متاحة للطالب يجب أن تُرفض بالرمز نفسه (تُستخرج من القاعدة نفسها فلا تُنسى دالة جديدة)
const fns = await q(`select p.proname n, (select string_agg('null::' || t::regtype, ', ') from unnest(p.proargtypes) t) a from pg_proc p
  where p.pronamespace = 'public'::regnamespace and p.proname like 'student\\_%' and has_function_privilege('authenticated', p.oid, 'execute') order by 1`);
const open = [];
for (const f of fns) { const r = await call(S1, `${f.n}(${f.a || ''})`).then(x => x, e => ({ error: e })); if (r.error?.code !== 'PT403') open.push(`${f.n}:${r.error?.code || 'ran'}`); }
ok(`db: every student function is refused while paused (${fns.length})`, fns.length >= 20 && !open.length, open.join(' '));
const [{ id: tah } = {}] = await q(`select id from courses where kind = 'tahsili' limit 1`);
if (tah) {
  await q('insert into course_enrollments (user_id, course_id) values ($1, $2) on conflict do nothing', [S1, tah]);
  ok('db: foundation refused while paused', (await call(S1, 'foundation_map(2::smallint)')).error?.code === 'PT403');
}
ok('db: get_me carries the reason for students only', (await call(S1, 'get_me()')).data.paused?.reason === 'فترة الاختبارات' && (await call(T, 'get_me()')).data.paused === null && (await call(S3, 'get_me()')).data.paused === null);
ok('db: staff keep working while paused', !(await call(T, 'teacher_progress(null, 1)')).error && !(await call(O, 'admin_list_students()')).error);
const [{ paused_at: at1 }] = await q('select paused_at from student_pause'); await setP(O, true, 'سبب معدّل');
const [{ paused_at: at2, reason: r2 }] = await q('select paused_at, reason from student_pause');
ok('db: editing the reason keeps the pause time', +at1 === +at2 && r2 === 'سبب معدّل');
await setP(O, false, null); await setP(O, false, null);
ok('db: resume restores students, individually suspended account stays suspended', !(await call(S1, 'student_catalog()')).error && (await q('select role from profiles where user_id = $1', [S3]))[0].role === 'pending' && (await call(S1, 'get_me()')).data.paused === null);
ok('db: practice history untouched', Number((await q('select count(*) n from practice_answers where session_id = $1', [ses.id]))[0].n) === need - 1);
ok('db: log has pause, reason edit and one resume', (await q(`select action from revisions where entity = 'students' and user_id = $1 order by id`, [O])).map(r => r.action).join() === 'pause_all,pause_reason,resume_all');
const ql = (await call(T, 'teacher_training_quality(1)')).data;
ok('db: elite at exactly 80%, not one question below', ql.find(x => x.username === 'pz1').elite === true && ql.find(x => x.username === 'pz2').elite === false, `${need}/${ids.length}`);

// ---------- المتصفح ----------
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml', '.json': 'application/json' };
let noFn = false; // محاكاة قاعدة لم يُنفَّذ فيها الملف بعد
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname.startsWith('/mock/')) {
    let body = ''; for await (const ch of req) body += ch;
    const b = body ? JSON.parse(body) : {}, uid = req.headers.authorization || null; let out;
    if (url.pathname === '/mock/login') { const [r] = await q('select id from auth.users where email = $1', [b.email]); out = r ? { uid: r.id } : { error: { message: 'Invalid login credentials' } }; }
    else {
      const fn = url.pathname.slice('/mock/rpc/'.length);
      if (!/^[a-z_]+$/.test(fn) || fn.startsWith('_') || (noFn && /student_pause/.test(fn))) out = { error: { message: `Could not find the function public.${fn} in the schema cache`, code: 'PGRST202' } };
      else {
        const meta = await q(`select unnest(proargnames) n, unnest(proargtypes::regtype[]::text[]) t from pg_proc where proname = $1 and pronamespace = 'public'::regnamespace`, [fn]);
        const names = Object.keys(b), ty = n => meta.find(r => r.n === n)?.t || 'text';
        out = await asRole(uid, `select to_jsonb(public.${fn}(${names.map((n, i) => `${n} => $${i + 1}::${ty(n)}`).join(', ')})) r`,
          names.map(n => (b[n] !== null && typeof b[n] === 'object' && !/\[\]$/.test(ty(n)) ? JSON.stringify(b[n]) : b[n])));
      }
    }
    res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(out)); return;
  }
  let file = path.join(root, decodeURIComponent(url.pathname));
  if (file.startsWith(root) && fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!file.startsWith(root) || !fs.existsSync(file)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream' }); res.end(fs.readFileSync(file));
});
await new Promise(r => server.listen(0, r));
const BASE = `http://localhost:${server.address().port}/public/`;
const FAKE_SDK = `
const M = location.origin + '/mock';
export function createClient() {
  let token = localStorage.getItem('mocktok');
  const post = (p, b) => fetch(M + p, { method: 'POST', headers: { 'content-type': 'application/json', ...(token ? { authorization: token } : {}) }, body: JSON.stringify(b || {}) }).then(r => r.json());
  return { rpc: (fn, args) => post('/rpc/' + fn, args), auth: {
    signInWithPassword: async ({ email }) => { const r = await post('/login', { email }); if (r.error) return { error: r.error }; token = r.uid; localStorage.setItem('mocktok', token); return { data: {} }; },
    signOut: async () => { token = null; localStorage.removeItem('mocktok'); return {}; } } };
}`;
const browser = await chromium.launch();
async function login(user, opts = {}) {
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2, locale: 'ar', ...opts });
  await ctx.route(/cdn\.jsdelivr\.net/, r => (/supabase-js/.test(r.request().url()) ? r.fulfill({ contentType: 'text/javascript', body: FAKE_SDK, headers: { 'access-control-allow-origin': '*' } }) : r.abort()));
  await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.fulfill({ status: 200, body: '' }));
  const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  p.on('pageerror', e => errors.push(user + ': ' + e.message));
  await p.goto(BASE + '#/'); await p.waitForSelector('#l-user');
  await p.fill('#l-user', user); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]');
  return p;
}
const shot = (p, n) => p.screenshot({ path: path.join(OUT, n + '.png') });
// عزل الاتجاه (public/bidi.js) يضيف علامات غير مرئية
const text = async l => (await l.innerText()).replace(/[\u2066-\u2069]/g, '');
const wide = p => p.evaluate(() => document.documentElement.scrollWidth - innerWidth);

// نخبة: عند المعلم والمالك
for (const [who, u] of [['teacher', 'pzt'], ['owner', 'pzo']]) {
  const p = await login(u); await p.waitForSelector('#logout'); await p.goto(BASE + '#/progress'); await p.waitForSelector('#tp-sec');
  const row = n => p.locator('tr', { hasText: n }).first();
  ok(`${who}: elite badge beside the elite student only`, (await row('فهد المتميز').locator('td').first().locator('.badge.elite').innerText()) === 'نخبة' && (await row('سعد المبتدئ').locator('.badge.elite').count()) === 0);
  await shot(p, 'progress-' + who); await p.context().close();
}

// إجابات S2 السابقة تُنقل إلى تاريخ أقدم حتى لا يبلغ الحد اليومي (400) حين يجيب في المتصفح
await q(`update practice_answers set answered_at = answered_at - interval '30 days' where session_id = $1`, [ses.id]);
// طالب داخل جلسة تدريب، ثم يوقف المالك الحسابات
const st = await login('pz2', { viewport: { width: 390, height: 844 } }); await st.waitForSelector('.st-setup');
await st.locator('.st-ch').first().evaluate(d => { d.open = true; }); await st.locator('[data-lesson]:not([disabled])').first().check(); await st.click('#s-start'); await st.waitForSelector('.st-opt');
const o = await login('pzo'); await o.waitForSelector('#logout'); await o.goto(BASE + '#/students'); await o.waitForSelector('#pz-open');
let dialogs = []; let accept = true; o.on('dialog', d => { dialogs.push(d.message()); accept ? d.accept() : d.dismiss(); });
await o.click('#pz-open'); await o.click('#pz-go');
ok('owner: empty reason is stopped before confirming', !dialogs.length && !(await q('select active from student_pause'))[0].active);
const REASON = 'اختبارات نهاية الفصل <b>النهائية</b>، ونعود يوم الأحد';
await o.click('.pz-quick [data-r="فترة الاختبارات"]'); ok('owner: quick reason fills the field', (await o.inputValue('#pz-reason')) === 'فترة الاختبارات');
await o.fill('#pz-reason', REASON); await shot(o, 'pause-form');
accept = false; await o.click('#pz-go'); ok('owner: cancelling the confirmation changes nothing', dialogs[0]?.includes(REASON) && !(await q('select active from student_pause'))[0].active);
accept = true; await o.click('#pz-go'); await o.waitForSelector('#pz-resume');
ok('owner: card shows paused with the reason as plain text', (await text(o.locator('#pause-card'))).includes(REASON)); await shot(o, 'pause-on');

await st.locator('.st-opt').first().click(); await st.waitForSelector('.st-paused');
ok('student with an open session: next answer shows the reason screen', (await text(st.locator('.st-paused'))).includes(REASON) && (await st.locator('.toast.error').count()) === 0);
ok('student: no menu and no sideways scroll on a phone', !(await st.locator('.topbar').isVisible()) && (await wide(st)) <= 0); await shot(st, 'student-paused-phone');
await st.click('#pz-retry'); await st.waitForSelector('.toast:has-text("ما زالت")');
ok('student: checking while still paused stays on the screen', (await st.locator('.st-paused').count()) === 1);
const s1 = await login('pz1', { colorScheme: 'dark' }); await s1.waitForSelector('.st-paused');
ok('student logging in while paused sees the reason', (await text(s1.locator('.st-paused'))).includes(REASON)); await shot(s1, 'student-paused-dark');
await s1.reload(); await s1.waitForSelector('.st-paused'); await s1.goto(BASE + '#/rank'); await s1.waitForTimeout(300);
ok('student: reload or another address does not get around it', (await s1.locator('.st-paused').count()) === 1);
const t = await login('pzt'); await t.waitForSelector('#logout'); ok('teacher: not affected by the pause', (await t.locator('.st-paused').count()) === 0);
await t.goto(BASE + '#/students'); await t.waitForTimeout(500); ok('teacher: no pause card', (await t.locator('#pause-card').count()) === 0);

await o.click('#pz-open'); await o.fill('#pz-reason', 'سبب جديد للجميع'); await o.click('#pz-go'); await o.waitForFunction(() => document.querySelector('#pause-card .notice')?.innerText.includes('سبب جديد'));
await st.click('#pz-retry'); await st.waitForFunction(() => document.querySelector('.st-paused')?.innerText.includes('سبب جديد')); ok('student: sees the edited reason', true);
await o.click('#pz-resume'); await o.waitForFunction(() => !document.querySelector('#pz-resume')); ok('owner: resume returns the card to normal', (await q('select active from student_pause'))[0].active === false);
await st.click('#pz-retry'); await st.waitForSelector('.st-opt:not([disabled])');
ok('student: returns to the same open session after resume', (await st.locator('.st-paused').count()) === 0 && (await st.locator('.topbar').isVisible()));
const saved = async () => Number((await q('select count(*) n from practice_answers a join practice_sessions x on x.id = a.session_id where x.user_id = $1 and x.id <> $2', [S2, ses.id]))[0].n);
const before = await saved(); await st.locator('.st-opt').first().click(); await st.waitForSelector('.st-opt.right, .st-opt.wrong, .st-opt.ok, .st-opt.bad, .toast.error');
ok('student: the answer refused during the pause was not saved, and the new one is', before === 0 && (await saved()) === 1 && (await st.locator('.toast.error').count()) === 0, `${before} → ${await saved()}`);
await s1.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await s1.waitForFunction(() => !document.querySelector('.st-paused')); ok('student: returning to the tab is enough after resume', true);
await o.setViewportSize({ width: 390, height: 844 }); await o.click('#pz-open'); ok('owner: card fits a phone', (await o.locator('#pause-card').evaluate(e => e.scrollWidth - e.clientWidth)) <= 0); await shot(o, 'pause-phone');
noFn = true; await o.reload(); await o.waitForSelector('#pause-card .notice');
ok('owner: before the SQL file is run, the card names it and the page works', (await o.locator('#pause-card').innerText()).includes('student-pause-2026-12-24.sql') && (await o.locator('.as-table').count()) === 1);
ok('no page errors', !errors.length, errors.join(' | '));

await browser.close(); server.close(); await q('delete from auth.users where id = any($1)', [ALL]);
await pool.end(); console.log(`\n${pass}/${pass + failN} passed`); process.exit(failN ? 1 : 0);
