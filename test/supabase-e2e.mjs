// اختبار وضع Supabase بالمتصفح دون اتصال بالإنترنت: قاعدة PostgreSQL محلية عليها supabase/schema.sql وملفات البيانات،
// ومحاكي بسيط لمكتبة supabase-js ينفّذ كل استدعاء بدور anon أو authenticated كما في Supabase (فتُختبر سياسات RLS والدوال المحمية فعليًا).
// التشغيل: PGURL=postgres://postgres@localhost:54329/sbtest PG_MODULE=<مسار وحدة pg> node test/supabase-e2e.mjs <مجلد الإخراج>
// (ومعها XLSX_MODULE=<مجلد فيه حزمة xlsx>، وKATEX_DIR=<مجلد dist لحزمة katex> إن لم تكن katex بجوار وحدة pg)
// تجهيز القاعدة: bash test/e2e-db.sh <رابط الخادم> <اسم القاعدة>، أو يدويًا: قاعدة فارغة فيها مخطط auth مبسّط (auth.users و auth.uid()) والدوران anon و authenticated، ثم schema.sql ثم supabase/seed/*.sql وsupabase/seed-tahsili/*.sql (دون بقية المقررات: الفحوص تتوقعها فارغة).
// E2E_PORT منفذ خادم الاختبار (8766 افتراضيًا). تُعاد القاعدة من جديد قبل كل تشغيل.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { subjectsSteps } from './subjects-e2e-steps.mjs';
import { subjectsP4Steps } from './subjects-p4-e2e-steps.mjs';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(execSync('npm root -g').toString().trim() + '/');
const { chromium } = require('playwright');
const pg = createRequire(process.env.PG_MODULE + '/')('pg');
const pool = new pg.Pool({ connectionString: process.env.PGURL });
const OUT = process.argv[2] || '.', PORT = Number(process.env.E2E_PORT || 8766);
// دالة الحافة admin-users تُختبر بمنطقها الحقيقي مع بدائل محلية لعمليات Supabase Auth.
const fnTmp = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'fn-')), 'admin-users.mjs');
fs.copyFileSync(path.join(root, 'supabase/functions/admin-users/index.ts'), fnTmp);
const adminUsers = await import(fnTmp);
// بدائل محلية: ما يمر بتوكن المستدعي يُنفذ بدوره الحقيقي (asRole) كما في Supabase.
const fnDeps = {
  setEmail: async (id, email) => {
    if ((await pool.query('select 1 from auth.users where email = $1', [email])).rowCount) return { error: 'User already registered' };
    await pool.query('update auth.users set email = $2 where id = $1', [id, email]); return {};
  },
  deleteUser: async id => { await pool.query('delete from auth.users where id = $1', [id]); return {}; },
  callerRole: async jwt => { const r = await asRole(jwt, 'select to_jsonb(public.get_me()) r'); return r.error ? { error: r.error.message } : { role: r.data?.role || null }; },
  initStudent: async (jwt, id, { name, section, grade }) => { const r = await asRole(jwt, 'select to_jsonb(public.admin_init_student($1, $2, $3, $4)) r', [id, name, section || null, grade || null]); return r.error ? { error: r.error.message } : {}; },
  initStaff: async (jwt, id, { name, role }) => { const r = await asRole(jwt, 'select to_jsonb(public.admin_init_staff($1, $2, $3)) r', [id, name, role]); return r.error ? { error: r.error.message } : {}; },
  canManage: async (jwt, id) => (await asRole(jwt, 'select to_jsonb(public.admin_can_manage($1)) r', [id])).data === true,
  createUser: async ({ email }) => {
    if ((await pool.query('select 1 from auth.users where email = $1', [email])).rowCount) return { error: 'User already registered' };
    return { id: (await pool.query('insert into auth.users (email) values ($1) returning id', [email])).rows[0].id };
  },
  setPassword: async () => ({}),
};
const SDK = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/+esm';

// مستخدمان تجريبيان: مراجع ومعلم (بلا كلمات مرور: المحاكي لا يختبر Supabase Auth نفسه بل الأدوار والسياسات).
await pool.query(`insert into auth.users (id, email) values ('11111111-1111-1111-1111-111111111111','rev@x.com'),('22222222-2222-2222-2222-222222222222','view@chem21.local') on conflict do nothing`);
await pool.query(`update public.profiles set role='reviewer', display_name='عبدالله حمدي' where email='rev@x.com'`);
await pool.query(`update public.profiles set role='viewer' where email='view@chem21.local'`);
await pool.query(`delete from public.teacher_courses; delete from public.teacher_students`);
await pool.query(`insert into public.teacher_courses (teacher_id, course_id) select user_id, 1 from public.profiles where email='view@chem21.local'`);
await pool.query(`insert into auth.users (id, email) values ('55555555-5555-5555-5555-555555555555','owner@chem21.local') on conflict do nothing`);
await pool.query(`update public.profiles set role='admin', display_name='مالك المشروع' where email='owner@chem21.local'`);
await pool.query(`delete from auth.users where email in ('st2test@chem21.local', 'deltest@chem21.local', 'deltest2@chem21.local') or email like 'st_____@chem21.local' or email like 'bulk_@chem21.local'`);
await pool.query('delete from public.review_notes');
await pool.query(`insert into auth.users (id, email) values ('33333333-3333-3333-3333-333333333333','new@x.com') on conflict do nothing`);

async function asRole(uid, sql, params) {
  const c = await pool.connect();
  try {
    await c.query('begin');
    await c.query(`set local role ${uid ? 'authenticated' : 'anon'}`);
    await c.query(`select set_config('request.jwt.claim.sub', $1, true)`, [uid || '']);
    const r = await c.query(sql, params);
    await c.query('commit');
    return { data: r.rows[0]?.r ?? null, error: null };
  } catch (e) {
    await c.query('rollback');
    return { data: null, error: { message: e.message, code: e.code } };
  } finally { c.release(); }
}

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml', '.json': 'application/json' };
const FAIL = {}; // حقن أخطاء مؤقتة (ازدحام) لاختبار أن الطالب لا يُخرَج
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname.startsWith('/mock/')) {
    let body = ''; for await (const ch of req) body += ch;
    const b = body ? JSON.parse(body) : {};
    const uid = req.headers.authorization || null;
    let out;
    if (url.pathname === '/mock/login') {
      const r = await pool.query('select id from auth.users where email = $1', [b.email]);
      out = r.rows[0] ? { uid: r.rows[0].id } : { error: { message: 'Invalid login credentials' } };
    } else if (url.pathname.startsWith('/mock/functions/')) {
      out = await adminUsers.handle(b, uid, fnDeps);
    } else if (url.pathname === '/mock/q') {
      out = await asRole(uid, `select jsonb_build_object('objective_id', q.objective_id, 'objectives', jsonb_build_object('code', o.code)) r
        from public.questions q join public.objectives o on o.id = q.objective_id where q.id = $1`, [b.v]);
    } else {
      const fn = url.pathname.slice('/mock/rpc/'.length);
      if (FAIL[fn] > 0) { FAIL[fn]--; out = { error: { message: 'canceling statement due to statement timeout', code: '57014' } }; }
      else if (!/^[a-z_]+$/.test(fn) || fn.startsWith('_')) out = { error: { message: 'not found', code: '42883' } };
      else {
        const meta = await pool.query(`select unnest(proargnames) n, unnest(proargtypes::regtype[]::text[]) t from pg_proc where proname = $1 and pronamespace = 'public'::regnamespace`, [fn]);
        const names = Object.keys(b);
        const args = names.map((n, i) => `${n} => $${i + 1}::${meta.rows.find(r => r.n === n)?.t || 'text'}`);
        // مصفوفات PostgreSQL (uuid[] و text[]) تُمرَّر مصفوفة كما يفعل PostgREST؛ وبقية الكائنات JSON
        const isArr = n => /\[\]$/.test(meta.rows.find(r => r.n === n)?.t || '');
        out = await asRole(uid, `select to_jsonb(public.${fn}(${args.join(', ')})) r`,
          names.map(n => b[n] !== null && typeof b[n] === 'object' && !isArr(n) ? JSON.stringify(b[n]) : b[n]));
      }
    }
    res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(out)); return;
  }
  // الملفات الثابتة كما على GitHub Pages: لا يوجد api/ فتنتقل الواجهة إلى Supabase.
  const file = path.join(root, decodeURIComponent(url.pathname.replace(/^\/Bank\//, '/')));
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    const idx = path.join(file, 'index.html');
    if (fs.existsSync(idx)) { res.writeHead(200, { 'content-type': 'text/html' }); res.end(fs.readFileSync(idx)); return; }
    res.writeHead(404, { 'content-type': 'text/html' }); res.end('<h1>404</h1>'); return;
  }
  res.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream' }); res.end(fs.readFileSync(file));
}).listen(PORT);

const FAKE_SDK = `
const M = location.origin + '/mock';
export function createClient() {
  let token = localStorage.getItem('mocktok');
  const post = (p, b) => fetch(M + p, { method: 'POST', headers: { 'content-type': 'application/json', ...(token ? { authorization: token } : {}) }, body: JSON.stringify(b || {}) }).then(r => r.json());
  return {
    rpc: (fn, args) => post('/rpc/' + fn, args),
    auth: {
      signInWithPassword: async ({ email }) => { const r = await post('/login', { email }); if (r.error) return { error: r.error }; token = r.uid; localStorage.setItem('mocktok', token); return { data: {} }; },
      signOut: async () => { token = null; localStorage.removeItem('mocktok'); return {}; },
    },
    from: t => ({ select: () => ({ eq: (c, v) => ({ single: () => post('/q', { t, c, v }) }) }) }),
    functions: { invoke: async (name, { body }) => { const r = await post('/functions/' + name, body);
      return r.status >= 400 ? { data: null, error: { message: 'FunctionsHttpError', context: { json: async () => r.body } } } : { data: r.body, error: null }; } },
  };
}`;

const browser = await chromium.launch();
const results = [], errors = [];
// موضع التوقف: الرسالة والمحدد المنتظر وسطر ملف الاختبار
const why = e => [e.message.split('\n')[0], (e.message.match(/waiting for [^\n\u001b]*/) || [''])[0], (e.stack.match(/[\w-]+\.mjs:\d+/) || [''])[0]].filter(Boolean).join(' | ');
const ok = (n, v, extra = '') => results.push(`${v ? 'PASS' : 'FAIL'} ${n} ${extra}`);
const ctx = await browser.newContext({ viewport: { width: Number(process.env.E2E_WIDTH || 1280), height: 900 }, locale: 'ar', acceptDownloads: true, deviceScaleFactor: Number(process.env.SHOT_SCALE || 1), colorScheme: process.env.E2E_DARK ? 'dark' : 'light' });
await ctx.route('https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js', r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(process.env.XLSX_MODULE + '/xlsx/dist/xlsx.full.min.js', 'utf8') }));
// KaTeX (لأسئلة التحصيلي ذات الصيغ) من نسخة محلية: KATEX_DIR أو حزمة katex بجوار وحدة pg
const KATEX_DIR = process.env.KATEX_DIR || path.join(path.dirname(createRequire(process.env.PG_MODULE + '/').resolve('katex/package.json')), 'dist');
await ctx.route('https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/**', r => r.fulfill({ path: path.join(KATEX_DIR, r.request().url().split('/dist/')[1]), headers: { 'access-control-allow-origin': '*' } }));
await ctx.route(SDK, r => r.fulfill({ contentType: 'text/javascript', body: FAKE_SDK, headers: { 'access-control-allow-origin': '*' } }));
if (!process.env.ALLOW_FONTS) await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
// عزل الاتجاه (public/bidi.js) يضيف علامات غير مرئية داخل النص؛ تُعطَّل هنا لأن الاختبار يقارن النص حرفيًا
await ctx.addInitScript(() => { window.__ITQAN_NO_BIDI = true; });
const p = await ctx.newPage();
// عناصر القائمة داخل القائمة الجانبية (مغلقة افتراضيًا): المعتبر أنها غير مخفية للدور
const navShown = nav => p.$$eval(`.nav a[data-nav="${nav}"]`, as => as.some(a => !a.hidden));
p.on('pageerror', e => errors.push('pageerror: ' + e.message));
p.on('console', m => { if (m.type() === 'error' && !/fonts|ERR_FAILED|404/.test(m.text())) errors.push('console: ' + m.text()); });
const BASE = `http://${process.env.E2E_HOST || 'localhost'}:${PORT}/Bank/public/`;
const Q2 = sel => p.locator('#mcq-list .q').nth(1).locator(sel);

