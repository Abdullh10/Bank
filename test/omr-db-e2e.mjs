// اختبار طبقة قاعدة بيانات التصحيح الآلي (OMR) على PostgreSQL محلية عليها مخطط auth مبسّط ثم schema.sql وملفات البيانات.
// التشغيل: PGURL=postgres://postgres@localhost:54329/sbtest PG_MODULE=<مجلد فيه حزمة pg> node test/omr-db-e2e.mjs
// كل الاستدعاءات بدور authenticated كما في Supabase، فتُختبر الصلاحيات والقيود فعليًا. ينظّف بياناته التجريبية في البداية.
import { isDeepStrictEqual } from 'node:util';
import { createRequire } from 'node:module';
const pg = createRequire(process.env.PG_MODULE + '/')('pg');
const pool = new pg.Pool({ connectionString: process.env.PGURL });
const res = [];
const ok = (n, v, extra = '') => res.push(`${v ? 'PASS' : 'FAIL'} ${n}${extra ? ' — ' + extra : ''}`);

async function call(uid, fn, args) {
  const c = await pool.connect();
  try {
    await c.query('begin');
    await c.query('set local role authenticated');
    await c.query(`select set_config('request.jwt.claim.sub', $1, true)`, [uid]);
    const names = Object.keys(args);
    const meta = await c.query(`select unnest(proargnames) n, unnest(proargtypes::regtype[]::text[]) t from pg_proc where proname = $1 and pronamespace = 'public'::regnamespace`, [fn]);
    const sql = `select to_jsonb(public.${fn}(${names.map((n, i) => `${n} => $${i + 1}::${meta.rows.find(r => r.n === n)?.t || 'text'}`).join(', ')})) r`;
    const r = await c.query(sql, names.map(n => (args[n] !== null && typeof args[n] === 'object' && !Array.isArray(args[n]) ? JSON.stringify(args[n]) : args[n])));
    await c.query('commit');
    return r.rows[0].r;
  } catch (e) { await c.query('rollback'); throw e; } finally { c.release(); }
}
const fails = async (fn, re) => { try { await fn(); return false; } catch (e) { return re ? re.test(e.message) : true; } };
const q1 = (sql, p) => pool.query(sql, p).then(r => r.rows);

// ---------- البيانات التجريبية ----------
const T = 'aaaaaaaa-0000-0000-0000-000000000001', T2 = 'aaaaaaaa-0000-0000-0000-000000000002', OWNER = 'aaaaaaaa-0000-0000-0000-000000000009';
const S = [1, 2, 3, 4].map(i => `bbbbbbbb-0000-0000-0000-00000000000${i}`);
await q1(`delete from public.omr_exams where created_by in ($1, $2, $3)`, [T, T2, OWNER]);
await q1(`delete from auth.users where id = any($1) or split_part(email, '@', 1) in ('st90001','st90002','st90003','st90004','st90009')`, [[T, T2, OWNER, ...S]]);
await q1(`insert into auth.users (id, email) values ($1,'omr-t1@chem21.local'),($2,'st90009@chem21.local'),($3,'omr-own@chem21.local'),
  ($4,'st90001@chem21.local'),($5,'st90002@chem21.local'),($6,'st90003@chem21.local'),($7,'st90004@chem21.local')`, [T, T2, OWNER, ...S]);
await q1(`update public.profiles set role='viewer', display_name='معلم أ' where user_id = $1`, [T]);
await q1(`update public.profiles set role='viewer', display_name='معلم ب' where user_id = $1`, [T2]);
await q1(`update public.profiles set role='admin', display_name='المالك' where user_id = $1`, [OWNER]);
await q1(`update public.profiles set role='student', managed=true, section='1', display_name='طالب ' || right(user_id::text, 1) where user_id = any($1)`, [S]);
await q1(`insert into public.course_enrollments (user_id, course_id) select unnest($1::uuid[]), 1`, [S]);
await q1(`insert into public.teacher_courses (teacher_id, course_id) values ($1, 1), ($2, 1)`, [T, T2]);
await q1(`insert into public.teacher_students (teacher_id, student_id) select $1, unnest($2::uuid[])`, [T, S.slice(0, 3)]); // S4 ليس من طلاب المعلم
await q1(`insert into public.teacher_students (teacher_id, student_id) values ($1, $2)`, [T2, S[3]]);

