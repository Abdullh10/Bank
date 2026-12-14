// قسم «أولمبياد الكيمياء» (مسائل الأولمبياد الدولي للكيمياء IChO مترجمة): المعرفات الثابتة وفحص الأسئلة
// (يستعمله scripts/build-olympiad-seed.js والاختبارات).
// البنية: المجال (فصل) ← الموضوع (درس) ← هدف واحد «أسئلة الموضوع». الأسئلة اختيار من متعدد بأربعة بدائل، بالعربية،
// وكل سؤال يذكر مصدره في الأولمبياد (source_ref).
import { checkQuestion as baseCheck } from './tahsili-lib.js';

export const COURSE = 7;
export const fieldId = f => COURSE * 100 + f;                                // 701…
export const topicLessonId = (f, t) => COURSE * 10000 + f * 100 + t;         // 70101…
export const objectiveId = (f, t) => COURSE * 1000000 + f * 10000 + t * 100 + 1; // 7010101…
export const objectiveCode = (f, t) => `O-F${String(f).padStart(2, '0')}-T${String(t).padStart(2, '0')}`;

const AR = /[؀-ۿ]/;
// النص خارج الصيغ الرياضية ($…$)
const plain = s => String(s ?? '').replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g, ' ');

export function checkQuestion(q, opts = {}) {
  const e = baseCheck({ ...q, topic: 1 }, { ...opts, topics: [1] });
  if (!AR.test(plain(q.stem))) e.push('نص السؤال بالعربية');
  if (!AR.test(plain(q.explanation))) e.push('التفسير بالعربية');
  if (!/^الأولمبياد الدولي للكيمياء \d{1,2} \(.+ \d{4}\)/.test(String(q.source_ref ?? ''))) e.push('المصدر: «الأولمبياد الدولي للكيمياء <الرقم> (<المدينة> <السنة>) · …»');
  const all = [q.stem, q.explanation, ...(q.options || []), ...(q.distractor_notes || [])];
  // الصيغ الكيميائية بأرقام عادية خارج $…$ («H2O» بدل $\text{H}_2\text{O}$ أو H₂O)، والرقم قبل الوحدة («2 atm» لا «atm2»)
  const outside = all.map(plain).join(' ');
  const bad = outside.match(/\b(?:[A-Z][a-z]?\d+(?:[A-Z][a-z]?\d*)*)\b/g)?.filter(m => /\d/.test(m) && /[A-Z]/.test(m));
  if (bad?.length) e.push(`صيغة كيميائية برقم عادي خارج $…$: ${[...new Set(bad)].join('، ')}`);
  const unit = outside.match(/\b(?:atm|mol|mmol|g|mg|kg|cm|dm|m|mL|L|kPa|Pa|J|kJ|K|s|nm|Hz)\d+\b/g);
  if (unit?.length) e.push(`الرقم قبل الوحدة: ${[...new Set(unit)].join('، ')}`);
  // داخل $…$ تبدأ % تعليقًا في LaTeX فتختفي بقية الصيغة
  const math = all.join(' ').match(/\$[^$\n]+?\$/g) || [];
  if (math.some(m => /(?<!\\)%/.test(m))) e.push('علامة % داخل $…$ تُكتب \\%');
  return e;
}