try {
// الزائر: لا يرى إلا صفحة الدخول، وقاعدة البيانات ترفض طلباته مباشرة
await p.goto(BASE + '#/'); await p.waitForSelector('#l-user');
ok('anon: login page first, header hidden', !(await p.locator('.topbar').isVisible()) && !(await p.locator('.kpi').count()));
ok('login form: username + password + logo', (await p.locator('label[for="l-user"]').innerText()).includes('اسم المستخدم') && await p.locator('.login-logo:visible').first().evaluate(i => i.complete && i.naturalWidth > 0));
ok('footer: copyright', (await p.locator('.footer').innerText()).includes('برمجة وتطوير الأستاذ عبدالله حمدي'));
await p.screenshot({ path: `${OUT}/supa-login.png` });
await p.goto(BASE + '#/bank'); await p.waitForSelector('#l-user');
ok('anon: deep link still shows login only', !(await p.locator('.q').count()));
const direct = await p.evaluate(async () => Promise.all(['get_bank', 'get_stats', 'get_chapters'].map(fn =>
  fetch(location.origin + '/mock/rpc/' + fn, { method: 'POST', headers: { 'content-type': 'application/json' }, body: '{}' }).then(r => r.json()))));
ok('anon: database refuses direct reads', direct.every(r => r.error && !r.data), JSON.stringify(direct.map(r => r.error?.code)));

// حساب جديد لم يفعّله المشرف: رسالة انتظار فقط
await p.fill('#l-user', 'new@x.com'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]');
ok('pending: awaiting activation page', await p.locator('h1', { hasText: 'بانتظار التفعيل' }).waitFor({ timeout: 5000 }).then(() => true, () => false));
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForTimeout(800);
ok('pending: no content', !(await p.locator('.q').count()) && !(await p.locator('.topbar').isVisible()));
await p.click('#p-out'); await p.waitForSelector('#l-user');

// المعلم: يرى المحتوى والإجابات ولا يرى أدوات المراجعة
await p.fill('#l-user', 'view'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]');
// رئيسية المعلم «يومي»: مقرراته المسندة المتاحة فقط
await p.waitForSelector('.th-courses');
ok('viewer: header visible after login', await p.locator('.topbar').isVisible());
const courseCards = await p.$$eval('.th-courses li', ls => ls.map(l => l.querySelector('b').textContent + ':' + (l.querySelector('[data-course]') ? 'open' : 'locked')));
ok('courses: scoped teacher sees only the assigned ready course (2-1)', JSON.stringify(courseCards) === JSON.stringify(['كيمياء 2-1:open']), JSON.stringify(courseCards));
ok('courses: header line shows chosen course', (await p.locator('#brand-sub').innerText()).includes('كيمياء 2-1 · الصف الثاني الثانوي · الفصل الدراسي الأول'));
await p.screenshot({ path: `${OUT}/courses.png`, fullPage: true });
await p.locator('.th-courses [data-course="1"]').first().click();
await p.waitForSelector('.kpi .value');
ok('courses: card opens course home', (await p.evaluate(() => location.hash)) === '#/course');
ok('term: textbook, not memo (home)', !/مذكر/.test(await p.locator('main').innerText()));
ok('no «مسارات» on home', !/مسارات/.test(await p.locator('main').innerText()));
ok('home: term 1448', (await p.locator('main').innerText()).includes('الفصل الدراسي الأول 1448هـ'));
ok('viewer: stats show 2580 questions', /2580|2,580/.test(await p.locator('main').innerText()));
await p.screenshot({ path: `${OUT}/supa-home.png` });
await p.goto(BASE + '#/chapter/4'); await p.waitForSelector('.obj-list');
ok('viewer: chapter 4 has 5 lessons', (await p.locator('section.lesson').count()) === 5);
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForSelector('#mcq-list .q');
ok('term: textbook, not memo (objective page)', !/مذكر/.test(await p.locator('main').innerText()) && (await p.locator('main').innerText()).includes('الكتاب المدرسي'));
ok('viewer: 7 mcq + 3 essay', (await p.locator('#mcq-list .q').count()) === 7 && (await p.locator('#essay-section .q').count()) === 3);
await p.locator('[data-mode="practice"]').click(); await p.waitForTimeout(300);
await Q2('[data-choose]').nth(0).click();
ok('viewer: practice check via RPC', await Q2('.notice').waitFor({ timeout: 4000 }).then(() => true, () => false));
// المعلم (الخيار ب): الأهداف وأسئلتها دون إجابات، ولا وضع مراجعة، ولا صفحة بنك
ok('viewer: neutral wording on the objective page (no AI/draft/auto-review labels)', !/مولد|ذكاء اصطناعي|مراجعة آلية|المراجعة الآلية|بشري/.test(await p.locator('main').innerText()));
ok('viewer: objective page without answers or review mode', (await p.locator('[data-mode="review"], .answer, .q-tools, [data-print]').count()) === 0);
const vObj = await p.evaluate(async () => (await fetch(location.origin + '/mock/rpc/get_objective', { method: 'POST',
  headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: JSON.stringify({ p_code: 'C1-L1-O14' }) })).json());
ok('viewer: database withholds objective answers', vObj.data?.answersIncluded === false && !vObj.data.questions.some(q => 'correctIndex' in q || 'modelAnswer' in q));
ok('viewer: no bank in menu', !(await navShown('bank')));
await p.goto(BASE + '#/bank'); await p.waitForTimeout(600);
ok('viewer: bank page unavailable', (await p.locator('main').innerText()).includes('غير متاحة لدورك'));
const vBank = await p.evaluate(async () => (await fetch(location.origin + '/mock/rpc/get_bank', { method: 'POST',
  headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: '{}' })).json());
ok('viewer: database returns the bank without answers', vBank.data?.length === 2580 && !vBank.data.some(q => 'correctIndex' in q || 'modelAnswer' in q));
{ const call = (fn, body) => p.evaluate(async ([fn, body]) => (await fetch(location.origin + '/mock/rpc/' + fn, { method: 'POST',
    headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: JSON.stringify(body) })).json(), [fn, body]);
  const [c4, b4, o4, s4] = [await call('get_chapters', { p_course: 4 }), await call('get_bank', { f: { course: 4 } }), await call('get_objective', { p_code: 'K3-C1-L1-O01' }), await call('get_stats', { p_course: 4 })];
  ok('scoped teacher: database refuses other courses (chapters, bank, objective, stats)', [c4, b4, s4].every(r => r.error && /غير متاح/.test(r.error.message)) && !!o4.error, JSON.stringify([c4.error?.code, b4.error?.code, o4.error?.code, s4.error?.code]));
  const crs = await call('get_courses', {});
  ok('scoped teacher: get_courses lists only the assigned course', crs.data?.length === 1 && crs.data[0].id === 1, JSON.stringify(crs.data?.map(c => c.id))); }
await p.goto(BASE + '#/exam'); await p.waitForSelector('#x-build', { timeout: 20000 });
await p.click('#x-build'); await p.waitForSelector('.paper');
{ const opts = await p.$$eval('#x-setup select, select', ss => ss.flatMap(s => [...s.options].map(o => o.textContent)));
  ok('exam lists: no «مسارات», no third term, three secondary grades', !opts.some(t => /مسارات|الفصل الدراسي الثالث|السنة المشتركة/.test(t))
    && ['الأول الثانوي', 'الثاني الثانوي', 'الثالث الثانوي'].every(g => opts.includes(g))); }
ok('viewer: exam builder builds from Supabase bank', (await p.locator('.set-student .paper').count()) >= 1);
ok('viewer: answer key fetched for the exam questions only', /[أبج]/.test(await p.locator('.set-key .answer-grid.key').first().innerText())
  && !(await p.locator('.set-key .answer-grid.key').first().innerText()).includes('؟'));
await p.click('#logout'); await p.waitForSelector('#l-user');
ok('logout returns to login', !(await p.locator('.topbar').isVisible()));

// المراجع
await p.fill('#l-user', 'nobody@x.com'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]');
ok('wrong login rejected', await p.locator('.toast.error').waitFor({ timeout: 3000 }).then(() => true, () => false));
await p.fill('#l-user', 'rev@x.com'); await p.click('button[type=submit]');
await p.waitForSelector('#logout');
ok('reviewer: name shown', (await p.locator('#userbox').innerText()).includes('عبدالله حمدي'));
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForSelector('#mcq-list .q');
await p.locator('[data-mode="review"]').click(); await p.waitForSelector('.q-tools');
ok('reviewer: answers visible', (await p.locator('#mcq-list .answer:visible').count()) === 7);
{ const t = await p.locator('main').innerText(); ok('refs: no page numbers or worksheet labels', !/ص\s*\d|ورقة/.test(t) && t.includes('المرجع: الكتاب المدرسي —'), (t.match(/المرجع:[^\n]*/) || [''])[0]); }
ok('reviewer: questions approved by owner decision', (await p.locator('#mcq-list .badge.ok').count()) === 7);
// المراجع العلمي: يعتمد ويعيد ويكتب ملاحظات، ولا يعدّل نص المحتوى
ok('reviewer: no edit/duplicate/exclude/add buttons', (await p.locator('[data-qedit], [data-qdup], [data-qexclude], [data-add], #approved-text, #save-counts').count()) === 0);
const revEdit = await p.evaluate(async () => (await fetch(location.origin + '/mock/rpc/exclude_question', { method: 'POST',
  headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: JSON.stringify({ p_id: 1, p_excluded: true, p_note: 'x' }) })).json());
ok('reviewer: database rejects content edits', !!revEdit.error && /لمالك المشروع/.test(revEdit.error.message || ''), JSON.stringify(revEdit).slice(0, 160));
await p.locator('[data-qnote]').nth(1).click(); await p.waitForSelector('#nd-body');
await p.fill('#nd-body', 'البديل الثاني يحتاج صياغة أدق للوحدة');
await p.click('#nd-save');
ok('reviewer: note on question saved', await p.locator('#notes-card .note', { hasText: 'صياغة أدق للوحدة' }).waitFor({ timeout: 5000 }).then(() => true, () => false));
await p.selectOption('#n-target', 'objective:'); await p.fill('#n-body', 'يقترح المراجع تحديد السلوك في صياغة الهدف');
await p.click('#n-save');
ok('reviewer: note on objective saved', await p.locator('#notes-card .note', { hasText: 'تحديد السلوك' }).waitFor({ timeout: 5000 }).then(() => true, () => false));
await p.locator('[data-qstatus$=":in_review"]').nth(1).click();
ok('reviewer: status -> in_review', await Q2('.badge.warn', { hasText: 'قيد المراجعة' }).waitFor({ timeout: 4000 }).then(() => true, () => false));
await p.locator('[data-qstatus$=":approved"]').nth(1).click(); await p.waitForTimeout(800);
ok('reviewer: re-approve', (await Q2('.badge.ok').count()) >= 1);
await p.click('[data-review="approve"]'); await p.waitForTimeout(800);
ok('objective approved', (await p.locator('.hero .badge.ok', { hasText: 'معتمد' }).count()) === 1);
await p.goto(BASE + '#/reports'); await p.waitForSelector('#revs table', { timeout: 8000 });
ok('dashboard (reviewer): revisions list + open notes', (await p.locator('#revs tbody tr').count()) >= 3 && (await p.locator('.d-big').innerText()).trim() === '2');
ok('dashboard: bank charts rendered', (await p.locator('.d-stack .d-seg').count()) === 3 && (await p.locator('.d-bars').count()) >= 1);
await p.screenshot({ path: `${OUT}/dashboard.png`, fullPage: true });
await p.goto(BASE + '#/notes'); await p.waitForSelector('.notes .note');
ok('reviewer: notes page lists open notes, no resolve button', (await p.locator('.notes .note').count()) === 2 && (await p.locator('[data-nresolve]').count()) === 0);
await p.goto(BASE + '#/bank'); await p.waitForSelector('[data-export]', { timeout: 15000 });
const [dl] = await Promise.all([p.waitForEvent('download'), p.click('[data-export="questions"]')]);
const csv = fs.readFileSync(await dl.path(), 'utf8');
ok('export questions CSV (client-side, BOM, 2581 lines)', csv.charCodeAt(0) === 0xfeff && csv.trim().split('\r\n').length === 2581, `lines=${csv.trim().split('\r\n').length}`);
const [dl2] = await Promise.all([p.waitForEvent('download'), p.click('[data-export="objectives"]')]);
ok('export objectives CSV', fs.readFileSync(await dl2.path(), 'utf8').trim().split('\r\n').length === 259);

// ---------- حساب الطالب ----------
await p.click('#logout'); await p.waitForSelector('#l-user');
await p.fill('#l-user', 'owner'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]'); await p.waitForSelector('#logout');
ok('admin: students nav visible', await navShown('students'));
{ // على الحاسب القائمة ثابتة بجانب المحتوى؛ ودون 1024px منزلقة: مغلقة، تُفتح بزر الثلاث شرطات، والاختيار ينقل ويغلقها، وEsc يغلقها
  const back = await p.evaluate(() => location.hash);
  ok('sidebar: fixed beside the content on desktop, no menu button', await p.locator('[data-nav="students"]').isVisible() && !(await p.locator('#menu-btn').isVisible()));
  const desk = p.viewportSize(); await p.setViewportSize({ width: 820, height: 1180 });
  await p.waitForSelector('#menu-btn', { state: 'visible' }); await p.waitForTimeout(300);
  ok('drawer: closed by default', !(await p.locator('[data-nav="students"]').isVisible()));
  await p.click('#menu-btn');
  await p.waitForSelector('.drawer.open [data-nav="students"]', { state: 'visible' });
  ok('drawer: opens from the menu button', await p.getAttribute('#menu-btn', 'aria-expanded') === 'true');
  await p.click('.drawer.open [data-nav="students"]');
  await p.waitForFunction(() => location.hash === '#/students' && !document.querySelector('.drawer.open'));
  ok('drawer: choosing a section navigates and closes', await p.getAttribute('#menu-btn', 'aria-expanded') === 'false');
  await p.click('#menu-btn'); await p.waitForSelector('.drawer.open');
  ok('drawer: current section highlighted', await p.$eval('.drawer [data-nav="students"]', a => a.classList.contains('active')));
  await p.keyboard.press('Escape');
  await p.waitForFunction(() => !document.querySelector('.drawer.open'));
  ok('drawer: Esc closes', true);
  await p.setViewportSize(desk);
  await p.evaluate(h => { location.hash = h; }, back || '#/');
}
// مالك المشروع: يفتح المقرر «قيد الإعداد» ليتابعه، والتبديل بين المقررات يغيّر البنك والترويسة
// رئيسية المالك «المواد» (2026-11-15): المقررات في صفحة المادة، والتحصيلي في «برامج مشتركة»
await p.goto(BASE + '#/'); await p.waitForSelector('.scard');
ok('owner: shared programme (tahsili, preparing) openable from «المواد»', (await p.locator('.program [data-course="5"]').count()) === 1);
await p.goto(BASE + '#/subject/chem'); await p.waitForSelector('.crow');
// قيد الإعداد: كيمياء 1 و2-2 و3
ok('owner: preparing courses openable', (await p.locator('.crow:has(.badge.warn) [data-course]').count()) === 3);
await p.locator('[data-course="3"]').click(); await p.waitForSelector('.notice.warn');
ok('owner: 2-2 home shows preparing notice + header', (await p.locator('main').innerText()).includes('قيد الإعداد') && (await p.locator('#brand-sub').innerText()).includes('كيمياء 2-2 · الصف الثاني الثانوي · الفصل الدراسي الثاني'));
await p.goto(BASE + '#/bank'); await p.waitForSelector('#bank-count');
ok('owner: 2-2 bank is empty', (await p.locator('#bank-count').innerText()).trim().startsWith('0'));
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForSelector('#mcq-list .q');
ok('objective link switches back to its course', (await p.locator('#brand-sub').innerText()).includes('كيمياء 2-1'));
// التحصيلي اختيار من متعدد فقط: لا قسم مقالي ولا عدد مطلوب له ولا مرشح «مقالي» في البنك، وقاعدة البيانات ترفض السؤال المقالي
await p.goto(BASE + '#/objective/T-S2-U03-T01'); await p.locator('main', { hasText: 'T-S2-U03-T01' }).waitFor(); await p.waitForSelector('#mcq-list .q');
ok('tahsili: topic page has no essay section', !(await p.locator('#essay-section').count()) && !(await p.locator('[data-add="essay"]').count()));
await p.goto(BASE + '#/bank'); await p.waitForSelector('#bank-count');
ok('tahsili: bank has no question-type filter', !(await p.locator('#f-type').count()) && !(await p.locator('#bank-count').innerText()).trim().startsWith('0'));
const essayTahsili = await asRole('55555555-5555-5555-5555-555555555555', `select public.create_question('T-S2-U03-T01', 'essay', '{"stem":"اشرح تركيب الذرة بالتفصيل","model_answer":"…","thinking_level":"فهم","difficulty":"سهل"}'::jsonb) r`);
ok('tahsili: database refuses essay questions', String(essayTahsili.error?.message || '').includes('اختيار من متعدد فقط'), essayTahsili.error?.message);
ok('tahsili: topics require no essays', (await pool.query(`select count(*)::int n from public.objectives where id between 5000000 and 5999999 and required_essay <> 0`)).rows[0].n === 0);
// قياس الأثر: المالك ينشئ دراسة ويرفع درجات القبلي والبعدي (ملف CSV بدرجة كل سؤال)، فتظهر النتائج؛ والمدير لا يرى الأسماء
{
  // العودة إلى مقرر كيمياء 2-1 (الفحص السابق فتح مقرر التحصيلي)
  await p.goto(BASE + '#/objective/C1-L1-O14'); await p.locator('#brand-sub', { hasText: 'كيمياء 2-1' }).waitFor();
  await p.goto(BASE + '#/impact'); await p.locator('main', { hasText: 'قياس الأثر' }).waitFor();
  ok('impact: section opens with empty state', (await p.locator('main').innerText()).includes('لا توجد دراسات أثر بعد'));
  await p.click('a[href="#/impact/new"]'); await p.waitForSelector('#imp-form');
  const objs = (await pool.query(`select o.code from objectives o join lessons l on l.id = o.lesson_id join chapters c on c.id = l.chapter_id where c.course_id = 1 order by o.id limit 2`)).rows.map(r => r.code);
  await p.fill('#imp-title', 'دراسة تجريبية'); await p.fill('#imp-pre', '2020-01-01'); await p.fill('#imp-post', '2099-01-01');
  await p.fill('#imp-premax', '4'); await p.fill('#imp-postmax', '4'); await p.fill('#imp-n', '4');
  for (let i = 0; i < 4; i++) await p.locator('.imp-iobj').nth(i).fill(objs[i % 2]);
  await p.click('#imp-form button[type="submit"]'); await p.waitForSelector('[data-up="pre"]', { state: 'attached' });
  ok('impact: study created and opens data tab', (await p.locator('main').innerText()).includes('الطلاب ودرجاتهم'));
  // 12 طالبًا مؤقتًا في المقرر (يُحذفون في نهاية الفحص)
  for (let i = 1; i <= 12; i++) {
    const em = `impst${String(i).padStart(2, '0')}@chem21.local`;
    const { rows: [u] } = await pool.query(`insert into auth.users (email) values ($1) on conflict (email) do update set email = excluded.email returning id`, [em]);
    await pool.query(`update public.profiles set role = 'student', managed = true, section = $2, display_name = $3 where user_id = $1`, [u.id, i % 2 ? '2/1' : '2/2', 'طالب أثر ' + i]);
    await pool.query(`insert into public.course_enrollments (user_id, course_id) values ($1, 1) on conflict do nothing`, [u.id]);
  }
  const roster = (await pool.query(`select split_part(u.email, '@', 1) un from course_enrollments e join profiles pr on pr.user_id = e.user_id and pr.role = 'student'
    join auth.users u on u.id = e.user_id where e.course_id = 1 order by un`)).rows.map(r => r.un);
  await p.reload(); await p.waitForSelector('[data-up="pre"]', { state: 'attached' });
  const csv = (fn) => 'الاسم,اسم المستخدم,الشعبة,س1,س2,س3,س4,المجموع\n' + roster.map((u, i) => `,${u},,${fn(i).join(',')},`).join('\n');
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'imp-'));
  fs.writeFileSync(path.join(tmp, 'pre.csv'), csv(i => [i % 2, 0, (i >> 1) % 2, 0]));
  fs.writeFileSync(path.join(tmp, 'post.csv'), csv(i => [1, i % 3 ? 1 : 0, 1, i % 2]) + '\n,nobody-x,,1,1,1,1,');
  await p.setInputFiles('[data-up="pre"]', path.join(tmp, 'pre.csv'));
  await p.locator('.imp-phase', { hasText: 'الاختبار القبلي' }).locator('.d-big', { hasText: String(roster.length) }).waitFor();
  await p.setInputFiles('[data-up="post"]', path.join(tmp, 'post.csv'));
  await p.locator('[data-res="post"] .notice.warn', { hasText: 'nobody-x' }).waitFor();
  ok('impact: uploads saved, unknown username reported', (await p.locator('.imp-phase', { hasText: 'الاختبار البعدي' }).locator('.d-big').innerText()).trim() === String(roster.length));
  // فلترة جدول الطلاب وفرزه
  await p.selectOption('#imp-sec', '2/1');
  const secOk = (await p.locator('#imp-count').innerText()).includes('يظهر 6 من');
  await p.fill('#imp-q', 'impst03');
  const qOk = (await p.locator('#imp-rows tr').count()) === 1;
  await p.fill('#imp-q', ''); await p.selectOption('#imp-sec', '');
  await p.click('[data-sort="pre"]');
  const pres = (await p.$$eval('#imp-rows tr', trs => trs.map(tr => Number(tr.cells[2].textContent)))).filter(Number.isFinite);
  ok('impact: students table filters by section/search and sorts by pre (descending)', secOk && qOk && pres.length >= 12 && pres.every((v, i) => !i || pres[i - 1] >= v), JSON.stringify(pres));
  await p.selectOption('#imp-st', 'noPost');
  ok('impact: status filter (no post score) leaves only students outside the roster test', (await p.locator('#imp-count').innerText()).startsWith('يظهر 0 من'), await p.locator('#imp-count').innerText());
  await p.selectOption('#imp-st', 'all');
  await p.click('.seg a:has-text("النتائج")'); await p.waitForSelector('.imp-verdict');
  const res = await p.locator('main').innerText();
  ok('impact: results show verdict, effect size, objectives, test quality', /حجم الأثر/.test(res) && /حسب الأهداف/.test(res) && /جودة الاختبار/.test(res) && /المنهجية وحدود الدراسة/.test(res), res.slice(0, 300));
  await p.screenshot({ path: `${OUT}/impact-results.png`, fullPage: true });
  const sid = (await pool.query(`select id from impact_studies order by id desc limit 1`)).rows[0].id;
  await pool.query(`insert into auth.users (id, email) values ('66666666-6666-6666-6666-666666666666','prin-imp@chem21.local') on conflict do nothing`);
  await pool.query(`update public.profiles set role = 'principal' where email = 'prin-imp@chem21.local'`);
  const pr = await asRole('66666666-6666-6666-6666-666666666666', 'select public.impact_get($1) r', [sid]);
  ok('impact: principal sees rows without names', !pr.error && pr.data.rows.length > 0 && pr.data.rows.every(r => r.name == null && r.username == null), pr.error?.message);
  const pi = await asRole('66666666-6666-6666-6666-666666666666', `select public.impact_import($1, 'pre', '[]'::jsonb) r`, [sid]);
  ok('impact: principal cannot import scores', /لمالك المشروع والمعلم/.test(pi.error?.message || ''), pi.error?.message);
  await pool.query(`delete from auth.users where email = 'prin-imp@chem21.local' or email like 'impst%@chem21.local'`);
}
// مالك المشروع: يعدّل المحتوى ويغلق الملاحظات
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForSelector('#mcq-list .q');
await p.locator('[data-mode="review"]').click(); await p.waitForSelector('.q-tools');
await p.locator('[data-qedit]').nth(1).click(); await p.waitForSelector('#e-stem');
await p.fill('#e-stem', 'ما وحدة قياس طاقة الفوتون في النظام الدولي للوحدات؟');
// اتجاه الكتابة يتبع النص: الصيغة الكيميائية تُكتب من اليسار، والنص العربي من اليمين (لا تنقلب الأقواس)
{ const v0 = await p.inputValue('#e-opt0'); await p.fill('#e-opt0', '(NH₄)₂SO₄');
  ok('editor: formula typed left-to-right, Arabic right-to-left', await p.$eval('#e-opt0', el => el.matches(':dir(ltr)'))
    && await p.$eval('#e-stem', el => el.matches(':dir(rtl)')));
  await p.fill('#e-opt0', v0); }