// خمسة أسئلة اختيار من المقرر 1: سؤال تجريبي بأربعة بدائل (يُنشأ هنا) ثم أربعة بثلاثة بدائل من البيانات
await q1(`delete from questions where stem = 'سؤال OMR تجريبي بأربعة بدائل'`);
const [fx] = await q1(`insert into questions (objective_id, type, number, stem, options, status)
  select o.id, 'mcq', 999, 'سؤال OMR تجريبي بأربعة بدائل', '["أ","ب","ج","د"]', 'approved' from objectives o join lessons l on l.id = o.lesson_id
  join chapters ch on ch.id = l.chapter_id where ch.course_id = 1 order by o.id limit 1 returning id`);
await q1(`insert into question_answers (question_id, correct_index) values ($1, 2)`, [fx.id]);
const qs = [{ id: Number(fx.id), n: 4, c: 2 }, ...(await q1(`select q.id::int, jsonb_array_length(q.options) n, a.correct_index c from questions q join question_answers a on a.question_id = q.id
   join objectives o on o.id = q.objective_id join lessons l on l.id = o.lesson_id join chapters ch on ch.id = l.chapter_id
   where ch.course_id = 1 and q.type = 'mcq' and not q.excluded and a.correct_index is not null and jsonb_array_length(q.options) = 3 order by q.id limit 4`))];
ok('fixture: 5 questions', qs.length === 5, qs.map(q => `${q.id}/${q.n}`).join(' '));
const rev = n => [...Array(n).keys()].reverse();
// النموذج أ: بالترتيب والبدائل كما هي؛ النموذج ب: الأسئلة معكوسة والبدائل معكوسة
const models = [
  { label: 'أ', items: qs.map(q => ({ q: q.id, order: [...Array(q.n).keys()] })) },
  { label: 'ب', items: [...qs].reverse().map(q => ({ q: q.id, order: rev(q.n) })) },
];
const keyA = qs.map(q => q.c + 1);
const keyB = [...qs].reverse().map(q => q.n - q.c); // الموضع المطبوع (من 1) للبديل الصحيح بعد العكس

