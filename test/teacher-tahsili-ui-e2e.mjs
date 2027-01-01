// اختبار واجهة «إسناد مواد التحصيلي للمعلمين» بالمتصفح على قاعدة محلية فيها schema.sql وseed-tahsili وseed-foundation.sql.
// المالك يسند الفيزياء وحدها من «حسابات الفريق»، ثم يدخل المعلم فلا يرى في أي صفحة مادة غيرها. المحاكي نفسه في test/foundation-ui-e2e.mjs.
// التشغيل: PGURL=postgres://postgres@localhost:54329/t1 PG_MODULE=<مسار وحدة pg وبجوارها katex> node test/teacher-tahsili-ui-e2e.mjs <مجلد الصور>
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const { chromium } = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright');
const pg = createRequire(process.env.PG_MODULE + '/')('pg');
const pool = new pg.Pool({ connectionString: process.env.PGURL });
const OUT = process.argv[2] || '.', PORT = Number(process.env.E2E_PORT || 8769);
const SDK = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/+esm';
const q = (s, a) => pool.query(s, a);

// الإعداد: مالك، ومعلم بلا إسناد، وثلاثة طلاب، ومقرر فيزياء جاهز
const US = ['ttown', 'ttphys', 'ttst1', 'ttst2', 'ttst3'];
await q(`delete from auth.users where email = any($1)`, [US.map(u => u + '@chem21.local')]);
await q(`insert into auth.users (email) select unnest($1::text[])`, [US.map(u => u + '@chem21.local')]);
await q(`update public.profiles set role = 'admin', display_name = 'مالك المشروع' where email = 'ttown@chem21.local'`);
await q(`update public.profiles set role = 'viewer', staff = true, display_name = 'أ. فهد (فيزياء)' where email = 'ttphys@chem21.local'`);
await q(`update public.profiles set role = 'student', managed = true, staff = false, grade = 'الثالث الثانوي', section = '3/1', profile_confirmed = true, rank_since = null,
  display_name = case email when 'ttst1@chem21.local' then 'سالم أحمد' when 'ttst2@chem21.local' then 'نواف خالد' else 'تركي سعد' end where email like 'ttst_@chem21.local'`);
await q(`update public.courses set status = 'ready' where kind = 'tahsili'`);
await q(`insert into public.subjects (id, name, icon, color, sort_order) values ('phys', 'الفيزياء', 'atom', 'navy', 2) on conflict do nothing`);
await q(`insert into public.courses (code, title, grade, term, status, subject_id, sort_order, country) select 'فيزياء 1', 'فيزياء 1', 'الأول الثانوي', 'الأول', 'ready', 'phys', 50, 'السعودية' where not exists (select 1 from public.courses where subject_id = 'phys' and grade = 'الأول الثانوي' and term = 'الأول')`);
await q(`insert into public.course_enrollments (user_id, course_id) select p.user_id, c.id from public.profiles p, public.courses c where p.email like 'ttst_@chem21.local' and c.kind = 'tahsili'`);
await q(`update public.questions set status = 'approved' where id in (select question_id from public.question_concepts)`);
await q(`update public.foundation_lessons set status = 'approved'`);
await q(`update public.rank_terms set started_at = now() - interval '30 days' where started_at > now() - interval '30 days'`);
// تدريب الطلاب في المواد الأربع
await q(`with s as (insert into public.practice_sessions (user_id, settings, question_ids, total, created_at)
    select p.user_id, '{}', '{}', 40, now() - g * interval '1 day' from public.profiles p, generate_series(1, 4) g where p.email like 'ttst_@chem21.local' returning id, created_at),
  qs as (select q.id, row_number() over (partition by ch.number order by q.objective_id, q.id) n, ch.number from public.questions q join public.objectives o on o.id = q.objective_id join public.lessons l on l.id = o.lesson_id
    join public.chapters ch on ch.id = l.chapter_id join public.courses c on c.id = ch.course_id where c.kind = 'tahsili' and q.status = 'approved' and not q.excluded)
  insert into public.practice_answers (session_id, question_id, choice, correct, answered_at)
  select s.id, qs.id, 0, (qs.id + s.id) % 4 > 0, s.created_at + (qs.n * 4 + qs.number) * interval '15 seconds' from s, qs where qs.n between 1 + 12 * (s.id % 4) and 12 + 12 * (s.id % 4)`);

