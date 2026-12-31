// اختبار واجهة «التأسيس» بالمتصفح على قاعدة PostgreSQL محلية (schema.sql وseed-tahsili وseed-foundation.sql)،
// بمحاكي supabase-js نفسه في test/supabase-e2e.mjs: كل استدعاء يُنفَّذ بدور authenticated، فتُختبر الدوال المحمية فعليًا.
// التشغيل: PGURL=postgres://postgres@localhost:5433/t1 PG_MODULE=<مسار وحدة pg وبجوارها katex> node test/foundation-ui-e2e.mjs <مجلد الصور>
// يعتمد درس «المادة المحددة» وأسئلة الوحدة 5 داخل القاعدة المحلية فقط، وينشئ طالبًا ومراجعًا للاختبار.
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
const OUT = process.argv[2] || '.';
const SDK = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/+esm';
const C = 'chem.stoich.limiting';

// الإعداد: طالب جديد مسجل في التحصيلي، ومراجع، ودرس معتمد واحد على الأقل
await pool.query(`delete from auth.users where email in ('fdstu@chem21.local', 'fdrev@chem21.local', 'fdtch@chem21.local')`);
// معلم التحصيلي: مسند له المقرر والطالبة، ومقرر كيمياء ليُفتح التأسيس على مادته
await pool.query(`insert into auth.users (id, email) values (gen_random_uuid(), 'fdtch@chem21.local')`);
await pool.query(`update public.profiles set role = 'viewer', display_name = 'المعلم' where email = 'fdtch@chem21.local'`);
await pool.query(`insert into public.teacher_courses (teacher_id, course_id) select p.user_id, c.id from public.profiles p, public.courses c
  where p.email = 'fdtch@chem21.local' and (c.kind = 'tahsili' or c.id = (select min(id) from public.courses where subject_id = 'chem' and status = 'ready'))`);