// ---------- الحفظ والتحقق ----------
ok('student cannot save exam', await fails(() => call(S[0], 'omr_save_exam', { p: { title: 'x', models }, p_course: 1 })));
ok('bad permutation rejected', await fails(() => call(T, 'omr_save_exam', { p: { title: 'اختبار', models: [{ items: [{ q: qs[0].id, order: [0, 0, 1, 2] }] }] }, p_course: 1 }), /ترتيب بدائل/));
ok('models must share questions', await fails(() => call(T, 'omr_save_exam', { p: { title: 'اختبار', models: [models[0], { label: 'ب', items: models[1].items.slice(1).concat(models[1].items[1]) }] }, p_course: 1 })));
const other = (await q1(`select q.id from questions q join objectives o on o.id=q.objective_id join lessons l on l.id=o.lesson_id join chapters c on c.id=l.chapter_id where c.course_id <> 1 and q.type='mcq' limit 1`))[0];
if (other) ok('question from another course rejected', await fails(() => call(T, 'omr_save_exam', { p: { title: 'اختبار', models: [{ items: [{ q: other.id }] }] }, p_course: 1 })));
const paper = { v: 1, total: 20, header: { school: 'مدرسة تجريبية' }, models: [{ name: 'أ', mcq: [], essay: [] }] };
const examId = await call(T, 'omr_save_exam', { p: { title: 'اختبار OMR تجريبي', mcqMark: 2, essayMax: 10, models, seed: 42, paper }, p_course: 1 });
ok('exam saved', Number(examId) > 0, 'id ' + examId);
ok('question paper saved with exam and returned to owner', isDeepStrictEqual(await call(T, 'omr_get_paper', { p_exam: examId }), paper));
ok('admin can read the paper', (await call(OWNER, 'omr_get_paper', { p_exam: examId }))?.header?.school === 'مدرسة تجريبية');
ok('other teacher cannot read the paper', await fails(() => call(T2, 'omr_get_paper', { p_exam: examId }), /لمعلم آخر/));
ok('student cannot read the paper', await fails(() => call(S[0], 'omr_get_paper', { p_exam: examId })));
ok('paper table closed to direct access', await fails(async () => { const c = await pool.connect(); try { await c.query('begin'); await c.query('set local role authenticated'); await c.query('select * from public.omr_exam_papers'); } finally { await c.query('rollback'); c.release(); } }, /permission denied/));
const snap = await q1(`select model_index, position, correct_position from omr_model_items where exam_id = $1 order by 1, 2`, [examId]);
ok('frozen key model A', JSON.stringify(snap.filter(r => r.model_index === 1).map(r => r.correct_position)) === JSON.stringify(keyA));
ok('frozen key model B', JSON.stringify(snap.filter(r => r.model_index === 2).map(r => r.correct_position)) === JSON.stringify(keyB));
ok('other teacher cannot open exam', await fails(() => call(T2, 'omr_get_exam', { p_id: examId }), /لمعلم آخر/));
ok('owner can open exam', (await call(OWNER, 'omr_get_exam', { p_id: examId })).id === Number(examId));
const ex = await call(T, 'omr_get_exam', { p_id: examId });
ok('roster = teacher students only', ex.roster.length === 3 && !ex.roster.some(r => r.id === S[3]), ex.roster.length);
ok('list exams', (await call(T, 'omr_list_exams', { p_course: 1 })).some(e => e.id === Number(examId)));
ok('T2 list excludes it', !(await call(T2, 'omr_list_exams', { p_course: 1 })).some(e => e.id === Number(examId)));

// ---------- الأوراق ----------
ok('out-of-roster student rejected', await fails(() => call(T, 'omr_issue_sheets', { p_exam: examId, p_students: [S[3]], p_model: 0 })));
let roster = await call(T, 'omr_issue_sheets', { p_exam: examId, p_students: [S[0], S[1]], p_model: 0 });
const r1 = roster.find(r => r.id === S[0]), r2 = roster.find(r => r.id === S[1]);
ok('sheets rotate models', r1.sheet.model === 1 && r2.sheet.model === 2);
ok('code = username digits', r1.code === '90001' && r1.username === 'st90001');
roster = await call(T, 'omr_issue_sheets', { p_exam: examId, p_students: [S[0]], p_model: 2 });
ok('re-issue keeps same sheet', roster.find(r => r.id === S[0]).sheet.token === r1.sheet.token);
const r3 = roster.find(r => r.id === S[2]);
ok('unified student has code without a sheet', r3.code === '90003' && !r3.sheet);
const pkg = await call(T, 'omr_package', { p_exam: examId });
ok('package has keys', pkg.models[1].items[0].correct === keyB[0] && pkg.roster.length === 3);

