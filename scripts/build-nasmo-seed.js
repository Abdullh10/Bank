// يولّد ملفات برنامج «نسمو» (المقرر 6) لـ Supabase: supabase/seed-nasmo/*.sql
// المصدر: data/nasmo/structure.json (الأجزاء والدروس) وdata/nasmo/questions/<الجزء>-<الدرس>.json (الأسئلة).
// يفحص كل سؤال أولًا (scripts/nasmo-lib.js) ولا يكتب شيئًا إن وُجد خطأ.
// الأسئلة تُرفع بحالة «مولدة» حتى تُعتمد من المنصة؛ والتنفيذ آمن للتكرار: السؤال الموجود (بالدرس والرقم) لا يُكرر ولا يُستبدل.
// ترقيم الأسئلة بترتيبها داخل الملف: أضف الجديد في آخره ولا تحذف سؤالًا رُفع ولا تعيد ترتيبه.
// التشغيل: node scripts/build-nasmo-seed.js            (التوليد)
//          node scripts/build-nasmo-seed.js --check    (الفحص فقط)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { autoCheck } from '../server/validate.js';
import { COURSE, partId, lessonId, topicId, topicCode, checkQuestion } from './nasmo-lib.js';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const src = path.join(root, 'data', 'nasmo');
const out = path.join(root, 'supabase', 'seed-nasmo');
const checkOnly = process.argv.includes('--check');
const structure = JSON.parse(fs.readFileSync(path.join(src, 'structure.json'), 'utf8'));

const lit = v => v === null || v === undefined ? 'null' : typeof v === 'number' ? String(v) : `'${String(v).replace(/'/g, "''")}'`;
const js = v => v === null || v === undefined ? 'null' : `${lit(JSON.stringify(v))}::jsonb`;

// ---------- البنية ----------
const lessons = new Map(); // "p-l" → { p, l, lesson }
const head = [];
const errors = [];
for (const p of structure.parts) {
  if (p.number < 1 || p.number > 99) throw new Error(`رقم الجزء ${p.number} خارج 1–99`);
  head.push(`insert into public.chapters (id, course_id, number, title, description) values (${partId(p.number)}, ${COURSE}, ${p.number}, ${lit(p.title)}, ${lit(p.description ?? null)})
on conflict (id) do update set title = excluded.title, description = excluded.description;`);
  for (const l of p.lessons) {
    if (l.number < 1 || l.number > 99) throw new Error(`رقم الدرس ${l.number} خارج 1–99 (${p.title})`);
    if (lessons.has(`${p.number}-${l.number}`)) errors.push(`structure.json: الدرس ${p.number}-${l.number} مكرر`);
    lessons.set(`${p.number}-${l.number}`, { p: p.number, l: l.number, lesson: l });
    head.push(`insert into public.lessons (id, chapter_id, number, title, summary) values (${lessonId(p.number, l.number)}, ${partId(p.number)}, ${l.number}, ${lit(l.title)}, ${lit(l.en ?? null)})
on conflict (id) do update set title = excluded.title, summary = excluded.summary;`);
    // موضوع واحد لكل درس (لا أهداف في نسمو)، ولا أسئلة مقالية مطلوبة
    head.push(`insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (${topicId(p.number, l.number)}, ${lessonId(p.number, l.number)}, ${lit(topicCode(p.number, l.number))}, 1, ${lit('أسئلة الدرس: ' + l.title)}, ${lit('أسئلة الدرس: ' + l.title)}, null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;`);
  }
}

// ---------- الأسئلة ----------
const blocks = [];
let total = 0;
const files = fs.existsSync(path.join(src, 'questions')) ? fs.readdirSync(path.join(src, 'questions')).filter(f => f.endsWith('.json')).sort() : [];
for (const f of files) {
  const m = f.match(/^(\d{1,2})-(\d{1,2})\.json$/);
  if (!m) { errors.push(`${f}: اسم الملف <الجزء>-<الدرس>.json (مثل 1-20.json)`); continue; }
  const unit = lessons.get(`${Number(m[1])}-${Number(m[2])}`);
  if (!unit) { errors.push(`${f}: الدرس غير موجود في structure.json`); continue; }
  const data = JSON.parse(fs.readFileSync(path.join(src, 'questions', f), 'utf8'));
  const qs = data.questions || [];
  qs.forEach((q, i) => {
    const e = checkQuestion(q, { publicDir: path.join(root, 'public') });
    if (e.length) errors.push(`${f} السؤال ${i + 1}: ${e.join('؛ ')}`);
  });
  if (!qs.length) continue;
  const obj = topicId(unit.p, unit.l);
  const rows = qs.map((q, i) => ({ n: i + 1, q, ac: autoCheck({ ...q, type: 'mcq' }, []) }));
  total += rows.length;
  blocks.push(`-- ${f} (${rows.length} سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select ${obj}, 'mcq', v.number, v.stem, v.stimulus::jsonb, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'nasmo_reference'
from (values\n${rows.map(({ n, q }) => `(${[n, lit(q.stem.trim()), js(q.stimulus ?? null), js(q.images?.length ? q.images : null), js(q.options), lit(q.thinking_level), lit(q.question_kind ?? null), lit(q.difficulty), lit(q.source_ref ?? data.meta?.source ?? null)].join(', ')})`).join(',\n')}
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
console.log(`البنية: ${structure.parts.length} أجزاء و${lessons.size} درسًا؛ الأسئلة: ${total} في ${files.length} ملف.`);
if (checkOnly) process.exit(0);

fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
const parts = [head.join('\n')];
for (const b of blocks) {
  if (Buffer.byteLength(parts[parts.length - 1]) + Buffer.byteLength(b) > 900_000) parts.push(b);
  else parts[parts.length - 1] += '\n\n' + b;
}
parts.forEach((p, i) => fs.writeFileSync(path.join(out, `${String(i + 1).padStart(2, '0')}.sql`),
  `-- برنامج «نسمو» (${i + 1}/${parts.length}) — يولَّد بـ node scripts/build-nasmo-seed.js؛ لا تعدّله يدويًا.\n-- يتطلب تنفيذ supabase/nasmo-2026-12-06.sql (أو schema.sql) أولًا. آمن للتكرار.\nbegin;\n${p}\ncommit;\n`));
console.log(`كُتب ${parts.length} ملف في supabase/seed-nasmo/`);