await p.click('#e-save');
ok('owner: edit saved through RPC', await Q2('.q-stem', { hasText: 'في النظام الدولي للوحدات' }).waitFor({ timeout: 4000 }).then(() => true, () => false));
ok('owner: edit moved approved -> in_review', await Q2('.badge.warn', { hasText: 'قيد المراجعة' }).waitFor({ timeout: 4000 }).then(() => true, () => false));
// أربعة بدائل (لمقرر كيمياء 3): إنشاء سؤال بأربعة بدائل والإجابة «د»، وعرضه والتحقق منه
await pool.query(`delete from public.questions where stem like 'سؤال تجريبي بأربعة بدائل%'`);
await p.click('[data-add="mcq"]'); await p.waitForSelector('#e-n');
ok('editor: new question in a 3-option objective defaults to 3 options, «د» hidden', await p.inputValue('#e-n') === '3' && !(await p.locator('[data-optfield="3"]').isVisible()));
await p.selectOption('#e-n', '4');
await p.fill('#e-stem', 'سؤال تجريبي بأربعة بدائل: أي الآتي غاز نبيل؟');
for (const [i, t] of ['الأكسجين', 'النيتروجين', 'الكلور', 'الأرجون'].entries()) await p.fill('#e-opt' + i, t);
await p.selectOption('#e-correct', '3'); await p.fill('#e-expl', 'الأرجون من الغازات النبيلة في المجموعة 18.');
await p.fill('#e-dist', 'الأكسجين من المجموعة 16\nالنيتروجين من المجموعة 15\nالكلور من الهالوجينات\n');
await p.click('#e-save');
const q4 = p.locator('#mcq-list .q', { hasText: 'سؤال تجريبي بأربعة بدائل' });
ok('owner: 4-option question saved and shown with «د» as the key', await q4.waitFor({ timeout: 5000 }).then(() => true, () => false)
  && (await q4.locator('.opt').count()) === 4 && (await q4.locator('.answer h4').first().innerText()).includes('د) الأرجون'));