// ---------- المسح ----------
const uuid = () => crypto.randomUUID();
const scan = (p) => call(T, 'omr_submit_scan', { p: { exam: examId, ...p } });
const id1 = uuid();
let s = await scan({ id: id1, sheet: r1.sheet.token, modelMarked: 1, answers: keyA });
ok('personal sheet auto accepted', s.status === 'auto_accepted' && Number(s.score) === 10 && s.nCorrect === 5, JSON.stringify(s));
s = await scan({ id: id1, sheet: r1.sheet.token, answers: keyA });
ok('same scan id replayed (offline resend)', s.replayed && s.status === 'auto_accepted');
s = await scan({ id: uuid(), sheet: r1.sheet.token, answers: keyA });
ok('same sheet again = duplicate, no new grade', s.status === 'duplicate');
const conflictId = uuid();
s = await scan({ id: conflictId, sheet: r1.sheet.token, answers: keyA.map(() => 0) });
ok('different reading for graded student -> review', s.status === 'needs_review' && s.reasons.includes('already_graded'));
ok('review scan shows both grades, not linked to old grade', s.resultId == null && Number(s.existing?.score) === 10 && Number(s.newScore) === 0 && s.replaceable === true, JSON.stringify(s));
ok('scan row not linked to old result', (await q1(`select result_id from omr_scans where id = $1`, [conflictId]))[0].result_id === null);
s = await scan({ id: conflictId, sheet: r1.sheet.token, answers: keyA.map(() => 0) });
ok('replay of review scan returns comparison', s.replayed && Number(s.existing?.score) === 10 && s.replaceable === true);
const dblId = uuid(), dblAns = keyA.slice(); dblAns[0] = -1;
s = await scan({ id: dblId, sheet: r1.sheet.token, answers: dblAns });
ok('graded student + double mark: double counts wrong, direct replace offered', s.replaceable === true && Number(s.existing?.score) === 10 && Number(s.newScore) === 8, JSON.stringify(s));
ok('keep previous grade (reject)', (await call(T, 'omr_resolve_scan', { p_scan: dblId, p_action: 'reject', p: { note: 'الاحتفاظ بالدرجة السابقة' } })).status === 'rejected');
const nFinal = (await q1(`select count(*)::int n from omr_results where exam_id = $1 and status = 'final'`, [examId]))[0].n;
ok('still one final grade', nFinal === 1);

// النموذج ب: الإجابة الصحيحة في موضع مختلف
const ansB = keyB.slice(); ansB[0] = ansB[0] === 1 ? 2 : 1; // خطأ واحد
s = await scan({ id: uuid(), sheet: r2.sheet.token, modelMarked: 2, answers: ansB });
ok('model B scored with model B key', s.status === 'auto_accepted' && s.nCorrect === 4 && Number(s.score) === 8, JSON.stringify(s));
s = await scan({ id: uuid(), sheet: r2.sheet.token, modelMarked: 1, answers: keyB });
ok('model bubble != sheet model -> review', s.status === 'needs_review' && s.reasons.includes('model_mismatch'));

// الورقة الموحدة
const dbl = keyB.slice(); dbl[2] = -2;
s = await scan({ id: uuid(), code: r3.code, model: 2, answers: dbl });
ok('ambiguous mark -> review', s.status === 'needs_review' && s.reasons.includes('ambiguous') && !s.reasons.includes('double'));
const reviewId = s.id;
s = await scan({ id: uuid(), code: '0123', model: 2, answers: keyB });
ok('malformed code -> review', s.status === 'needs_review' && s.reasons.includes('bad_code'));
s = await scan({ id: uuid(), code: '90009', model: 2, answers: keyB });
ok('st username of a non-student is not accepted', s.status === 'needs_review' && s.reasons.includes('unknown_student') && !s.student);
s = await scan({ id: uuid(), code: '90077', model: 2, answers: keyB });
ok('unknown username -> review', s.status === 'needs_review' && s.reasons.includes('unknown_student'));
const s4code = '90004';
s = await scan({ id: uuid(), code: s4code, model: 1, answers: keyA });
ok('student outside teacher scope -> review, no identity', s.status === 'needs_review' && s.reasons.includes('not_in_roster') && !s.student);
s = await scan({ id: uuid(), code: r3.code, answers: keyA });
ok('unknown model -> review', s.status === 'needs_review' && s.reasons.includes('unknown_model'));
const outside = keyA.slice(); outside[4] = 4; // السؤال الخامس بثلاثة بدائل
s = await scan({ id: uuid(), code: r3.code, model: 1, answers: outside });
ok('mark in unprinted bubble -> review', s.status === 'needs_review' && s.reasons.includes('outside_options'));
s = await scan({ id: uuid(), answers: keyA, reasons: ['id_unreadable'] });
ok('no identity -> review', s.status === 'needs_review' && s.reasons.includes('no_identity'));
ok('invalid answer length rejected', await fails(() => scan({ id: uuid(), code: r3.code, model: 1, answers: [1, 2] })));

