// التحليل التربوي لأسئلة OMR: القيم المتوقعة محسوبة يدويًا
import test from 'node:test';
import assert from 'node:assert/strict';
import { analyzeExam, groupWeights, studentPct, pctText, discriminationBand, difficultyBand } from '../public/omr-analysis.js';

const near = (a, b, m) => assert.ok(a != null && Math.abs(a - b) < 1e-9, `${m || ''} ${a} ≠ ${b}`);
// matrix: صف لكل طالب؛ القيمة رقم البديل المختار (0 = الصحيح)، أو 'blank' أو 'double'
function make(matrix, { opts = 4, objective = [], mark = 1, essayMax = 0 } = {}) {
  const k = matrix[0].length;
  return { exam: { items: k, mcqMark: mark, essayMax },
    questions: Array.from({ length: k }, (_, j) => ({ id: 100 + j, stem: 's', options: Array(opts).fill('x'), correct: 0, positions: { 1: j + 1, 2: k - j }, objective: objective[j] })),
    results: matrix.map((row, i) => {
      const model = (i % 2) + 1, answers = Array(k);
      row.forEach((v, j) => { answers[(model === 1 ? j + 1 : k - j) - 1] = v === 'blank' ? 0 : v === 'double' ? -1 : 1; });
      const nC = row.filter(v => v === 0).length;
      return { id: i + 1, model, answers, score: nC * mark, nCorrect: nC, essay: null, items: row.map((v, j) => [100 + j, typeof v === 'number' ? v : null, v === 0]) };
    }) };
}
const guttman = [[0, 0, 0], [0, 0, 1], [0, 1, 1], [1, 1, 1]];
const ten = [...guttman, ...guttman, [0, 0, 0], [1, 1, 1]]; // مجاميع: 3،2،1،0 ×2 ثم 3 و0

test('KR-20 و SEM والوصف بقيم يدوية', () => {
  const a = analyzeExam(make(ten));
  // p = .7,.5,.3 ⇒ Σpq = .21+.25+.21 = .67 ؛ المجاميع متوسطها 1.5 وتباين المجتمع (6×2.25+4×.25)/10 = 1.45
  const kr = 1.5 * (1 - 0.67 / 1.45);
  near(a.test.kr20, kr); near(a.test.mean, 1.5); near(a.test.median, 1.5);
  near(a.test.sd, Math.sqrt(14.5 / 9)); near(a.test.sem, Math.sqrt(14.5 / 9) * Math.sqrt(1 - kr));
  near(a.items[0].p, 0.7); near(a.items[2].p, 0.3); near(a.test.meanP, 0.5);
});

test('الارتباط المصحّح يستبعد السؤال من المجموع', () => {
  const a = analyzeExam(make(ten));
  // السؤال 2 مع (س1+س3): من أصاب (5): البقية 2،2،2،1،1 = 8 ؛ من أخطأ (5): 1،1،0،0,0 = 2
  // التغاير: Σxy − n·x̄·ȳ = 8 − 10×.5×1 = 3 ؛ Σ(x−x̄)² = 2.5 ؛ Σy² − n·ȳ² = (3×4+4×1) − 10 = 6
  near(a.items[1].rpb, 3 / Math.sqrt(2.5 * 6));
});

test('27% مع التعادل: لا يتأثر بالترتيب وحجم المجموعة ثابت', () => {
  assert.deepEqual(groupWeights([5, 4, 4, 4, 1], 2), [1, 1 / 3, 1 / 3, 1 / 3, 0]);
  assert.deepEqual(groupWeights([5, 4, 4, 1], 2, false), [0, 0.5, 0.5, 1]);
  const m = [[0, 0, 1], [0, 1, 0], [1, 0, 0], [0, 0, 0], [1, 1, 1], [0, 1, 1], [1, 0, 1], [1, 1, 0], [0, 0, 1], [1, 1, 1]];
  const d = x => analyzeExam(make(x)).items.map(i => i.disc.toFixed(10));
  assert.deepEqual(d(m), d([...m].reverse()));
  // g=3 ؛ الأعلى: واحد بمجموع 3 (وزن 1) وأربعة بمجموع 2 يتقاسمون مقعدين (0.5). س1 صحيح عند 3 منهم ⇒ (1+1.5)/3
  near(analyzeExam(make(m)).items[0].upperP, 2.5 / 3);
});

test('عينة صغيرة: لا تمييز ولا ثبات ولا حكم', () => {
  const a = analyzeExam(make(guttman));
  assert.equal(a.test.kr20, null); assert.equal(a.test.sem, null); assert.equal(a.items[0].disc, null); assert.equal(a.items[0].rpb, null);
  assert.ok(a.items.every(x => x.verdict === 'na')); assert.match(a.warnings[0], /4 فقط/);
  assert.deepEqual(analyzeExam(make(guttman), []).items, []);
});

