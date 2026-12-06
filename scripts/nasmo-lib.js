// برنامج «نسمو» (التدريب على المسابقات الدولية): المعرفات الثابتة وفحص الأسئلة (يستعمله scripts/build-nasmo-seed.js والاختبارات).
// البنية: الجزء (فصل) ← الدرس ← موضوع واحد «أسئلة الدرس» (لا أهداف). الأسئلة اختيار من متعدد بأربعة بدائل،
// ونص السؤال ثنائي اللغة: فقرة عربية ثم سطر فارغ ثم فقرة إنجليزية؛ والتفسير بالعربية.
import { checkQuestion as baseCheck } from './tahsili-lib.js';

export const COURSE = 6;
export const partId = p => COURSE * 100 + p;                               // 601…
export const lessonId = (p, l) => COURSE * 10000 + p * 100 + l;            // 60101…
export const topicId = (p, l) => COURSE * 1000000 + p * 10000 + l * 100 + 1; // 6010101…
export const topicCode = (p, l) => `N-P${String(p).padStart(2, '0')}-L${String(l).padStart(2, '0')}`;

const AR = /[؀-ۿ]/;
const LATIN = /[A-Za-z]/;
// الفقرات خارج الصيغ الرياضية ($…$)
const plain = s => String(s ?? '').replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g, ' ');
export const paragraphs = s => String(s ?? '').split(/\n\s*\n/).map(x => x.trim()).filter(Boolean);

export function checkQuestion(q, opts = {}) {
  const e = baseCheck({ ...q, topic: 1 }, { ...opts, topics: [1] });
  const ps = paragraphs(q.stem);
  const ar = ps.filter(p => AR.test(plain(p))), en = ps.filter(p => !AR.test(plain(p)) && LATIN.test(plain(p)));
  if (!ar.length || !en.length) e.push('نص السؤال ثنائي اللغة: فقرة عربية ثم سطر فارغ ثم فقرة إنجليزية');
  else if (ps.indexOf(ar[0]) > ps.indexOf(en[0])) e.push('الفقرة العربية أولًا ثم الإنجليزية');
  if (!AR.test(plain(q.explanation))) e.push('التفسير بالعربية');
  // أخطاء شائعة في كتابة الوحدات والصيغ: «atm2» بدل «2 atm»، و«H2» بدل «H₂»
  const outside = [q.stem, q.explanation, ...(q.options || []), ...(q.distractor_notes || [])].map(plain).join(' ');
  const bad = outside.match(/\b(?:[A-Z][a-z]?\d+(?:[A-Z][a-z]?\d*)*)\b/g)?.filter(m => /\d/.test(m) && /[A-Z]/.test(m));
  if (bad?.length) e.push(`صيغة كيميائية برقم عادي خارج $…$: ${[...new Set(bad)].join('، ')} (اكتبها بالأرقام السفلية مثل H₂SO₄)`);
  const unit = outside.match(/\b(?:atm|mol|mmol|kmol|g|mg|kg|cm|dm|m|mL|L|kPa|Pa|J|kJ|K|s)\d+\b/g);
  if (unit?.length) e.push(`الرقم قبل الوحدة: ${[...new Set(unit)].join('، ')} (اكتب «2 atm» لا «atm2»، والأسس ³ ²)`);
  // داخل $…$ تبدأ % تعليقًا في LaTeX فتختفي بقية الصيغة: تُكتب \%
  const math = [q.stem, q.explanation, ...(q.options || []), ...(q.distractor_notes || [])].join(' ').match(/\$[^$\n]+?\$/g) || [];
  if (math.some(m => /(?<!\\)%/.test(m))) e.push('علامة % داخل $…$ تُكتب \\% (وإلا عُدّت تعليقًا في LaTeX)');
  return e;
}