const q4id = (await pool.query(`select id from public.questions where stem like 'سؤال تجريبي بأربعة بدائل%'`)).rows[0]?.id;
const chk4 = await p.evaluate(async id => (await fetch(location.origin + '/mock/rpc/check_answer', { method: 'POST',
  headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: JSON.stringify({ p_question: id, p_choice: 3 }) })).json(), q4id);
const chk3 = await p.evaluate(async id => (await fetch(location.origin + '/mock/rpc/check_answer', { method: 'POST',
  headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: JSON.stringify({ p_question: id, p_choice: 3 }) })).json(),
  (await pool.query(`select q.id from public.questions q join public.objectives o on o.id = q.objective_id where o.code = 'C1-L1-O14' and q.type = 'mcq' and q.number = 1`)).rows[0].id);
ok('database: choice «د» correct on a 4-option question, refused on a 3-option one', chk4.data?.correct === true && !!chk3.error);
await pool.query(`delete from public.questions where stem like 'سؤال تجريبي بأربعة بدائل%'`);
await p.reload(); await p.waitForSelector('#mcq-list .q'); await p.locator('[data-mode="review"]').click(); await p.waitForSelector('.q-tools');
await p.locator('[data-qhist]').nth(1).click(); await p.waitForSelector('dialog[open] table');
const hist = await p.locator('dialog[open] table').innerText();
ok('history shows reviewer status change + owner edit', hist.includes('تعديل') && hist.includes('عبدالله حمدي') && hist.includes('مالك المشروع'));
await p.keyboard.press('Escape');
await p.locator('[data-qstatus$=":approved"]').nth(1).click(); await p.waitForTimeout(800);
await p.goto(BASE + '#/notes'); await p.waitForSelector('[data-nresolve]');
p.once('dialog', d => d.accept('عُدّلت الصياغة'));
await p.locator('[data-nresolve]').first().click();
await p.waitForTimeout(900);
ok('owner: note resolved', (await p.locator('.notes .note').count()) === 1);
await p.locator('[data-nstatus="resolved"]').click(); await p.waitForTimeout(600);
ok('owner: resolved tab shows response', (await p.locator('.note.done .note-resp').innerText()).includes('عُدّلت الصياغة'));
// حسابات الفريق: إنشاء مدير مدرسة ومشرف تربوي
await p.goto(BASE + '#/team'); await p.waitForSelector('#tm-form');
await pool.query(`delete from auth.users where email in ('principal1@chem21.local', 'super1@chem21.local')`);
await p.fill('#tm-name', 'مدير المدرسة التجريبي'); await p.selectOption('#tm-role', 'principal'); await p.fill('#tm-user', 'principal1'); await p.fill('#tm-pass', 'Prin-Pass-1');
await p.click('#tm-create'); await p.waitForSelector('#tm-result .notice.ok');
await p.fill('#tm-name', 'مشرف تربوي تجريبي'); await p.selectOption('#tm-role', 'supervisor'); await p.fill('#tm-user', 'super1');
await p.click('#tm-create'); await p.locator('#tm-result .notice.ok', { hasText: 'super1' }).waitFor();
const teamRows = await p.$$eval('tr[data-user]', trs => trs.map(tr => tr.dataset.user + ':' + tr.querySelector('.tm-r').value));
ok('owner: team accounts created with roles', teamRows.includes('principal1:principal') && teamRows.includes('super1:supervisor'), JSON.stringify(teamRows));
await p.screenshot({ path: `${OUT}/team.png`, fullPage: true });
await p.goto(BASE + '#/students'); await p.waitForSelector('#as-file');
ok('owner: team accounts not listed as students', !(await p.locator('.as-table').count()) || !(await p.locator('.as-table').innerText()).includes('مدير المدرسة التجريبي'));
await p.goto(BASE + '#/settings');
ok('owner: new-term card on the settings page shows when the term started', await p.locator('#rank-term-info', { hasText: 'بدأ احتساب' }).waitFor({ timeout: 5000 }).then(() => true, () => false) && await p.locator('#rank-new-term').isVisible());
await p.goto(BASE + '#/students'); await p.waitForSelector('#as-file');
// ملف Excel حقيقي بعناوين عربية
const XL = createRequire(process.env.XLSX_MODULE + '/')('xlsx');
const wb = XL.utils.book_new();
XL.utils.book_append_sheet(wb, XL.utils.aoa_to_sheet([['الاسم', 'الصف', 'الشعبة', 'اسم المستخدم'],
  ['طالب أول تجريبي', 'ثاني ثانوي', '1', ''], ['طالب ثان تجريبي', 'ثاني ثانوي', '2', 'st2test'], ['مكرر', 'ثاني ثانوي', '2', 'st2test'], ['طالب حذف', 'ثالث ثانوي', '1', 'deltest']]), 'S');
const xlFile = path.join(os.tmpdir(), 'students-test.xlsx'); XL.writeFile(wb, xlFile);
await p.setInputFiles('#as-file', xlFile); await p.waitForSelector('#as-create');
ok('admin: excel preview parsed 4 rows with grade/section', (await p.locator('#as-preview tbody tr').count()) === 4 && (await p.locator('#as-preview').innerText()).includes('ثاني ثانوي'));
await p.click('#as-create'); await p.waitForSelector('#as-cards');
const cards = await p.$$eval('#as-cards tbody tr', trs => trs.map(tr => [...tr.cells].map(td => td.textContent.trim()).join('|')));
ok('admin: 3 accounts created, duplicate rejected', cards.filter(t => /\|st\d+\||st2test|deltest/.test(t)).length === 3 && cards.some(t => t.includes('مستخدم من قبل')), JSON.stringify(cards));
const st = cards.find(t => t.includes('st2test')).split('|');
const [dlc] = await Promise.all([p.waitForEvent('download'), p.click('#as-cred-xlsx')]);
const credWb = XL.readFile(await dlc.path()); const credRows = XL.utils.sheet_to_json(credWb.Sheets[credWb.SheetNames[0]], { header: 1 });
ok('admin: credentials Excel downloaded with site link', credRows.length === 4 && credRows[0].includes('كلمة المرور') && credRows[1].includes('https://itqanchem.com'), JSON.stringify(credRows[1]));
await p.click('#as-refresh'); await p.waitForSelector('tr[data-id]');
ok('admin: list shows grade', (await p.locator('.as-table').innerText()).length > 0 && (await p.inputValue('tr[data-user="st2test"] .as-grade')) === 'ثاني ثانوي');
ok('admin: new accounts assigned to current course', (await p.locator('tr[data-user="st2test"]').innerText()).includes('كيمياء 2-1'));
await p.locator('tr[data-user="st2test"] .as-pick').check();
await p.selectOption('#as-enroll-course', '3'); p.once('dialog', d => d.accept());
await p.click('#as-enroll-set'); await p.waitForTimeout(900);
ok('admin: move student to another course', (await p.locator('tr[data-user="st2test"]').innerText()).includes('كيمياء 2-2') && !(await p.locator('tr[data-user="st2test"]').innerText()).includes('كيمياء 2-1'));
await p.locator('tr[data-user="st2test"] .as-pick').check();
await p.selectOption('#as-enroll-course', '1'); p.once('dialog', d => d.accept());
await p.click('#as-enroll-set'); await p.waitForTimeout(900);
ok('admin: move back to 2-1', (await p.locator('tr[data-user="st2test"]').innerText()).includes('كيمياء 2-1'));
await p.screenshot({ path: `${OUT}/admin-students.png`, fullPage: true });
await p.selectOption('#af-grade', 'ثالث ثانوي'); await p.waitForTimeout(600);
ok('admin: filter by grade', (await p.locator('tr[data-id]').count()) === 1);
// تعديل اسم المستخدم وكلمة المرور ثم الحذف
await p.fill('tr[data-user="deltest"] .as-user', 'deltest2'); await p.click('tr[data-user="deltest"] .as-save'); await p.waitForTimeout(800);
ok('admin: username renamed', (await pool.query("select 1 from auth.users where email='deltest2@chem21.local'")).rowCount === 1);
const answers = ['Strong-Pass-99', null];
p.on('dialog', async d => { if (d.type() === 'prompt') { const a = answers.shift(); a === null ? await d.dismiss() : await d.accept(a); } else await d.accept(); });
await p.click('tr[data-user="deltest2"] .as-reset'); await p.waitForTimeout(800);
ok('admin: custom password accepted', answers.length === 0);
await p.click('tr[data-user="deltest2"] .as-del'); await p.waitForTimeout(1000);
ok('admin: account deleted', (await pool.query("select 1 from auth.users where email='deltest2@chem21.local'")).rowCount === 0 && !(await p.locator('tr[data-user="deltest2"]').count()));
await p.selectOption('#af-grade', ''); await p.waitForTimeout(500);
const [dle] = await Promise.all([p.waitForEvent('download'), p.click('#as-export')]);
ok('admin: export list to Excel', XL.utils.sheet_to_json(XL.readFile(await dle.path()).Sheets['الطلاب'], { header: 1 })[0].includes('الصف'));
p.removeAllListeners('dialog');
// حذف دفعة كاملة
await p.fill('#as-lines', 'دفعة أولى، دفعة اختبار، 9، bulk1\nدفعة ثانية، دفعة اختبار، 9، bulk2\nدفعة ثالثة، دفعة اختبار، 9، bulk3');
await p.click('#as-read-lines'); await p.click('#as-create'); await p.waitForSelector('#as-cards');
await p.click('#as-refresh'); await p.waitForSelector('#af-grade');
await p.selectOption('#af-grade', 'دفعة اختبار');
ok('bulk: filtered batch of 3', await p.waitForFunction(() => document.querySelectorAll('tr[data-id]').length === 3, null, { timeout: 8000 }).then(() => true, () => false));
await p.check('#as-all');
ok('bulk: select all shows count', (await p.locator('#as-del-many').innerText()).includes('(3)'));
p.on('dialog', d => d.accept());
await p.click('#as-del-many'); await p.waitForTimeout(1500);
ok('bulk: batch deleted in one go', (await pool.query("select count(*)::int n from auth.users where email like 'bulk_@chem21.local'")).rows[0].n === 0);
p.removeAllListeners('dialog');
await p.selectOption('#af-grade', ''); await p.waitForTimeout(400);
await p.click('#logout'); await p.waitForSelector('#l-user');
// دخول الطالب: تأكيد البيانات مرة واحدة
await p.fill('#l-user', 'st2test'); await p.fill('#l-pass', st[3] || 'x'); await p.click('button[type=submit]');
await p.waitForSelector('#c-form');
ok('student: confirm page prefilled', (await p.inputValue('#c-name')) === 'طالب ثان تجريبي' && (await p.inputValue('#c-sec')) === '2' && (await p.locator('#c-form').innerText()).includes('ثاني ثانوي'));
await p.click('#c-form button[type=submit]'); await p.waitForSelector('#s-start');
ok('student: nav shows only practice + history', await navShown('history') && !(await navShown('bank')) && !(await navShown('exam')));
await p.goto(BASE + '#/bank'); await p.waitForSelector('#s-start');
ok('student: teacher pages redirect to practice', !(await p.locator('#bank-list, .kpi').count()));
const blocked = await p.evaluate(async () => (await fetch(location.origin + '/mock/rpc/get_bank', { method: 'POST', headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: '{}' })).json());
ok('student: database refuses teacher reads', !!blocked.error);
await p.locator('.toast').first().waitFor({ state: 'detached', timeout: 8000 }).catch(() => {});
await p.screenshot({ path: `${OUT}/student-setup.png`, fullPage: true });
await p.locator('details.st-ch').first().locator('summary').click();
await p.locator('[data-lesson]').first().check();
await p.selectOption('#s-count', '5'); await p.check('#s-timed');
await p.click('#s-start'); await p.waitForSelector('.st-opt');
ok('student: session started with timer', (await p.locator('.st-top').innerText()).includes('سؤال 1 من 5') && await p.locator('#st-timer').isVisible());
ok('student: no answer marked before answering', (await p.locator('.st-opt.ok, .st-opt.bad').count()) === 0);
ok('student: report-a-problem button on the question', await p.locator('#st-report').isVisible());
await p.click('#st-report'); await p.waitForSelector('dialog.bal-dlg[open]');
await p.screenshot({ path: `${OUT}/student-report.png` });
await p.check('input[name=rr][value=other]'); await p.click('#rr-send');
ok('student: «other» requires a description', await p.locator('#rr-err').isVisible());
await p.check('input[name=rr][value=answer]'); await p.fill('#rr-body', 'أظن أن البديل ب صحيح أيضًا'); await p.click('#rr-send');
await p.waitForSelector('dialog.bal-dlg', { state: 'detached' });
const rep = await pool.query("select body, author_name, source from public.review_notes where source = 'student'");
ok('student: report saved as a student note without the student name', rep.rowCount === 1 && rep.rows[0].author_name === 'طالب' && rep.rows[0].body.includes('أظن أن البديل ب'));
await p.click('#st-report'); await p.waitForSelector('dialog.bal-dlg[open]'); await p.click('#rr-send'); await p.locator('#rr-err').waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
ok('student: second open report on the same question refused', (await p.locator('#rr-err').innerText()).includes('سبق أن أبلغت'));
await p.click('dialog.bal-dlg button[value="no"]'); await p.waitForSelector('dialog.bal-dlg', { state: 'detached' });
const stId = (await pool.query("select id from auth.users where email = 'st2test@chem21.local'")).rows[0].id;
ok('student: cannot read the notes list', !!(await asRole(stId, "select to_jsonb(public.get_notes(null, 'open')) r")).error);
ok('reviewer: sees the student report (source student, no student name)', (await asRole('11111111-1111-1111-1111-111111111111', "select to_jsonb(public.get_notes(null, 'open')) r")).data.some(n => n.source === 'student' && n.author === 'طالب'));
ok('teacher: cannot read the notes', !!(await asRole('22222222-2222-2222-2222-222222222222', "select to_jsonb(public.get_notes(null, 'open')) r")).error);
for (let i = 0; i < 5; i++) {
  await p.locator('.st-opt').first().click(); await p.waitForSelector('.st-fb');
  if (i === 0) { ok('student: immediate feedback with explanation', (await p.locator('.st-fb').innerText()).includes('التفسير')); await p.locator('.toast').first().waitFor({ state: 'detached', timeout: 8000 }).catch(() => {});
await p.screenshot({ path: `${OUT}/student-feedback.png` }); }
  await p.click('#st-next');
}
await p.waitForSelector('.st-result');
const res = await p.locator('.st-score').innerText();
ok('student: result shown', /من 5/.test(res), res);
await p.locator('.toast').first().waitFor({ state: 'detached', timeout: 8000 }).catch(() => {});
await p.screenshot({ path: `${OUT}/student-result.png`, fullPage: true });
if (await p.locator('#st-retry').count()) {
  await p.click('#st-retry'); await p.waitForSelector('.st-opt');
  ok('student: retry mistakes session', (await p.locator('.st-top').innerText()).includes('إعادة الأخطاء'));
  p.once('dialog', d => d.accept()); await p.click('#st-end'); await p.waitForTimeout(500);
}
await p.goto(BASE + '#/history'); await p.waitForSelector('.hero');
await p.waitForTimeout(500);
await p.screenshot({ path: `${OUT}/student-history.png`, fullPage: true });
ok('student: history lists sessions', (await p.locator('main').innerText()).includes('آخر الجلسات') && (await p.locator('main tbody tr').count()) >= 1);
ok('student: «التميّز» in the menu', await navShown('rank'));
await p.goto(BASE + '#/rank'); await p.waitForSelector('.rank-rules');
ok('student: rank page explains the points and the entry conditions', (await p.locator('main').innerText()).includes('كيف تُحسب نقاطي؟') && (await p.locator('main').innerText()).includes('لم تدخل الترتيب بعد'));
ok('student: rank page shows progress toward the 30 answers / 3 days', (await p.locator('.bar').count()) === 2);
await p.screenshot({ path: `${OUT}/student-rank.png`, fullPage: true });
const rk = await p.evaluate(async () => (await fetch(location.origin + '/mock/rpc/student_leaderboard', { method: 'POST', headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: '{}' })).json());
ok('student: leaderboard RPC exposes no other student details', rk.data && !JSON.stringify(rk.data).includes('username') && rk.data.top.every(t => Object.keys(t).sort().join() === 'me,name,rank,score'), JSON.stringify(Object.keys(rk.data || {})));
// الرصيد: غير مؤهل أولًا، ثم نمنحه تدريبًا جادًا (بيانات تجريبية تُحذف بعد اختبار المعلم) ويستبدل نقاطه بدرجة
ok('student: «الرصيد» in the menu', await navShown('balance'));
await p.goto(BASE + '#/balance'); await p.waitForSelector('.bal-main');
await p.screenshot({ path: `${OUT}/student-balance-empty.png`, fullPage: true });
ok('student: balance page shows no redeem button before enough points, and the weekly keep-up bonus', (await p.locator('main').innerText()).includes('حافظ على تميّزك') && !(await p.locator('[data-redeem]').count()));
const sid = (await pool.query("select id from auth.users where email = 'st2test@chem21.local'")).rows[0].id;
await pool.query(`update public.rank_terms set started_at = now() - interval '30 days'`);
await pool.query(`do $$ declare sid2 bigint; qq record; n int; k int; t timestamptz; begin
  for n in 1..5 loop
    t := date_trunc('day', now()) - ((n - 1) || ' days')::interval + interval '3 hours';
    insert into public.practice_sessions (user_id, settings, question_ids, total, score, finished_at, created_at) values ('${sid}', '{"e2e":true}', '{}', 12, 0, t, t) returning id into sid2;
    k := 0;
    for qq in select q.id from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id join public.chapters c on c.id = l.chapter_id
              where q.type = 'mcq' and c.course_id = 1 order by q.id offset 100 + n * 12 limit 12 loop
      k := k + 1;
      insert into public.practice_answers (session_id, question_id, choice, correct, answered_at) values (sid2, qq.id, 0, k <> 3, t + (k * 10 || ' seconds')::interval);
    end loop;
  end loop; end $$`);
