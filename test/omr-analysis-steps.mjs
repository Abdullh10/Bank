// خطوات التحليل التربوي في تبويب النتائج (تُستدعى من omr-e2e.mjs): اختبار بنموذجين ومقالي، وشعبتان فيهما 32 طالبًا،
// ثم اللوحة والرسوم وعلامة أقل من 30% والتصفية والتصدير والطباعة، على الجوال والحاسب والوضع الليلي.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const clean = s => s.replace(/[\u2066-\u2069]/g, '');
export async function analysisSteps({ browser, prepare, login, q, ok, T, BASE, OUT, asRole }) {
  const N = 32, K = 20, ids = Array.from({ length: N }, (_, i) => `eeeeeeee-0000-0000-0000-0000000000${String(i + 10)}`);
  const first = ['سعد', 'خالد', 'ماجد', 'فهد', 'تركي', 'ناصر', 'بدر', 'عمر'], last = ['القحطاني', 'الحربي', 'الدوسري', 'العتيبي'];
  await q(`delete from auth.users where id = any($1)`, [ids]);
  await q(`insert into auth.users (id, email) select unnest($1::uuid[]), unnest($2::text[])`, [ids, ids.map((_, i) => `st7${String(i).padStart(4, '0')}@chem21.local`)]);
  for (let i = 0; i < N; i++) await q(`update public.profiles set role = 'student', managed = true, section = $3, display_name = $2 where user_id = $1`, [ids[i], i === 31 ? '=1+1 <b>x</b>' : `${first[i % 8]} ${last[i >> 3]}`, i < 18 ? '1' : '2']);
  await q(`insert into public.course_enrollments (user_id, course_id) select unnest($1::uuid[]), 1`, [ids]);
  await q(`insert into public.teacher_students (teacher_id, student_id) select $1, unnest($2::uuid[])`, [T, ids]);
  const qs = await q(`select q.id, q.stem, jsonb_array_length(q.options) n from questions q join question_answers a on a.question_id = q.id where q.type = 'mcq' and jsonb_array_length(q.options) >= 3 and a.correct_index is not null order by q.objective_id, q.id limit ${K}`);
  const evil = qs[1], math = qs[2];
  await q(`update questions set stem = $2 where id = $1`, [evil.id, evil.stem + ' <img src=x onerror="window.__xss=1">']);
  await q(`update questions set stem = $2 where id = $1`, [math.id, math.stem + ' $K_{eq} = 4$']);
  let examId;
  try {
    const items = qs.map(x => ({ q: x.id, order: Array.from({ length: x.n }, (_, i) => i) }));
    const saved = await asRole(T, `select to_jsonb(public.omr_save_exam($1::jsonb, 1)) r`, [JSON.stringify({ title: 'اختبار الفترة الأولى — الكيمياء', mcqMark: 1, essayMax: 10, sections: ['1', '2'], header: { school: 'ثانوية التجربة', subject: 'الكيمياء', grade: 'الثاني الثانوي' }, seed: 1,
      models: [{ label: 'أ', items }, { label: 'ب', items: [...items].reverse() }] })]);
    if (saved.error) throw new Error(saved.error.message);
    examId = Number(saved.data);
    // إجابات ثابتة: قدرة الطالب وصعوبة السؤال، والسؤال 7 مفتاحه مشكوك فيه، والسؤال 12 تمييزه ضعيف
    const mi = await q(`select model_index m, position p, question_id q, n_options n, correct_position c from omr_model_items where exam_id = $1 order by 1, 2`, [examId]);
    let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < N; i++) {
      const m = (i % 2) + 1, ab = i < 4 ? 0.04 : 0.15 + 0.8 * (((i * 13) % 28) / 27);
      const ans = mi.filter(x => x.m === m).map(x => {
        const j = qs.findIndex(z => Number(z.id) === Number(x.q)), wrong = o => ((x.c - 1 + 1 + (o % (x.n - 1))) % x.n) + 1, r = rnd();
        if (j === 6) return ab > 0.5 ? wrong(0) : r < 0.5 ? x.c : wrong(1);
        if (j === 11) return r < 0.5 ? x.c : wrong(0);
        if (i < 4 && r > 0.9) return r > 0.95 ? 0 : -1;
        return r < Math.min(0.98, Math.max(0.03, ab * 1.35 - (j % 7) * 0.09 + (j === 0 ? 0.5 : 0))) ? x.c : r > 0.97 ? 0 : wrong(rnd() < 0.7 ? 0 : 1);
      });
      await q(`select public._omr_make_result(e, $2, $3::smallint, $4::smallint[], null, 'auto') from omr_exams e where e.id = $1`, [examId, ids[i], m, ans]);
    }
    await q(`update omr_results r set essay_score = least(10, round(r.score / 2.2)) from profiles p where p.user_id = r.student_id and r.exam_id = $1 and p.section = '1' and r.student_id <> $2`, [examId, ids[3]]);
    // طالب عند 30% تمامًا: 6 من 20 بلا مقالي
    await q(`update omr_results set score = 6 where exam_id = $1 and student_id = $2`, [examId, ids[20]]);
    const db = await q(`select r.id, r.student_id s, r.score::float sc, r.essay_score::float es, p.section from omr_results r join profiles p on p.user_id = r.student_id where r.exam_id = $1`, [examId]);
    const isLow = r => (r.es == null ? r.sc / 20 : (r.sc + r.es) / 30) < 0.3 - 1e-9, low = db.filter(isLow).length;

    const open = async opts => {
      const ctx = await browser.newContext({ acceptDownloads: true, ...opts }); await prepare(ctx);
      await ctx.route(/cdnjs.*xlsx/, r => (process.env.XLSX_FILE ? r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(process.env.XLSX_FILE) }) : r.continue()));
      const p = await ctx.newPage(); await login(p);
      await p.goto(BASE + `#/omr/${examId}/results`); await p.waitForSelector('.omr-ia .oa-item', { timeout: 15000 });
      return [ctx, p];
    };
    const [ctx, p] = await open({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
    ok('analysis: 20 items, histogram, scatter and difficulty charts', await p.locator('.oa-item').count() === K && await p.locator('.omr-ia .oa-svg').count() === 4);
    ok('analysis: KR-20 and tiles computed', /^0\.\d\d$/.test(clean(await p.locator('.oa-tiles div', { hasText: 'KR-20' }).locator('b').innerText())), await p.locator('.oa-tiles div', { hasText: 'KR-20' }).innerText());
    ok('analysis: possible miskey reported', /تحقق من المفتاح: السؤال 7/.test(clean(await p.locator('.oa-sum').innerText())), clean(await p.locator('.oa-sum').innerText()));
    ok('low: badges, tile and button agree with DB', low > 0 && await p.locator('.omr-res .omr-low').count() === low && Number(await p.locator('#omr-low-n').innerText()) === low, `${low}`);
    const row = i => p.locator(`tr[data-r="${db.find(x => x.s === ids[i]).id}"]`);
    ok('low: exactly 30% is not marked', await row(20).locator('.omr-low').count() === 0 && /30%/.test(await row(20).innerText()));
    ok('results table fits its card on desktop', await p.locator('.omr-res').evaluate(t => t.scrollWidth <= t.parentElement.clientWidth + 1), await p.locator('.omr-res').evaluate(t => `${t.scrollWidth}/${t.parentElement.clientWidth}`));
    await p.click('#omr-low');
    ok('low: filter shows only those students', await p.locator('.omr-res tbody tr:visible').count() === low && await p.locator('#omr-low').getAttribute('aria-pressed') === 'true');
    await p.click('#omr-low'); ok('low: filter off shows all', await p.locator('.omr-res tbody tr:visible').count() === N);
    // إدخال مقالي مرتفع يزيل العلامة، ومنخفض يعيدها
    const e = row(3).locator('.omr-essay'), had = await row(3).locator('.omr-low').count();
    await p.locator('.oa-item').nth(4).locator('summary').click();
    await e.fill('10'); await e.press('Tab'); await p.waitForFunction(id => !document.querySelector(`tr[data-r="${id}"] .omr-low`), db.find(x => x.s === ids[3]).id);
    const n1 = Number(await p.locator('#omr-low-n').innerText());
    ok('low: updates after essay edit, opened item stays open', had === 1 && n1 === low - 1 && await p.locator('.oa-item').nth(4).getAttribute('open') !== null);
    ok('stem HTML escaped', !(await p.evaluate(() => window.__xss)) && await p.locator('.omr-ia img').count() === 0);
    await p.locator('.oa-item').nth(6).locator('summary').click();
    await p.screenshot({ path: path.join(OUT, 'a-desktop.png'), fullPage: true });

    // الشعبة: الجدول والتحليل والمتوسط معًا
    await p.selectOption('#omr-sec', '2'); await p.waitForSelector('.oa-item');
    ok('analysis follows the section filter', /يشمل التحليل 14 من الطلاب في هذه الشعبة/.test(clean(await p.locator('.omr-ia').innerText())) && await p.locator('.omr-res tbody tr').count() === 14 && await p.locator('.oa-warn').count() >= 1);
    ok('small sample: no item proposed for exclusion', await p.locator('.oa-item .badge.bad').count() === 0);
    await p.selectOption('#omr-sec', ''); await p.waitForFunction(n => document.querySelectorAll('.omr-res tbody tr').length === n, N);

    if (process.env.XLSX_FILE) {
      const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#omr-xlsx')]);
      const f = path.join(OUT, 'analysis.xlsx'); await dl.saveAs(f);
      const X = createRequire(process.env.XLSX_FILE)(process.env.XLSX_FILE), wb = X.read(fs.readFileSync(f));
      const cells = wb.SheetNames.flatMap(n => Object.entries(wb.Sheets[n]).filter(([k]) => k[0] !== '!').map(([, c]) => c));
      ok('excel: sheets present', ['الدرجات', 'ملخص الاختبار', 'تحليل الأسئلة', 'تحليل البدائل', 'الأهداف', 'الطلاب دون 30%'].every(n => wb.SheetNames.includes(n)), wb.SheetNames.join(' | '));
      ok('excel: no formula cells, "=1+1" kept as text', cells.every(c => !c.f) && cells.some(c => c.t === 's' && String(c.v).startsWith('=1+1')));
      const it = X.utils.sheet_to_json(wb.Sheets['تحليل الأسئلة']), lo = X.utils.sheet_to_json(wb.Sheets['الطلاب دون 30%']);
      ok('excel: numeric cells and low list', it.length === K && it.every(r => typeof r['الصعوبة'] === 'number' && typeof r['التمييز'] === 'number') && lo.length === n1 && lo.every(r => r['النسبة %'] < 30), `${lo.length}`);
    }
    // الطباعة
    await p.evaluate(() => { window.__printed = 0; window.print = () => { window.__printed++; }; });
    let layout; const fits = rows => layout.pages > 1 && layout.rows === rows && layout.max <= 270 && layout.heads && !layout.orphan;
    const print = async (sel, name) => {
      await p.evaluate(() => { window.__printed = 0; }); await p.click(sel); await p.waitForFunction(() => window.__printed === 1, null, { timeout: 15000 });
      const text = clean(await p.locator('.omr-print').evaluate(x => x.textContent));
      layout = await p.locator('.omr-print').evaluate(b => { // الصفحات كما ستُطبع: لا صفحة أطول من الورقة، ورأس لكل جدول
        b.classList.add('omr-measure'); b.style.width = '186mm';
        const pg = [...b.querySelectorAll('.omr-page')], r = { pages: pg.length, rows: b.querySelectorAll('tbody tr').length, max: Math.round(Math.max(...pg.map(x => x.getBoundingClientRect().height)) * 25.4 / 96),
          heads: [...b.querySelectorAll('table')].every(t => t.tHead && t.tBodies[0].rows.length), orphan: pg.some(x => /^H[2-4]$/.test(x.querySelector('.omr-doc > *').lastElementChild.tagName)) };
        b.classList.remove('omr-measure'); b.style.width = ''; return r; });
      await p.pdf({ path: path.join(OUT, name), preferCSSPageSize: true, printBackground: false });
      await p.evaluate(() => window.dispatchEvent(new Event('afterprint')));
      return text;
    };
    let t = await print('#oa-print', 'report.pdf');
    ok('print: report has charts data and no student names', /التحليل التربوي للأسئلة/.test(t) && !first.some((f, i) => t.includes(`${f} ${last[i >> 3]}`)) && !/القحطاني|الحربي|الدوسري|العتيبي/.test(t));
    ok('print: report split into whole pages (no cut rows or charts)', fits(K), JSON.stringify(layout));
    await p.check('#oa-names'); t = await print('#oa-print', 'report-names.pdf');
    ok('print: names only when requested', /الطلاب الحاصلون على أقل من 30%/.test(t) && /القحطاني/.test(t));
    t = await print('#omr-print-res', 'grades.pdf');
    ok('print: grade sheet marks low students', (t.match(/▼ أقل من 30%/g) || []).length === n1);
    ok('print: branded grade sheet per section', (t.match(/كشف درجات الطلاب — الشعبة 1/g) || []).length >= 1 && /كشف درجات الطلاب — الشعبة 2/.test(t) && /منصة بنك الأسئلة والتدريب/.test(t));
    ok('print: grade sheet split into whole pages, header repeated', fits(N), JSON.stringify(layout));
    await ctx.close();

    for (const [name, opts] of [['a-mobile', { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }], ['a-mobile-dark', { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2, colorScheme: 'dark' }]]) {
      const [cx, m] = await open(opts);
      await m.locator('.oa-item').nth(6).locator('summary').click(); await m.locator('.oa-item').nth(2).locator('summary').click(); await m.waitForTimeout(300);
      ok(`${name}: no horizontal overflow`, await m.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), await m.evaluate(() => document.documentElement.scrollWidth));
      await m.locator('.omr-ia').screenshot({ path: path.join(OUT, name + '.png') });
      if (name === 'a-mobile') { await m.locator('.omr-stats').screenshot({ path: path.join(OUT, 'a-mobile-stats.png') }); await m.locator('.omr-res').evaluate(x => x.scrollIntoView()); await m.screenshot({ path: path.join(OUT, 'a-mobile-table.png') }); }
      await cx.close();
    }
  } finally {
    if (examId) await q(`delete from omr_exams where id = $1`, [examId]);
    await q(`update questions set stem = $2 where id = $1`, [evil.id, evil.stem]); await q(`update questions set stem = $2 where id = $1`, [math.id, math.stem]);
    await q(`delete from auth.users where id = any($1)`, [ids]);
  }
}