await pool.query(`insert into auth.users (id, email) values (gen_random_uuid(), 'fdstu@chem21.local'), (gen_random_uuid(), 'fdrev@chem21.local')`);
await pool.query(`update public.profiles set role = 'student', managed = true, display_name = 'سارة أحمد', section = '3/1', profile_confirmed = true where email = 'fdstu@chem21.local'`);
await pool.query(`update public.profiles set role = 'reviewer', display_name = 'المراجع' where email = 'fdrev@chem21.local'`);
await pool.query(`insert into public.course_enrollments (user_id, course_id) select p.user_id, c.id from public.profiles p, public.courses c where p.email = 'fdstu@chem21.local' and c.kind = 'tahsili'`);
await pool.query(`insert into public.teacher_students (teacher_id, student_id) select t.user_id, s.user_id from public.profiles t, public.profiles s where t.email = 'fdtch@chem21.local' and s.email = 'fdstu@chem21.local'`);
await pool.query(`update public.courses set status = 'ready' where kind = 'tahsili'`);
await pool.query(`update public.questions set status = 'approved' where id in (select question_id from public.question_concepts)`);
await pool.query(`update public.foundation_lessons set status = 'draft'`);
await pool.query(`update public.foundation_lessons set status = 'approved' where concept_id in ($1, 'chem.stoich.equation-calcs', 'chem.stoich.yield')`, [C]);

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
    } else {
      const fn = url.pathname.slice('/mock/rpc/'.length);
      if (!/^[a-z_]+$/.test(fn) || fn.startsWith('_')) out = { error: { message: 'not found', code: '42883' } };
      else {
        const meta = await pool.query(`select unnest(proargnames) n, unnest(proargtypes::regtype[]::text[]) t from pg_proc where proname = $1 and pronamespace = 'public'::regnamespace`, [fn]);
        const names = Object.keys(b);
        const args = names.map((n, i) => `${n} => $${i + 1}::${meta.rows.find(r => r.n === n)?.t || 'text'}`);
        const isArr = n => /\[\]$/.test(meta.rows.find(r => r.n === n)?.t || '');
        out = await asRole(uid, `select to_jsonb(public.${fn}(${args.join(', ')})) r`,
          names.map(n => b[n] !== null && typeof b[n] === 'object' && !isArr(n) ? JSON.stringify(b[n]) : b[n]));
      }
    }
    res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(out)); return;
  }
  const file = path.join(root, decodeURIComponent(url.pathname.replace(/^\/Bank\//, '/')));
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    const idx = path.join(file, 'index.html');
    if (fs.existsSync(idx)) { res.writeHead(200, { 'content-type': 'text/html' }); res.end(fs.readFileSync(idx)); return; }
    res.writeHead(404); res.end(); return;
  }
  res.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream' }); res.end(fs.readFileSync(file));
}).listen(8767);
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
    from: () => ({ select: () => ({ eq: () => ({ single: async () => ({ data: null }) }) }) }),
    functions: { invoke: async () => ({ data: null, error: { message: 'n/a' } }) },
  };
}`;

const results = [], errors = [];
const ok = (n, v, extra = '') => { results.push(`${v ? 'PASS' : 'FAIL'} ${n} ${extra}`); };
const browser = await chromium.launch();
const KATEX_DIR = path.join(path.dirname(createRequire(process.env.PG_MODULE + '/').resolve('katex/package.json')), 'dist');
async function newPage(opts) {
  const ctx = await browser.newContext({ locale: 'ar', deviceScaleFactor: 1, ...opts });
  await ctx.route(SDK, r => r.fulfill({ contentType: 'text/javascript', body: FAKE_SDK, headers: { 'access-control-allow-origin': '*' } }));
  await ctx.route('https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/**', r => r.fulfill({ path: path.join(KATEX_DIR, r.request().url().split('/dist/')[1]), headers: { 'access-control-allow-origin': '*' } }));
  await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  const p = await ctx.newPage();
  p.on('pageerror', e => errors.push('pageerror: ' + e.message));
  p.on('console', m => { if (m.type() === 'error' && !/fonts|ERR_FAILED|404/.test(m.text())) errors.push('console: ' + m.text()); });
  return p;
}
const BASE = 'http://localhost:8767/Bank/public/';
const BOOKS = ['chem1', 'chem2-1', 'chem2-2', 'chem3'];
// يمر على صفحات الكتب الأربعة (#/foundation/book/<الكتاب>) ويجمع منها
async function eachBook(pg, fn) {
  for (const k of BOOKS) {
    await pg.goto(BASE + '#/foundation/book/' + k);
    await pg.waitForSelector(`.fd-switch a[aria-current="page"][data-book="${k}"]`);
    await fn(k);
  }
}
const login = async (p, user) => { await p.goto(BASE + '#/'); await p.waitForSelector('#l-user'); await p.fill('#l-user', user); await p.fill('#l-pass', 'x'); await p.click('button[type=submit]'); await p.waitForSelector('.topbar', { state: 'visible' }); };
// الأرقام والوحدات مكتوبة ‎$…$‎: لا يبقى في الصفحة علامة دولار غير مرسومة
const plain = t => t.replace(/[\u2066-\u2069\u200e\u200f]/g, '');
const rawDollars = p => p.locator('main, #app').first().evaluate(el => (el.innerText.match(/\$/g) || []).length);
// يجيب عن أسئلة المرحلة: الصحيح إن طُلب (المفتاح من القاعدة)، وإلا أول بديل
async function answerAll(p, keys) {
  for (const box of await p.locator('.fd-q').all()) {
    const key = await box.getAttribute('data-key');
    const want = keys?.[key];
    const btn = want === undefined ? box.locator('.st-opt').first() : box.locator(`.st-opt[data-orig="${want}"]`);
    await btn.click();
    await p.locator(`.fd-q[data-key="${key}"] .st-fb`).waitFor();
  }
}

try {
  const lesson = JSON.parse(fs.readFileSync(path.join(root, `data/tahsili/foundation/chem/${C}.json`), 'utf8'));
  const keys = Object.fromEntries([lesson.warm, ...lesson.check].map(q => [q.id, q.correct]));

  // ---------- الطالب على الجوال ----------
  const p = await newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  await login(p, 'fdstu');
  await p.goto(BASE + '#/tahsili');
  await p.waitForSelector('#fd-entry:not([hidden])', { timeout: 8000 });
  ok('tahsili home: foundation entry card shown', (await p.locator('#fd-entry').innerText()).includes('التأسيس'));
  await p.screenshot({ path: `${OUT}/fd-entry.png`, fullPage: false });
  // التحصيلي للطالب: المواد الأربع
  const subj = await p.locator('.st-ch').evaluateAll(es => es.map(e => ({ t: e.querySelector('summary').innerText.trim(), open: e.open })));
  const tahHero = await p.locator('.hero').first().innerText();
  ok('tahsili home: student sees all four subjects', subj.length === 4 && ['الأحياء', 'الكيمياء', 'الفيزياء', 'الرياضيات'].every(n => subj.some(x => x.t.includes(n)))
    && tahHero.replace(/[\u2066-\u2069]/g, '').includes('لكل مادة 25%'), JSON.stringify(subj));
  await p.click('#fd-entry a.btn');
  await p.waitForSelector('.fd-books');
  const mapText = await p.locator('#app').innerText();
  ok('map: readiness shown as level, with Qiyas disclaimer', mapText.includes('جاهزيتي للتحصيلي') && mapText.includes('في البداية') && mapText.includes('ليس درجة رسمية'));
  // رفّ الكتب: أربع بطاقات بترتيب المقررات، لكل منها عدد فصوله ودروسه من الفهرس
  const tiles = await p.locator('.fd-tile').evaluateAll(es => es.map(e => ({ k: e.dataset.book, t: e.innerText, href: e.getAttribute('href') })));
  ok('shelf: 4 book tiles in order, with chapters and lessons', JSON.stringify(tiles.map(x => x.k)) === JSON.stringify(BOOKS)
    && plain(tiles[0].t).includes('5 فصول') && plain(tiles[0].t).includes('20 درسًا') && plain(tiles[1].t).includes('28 درسًا')
    && tiles.every(x => x.href === `#/foundation/book/${x.k}`), JSON.stringify(tiles.map(x => x.k)));
  ok('shelf: only real progress (3 ready lessons in 2-1, none elsewhere)', plain(tiles[1].t).includes('دروس التأسيس المتاحة: 3') && tiles.filter(x => x.t.includes('قيد الإعداد')).length === 3);
  ok('shelf: book number isolated LTR in tile', await p.locator('.fd-tile[data-book="chem2-1"] .fd-tile-name bdi[dir="ltr"]').innerText() === '2-1');
  ok('shelf: tiles 2×2 on phone', await p.locator('.fd-tile').evaluateAll(es => { const r = es.map(e => e.getBoundingClientRect()); return Math.abs(r[0].top - r[1].top) < 2 && r[2].top > r[0].bottom - 1 && r.every(x => x.height >= 44); }));
  await p.screenshot({ path: `${OUT}/fd-map.png`, fullPage: true });
  // فتح كتاب: صفحة الكتاب وحده، والتركيز على عنوانه، والمبدّل يشير إليه
  await p.click('.fd-tile[data-book="chem2-1"]');
  await p.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem2-1"]');
  ok('book: opens only that book (deep-linkable hash)', (await p.evaluate(() => location.hash)) === '#/foundation/book/chem2-1'
    && plain(await p.locator('h1').innerText()) === 'كيمياء 2-1' && (await p.locator('.fd-chap').count()) === 7 && (await p.locator('.fd-tile').count()) === 0);
  ok('book: focus moves to the book title', (await p.evaluate(() => document.activeElement?.id)) === 'fd-book-title');
  const expanded = await p.locator('.fd-chap-btn[aria-expanded="true"]').evaluateAll(es => es.map(e => e.dataset.toggle));
  ok('book: only the chapter with ready lessons is expanded', JSON.stringify(expanded) === '["5"]', JSON.stringify(expanded));
  ok('book: collapsed chapters hide their panels', (await p.locator('.fd-chap-body[hidden]').count()) === 6 && !(await p.locator('#fd-ch-chem2-1-1').isVisible()));
  // الطي بلوحة المفاتيح: Enter يفتح، والمسافة تطوي، وaria-controls يشير إلى اللوحة نفسها
  const t1 = p.locator('[data-toggle="1"]');
  ok('chapter toggle: aria-controls names its panel', (await t1.getAttribute('aria-controls')) === 'fd-ch-chem2-1-1' && (await t1.evaluate(b => b.tagName)) === 'BUTTON');
  await t1.focus(); await p.keyboard.press('Enter');
  ok('chapter toggle: Enter expands', (await t1.getAttribute('aria-expanded')) === 'true' && await p.locator('#fd-ch-chem2-1-1').isVisible());
  await p.keyboard.press('Space');
  ok('chapter toggle: Space collapses, focus stays', (await t1.getAttribute('aria-expanded')) === 'false' && !(await p.locator('#fd-ch-chem2-1-1').isVisible())
    && (await p.evaluate(() => document.activeElement?.dataset.toggle)) === '1');
  ok('chapter toggle: 44px touch target', (await t1.boundingBox()).height >= 44);
  await p.click('#fd-all');
  ok('expand all: every chapter open', (await p.locator('.fd-chap-btn[aria-expanded="false"]').count()) === 0 && (await p.locator('#fd-all').innerText()).includes('اطوِ'));
  await p.click('#fd-all');
  ok('collapse all: every chapter closed', (await p.locator('.fd-chap-btn[aria-expanded="true"]').count()) === 0);
  // التبديل بين الكتب، والرابط المباشر، وزر الرجوع
  await p.click('.fd-switch a[data-book="chem3"]');
  await p.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem3"]');
  ok('switch: book tabs move to كيمياء 3', plain(await p.locator('h1').innerText()) === 'كيمياء 3' && (await p.locator('.fd-chap').count()) === 4);
  await p.goBack();
  await p.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem2-1"]');
  ok('back button returns to the previous book', plain(await p.locator('h1').innerText()) === 'كيمياء 2-1');
  await p.goto(BASE + '#/foundation/book/chem2-2'); await p.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem2-2"]');
  ok('deep link opens a book directly', (await p.locator('.fd-chap').count()) === 6);
  await p.goto(BASE + '#/foundation/book/nope'); await p.waitForSelector('.fd-books');
  ok('unknown book falls back to the shelf', (await p.evaluate(() => location.hash)) === '#/foundation/subject/chem');
  // الفيزياء دروسها مسودات: لا يراها الطالب، ولا يظهر له مبدّل المواد
  ok('student: no subject switcher while physics has no approved lesson', (await p.locator('.fd-subj').count()) === 0);
  // الفهرس كاملًا عبر الكتب الأربعة: كل دروس الكتاب مغطاة، ولا درس «قيد الإعداد» بلا تأسيس
  const cov = { lessons: 0, todo: 0, todoBtns: 0, drafts: 0, s0: 0, nodes: 0 };
  let linkOk = false;
  await eachBook(p, async () => {
    cov.lessons += await p.locator('.fd-les').count();
    cov.todo += await p.locator('.fd-todo').count();
    cov.todoBtns += await p.locator('.fd-todo a.btn, .fd-todo button').count();
    cov.drafts += await p.locator('a[href="#/foundation/chem.mole.mole"]').count();
    cov.s0 += await p.locator('.fd-node .fd-st.s0').count();
    cov.nodes += await p.locator('.fd-node:not(.fd-todo)').count();
    const link = p.locator('.fd-link', { hasText: 'صيغ الأملاح المائية' });
    if (await link.count()) linkOk = (await link.count()) === 1 && (await link.innerText()).includes('مشروح في') && (await link.locator('a.btn').count()) === 0
      && (await p.locator('.fd-todo', { hasText: 'صيغ الأملاح المائية' }).count()) === 0;
  });
  ok('map: full book index (85 lessons across 4 books, all covered)', cov.lessons === 85 && cov.todo === 0, JSON.stringify(cov));
  ok('map: draft lessons hidden from student', cov.drafts === 0 && mapText.includes('قيد الإعداد'));
  ok('map: all states start «لم يبدأ»', cov.s0 === cov.nodes && cov.nodes > 0, JSON.stringify(cov));
  ok('map: lesson covered by an earlier book links to it (not «in preparation»)', linkOk);
  ok('map: unready lesson has no buttons', cov.todoBtns === 0);
  await p.goto(BASE + '#/foundation/book/chem2-1'); await p.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem2-1"]');
  ok('book: open/closed chapters are remembered when returning', (await p.locator('.fd-chap-btn[aria-expanded="true"]').count()) === 0);
  await p.click('[data-toggle="5"]');
  await p.screenshot({ path: `${OUT}/fd-book.png`, fullPage: true });

  await p.click(`a.btn[href="#/foundation/${C}"]`);
  await p.waitForSelector('.fd-run .fd-q');
  ok('lesson: crumb links back to its book', (await p.locator('.fd-run .crumbs a[href="#/foundation/book/chem2-1"]').count()) === 1);
  ok('lesson: stage 1 diagnostic', (await p.locator('.fd-stagename').innerText()).includes('اكتشف ما تعرفه'));
  ok('lesson: next disabled before answering', await p.locator('#fd-next').isDisabled());
  ok('lesson: prereq hint (equation calcs)', (await p.locator('.fd-pre').innerText()).includes('حسابات المعادلات'));
  await answerAll(p, { warm: 1 }); // إجابة خاطئة عمدًا
  ok('warm: wrong answer shows reason', (await p.locator('.st-fb').innerText()).includes('لماذا'));
  await p.screenshot({ path: `${OUT}/fd-s1.png`, fullPage: true });
  await p.click('#fd-next');
  // المحاكاة
  await p.waitForSelector('#fd-run');
  ok('discover: skip label before finishing simulation', (await p.locator('#fd-next').innerText()).includes('تخطَّ'));
  await p.click('#fd-run'); await p.click('#fd-run');
  ok('sim: stops after 2 runs (H₂ runs out)', await p.locator('#fd-run').isDisabled() && (await p.locator('.fd-simmsg').innerText()).includes('توقف'));
  ok('sim: conclusion shown', await p.locator('.fd-after').isVisible());
  const pools = (await p.locator('.fd-pool .small').allInnerTexts()).map(plain);
  ok('sim: 0 H₂ and 1 O₂ left, 4 H₂O made', pools[0] === 'بقي 0' && pools[1] === 'بقي 1' && /4$/.test(pools[2]), JSON.stringify(pools));
  // الترتيب المرئي الفعلي: «2» يسار «1» في «2-1»، و«كيمياء» يمين الرقم
  const order = await p.locator('.fd-meta').evaluate(el => {
    const bdi = el.querySelector('bdi'), t = bdi.firstChild, r = document.createRange();
    const x = i => { r.setStart(t, i); r.setEnd(t, i + 1); return r.getBoundingClientRect().left; };
    const word = document.createRange(); word.setStart(el.firstChild, 0); word.setEnd(el.firstChild, 3);
    return { two: x(0), one: x(2), word: word.getBoundingClientRect().left };
  });
  ok('lesson meta: «2-1» reads left-to-right, after «كيمياء»', order.two < order.one && order.word > order.one, JSON.stringify(order));
  ok('lesson meta: book numbers isolated LTR', await p.locator('.fd-meta bdi[dir="ltr"]').first().innerText() === '2-1');
  await p.waitForTimeout(300);
  await p.screenshot({ path: `${OUT}/fd-s2-sim.png`, fullPage: true });
  await p.click('#fd-next');
  // البطاقات
  await p.waitForSelector('.fd-deck');
  // التنقل بين البطاقات يحرّك شريطها وحده، ولا تقفز الصفحة ولو كان جزء من البطاقة خارج الشاشة
  const pos = () => p.evaluate(() => ({ x: scrollX, y: scrollY }));
  await p.evaluate(() => { document.body.style.paddingBottom = '900px'; scrollTo(0, document.querySelector('.fd-deck').getBoundingClientRect().top + scrollY + 120); }); await p.waitForTimeout(300);
  const pos0 = await pos();
  await p.click('#fd-cnext'); await p.waitForTimeout(600);
  ok('cards: arrows move to card 2', await p.locator('.fd-dots span').nth(1).evaluate(e => e.classList.contains('on')));
  const pos1 = await pos();
  await p.click('#fd-cprev'); await p.waitForTimeout(600);
  const pos2 = await pos();
  ok('cards: arrows do not move the page', JSON.stringify([pos1, pos2]) === JSON.stringify([pos0, pos0]) && await p.locator('.fd-dots span').nth(0).evaluate(e => e.classList.contains('on')), JSON.stringify([pos0, pos1, pos2]));
  await p.click('#fd-cnext'); await p.waitForTimeout(600);
  await p.evaluate(() => { document.body.style.paddingBottom = ''; scrollTo(0, 0); });
  // الصفحة لا تتمرر أفقيًا ولو حاول سكربت أو سحب تحريكها (إزاحة سفاري على الآيباد)
  for (const vw of [820, 1000]) { await p.setViewportSize({ width: vw, height: 750 }); await p.waitForTimeout(300);
    const r = await p.evaluate(() => { scrollTo(-200, scrollY); const x = scrollX; document.documentElement.scrollLeft = -200; return { x, x2: document.documentElement.scrollLeft, sw: document.documentElement.scrollWidth, W: document.documentElement.clientWidth, ox: getComputedStyle(document.documentElement).overflowX, bx: getComputedStyle(document.body).overflowX }; });
    const st = await p.evaluate(async () => { document.body.style.paddingBottom = '1500px'; scrollTo(0, 400); await new Promise(r => setTimeout(r, 100));
      const t = document.querySelector('.topbar'), o = { y: scrollY, pos: getComputedStyle(t).position, top: Math.round(t.getBoundingClientRect().top) }; document.body.style.paddingBottom = ''; scrollTo(0, 0); return o; });
    ok(`layout: vertical scroll and sticky topbar intact (${vw}px)`, st.y === 400 && (st.pos !== 'sticky' || st.top === 0), JSON.stringify(st));
    ok(`cards: page never scrolls sideways (${vw}px)`, r.x === 0 && r.x2 === 0 && r.sw === r.W && r.ox === 'hidden' && r.bx === 'clip', JSON.stringify(r)); }
  await p.setViewportSize({ width: 390, height: 844 });
  await p.screenshot({ path: `${OUT}/fd-s3-cards.png` });
  await p.click('#fd-next');
  // المثال خطوة خطوة
  await p.waitForSelector('.fd-ws');
  const steps = lesson.example.steps.length;
  ok('example: one step shown first', (await p.locator('.fd-ws').count()) === 1);
  for (let i = 1; i < steps; i++) await p.click('#fd-next');
  ok('example: all steps revealed by next', (await p.locator('.fd-ws').count()) === steps);
  await p.waitForTimeout(300);
  await p.screenshot({ path: `${OUT}/fd-s4-example.png`, fullPage: true });
  await p.click('#fd-next');
  // اختبر فهمك: خطأ في اثنين يفتح مسار العلاج
  await p.waitForSelector('.fd-q[data-key="c1"]');
  await answerAll(p, { c1: (keys.c1 + 1) % 4, c2: (keys.c2 + 1) % 4, c3: keys.c3 });
  ok('check: weak result opens remedial path', await p.locator('.fd-remedy').isVisible() && (await p.locator('.fd-remedy').innerText()).includes('راجع بطاقات المفهوم'));
  await p.screenshot({ path: `${OUT}/fd-s5-remedy.png`, fullPage: true });
  await p.click('#fd-redo');
  ok('remedy: back to cards', (await p.locator('.fd-stagename').innerText()).includes('افهم المفهوم'));
  await p.click('#fd-next'); await p.click('#fd-next');
  // الإجابات محفوظة في الدرس الجاري؛ ننتقل إلى التحصيلي
  await p.click('#fd-next');
  await p.waitForSelector('.fd-q[data-key^="b"]');
  ok('tahsili stage: 2 bank questions', (await p.locator('.fd-q').count()) === 2);
  const bankKeys = {};
  for (const k of await p.locator('.fd-q').evaluateAll(es => es.map(e => e.dataset.key))) {
    bankKeys[k] = (await pool.query('select correct_index from public.question_answers where question_id = $1', [Number(k.slice(1))])).rows[0].correct_index;
  }
  await answerAll(p, bankKeys);
  await p.screenshot({ path: `${OUT}/fd-s6-bank.png`, fullPage: true });
  await p.click('#fd-next');
  await p.waitForSelector('.fd-mc');
  await p.waitForSelector('.fd-state');
  const cardText = await p.locator('#app').innerText();
  ok('mastery card: completion ≠ mastery (still learning)', cardText.includes('قيد التعلم') && cardText.includes('إكمال الدرس خطوة'));
  ok('mastery card: next concept link (yield)', await p.locator('.fd-next a[href="#/foundation/chem.stoich.yield"]').count() === 1);
  ok('no raw $ left (math rendered)', (await rawDollars(p)) === 0, String(await rawDollars(p)));
  await p.screenshot({ path: `${OUT}/fd-s7-card.png`, fullPage: true });
  const prog = (await pool.query(`select stage, completed_at is not null done from public.foundation_progress f join public.profiles p on p.user_id = f.user_id where p.email = 'fdstu@chem21.local' and concept_id = $1`, [C])).rows[0];
  ok('progress saved in DB (stage 7, completed)', prog?.stage === 7 && prog.done, JSON.stringify(prog));
  const fa = (await pool.query(`select count(*) filter (where counts)::int c, count(*)::int n from public.foundation_answers f join public.profiles p on p.user_id = f.user_id where p.email = 'fdstu@chem21.local'`)).rows[0];
  ok('answers saved: warm not counted', fa.n === 6 && fa.c === 5, JSON.stringify(fa));

  // تحدٍّ سريع: جلسة التدريب العادية
  await p.click('#fd-quick');
  await p.waitForSelector('.st-run .st-q');
  ok('quick challenge: practice runner opens', plain(await p.locator('.st-top').innerText()).includes('سؤال 1 من'));
  const n = Number(plain(await p.locator('.st-top').innerText()).match(/من (\d+)/)[1]);
  for (let i = 0; i < n; i++) {
    await p.locator('.st-opt').first().click();
    await p.locator('#st-next').waitFor();
    await p.click('#st-next');
  }
  await p.waitForSelector('.st-result');
  ok('quick challenge: summary has return to card', await p.locator('#st-fd').isVisible());
  await p.click('#st-fd');
  await p.waitForSelector('.fd-state');
  ok('back on mastery card after challenge', (await p.locator('.fd-stagename').innerText()).includes('بطاقة الإتقان'));
  await p.goto(BASE + '#/foundation/book/chem2-1'); await p.waitForSelector('.fd-chap');
  ok('book: chapter of the last lesson opens on return', await p.locator(`.fd-node[data-concept="${C}"]`).isVisible());
  ok('map: concept now not «لم يبدأ»', !(await p.locator(`.fd-node:has(a[href="#/foundation/${C}"]) .fd-st.s0`).count()));
  await p.screenshot({ path: `${OUT}/fd-map-after.png`, fullPage: true });

  // ---------- المراجع على الحاسب ----------
  const r = await newPage({ viewport: { width: 1280, height: 900 } });
  await login(r, 'fdrev');
  await r.goto(BASE + '#/foundation'); await r.waitForSelector('.fd-books');
  ok('reviewer: shelf tiles show approval status', (await r.locator('.fd-tile[data-book="chem2-1"] .badge.ok').innerText()).includes('3')
    && (await r.locator('.fd-tile .badge.warn').count()) === 4 && (await r.locator('.fd-tile .fd-st').count()) === 0);
  ok('reviewer: tiles 4 across on desktop', await r.locator('.fd-tile').evaluateAll(es => { const t = es.map(e => e.getBoundingClientRect().top); return es.length === 4 && Math.max(...t) - Math.min(...t) < 8; }));
  await r.screenshot({ path: `${OUT}/fd-review.png`, fullPage: true });
  const rev = { warn: 0, ok: 0 };
  await eachBook(r, async () => { rev.warn += await r.locator('.fd-node .badge.warn').count(); rev.ok += await r.locator('.fd-node .badge.ok').count(); }, BASE);
  ok('reviewer: sees all lessons incl. drafts', rev.warn === 144 && rev.ok === 3, JSON.stringify(rev));
  // الأحياء: رسم الدرس يُكبَّر بالضغط عليه
  await r.goto(BASE + '#/foundation/bio.bact.cell'); await r.waitForSelector('#fd-next');
  for (let i = 0; i < 2; i++) { const w = r.locator('.fd-q button, .fd-opt').first(); if (await w.count()) await w.click().catch(() => {}); await r.locator('#fd-next').click(); }
  await r.waitForSelector('.fd-figs img.fd-zoomable');
  const figW = await r.locator('.fd-figs img.fd-zoomable').first().evaluate(im => im.getBoundingClientRect().width);
  await r.locator('.fd-figs img.fd-zoomable').first().click();
  await r.waitForSelector('dialog.fd-zoom[open] .fz-body img');
  const zoomW = await r.locator('dialog.fd-zoom .fz-body img').evaluate(im => im.getBoundingClientRect().width);
  ok('bio lesson: diagram opens enlarged on click', zoomW > figW && /qimg\/fd\/bio\/bacterium\.svg$/.test(await r.locator('dialog.fd-zoom .fz-body img').getAttribute('src')), JSON.stringify({ figW, zoomW }));
  await r.click('#fz-x'); await r.waitForSelector('dialog.fd-zoom', { state: 'detached', timeout: 3000 }).catch(() => {});
  ok('bio lesson: zoom dialog closes and is removed', (await r.locator('dialog.fd-zoom').count()) === 0);
  await r.goto(BASE + '#/foundation/subject/chem'); await r.waitForSelector('.fd-books');
  // الفيزياء: مادة ثانية بالبنية نفسها
  await r.goto(BASE + '#/foundation'); await r.waitForSelector('.fd-subj');
  ok('reviewer: subject switcher shows chemistry, physics, math and biology', (await r.locator('.fd-subj a').allInnerTexts()).join() === 'الكيمياء,الفيزياء,الرياضيات,الأحياء'
    && (await r.locator('.fd-subj a[aria-current="page"]').getAttribute('data-subject')) === 'chem');
  await r.click('.fd-subj a[data-subject="phys"]');
  await r.waitForSelector('.fd-subj a[aria-current="page"][data-subject="phys"]');
  ok('physics shelf: four physics books', (await r.locator('.fd-tile').evaluateAll(es => es.map(e => e.dataset.book).join())) === 'phys1,phys2,phys3-1,phys3-2'
    && (await r.locator('.fd-tile[data-book="phys1"] .badge.warn').innerText()).includes('34'), JSON.stringify([await r.locator('.fd-tile').evaluateAll(es => es.map(e => e.dataset.book)), await r.locator('.fd-tile .fd-tile-sum').allInnerTexts()]));
  await r.click('.fd-tile[data-book="phys1"]');
  await r.waitForSelector('.fd-switch a[aria-current="page"][data-book="phys1"]');
  ok('physics book: chapters and crumbs name physics', (await r.locator('.fd-chap').count()) === 6 && (await r.locator('nav.crumbs, .crumbs').first().innerText()).includes('الفيزياء'));
  await r.goto(BASE + '#/foundation/book/phys3-1'); await r.waitForSelector('.fd-switch a[aria-current="page"][data-book="phys3-1"]');
  ok('phys3-1 book: 9 chapters, 22 lessons from the index', (await r.locator('.fd-chap').count()) === 9 && (await r.locator('.fd-les').count()) === 22
    && (await r.locator('.fd-bookhead').innerText()).includes('22'));
  await r.goto(BASE + '#/foundation/phys.intro.measurement'); await r.waitForSelector('.fd-meta');
  ok('physics lesson preview opens', (await r.locator('h1').innerText()).includes('القياس'));
  await r.goto(BASE + '#/foundation'); await r.waitForSelector('.fd-subj');
  ok('foundation remembers the last subject', (await r.locator('.fd-subj a[aria-current="page"]').getAttribute('data-subject')) === 'phys');
  await r.goto(BASE + '#/foundation/subject/chem'); await r.waitForSelector('.fd-subj a[aria-current="page"][data-subject="chem"]');
  await r.goto(BASE + '#/foundation/book/chem2-1'); await r.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem2-1"]');
  await r.click('#fd-all');
  ok('reviewer: covered-lesson card opens the lesson in the earlier book', (await r.locator('.fd-link', { hasText: 'صيغ الأملاح المائية' }).locator('a.btn[href="#/foundation/chem.mole.hydrates"]').count()) === 1);
  await r.locator('ul.fd-map', { has: r.locator('.fd-link', { hasText: 'صيغ الأملاح المائية' }) }).screenshot({ path: `${OUT}/fd-linked.png` });
  await r.goto(BASE + '#/foundation/book/chem1'); await r.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem1"]');
  await r.locator('.fd-chap', { has: r.locator('[data-status="chem.mole.mole"]') }).locator('.fd-chap-btn').click();
  await r.click('[data-status="chem.mole.mole"]');
  await r.waitForSelector('.fd-node:has([data-status="chem.mole.mole"][data-to="draft"])');
  ok('reviewer: approve lesson from map', (await pool.query(`select status from public.foundation_lessons where concept_id = 'chem.mole.mole'`)).rows[0].status === 'approved');
  ok('reviewer: chapter stays open and focus returns to the button after approving', await r.locator('[data-status="chem.mole.mole"]').isVisible()
    && (await r.evaluate(() => document.activeElement?.dataset.status)) === 'chem.mole.mole');
  await r.goto(BASE + '#/foundation/chem.mole.mole'); await r.waitForSelector('.fd-run');
  ok('reviewer: preview lesson with status badge', (await r.locator('.fd-meta').innerText()).includes('معتمد'));
  await r.screenshot({ path: `${OUT}/fd-review-lesson.png`, fullPage: true });
  // الرياضيات: كتب أول ثانوي وثاني ثانوي، ورسم الدرس يُحمَّل في الاكتشاف وفي البطاقة
  await r.goto(BASE + '#/foundation/subject/math'); await r.waitForSelector('.fd-subj a[aria-current="page"][data-subject="math"]');
  ok('math shelf: first-, second- and third-year books', (await r.locator('.fd-tile').evaluateAll(es => es.map(e => e.dataset.book).join())) === 'math1-1,math1-2,math2-1,math2-2,math3-1,math3-2');
  await r.goto(BASE + '#/foundation/math.quad.parallelogram'); await r.waitForSelector('.fd-run .fd-q');
  await answerAll(r); await r.click('#fd-next'); await r.waitForSelector('.fd-after');
  await r.waitForFunction(() => { const i = document.querySelector('.fd-figs img'); return i && i.complete && i.naturalWidth > 0; });
  ok('math lesson: figure has a readable size', await r.locator('.fd-figs img').first().evaluate(i => i.getBoundingClientRect().width >= 200));
  ok('math lesson: discover figure loads with alt text', (await r.locator('.fd-figs img').first().getAttribute('alt')).includes('ABCD'));
  await r.screenshot({ path: `${OUT}/fd-math-discover.png`, fullPage: false });
  // مرحلة الاكتشاف: الفقرات والقوائم تُعرض منفصلة لا في سطر واحد
  await r.goto(BASE + '#/foundation/chem.hydrocarbons.alkane-naming'); await r.waitForSelector('.fd-run .fd-q');
  await answerAll(r); await r.click('#fd-next'); await r.waitForSelector('.fd-after');
  ok('discover: blocks keep paragraphs and lists', (await r.locator('main .card ul li').count()) === 3 && (await r.locator('main .card > p').count()) >= 1);
  await r.screenshot({ path: `${OUT}/fd-discover-list.png`, fullPage: false });
  // الطالب يراه الآن
  await p.goto(BASE + '#/foundation/book/chem1'); await p.waitForSelector('.fd-switch a[aria-current="page"][data-book="chem1"]');
  ok('student: newly approved lesson appears', await p.locator('a[href="#/foundation/chem.mole.mole"]').count() === 1);
  // الوضع الليلي على الحاسب
  const d = await newPage({ viewport: { width: 1280, height: 900 }, colorScheme: 'dark' });
  await login(d, 'fdstu');
  await d.goto(BASE + `#/foundation/${C}`); await d.waitForSelector('.fd-run');
  await d.screenshot({ path: `${OUT}/fd-dark-desktop.png`, fullPage: true });

  // ---------- معلم التحصيلي: الدروس المعتمدة، والعرض في الحصة، وإتقان طلابه ----------
  const t = await newPage({ viewport: { width: 1366, height: 820 } });
  await login(t, 'fdtch');
  await t.waitForSelector('.th-class a[href="#/foundation"]');
  ok('teacher: home starts with the classroom panel', true);
  ok('teacher: sidebar shows foundation lessons', await t.locator('.nav a[data-nav="foundation"]').isVisible());
  await t.goto(BASE + '#/course'); await t.waitForSelector('.th-class');
  ok('teacher: tahsili course page hides content-team status', (await t.locator('.course-status').count()) === 0);
  await t.goto(BASE + '#/foundation'); await t.waitForSelector('.fd-books');
  ok('teacher: map shows teacher note and no drafts', await t.locator('.fd-tnote').isVisible() && (await t.locator('.badge.warn').count()) === 0
    && (await t.locator('.crumbs').innerText()).includes('عرض المعلم'));
  await t.goto(BASE + '#/foundation/book/chem2-1'); await t.waitForSelector('.fd-chap');
  ok('teacher: approved lesson has present link', await t.locator(`a[href="#/foundation/${C}/present"]`).count() === 1);
  await t.goto(BASE + `#/foundation/${C}`); await t.waitForSelector('#fd-show');
  ok('teacher: next stage open without answering', await t.locator('#fd-next').isEnabled());
  await t.click('.fd-reveal'); await t.waitForSelector('.st-fb');
  ok('teacher: reveal shows correct answer and reasons', (await t.locator('.st-fb').innerText()).includes('الإجابة الصحيحة') && await t.locator('.st-opt.ok').count() === 1);
  await t.click('.fd-again'); await t.waitForSelector('.fd-reveal');
  ok('teacher: question can be asked again', await t.locator('.st-fb').count() === 0);
  await t.goto(BASE + `#/foundation/${C}/present`); await t.waitForSelector('.fd-present');
  ok('teacher: present mode hides chrome', !(await t.locator('.topbar').isVisible()) && await t.evaluate(() => document.documentElement.classList.contains('fd-presenting')));
  await t.keyboard.press('ArrowLeft'); await t.waitForFunction(() => document.querySelector('.fd-stagename b')?.textContent.replace(/[\u2066-\u2069]/g, '') === '2/7');
  ok('teacher: arrow key moves to next stage', true);
  // مرحلة المثال: السهم يعرض خطوات الحل واحدة واحدة قبل الانتقال
  for (let i = 0; i < 20 && plain(await t.locator('.fd-stagename b').innerText()) !== '5/7'; i++) { await t.keyboard.press('ArrowLeft'); await t.waitForTimeout(80); }
  ok('teacher: arrows step through to the check questions', plain(await t.locator('.fd-stagename b').innerText()) === '5/7');
  await t.click('.fd-q .fd-reveal'); await t.waitForSelector('.fd-q .st-fb');
  await t.screenshot({ path: `${OUT}/fd-teacher-present.png` });
  await t.click('#fd-endshow'); await t.waitForSelector('#fd-show');
  ok('teacher: end show restores chrome', await t.locator('.topbar').isVisible() && !(await t.evaluate(() => document.documentElement.classList.contains('fd-presenting'))));
  ok('teacher: answers not saved', (await pool.query(`select count(*)::int n from public.foundation_answers a join public.profiles p on p.user_id = a.user_id where p.email = 'fdtch@chem21.local'`)).rows[0].n === 0);
  await t.goto(BASE + '#/foundation/class'); await t.waitForSelector('.fc-pick');
  ok('teacher: class page lists own student and suggestions', (await t.locator('.fc-table').last().innerText()).includes('سارة أحمد') && await t.locator('.fc-pick > li').count() > 0);
  await t.screenshot({ path: `${OUT}/fd-teacher-class.png`, fullPage: true });

  // ---------- المرحلة الثانية: أسئلة التجميعات في الحصة، وخطة الحصة، و«أرسل لطلابي» ----------
  await t.goto(BASE + '#/foundation/bank/chem'); await t.waitForSelector('.fb-units li');
  ok('teacher bank: units with approved questions', (await t.locator('.fb-units li').count()) > 0);
  await t.selectOption('#fb-count', '10');
  await t.locator('.fb-units li', { hasText: 'الحسابات الكيميائية' }).first().locator('a').click();
  await t.waitForSelector('.fd-present .st-stem');
  ok('teacher bank: present mode with question 1 of 10', plain(await t.locator('.fd-stagename b').innerText()) === '1/10' && !(await t.locator('.topbar').isVisible()));
  await t.locator('[data-pick="0"]').click();
  await t.keyboard.press('r'); await t.waitForSelector('.fd-present .st-fb');
  ok('teacher bank: R reveals answer and explanation', (await t.locator('.st-fb').innerText()).includes('الإجابة الصحيحة') && await t.locator('.st-opt.ok').count() === 1);
  await t.keyboard.press('ArrowLeft'); await t.waitForFunction(() => document.querySelector('.fd-stagename b')?.textContent.replace(/[\u2066-\u2069]/g, '') === '2/10');
  ok('teacher bank: arrow moves to next question', !(await t.locator('.st-fb').count()));
  await t.click('#fd-endshow'); await t.waitForSelector('.fb-units');
  ok('teacher bank: exit restores chrome', await t.locator('.topbar').isVisible());
  await t.goto(BASE + `#/foundation/qs/chem~c~${C}`); await t.waitForSelector('.fd-present .st-stem');
  ok('teacher bank: concept questions', (await t.locator('.fd-head h1').innerText()).includes('المادة المحددة'));
  await t.goto(BASE + `#/foundation/${C}/plan`); await t.waitForSelector('.fp-sec');
  ok('teacher plan: sections with durations', (await t.locator('.fp-sec').count()) >= 6 && (await t.locator('.fp-min').first().innerText()).includes('3'));
  await t.screenshot({ path: `${OUT}/fd-teacher-plan.png`, fullPage: true });
  await t.locator('.fp-sec', { hasText: 'التحقق من الفهم' }).locator('a.fd-show-btn').click();
  await t.waitForSelector('.fd-present');
  ok('teacher plan: section opens present mode at its stage', plain(await t.locator('.fd-stagename b').innerText()) === '5/7');
  await t.goto(BASE + `#/foundation/${C}/plan`); await t.waitForSelector('#fp-send');
  await t.click('#fp-send'); await t.waitForSelector('dialog.fd-send[open]');
  await t.click('#fs-send'); await t.waitForSelector('dialog.fd-send', { state: 'detached' });
  const sent = (await pool.query(`select c.body, (select count(*)::int from public.comm_recipients r where r.comm_id = c.id) n from public.comms c
    join public.profiles p on p.user_id = c.sender_id where p.email = 'fdtch@chem21.local' order by c.id desc limit 1`)).rows[0];
  ok('teacher send: message with lesson link reaches own student', sent?.body.includes(`[[fd:${C}]]`) && sent.n === 1, JSON.stringify(sent));
  await p.goto(BASE + '#/inbox'); await p.waitForSelector('.in-list');
  ok('student inbox: lesson button opens foundation lesson', await p.locator(`.in-list a[href="#/foundation/${C}"]`).count() === 1
    && !(await p.locator('.in-list').innerText()).includes('[[fd:'));
  await p.click(`.in-list a[href="#/foundation/${C}"]`); await p.waitForSelector('.fd-run');
  ok('student: opens the lesson from the message', (await p.locator('.fd-head h1').innerText()).includes('المادة المحددة'));
} catch (e) {
  results.push('FAIL exception ' + e.message);
} finally {
  await browser.close(); server.close(); await pool.end();
}
console.log(results.join('\n'));
if (errors.length) console.log('ERRORS:\n' + errors.join('\n'));
console.log(`\n${results.filter(x => x.startsWith('PASS')).length} passed, ${results.filter(x => x.startsWith('FAIL')).length + errors.length} failed`);
process.exit(results.some(x => x.startsWith('FAIL')) || errors.length ? 1 : 0);
