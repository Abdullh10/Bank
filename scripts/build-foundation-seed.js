// يولّد ملف «التأسيس» لـ Supabase: supabase/seed-foundation.sql
// المصدر لكل مادة (chem، phys): data/tahsili/concepts/<المادة>.json (المفاهيم والمتطلبات)،
//         data/tahsili/question-concepts/<رقم المادة>-*.json (ربط الأسئلة)، data/tahsili/foundation/<المادة>/*.json (الدروس).
// يفحص كل شيء أولًا (scripts/concepts-lib.js) ولا يكتب شيئًا إن وُجد خطأ.
// آمن للتكرار. الدرس الجديد يُرفع «مسودة»، والدرس الموجود يُحدَّث محتواه مع زيادة رقم نسخته إن تغيّر، وتبقى حالة اعتماده كما هي.
// يتطلب تنفيذ supabase/foundation-2026-12-12.sql وملفات supabase/seed-tahsili/ أولًا (الأسئلة يجب أن تكون موجودة).
// التشغيل: node scripts/build-foundation-seed.js            (التوليد)
//          node scripts/build-foundation-seed.js --check    (الفحص فقط)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { checkAll, uncoveredTopics, checkMapping, checkLesson, loadAll, loadMappings, loadLessons, SUBJECTS } from './concepts-lib.js';
import { topicId } from './tahsili-lib.js';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const lit = v => v === null || v === undefined ? 'null' : typeof v === 'number' ? String(v) : `'${String(v).replace(/'/g, "''")}'`;
const arr = a => `array[${a.map(lit).join(', ')}]::text[]`;
const js = v => `${lit(JSON.stringify(v))}::jsonb`;

const subjects = Object.keys(SUBJECTS).filter(k => fs.existsSync(path.join(root, `data/tahsili/concepts/${k}.json`)));
const all = subjects.map(k => {
  const data = loadAll(k);
  return { k, data, ids: new Set(data.concepts.concepts.map(c => c.id)), maps: loadMappings(k), lessons: loadLessons(k) };
});
const errs = all.flatMap(({ data, ids, maps, lessons }) => [...checkAll(data), ...uncoveredTopics(data, maps).map(r => `الموضوع ${r} بلا مفهوم أساسي`),
  ...maps.flatMap(m => checkMapping(m.mapping, m.questions, ids)), ...lessons.flatMap(l => checkLesson(l.lesson, ids))]);
if (errs.length) { console.error(`أخطاء (${errs.length})؛ لم يُكتب شيء:\n` + errs.map(e => '  - ' + e).join('\n')); process.exit(1); }
for (const { k, ids, maps, lessons } of all) console.log(`${k}: المفاهيم ${ids.size}، والأسئلة المربوطة ${maps.reduce((n, m) => n + m.mapping.items.filter(x => !x.exclude).length, 0)} (المستبعدة ${maps.reduce((n, m) => n + m.mapping.items.filter(x => x.exclude).length, 0)})، والدروس ${lessons.length}.`);
if (process.argv.includes('--check')) process.exit(0);

const sql = [];
for (const { k, data, maps, lessons } of all) {
const subj = data.concepts.meta.subject;
sql.push(`\n-- ===== ${k} (المادة ${subj}) =====`);
sql.push('-- المفاهيم');
data.concepts.concepts.forEach((c, i) => sql.push(`insert into public.foundation_concepts (id, subject, title, summary, scope, books, tahsili, sort)
values (${lit(c.id)}, ${subj}, ${lit(c.title)}, ${lit(c.summary ?? null)}, ${lit(c.scope)}, ${arr(c.books)}, ${arr(c.tahsili || [])}, ${i + 1})
on conflict (id) do update set subject = excluded.subject, title = excluded.title, summary = excluded.summary, scope = excluded.scope,
  books = excluded.books, tahsili = excluded.tahsili, sort = excluded.sort, updated_at = now();`));

sql.push('\n-- المتطلبات السابقة: تُستبدل بالكامل لمفاهيم هذه المادة');
sql.push(`delete from public.foundation_prereqs where concept_id in (select id from public.foundation_concepts where subject = ${subj});`);
const pre = data.concepts.concepts.flatMap(c => (c.prereqs || []).map(p => `(${lit(c.id)}, ${lit(p)})`));
if (pre.length) sql.push(`insert into public.foundation_prereqs (concept_id, prereq_id) values\n${pre.join(',\n')};`);

sql.push('\n-- ربط الأسئلة بالمفاهيم: السؤال يُعرَّف بموضوعه ورقمه داخل الموضوع. يُستبدل الربط لأسئلة كل وحدة مربوطة.');
for (const { mapping } of maps) {
  const [s, u] = [mapping.meta.subject, mapping.meta.unit];
  const objs = [...new Set(mapping.items.map(x => topicId(s, u, x.topic)))];
  sql.push(`delete from public.question_concepts qc using public.questions q where q.id = qc.question_id and q.objective_id in (${objs.join(', ')});`);
  const rows = mapping.items.filter(x => !x.exclude).flatMap(x => x.concepts.map((c, i) => `(${topicId(s, u, x.topic)}, ${x.number}, ${lit(c)}, ${i === 0})`));
  sql.push(`insert into public.question_concepts (question_id, concept_id, is_primary)
select q.id, v.concept, v.prim from (values\n${rows.join(',\n')}
) as v(obj, num, concept, prim)
join public.questions q on q.objective_id = v.obj and q.type = 'mcq' and q.number = v.num
on conflict (question_id, concept_id) do update set is_primary = excluded.is_primary;`);
}

sql.push('\n-- الدروس: الجديد مسودة، والموجود يُحدَّث محتواه وتزيد نسخته إن تغيّر، وتبقى حالة اعتماده');
for (const { lesson } of lessons) {
  const { concept, ...content } = lesson;
  sql.push(`insert into public.foundation_lessons (concept_id, content) values (${lit(concept)}, ${js(content)})
on conflict (concept_id) do update set content = excluded.content, updated_at = now(),
  version = public.foundation_lessons.version + case when public.foundation_lessons.content = excluded.content then 0 else 1 end
where public.foundation_lessons.content is distinct from excluded.content;`);
}

}

const out = path.join(root, 'supabase', 'seed-foundation.sql');
fs.writeFileSync(out, `-- «التأسيس» في قسم التحصيلي — يولَّد بـ node scripts/build-foundation-seed.js؛ لا تعدّله يدويًا.
-- يتطلب تنفيذ supabase/foundation-2026-12-12.sql وملفات supabase/seed-tahsili/ أولًا. آمن للتكرار.
begin;
${sql.join('\n')}
commit;
`);
console.log(`كُتب ${path.relative(root, out)} (${Math.round(fs.statSync(out).size / 1024)} KB)`);
