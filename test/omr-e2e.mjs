// اختبار التصحيح الآلي (OMR) بالمتصفح من البداية للنهاية على قاعدة PostgreSQL محلية (كما في test/supabase-e2e.mjs):
//   منشئ الاختبارات (نموذجان) ← حفظ للتصحيح الآلي ← إصدار أوراق شخصية وطباعتها ← رسم الورقة المطبوعة صورةً وتظليلها
//   وتصويرها مائلة بإضاءة متدرجة ← رفعها في شاشة المسح ← اعتماد آلي/تكرار/مراجعة ← انقطاع الإنترنت ثم الإرسال
//   ← المسح المتتابع بكاميرا مُحاكاة (ملف فيديو) ← المراجعة البشرية ← النتائج وتحليل الأسئلة.
// التشغيل: PGURL=postgres://postgres@localhost:54329/sbtest PG_MODULE=<مجلد فيه pg و qrcode-generator و jsqr> node test/omr-e2e.mjs <مجلد الإخراج>
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { analysisSteps } from './omr-analysis-steps.mjs';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(execSync('npm root -g').toString().trim() + '/');
const { chromium } = require('playwright');
const mods = process.env.PG_MODULE;
const pg = createRequire(mods + '/')('pg');
const pool = new pg.Pool({ connectionString: process.env.PGURL });
const OUT = process.argv[2] || fs.mkdtempSync(path.join(os.tmpdir(), 'omr-e2e-'));
fs.mkdirSync(OUT, { recursive: true });
const results = [], errors = [];
const ok = (n, v, extra = '') => { results.push(`${v ? 'PASS' : 'FAIL'} ${n}${extra ? ' — ' + extra : ''}`); };
const q = (sql, p) => pool.query(sql, p).then(r => r.rows);
// فشل غير متوقع: اطبع ما تجمّع من نتائج وأخطاء الصفحة قبل الخروج
process.on('uncaughtException', e => { console.log(results.join('\n')); console.log('ERROR', e.message.split('\n')[0], '| page errors:', errors.join(' | ')); process.exit(1); });

// ---------- البيانات ----------
const T = 'cccccccc-0000-0000-0000-000000000001';
const S = [1, 2, 3, 4, 5].map(i => `dddddddd-0000-0000-0000-00000000000${i}`);
const NAMES = ['سارة الأولى', 'نورة الثانية', 'هند الثالثة', 'ريم الرابعة', 'لينا الخامسة'];
await q(`delete from public.omr_exams where created_by = $1`, [T]);
await q(`delete from auth.users where id = any($1) or email like 'st8000_@chem21.local'`, [[T, ...S]]);
await q(`insert into auth.users (id, email) select unnest($1::uuid[]), unnest($2::text[])`, [[T, ...S], ['omrt@chem21.local', ...S.map((_, i) => `st8000${i + 1}@chem21.local`)]]);
await q(`update public.profiles set role = 'viewer', display_name = 'معلمة التجربة' where user_id = $1`, [T]);
for (let i = 0; i < S.length; i++) await q(`update public.profiles set role = 'student', managed = true, section = '2', display_name = $2 where user_id = $1`, [S[i], NAMES[i]]);
await q(`insert into public.course_enrollments (user_id, course_id) select unnest($1::uuid[]), 1`, [S]);
await q(`insert into public.teacher_courses (teacher_id, course_id) values ($1, 1)`, [T]);
await q(`insert into public.teacher_students (teacher_id, student_id) select $1, unnest($2::uuid[])`, [T, S]);
await q(`update public.courses set status = 'ready' where id = 1`);