test('أقل من 30 طالبًا: لا يُقترح استبعاد؛ ومن 30 يُقترح', () => {
  const bad = ten.map(r => [...r, r[0] === 0 && r[1] === 0 ? 1 : 0]); // س4 معكوس التمييز
  const small = analyzeExam(make(bad)).items[3], big = analyzeExam(make([...bad, ...bad, ...bad])).items[3];
  assert.ok(small.disc < 0); assert.notEqual(small.verdict, 'revise');
  assert.ok(['revise', 'review'].includes(big.verdict)); assert.ok(big.miskey || big.verdict === 'revise');
});

test('سؤال أصابه الجميع، وتباين صفري', () => {
  const a = analyzeExam(make(ten.map(r => [...r, 0])));
  const x = a.items[3];
  assert.equal(x.p, 1); near(x.disc + 1, 1); assert.equal(x.rpb, null); assert.equal(x.verdict, 'review'); assert.equal(x.band.key, 'easy');
  const same = analyzeExam(make(Array(12).fill([0, 1, 0])));
  assert.equal(same.test.kr20, null); assert.equal(same.items[0].disc, null); assert.ok(same.warnings.some(w => /متساوية/.test(w)));
});

test('الفارغ والمزدوج يُفصلان بحسب موضع السؤال في نموذج الطالب', () => {
  const m = ten.map(r => [...r]); m[0][2] = 'blank'; m[1][2] = 'double'; m[3][0] = 'blank';
  const a = analyzeExam(make(m));
  assert.deepEqual([a.items[2].blank, a.items[2].double, a.items[2].other], [1, 1, 0]);
  assert.deepEqual([a.items[0].blank, a.items[0].double], [1, 0]);
  const x = a.items[2]; assert.equal(x.options.reduce((s, o) => s + o.count, 0) + x.blank + x.double + x.other, 10);
});

test('مفتاح يحتمل الخطأ، وبديل غير فاعل', () => {
  // س4: الأعلى أداءً يختارون البديل 2، والأدنى يصيبون «المفتاح»
  const m = [...ten, ...ten, ...ten].map(r => [...r, r[1] === 0 ? 2 : 0]);
  const x = analyzeExam(make(m)).items[3];
  assert.equal(x.miskey.index, 2); assert.equal(x.verdict, 'review'); assert.match(x.reasons[0], /مفتاح/); assert.match(x.reasons[0], /البديل ج/);
  assert.equal(x.options[3].functioning, false); assert.equal(x.options[2].functioning, true);
});

test('حدود التصنيف', () => {
  assert.deepEqual([0.4, 0.3, 0.2, 0.19, 0, -0.01, null].map(d => discriminationBand(d).key), ['high', 'good', 'marginal', 'poor', 'poor', 'neg', 'na']);
  assert.equal(discriminationBand(0.3 - 1e-12).key, 'good');
  assert.deepEqual([0.29, 0.3, 0.8, 0.81].map(p => difficultyBand(p).key), ['hard', 'mid', 'mid', 'easy']);
});

test('علامة أقل من 30%: الحد نفسه لا يُعلَّم، والمقالي يدخل متى أُدخل', () => {
  const e = { items: 10, mcqMark: 1, essayMax: 0 };
  assert.equal(studentPct({ score: 3 }, e).low, false); assert.equal(studentPct({ score: 2 }, e).low, true); assert.equal(studentPct({ score: 3 }, e).bin, 3);
  // 0.1 × 3 = 0.30000000000000004 من 1
  assert.equal(studentPct({ score: 0.1 * 3 }, { items: 10, mcqMark: 0.1, essayMax: 0 }).low, false);
  assert.equal(studentPct({ score: 0.6 + 0.3 }, { items: 5, mcqMark: 0.6, essayMax: 0 }).low, false);
  const w = { items: 10, mcqMark: 1, essayMax: 10 };
  assert.deepEqual([studentPct({ score: 4, essay: null }, w), studentPct({ score: 4, essay: 1 }, w), studentPct({ score: 4, essay: 2 }, w), studentPct({ score: 2, essay: 0 }, w)].map(x => [x.low, x.withEssay, x.max]),
    [[false, false, 10], [true, true, 20], [false, true, 20], [true, true, 20]]);
  assert.equal(pctText(29.97), '29.9%'); assert.equal(pctText(30), '30%');
});

test('التوزيع والأهداف', () => {
  const a = analyzeExam(make(ten, { objective: ['A', 'A', 'B'] }));
  assert.equal(a.bins.reduce((x, y) => x + y), 10); assert.equal(a.low, 3); assert.equal(a.bins[9], 3); assert.equal(a.bins[3], 2);
  assert.deepEqual(a.objectives.map(o => o.code), ['B', 'A']); near(a.objectives[1].mastery, 0.6); assert.ok(a.objectives[0].few);
});