// ---------- المراجعة ----------
const list = await call(T, 'omr_review_list', { p_exam: examId });
ok('review list', list.length >= 6, list.length);
ok('review list carries new score beside existing', list.some(x => x.existing && Number(x.existing.score) === 10 && Number(x.newScore) === 0));
ok('approve with unresolved ambiguous refused', await fails(() => call(T, 'omr_resolve_scan', { p_scan: reviewId, p_action: 'approve', p: {} })));
const fixed = dbl.slice(); fixed[2] = keyB[2];
let rr = await call(T, 'omr_resolve_scan', { p_scan: reviewId, p_action: 'approve', p: { answers: fixed, note: 'التظليل الثاني ممسوح' } });
ok('review approved -> manual result', rr.status === 'approved' && Number(rr.score) === 10);
ok('resolve twice refused', await fails(() => call(T, 'omr_resolve_scan', { p_scan: reviewId, p_action: 'approve', p: {} })));
const conflict = list.find(x => x.reasons.includes('already_graded') && x.student === S[0]);
ok('replace without explicit flag refused', await fails(() => call(T, 'omr_resolve_scan', { p_scan: conflict.id, p_action: 'approve', p: { model: 1 } }), /استبدالها/));
rr = await call(T, 'omr_resolve_scan', { p_scan: conflict.id, p_action: 'approve', p: { model: 1, replace: true, note: 'إعادة تصحيح' } });
ok('explicit replace voids old result', Number(rr.score) === 0 && (await q1(`select count(*)::int n from omr_results where exam_id=$1 and student_id=$2 and status='final'`, [examId, S[0]]))[0].n === 1);
const unknown = list.find(x => x.reasons.includes('not_in_roster'));
ok('cannot approve out-of-scope student', await fails(() => call(T, 'omr_resolve_scan', { p_scan: unknown.id, p_action: 'approve', p: { student: S[3], model: 1 } })));
ok('reject', (await call(T, 'omr_resolve_scan', { p_scan: unknown.id, p_action: 'reject', p: { note: 'ليس من طلابي' } })).status === 'rejected');
ok('audit log written', (await q1(`select count(*)::int n from revisions where entity in ('omr_result','omr_scan') and user_id = $1`, [T]))[0].n >= 3);