// ---------- خادم محلي ومحاكي supabase-js (كما في supabase-e2e.mjs) ----------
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
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname.startsWith('/mock/')) {
    let body = ''; for await (const ch of req) body += ch;
    const b = body ? JSON.parse(body) : {}, uid = req.headers.authorization || null;
    let out;
    if (url.pathname === '/mock/login') {
      const r = await pool.query('select id from auth.users where email = $1', [b.email]);
      out = r.rows[0] ? { uid: r.rows[0].id } : { error: { message: 'Invalid login credentials' } };
    } else {
      const fn = url.pathname.slice('/mock/rpc/'.length);
      if (!/^[a-z_]+$/.test(fn) || fn.startsWith('_')) out = { error: { message: 'not found', code: '42883' } };
      else {
        const meta = await pool.query(`select unnest(proargnames) n, unnest(proargtypes::regtype[]::text[]) t from pg_proc where proname = $1 and pronamespace = 'public'::regnamespace`, [fn]);
        const names = Object.keys(b), isArr = n => /\[\]$/.test(meta.rows.find(r => r.n === n)?.t || '');
        out = await asRole(uid, `select to_jsonb(public.${fn}(${names.map((n, i) => `${n} => $${i + 1}::${meta.rows.find(r => r.n === n)?.t || 'text'}`).join(', ')})) r`,
          names.map(n => (b[n] !== null && typeof b[n] === 'object' && !isArr(n) ? JSON.stringify(b[n]) : b[n])));
      }
    }
    res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(out)); return;
  }
  const file = path.join(root, decodeURIComponent(url.pathname));
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    const idx = path.join(file, 'index.html');
    if (fs.existsSync(idx)) { res.writeHead(200, { 'content-type': 'text/html' }); res.end(fs.readFileSync(idx)); return; }
    res.writeHead(404); res.end(); return;
  }
  res.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream' }); res.end(fs.readFileSync(file));
}).listen(8767);
const BASE = 'http://localhost:8767/public/';
const SDK = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/+esm';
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
  };
}`;
async function prepare(ctx) {
  await ctx.route(SDK, r => r.fulfill({ contentType: 'text/javascript', body: FAKE_SDK, headers: { 'access-control-allow-origin': '*' } }));
  await ctx.route('https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js', r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(mods + '/node_modules/qrcode-generator/qrcode.js'), headers: { 'access-control-allow-origin': '*' } }));
  await ctx.route('https://cdn.jsdelivr.net/npm/jsqr@1.4.0/dist/jsQR.js', r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(mods + '/node_modules/jsqr/dist/jsQR.js'), headers: { 'access-control-allow-origin': '*' } }));
  await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.fulfill({ status: 200, body: '' }));
  await ctx.route(/cdn\.jsdelivr\.net\/npm\/pdfjs-dist@4\.10\.38\/legacy\/build\/(pdf(\.worker)?\.min\.mjs)/, r => r.fulfill({ contentType: 'text/javascript',
    body: fs.readFileSync(mods + '/node_modules/pdfjs-dist/legacy/build/' + r.request().url().split('/').pop()), headers: { 'access-control-allow-origin': '*' } }));
}
async function login(page) {
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error' && !/favicon|fonts|Failed to load resource/.test(m.text())) errors.push(m.text()); });
  await page.goto(BASE + '#/'); await page.waitForSelector('#l-user');
  await page.fill('#l-user', 'omrt'); await page.fill('#l-pass', 'x'); await page.click('button[type=submit]');
  await page.waitForSelector('#logout', { timeout: 15000 });
}

// رسم ورقة SVG المطبوعة صورةً، ثم تظليلها، ثم «تصويرها» مائلة على طاولة بإضاءة متدرجة. يعيد JPEG وبكسلات رمادية.
const PHOTO = `async ({ svgIndex, fill, rot = 6, shade = '#3a3a3a', w = 960, h = 1280, gray = false }) => {
  const T = await import('./omr-template.js');
  const svg = document.querySelectorAll('.omr-print svg')[svgIndex];
  // قالب الورقة من وسمها (A4 أو ربع صفحة مقصوصة)؛ الربع يُصوَّر بدقة أعلى لصغره
  const L = T.LAYOUTS[svg.dataset.layout], n = (fill.answers || []).length;
  const S = L.page.w < 150 ? 10 : 6, c = Object.assign(document.createElement('canvas'), { width: L.page.w * S, height: L.page.h * S }), x = c.getContext('2d');
  x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
  const img = new Image(); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(svg));
  await img.decode(); x.drawImage(img, 0, 0, c.width, c.height);
  x.fillStyle = shade;
  const dot = ([mx, my], r = L.bubbleR * 0.87) => { x.beginPath(); x.ellipse(mx * S + (Math.random() - .5) * 2, my * S + (Math.random() - .5) * 2, r * S, r * S * 0.9, 0, 0, 7); x.fill(); };
  (fill.answers || []).forEach((a, i) => [].concat(a).forEach(k => { if (k) dot(L.itemGeom(i + 1, n).bubbles[k - 1]); }));
  if (fill.model) dot(L.modelBubble(fill.model));
  if (fill.code) [...fill.code].forEach((d, col) => dot(L.idBubble(col, Number(d)), L.id.r * 0.85));
  const p = Object.assign(document.createElement('canvas'), { width: w, height: h }), y = p.getContext('2d');
  y.fillStyle = '#6b6258'; y.fillRect(0, 0, w, h);
  y.save(); y.translate(w / 2, h / 2); y.rotate(rot * Math.PI / 180);
  const sc = (h * 0.86) / c.height; y.scale(sc, sc); y.drawImage(c, -c.width / 2, -c.height / 2); y.restore();
  const gr = y.createLinearGradient(0, 0, w, h); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,0.35)');
  y.fillStyle = gr; y.fillRect(0, 0, w, h);
  const out = { jpeg: p.toDataURL('image/jpeg', 0.9) };
  if (gray) { const d = y.getImageData(0, 0, w, h).data, g = new Array(w * h); for (let i = 0; i < w * h; i++) g[i] = (d[i * 4] * 77 + d[i * 4 + 1] * 150 + d[i * 4 + 2] * 29) >> 8; out.gray = g; }
  return out;
}`;
// تسجيل أصوات المسح: كل صوت يبدأ (ضجيج = غالق الكاميرا، نغمة = تنبيه) دون الاعتماد على سماعة
const SOUND_SPY = () => {
  window.__snd = [];
  for (const [C, k] of [[AudioBufferSourceNode, 'noise'], [OscillatorNode, 'tone']]) { const s = C.prototype.start; C.prototype.start = function (...a) { window.__snd.push(k); return s.apply(this, a); }; }
};
const sounds = async p => { const x = await p.evaluate(() => window.__snd.splice(0)); return { shutter: x.filter(k => k === 'noise').length / 2, alert: x.filter(k => k === 'tone').length / 2 }; };
const jpegBuf = d => Buffer.from(d.split(',')[1], 'base64');
async function upload(page, jpeg, name, expect) {
  const before = await page.locator('.omr-last').innerText().catch(() => '');
  await page.setInputFiles('.omr-upload input', { name: name + '.jpg', mimeType: 'image/jpeg', buffer: jpegBuf(jpeg) });
  await page.waitForFunction(b => { const t = document.querySelector('.omr-last')?.innerText || ''; return t && t !== b; }, before, { timeout: 20000 });
  // الواجهة تعزل الأرقام بعلامات اتجاه (bidi.js)؛ تُحذف قبل المقارنة
  const t = (await page.locator('.omr-last').innerText()).replace(/[\u2066-\u2069]/g, '');
  return { t, ok: expect.test(t) };
}

// ---------- 1) المتصفح الأول: المعلمة ----------
const browser = await chromium.launch();
// التحليل التربوي (اختبار مستقل بشعبتين). OMR_ONLY=analysis يشغّله وحده؛ وXLSX_FILE=<xlsx.full.min.js> لفحص ملف Excel
await analysisSteps({ browser, prepare, login, q, ok, T, BASE, OUT, asRole });
if (process.env.OMR_ONLY === 'analysis') {
  ok('no page errors', !errors.length, errors.slice(0, 3).join(' | '));
  console.log(results.join('\n')); await browser.close(); process.exit(results.some(x => x.startsWith('FAIL')) ? 1 : 0);
}
const ctx = await browser.newContext({ viewport: { width: 1200, height: 950 }, locale: 'ar' });
await prepare(ctx);
await ctx.addInitScript(SOUND_SPY);
const page = await ctx.newPage();
await login(page);
await page.goto(BASE + '#/exam'); await page.waitForSelector('#x-build', { timeout: 20000 });
await page.fill('#x-mcq', '10'); await page.fill('#x-essay', '0'); await page.selectOption('#x-models', '2'); await page.fill('#x-seed', '777');
await page.click('#x-build'); await page.waitForSelector('#x-omr');
ok('save-for-OMR button on exam builder', true);
// المفتاح المطبوع في ورقة مفتاح كل نموذج (للمقارنة مع اللقطة المجمّدة)
const printedKeys = await page.$$eval('.set-key .paper', ps => ps.map(p => [...p.querySelectorAll('.answer-grid.key td')].map(td => td.textContent.trim())));
await page.click('#x-omr'); await page.waitForSelector('#omr-save'); await page.click('#omr-save');
await page.waitForFunction(() => /#\/omr\/\d+/.test(location.hash), null, { timeout: 15000 });
const examId = Number((await page.evaluate(() => location.hash)).split('/')[2]);
ok('exam saved and opened', examId > 0, 'id ' + examId);
const items = await q(`select model_index, position, correct_position from omr_model_items where exam_id = $1 order by 1, 2`, [examId]);
const key = m => items.filter(r => r.model_index === m).map(r => r.correct_position);
const L = ['أ', 'ب', 'ج', 'د'];
ok('frozen keys equal printed answer keys (both models)', [1, 2].every(m => key(m).map(k => L[k - 1]).join() === printedKeys[m - 1].join()), JSON.stringify([key(1), key(2)]));

// ورقة الأسئلة محفوظة مع الاختبار: تُعرض في تبويبها بالمفتاح نفسه، مع أزرار PDF وWord
await page.goto(BASE + `#/omr/${examId}/paper`); await page.waitForFunction(() => document.querySelectorAll('#x-output .set-key .paper .answer-grid.key td').length >= 20 && document.querySelectorAll('#x-output .set-student .paper').length === 2 && document.querySelector('#x-output [data-xword="key"]'), null, { timeout: 15000 });
const paperKeys = await page.$$eval('#x-output .set-key .paper', ps => ps.map(p => [...p.querySelectorAll('.answer-grid.key td')].map(td => td.textContent.trim())));
const paperInfo = await page.evaluate(() => ({ students: document.querySelectorAll('#x-output .set-student .paper').length, q: document.querySelectorAll('#x-output .set-student .paper:first-child .paper-mcq .pq').length,
  pdf: !!document.querySelector('#x-output [data-xprint="student"]'), word: !!document.querySelector('#x-output [data-xword="key"]') }));