await p.goto(BASE + '#/rank'); await p.waitForSelector('.rank-rules'); await p.waitForTimeout(300); await p.screenshot({ path: `${OUT}/student-rank-eligible.png`, fullPage: true });
await p.goto(BASE + '#/'); await p.waitForSelector('#st-bal:not([hidden])');
await p.waitForTimeout(500); await p.screenshot({ path: `${OUT}/student-home.png`, fullPage: true });
ok('student: home shows the balance strip', (await p.locator('#st-bal').innerText()).includes('درجة جاهزة'));
await p.goto(BASE + '#/balance'); await p.waitForSelector('[data-redeem]');
ok('student: balance shows a ready grade, streak and the mission done', (await p.locator('main').innerText()).includes('درجة جاهزة للاستبدال') && (await p.locator('.bal-mission.ok').count()) === 1);
ok('student: weekly keep-up status shows the real accuracy', (await p.locator('.bal-week').innerText()).includes('صحتك هذا الأسبوع'));
ok('student: badges use icons, not emoji', (await p.locator('.bal-badges li svg').count()) === 3 && !(await p.locator('.bal-badges').innerText()).includes('🏅'));
await p.screenshot({ path: `${OUT}/student-balance.png`, fullPage: true });
await p.locator('[data-redeem="1"]').click(); await p.waitForSelector('dialog.bal-dlg[open]');
ok('student: confirmation says how many points remain', (await p.locator('dialog.bal-dlg').innerText()).includes('ويبقى لك'));
await p.locator('dialog.bal-dlg button[value="ok"]').click(); await p.waitForSelector('.bal-cele');
ok('student: celebration after the exchange', (await p.locator('.bal-cele').innerText()).includes('مبروك'));
await p.screenshot({ path: `${OUT}/student-balance-cele.png` });
await p.locator('.bal-cele button').click();
await p.waitForSelector('.bal-gbox b');
await p.screenshot({ path: `${OUT}/student-balance-after.png`, fullPage: true });
ok('student: grade pending the teacher, points deducted, ranking score untouched', (await p.locator('.bal-gbox b').first().innerText()).trim() === '1' && (await p.locator('main tbody tr').count()) === 1
  && (await p.locator('main').innerText()).includes('بانتظار رصد المعلم'));
