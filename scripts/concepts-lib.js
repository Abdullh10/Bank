// فحص خريطة المقرر ومفاهيم التأسيس (data/curriculum و data/tahsili/concepts و data/tahsili/unit-books.json)
// لا يكتب شيئًا: يعيد قائمة أخطاء بالعربية. الاستعمال: node scripts/concepts-lib.js
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = rel => JSON.parse(fs.readFileSync(path.join(ROOT, rel), 'utf8'));

// اتجاه النص: الأرقام مع الوحدات والصيغ والعمليات الحسابية تُكتب داخل $…$
// وإلا عكس المتصفح ترتيبها داخل الجملة العربية (مثل «mol 2» بدل «2 mol»).
const UNITS = 'mol|g|kg|mg|L|mL|K|kPa|atm|J|kJ|Hz|nm|M|m';
export function checkBidi(text) {
  const plain = String(text ?? '').replace(/\$\$[\s\S]*?\$\$|\$[^$]*\$/g, ' ');
  const errs = [];
  if (new RegExp(`\\d\\s*(?:${UNITS})(?![A-Za-z])`).test(plain)) errs.push('رقم مع وحدة خارج $…$');
  if (/[A-Z][a-z]?\d|\d[A-Z]/.test(plain)) errs.push('صيغة كيميائية خارج $…$');
  if (/\d\s*[÷×=+−:^]\s*\d/.test(plain)) errs.push('عملية حسابية أو نسبة خارج $…$');
  return errs;
}

export function lessonIndex(curriculum) {
  const ids = new Map();
  for (const b of curriculum.books) for (const ch of b.chapters) for (const l of ch.lessons) {
    if (!l.id.startsWith(`${b.id}:${ch.number}-`)) throw new Error(`معرف الدرس ${l.id} لا يطابق كتابه وفصله`);
    ids.set(l.id, l);
  }
  return ids;
}

export function checkAll({ curriculum, units, unitBooks, concepts }) {
  const errs = [];
  let lessons;
  try { lessons = lessonIndex(curriculum); } catch (e) { return [e.message]; }
  const subj = units.subjects.find(s => s.number === concepts.meta.subject);
  const topicOk = ref => {
    const [u, t] = ref.split(':').map(Number);
    return subj?.units.some(x => x.number === u && x.topics.some(y => y.number === t));
  };

  for (const [u, m] of Object.entries(unitBooks.units)) {
    if (!subj.units.some(x => x.number === +u)) errs.push(`unit-books: الوحدة ${u} غير موجودة في units.json`);
    for (const l of m.lessons) if (!lessons.has(l)) errs.push(`unit-books: الوحدة ${u} تشير إلى درس غير موجود ${l}`);
  }
  for (const x of subj.units) if (x.number !== 99 && !unitBooks.units[x.number]) errs.push(`unit-books: الوحدة ${x.number} بلا ربط بالكتب`);

  const byId = new Map();
  for (const c of concepts.concepts) {
    if (byId.has(c.id)) errs.push(`مفهوم مكرر ${c.id}`);
    byId.set(c.id, c);
    if (!/^[a-z0-9]+(\.[a-z0-9-]+)+$/.test(c.id)) errs.push(`${c.id}: صيغة المعرف غير صحيحة`);
    if (!['core', 'stub'].includes(c.scope)) errs.push(`${c.id}: scope يجب أن يكون core أو stub`);
    if (!c.books?.length) errs.push(`${c.id}: لا يرتبط بأي درس من الكتب`);
    for (const l of c.books || []) if (!lessons.has(l)) errs.push(`${c.id}: درس غير موجود ${l}`);
    for (const t of c.tahsili || []) if (!topicOk(t)) errs.push(`${c.id}: موضوع تحصيلي غير موجود ${t}`);
    for (const f of ['title', 'summary']) for (const e of checkBidi(c[f])) errs.push(`${c.id} (${f}): ${e}`);
  }
  for (const c of concepts.concepts) for (const p of c.prereqs || []) {
    if (!byId.has(p)) errs.push(`${c.id}: متطلب سابق غير موجود ${p}`);
    if (p === c.id) errs.push(`${c.id}: متطلب لنفسه`);
  }
  // لا حلقات في المتطلبات السابقة
  const state = new Map();
  const visit = (id, trail) => {
    if (state.get(id) === 2) return;
    if (state.get(id) === 1) { errs.push(`حلقة في المتطلبات: ${[...trail, id].join(' ← ')}`); return; }
    state.set(id, 1);
    for (const p of byId.get(id)?.prereqs || []) visit(p, [...trail, id]);
    state.set(id, 2);
  };
  for (const id of byId.keys()) visit(id, []);
  return errs;
}

// الموضوعات التي لا يغطيها أي مفهوم أساسي، في الوحدات التي بدأ تفصيلها
export function uncoveredTopics({ units, concepts }) {
  const subj = units.subjects.find(s => s.number === concepts.meta.subject);
  const core = concepts.concepts.filter(c => c.scope === 'core');
  const covered = new Set(core.flatMap(c => c.tahsili || []));
  const started = new Set([...covered].map(r => r.split(':')[0]));
  return subj.units.filter(u => started.has(String(u.number)))
    .flatMap(u => u.topics.map(t => `${u.number}:${t.number}`)).filter(r => !covered.has(r));
}

export const loadAll = () => ({
  curriculum: read('data/curriculum/chem.json'),
  units: read('data/tahsili/units.json'),
  unitBooks: read('data/tahsili/unit-books.json'),
  concepts: read('data/tahsili/concepts/chem.json'),
});

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const data = loadAll();
  const errs = [...checkAll(data), ...uncoveredTopics(data).map(r => `الموضوع ${r} بلا مفهوم أساسي`)];
  const n = data.concepts.concepts;
  console.log(`الدروس: ${lessonIndex(data.curriculum).size} · المفاهيم: ${n.length} (أساسية ${n.filter(c => c.scope === 'core').length})`);
  if (errs.length) { console.error(errs.map(e => '✗ ' + e).join('\n')); process.exit(1); }
  console.log('✓ لا أخطاء');
}