// ---------- النتائج وتحليل الأسئلة ----------
const out = await call(T, 'omr_results', { p_exam: examId });
ok('results list', out.results.length === 3, out.results.map(r => `${r.name}:${r.score}`).join(' '));
// السؤال الأول (الأصلي) في النموذج ب كان في الموضع الأخير: الطالب 2 أخطأ في الموضع 1 من النموذج ب = السؤال الأصلي الأخير
const st2 = out.results.find(r => r.student === S[1]);
const wrongQ = st2.items.find(([, , c]) => !c);
ok('item analysis maps to original question id', wrongQ && wrongQ[0] === qs[4].id, JSON.stringify(wrongQ));
const st3 = out.results.find(r => r.student === S[2]);
ok('chosen_original equals original correct for model B', st3.items.every(([qid, ch]) => ch === qs.find(q => q.id === qid).c));
ok('positions by model', out.questions.find(q => q.id === qs[0].id).positions['2'] === 5);
await call(T, 'omr_set_essay', { p_result: st3.id, p_score: 7 });
ok('essay score range enforced', await fails(() => call(T, 'omr_set_essay', { p_result: st3.id, p_score: 11 })));
ok('void needs reason', await fails(() => call(T, 'omr_void_result', { p_result: st3.id, p_reason: '' })));
await call(T, 'omr_void_result', { p_result: st3.id, p_reason: 'إعادة المسح' });
s = await scan({ id: uuid(), code: r3.code, model: 2, answers: keyB });
ok('rescan after void accepted', s.status === 'auto_accepted');
ok('delete refused with results', await fails(() => call(T, 'omr_delete_exam', { p_exam: examId })));
await call(T, 'omr_set_status', { p_exam: examId, p_status: 'closed' });
ok('closed exam refuses scans', await fails(() => scan({ id: uuid(), code: r3.code, model: 2, answers: keyB }), /مغلق/));
ok('students cannot read results', await fails(() => call(S[0], 'omr_results', { p_exam: examId })));
ok('direct table read blocked', await fails(async () => {
  const c = await pool.connect();
  try { await c.query('begin'); await c.query('set local role authenticated'); await c.query(`select set_config('request.jwt.claim.sub', $1, true)`, [T]); await c.query('select * from public.omr_results'); }
  finally { await c.query('rollback'); c.release(); }
}));
ok('bank key edit does not change frozen grade', await (async () => {
  const before = (await call(OWNER, 'omr_results', { p_exam: examId })).results.map(r => r.score).join();
  await q1(`update question_answers set correct_index = (correct_index + 1) % 3 where question_id = $1`, [qs[0].id]);
  const after = (await call(OWNER, 'omr_results', { p_exam: examId })).results.map(r => r.score).join();
  await q1(`update question_answers set correct_index = $2 where question_id = $1`, [qs[0].id, qs[0].c]);
  return before === after;
})());

// ---------- الحذف النهائي ----------
await call(T, 'omr_set_status', { p_exam: examId, p_status: 'open' });
// ---------- التظليل المزدوج يُعتمد مباشرة، وصورة الورقة تُفتح من النتائج، وإحالة المعلم للمراجعة ----------
const r2res = (await q1(`select id from omr_results where exam_id = $1 and student_id = $2 and status = 'final'`, [examId, S[1]]))[0].id;
await call(T, 'omr_void_result', { p_result: r2res, p_reason: 'اختبار التظليل المزدوج' });
const dbl2 = keyB.slice(); dbl2[0] = -1; dbl2[3] = 0;
const crop = 'data:image/jpeg;base64,' + 'A'.repeat(200);
s = await scan({ id: uuid(), sheet: r2.sheet.token, answers: dbl2, crop });
ok('double + blank auto-accepted, both counted wrong', s.status === 'auto_accepted' && s.nCorrect === 3 && Number(s.score) === 6, JSON.stringify(s));
const dres = s.resultId;
let sh = await call(T, 'omr_result_sheet', { p_result: dres });
ok('accepted sheet image kept and answers returned', sh.crop === crop && sh.answers[0] === -1 && sh.answers[3] === 0 && sh.reviewing === true);
const resl = (await call(T, 'omr_results', { p_exam: examId })).results.find(r => r.id === dres);
ok('results carry answers and image flag', resl.image === true && resl.answers[0] === -1);
ok('other teacher cannot open the sheet', await fails(() => call(T2, 'omr_result_sheet', { p_result: dres })));
ok('reopen refused while the student has a pending review', await fails(() => call(T, 'omr_reopen_result', { p_result: dres }), /المراجعة بالفعل/));
for (const x of (await call(T, 'omr_review_list', { p_exam: examId })).filter(x => x.student === S[1])) await call(T, 'omr_resolve_scan', { p_scan: x.id, p_action: 'reject', p: {} });
await call(T, 'omr_reopen_result', { p_result: dres });
ok('reopened sheet appears in review with teacher reason', (await call(T, 'omr_review_list', { p_exam: examId })).some(x => x.student === S[1] && x.reasons.includes('teacher') && x.existing?.id === dres));
ok('reopen twice refused', await fails(() => call(T, 'omr_reopen_result', { p_result: dres })));
const keep = (await call(T, 'omr_review_list', { p_exam: examId })).find(x => x.student === S[1]);
ok('keep grade restores the sheet', (await call(T, 'omr_resolve_scan', { p_scan: keep.id, p_action: 'reject', p: {} })).status === 'kept'
  && (await call(T, 'omr_result_sheet', { p_result: dres })).crop === crop && (await q1(`select status, result_id from omr_scans where id = $1`, [keep.id]))[0].result_id == dres);
