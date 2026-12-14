// يولّد ملفات قسم «أولمبياد الكيمياء» (المقرر 7) لـ Supabase: supabase/seed-olympiad/*.sql
// المصدر: data/olympiad/structure.json (المجالات والموضوعات) وdata/olympiad/questions/<المجال>-<الموضوع>.json (الأسئلة).
// يفحص كل سؤال أولًا (scripts/olympiad-lib.js) ولا يكتب شيئًا إن وُجد خطأ.
// الأسئلة تُرفع بحالة «مولدة» حتى تُعتمد من المنصة؛ والتنفيذ آمن للتكرار: السؤال الموجود (بالموضوع والرقم) لا يُكرر ولا يُستبدل.
// ترقيم الأسئلة بترتيبها داخل الملف: أضف الجديد في آخره ولا تحذف سؤالًا رُفع ولا تعيد ترتيبه.
// التشغيل: node scripts/build-olympiad-seed.js            (التوليد)
//          node scripts/build-olympiad-seed.js --check    (الفحص فقط)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { autoCheck } from '../server/validate.js';
import { COURSE, fieldId, topicLessonId, objectiveId, objectiveCode, checkQuestion } from './olympiad-lib.js';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const src = path.join(root, 'data', 'olympiad');
const out = path.join(root, 'supabase', 'seed-olympiad');
const checkOnly = process.argv.includes('--check');
const structure = JSON.parse(fs.readFileSync(path.join(src, 'structure.json'), 'utf8'));

const lit = v => v === null || v === undefined ? 'null' : typeof v === 'number' ? String(v) : `'${String(v).replace(/'/g, "''")}'`;
const js = v => v === null || v === undefined ? 'null' : `${lit(JSON.stringify(v))}::jsonb`;

// ---------- البنية ----------
const topics = new Map(); // "f-t" → { f, t, topic }
const head = [];
const errors = [];
for (const f of structure.fields) {
  if (f.number < 1 || f.number > 99) throw new Error(`رقم المجال ${f.number} خارج 1–99`);
  head.push(`insert into public.chapters (id, course_id, number, title, description) values (${fieldId(f.number)}, ${COURSE}, ${f.number}, ${lit(f.title)}, ${lit(f.description ?? null)})
on conflict (id) do update set title = excluded.title, description = excluded.description;`);
  for (const t of f.topics) {
    if (t.number < 1 || t.number > 99) throw new Error(`رقم الموضوع ${t.number} خارج 1–99 (${f.title})`);
    if (topics.has(`${f.number}-${t.number}`)) errors.push(`structure.json: الموضوع ${f.number}-${t.number} مكرر`);
    topics.set(`${f.number}-${t.number}`, { f: f.number, t: t.number, topic: t });
    head.push(`insert into public.lessons (id, chapter_id, number, title, summary) values (${topicLessonId(f.number, t.number)}, ${fieldId(f.number)}, ${t.number}, ${lit(t.title)}, ${lit(t.en ?? null)})
on conflict (id) do update set title = excluded.title, summary = excluded.summary;`);
    // هدف واحد لكل موضوع (لا أهداف تعليمية في الأولمبياد)، ولا أسئلة مقالية مطلوبة
    head.push(`insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (${objectiveId(f.number, t.number)}, ${topicLessonId(f.number, t.number)}, ${lit(objectiveCode(f.number, t.number))}, 1, ${lit('أسئلة الموضوع: ' + t.title)}, ${lit('أسئلة الموضوع: ' + t.title)}, null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;`);
  }
}

// ---------- الأسئلة ----------
const blocks = [];
let total = 0;
const qdir = path.join(src, 'questions');
const files = fs.existsSync(qdir) ? fs.readdirSync(qdir).filter(f => f.endsWith('.json')).sort((a, b) => a.localeCompare(b, 'en', { numeric: true })) : [];
for (const f of files) {
  const m = f.match(/^(\d{1,2})-(\d{1,2})\.json$/);
  if (!m) { errors.push(`${f}: اسم الملف <المجال>-<الموضوع>.json (مثل 3-1.json)`); continue; }
  const unit = topics.get(`${Number(m[1])}-${Number(m[2])}`);
  if (!unit) { errors.push(`${f}: الموضوع غير موجود في structure.json`); continue; }
  const data = JSON.parse(fs.readFileSync(path.join(qdir, f), 'utf8'));
  const qs = data.questions || [];
  qs.forEach((q, i) => {
    const e = checkQuestion(q, { publicDir: path.join(root, 'public') });
    if (e.length) errors.push(`${f} السؤال ${i + 1}: ${e.join('؛ ')}`);
  });
  if (!qs.length) continue;
  const obj = objectiveId(unit.f, unit.t);
  const rows = qs.map((q, i) => ({ n: i + 1, q, ac: autoCheck({ ...q, type: 'mcq' }, []) }));
  total += rows.length;
  blocks.push(`-- ${f} (${rows.length} سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select ${obj}, 'mcq', v.number, v.stem, v.stimulus::jsonb, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'icho_translated'
from (values\n${rows.map(({ n, q }) => `(${[n, lit(q.stem.trim()), js(q.stimulus ?? null), js(q.images?.length ? q.images : null), js(q.options), lit(q.thinking_level), lit(q.question_kind ?? null), lit(q.difficulty), lit(q.source_ref)].join(', ')})`).join(',\n')}
) as v(number, stem, stimulus, images, options, tl, qk, diff, src)
where not exists (select 1 from public.questions x where x.objective_id = ${obj} and x.type = 'mcq' and x.number = v.number);
insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, auto_check)
select x.id, v.ci, v.ex, v.dn::jsonb, v.ac::jsonb
from (values\n${rows.map(({ n, q, ac }) => `(${[n, q.correct_index, lit(q.explanation), js(q.distractor_notes), js(ac)].join(', ')})`).join(',\n')}
) as v(number, ci, ex, dn, ac)
join public.questions x on x.objective_id = ${obj} and x.type = 'mcq' and x.number = v.number
on conflict (question_id) do nothing;`);
}

if (errors.length) {
  console.error(`أخطاء في ${errors.length} موضع؛ لم يُكتب شيء:\n` + errors.map(e => '  - ' + e).join('\n'));
  process.exit(1);
}
console.log(`البنية: ${structure.fields.length} مجالات و${topics.size} موضوعًا؛ الأسئلة: ${total} في ${files.length} ملف.`);
if (checkOnly) process.exit(0);

fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
const parts = [head.join('\n')];
for (const b of blocks) {
  if (Buffer.byteLength(parts[parts.length - 1]) + Buffer.byteLength(b) > 900_000) parts.push(b);
  else parts[parts.length - 1] += '\n\n' + b;
}
parts.forEach((p, i) => fs.writeFileSync(path.join(out, `${String(i + 1).padStart(2, '0')}.sql`),
  `-- قسم «أولمبياد الكيمياء» (${i + 1}/${parts.length}) — يولَّد بـ node scripts/build-olympiad-seed.js؛ لا تعدّله يدويًا.\n-- يتطلب تنفيذ supabase/olympiad-2026-12-14.sql (أو schema.sql) أولًا. آمن للتكرار.\nbegin;\n${p}\ncommit;\n`));
console.log(`كُتب ${parts.length} ملف في supabase/seed-olympiad/`);
