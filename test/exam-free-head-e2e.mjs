// الترويسة الحرة في منشئ الاختبارات: المعاينة، والشعار المرفوع، والخانات، والحفظ، والطباعة، وWord، ونسخة التصحيح الآلي.
// بنك مصطنع وخادم ملفات مؤقت، دون قاعدة بيانات. التشغيل: DOCX_JS=<docx/build/index.umd.js> node test/exam-free-head-e2e.mjs [مجلد الصور]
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
await pageExam({ api: async p => (p === '/chapters' ? [{ number: 1, title: 'ف' }] : { questions: ${JSON.stringify(bank)} }), esc: s => String(s ?? '').replace(/[&<>"]/g, c => '&#' + c.charCodeAt(0) + ';'), fail: e => { window.failed = e.message; }, toast: m => { window.toasted = m; }, saveOmr: async x => { const m = await import('/public/exam.js'); window.snap = JSON.stringify(m.paperSnapshot(x)); }, $app: document.getElementById('app'), course: null });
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
  p.setDefaultTimeout(8000);
  p.on('pageerror', e => errs.push(e.message));
  await p.route(/^https:/, r => (/docx@/.test(r.request().url()) && process.env.DOCX_JS ? r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(process.env.DOCX_JS) }) : r.abort()));
  await p.goto(`http://localhost:${server.address().port}/`); await p.waitForFunction(() => window.ready);
  return p;
}

const OUT = process.argv[2];
const shot = async (l, n) => { if (OUT) await l.screenshot({ path: path.join(OUT, n + '.png') }); };
// شعار مصطنع عريض (900×450) لفحص التصغير وحفظ النسبة
const LOGO = Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="450"><rect width="450" height="450" fill="#7c3aed"/><rect x="450" width="450" height="450" fill="#2563eb"/></svg>');
const p = await open(1200), head = p.locator('.set-student .paper').first().locator('.paper-free'), prev = p.locator('#hd-prev');
ok('الافتراضي: الترويسة الرسمية كما كانت', await prev.locator('.paper-head').count() === 1 && !(await p.locator('#hd-free').isVisible()));
await p.fill('#x-mcq', '12'); await p.fill('#x-essay', '0'); await p.click('#x-build'); await p.waitForSelector('.set-student .paper-head');
ok('الورقة الرسمية: جدول الطالب والدرجة', await p.locator('.set-student .paper-info').count() === 1 && await p.locator('.set-student .paper-meta').count() === 1);
await p.check('[name="hd-style"][value="free"]');
ok('الحرة: الأسطر من بيانات المدرسة', /إدارة التعليم العام/.test(await p.inputValue('#hf-lines')));
await p.fill('#hf-lines', 'الهيئة الملكية بالجبيل\nإدارة التعليم العام\nمدرسة / ثانوية العلا <b>');
await p.selectOption('[data-hsel="duration"]', 'ساعتان'); await p.click('#h-today');
ok('المعاينة فورية', /ثانوية العلا <b>/.test(await prev.innerText()) && /ساعتان/.test(await prev.innerText()) && !(await prev.locator('b').count()));
await p.selectOption('#hf-logo', 'own');
await p.setInputFiles('#hf-file', { name: 'x.pdf', mimeType: 'application/pdf', buffer: Buffer.from('x') }); await p.waitForFunction(() => window.failed);
ok('ملف غير صورة يُرفض برسالة', /ملف صورة/.test(await p.evaluate(() => window.failed)));
await p.setInputFiles('#hf-file', { name: 'logo.svg', mimeType: 'image/svg+xml', buffer: LOGO }); await p.waitForSelector('#hd-prev .pf-logo img[src^="data:image/png"]');
const dim = await prev.locator('.pf-logo img').evaluate(async i => { await i.decode(); const r = i.getBoundingClientRect(); return [i.naturalWidth, i.naturalHeight, r.width / r.height]; });
ok('الشعار المرفوع مصغّر بنسبته', dim[0] === 600 && dim[1] === 300 && Math.abs(dim[2] - 2) < 0.05, dim.join());
await p.fill('#h-teacher', 'معلم'); await p.click('#hd-apply');
ok('تُطبَّق على الاختبار الحالي دون إعادة اختيار الأسئلة', await head.count() === 1 && await p.locator('.set-student .pq').count() === 12);
const geo = await head.evaluate(h => { const x = s => { const r = h.querySelector(s).getBoundingClientRect(); return (r.left + r.right) / 2; }; return [x('.pf-text'), x('.pf-logo'), x('.pf-table')]; });
ok('الترتيب: الأسطر يمينًا ثم الشعار ثم الجدول', geo[0] > geo[1] && geo[1] > geo[2]);
ok('الجدول: الاسم في صف، ثم الصف والمادة، ثم التاريخ والزمن', (await head.locator('tr').evaluateAll(a => a.map(r => [...r.querySelectorAll('th')].map(t => t.textContent).join()).join('|'))) === 'اسم الطالب|الصف,المادة|التاريخ,الزمن');
ok('العنوان آخر الأسطر، وبلا جدول درجات ولا رمز نموذج', (await head.locator('.pf-text > div').last().innerText()).includes('اختبار') && !(await p.locator('.set-student .paper-meta, .set-student .pf-model').count()));
await shot(p.locator('.hd-card'), 'free-form'); await shot(p.locator('.set-student .paper').first(), 'free-paper');
await p.click('[data-xprint="student"]'); await p.waitForFunction(() => window.printed);
await p.emulateMedia({ media: 'print' });
const pr = await p.evaluate(() => { const g = [...document.querySelectorAll('.papers-paged .set-student .ppage')], h = g[0].querySelector('.paper-free'); return { heads: document.querySelectorAll('.papers-paged .set-student .paper-free').length, over: Math.max(...g.map(x => x.scrollHeight - x.clientHeight)), wide: h.scrollWidth - h.clientWidth }; });
await p.emulateMedia({ media: null });
await p.evaluate(() => dispatchEvent(new Event('afterprint'))); // يزيل نسخة الطباعة كما يفعل المتصفح
ok('الطباعة: الترويسة مرة واحدة بلا فيض', pr.heads === 1 && pr.over <= 0 && pr.wide <= 0, JSON.stringify(pr));
if (process.env.DOCX_JS) for (const k of ['student', 'all']) {
  const [d] = await Promise.all([p.waitForEvent('download'), p.click(`[data-xword="${k}"]`)]);
  const f = path.join(OUT || '/tmp', `free-${k}.docx`); await d.saveAs(f);
  const xml = execSync(`unzip -p "${f}" word/document.xml`).toString(), media = execSync(`unzip -l "${f}"`).toString();
  ok(`Word (${k}): الأسطر والجدول والشعار`, xml.includes('ثانوية العلا') && xml.includes('اسم الطالب') && /media\//.test(media) && (k === 'student' || xml.includes('مفتاح الإجابة')));
}
// نسخة التصحيح الآلي تعيد رسم الترويسة نفسها، وبيانات معبوث بها لا تُدرج في الصفحة
await p.click('#x-omr'); await p.waitForFunction(() => window.snap);
const re = await p.evaluate(async () => { const m = await import('/public/exam-head.js'), h = JSON.parse(window.snap).header, e = s => String(s ?? '').replace(/</g, '&lt;');
  const bad = m.freeHead({ ...h, free: { ...h.free, font: '"><img>', logoData: { src: 'data:image/png;base64,AA"onerror="x', w: 1, h: 1 }, lines: '<img src=x>' } }, e);
  return { same: m.freeHead(h, e).includes('data:image/png'), bad: /onerror|<img(?! src="assets)/.test(bad), size: window.snap.length }; });
ok('نسخة التصحيح الآلي فيها الشعار، والقيم المعبوث بها تُنقّى', re.same && !re.bad && re.size < 1e6, JSON.stringify(re));
// خيارات أخرى
await p.selectOption('#hf-logoPos', 'right'); await p.selectOption('#hf-frame', 'box'); await p.selectOption('#hf-titleAt', 'below'); await p.selectOption('#hf-color', 'navy');
await p.check('#hf-marks'); await p.check('[data-hfield="score"]'); await p.locator('.hd-custom summary').click(); await p.fill('[data-hcl="0"]', 'الفترة'); await p.fill('[data-hcv="0"]', 'الأولى');
await p.selectOption('#x-models', '2'); await p.click('#x-build'); await p.waitForFunction(() => document.querySelectorAll('.set-student .paper').length === 2);
ok('الشعار يمينًا، والعنوان أسفل، وخانة إضافية، والدرجة', await head.evaluate(h => h.querySelector('.pf-row').firstElementChild.className === 'pf-logo') && await head.locator('.pf-title').count() === 1 && /الفترة[\s\S]*الأولى/.test(await head.innerText()) && /من 12/.test(await head.innerText()) && await p.locator('.set-student .paper-meta').count() === 2);
await shot(head, 'free-alt');
await p.uncheck('#hf-marks'); await p.click('#hd-apply');
ok('نموذجان بلا جدول درجات: رمز النموذج يبقى', (await p.locator('.set-student .pf-model').allInnerTexts()).join().includes('(ب)'));
await p.$$eval('[data-hfield]:checked', a => a.forEach(e => e.click()));
await p.fill('[data-hcl="0"]', ''); await p.selectOption('#hf-logoPos', 'center');
const mid = await prev.evaluate(b => { const a = b.querySelector('.pf-row').getBoundingClientRect(), l = b.querySelector('.pf-logo').getBoundingClientRect(); return Math.abs((a.left + a.right - l.left - l.right) / 2); });
ok('بلا جدول: الشعار في وسط الورقة', mid < 2 && !(await prev.locator('table').count()), String(mid));
await p.click('#x-build'); await p.reload(); await p.waitForFunction(() => window.ready);
ok('تُحفظ بعد إعادة التحميل', await p.isChecked('[name="hd-style"][value="free"]') && await prev.locator('img[src^="data:"]').count() === 1 && (await p.inputValue('#hf-lines')).includes('ثانوية العلا'));
await p.check('[name="hd-style"][value="official"]'); await p.click('#x-build'); await p.waitForSelector('.set-student .paper-head');
ok('العودة إلى الرسمية', await p.locator('.set-student .paper-free').count() === 0 && await p.locator('[data-hsel="org"]').isVisible());
const ph = await open(390); await ph.check('[name="hd-style"][value="free"]'); await ph.click('#x-build'); await ph.waitForSelector('.set-student .paper-free');
ok('الجوال: لا تمرير أفقي للصفحة', await ph.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)); await shot(ph.locator('.hd-prev-wrap'), 'free-phone');
ok('لا أخطاء في الصفحة', !errs.length, errs.join(' | '));
await b.close(); server.close(); console.log(`\n${pass}/${pass + failN} passed`); process.exit(failN ? 1 : 0);
