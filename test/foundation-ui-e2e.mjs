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
await pool.query(`delete from auth.users where email in ('fdstu@chem21.local', 'fdrev@chem21.local')`);
await pool.query(`insert into auth.users (id, email) values (gen_random_uuid(), 'fdstu@chem21.local'), (gen_random_uuid(), 'fdrev@chem21.local')`);
await pool.query(`update public.profiles set role = 'student', managed = true, display_name = 'سارة أحمد', section = '3/1', profile_confirmed = true where email = 'fdstu@chem21.local'`);
await pool.query(`update public.profiles set role = 'reviewer', display_name = 'المراجع' where email = 'fdrev@chem21.local'`);
await pool.query(`insert into public.course_enrollments (user_id, course_id) select p.user_id, c.id from public.profiles p, public.courses c where p.email = 'fdstu@chem21.local' and c.kind = 'tahsili'`);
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
  await p.click('#fd-entry a.btn');
  await p.waitForSelector('.fd-book');
  const mapText = await p.locator('#app').innerText();
  ok('map: readiness shown as level, with Qiyas disclaimer', mapText.includes('جاهزيتي للتحصيلي') && mapText.includes('في البداية') && mapText.includes('ليس درجة رسمية'));
  ok('map: draft lessons hidden from student', (await p.locator(`a[href="#/foundation/chem.mole.mole"]`).count()) === 0 && mapText.includes('الدرس قيد الإعداد'));
  ok('map: all states start «لم يبدأ»', (await p.locator('.fd-node .fd-st.s0').count()) === (await p.locator('.fd-node:not(.fd-todo)').count()));
  const link = p.locator('.fd-link', { hasText: 'صيغ الأملاح المائية' });
  ok('map: lesson covered by an earlier book links to it (not «in preparation»)', (await link.count()) === 1 && (await link.innerText()).includes('مشروح في')
    && (await link.locator('a.btn').count()) === 0 && (await p.locator('.fd-todo', { hasText: 'صيغ الأملاح المائية' }).count()) === 0);
  ok('map: full book index (85 lessons, books in order)', (await p.locator('.fd-book').count()) === 4 && (await p.locator('.fd-book summary').first().innerText()).includes('كيمياء')
    && (await p.locator('.fd-todo', { hasText: 'هاليدات الألكيل وهاليدات الأريل' }).count()) === 1);
  ok('map: unready lesson has no buttons', (await p.locator('.fd-todo a.btn, .fd-todo button').count()) === 0);
  await p.screenshot({ path: `${OUT}/fd-map.png`, fullPage: true });

  await p.click(`a.btn[href="#/foundation/${C}"]`);
  await p.waitForSelector('.fd-run .fd-q');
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
  await p.click('#fd-cnext'); await p.waitForTimeout(600);
  ok('cards: arrows move to card 2', await p.locator('.fd-dots span').nth(1).evaluate(e => e.classList.contains('on')));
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
  await p.goto(BASE + '#/foundation'); await p.waitForSelector('.fd-book');
  ok('map: concept now not «لم يبدأ»', !(await p.locator(`.fd-node:has(a[href="#/foundation/${C}"]) .fd-st.s0`).count()));
  await p.screenshot({ path: `${OUT}/fd-map-after.png`, fullPage: true });

  // ---------- المراجع على الحاسب ----------
  const r = await newPage({ viewport: { width: 1280, height: 900 } });
  await login(r, 'fdrev');
  await r.goto(BASE + '#/foundation'); await r.waitForSelector('.fd-book');
  ok('reviewer: sees all lessons incl. drafts', (await r.locator('.fd-node .badge.warn').count()) === 97 && (await r.locator('.fd-node .badge.ok').count()) === 3);
  ok('reviewer: covered-lesson card opens the lesson in the earlier book', (await r.locator('.fd-link', { hasText: 'صيغ الأملاح المائية' }).locator('a.btn[href="#/foundation/chem.mole.hydrates"]').count()) === 1);
  await r.locator('ol.fd-map', { has: r.locator('.fd-link', { hasText: 'صيغ الأملاح المائية' }) }).screenshot({ path: `${OUT}/fd-linked.png` });
  await r.screenshot({ path: `${OUT}/fd-review.png`, fullPage: true });
  await r.click('[data-status="chem.mole.mole"]');
  await r.waitForSelector('.fd-node:has([data-status="chem.mole.mole"][data-to="draft"])');
  ok('reviewer: approve lesson from map', (await pool.query(`select status from public.foundation_lessons where concept_id = 'chem.mole.mole'`)).rows[0].status === 'approved');
  await r.goto(BASE + '#/foundation/chem.mole.mole'); await r.waitForSelector('.fd-run');
  ok('reviewer: preview lesson with status badge', (await r.locator('.fd-meta').innerText()).includes('معتمد'));
  await r.screenshot({ path: `${OUT}/fd-review-lesson.png`, fullPage: true });
  // مرحلة الاكتشاف: الفقرات والقوائم تُعرض منفصلة لا في سطر واحد
  await r.goto(BASE + '#/foundation/chem.hydrocarbons.alkane-naming'); await r.waitForSelector('.fd-run .fd-q');
  await answerAll(r); await r.click('#fd-next'); await r.waitForSelector('.fd-after');
  ok('discover: blocks keep paragraphs and lists', (await r.locator('main .card ul li').count()) === 3 && (await r.locator('main .card > p').count()) >= 1);
  await r.screenshot({ path: `${OUT}/fd-discover-list.png`, fullPage: false });
  // الطالب يراه الآن
  await p.reload(); await p.waitForSelector('.fd-book');
  ok('student: newly approved lesson appears', await p.locator('a[href="#/foundation/chem.mole.mole"]').count() === 1);
  // الوضع الليلي على الحاسب
  const d = await newPage({ viewport: { width: 1280, height: 900 }, colorScheme: 'dark' });
  await login(d, 'fdstu');
  await d.goto(BASE + `#/foundation/${C}`); await d.waitForSelector('.fd-run');
  await d.screenshot({ path: `${OUT}/fd-dark-desktop.png`, fullPage: true });
} catch (e) {
  results.push('FAIL exception ' + e.message);
} finally {
  await browser.close(); server.close(); await pool.end();
}
console.log(results.join('\n'));
if (errors.length) console.log('ERRORS:\n' + errors.join('\n'));
console.log(`\n${results.filter(x => x.startsWith('PASS')).length} passed, ${results.filter(x => x.startsWith('FAIL')).length + errors.length} failed`);
process.exit(results.some(x => x.startsWith('FAIL')) || errors.length ? 1 : 0);