await call(T, 'omr_reopen_result', { p_result: dres });
const fix2 = keyB.slice(); fix2[3] = 0;
const rr2 = await call(T, 'omr_resolve_scan', { p_scan: keep.id, p_action: 'approve', p: { answers: fix2, replace: true, note: 'تصحيح المعلم' } });
ok('teacher correction replaces grade, image kept', Number(rr2.score) === 8 && (await call(T, 'omr_result_sheet', { p_result: rr2.resultId })).crop === crop
  && (await q1(`select status from omr_results where id = $1`, [dres]))[0].status === 'void');
// ---------- حذف جميع النتائج لإعادة التصحيح ----------
const clear = (uid, exam = examId, confirm = 'حذف') => call(uid, 'omr_clear_results', { p_exam: exam, p_confirm: confirm });
const counts = async id => (await q1(`select (select count(*)::int from omr_results where exam_id = $1) results, (select count(*)::int from omr_scans where exam_id = $1) scans,
  (select count(*)::int from omr_result_items i join omr_results r on r.id = i.result_id where r.exam_id = $1) items, (select count(*)::int from omr_model_items where exam_id = $1) key,
  (select count(*)::int from omr_exam_models where exam_id = $1) models, (select string_agg(id || token || status, ',' order by id) from omr_sheets where exam_id = $1) sheets`, [id]))[0];
