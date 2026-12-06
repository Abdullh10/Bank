// برنامج «نسمو»: المعرفات الثابتة، وفحص الأسئلة ثنائية اللغة (scripts/nasmo-lib.js)، وعرض النص ثنائي اللغة (public/bidi.js)
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { partId, lessonId, topicId, topicCode, checkQuestion } from '../scripts/nasmo-lib.js';
import { stemHtml } from '../public/bidi.js';

const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const good = {
  stem: 'ما كتلة 0.25 mol من الميثان CH₄؟\n\nWhat is the mass of 0.25 mol methane (CH₄)?', options: ['4.00 g', '16.0 g', '0.0156 g', '4000 g'], correct_index: 0,
  explanation: '$m = n\\times M = 0.25\\times16 = 4.00\\ \\text{g}$ لأن الكتلة = كمية المادة × الكتلة المولية.', distractor_notes: ['', 'س1', 'س2', 'س3'], thinking_level: 'تطبيق', difficulty: 'سهل',
};

test('المعرفات لا تتقاطع مع التحصيلي ولا مع المقررات الأخرى', () => {
  assert.equal(partId(1), 601);
  assert.equal(lessonId(1, 21), 60121);
  assert.equal(topicId(1, 21), 6012101);
  assert.equal(topicCode(12, 3), 'N-P12-L03');
  assert.ok(lessonId(1, 1) > 50499 && topicId(1, 1) > 5049999);
});
test('سؤال سليم بلا أخطاء', () => assert.deepEqual(checkQuestion(good), []));
test('النص ثنائي اللغة: عربي ثم إنجليزي', () => {
  assert.match(checkQuestion({ ...good, stem: 'ما كتلة 0.25 mol من الميثان؟' }).join(), /ثنائي اللغة/);
  assert.match(checkQuestion({ ...good, stem: 'What is the mass?\n\nما الكتلة؟' }).join(), /العربية أولًا/);
  assert.match(checkQuestion({ ...good, explanation: '$m = 4.00\\ \\text{g}$' }).join(), /التفسير بالعربية/);
});
test('الرموز السفلية والوحدات', () => {
  assert.match(checkQuestion({ ...good, options: ['4.00 g H2O', 'ب', 'ج', 'د'] }).join(), /H2O/);
  assert.match(checkQuestion({ ...good, options: ['atm2', 'ب', 'ج', 'د'] }).join(), /atm2/);
  assert.deepEqual(checkQuestion({ ...good, options: ['2 atm', '4.00 g H₂O', 'ج', 'د'] }), []);
});
test('عرض النص: الفقرة الإنجليزية من اليسار لليمين، والنص بفقرة واحدة كما هو', () => {
  const h = stemHtml(good.stem, esc);
  assert.match(h, /<span class="stem-p">ما كتلة/);
  assert.match(h, /<span class="stem-p stem-en" dir="ltr" lang="en">What is/);
  assert.equal(stemHtml('سؤال <عادي>', esc), 'سؤال &lt;عادي&gt;');
  // الصيغ الرياضية لا تُحسب حروفًا عربية ولا تمنع عدّ الفقرة إنجليزية
  assert.match(stemHtml('سؤال؟\n\nFind $x$ if $\\text{ب}$', esc), /dir="ltr"/);
});
test('كل أسئلة data/nasmo سليمة', () => {
  const dir = new URL('../data/nasmo/questions/', import.meta.url);
  for (const f of fs.readdirSync(dir)) {
    const d = JSON.parse(fs.readFileSync(new URL(f, dir)));
    d.questions.forEach((q, i) => assert.deepEqual(checkQuestion(q, { publicDir: new URL('../public', import.meta.url).pathname }), [], `${f} #${i + 1}`));
  }
});