const dbBal = await pool.query(`select (select count(*) from public.grade_redemptions where user_id = '${sid}' and status = 'pending')::int pend, (select count(*) from public.practice_answers a join public.practice_sessions s on s.id = a.session_id where s.user_id = '${sid}' and s.settings @> '{"e2e":true}')::int ans`);
ok('database: one pending redemption, practice answers untouched', dbBal.rows[0].pend === 1 && dbBal.rows[0].ans === 60);
const ownCoupon = (await asRole('55555555-5555-5555-5555-555555555555', "select to_jsonb(public.staff_create_coupon(40, 'جائزة اختبار', 7)) r")).data;
ok('owner: coupon issued with an XXXX-XXXX code', /^[A-Z2-9]{4}-[A-Z2-9]{4}$/.test(ownCoupon?.code || ''), JSON.stringify(ownCoupon));
const scoreBefore = (await asRole(sid, 'select to_jsonb(public.student_leaderboard()) r')).data.me.score;
await p.goto(BASE + '#/balance'); await p.waitForSelector('#cp-code');
await p.fill('#cp-code', 'AAAA-AAAA'); await p.click('#cp-go'); await p.locator('#cp-err').waitFor({ state: 'visible', timeout: 5000 });
ok('student: wrong coupon code refused with a generic message', (await p.locator('#cp-err').innerText()).includes('غير صحيح'));
await p.fill('#cp-code', ownCoupon.code.toLowerCase()); await p.click('#cp-go'); await p.waitForSelector('.bal-cele');
ok('student: coupon redeemed with a celebration', (await p.locator('.bal-cele').innerText()).includes('40 نقطة'));
await p.locator('.bal-cele button').click();
const cpDb = await pool.query("select status from public.point_coupons where code = $1", [ownCoupon.code]);
FAIL.get_me = 2; await p.reload();
ok('busy server at start: waits and retries, student stays signed in (no login page)', await p.waitForSelector('#logout', { timeout: 20000 }).then(() => true, () => false) && !(await p.locator('#l-user').count()));
FAIL.get_me = 50; await p.reload();
ok('persistent overload at start: «busy» screen with retry, not the login page', await p.waitForSelector('#busy-retry', { timeout: 30000 }).then(() => true, () => false) && !(await p.locator('#l-user').count()));
FAIL.get_me = 0; await p.reload(); await p.waitForSelector('#logout', { timeout: 20000 });
await p.goto(BASE + '#/balance'); await p.waitForSelector('#cp-code');
ok('database: coupon marked redeemed', cpDb.rows[0].status === 'redeemed');
ok('coupon points do not enter the excellence score', (await asRole(sid, 'select to_jsonb(public.student_leaderboard()) r')).data.me.score === scoreBefore);
ok('coupon is single-use', (await asRole(sid, 'select to_jsonb(public.student_redeem_coupon($1)) r', [ownCoupon.code])).data.ok === false);
// الاستعداد للاختبار: مجموعة يحددها المالك، تظهر وتختفي، ولا تغيّر النقاط ولا الرصيد ولا الترتيب ولا جلسات التدريب
{
  const PREP_OWNER = '55555555-5555-5555-5555-555555555555';
  const lessons = (await pool.query("select array_agg(l.id order by l.number) ids from public.lessons l join public.chapters c on c.id = l.chapter_id where c.course_id = 1 and c.number = 1")).rows[0].ids.map(Number);
  const saved = await asRole(PREP_OWNER, 'select to_jsonb(public.prep_save(null, $1::jsonb, 1)) r', [JSON.stringify({ title: 'الاستعداد لاختبار الفصل الأول', lessons })]);
  const setId = Number(saved.data);
  ok('prep: owner creates a set (hidden by default)', setId > 0, JSON.stringify(saved.error));
  const bad = await asRole(PREP_OWNER, 'select to_jsonb(public.prep_save(null, $1::jsonb, 1)) r', [JSON.stringify({ title: 'خارج المقرر', lessons: [999999] })]);
  ok('prep: lessons outside the course rejected', /ليست من هذا المقرر/.test(bad.error?.message || ''), bad.error?.message);
  ok('prep: hidden set not listed for the student', (await asRole(sid, 'select public.student_prep_list() r')).data.length === 0);
  ok('prep: student cannot start a hidden set', /أُغلق/.test((await asRole(sid, 'select public.student_prep_start($1) r', [setId])).error?.message || ''));
  const snap = async () => {
    const lb = (await asRole(sid, 'select to_jsonb(public.student_leaderboard()) r')).data.me;
    const bal = (await asRole(sid, 'select to_jsonb(public.student_balance()) r')).data;
    const pa = (await pool.query('select count(*)::int n from public.practice_answers a join public.practice_sessions s on s.id = a.session_id where s.user_id = $1', [sid])).rows[0].n;
    return JSON.stringify({ score: lb.score, points: bal.points, today: bal.today, week: bal.week, streak: bal.streak, pa });
  };
  const before = await snap();
  await asRole(PREP_OWNER, 'select public.prep_set_visible($1, true) r', [setId]);
  await p.goto(BASE + '#/'); await p.reload(); await p.waitForSelector('#logout');
  await p.goto(BASE + '#/prep'); await p.waitForSelector('.pr-card');
  ok('prep: visible set appears in the student menu', await navShown('prep'));
  const n = (await asRole(sid, 'select public.student_prep_list() r')).data[0].n;
  ok('prep: card shows coverage «0 of N» and the no-points note', (await p.locator('.pr-card').innerText()).includes(`أجبت عن 0 من ${n}`) && (await p.locator('main').innerText()).includes('لا يُحتسب في النقاط'), String(n));
  await p.screenshot({ path: `${OUT}/student-prep.png`, fullPage: true });
  await p.click('[data-go]'); await p.waitForSelector('.st-run');
  ok('prep: round shows the set title', (await p.locator('.st-top').innerText()).includes('الاستعداد لاختبار الفصل الأول'));
  for (let k = 0; k < 3; k++) { await p.locator('.st-opt').first().click(); await p.waitForSelector('#st-next'); if (k < 2) await p.click('#st-next'); }
  await p.screenshot({ path: `${OUT}/student-prep-q.png`, fullPage: true });
  p.once('dialog', d => d.accept()); await p.click('#st-end'); await p.waitForSelector('#st-prep-next');
  ok('prep: round summary offers next round and back', (await p.locator('.st-result').innerText()).includes('من 20') || (await p.locator('.st-result').innerText()).includes(`من ${Math.min(20, n)}`));
  await p.click('#st-prep-back'); await p.waitForSelector('.pr-card');
  ok('prep: progress saved (3 of N)', (await p.locator('.pr-card').innerText()).includes(`أجبت عن 3 من ${n}`));
  ok('prep: points, balance, streak and practice answers unchanged', (await snap()) === before, before + ' → ' + (await snap()));
  const tp = (await asRole(PREP_OWNER, 'select to_jsonb(public.prep_stats($1)) r', [setId])).data;
  ok('prep: owner sees the student participation', tp.students.some(r => r.username === 'st2test' && r.covered === 3));
  const q1 = (await pool.query('select question_id from public.exam_prep_answers where set_id = $1 limit 1', [setId])).rows[0].question_id;
  const essay = (await pool.query("select q.id from public.questions q join public.objectives o on o.id = q.objective_id where o.lesson_id = any($1::bigint[]) and q.type <> 'mcq' limit 1", [lessons])).rows[0]?.id;
  if (essay) ok('prep: essay questions are not part of the set', /ليس من هذه المجموعة/.test((await asRole(sid, 'select public.student_prep_answer($1, $2, 0) r', [setId, essay])).error?.message || ''));
  await asRole(PREP_OWNER, 'select public.prep_set_visible($1, false) r', [setId]);
  ok('prep: hiding the set stops answers', /أُغلق/.test((await asRole(sid, 'select public.student_prep_answer($1, $2, 0) r', [setId, q1])).error?.message || ''));
  await asRole(PREP_OWNER, 'select public.prep_set_visible($1, true) r', [setId]);
  ok('prep: restart resets coverage', (await asRole(sid, 'select public.student_prep_restart($1) r', [setId])).data.covered === 0);
  await asRole(PREP_OWNER, 'select public.prep_save($1, $2::jsonb) r', [setId, JSON.stringify({ title: 'شعبة أخرى', lessons, sections: ['شعبة غير موجودة'] })]);
  ok('prep: a set for other sections is not listed', (await asRole(sid, 'select public.student_prep_list() r')).data.length === 0);
  ok('prep: a student cannot manage sets', /للمعلم ومالك المشروع|بانتظار التفعيل/.test((await asRole(sid, 'select public.prep_list(1) r')).error?.message || ''));
  await asRole(PREP_OWNER, 'select public.prep_delete($1) r', [setId]);
  ok('prep: deleting the set removes its answers', (await pool.query('select count(*)::int n from public.exam_prep_answers where set_id = $1', [setId])).rows[0].n === 0);
}
// استبانة الطلاب: يرسلها المالك من «رسائل ومهام»، ويجيب الطالب مرة واحدة، والنتائج مجمّعة دون أسماء بعد الإغلاق ومن 5 إجابات
{
  const OWN = '55555555-5555-5555-5555-555555555555';
  const tmpIds = [];
  for (let i = 1; i <= 6; i++) {
    const { rows: [u] } = await pool.query(`insert into auth.users (email) values ($1) on conflict (email) do update set email = excluded.email returning id`, [`svst0${i}@chem21.local`]);
    await pool.query(`update public.profiles set role = 'student', managed = true, section = 'س', display_name = $2 where user_id = $1`, [u.id, 'طالب استبانة ' + i]);
    tmpIds.push(u.id);
  }
  // الاستبانة لمقرر (2026-11-19): تصل لطلاب المقرر المسجلين فيه فقط
  const notEnrolled = await asRole(OWN, 'select public.staff_send_comm($1::jsonb) r', [JSON.stringify({ kind: 'survey', course: 1, title: 'استبانة لغير المسجلين', days: 7, target: { mode: 'students', students: [tmpIds[0]] } })]);
  ok('survey: refused for students not enrolled in the survey course', /غير مسجلين في هذا المقرر|لا يوجد طلاب مطابقون مسجلون/.test(notEnrolled.error?.message || ''), notEnrolled.error?.message);
  for (const id of tmpIds) await pool.query('insert into public.course_enrollments (user_id, course_id) values ($1, 1) on conflict do nothing', [id]);
  const sent = await asRole(OWN, 'select public.staff_send_comm($1::jsonb) r', [JSON.stringify({ kind: 'survey', title: 'استبانة رأيك في منصة إتقان', days: 7, target: { mode: 'students', students: [sid, ...tmpIds] } })]);
  const commId = Number(sent.data?.id);
  ok('survey: owner sends a survey to 7 students', sent.data?.n === 7, JSON.stringify(sent.error));
  await p.goto(BASE + '#/inbox'); await p.waitForSelector('[data-survey]');
  await p.click('[data-survey]'); await p.waitForSelector('#sv-go');
  ok('survey: confidentiality note shown before starting', (await p.locator('main').innerText()).includes('سرية'));
  await p.click('#sv-go');
  for (let pg = 0; pg < 10; pg++) {
    if (await p.locator('#sv-o0').count()) break;
    const n = await p.locator('.sv-item').count();
    for (let k = 0; k < n; k++) {
      const it = p.locator('.sv-item').nth(k), att = (await it.locator('legend').innerText()).includes('للتأكد');
      await it.locator(`label:has(input[value="${att ? 2 : 4}"])`).click();
    }
    await p.click('#sv-next');
  }
  await p.screenshot({ path: `${OUT}/student-survey-open.png`, fullPage: true });
  await p.fill('#sv-o0', 'التفسير بعد كل سؤال'); await p.click('#sv-next');
  await p.waitForSelector('.in-list');
  const mine = (await pool.query('select answers, open1 from public.survey_responses where comm_id = $1 and student_id = $2', [commId, sid])).rows[0];
  ok('survey: student answer stored once with 17 values', mine?.answers.length === 17 && mine.answers[9] === 2 && mine.open1 === 'التفسير بعد كل سؤال');
  ok('survey: inbox shows it was sent', (await p.locator('.in-list').innerText()).includes('أرسلت إجابتك'));
  ok('survey: second submission rejected', /أرسلت إجابتك من قبل/.test((await asRole(sid, 'select public.student_submit_survey($1, $2::int[]) r', [commId, mine.answers])).error?.message || ''));
  ok('survey: incomplete answers rejected', /أجب عن كل العبارات/.test((await asRole(tmpIds[0], 'select public.student_submit_survey($1, $2::int[]) r', [commId, [4, 4, 4]])).error?.message || ''));
  for (const [k, id] of tmpIds.entries()) {
    const a = Array.from({ length: 17 }, (_, i) => (i === 9 ? 2 : 1 + ((i + k) % 5)));
    await asRole(id, 'select public.student_submit_survey($1, $2::int[], $3, null, 200) r', [commId, a, k === 0 ? 'التصحيح الفوري' : null]);
  }
  const whileOpen = (await asRole(OWN, 'select public.survey_results($1) r', [commId])).data;
  ok('survey: results hidden while the survey is open', whileOpen.open === true && whileOpen.responses === 7 && whileOpen.rows.length === 0);
  ok('survey: a student cannot read results', !!(await asRole(sid, 'select public.survey_results($1) r', [commId])).error);
  await asRole(OWN, 'select public.staff_cancel_comm($1) r', [commId]);
  const res = (await asRole(OWN, 'select public.survey_results($1) r', [commId])).data;
  const js = JSON.stringify(res);
  ok('survey: after closing, 7 anonymous rows (no ids or names)', res.rows.length === 7 && !js.includes(sid) && !tmpIds.some(t => js.includes(t)) && !js.includes('طالب') && res.open1.length === 2, js.slice(0, 200));
  ok('survey: impact link is owner-only', /لمالك المشروع|بانتظار التفعيل/.test((await asRole(sid, 'select public.impact_survey(1, $1) r', [commId])).error?.message || '')
    && (await asRole(OWN, 'select public.impact_survey_list() r')).data.some(x => Number(x.id) === commId));
  ok('survey: reopening refused when everyone answered', /أجاب كل من/.test((await asRole(OWN, 'select public.staff_reopen_survey($1, 7) r', [commId])).error?.message || ''));
  await pool.query('delete from public.survey_responses where comm_id = $1 and student_id = $2', [commId, tmpIds[5]]);
  await pool.query(`update public.comm_recipients set status = 'open', done_at = null where comm_id = $1 and student_id = $2`, [commId, tmpIds[5]]);
  const ro = await asRole(OWN, 'select public.staff_reopen_survey($1, 7) r', [commId]);
  const after = (await asRole(OWN, 'select public.survey_results($1) r', [commId])).data;
  ok('survey: reopened for non-respondents, results hidden again', ro.data?.pending === 1 && after.open === true && after.rows.length === 0, JSON.stringify(ro));
  ok('survey: a non-respondent can answer after reopening', !(await asRole(tmpIds[5], 'select public.student_submit_survey($1, $2::int[], null, null, 200) r', [commId, Array.from({ length: 17 }, (_, i) => (i === 9 ? 2 : 4))])).error);
  ok('survey: a respondent still cannot answer twice', /أرسلت إجابتك من قبل/.test((await asRole(sid, 'select public.student_submit_survey($1, $2::int[]) r', [commId, mine.answers])).error?.message || ''));
  await pool.query('delete from public.comms where id = $1', [commId]);
  await pool.query(`delete from auth.users where email like 'svst0_@chem21.local'`);
}
// رسائل ومهام المعلم: المالك يرسل للطالب، والطالب يقرأ ويرد، والمهمة تُحتسب من تدريبه
const OWNER = '55555555-5555-5555-5555-555555555555';
const taskLesson = (await pool.query("select o.lesson_id from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id join public.chapters c on c.id = l.chapter_id where c.course_id = 1 and q.type = 'mcq' group by 1 order by count(*) desc limit 1")).rows[0].lesson_id;
const due = new Date(Date.now() + 3 * 86400000).toISOString();
const m1 = await asRole(OWNER, 'select to_jsonb(public.staff_send_comm($1::jsonb)) r', [JSON.stringify({ kind: 'message', title: 'راجع الدرس <b>الآن</b>', body: 'حل التدريبات قبل الحصة', target: { mode: 'students', students: [sid] } })]);
const m2 = await asRole(OWNER, 'select to_jsonb(public.staff_send_comm($1::jsonb)) r', [JSON.stringify({ kind: 'task', title: 'مهمة الدرس', lesson: taskLesson, n: 10, minAccuracy: 50, reward: 25, due, target: { mode: 'students', students: [sid] } })]);
ok('owner: message and task sent to one student', m1.data?.n === 1 && m2.data?.n === 1, JSON.stringify([m1.error, m2.error]));
await p.goto(BASE + '#/'); await p.waitForSelector('#st-task:not([hidden])');
ok('student: home shows the current task card', (await p.locator('#st-task').innerText()).includes('مهمة الدرس'));
await p.locator('.nav [data-nav="inbox"]').click(); await p.waitForSelector('.in-item');
ok('student: inbox lists the message and the task, title escaped (no HTML injected)', (await p.locator('.in-item').count()) === 2 && (await p.locator('.in-item b >> text=<b>الآن</b>').count()) === 1);
ok('student: task shows lesson, required count and progress bar', (await p.locator('.is-task').innerText()).includes('10 سؤالًا') && (await p.locator('.is-task').innerText()).includes('مكافأة 25 نقطة') && (await p.locator('.is-task .bar').count()) === 1);
await p.click('[data-reply^="2:"]'); await p.waitForSelector('.in-reply .badge.warn');
ok('student: «needs help» reply recorded', (await pool.query("select 1 from public.comm_recipients where reply_code = 2 and student_id = $1", [sid])).rowCount === 1);
ok('student: free-text reply is impossible (only codes 1 and 2)', !!(await asRole(sid, 'select public.student_comm_reply($1, 9)', [m1.data.id])).error);
await pool.query(`do $$ declare sid2 bigint; qq record; k int := 0; t timestamptz := now() + interval '2 minutes'; begin
  insert into public.practice_sessions (user_id, settings, question_ids, total, score, finished_at, created_at) values ('${sid}', '{"e2e":true}', '{}', 6, 0, t, t) returning id into sid2;
  for qq in select q.id from public.questions q join public.objectives o on o.id = q.objective_id where o.lesson_id = ${taskLesson} and q.type = 'mcq' order by q.id limit 12 loop
    k := k + 1; insert into public.practice_answers (session_id, question_id, choice, correct, answered_at) values (sid2, qq.id, 0, k <> 2, t + (k * 10 || ' seconds')::interval);
  end loop; end $$`);
