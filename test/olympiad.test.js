// قسم «أولمبياد الكيمياء»: المعرفات الثابتة، وفحص الأسئلة المترجمة (scripts/olympiad-lib.js)، وسلامة محتوى data/olympiad
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { fieldId, topicLessonId, objectiveId, objectiveCode, checkQuestion } from '../scripts/olympiad-lib.js';
import { isProgram } from '../public/courses.js';

const good = {
  stem: 'ما كتلة 0.25 mol من الميثان $\\text{CH}_4$؟', options: ['4.00 g', '16.0 g', '0.0156 g', '64.0 g'], correct_index: 0,
  explanation: 'الكتلة = كمية المادة × الكتلة المولية: $0.25\\times16 = 4.00\\ \\text{g}$.', distractor_notes: ['', 'س1', 'س2', 'س3'],
  thinking_level: 'تطبيق', difficulty: 'سهل', source_ref: 'الأولمبياد الدولي للكيمياء 35 (أثينا 2003) · القسم A · السؤال 1',
};

test('المعرفات لا تتقاطع مع المقررات الأخرى ولا مع التحصيلي', () => {
  assert.equal(fieldId(1), 701);
  assert.equal(topicLessonId(3, 2), 70302);
  assert.equal(objectiveId(3, 2), 7030201);
  assert.equal(objectiveCode(12, 3), 'O-F12-T03');
  assert.ok(topicLessonId(1, 1) > 50499 && objectiveId(1, 1) > 5049999);
});
test('برنامج مشترك: الأولمبياد والتحصيلي لا المقرر الدراسي', () => {
  assert.ok(isProgram({ kind: 'olympiad' }) && isProgram({ kind: 'tahsili' }) && !isProgram({ kind: 'course' }));
});
test('سؤال سليم بلا أخطاء', () => assert.deepEqual(checkQuestion(good), []));
test('العربية والمصدر', () => {
  assert.match(checkQuestion({ ...good, stem: 'What is the mass of 0.25 mol methane?' }).join(), /نص السؤال بالعربية/);
  assert.match(checkQuestion({ ...good, explanation: '$m = 4.00\\ \\text{g}$' }).join(), /التفسير بالعربية/);
  assert.match(checkQuestion({ ...good, source_ref: 'IChO 2003' }).join(), /المصدر/);
});
test('الصيغ والوحدات وأربعة بدائل', () => {
  assert.match(checkQuestion({ ...good, options: ['4.00 g H2O', 'ب', 'ج', 'د'] }).join(), /H2O/);
  assert.match(checkQuestion({ ...good, options: ['atm2', 'ب', 'ج', 'د'] }).join(), /atm2/);
  assert.match(checkQuestion({ ...good, options: ['أ', 'ب', 'ج'] }).join(), /أربعة بدائل/);
  assert.deepEqual(checkQuestion({ ...good, options: ['2 atm', '4.00 g H₂O', 'ج', 'د'] }), []);
});
test('كل أسئلة data/olympiad سليمة وموضوعاتها موجودة', () => {
  const st = JSON.parse(fs.readFileSync(new URL('../data/olympiad/structure.json', import.meta.url)));
  const keys = new Set(st.fields.flatMap(f => f.topics.map(t => `${f.number}-${t.number}`)));
  const dir = new URL('../data/olympiad/questions/', import.meta.url);
  for (const f of fs.readdirSync(dir)) {
    assert.ok(keys.has(f.replace('.json', '')), `${f}: موضوع غير موجود`);
    const d = JSON.parse(fs.readFileSync(new URL(f, dir)));
    d.questions.forEach((q, i) => assert.deepEqual(checkQuestion(q, { publicDir: new URL('../public', import.meta.url).pathname }), [], `${f} #${i + 1}`));
  }
});