// اختبار ثانٍ للمعلم نفسه: لا يُمس
const exam2 = await call(T, 'omr_save_exam', { p: { title: 'اختبار آخر لا يُمس', mcqMark: 1, models: [models[0]] }, p_course: 1 });
await call(T, 'omr_submit_scan', { p: { id: uuid(), exam: exam2, code: r3.code, model: 1, answers: keyA, reasons: [] } });
const otherBefore = await counts(exam2);
const essayRes = (await q1(`select id from omr_results where exam_id = $1 and status = 'final' order by id limit 1`, [examId]))[0].id;
await call(T, 'omr_set_essay', { p_result: essayRes, p_score: 4 });
const c0 = await counts(examId);
ok('clear: other teacher refused', await fails(() => clear(T2), /لمعلم آخر/));
ok('clear: student refused', await fails(() => clear(S[0])));
ok('clear: anonymous (no user) refused', await fails(() => clear('')));
ok('clear: needs typed confirmation', await fails(() => clear(T, examId, ''), /حذف/) && await fails(() => clear(T, examId, null), /حذف/) && await fails(() => clear(T, examId, 'نعم'), /حذف/));
await call(T, 'omr_set_status', { p_exam: examId, p_status: 'closed' });
ok('clear: closed exam refused', await fails(() => clear(T), /مغلق/));
await call(T, 'omr_set_status', { p_exam: examId, p_status: 'open' });
ok('clear: refusals changed nothing', isDeepStrictEqual(await counts(examId), c0));
// مسح لم يكتمل رصده بعد في جهاز آخر: الحذف ينتظره ثم يحذفه معه (لا تبقى درجة نصفها محذوف)
const busyC = await pool.connect(), lateId = uuid();
await busyC.query('begin'); await busyC.query('set local role authenticated'); await busyC.query(`select set_config('request.jwt.claim.sub', $1, true)`, [T]);
await busyC.query('select public.omr_submit_scan($1::jsonb)', [JSON.stringify({ id: lateId, exam: examId, sheet: r1.sheet.token, answers: keyA.map(() => 0), reasons: ['quality'] })]);
let cleared = false; const clearing = clear(T).then(x => { cleared = true; return x; });
await new Promise(r => setTimeout(r, 400));
const waited = !cleared;
await busyC.query('commit'); busyC.release();
const cl = await clearing, c1 = await counts(examId);
ok('clear waits for a scan in progress and removes it too', waited && (await q1(`select count(*)::int n from omr_scans where id = $1`, [lateId]))[0].n === 0);
ok('clear: all results, items, scans gone; returns counts', c1.results === 0 && c1.scans === 0 && c1.items === 0 && cl.results + cl.void === c0.results && cl.scans === c0.scans + 1 && cl.essays === 1, JSON.stringify(cl));
ok('clear: exam, key, models and issued sheets (tokens) unchanged', c1.key === c0.key && c1.models === c0.models && c1.sheets === c0.sheets && c0.sheets.length > 0);
ok('clear: another exam untouched', isDeepStrictEqual(await counts(exam2), otherBefore) && otherBefore.results === 1);
ok('clear: logged with counts and user', (await q1(`select before_json b, user_id u from revisions where entity = 'omr_exam' and entity_id = $1 and action = 'clear_results'`, [examId])).some(r => r.u === T && r.b.scans === cl.scans && r.b.results === cl.results));
ok('clear: roster and results empty', (await call(T, 'omr_results', { p_exam: examId })).results.length === 0 && (await call(T, 'omr_get_exam', { p_id: examId })).results === 0);
s = await scan({ id: uuid(), sheet: r1.sheet.token, answers: keyA });
ok('clear: same printed sheet graded afresh', s.status === 'auto_accepted' && Number(s.score) === 10, JSON.stringify(s));
s = await scan({ id: uuid(), code: r3.code, model: 2, answers: keyB });
ok('clear: unified sheet graded afresh, no old essay', s.status === 'auto_accepted' && (await q1(`select essay_score from omr_results where id = $1`, [s.resultId]))[0].essay_score === null);
ok('clear: owner may clear a teacher exam; repeat on empty is harmless', (await clear(OWNER, exam2)).results === 1 && (await clear(OWNER, exam2)).results === 0);
await call(T, 'omr_delete_exam', { p_exam: exam2 });

ok('delete of open exam with results refused', await fails(() => call(T, 'omr_delete_exam', { p_exam: examId, p_confirm: 'حذف' }), /أغلقه/));
await call(T, 'omr_set_status', { p_exam: examId, p_status: 'closed' });
ok('closed exam kept', (await q1(`select count(*)::int n from omr_exams where id = $1`, [examId]))[0].n === 1);
ok('delete without confirm refused', await fails(() => call(T, 'omr_delete_exam', { p_exam: examId }), /حذف/));
ok('other teacher cannot delete', await fails(() => call(T2, 'omr_delete_exam', { p_exam: examId, p_confirm: 'حذف' })));
await call(T, 'omr_delete_exam', { p_exam: examId, p_confirm: 'حذف' });
ok('delete is permanent (all rows gone)', (await q1(`select (select count(*) from omr_exams where id = $1) + (select count(*) from omr_results where exam_id = $1)
  + (select count(*) from omr_sheets where exam_id = $1) + (select count(*) from omr_scans where exam_id = $1) + (select count(*) from omr_exam_papers where exam_id = $1)
  + (select count(*) from omr_exam_models where exam_id = $1) n`, [examId]))[0].n == 0);
ok('delete logged with counts', (await q1(`select before_json from revisions where entity = 'omr_exam' and entity_id = $1 and action = 'delete'`, [examId]))
  .some(r => Number((r.before_json || {}).results) > 0));


console.log(res.join('\n'));
const nf = res.filter(r => r.startsWith('FAIL')).length;
console.log(`\n${res.length - nf}/${res.length} passed`);
await pool.end();
process.exit(nf ? 1 : 0);