await p.reload(); await p.waitForSelector('.in-item');
const balAfter = (await asRole(sid, 'select to_jsonb(public.student_balance()) r')).data;
ok('student: task reward (25) credited to the spendable balance bonus', balAfter.bonus >= 25, JSON.stringify(balAfter.bonus));
ok('student: reward shown in the inbox as received', (await p.locator('.is-task .in-reward.got').innerText()).includes('25'));
ok('student: the task is completed automatically from practice (done, frozen)', (await p.locator('.is-task').innerText()).includes('أنجزتها') && (await pool.query("select 1 from public.comm_recipients cr join public.comms c on c.id = cr.comm_id where c.kind = 'task' and cr.status = 'done'")).rowCount === 1);
ok('non-student accounts cannot open a student inbox', (await asRole('33333333-3333-3333-3333-333333333333', 'select to_jsonb(public.student_inbox()) r')).error !== null);
await p.screenshot({ path: `${OUT}/student-inbox.png`, fullPage: true });
ok('student cannot send comms', !!(await asRole(sid, "select to_jsonb(public.staff_send_comm('{}'::jsonb)) r")).error);
await pool.query(`delete from public.practice_sessions where settings @> '{"e2e":true}'`);
await p.click('#logout'); await p.waitForSelector('#l-user');
// مالك المشروع يسند للمعلم طالبًا واحدًا من «حسابات الفريق»
await p.fill('#l-user', 'owner'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]'); await p.waitForSelector('#logout');
await p.goto(BASE + '#/notes'); await p.waitForSelector('.notes .note');
// استبانة أُغلقت يدويًا قبل موعدها: تُعرض «مغلقة» ويظهر زر إعادة الفتح لمن لم يُجب
{
  const sv = await asRole(OWNER, 'select public.staff_send_comm($1::jsonb) r', [JSON.stringify({ kind: 'survey', title: 'استبانة إغلاق يدوي', days: 7, target: { mode: 'students', students: [sid] } })]);
  await asRole(OWNER, 'select public.staff_cancel_comm($1) r', [Number(sv.data?.id)]);
  await p.goto(BASE + '#/comms'); await p.waitForSelector('#cm-send');
  const item = p.locator('.cm-item', { hasText: 'استبانة إغلاق يدوي' });
  ok('survey: manually closed before its deadline shows «أُغلقت» and the reopen button', (await item.locator('[data-reopen]').count()) === 1 && (await item.innerText()).includes('أُغلقت') && (await item.locator('[data-cancel]').count()) === 0);
  await pool.query('delete from public.comms where id = $1', [Number(sv.data?.id)]);
  await p.goto(BASE + '#/notes'); await p.waitForSelector('.notes .note');
}
ok('owner: student report shown in notes with its badge and resolve/delete tools', (await p.locator('.notes .note', { hasText: 'بلاغ طالب' }).count()) === 1 && await p.locator('.notes .note [data-nresolve]').first().isVisible() && await p.locator('.notes .note [data-ndel]').first().isVisible());
// منشئ الاختبارات: فصل كامل أو دروس منه
await p.goto(BASE + '#/exam'); await p.waitForSelector('#x-build .ex-ch, .ex-ch');
const totalMcq = Number(await p.locator('#av-mcq').innerText());
ok('exam builder: chapters list their lessons, all selected by default', (await p.locator('.ex-ch').count()) >= 2 && (await p.locator('[data-ls]').count()) > (await p.locator('.ex-ch').count()) && (await p.locator('[data-ls]:not(:checked)').count()) === 0);
await p.click('#ex-none');
ok('exam builder: «clear all» empties the pool', (await p.locator('#av-mcq').innerText()) === '0');
await p.click('#x-build');
ok('exam builder: building with nothing selected is refused', await p.locator('.toast', { hasText: 'اختر فصلًا أو درسًا' }).waitFor({ timeout: 5000 }).then(() => true, () => false));
await p.locator('.ex-ch').first().locator('.ex-ch-count').click(); // العدّاد/السهم يفتح الفصل، واسم الفصل يحدّده
await p.locator('.ex-ch').first().locator('[data-ls]').first().check();
const oneLesson = Number(await p.locator('#av-mcq').innerText());
ok('exam builder: one lesson narrows the available questions', oneLesson > 0 && oneLesson < totalMcq);
ok('exam builder: partial chapter shows an indeterminate state and its count', (await p.locator('.ex-ch').first().locator('[data-ch]').evaluate(e => e.indeterminate || e.checked)) && (await p.locator('.ex-ch-count').first().innerText()).startsWith('1 من'));
await p.screenshot({ path: `${OUT}/exam-lessons.png`, fullPage: false });
await p.fill('#x-mcq', '5'); await p.fill('#x-essay', '0'); await p.click('#x-build'); await p.waitForSelector('.paper');
const paperIds = await p.$$eval('.paper .pq[data-swap^="mcq:"]', els => [...new Set(els.map(e => Number(e.dataset.swap.split(':')[1])))]);
const lessonsUsed = (await pool.query('select distinct l.id from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id where q.id = any($1)', [paperIds])).rowCount;
ok('exam builder: the paper has questions only from the chosen lesson, count capped by availability', paperIds.length === Math.min(5, oneLesson) && lessonsUsed === 1, `${paperIds.length} ${lessonsUsed}`);
await p.goto(BASE + '#/exam'); await p.waitForSelector('.ex-ch'); await p.click('#ex-all');
ok('exam builder: «select all» restores the full pool', Number(await p.locator('#av-mcq').innerText()) === totalMcq);
const repId = (await pool.query("select id from public.review_notes where source = 'student'")).rows[0].id;
const delRes = await asRole('11111111-1111-1111-1111-111111111111', 'select public.delete_note($1) r', [repId]);
ok('reviewer: can delete a wrong student report', !delRes.error && (await pool.query("select 1 from public.review_notes where source = 'student'")).rowCount === 0, JSON.stringify(delRes));
await p.goto(BASE + '#/team'); await p.waitForSelector('tr[data-user="view"] .tm-assign-btn');
ok('team: teacher row shows assignment summary', (await p.locator('tr[data-user="view"] .tm-sum').innerText()).includes('1 مقرر · 0 طالب'));
await p.locator('tr[data-user="view"] .tm-assign-btn').click(); await p.waitForSelector('.tm-assign .tm-pick .tm-chk');
ok('team: assign panel lists courses (2-1 checked) and students unchecked', (await p.locator('.tm-assign .tm-c:checked').count()) === 1 && (await p.locator('.tm-assign .tm-s').count()) >= 2 && (await p.locator('.tm-assign .tm-s:checked').count()) === 0);
await p.fill('.tm-assign .tm-fq', 'ثان تجريبي');
ok('team: student search narrows the list', (await p.locator('.tm-assign .tm-s').count()) === 1);
await p.click('.tm-assign .tm-all');
ok('team: select shown sets the counter', (await p.locator('.tm-assign .tm-count').innerText()).trim() === '1');
await p.screenshot({ path: `${OUT}/team-assign.png`, fullPage: true });
await p.click('.tm-asave'); await p.waitForSelector('.tm-assign', { state: 'detached' });
ok('team: assignment saved and summary updated', (await p.locator('tr[data-user="view"] .tm-sum').innerText()).includes('1 مقرر · 1 طالب'));
await p.click('#logout'); await p.waitForSelector('#l-user');
// المعلم يرى التقدم
await p.fill('#l-user', 'view'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]'); await p.waitForSelector('#logout');
await p.goto(BASE + '#/progress'); await p.waitForSelector('#tp-sec');
ok('teacher: last activity in hijri order (day month yearهـ)', /\d{1,2} \S+( \S+)? \d{4}هـ/.test(await p.locator('main tbody').first().innerText()));
ok('teacher: training-quality column on the progress page', (await p.locator('main').innerText()).includes('جودة التدريب'));
ok('teacher: progress lists only the assigned student', (await p.locator('main').innerText()).includes('طالب ثان تجريبي') && !(await p.locator('main').innerText()).includes('طالب أول تجريبي'));
ok('teacher: «رسائل ومهام» in the menu, reviewer-style roles excluded', await navShown('comms'));
await p.goto(BASE + '#/comms'); await p.waitForSelector('#cm-send');
await p.selectOption('#cm-mode', 'students'); await p.waitForTimeout(300);
await p.screenshot({ path: `${OUT}/teacher-comms-students.png` });
ok('teacher: «selected students» lists his students by name', (await p.locator('[data-stu]').count()) >= 1 && (await p.locator('.cm-students').innerText()).includes('طالب ثان تجريبي'));
await p.selectOption('#cm-grade', { index: 1 });
ok('comms: grade filter narrows the section list and the count', (await p.locator('#cm-sec option').count()) >= 2 && (await p.locator('#cm-mode option').first().innerText()).includes('(1)'));
await p.selectOption('#cm-sec', { index: 1 });
ok('comms: grade then section filter keeps the matching student visible', await p.locator('[data-stu]').first().isVisible());
await p.selectOption('#cm-grade', ''); await p.selectOption('#cm-sec', '');
await p.selectOption('#cm-mode', 'all');
const otherCourse = (await asRole('22222222-2222-2222-2222-222222222222', 'select to_jsonb(public.staff_my_students(3)) r')).data;
ok('comms: students list does not depend on the selected course (flagged not enrolled there)', otherCourse.length >= 1 && otherCourse[0].enrolled === false && otherCourse[0].name);
const msgOther = await asRole('22222222-2222-2222-2222-222222222222', "select to_jsonb(public.staff_send_comm($1::jsonb)) r", [JSON.stringify({ kind: 'message', title: 'رسالة عامة', course: 3, target: { mode: 'all' } })]);
ok('comms: a message reaches his students even when another course is selected', msgOther.data?.n >= 1, JSON.stringify(msgOther.error));
await p.click('[data-tpl="0"]'); await p.click('#cm-send');
await p.waitForSelector('.cm-item');
ok('teacher: template message sent to his students and listed with read stats', (await p.locator('.cm-item').first().innerText()).includes('قرأها 0 من 1'));
const tComm = (await pool.query("select id from public.comms where sender_id = (select id from auth.users where email = 'view@chem21.local') order by id desc limit 1")).rows[0].id;
await asRole(sid, 'select public.student_comm_reply($1, 2) r', [tComm]);
await p.reload(); await p.waitForSelector('.cm-item');
ok('teacher: sees that a student needs help', (await p.locator('.cm-item').first().innerText()).includes('يحتاج مساعدة'));
await p.click('[data-detail]'); await p.waitForSelector('.cm-detail table');
ok('teacher: detail lists the recipient and the reply', (await p.locator('.cm-detail table').innerText()).includes('يحتاج مساعدة'));
await p.click('input[name=cm-kind][value=task]'); await p.fill('#cm-title', 'مهمة جديدة'); await p.fill('#cm-n', '3'); await p.click('#cm-send');
ok('teacher: task with fewer than 5 questions refused', await p.locator('.toast', { hasText: 'بين 5 و200' }).waitFor({ timeout: 5000 }).then(() => true, () => false));
await p.fill('#cm-n', '10'); await p.fill('#cm-acc', '60'); await p.fill('#cm-reward', '10'); await p.click('#cm-send'); await p.waitForFunction(() => document.querySelectorAll('.cm-item').length >= 3, null, { timeout: 8000 });
ok('teacher: task sent (auto-checked) with its reward shown', (await p.locator('.cm-item').first().innerText()).includes('مهمة') && (await p.locator('.cm-item').first().innerText()).includes('مكافأة 10 نقطة'));
const otherStu = (await asRole('22222222-2222-2222-2222-222222222222', "select to_jsonb(public.staff_send_comm($1::jsonb)) r", [JSON.stringify({ kind: 'message', title: 'رسالة', target: { mode: 'students', students: ['33333333-3333-3333-3333-333333333333'] } })]));
ok('teacher cannot message a student outside his assignment', !!otherStu.error);
await p.screenshot({ path: `${OUT}/teacher-comms.png`, fullPage: true });
await pool.query('delete from public.comms');
await p.goto(BASE + '#/progress');
ok('teacher: «رصيد الدرجات» is a tab of the students section', await p.locator('.subtabs a[href="#/grades"]').waitFor({ timeout: 8000 }).then(() => true, () => false));
await p.goto(BASE + '#/grades'); await p.waitForSelector('tr[data-id]');
ok('teacher: grade balance lists the assigned student with 1 pending', (await p.locator('tr[data-id]').first().innerText()).includes('طالب ثان تجريبي') && (await p.locator('.hero .badge.warn').innerText()).includes('1 درجة'));
await p.screenshot({ path: `${OUT}/teacher-grades.png`, fullPage: true });
ok('grades: filters and sorting controls shown, «pending» is the default view', (await p.locator('.tg-seg button.on').innerText()).includes('بانتظار الرصد') && await p.locator('#tg-sortsel').isVisible() && await p.locator('#tg-grade').isVisible() && await p.locator('#tg-sec').isVisible());
await p.fill('#tg-q', 'لا يوجد هذا الاسم'); await p.waitForSelector('.empty');
ok('grades: search with no match shows an empty state', (await p.locator('#tg-box .empty').innerText()).includes('لا نتائج'));
await p.fill('#tg-q', ''); await p.waitForSelector('tr[data-id]');
await p.click('.tg-seg button[data-st="recorded"]');
ok('grades: «recorded only» hides students who still have pending grades', (await p.locator('tr[data-id]').count()) === 0);
await p.click('.tg-seg button[data-st="pending"]'); await p.waitForSelector('tr[data-id]');
await p.selectOption('#tg-sortsel', 'name');
ok('grades: sort changes the header marker', (await p.locator('.tg-sort.on').innerText()).includes('الطالب'));
await p.click('[data-sort="pending"]');
ok('grades: clicking a header sorts by it', (await p.locator('.tg-sort.on').innerText()).includes('بانتظار الرصد'));
ok('grades: bulk bar offers «record picked» (disabled until a pick)', await p.locator('#tg-rec-picked').isDisabled());
await p.check('[data-pick]');
p.once('dialog', d => d.accept());
await p.click('#tg-rec-picked'); await p.waitForFunction(() => !document.querySelector('[data-pick]'), null, { timeout: 8000 });
ok('teacher: recorded — nothing pending', (await pool.query("select count(*)::int n from public.grade_redemptions where status = 'recorded'")).rows[0].n === 1);
await p.goto(BASE + '#/grades'); await p.waitForSelector('#cp-card #cp-make');
await p.fill('#cp-pts', '500'); await p.fill('#cp-note', 'مبالغ فيه'); await p.click('#cp-make');
ok('teacher: coupon above the teacher limit refused', await p.locator('.toast', { hasText: 'الحد الأقصى لكوبون المعلم' }).waitFor({ timeout: 5000 }).then(() => true, () => false));
await p.fill('#cp-pts', '50'); await p.fill('#cp-note', 'مشاركة متميزة'); await p.click('#cp-make'); await p.waitForSelector('#cp-fresh');
const tCode = (await p.locator('#cp-fresh .cp-code').innerText()).trim();
ok('teacher: coupon issued, code shown with a copy button', /^[A-Z2-9]{4}-[A-Z2-9]{4}$/.test(tCode) && await p.locator('#cp-copy').isVisible());
await p.screenshot({ path: `${OUT}/teacher-coupons.png`, fullPage: true });
ok('teacher coupon redeemable by the teacher\'s assigned student', (await asRole(sid, 'select to_jsonb(public.student_redeem_coupon($1)) r', [tCode])).data.ok === true);
await pool.query(`delete from public.grade_redemptions; delete from public.practice_sessions where settings @> '{"e2e":true}'`);
await pool.query('delete from public.point_coupons');
ok('teacher (viewer): no students admin link', !(await navShown('students')));
// مدير المدرسة: الأسئلة ولوحة المؤشرات فقط
await p.click('#logout'); await p.waitForSelector('#l-user');
await p.fill('#l-user', 'principal1'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]'); await p.waitForSelector('#logout');
const navOf = async () => p.$$eval('.nav a', as => as.filter(a => !a.hidden).map(a => a.dataset.nav));
ok('principal: role label', (await p.locator('#userbox').innerText()).includes('مدير المدرسة'));
ok('principal: nav = home, course, bank, dashboard, impact', JSON.stringify(await navOf()) === JSON.stringify(['home', 'course', 'bank', 'reports', 'impact']), JSON.stringify(await navOf()));
await p.goto(BASE + '#/reports'); await p.waitForSelector('.d-cols');
ok('principal: dashboard with weekly + section charts, no revisions/notes', (await p.locator('.d-col').count()) === 8 && (await p.locator('.d-bars').count()) >= 4 && !(await p.locator('#revs').count()));
await p.screenshot({ path: `${OUT}/dashboard-principal.png`, fullPage: true });
ok('principal: dashboard shows no student names', !(await p.locator('main').innerText()).includes('طالب ثان تجريبي'));
await p.goto(BASE + '#/progress'); await p.waitForTimeout(600);
ok('principal: progress page blocked', (await p.locator('main').innerText()).includes('غير متاحة لدورك'));
const prinProg = await p.evaluate(async () => (await fetch(location.origin + '/mock/rpc/teacher_progress', { method: 'POST',
  headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: '{}' })).json());
