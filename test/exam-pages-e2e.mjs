// عدد صفحات ورقة الاختبار: لا صفحة فارغة ولا صفحة فيها «انتهت الأسئلة» وحدها، وأقل عدد صفحات في التنسيق التلقائي.
// بنك مصطنع وخادم ملفات مؤقت، دون قاعدة بيانات. التشغيل: node test/exam-pages-e2e.mjs
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright');
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
let pass = 0, failN = 0;
const ok = (n, v, x = '') => { v ? pass++ : failN++; console.log(`${v ? 'PASS' : 'FAIL'} ${n}${x ? ' — ' + x : ''}`); };
const OPTS = [['موجب', 'سالب', 'متعادل'],
  ['قدرة ذرة العنصر على جذب الإلكترونات', 'الطاقة اللازمة لنزع إلكترون من الذرة', 'نصف المسافة بين نواتي ذرتين متماثلتين'],
  ['مجموع كتل المواد المتفاعلة يساوي دائمًا مجموع كتل المواد الناتجة في التفاعل الكيميائي المتزن داخل النظام المغلق مهما تغيرت الظروف', 'لا تتغير', 'تزداد'],
  ['صفر', 'واحد', 'اثنان', 'ثلاثة']];
const base = { chapter: { number: 1, title: 'ف' }, lesson: { number: 1, title: 'د' }, status: 'approved', excluded: false, thinkingLevel: 'فهم', difficulty: 'سهل', images: null, marks: [] };
const bank = [...Array.from({ length: 60 }, (_, i) => ({ ...base, id: i + 1, type: 'mcq', stem: `ما المقصود بالمفهوم رقم ${i + 1} في هذا الدرس؟`, options: OPTS[i % 4], correctIndex: 0, explanation: 'لأن التعريف ينص عليه.', objectiveCode: 'O' + i,
    stimulus: i % 9 === 8 ? { headers: ['العنصر', 'القيمة'], rows: [['أ', '1'], ['ب', '2']] } : null })),
  ...Array.from({ length: 10 }, (_, i) => ({ ...base, id: 100 + i, type: 'essay', stem: `علّل الظاهرة رقم ${i + 1}.`, options: [], modelAnswer: 'إجابة', objectiveCode: 'E' + i }))];
const HTML = `<!doctype html><html lang="ar" dir="rtl"><head><base href="/public/"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><link rel="stylesheet" href="styles.css"></head><body><main id="app"></main>
<script type="module">import { pageExam } from '/public/exam.js';
window.print = () => { window.printed = true; };
await pageExam({ api: async p => (p === '/chapters' ? [{ number: 1, title: 'ف' }] : { questions: ${JSON.stringify(bank)} }), esc: s => String(s ?? ''), fail: e => { throw e; }, toast() {}, $app: document.getElementById('app'), course: null });
window.ready = true;</script></body></html>`;
const MIME = { '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png' };
const server = http.createServer((q, r) => {
  const u = new URL(q.url, 'http://x').pathname, f = path.join(root, u);
  if (u === '/') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end(HTML); }
  if (!f.startsWith(root + '/public/') || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
});
await new Promise(r => server.listen(0, r));
const b = await chromium.launch(), errs = [];
async function open(width) {
  const p = await b.newPage({ viewport: { width, height: 900 } });
  p.on('pageerror', e => errs.push(e.message));
  await p.route(/^https:/, r => r.abort());
  await p.goto(`http://localhost:${server.address().port}/`); await p.waitForFunction(() => window.ready);
  return p;
}
async function run(p, mcq, essay, density = 'auto') {
  await p.fill('#x-mcq', String(mcq)); await p.fill('#x-essay', String(essay)); await p.fill('#x-seed', '7'); await p.selectOption('#x-density', density);
  await p.click('#x-build'); await p.waitForFunction(() => document.getElementById('x-status').textContent.includes('الطباعة:'));
  await p.evaluate(() => { window.printed = false; }); await p.click('[data-xprint="student"]'); await p.waitForFunction(() => window.printed);
  const r = await p.evaluate(() => {
    const pages = [...document.querySelectorAll('.papers-paged .set-student .ppage')];
    return { n: pages.length, q: pages.map(x => x.querySelectorAll('.pq').length), level: document.querySelector('.set-student .paper').className };
  });
  await p.emulateMedia({ media: 'print' });
  r.over = await p.evaluate(() => Math.max(...[...document.querySelectorAll('.papers-paged .set-student .ppage')].map(x => x.scrollHeight - x.clientHeight)));
  // البديل لا ينكسر على سطرين إلا إن كان وحده في سطره
  r.broken = await p.evaluate(() => [...document.querySelectorAll('.papers-paged .set-student .pq-opts:not(.stack) > span')].filter(s => { const g = document.createRange(); g.selectNodeContents(s); return new Set([...g.getClientRects()].map(c => Math.round(c.bottom / 8))).size > 1; }).length);
  await p.emulateMedia({ media: null });
  // بعده يُطلق المتصفح afterprint فتُزال نسخة الطباعة
  const pdf = (await p.pdf({ preferCSSPageSize: true })).toString('latin1');
  r.pdf = (pdf.match(/\/Type\s*\/Page\b(?!s)/g) || []).length;
  return r;
}
const p = await open(1200), ph = await open(390);
for (const [m, e, max] of [[5, 0, 1], [10, 0, 2], [20, 0, 2], [15, 2, 2], [30, 0, 3], [20, 4, 3]]) {
  const r = await run(p, m, e), s = await run(ph, m, e);
  ok(`${m}+${e}: ${max} صفحات فأقل، ولا صفحة بلا أسئلة`, r.n <= max && r.q.every(x => x > 0) && r.q.reduce((x, y) => x + y) === m + e, JSON.stringify(r));
  ok(`${m}+${e}: صفحات PDF مطابقة، ولا فيض ولا بديل مكسور`, r.pdf === r.n && r.over <= 0 && !r.broken);
  ok(`${m}+${e}: الجوال يعطي عدد الصفحات نفسه`, s.n === r.n, s.q.join());
}
for (const n of [3, 4, 5, 6, 7, 8]) { const r = await run(p, n, 0, 'normal'); ok(`عادي ${n}: «انتهت الأسئلة» لا تنفرد بصفحة`, r.q.every(x => x > 0), r.q.join()); }
ok('لا أخطاء في الصفحة', !errs.length, errs.join(' | '));
await b.close(); server.close(); console.log(`\n${pass}/${pass + failN} passed`); process.exit(failN ? 1 : 0);