ok('question paper tab: both models, 10 questions, PDF/Word buttons', paperInfo.students === 2 && paperInfo.q === 10 && paperInfo.pdf && paperInfo.word, JSON.stringify(paperInfo));
ok('saved paper keys equal printed keys and frozen grading keys', JSON.stringify(paperKeys) === JSON.stringify(printedKeys) && [1, 2].every(m => key(m).map(k => L[k - 1]).join() === paperKeys[m - 1].join()));
await page.screenshot({ path: path.join(OUT, '0-paper-tab.png') });
await page.evaluate(() => { window.print = () => {}; document.querySelector('#x-output [data-xprint="student"]').click(); });
await page.emulateMedia({ media: 'print' });
const paperPdf = await page.pdf({ format: 'A4' }); fs.writeFileSync(path.join(OUT, '0-paper-student.pdf'), paperPdf);
const paperPages = (paperPdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
await page.emulateMedia({ media: 'screen' }); await page.evaluate(() => window.dispatchEvent(new Event('afterprint')));
ok('print from paper tab: student copies only (1–3 pages per model)', paperPages >= 2 && paperPages <= 6, paperPages + ' pages');
await page.goto(BASE + `#/omr/${examId}/sheets`);
await page.waitForSelector('#omr-issue');
await page.click('#omr-issue'); await page.waitForSelector('[data-void]', { timeout: 15000 });
const sheets = await q(`select s.student_id, s.id, s.model_index from omr_sheets s where exam_id = $1 and status = 'issued'`, [examId]);
ok('personal sheets issued for 5 students', sheets.length === 5, sheets.map(s => s.model_index).join(''));
await page.evaluate(() => { window.print = () => {}; });
ok('quarter size offered and chosen by default (10 items)', await page.$eval('#omr-size-p', s => s.value) === 'quarter');
await page.click('#omr-print-p'); await page.waitForFunction(() => document.querySelectorAll('.omr-print svg').length === 5);
const quad = await page.evaluate(() => ({ pages: document.querySelectorAll('.omr-print .omr-page').length, quads: document.querySelectorAll('.omr-print .omr-quad').length, layouts: [...document.querySelectorAll('.omr-print svg')].map(s => s.dataset.layout).join('') }));
ok('5 students on 2 pages (4 per page), quarter personal template', quad.pages === 2 && quad.quads === 2 && quad.layouts === '33333', JSON.stringify(quad));
// ترتيب الأوراق المطبوعة = ترتيب جدول الطلاب
const order = await page.$$eval('[data-st]', xs => xs.map(x => x.dataset.st));
await page.screenshot({ path: path.join(OUT, '1-sheets.png') });
const svgOf = sid => order.indexOf(sid);
const modelOf = sid => sheets.find(s => s.student_id === sid).model_index;
const sheetShot = await page.evaluate(async () => { const svg = document.querySelector('.omr-print svg'); return new XMLSerializer().serializeToString(svg).length; });
ok('printed sheet SVG has content', sheetShot > 5000);
const qrOk = await page.$$eval('.omr-print svg', ss => ss.every(s => s.querySelector('path[d^="M"]')));
ok('QR drawn on every personal sheet', qrOk);
// النموذج الموزَّع مظلل مسبقًا في كل ورقة شخصية (دائرة واحدة فقط)، فلا يظلله الطالب
const pre = await page.$$eval('.omr-print svg', ss => ss.map(s => s.querySelectorAll('[data-prefilled]').length));
ok('distributed model pre-shaded on every personal sheet', pre.length === 5 && pre.every(n => n === 1), pre.join());

// صور الأوراق: الأولى صحيحة كلها، والثانية بثلاثة أخطاء، والرابعة صحيحة (للانقطاع)، والخامسة للكاميرا
const wrong = (k, n) => k.map((a, i) => (i < n ? (a % 3) + 1 : a));
const photo = (sid, answers, extra = {}) => page.evaluate(`(${PHOTO})(${JSON.stringify({ svgIndex: svgOf(sid), fill: { answers }, ...extra })})`);
const p1 = await photo(S[0], key(modelOf(S[0])));
const p2 = await photo(S[1], wrong(key(modelOf(S[1])), 3), { rot: -5 });
const p1b = await photo(S[0], wrong(key(modelOf(S[0])), 1), { rot: 2 });
const p4 = await photo(S[3], key(modelOf(S[3])), { rot: 3 });
const p5 = await photo(S[4], key(modelOf(S[4])), { rot: 4, gray: true });
fs.writeFileSync(path.join(OUT, '2-photo-student1.jpg'), jpegBuf(p1.jpeg));

// الورقة الموحدة للطالبة الثالثة: رقمها ونموذج 2 وتظليل مزدوج في السؤال 4
await page.evaluate(() => { window.print = () => {}; });
await page.click('#omr-print-codes');
await page.waitForFunction(() => document.querySelector('.omr-print .omr-codes'));
const codesText = await page.locator('.omr-print .omr-codes').innerText();
ok('usernames list printed', /st80001/.test(codesText) && /st80005/.test(codesText), codesText.split('\n').slice(0, 3).join(' | '));
const code3 = '80003'; // st80003
// الموحدة بقالب A4 (الإصدار 2، 10 أسئلة في عمود) للتحقق من قراءة شبكة اسم المستخدم في القالب الكامل أيضًا
await page.selectOption('#omr-size-u', 'a4'); await page.fill('#omr-copies', '1'); await page.click('#omr-print-u');
await page.waitForFunction(() => document.querySelectorAll('.omr-print svg').length === 1);
ok('unified A4 prints one page with template v2', await page.evaluate(() => document.querySelectorAll('.omr-print .omr-page').length === 1 && document.querySelector('.omr-print svg').dataset.layout === '2'));
const ans3 = key(2).map((a, i) => (i === 3 ? [a, (a % 4) + 1] : a));
const p3 = await page.evaluate(`(${PHOTO})(${JSON.stringify({ svgIndex: 0, fill: { answers: ans3, model: 2, code: code3 }, rot: -3 })})`);
fs.writeFileSync(path.join(OUT, '3-photo-unified.jpg'), jpegBuf(p3.jpeg));
// الموحدة ربع صفحة (الإصدار 4): تُطبع 4 في الصفحة، وتُقرأ الورقة المقصوصة المرسومة من SVG المطبوع فعلًا
await page.selectOption('#omr-size-u', 'quarter'); await page.fill('#omr-copies', '6'); await page.click('#omr-print-u');
await page.waitForFunction(() => document.querySelectorAll('.omr-print svg').length === 6);
ok('unified quarter: 6 copies on 2 pages', await page.evaluate(() => document.querySelectorAll('.omr-print .omr-quad').length === 2 && document.querySelector('.omr-print svg').dataset.layout === '4'));
const pq = await page.evaluate(`(${PHOTO})(${JSON.stringify({ svgIndex: 1, fill: { answers: key(1), model: 1, code: '80004' }, rot: 5, gray: true })})`);
fs.writeFileSync(path.join(OUT, '3b-photo-unified-quarter.jpg'), jpegBuf(pq.jpeg));
const rq = await page.evaluate(async g => { const E = await import('./omr-engine.js'); const r = E.readSheet({ gray: Uint8Array.from(g), width: 960, height: 1280 }, { items: 10 }); return { ok: r.ok, e: r.error, layout: r.layout, code: r.id?.code, model: r.model, answers: r.answers }; }, pq.gray);
ok('unified quarter photo read: username digits, model, answers', rq.ok && rq.layout === 4 && rq.code === '80004' && rq.model === 1 && rq.answers.join() === key(1).join(), JSON.stringify(rq));
// الموحدة نصف صفحة (الإصدار 5): ورقتان في الصفحة بدوائر أكبر وهامش للقص، وتُقرأ
await page.selectOption('#omr-size-u', 'half'); await page.fill('#omr-copies', '3'); await page.click('#omr-print-u');
await page.waitForFunction(() => document.querySelectorAll('.omr-print svg.omr-sheet').length === 3);
await page.emulateMedia({ media: 'print' });
const hv = await page.evaluate(() => {
  // الهامش = أقرب مسافة من العلامات المرجعية الأربع (أول 4 مستطيلات) إلى حافة الخلية (خط القص أو حافة الصفحة)
  const cellEl = document.querySelector('.omr-print .omr-half .omr-cell'), cell = cellEl.getBoundingClientRect(), mm = cell.width / 210;
  const marks = [...cellEl.querySelectorAll('svg.omr-sheet > rect')].slice(0, 4).map(r => r.getBoundingClientRect());
  const box = { l: Math.min(...marks.map(r => r.left)), r: Math.max(...marks.map(r => r.right)), t: Math.min(...marks.map(r => r.top)), b: Math.max(...marks.map(r => r.bottom)) };
  const bubble = [...cellEl.querySelectorAll('svg.omr-sheet circle')].pop().getBoundingClientRect();
  return { pages: document.querySelectorAll('.omr-print .omr-half').length, layout: document.querySelector('.omr-print svg.omr-sheet').dataset.layout,
    margin: +(Math.min(box.l - cell.left, cell.right - box.r, box.t - cell.top, cell.bottom - box.b) / mm).toFixed(1), r: +(bubble.width / 2 / mm).toFixed(2) };
});
await page.emulateMedia({ media: 'screen' });
ok('unified half: 3 copies on 2 pages, template v6, marks ≥ 10mm from the cut, bubbles ≥ 2.2mm radius on paper (A4 size), letters inside', hv.pages === 2 && hv.layout === '6' && hv.margin >= 10 && hv.r >= 2.2, JSON.stringify(hv));
const halfIdx = await page.evaluate(() => [...document.querySelectorAll('.omr-print svg')].indexOf(document.querySelector('.omr-print svg.omr-sheet')));
const phalf = await page.evaluate(`(${PHOTO})(${JSON.stringify({ svgIndex: halfIdx, fill: { answers: key(2), model: 2, code: '80002' }, rot: -4, gray: true })})`);
fs.writeFileSync(path.join(OUT, "3c-photo-unified-half.jpg"), jpegBuf(phalf.jpeg));
const rh = await page.evaluate(async g => { const E = await import('./omr-engine.js'); const r = E.readSheet({ gray: Uint8Array.from(g), width: 960, height: 1280 }, { items: 10 }); return { ok: r.ok, e: r.error, layout: r.layout, code: r.id?.code, model: r.model, answers: r.answers }; }, phalf.gray);
ok('unified half photo read: username digits, model, answers', rh.ok && rh.layout === 6 && rh.code === '80002' && rh.model === 2 && rh.answers.join() === key(2).join(), JSON.stringify(rh));

// ---------- المسح بالرفع ----------
await page.goto(BASE + `#/omr/${examId}/scan`); await page.waitForSelector('.omr-upload input', { timeout: 15000, state: 'attached' });
let r = await upload(page, p1.jpeg, 's1', /اعتُمدت: 10 من 10/);
ok('student 1 auto-accepted 10/10', r.ok, r.t.split('\n')[0]);
await page.waitForFunction(() => /انتهت/.test(document.querySelector('.omr-batch')?.innerText || ''));
let snd = await sounds(page);
ok('upload accepted: one shutter sound', snd.shutter === 1 && snd.alert === 0, JSON.stringify(snd));
r = await upload(page, p2.jpeg, 's2', /اعتُمدت: 7 من 10/);
ok('student 2 auto-accepted 7/10 (other model key)', r.ok, r.t.split('\n')[0]);
r = await upload(page, p1.jpeg, 's1-again', /سبق تصحيح/);
ok('same sheet again = duplicate', r.ok, r.t.split('\n')[0]);
await page.waitForFunction(() => /مكررة/.test(document.querySelector('.omr-batch')?.innerText || '') && /انتهت/.test(document.querySelector('.omr-batch').innerText));
snd = await sounds(page);
ok('duplicate upload: alert sound, different from the shutter', snd.alert === 1, JSON.stringify(snd));
// ورقة أخرى للطالبة نفسها بقراءة مختلفة: تُعرض الدرجتان ويختار المعلم فورًا (هنا: الاحتفاظ بالسابقة)
r = await upload(page, p1b.jpeg, 's1-different', /للمراجعة/);
const cmp = (await page.locator('.omr-last .omr-cmp').innerText().catch(() => '')).replace(/[\u2066-\u2069]/g, '');
ok('graded student, different reading: both grades + replace/keep buttons', r.ok && /10 \/ 10/.test(cmp) && /9 \/ 10/.test(cmp) && await page.locator('.omr-last [data-decide="replace"]').count() === 1, cmp.replace(/\n/g, ' '));
await page.locator('.omr-last').screenshot({ path: path.join(OUT, '4a-compare.png') });
await page.click('.omr-last [data-decide="keep"]');
await page.waitForFunction(() => /بقيت الدرجة السابقة/.test(document.querySelector('.omr-last .omr-cmp')?.innerText || ''), null, { timeout: 15000 });
const kept = await q(`select s.status, s.result_id, (select score::int from omr_results where exam_id = $1 and student_id = $2 and status = 'final') sc from omr_scans s where exam_id = $1 and student_id = $2 order by received_at desc limit 1`, [examId, S[0]]);
ok('keep: scan rejected, not linked, old grade 10 kept', kept[0].status === 'rejected' && kept[0].result_id === null && kept[0].sc === 10, JSON.stringify(kept[0]));
r = await upload(page, p3.jpeg, 's3-unified', /اعتُمدت/);
ok('unified sheet with double mark: accepted at once (counted wrong) with a note', r.ok && /9 من 10/.test(r.t) && /ظلّل إجابتين في الفقرة 4/.test(r.t), r.t.replace(/\n/g, ' ').slice(0, 160));
await page.screenshot({ path: path.join(OUT, '4-scan.png') });

// انقطاع الإنترنت: تُحفظ القراءة على الجهاز ثم تُرسل عند العودة
await ctx.setOffline(true);
r = await upload(page, p4.jpeg, 's4-offline', /حُفظت على الجهاز/);
ok('offline scan queued on device', r.ok, r.t.split('\n')[0]);
ok('nothing in DB while offline', (await q(`select count(*)::int n from omr_results where exam_id = $1 and student_id = $2`, [examId, S[3]]))[0].n === 0);
await ctx.setOffline(false);
await page.evaluate(() => window.dispatchEvent(new Event('online')));
await page.waitForFunction(() => /بانتظار الإرسال 0/.test(document.querySelector('.omr-counters')?.innerText || ''), null, { timeout: 15000 }).catch(() => {});
await new Promise(res => setTimeout(res, 800));
ok('queued scan sent once back online', (await q(`select count(*)::int n from omr_results where exam_id = $1 and student_id = $2 and status = 'final'`, [examId, S[3]]))[0].n === 1);

// ---------- 2) المسح المتتابع بكاميرا مُحاكاة ----------
const W = 960, H = 1280, y4m = path.join(OUT, 'sheet5.y4m');
{
  const Y = Buffer.from(p5.gray), U = Buffer.alloc((W / 2) * (H / 2), 128);
  fs.writeFileSync(y4m, Buffer.concat([Buffer.from(`YUV4MPEG2 W${W} H${H} F10:1 Ip A1:1 C420jpeg\nFRAME\n`), Y, U, U]));
}
// كاميرا مهتزة/غير مركّزة: لا تُرسل الورقة إطلاقًا، ويُطلب تثبيت الجوال
{
  const box = (src, r) => { // تمويه صندوقي أفقي ثم رأسي
    const a = new Float32Array(src.length), b = new Uint8Array(src.length);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let s = 0, c = 0; for (let k = -r; k <= r; k++) { const xx = x + k; if (xx >= 0 && xx < W) { s += src[y * W + xx]; c++; } } a[y * W + x] = s / c; }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let s = 0, c = 0; for (let k = -r; k <= r; k++) { const yy = y + k; if (yy >= 0 && yy < H) { s += a[yy * W + x]; c++; } } b[y * W + x] = s / c; }
    return b;
  };
  let g = Uint8Array.from(p5.gray); for (let i = 0; i < 3; i++) g = box(g, 6);
  const y4b = path.join(OUT, 'sheet5-blur.y4m'), U = Buffer.alloc((W / 2) * (H / 2), 128);
  fs.writeFileSync(y4b, Buffer.concat([Buffer.from(`YUV4MPEG2 W${W} H${H} F10:1 Ip A1:1 C420jpeg\nFRAME\n`), Buffer.from(g), U, U]));
  const bb = await chromium.launch({ args: ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', `--use-file-for-fake-video-capture=${y4b}`] });
  const bctx = await bb.newContext({ viewport: { width: 420, height: 900 }, locale: 'ar', permissions: ['camera'] });
  await prepare(bctx);
  const bp = await bctx.newPage();
  await login(bp);
  await bp.goto(BASE + `#/omr/${examId}/scan`); await bp.waitForSelector('[data-mode="auto"]', { timeout: 15000 });
  await bp.waitForFunction(() => document.querySelector('.omr-video')?.videoWidth > 0, null, { timeout: 15000 });
  await bp.click('[data-mode="auto"]');
  await new Promise(res => setTimeout(res, 5000));
  const bh = await bp.locator('.omr-hint').innerText();
  await bp.click('[data-mode="single"]').catch(() => {});
  ok('blurry camera: nothing submitted, asks to hold steady', /غير واضحة/.test(bh) && (await q(`select count(*)::int n from omr_scans where exam_id = $1 and student_id = $2`, [examId, S[4]]))[0].n === 0, bh);
  await bb.close();
}
const camBrowser = await chromium.launch({ args: ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', `--use-file-for-fake-video-capture=${y4m}`] });
const camCtx = await camBrowser.newContext({ viewport: { width: 420, height: 900 }, locale: 'ar', permissions: ['camera'] });
await prepare(camCtx);
await camCtx.addInitScript(SOUND_SPY);
const cam = await camCtx.newPage();
await login(cam);
await cam.goto(BASE + `#/omr/${examId}/scan`); await cam.waitForSelector('[data-mode="auto"]', { timeout: 15000 });
await cam.waitForFunction(() => document.querySelector('.omr-video')?.videoWidth > 0, null, { timeout: 15000 });
await cam.click('[data-mode="auto"]');
const camOk = await cam.waitForFunction(() => /معتمدة 1/.test(document.querySelector('.omr-counters')?.innerText || ''), null, { timeout: 30000 }).then(() => true).catch(() => false);
await cam.screenshot({ path: path.join(OUT, '5-camera-continuous.png') });
ok('continuous camera scan auto-accepted', camOk, (await cam.locator('.omr-last').innerText().catch(() => '')).split('\n')[0]);
await new Promise(res => setTimeout(res, 2500)); // الورقة نفسها تبقى أمام الكاميرا: لا إرسال ثانٍ
ok('same sheet held in front of camera not resubmitted', (await q(`select count(*)::int n from omr_scans where exam_id = $1 and student_id = $2`, [examId, S[4]]))[0].n === 1);
snd = await sounds(cam);
ok('camera: exactly one shutter for the sheet, none while it stays in view', snd.shutter === 1 && snd.alert === 0, JSON.stringify(snd));
// كتم الصوت: يُحفظ في الجهاز، ولا صوت بعده
const sb = cam.locator('.omr-sound');
ok('sound toggle on by default', await sb.getAttribute('aria-pressed') === 'true');
await cam.locator('.omr-controls').scrollIntoViewIfNeeded(); await cam.screenshot({ path: path.join(OUT, '5b-sound-toggle.png') });
await sb.click();
ok('sound toggle mutes', await sb.getAttribute('aria-pressed') === 'false');
await cam.reload(); await cam.waitForSelector('.omr-sound', { timeout: 15000 });
await cam.waitForFunction(() => document.querySelector('.omr-video')?.videoWidth > 0, null, { timeout: 15000 });
ok('mute remembered after reload', await cam.locator('.omr-sound').getAttribute('aria-pressed') === 'false');
await cam.click('.omr-shot'); await cam.waitForFunction(() => /سبق تصحيح/.test(document.querySelector('.omr-last')?.innerText || ''), null, { timeout: 20000 });
snd = await sounds(cam);
ok('muted: scanning works silently', snd.shutter === 0 && snd.alert === 0, JSON.stringify(snd));
await cam.click('.omr-sound');
snd = await sounds(cam);
ok('turning sound on plays a sample', snd.shutter === 1, JSON.stringify(snd));
await cam.click('.omr-shot'); await cam.waitForFunction(() => window.__snd.filter(k => k === 'tone').length === 2, null, { timeout: 20000 }).catch(() => {});
snd = await sounds(cam);
ok('single capture of a graded sheet: shutter then alert', snd.shutter === 1 && snd.alert === 1, JSON.stringify(snd));
// مغادرة تبويب المسح توقف الكاميرا، وتعطل الصوت لا يعطل المسح
await cam.evaluate(() => { window.__v = document.querySelector('.omr-video').srcObject; });
await cam.goto(BASE + `#/omr/${examId}/results`); await cam.waitForSelector('#omr-xlsx', { timeout: 15000 });
ok('leaving the scan tab stops the camera', await cam.evaluate(() => window.__v.getTracks().every(t => t.readyState === 'ended')));
await cam.evaluate(() => { window.AudioContext = function () { throw new Error('no audio'); }; });
await cam.goto(BASE + `#/omr/${examId}/scan`); await cam.waitForFunction(() => document.querySelector('.omr-video')?.videoWidth > 0, null, { timeout: 15000 });
await cam.click('.omr-shot');
ok('audio failure does not break scanning', await cam.waitForFunction(() => /سبق تصحيح/.test(document.querySelector('.omr-last')?.innerText || ''), null, { timeout: 20000 }).then(() => true).catch(() => false));
await camBrowser.close();

// ---------- المراجعة البشرية ----------
// المعلم يفتح ورقة الطالب من النتائج (صورة + ملاحظة) ويحيلها للمراجعة لتعديل القراءة
const r3id = (await q(`select id from omr_results where exam_id = $1 and student_id = $2 and status = 'final'`, [examId, S[2]]))[0].id;
await page.goto(BASE + `#/omr/${examId}/results`); await page.waitForSelector(`[data-sheet="${r3id}"]`, { timeout: 15000 });
ok('results notes column shows the double mark', /ظلّل إجابتين في الفقرة 4/.test((await page.locator('#omr-body table.list').first().innerText()).replace(/[\u2066-\u2069]/g, '')));
await page.click(`[data-sheet="${r3id}"]`); await page.waitForSelector('dialog[open] img.omr-crop', { timeout: 15000 });
ok('sheet viewer shows the photo and note', /ظلّل إجابتين/.test(await page.locator('dialog[open]').innerText()));
await page.screenshot({ path: path.join(OUT, '6a-sheet-viewer.png') });
await page.click('dialog[open] [data-reopen]');
await page.waitForSelector('.omr-rev', { timeout: 15000 });
ok('review card shows crop and teacher reason', await page.locator('.omr-rev img.omr-crop').count() === 1 && /أحالها المعلم/.test(await page.locator('.omr-rev').innerText()));
ok('review prefilled student from code', await page.$eval('.omr-rev [data-f="student"]', s => s.value) === S[2]);
await page.screenshot({ path: path.join(OUT, '6-review.png'), fullPage: true });
await page.selectOption('.omr-rev [data-a="3"]', String(key(2)[3]));
await page.click('.omr-rev [data-act="approve"]');
await page.waitForSelector('.empty', { timeout: 15000 });
ok('review approved', (await q(`select score::int s, method from omr_results where exam_id = $1 and student_id = $2 and status = 'final'`, [examId, S[2]]))[0]?.s === 10);

// ---------- النتائج ----------
await page.goto(BASE + `#/omr/${examId}/results`); await page.waitForSelector('.omr-ia', { timeout: 15000 });
const rows = await page.locator('#omr-body table.list').first().locator('tbody tr').count();
ok('results table lists 5 students', rows === 5, rows);
ok('item analysis 10 questions', (await page.locator('.omr-ia .oa-item').count()) === 10);
await page.screenshot({ path: path.join(OUT, '7-results.png'), fullPage: true });

// ---------- تصحيح شعبة كاملة من ملف PDF واحد ----------
// الصفحة الأولى: أربع أوراق ربعية غير مقصوصة؛ الثانية: ورقة واحدة. تُلغى الدرجات أولًا لتُرصد من جديد من الملف.
await q(`update omr_results set status = 'void', voided_at = now(), void_reason = 'اختبار PDF' where exam_id = $1 and status = 'final'`, [examId]);
await page.goto(BASE + `#/omr/${examId}/sheets`); await page.waitForSelector('#omr-print-p', { timeout: 15000 });
await page.evaluate(() => { window.print = () => {}; });
await page.click('#omr-print-p'); await page.waitForFunction(() => document.querySelectorAll('.omr-print svg').length === 5 && document.querySelector('.omr-print svg').dataset.layout === '3');
const ph = [];
for (const [i, sid] of S.entries()) ph.push(await photo(sid, i === 1 ? wrong(key(modelOf(sid)), 2) : key(modelOf(sid)), { rot: [2, -3, 1, 3, -2][i] }));
const pdfPage = await ctx.newPage();
await pdfPage.setContent(`<style>@page{size:A4;margin:0}body{margin:0}.pg{width:210mm;height:297mm;display:grid;grid-template:1fr 1fr/1fr 1fr;break-after:page}
  .pg img{width:100%;height:100%;object-fit:contain}.one{grid-template:1fr/1fr}</style>
  <div class="pg">${ph.slice(0, 4).map(x => `<img src="${x.jpeg}">`).join('')}</div><div class="pg one"><img src="${ph[4].jpeg}"></div>`);
const pdfBuf = await pdfPage.pdf({ format: 'A4', printBackground: true }); await pdfPage.close();
fs.writeFileSync(path.join(OUT, 'section.pdf'), pdfBuf);
await page.goto(BASE + `#/omr/${examId}/scan`); await page.waitForSelector('.omr-upload input', { timeout: 15000, state: 'attached' });
const tPdf = Date.now();
await page.setInputFiles('.omr-upload input', { name: 'section-2.pdf', mimeType: 'application/pdf', buffer: pdfBuf });
await page.waitForFunction(() => /انتهت القراءة|تعذر/.test(document.querySelector('.omr-batch')?.innerText || ''), null, { timeout: 90000 }).catch(() => {});
const batchText = (await page.locator('.omr-batch').innerText().catch(() => '')).replace(/[\u2066-\u2069]/g, '');
await page.screenshot({ path: path.join(OUT, '8-pdf-batch.png'), fullPage: true });
const pdfDb = await q(`select student_id, score::float s from omr_results where exam_id = $1 and status = 'final'`, [examId]);
ok('PDF of a section: 2 pages, 5 sheets (4 uncut quarters on one page) all graded', pdfDb.length === 5 && /الأوراق: 5/.test(batchText),
  `${pdfDb.length} graded in ${Date.now() - tPdf}ms · ` + batchText.split('\n')[0]);
ok('PDF grades correct (one student with 2 wrong)', pdfDb.find(r => r.student_id === S[1])?.s === 8 && pdfDb.filter(r => r.s === 10).length === 4, JSON.stringify(pdfDb.map(r => r.s)));
// كشف الدرجات المطبوع
await page.goto(BASE + `#/omr/${examId}/results`); await page.waitForSelector('#omr-print-res', { timeout: 15000 });
await page.click('#omr-print-res'); await page.waitForSelector('.omr-print .omr-respage', { timeout: 10000, state: 'attached' });
ok('printed grade sheet lists 5 students', await page.locator('.omr-print .omr-respage tbody tr').count() === 5);
await page.evaluate(() => document.querySelector('.omr-print')?.remove());

const db = await q(`select p.display_name n, r.score::float s, r.method from omr_results r join profiles p on p.user_id = r.student_id where exam_id = $1 and status = 'final' order by 1`, [examId]);
console.log(db.map(x => `${x.n}: ${x.s} (${x.method})`).join(' | '));

// ---------- العرض على الجوال: كل تبويبات الاختبار وقائمة الاختبارات وعارض الورقة بلا تمرير أفقي ----------
{
  const mctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, locale: 'ar' });
  await prepare(mctx);
  const mp = await mctx.newPage();
  await login(mp);
  const wide = async () => mp.evaluate(() => {
    const W = innerWidth, over = [];
    // عنصر داخل حاوية لها تمرير خاص بها (مثل معاينة الورقة) أو حاوية قياس مخفية ليس فيضانًا للصفحة
    const hiddenBy = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const cs = getComputedStyle(p); if (cs.visibility === 'hidden' || /auto|scroll|hidden/.test(cs.overflowX)) { const r = p.getBoundingClientRect(); if (r.right <= W + 1 && r.left >= -1) return true; } } return false; };
    for (const el of document.querySelectorAll('main *')) {
      const r = el.getBoundingClientRect();
      if (r.width && (r.right > W + 1 || r.left < -1) && !el.closest('.table-scroll, dialog:not([open])') && !hiddenBy(el) && getComputedStyle(el).position !== 'fixed') over.push((el.className || el.tagName).toString().slice(0, 40));
    }
    return { scroll: document.documentElement.scrollWidth - W, over: [...new Set(over)].slice(0, 6) };
  });
  const views = [['list', '#/omr', 'table.omr-list, .empty'], ['paper', `#/omr/${examId}/paper`, '#x-output .paper'], ['sheets', `#/omr/${examId}/sheets`, '#omr-print-p'],
    ['scan', `#/omr/${examId}/scan`, '.omr-upload'], ['review', `#/omr/${examId}/review`, '.omr-rev, .empty'], ['results', `#/omr/${examId}/results`, '.omr-ia, .empty']];
  const bad = [];
  for (const [name, hash, sel] of views) {
    await mp.goto(BASE + hash); await mp.waitForSelector(sel, { timeout: 15000, state: 'attached' }); await mp.waitForTimeout(400);
    const w = await wide(); if (w.scroll > 1 || w.over.length) bad.push(`${name}: ${w.scroll}px ${w.over.join(',')}`);
    await mp.screenshot({ path: path.join(OUT, `m-${name}.png`), fullPage: true });
  }
  const rid = (await q(`select id from omr_results where exam_id = $1 and status = 'final' limit 1`, [examId]))[0]?.id;
  if (rid) {
    await mp.click(`[data-sheet="${rid}"]`); await mp.waitForSelector('dialog[open]', { timeout: 15000 }); await mp.waitForTimeout(300);
    const dw = await mp.evaluate(() => { const d = document.querySelector('dialog[open]').getBoundingClientRect(); return d.right <= innerWidth + 1 && d.left >= -1; });
    if (!dw) bad.push('sheet viewer dialog wider than screen');
    await mp.screenshot({ path: path.join(OUT, 'm-viewer.png') });
  }
  ok('phone (390px): OMR pages fit the screen', !bad.length, bad.join(' | '));
  await mctx.close();
}