ok('principal: database rejects student names', !!prinProg.error);
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForSelector('#mcq-list .q');
ok('principal: questions readable, no review tools', (await p.locator('.review-panel, [data-add], #notes-card').count()) === 0);
// المشرف التربوي: اطلاع + منشئ الاختبارات + لوحة المؤشرات، دون تعديل
await p.click('#logout'); await p.waitForSelector('#l-user');
await p.fill('#l-user', 'super1'); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]'); await p.waitForSelector('#logout');
ok('supervisor: nav includes exam builder + dashboard + impact, no progress/notes/accounts', JSON.stringify(await navOf()) === JSON.stringify(['home', 'course', 'bank', 'exam', 'reports', 'impact']), JSON.stringify(await navOf()));
await p.goto(BASE + '#/exam'); await p.waitForSelector('#x-build', { timeout: 20000 });
await p.click('#x-build'); await p.waitForSelector('.set-key .answer-grid.key');
ok('supervisor: exam built with its answer key', /[أبج]/.test(await p.locator('.set-key .answer-grid.key').first().innerText()));
const supExam = await p.evaluate(async () => (await fetch(location.origin + '/mock/rpc/get_exam_answers', { method: 'POST',
  headers: { 'content-type': 'application/json', authorization: localStorage.getItem('mocktok') }, body: JSON.stringify({ p_ids: Array.from({ length: 101 }, (_, i) => i + 1) }) })).json());
ok('database: one exam key request is capped at 100 questions', !!supExam.error);
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForSelector('#mcq-list .q');
await p.locator('[data-mode="review"]').click(); await p.waitForTimeout(500);
await p.goto(BASE + '#/bank'); await p.waitForSelector('#bank-count', { timeout: 15000 });
ok('supervisor: bank visible without answers or sheets', (await p.locator('[data-sheet], [data-pick], [data-export], #bank-list .opt.correct').count()) === 0, JSON.stringify(await Promise.all(['[data-sheet]', '[data-pick]', '[data-export]', '#bank-list .opt.correct'].map(s => p.locator(s).count()))));
await p.goto(BASE + '#/objective/C1-L1-O14'); await p.waitForSelector('#mcq-list .q');
await p.locator('[data-mode="review"]').click(); await p.waitForTimeout(500);
ok('supervisor: answers visible, no edit/review tools', (await p.locator('#mcq-list .answer:visible').count()) === 7 && (await p.locator('.q-tools, .review-panel, [data-add]').count()) === 0);

// مستوى «النخبة»: من حلّ 80% من أسئلة المقرر يُكافأ على المراجعة (بعد 7 أيام من آخر محاولة، 50 في اليوم، 250 = 100 نقطة بصحة 80%)
{
  const { rows: [eu] } = await pool.query(`insert into auth.users (email) values ('elite1@chem21.local') returning id`);
  await pool.query(`update public.profiles set role = 'student', managed = true, section = 'نخبة', display_name = 'طالب النخبة' where user_id = $1`, [eu.id]);
  await pool.query(`insert into public.course_enrollments (user_id, course_id) values ($1, 1) on conflict do nothing`, [eu.id]);
  const ids = (await pool.query(`select q.id from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id
    join public.chapters c on c.id = l.chapter_id where c.course_id = 1 and q.type = 'mcq' and q.status = 'approved' and not q.excluded order by q.id`)).rows.map(r => r.id);
  const need = Math.ceil(0.80 * ids.length);
  const base = (await pool.query(`select greatest(coalesce(max(started_at), now()), now()) + interval '1 hour' b from public.rank_terms`)).rows[0].b;
  const sess = async (at, qids) => (await pool.query(`insert into public.practice_sessions (user_id, settings, question_ids, total, created_at) values ($1, '{"e2e":"elite"}', $2, $3, $4) returning id`,
    [eu.id, qids, qids.length, at])).rows[0].id;
  const add = (s0, qids, at0, gap, correctN) => pool.query(`insert into public.practice_answers (session_id, question_id, choice, correct, answered_at)
    select $1, q, 0, i <= $4, $2::timestamptz + (i * $3 * interval '1 second') from unnest($5::bigint[]) with ordinality t(q, i)`, [s0, at0, gap, correctN, qids]);
  const elite = async () => (await asRole(eu.id, 'select public.student_leaderboard(1) r')).data?.me;
  // أقل من العتبة بسؤال واحد: ليس في النخبة
  const s1 = await sess(base, ids.slice(0, need - 1));
  await add(s1, ids.slice(0, need - 1), base, 10, need - 1);
  let me = await elite();
  ok('elite: below 80% of approved questions is not elite, progress shown', me && me.elite === false && me.eliteNew === false && me.eliteHave === need - 1 && me.eliteNeed === need, JSON.stringify(me && { e: me.elite, h: me.eliteHave, n: me.eliteNeed, need }));
  const s2 = await sess(new Date(+base + 6 * 3600e3), [ids[need - 1]]);
  await add(s2, [ids[need - 1]], new Date(+base + 6 * 3600e3 + 20e3), 10, 1);
  me = await elite();
  ok('elite: reaching 80% flags the one-time congratulation', me?.elite === true && me.eliteNew === true, JSON.stringify(me && { e: me.elite, n: me.eliteNew }));
  await asRole(eu.id, 'select public.student_elite_seen()');
  me = await elite();
  ok('elite: congratulation is shown once (seen flag stored on the account)', me?.elite === true && me.eliteNew === false);
  // مراجعة بعد يومين فقط: لا تُحتسب (أقل من 7 أيام)
  const early = ids.slice(300, 305);
  const s3 = await sess(new Date(+base + 2 * 86400e3), early);
  await add(s3, early, new Date(+base + 2 * 86400e3 + 20e3), 10, 5);
  const before = await elite();
  // 260 مراجعة بعد 8 أيام فأكثر، 50 في اليوم (والـ 51 في يوم سادس لا تُحتسب)، صحيح منها أول 210
  const rev = ids.slice(0, 260);
  for (let d = 0; d < 6; d++) {
    const part = rev.slice(d * 50, d * 50 + 50); if (!part.length) break;
    const at = new Date(+base + (8 + d) * 86400e3);
    const sx = await sess(at, part);
    await add(sx, part, new Date(+at + 20e3), 10, Math.max(0, Math.min(50, 210 - d * 50)));
  }
  // إجابة 51 في اليوم الأول: سؤال آخر (لم يُراجع) لا تُحتسب لتجاوز السقف
  const extra = ids.slice(400, 401), atx = new Date(+base + 8 * 86400e3 + 3600e3);
  await add(await sess(atx, extra), extra, new Date(+atx + 20e3), 10, 1);
  me = await elite();
  ok('elite: entered; 260 counted reviews (gap < 7 days and the 51st of a day excluded), 1 block rewarded = +100',
    me?.elite === true && me.eliteN === 260 && me.eliteBonus === 100 && me.eliteCurK === 0 && Math.round((me.score - before.score) * 10) / 10 >= 100,
    JSON.stringify(me && { e: me.elite, n: me.eliteN, b: me.eliteBonus, k: me.eliteCurK, s: me.score, s0: before?.score }));
  // دفعة صحتها أقل من 80% لا تُكافأ
  const low = ids.slice(260, 510);
  for (let d = 0; d < 5; d++) {
    const part = low.slice(d * 50, d * 50 + 50), at = new Date(+base + (20 + d) * 86400e3);
    await add(await sess(at, part), part, new Date(+at + 20e3), 10, d < 4 ? 30 : 30);
  }
  me = await elite();
  ok('elite: a block under 80% accuracy earns nothing', me?.eliteN === 510 && me.eliteBonus === 100, JSON.stringify(me && { n: me.eliteN, b: me.eliteBonus }));
  await pool.query(`delete from public.practice_sessions where settings @> '{"e2e":"elite"}'`);
  await pool.query(`delete from auth.users where email = 'elite1@chem21.local'`);
}
} catch (e) { results.push('FAIL exception: ' + why(e)); await p.screenshot({ path: `${OUT}/supa-fail.png` }); }
// تعدد المواد: كل ملف خطوات مستقل، فلا يمنعه توقف ما قبله
for (const [name, steps] of [['subjects', subjectsSteps], ['subjects-p4', subjectsP4Steps]]) {
  try { await steps({ p, ok, pool, asRole, BASE, OUT }); }
  catch (e) { results.push(`FAIL exception (${name}): ${why(e)}`); await p.screenshot({ path: `${OUT}/${name}-fail.png` }); }
}
console.log(results.join('\n'));
console.log(errors.length ? 'ERRORS:\n' + errors.join('\n') : 'no console errors');
await browser.close(); server.close(); await pool.end();
process.exit(results.some(r => r.startsWith('FAIL')) || errors.length ? 1 : 0);
