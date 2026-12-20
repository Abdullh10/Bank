// خريطة المقرر ومفاهيم التأسيس (scripts/concepts-lib.js)
import test from 'node:test';
import assert from 'node:assert/strict';
import { checkAll, checkBidi, uncoveredTopics, loadAll, lessonIndex, checkMapping, loadMappings, checkLesson, loadLessons, checkNoCalculator, sigDigits } from '../scripts/concepts-lib.js';

const data = loadAll();

test('ملفات المقرر والمفاهيم الحالية سليمة', () => assert.deepEqual(checkAll(data), []));
test('كل موضوعات الوحدات المبدوءة مغطاة بمفهوم أساسي', () => assert.deepEqual(uncoveredTopics(data, loadMappings()), []));
test('الربط الجزئي: موضوعات خارج meta.topics لا تُطلب', () => {
  const qs = [{ topic: 1 }, { topic: 2 }];
  assert.deepEqual(checkMapping({ meta: { unit: 9, topics: [1] }, items: [{ topic: 1, number: 1, concepts: ['chem.mole.mole'] }] }, qs, new Set(['chem.mole.mole'])), []);
  assert.equal(checkMapping({ meta: { unit: 9 }, items: [{ topic: 1, number: 1, concepts: ['chem.mole.mole'] }] }, qs, new Set(['chem.mole.mole'])).length, 1);
});
test('استبعاد سؤال من التأسيس يحتاج سببًا مكتوبًا، ولا يكتب المولّد ربطه', async () => {
  const qs = [{ topic: 1 }];
  const ok = { topic: 1, number: 1, concepts: ['chem.mole.mole'] };
  assert.deepEqual(checkMapping({ meta: { unit: 9 }, items: [{ ...ok, exclude: 'شكل مفقود' }] }, qs, new Set(['chem.mole.mole'])), []);
  assert.equal(checkMapping({ meta: { unit: 9 }, items: [{ ...ok, exclude: '' }] }, qs, new Set(['chem.mole.mole'])).length, 1);
  const fs = await import('node:fs');
  const sql = fs.readFileSync(new URL('../supabase/seed-foundation.sql', import.meta.url), 'utf8');
  // الوحدة 6، الموضوع 1، السؤال 4 مستبعد (شكل مفقود)، والسؤال 3 مربوط
  assert.match(sql, /\(5020601, 3, 'chem\.electrons\.waves', true\)/);
  assert.doesNotMatch(sql, /\(5020601, 4, /);
});
test('الكتب الأربعة كاملة بعدد دروسها في الفهارس', () => {
  const ids = [...lessonIndex(data.curriculum).keys()];
  const count = b => ids.filter(i => i.startsWith(b + ':')).length;
  assert.deepEqual([count('chem1'), count('chem2-1'), count('chem2-2'), count('chem3')], [20, 28, 24, 13]);
});

test('اتجاه النص: الأرقام والوحدات والصيغ داخل $…$ فقط', () => {
  assert.deepEqual(checkBidi('يتكون $2\\,\\text{mol}$ من $\\text{NaCl}$'), []);
  assert.deepEqual(checkBidi('الدرس 5-5 في الفصل 5'), []);
  assert.match(checkBidi('يتكون 2 mol من الناتج').join(), /وحدة/);
  assert.match(checkBidi('تفاعل H2 مع O2').join(), /صيغة/);
  assert.match(checkBidi('الخبز يكفي (10 ÷ 2)').join(), /عملية/);
  assert.match(checkBidi('النسبة 2 : 1').join(), /نسبة/);
});

test('يكتشف المراجع المكسورة والحلقات', () => {
  const bad = structuredClone(data);
  const c = bad.concepts.concepts;
  c.find(x => x.id === 'chem.mole.mole').prereqs = ['chem.stoich.yield'];
  c.push({ id: 'chem.x.y', scope: 'core', title: 'تجربة', books: ['chem9:1-1'], tahsili: ['5:77'], prereqs: ['chem.none'] });
  const errs = checkAll(bad).join('\n');
  assert.match(errs, /حلقة في المتطلبات/);
  assert.match(errs, /درس غير موجود chem9:1-1/);
  assert.match(errs, /موضوع تحصيلي غير موجود 5:77/);
  assert.match(errs, /متطلب سابق غير موجود chem.none/);
});

test('كل أسئلة الوحدات المربوطة لها مفهوم معرَّف', () => {
  const ids = new Set(data.concepts.concepts.map(c => c.id));
  const maps = loadMappings();
  assert.ok(maps.length >= 1);
  for (const m of maps) assert.deepEqual(checkMapping(m.mapping, m.questions, ids), [], m.file);
});
test('ربط الأسئلة يكتشف الناقص والمكرر والمفهوم المجهول', () => {
  const qs = [{ topic: 1 }, { topic: 1 }, { topic: 2 }];
  const errs = checkMapping({ meta: { unit: 9 }, items: [
    { topic: 1, number: 1, concepts: ['a.b'] }, { topic: 1, number: 1, concepts: ['a.b'] }, { topic: 2, number: 1, concepts: ['x.y'] },
  ] }, qs, new Set(['a.b'])).join('\n');
  assert.match(errs, /1:1 مكرر/);
  assert.match(errs, /1:2 غير مربوط/);
  assert.match(errs, /مفهوم غير موجود x.y/);
});

test('دروس التأسيس سليمة: المراحل والأسئلة واتجاه الأرقام والصيغ', () => {
  const ids = new Set(data.concepts.concepts.map(c => c.id));
  const lessons = loadLessons();
  assert.equal(lessons.length, data.concepts.concepts.filter(c => c.scope === 'core').length);
  for (const { file, lesson } of lessons) {
    assert.equal(file, `${lesson.concept}.json`);
    assert.deepEqual(checkLesson(lesson, ids), [], file);
  }
});
test('فحص الدرس يكتشف الأخطاء', () => {
  const ids = new Set(data.concepts.concepts.map(c => c.id));
  const l = structuredClone(loadLessons()[0].lesson);
  l.cards[0].body = 'يتكون 2 mol من H2 و $x';
  l.check[0].why[l.check[0].correct] = 'سبب';
  l.check[1].options[1] = l.check[1].options[0];
  l.card.links = ['chem.nope'];
  l.cards[1].body = 'السطر الأول.\\n- بند';
  const errs = checkLesson(l, ids).join('\n');
  for (const re of [/بلا نظير/, /رقم مع وحدة/, /صيغة كيميائية/, /فارغ للبديل الصحيح/, /متطابقان/, /chem.nope/, /حرفية/]) assert.match(errs, re);
});
test('التحصيلي بلا آلة حاسبة: يكتشف التقريب والأرقام الطويلة', () => {
  assert.deepEqual([sigDigits('0.050'), sigDigits('1200'), sigDigits('63.5'), sigDigits('159.6'), sigDigits('6.02')], [2, 2, 3, 4, 3]);
  assert.deepEqual(checkNoCalculator('$n = 16\\div32 = 0.50\\,\\text{mol}$ و $6.02\\times10^{23}$ و $\\text{C}_{12}\\text{H}_{22}$'), []);
  assert.equal(checkNoCalculator('$\\dfrac{32}{44}\\times100 \\approx 72.7\\%$').length, 1);
  assert.deepEqual(checkNoCalculator('$109.5^{\\circ}$ و $104.5^\\circ$'), []);
  assert.equal(checkNoCalculator('$109.5$').length, 1);
  assert.equal(checkNoCalculator('$M = 159.6\\,\\text{g/mol}$').length, 1);
});
test('التحصيلي يركز على المفاهيم: سؤال تذكر أو فهم في كل درس، ومهارات عليا واحد على الأكثر', () => {
  const ids = new Set(data.concepts.concepts.map(c => c.id));
  const l = structuredClone(loadLessons()[0].lesson);
  l.check.forEach(q => { q.level = 'تحليل'; });
  l.cards[0].title = 'خطأ\text';
  const errs = checkLesson(l, ids).join('\n');
  for (const re of [/بلا سؤال مفاهيمي/, /أكثر من سؤال مهارات عليا/, /محرف تحكم/]) assert.match(errs, re);
});

test('كل صيغة في دروس التأسيس تُعرض في KaTeX بالنسخة التي يستعملها الموقع دون خطأ', async () => {
  const { default: katex } = await import('katex');
  const { tokenize, normTex } = await import('../public/math.js');
  const bad = [];
  for (const { file: cid, lesson: les } of loadLessons()) {
    const walk = o => {
      if (typeof o === 'string') {
        for (const t of tokenize(o)) if (t.math) {
          try { katex.renderToString(normTex(t.v), { throwOnError: true, strict: 'ignore' }); } catch (e) { bad.push(`${cid}: $${t.v}$`); }
        }
      } else if (o && typeof o === 'object') Object.values(o).forEach(walk);
    };
    walk(les);
  }
  assert.deepEqual(bad, []);
});

// الفيزياء: البنية نفسها بملفات المادة 3
test('الفيزياء: المقرر والمفاهيم والربط والدروس سليمة', async () => {
  const phys = loadAll('phys');
  assert.deepEqual(checkAll(phys), []);
  const ids = [...lessonIndex(phys.curriculum).keys()];
  const count = b => ids.filter(i => i.startsWith(b + ':')).length;
  assert.deepEqual([count('phys1'), count('phys2'), count('phys3-1'), count('phys3-2')], [18, 13, 22, 19]);
  assert.equal(phys.curriculum.books.find(b => b.id === 'phys3-1').chapters.length, 9);
  const cids = new Set(phys.concepts.concepts.map(c => c.id));
  assert.ok([...cids].every(id => id.startsWith('phys.')));
  const maps = loadMappings('phys');
  assert.ok(maps.every(m => m.file.startsWith('3-')));
  for (const m of maps) assert.deepEqual(checkMapping(m.mapping, m.questions, cids), [], m.file);
  assert.deepEqual(uncoveredTopics(phys, maps), []);
  const lessons = loadLessons('phys');
  assert.equal(lessons.length, phys.concepts.concepts.filter(c => c.scope === 'core').length);
  for (const { file, lesson } of lessons) assert.deepEqual(checkLesson(lesson, cids), [], file);
  // لا تختلط المادتان: ربط الكيمياء لا يقرأ ملفات 3-*
  assert.ok(loadMappings().every(m => m.file.startsWith('2-')));
  const fs = await import('node:fs');
  const sql = fs.readFileSync(new URL('../supabase/seed-foundation.sql', import.meta.url), 'utf8');
  assert.match(sql, /\(5030101, 1, 'phys\.intro\.equations', true\)/);
});
test('وحدات الفيزياء تُفحص في دروس الفيزياء فقط (4s في الكيمياء مدار لا زمن)', () => {
  assert.deepEqual(checkBidi('المدار 4s'), []);
  assert.match(checkBidi('الزمن 4 s', undefined).join() + checkBidi('السرعة 4 N', 'kHz|N').join(), /وحدة/);
});