// ---------- حذف جميع النتائج وإعادة التصحيح ----------
{
  const total = async () => (await q(`select (select count(*)::int from omr_results where exam_id = $1) r, (select count(*)::int from omr_scans where exam_id = $1) s, (select count(*)::int from omr_sheets where exam_id = $1 and status = 'issued') sh`, [examId]))[0];
  const mctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, locale: 'ar' });
  await prepare(mctx); const mp = await mctx.newPage(); await login(mp);
  const openResults = async () => { await mp.goto(BASE + '#/omr'); await mp.waitForSelector('.omr-list'); await mp.goto(BASE + `#/omr/${examId}/results`); await mp.waitForSelector('#omr-xlsx', { timeout: 15000 }); };
  // قراءة محفوظة على الجهاز لم تُرسل: لا يجوز أن تعيد درجة قديمة بعد الحذف
  await mp.goto(BASE + `#/omr/${examId}/scan`); await mp.waitForSelector('.omr-upload input', { timeout: 15000, state: 'attached' });
  await mctx.setOffline(true);
  r = await upload(mp, p2.jpeg, 'stale', /حُفظت على الجهاز/);
  ok('clear: stale reading waits on the device', r.ok);
  await mctx.route('**/mock/rpc/omr_submit_scan', x => x.abort()); // يبقى الإرسال متعذرًا حتى يُفتح الحوار
  await mctx.setOffline(false);
  await openResults();
  const before = await total();
  await mp.click('#omr-clear'); await mp.waitForSelector('#omr-clear-w');
  const txt = (await mp.locator('dialog[open]').innerText()).replace(/[\u2066-\u2069]/g, '');
  ok('clear dialog: counts, irreversible, export offered, pending readings', /الدرجات المرصودة: 5/.test(txt) && /لا يمكن التراجع/.test(txt) && /لم تُرسل بعد: 1/.test(txt) && await mp.locator('#omr-clear-x').count() === 1, txt.replace(/\n+/g, ' ').slice(0, 260));
  ok('clear dialog fits the phone', await mp.evaluate(() => { const d = document.querySelector('dialog[open]'), b = d.getBoundingClientRect(); return b.right <= innerWidth + 1 && b.left >= -1 && d.scrollWidth <= d.clientWidth + 1; }));
  await mp.screenshot({ path: path.join(OUT, 'm-clear-dialog.png') });
  await mp.fill('#omr-clear-w', 'نعم');
  ok('clear: button disabled until حذف is typed', await mp.locator('#omr-clear-go').isDisabled());
  // قاعدة لم تُحدَّث بعد: رسالة واضحة ولا يُحذف شيء، والقراءة المحفوظة باقية
  await mctx.route('**/mock/rpc/omr_clear_results', x => x.fulfill({ contentType: 'application/json', body: JSON.stringify({ error: { code: 'PGRST202', message: 'Could not find the function public.omr_clear_results(p_confirm, p_exam) in the schema cache' } }) }));
  await mp.fill('#omr-clear-w', 'حذف'); await mp.click('#omr-clear-go');
  await mp.waitForSelector('.toast.error');
  ok('clear: missing DB function explained, nothing deleted', /omr-2026-12-23\.sql/.test(await mp.locator('.toast.error').first().innerText()) && JSON.stringify(await total()) === JSON.stringify(before));
  await mctx.unroute('**/mock/rpc/omr_clear_results');
  await mp.click('#omr-clear-go');
  await mp.waitForSelector('.omr-upload input', { timeout: 15000, state: 'attached' });
  const after = await total();
  ok('clear: all results and scans deleted, sheets kept, scanner opened', before.r > 0 && after.r === 0 && after.s === 0 && after.sh === before.sh, JSON.stringify([before, after]));
  await mctx.unroute('**/mock/rpc/omr_submit_scan');
  await mp.evaluate(() => window.dispatchEvent(new Event('online'))); await mp.waitForTimeout(1200);
  ok('clear: stale device reading not resurrected', (await total()).s === 0);
  await openResults();
  ok('clear: button hidden when nothing to delete', await mp.locator('#omr-clear').count() === 0);
  await mp.goto(BASE + `#/omr/${examId}/scan`); await mp.waitForSelector('.omr-upload input', { timeout: 15000, state: 'attached' });
  r = await upload(mp, p1.jpeg, 'again', /اعتُمدت: 10 من 10/);
  ok('clear: printed sheet graded again from scratch', r.ok && (await total()).r === 1, r.t.split('\n')[0]);
  await q(`update omr_exams set status = 'closed' where id = $1`, [examId]);
  await openResults(); await mp.click('#omr-clear'); await mp.waitForSelector('.toast.error');
  ok('clear: closed exam asks to reopen first', await mp.locator('dialog[open]').count() === 0 && /أعد فتحه/.test(await mp.locator('.toast.error').last().innerText()) && (await total()).r === 1);
  await q(`update omr_exams set status = 'open' where id = $1`, [examId]);
  await mctx.close();
}