async function asRole(uid, sql, params) {
  const c = await pool.connect();
  try {
    await c.query('begin'); await c.query(`set local role ${uid ? 'authenticated' : 'anon'}`);
    await c.query(`select set_config('request.jwt.claim.sub', $1, true)`, [uid || '']);
    const r = await c.query(sql, params); await c.query('commit');
    return { data: r.rows[0]?.r ?? null, error: null };
  } catch (e) { await c.query('rollback'); return { data: null, error: { message: e.message, code: e.code } }; } finally { c.release(); }
}
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml', '.json': 'application/json' };
let legacy = false; // محاكاة قاعدة لم تُحدَّث بعد: الدوال لا ترجع مواد التحصيلي
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname.startsWith('/mock/')) {
    let body = ''; for await (const ch of req) body += ch;
    const b = body ? JSON.parse(body) : {}, uid = req.headers.authorization || null;
    let out;
    if (url.pathname === '/mock/login') {
      const r = await q('select id from auth.users where email = $1', [b.email]);
      out = r.rows[0] ? { uid: r.rows[0].id } : { error: { message: 'Invalid login credentials' } };
    } else {
      const fn = url.pathname.slice('/mock/rpc/'.length);
      if (!/^[a-z_]+$/.test(fn) || fn.startsWith('_')) out = { error: { message: 'not found', code: '42883' } };
      else {
        const meta = await q(`select unnest(proargnames) n, unnest(proargtypes::regtype[]::text[]) t from pg_proc where proname = $1 and pronamespace = 'public'::regnamespace`, [fn]);
        const names = Object.keys(b), typ = n => meta.rows.find(r => r.n === n)?.t || 'text';
        out = await asRole(uid, `select to_jsonb(public.${fn}(${names.map((n, i) => `${n} => $${i + 1}::${typ(n)}`).join(', ')})) r`,
          names.map(n => (b[n] !== null && typeof b[n] === 'object' && !/\[\]$/.test(typ(n)) ? JSON.stringify(b[n]) : b[n])));
        if (legacy && fn === 'admin_get_teacher') delete out.data.tahsili;
      }
    }
    res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(out)); return;
  }
  let file = path.join(root, decodeURIComponent(url.pathname.replace(/^\/Bank\//, '/')));
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!file.startsWith(root) || !fs.existsSync(file)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream' }); res.end(fs.readFileSync(file));
}).listen(PORT);
const FAKE_SDK = `
const M = location.origin + '/mock';
export function createClient() {
  let token = localStorage.getItem('mocktok');
  const post = (p, b) => fetch(M + p, { method: 'POST', headers: { 'content-type': 'application/json', ...(token ? { authorization: token } : {}) }, body: JSON.stringify(b || {}) }).then(r => r.json());
  return { rpc: (fn, args) => post('/rpc/' + fn, args),
    auth: { signInWithPassword: async ({ email }) => { const r = await post('/login', { email }); if (r.error) return { error: r.error }; token = r.uid; localStorage.setItem('mocktok', token); return { data: {} }; },
      signOut: async () => { token = null; localStorage.removeItem('mocktok'); return {}; } },
    from: () => ({ select: () => ({ eq: () => ({ single: async () => ({ data: null }) }) }) }),
    functions: { invoke: async () => ({ data: null, error: { message: 'n/a' } }) } };
}`;
const results = [], errors = [];
const ok = (n, v, x = '') => { const s = `${v ? 'PASS' : 'FAIL'} ${n}${x !== '' ? ' — ' + x : ''}`; results.push(s); console.log(s); };
const browser = await chromium.launch();
const KATEX = path.join(path.dirname(createRequire(process.env.PG_MODULE + '/').resolve('katex/package.json')), 'dist');
const BASE = `http://localhost:${PORT}/Bank/public/`;
async function newPage(opts) {
  const ctx = await browser.newContext({ locale: 'ar', deviceScaleFactor: 2, ...opts });
  await ctx.route(SDK, r => r.fulfill({ contentType: 'text/javascript', body: FAKE_SDK, headers: { 'access-control-allow-origin': '*' } }));
  await ctx.route('https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/**', r => r.fulfill({ path: path.join(KATEX, r.request().url().split('/dist/')[1]), headers: { 'access-control-allow-origin': '*' } }));
  await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  p.on('pageerror', e => errors.push('pageerror: ' + e.message));
  p.on('console', m => { if (m.type() === 'error' && !/fonts|ERR_FAILED|404/.test(m.text())) errors.push('console: ' + m.text()); });
  return p;
}
const login = async (p, user) => { await p.goto(BASE + '#/'); await p.fill('#l-user', user); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]'); await p.waitForSelector('#userbox #logout'); };
const shot = async (p, n, o = {}) => { await p.addStyleTag({ content: '.toast, #toast { visibility: hidden !important }' }); return p.screenshot({ path: path.join(OUT, n + '.png'), ...o }); };
const IPAD = { viewport: { width: 1180, height: 820 } }, PHONE = { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true };
const settle = p => p.waitForTimeout(500);

try {
  // ---------- المالك ----------
  const o = await newPage(IPAD); await login(o, 'ttown');
  await o.goto(BASE + '#/team');
  const row = o.locator('tr[data-user="ttphys"]'), box = o.locator('.tm-assign');
  const open = async () => { await row.locator('.tm-assign-btn').click(); await box.locator('.tm-pick .tm-chk').first().waitFor(); };
  const tah = n => box.locator(`.tm-t[value="${n}"]`), picked = () => box.locator('.tm-tah .tm-chk:has(:checked)').allInnerTexts().then(a => a.map(x => x.trim()));
  const courseBox = t => box.locator('.tm-courses .tm-chk', { hasText: new RegExp(t) }).locator('input');
  await row.waitFor(); await open();
  ok('خيارات المواد مخفية قبل اختيار التحصيلي', !(await box.locator('.tm-tah').isVisible()));
  await courseBox('^\\s*فيزياء').first().check(); await courseBox('التحصيلي').check();
  ok('تظهر المواد الأربع عند اختياره', (await box.locator('.tm-t').count()) === 4 && (await box.locator('.tm-tah').isVisible()));
  await box.locator('.tm-all').click(); await box.locator('.tm-asave').click();
  ok('لا يُحفظ بلا مادة', (await box.count()) === 1 && /مادة واحدة/.test(await box.locator('.tm-tah-now').innerText()));
  await tah(3).click();
  ok('وصف ما سيراه', /الفيزياء فقط/.test(await box.locator('.tm-tah-now').innerText()));
  await box.locator('.tm-courses').scrollIntoViewIfNeeded(); await shot(o, 'owner-ipad');
  await box.locator('.tm-asave').click(); await box.waitFor({ state: 'detached' });
  ok('الملخص في الجدول', /التحصيلي: الفيزياء/.test(await row.locator('.tm-sum').innerText()));
  await o.reload(); await row.waitFor(); await open();
  ok('يُحفظ الاختيار', (await box.locator('.tm-tah .tm-chk:has(:checked)').allInnerTexts().then(a => a.map(x => x.trim()))).join() === 'الفيزياء' && /التحصيلي: الفيزياء/.test(await row.locator('.tm-sum').innerText()));
  legacy = true; await row.locator('.tm-assign-btn').click(); await open();
  ok('قاعدة غير محدَّثة: لا خيارات ولا خطأ', (await box.locator('.tm-tah').count()) === 0 && (await courseBox('التحصيلي').isChecked()));
  legacy = false;
  const op = await newPage(PHONE); await login(op, 'ttown'); await op.goto(BASE + '#/team');
  await op.locator('tr[data-user="ttphys"] .tm-assign-btn').click(); await op.locator('.tm-tah').scrollIntoViewIfNeeded(); await settle(op); await shot(op, 'owner-phone');
  ok('الجوال: الخيارات داخل الشاشة', await op.locator('.tm-tah').evaluate(el => { const r = el.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth + 1; }));

  // معلم يرى المواد الأربع (بلا تحديد محفوظ): إلغاء مادة يجب أن يظهر فورًا ولو بقي المؤشر فوقها
  await q(`delete from public.teacher_tahsili_subjects`);
  await o.reload(); await row.waitFor(); await open();
  ok('بلا تحديد: الأربع محددة', (await picked()).length === 4);
  await shot(o, 'owner-all-ipad');
  for (const n of [1, 2, 4]) await tah(n).click();
  ok('إلغاء ثلاث مواد: تبقى الفيزياء', (await picked()).join() === 'الفيزياء' && /الفيزياء فقط/.test(await box.locator('.tm-tah-now').innerText()));
  await shot(o, 'owner-phys-ipad');
  await box.locator('.tm-asave').click(); await box.waitFor({ state: 'detached' });
  ok('يُحفظ ويظهر في الجدول', /التحصيلي: الفيزياء/.test(await row.locator('.tm-sum').innerText()));
  // ---------- المعلم ----------
  const t = await newPage(IPAD); await login(t, 'ttphys');
  const OTHERS = /الكيمياء|الأحياء|الرياضيات/;
  const body = async () => t.locator('#app').innerText();
  const go = async (h, sel) => { await t.goto(BASE + h); await t.waitForSelector(sel); await settle(t); };
  await t.locator('.th-courses li', { hasText: 'للتحصيلي' }).locator('button').click(); await settle(t);
  await go('#/', '.th-class');
  ok('الرئيسية: الفيزياء وحدها', /حصة التحصيلي · الفيزياء/.test(await body()) && !OTHERS.test(await body())); await shot(t, 'teacher-home-ipad');
  ok('الترويسة: الفيزياء وحدها', !OTHERS.test(await t.locator('.topbar').innerText()));
  await go('#/course', '.chapter-card');
  ok('صفحة المقرر: مادة واحدة', (await t.locator('.chapter-card').count()) === 1 && !OTHERS.test(await body())); await shot(t, 'teacher-course-ipad');
  await go('#/foundation', '.fd-tile');
  ok('التأسيس: كتب الفيزياء بلا مبدّل مواد', (await t.locator('.fd-subj').count()) === 0 && /فيزياء/.test(await body()) && !OTHERS.test(await body())); await shot(t, 'teacher-foundation-ipad');
  await go('#/foundation/class', '.fd-hero');
  ok('إتقان طلابي: الفيزياء', /إتقان طلابي · الفيزياء/.test(await body()) && (await t.locator('.fd-subj').count()) === 0);
  await go('#/foundation/bank', '.fb-units');
  ok('أسئلة التجميعات: الفيزياء', /للحصة · الفيزياء/.test(await body()) && (await t.locator('.fd-subj').count()) === 0); await shot(t, 'teacher-bank-ipad');
  for (const h of ['#/foundation/subject/chem', '#/foundation/class/bio', '#/foundation/bank/math', '#/foundation/chem.stoich.limiting', '#/foundation/chem.stoich.limiting/present', '#/foundation/chem.stoich.limiting/plan', '#/foundation/book/chem1', '#/foundation/qs/chem~u5']) {
    await go(h, '.empty'); ok(`رابط غير مسند: ${h}`, /غير مسندة لك/.test(await body()) && (await t.locator('.empty .btn').getAttribute('href')) === '#/foundation/subject/phys');
  }
  await shot(t, 'teacher-blocked-ipad');
  await go('#/chapter/2', '#app .notice, #app .empty, #app .error'); ok('رابط الكيمياء في المواد: مغلق', /غير موجود/.test(await body()));
  await go('#/exam', '.ex-chs');
  ok('منشئ الاختبار: الفيزياء وحدها', !OTHERS.test(await t.locator('.ex-chs').innerText()) && /الفيزياء/.test(await t.locator('.ex-chs').innerText())); await shot(t, 'teacher-exam-ipad');
  await go('#/progress', 'table.list');
  ok('التقدم: تنبيه أن الأرقام لمادته', /محسوبة على الفيزياء وحدها/.test(await body()) && !/نفسه الذي يراه/.test(await body())); await shot(t, 'teacher-progress-ipad');
  await go('#/reports', '.d-grid'); await t.waitForTimeout(800);
  ok('اللوحة: الفيزياء وحدها', !OTHERS.test(await body()) && /محسوبة على الفيزياء وحدها/.test(await body())); await shot(t, 'teacher-dashboard-ipad', { fullPage: true });
  await go('#/comms', '#app h1'); ok('المهام تعمل', !OTHERS.test(await body()));
  // مقرره الدراسي: لا تنبيه
  await go('#/', '.th-courses'); await t.locator('.th-courses li', { hasText: /فيزياء/ }).filter({ hasNotText: 'للتحصيلي' }).locator('button').click(); await settle(t);
  await go('#/progress', '#app h1'); ok('مقرره الدراسي: لا تنبيه التحصيلي', !/محسوبة على/.test(await body()));
  const tp = await newPage(PHONE); await login(tp, 'ttphys');
  await tp.locator('.th-courses li', { hasText: 'للتحصيلي' }).locator('button').click(); await settle(tp);
  await tp.goto(BASE + '#/'); await tp.waitForSelector('.th-class'); await tp.waitForTimeout(900); await shot(tp, 'teacher-home-phone');
  await tp.goto(BASE + '#/foundation'); await tp.waitForSelector('.fd-tile'); await settle(tp); await shot(tp, 'teacher-foundation-phone');

  // ---------- مادتان ----------
  await q(`insert into public.teacher_tahsili_subjects (teacher_id, number) select user_id, 4 from public.profiles where email = 'ttphys@chem21.local'`);
  await t.goto(BASE + '#/foundation'); await t.reload(); await t.waitForSelector('.fd-subj');
  ok('مادتان: المبدّل بهما فقط', (await t.locator('.fd-subj a').allInnerTexts()).map(x => x.trim()).join() === 'الفيزياء,الرياضيات');
} catch (e) { for (const x of browser.contexts().at(-1).pages()) await shot(x, 'fail').catch(() => {}); ok('توقف الاختبار: ' + e.message.split('\n')[0], false, e.stack.split('\n').find(l => /ui-e2e/.test(l)) || ''); }
ok('لا أخطاء في المتصفح', !errors.length, errors.slice(0, 4).join(' | '));
console.log(`\n${results.filter(r => r.startsWith('PASS')).length} ناجح، ${results.filter(r => r.startsWith('FAIL')).length} فاشل`);
await browser.close(); server.close(); await pool.end();
process.exit(results.some(r => r.startsWith('FAIL')) ? 1 : 0);
