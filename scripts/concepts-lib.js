// فحص خريطة المقرر ومفاهيم التأسيس لكل مادة (data/curriculum/<المادة>.json و data/tahsili/concepts/<المادة>.json
// و data/tahsili/unit-books/<المادة>.json). لا يكتب شيئًا: يعيد قائمة أخطاء بالعربية. الاستعمال: node scripts/concepts-lib.js
// المواد: المفتاح في المعرّفات والملفات ← رقم المادة في قسم التحصيلي (data/tahsili/units.json)
import fs from 'node:fs';
import path from 'node:path';
const path_ = path;
import { fileURLToPath } from 'node:url';

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
export const SUBJECTS = { bio: 1, chem: 2, phys: 3, math: 4 };
const read = rel => JSON.parse(fs.readFileSync(path.join(ROOT, rel), 'utf8'));

// اتجاه النص: الأرقام مع الوحدات والصيغ والعمليات الحسابية تُكتب داخل $…$
// وإلا عكس المتصفح ترتيبها داخل الجملة العربية (مثل «mol 2» بدل «2 mol»).
const UNITS = 'mol|g|kg|mg|L|mL|K|kPa|atm|J|kJ|Hz|nm|M|m';
// وحدات الفيزياء تُفحص في محتوى الفيزياء وحده: «4s» في الكيمياء اسم مجال لا رقم بوحدة الثانية
const PHYS_UNITS = 'kHz|MHz|cm|mm|km|s|ms|N|W|kW|V|kV|A|mA|Pa|C|F|T|eV';
// الرياضيات: أطوال ومساحات بالسنتيمتر والمتر والكيلومتر
const MATH_UNITS = 'cm|mm|km';
const unitsFor = id => (String(id).startsWith('phys.') ? `${UNITS}|${PHYS_UNITS}` : String(id).startsWith('math.') ? `${UNITS}|${MATH_UNITS}` : UNITS);
export function checkBidi(text, units = UNITS) {
  const plain = String(text ?? '').replace(/\$\$[\s\S]*?\$\$|\$[^$]*\$/g, ' ');
  const errs = [];
  if (new RegExp(`\\d\\s*(?:${units})(?![A-Za-z])`).test(plain)) errs.push('رقم مع وحدة خارج $…$');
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
  // pending: فهرس كتاب الوحدة لم يصل بعد، فتبقى بلا دروس حتى يُضاف (ولا يُربط بها مفهوم)
  for (const [u, m] of Object.entries(unitBooks.units)) {
    if (!m.lessons.length && !String(m.pending || '').trim()) errs.push(`unit-books: الوحدة ${u} بلا دروس ولا سبب (pending)`);
  }
  if (concepts.meta.subject !== unitBooks.meta.subject) errs.push('unit-books: رقم المادة لا يطابق ملف المفاهيم');
  const prefix = Object.entries(SUBJECTS).find(([, n]) => n === concepts.meta.subject)?.[0];
  for (const c of concepts.concepts) if (prefix && !c.id.startsWith(`${prefix}.`)) errs.push(`${c.id}: معرّف المفهوم يبدأ بـ ${prefix}.`);

  const byId = new Map();
  for (const c of concepts.concepts) {
    if (byId.has(c.id)) errs.push(`مفهوم مكرر ${c.id}`);
    byId.set(c.id, c);
    if (!/^[a-z0-9]+(\.[a-z0-9-]+)+$/.test(c.id)) errs.push(`${c.id}: صيغة المعرف غير صحيحة`);
    if (!['core', 'stub'].includes(c.scope)) errs.push(`${c.id}: scope يجب أن يكون core أو stub`);
    // حدود قاعدة البيانات (foundation_concepts): العنوان 2–160 حرفًا، والملخص 600 حرف على الأكثر
    const tl = String(c.title || '').trim().length;
    if (tl < 2 || tl > 160) errs.push(`${c.id}: طول العنوان بين 2 و160 حرفًا`);
    if (String(c.summary || '').length > 600) errs.push(`${c.id}: الملخص أطول من 600 حرف`);
    if (!c.books?.length) errs.push(`${c.id}: لا يرتبط بأي درس من الكتب`);
    for (const l of c.books || []) if (!lessons.has(l)) errs.push(`${c.id}: درس غير موجود ${l}`);
    for (const t of c.tahsili || []) if (!topicOk(t)) errs.push(`${c.id}: موضوع تحصيلي غير موجود ${t}`);
    for (const f of ['title', 'summary']) for (const e of checkBidi(c[f], unitsFor(c.id))) errs.push(`${c.id} (${f}): ${e}`);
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
// الوحدة التي يُربط جزء من موضوعاتها فقط (meta.topics في ملف ربطها، لأن بقية موضوعاتها في فصل لاحق) تُفحص موضوعاتها المربوطة فقط
export function uncoveredTopics({ units, concepts }, maps = []) {
  const subj = units.subjects.find(s => s.number === concepts.meta.subject);
  const core = concepts.concepts.filter(c => c.scope === 'core');
  const covered = new Set(core.flatMap(c => c.tahsili || []));
  const started = new Set([...covered].map(r => r.split(':')[0]));
  const partial = new Map(maps.filter(m => m.mapping.meta.topics).map(m => [String(m.mapping.meta.unit), new Set(m.mapping.meta.topics)]));
  return subj.units.filter(u => started.has(String(u.number)))
    .flatMap(u => u.topics.filter(t => !partial.has(String(u.number)) || partial.get(String(u.number)).has(t.number)).map(t => `${u.number}:${t.number}`))
    .filter(r => !covered.has(r));
}

// ربط أسئلة وحدة بالمفاهيم: كل سؤال في ملف الوحدة له سطر واحد، ومفاهيمه معرَّفة
export function checkMapping(mapping, questions, conceptIds) {
  // meta.topics (اختياري): ربط جزئي لموضوعات محددة من الوحدة، وبقية موضوعاتها تُربط مع فصلها لاحقًا
  const errs = [], seen = new Set(), count = {}, scope = mapping.meta.topics ? new Set(mapping.meta.topics) : null;
  for (const q of questions) { const t = q.topic ?? 1; count[t] = (count[t] || 0) + 1; if (!scope || scope.has(t)) seen.add(`${t}:${count[t]}`); }
  const mapped = new Set();
  for (const x of mapping.items) {
    const k = `${x.topic}:${x.number}`;
    if (!seen.has(k)) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k} غير موجود`);
    if (mapped.has(k)) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k} مكرر`);
    mapped.add(k);
    if (!x.concepts?.length) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k} بلا مفهوم`);
    for (const c of x.concepts || []) if (!conceptIds.has(c)) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k} يشير إلى مفهوم غير موجود ${c}`);
    for (const e of checkBidi(x.review)) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k} (review): ${e}`);
    // exclude: سبب قرار استبعاد السؤال من التأسيس (خطأ في المفتاح أو غموض أو شكل مفقود). يبقى السؤال في البنك كما هو، ولا يُربط في القاعدة.
    if ('exclude' in x && (typeof x.exclude !== 'string' || !x.exclude.trim())) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k}: exclude نص يذكر سبب الاستبعاد`);
    for (const e of checkBidi(x.exclude)) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k} (exclude): ${e}`);
  }
  for (const k of seen) if (!mapped.has(k)) errs.push(`ربط الوحدة ${mapping.meta.unit}: السؤال ${k} غير مربوط بمفهوم`);
  return errs;
}

// درس التأسيس: بنية المراحل السبع، وأسئلته، واتجاه الأرقام والصيغ في كل نص
const LEVELS = ['تذكر', 'فهم', 'تطبيق', 'تحليل', 'تقويم', 'إبداع'];
const unbalanced = s => ((String(s ?? '').replace(/\\\$/g, '').match(/\$/g) || []).length % 2) === 1;
function checkQ(q, where, errs) {
  if (!q || typeof q !== 'object') { errs.push(`${where}: السؤال مفقود`); return; }
  if (!/^[a-z0-9-]{1,40}$/.test(q.id || '')) errs.push(`${where}: معرّف السؤال غير صالح`);
  if (!LEVELS.includes(q.level)) errs.push(`${where}: مستوى التفكير غير صالح`);
  if (!String(q.stem || '').trim()) errs.push(`${where}: نص السؤال مطلوب`);
  if (!Array.isArray(q.options) || q.options.length !== 4 || q.options.some(o => !String(o).trim())) errs.push(`${where}: أربعة بدائل غير فارغة`);
  else if (new Set(q.options).size !== 4) errs.push(`${where}: بديلان متطابقان`);
  if (!Number.isInteger(q.correct) || q.correct < 0 || q.correct > 3) errs.push(`${where}: correct بين 0 و3`);
  if (!String(q.explanation || '').trim()) errs.push(`${where}: التفسير مطلوب`);
  if (!Array.isArray(q.why) || q.why.length !== 4 || q.why.some((w, i) => (i === q.correct) !== !String(w).trim()))
    errs.push(`${where}: سبب خطأ لكل بديل خاطئ، وفارغ للبديل الصحيح`);
}
// قواعد التحصيلي (قرار مالك المشروع 2026-12-12): الاختبار بلا آلة حاسبة، ويركز على المفاهيم (تذكر وفهم)، وأسئلة المهارات العليا قليلة.
export const BASIC_LEVELS = new Set(['تذكر', 'فهم']);
export const HIGHER_LEVELS = new Set(['تحليل', 'تقويم', 'تركيب', 'ابتكار', 'إبداع']);
// عدد الأرقام المعنوية لرقم مكتوب («0.050» = 2، «1200» = 2، «63.5» = 3)
export const sigDigits = n => {
  const d = n.replace('.', '').replace(/^0+/, '');
  return (n.includes('.') ? d : d.replace(/0+$/, '')).length;
};
// الأرقام داخل الصيغ: لا تقريب (≈ يعني قسمة لا تخرج بالذهن)، ولا رقم بأكثر من 3 أرقام معنوية
export function checkNoCalculator(s) {
  const errs = [];
  for (const m of String(s).matchAll(/\$([^$]+)\$/g)) {
    const tex = m[1];
    if (/\\approx/.test(tex)) errs.push(`تقريب يحتاج آلة حاسبة: $${tex}$`);
    // الأسس (10^{23}) والمعاملات السفلية (H_2) ليست أرقامًا تُحسب، وزوايا الروابط (109.5^{\circ}) قيم تُحفظ لا تُحسب
    const nums = tex.replace(/\d+(?:\.\d+)?\^\{?\\circ\}?/g, ' ').replace(/\^\{[^}]*\}|\^-?\d+|_\{[^}]*\}|_\d+/g, ' ').match(/\d+(?:\.\d+)?/g) || [];
    for (const n of nums) if (sigDigits(n) > 3) errs.push(`رقم يحتاج آلة حاسبة (${n}): $${tex}$`);
  }
  return errs;
}
export function checkLesson(les, conceptIds) {
  const errs = [], at = `درس ${les?.concept}`;
  if (!conceptIds.has(les?.concept)) return [`${at}: المفهوم غير معرَّف في concepts`];
  if (!Number.isInteger(les.minutes) || les.minutes < 2 || les.minutes > 12) errs.push(`${at}: المدة بين 2 و12 دقيقة`);
  checkQ(les.warm, `${at} · اكتشف ما تعرفه`, errs);
  if (les.warm && les.warm.id !== 'warm') errs.push(`${at}: معرّف سؤال البداية warm`);
  if (!Array.isArray(les.discover?.blocks) || !les.discover.blocks.length) errs.push(`${at}: «اكتشف الفكرة» بلا نص`);
  const sim = les.discover?.sim;
  if (sim && !(sim.type === 'particles' && sim.reactants?.length >= 1 && sim.reactants.every(r => r.f && r.n > 0 && r.n <= 12 && r.coef > 0) && sim.product?.f && sim.product.coef > 0))
    errs.push(`${at}: المحاكاة غير صالحة`);
  if (!Array.isArray(les.cards) || les.cards.length < 2 || les.cards.length > 6 || les.cards.some(c => !c.title || !c.body)) errs.push(`${at}: من 2 إلى 6 بطاقات بعنوان ونص`);
  if (les.example && (!les.example.question || !les.example.steps?.length || les.example.steps.some(x => !x.title || !x.body))) errs.push(`${at}: المثال المحلول ناقص`);
  if (!Array.isArray(les.check) || les.check.length < 2 || les.check.length > 4) errs.push(`${at}: من 2 إلى 4 أسئلة في «اختبر فهمك»`);
  (les.check || []).forEach((q, i) => checkQ(q, `${at} · اختبر فهمك ${i + 1}`, errs));
  const levels = (les.check || []).map(q => q.level);
  if (!levels.some(l => BASIC_LEVELS.has(l))) errs.push(`${at}: «اختبر فهمك» بلا سؤال مفاهيمي (تذكر أو فهم)`);
  if (levels.filter(l => HIGHER_LEVELS.has(l)).length > 1) errs.push(`${at}: أكثر من سؤال مهارات عليا في «اختبر فهمك»`);
  const ids = [les.warm?.id, ...(les.check || []).map(q => q.id)];
  if (new Set(ids).size !== ids.length) errs.push(`${at}: معرّفات الأسئلة مكررة`);
  if (!Number.isInteger(les.tahsili?.count) || les.tahsili.count < 1 || les.tahsili.count > 5) errs.push(`${at}: عدد أسئلة التجميعات من 1 إلى 5`);
  for (const f of ['idea', 'method', 'when', 'mistake']) if (!String(les.card?.[f] || '').trim()) errs.push(`${at}: بطاقة الإتقان ينقصها ${f}`);
  for (const l of les.card?.links || []) if (!conceptIds.has(l)) errs.push(`${at}: رابط لمفهوم غير موجود ${l}`);
  // الرسوم: images = [{src, alt}] في السؤال والمثال والبطاقة و«اكتشف الفكرة». ملف SVG موجود في public/qimg/fd/<المادة>/ ووصف بديل
  const figs = (v, path) => {
    if (Array.isArray(v)) return v.forEach((x, i) => figs(x, [...path, i]));
    if (!v || typeof v !== 'object') return;
    for (const [k, x] of Object.entries(v)) {
      if (k !== 'images') { figs(x, [...path, k]); continue; }
      if (!Array.isArray(x) || !x.length || x.length > 2) { errs.push(`${at} (${path.join('.')}): images من 1 إلى 2`); continue; }
      for (const im of x) {
        const sub = String(les.concept).split('.')[0];
        if (!new RegExp(`^qimg/fd/${sub}/[a-z0-9._-]+\\.svg$`).test(im?.src || '')) errs.push(`${at} (${path.join('.')}): مسار الرسم qimg/fd/${sub}/<اسم>.svg`);
        else if (!fs.existsSync(path_.join(ROOT, 'public', im.src))) errs.push(`${at} (${path.join('.')}): الرسم غير موجود ${im.src}`);
        if (String(im?.alt || '').trim().length < 8) errs.push(`${at} (${path.join('.')}): الرسم بلا وصف بديل`);
      }
    }
  };
  figs(les, []);
  // كل نص يراه الطالب: $ متوازنة، والأرقام مع الوحدات والصيغ والعمليات داخل $…$
  const walk = (v, path) => {
    if (typeof v === 'string') {
      if (['concept', 'id', 'f', 'type', 'level', 'src', 'alt'].includes(path.at(-1)) || path.includes('links')) return;
      if (unbalanced(v)) errs.push(`${at} (${path.join('.')}): علامة $ بلا نظير`);
      for (const e of checkBidi(v, unitsFor(les.concept))) errs.push(`${at} (${path.join('.')}): ${e}`);
      for (const e of checkNoCalculator(v)) errs.push(`${at} (${path.join('.')}): ${e}`);
      if (/\\n(?![a-zA-Z])/.test(v.replace(/\$[^$]*\$/g, ''))) errs.push(`${at} (${path.join('.')}): «\\n» حرفية بدل سطر جديد`);
      // القائمة فقرة كل أسطرها تبدأ بـ «- »، وإلا ظهرت الشرطات نصًا (public/foundation.js: rich)
      if (v.split(/\n{2,}/).some(par => { const ls = par.split('\n'); return ls.some(l => l.startsWith('- ')) && !ls.every(l => l.startsWith('- ')); }))
        errs.push(`${at} (${path.join('.')}): فقرة تخلط أسطر قائمة «- » بأسطر عادية؛ افصل بينها بسطر فارغ`);
      if (/[\u0000-\u0009\u000b-\u001f]/.test(v)) errs.push(`${at} (${path.join('.')}): محرف تحكم في النص (مثل \\t بدل \\text)`);
    } else if (Array.isArray(v)) v.forEach((x, i) => walk(x, [...path, i]));
    else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) walk(x, [...path, k]);
  };
  walk(les, []);
  return errs;
}
export function loadLessons(subject = 'chem') {
  if (!(subject in SUBJECTS)) throw new Error(`مادة غير معروفة ${subject}`);
  const dir = path.join(ROOT, 'data/tahsili/foundation', subject);
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir).filter(f => f.endsWith('.json')).sort().map(f => ({ file: f, lesson: read(`data/tahsili/foundation/${subject}/${f}`) }));
}

export function loadMappings(subject = 'chem') {
  const dir = path.join(ROOT, 'data/tahsili/question-concepts');
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir).filter(f => new RegExp(`^${SUBJECTS[subject]}-\\d+\\.json$`).test(f)).sort().map(f => ({
    file: f, mapping: read(`data/tahsili/question-concepts/${f}`), questions: read(`data/tahsili/questions/${f}`).questions,
  }));
}

export const loadAll = (subject = 'chem') => {
  if (!(subject in SUBJECTS)) throw new Error(`مادة غير معروفة ${subject}`);
  return {
    curriculum: read(`data/curriculum/${subject}.json`),
    units: read('data/tahsili/units.json'),
    unitBooks: read(`data/tahsili/unit-books/${subject}.json`),
    concepts: read(`data/tahsili/concepts/${subject}.json`),
  };
};

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  let bad = 0;
  for (const subject of Object.keys(SUBJECTS)) {
    if (!fs.existsSync(path.join(ROOT, `data/tahsili/concepts/${subject}.json`))) continue;
    const data = loadAll(subject);
    const ids = new Set(data.concepts.concepts.map(c => c.id));
    const maps = loadMappings(subject);
    const errs = [...checkAll(data), ...uncoveredTopics(data, maps).map(r => `الموضوع ${r} بلا مفهوم أساسي`),
      ...maps.flatMap(m => checkMapping(m.mapping, m.questions, ids))];
    const lessons = loadLessons(subject);
    for (const { file, lesson } of lessons) {
      if (file !== `${lesson.concept}.json`) errs.push(`${file}: اسم الملف يجب أن يكون معرّف المفهوم`);
      errs.push(...checkLesson(lesson, ids));
    }
    console.log(`— ${subject} — دروس التأسيس: ${lessons.length}`);
    for (const m of maps) console.log(`ربط ${m.file}: ${m.mapping.items.length} سؤالًا، ${m.mapping.items.filter(x => x.review).length} للمراجعة، ${m.mapping.items.filter(x => x.exclude).length} مستبعدًا`);
    const n = data.concepts.concepts;
    console.log(`الدروس: ${lessonIndex(data.curriculum).size} · المفاهيم: ${n.length} (أساسية ${n.filter(c => c.scope === 'core').length})`);
    if (errs.length) { console.error(errs.map(e => '✗ ' + e).join('\n')); bad++; }
  }
  if (bad) process.exit(1);
  console.log('✓ لا أخطاء');
}