// ---------- الإغلاق يحفظ، والحذف نهائي ----------
await page.goto(BASE + '#/omr'); await page.waitForSelector(`[data-del="${examId}"]`);
let dlgs = [];
const onDlg = d => { dlgs.push(d.type()); d.type() === 'prompt' ? d.accept('حذف') : d.accept(); };
page.on('dialog', onDlg);
await page.click(`[data-del="${examId}"]`); await page.waitForTimeout(800);
ok('open exam with results: delete asks to close first', dlgs.length === 0 && (await q(`select count(*)::int n from omr_exams where id = $1`, [examId]))[0].n === 1);
await q(`update omr_exams set status = 'closed' where id = $1`, [examId]);
await page.reload(); await page.waitForSelector(`[data-del="${examId}"]`);
ok('closed exam still listed', /مغلق/.test(await page.locator('table.omr-list').innerText()));
await page.click(`[data-del="${examId}"]`);
await page.waitForFunction(id => !document.querySelector(`[data-del="${id}"]`), examId, { timeout: 10000 }).catch(() => {});
page.off('dialog', onDlg);
ok('closed exam deleted permanently after typing حذف', dlgs.join() === 'prompt' && (await q(`select (select count(*) from omr_exams where id = $1) + (select count(*) from omr_results where exam_id = $1) n`, [examId]))[0].n == 0, dlgs.join());
ok('no page errors', !errors.length, errors.slice(0, 3).join(' | '));

console.log(results.join('\n'));
const nf = results.filter(x => x.startsWith('FAIL')).length;
console.log(`\n${results.length - nf}/${results.length} passed · output: ${OUT}`);
await browser.close(); server.close(); await pool.end();
process.exit(nf ? 1 : 0);
