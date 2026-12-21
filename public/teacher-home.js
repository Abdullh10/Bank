// رئيسية المعلم «يومي»: ما ينتظر تصرّفه، ولمحة عن طلابه، وإجراءات يكررها، ومقرراته المسندة.
// الأرقام من دالة واحدة في قاعدة البيانات (staff_home_summary، supabase/staff-home-2026-12-05.sql).
// إن لم تُطبَّق الدالة بعد، تُحسب الأرقام نفسها من الاستعلامات الخمسة الأصلية (المرحلة 1).
// تُجلب بعد رسم الصفحة فلا تؤخرها، وتُحفظ دقيقة لكل مقرر، وتُمسح عند الخروج. المصدر المتعذر تُخفى بطاقته.
import { line } from './icons.js';

const num = n => Number(n || 0).toLocaleString('ar-SA-u-nu-latn');
const DAY = 86400000;
// العدد والمعدود: [مفرد، مثنى، جمع (3–10)، تمييز (11 فأكثر)]
const cnt = (n, [one, two, few, many]) => `${num(n)} ${n === 1 ? one : n === 2 ? two : n % 100 >= 3 && n % 100 <= 10 ? few : many}`;
const cache = new Map(); // رقم المقرر ← { at, data }
export const resetTeacherHome = () => cache.clear();

// المرحلة 1 (احتياط): الشكل نفسه الذي تعيده staff_home_summary، من الاستعلامات الخمسة
async function fallback(api) {
  const [progress, quality, grades, omr, comms] = await Promise.allSettled([
    api('/teacher/progress'), api('/teacher/quality'), api('/teacher/grades'), api('/omr/list'), api('/staff/comms'),
  ]);
  const ok = r => (r.status === 'fulfilled' ? r.value : null);
  const d = {}, since = Date.now() - 14 * DAY, week = Date.now() - 7 * DAY;
  const cm = ok(comms), gr = ok(grades), om = ok(omr), q = ok(quality), pr = ok(progress);
  if (Array.isArray(cm)) d.help = cm.filter(c => c.status !== 'cancelled' && new Date(c.createdAt).getTime() >= since).reduce((a, c) => a + (Number(c.help) || 0), 0);
  if (Array.isArray(gr)) d.grades = { pending: gr.reduce((a, x) => a + (Number(x.pending) || 0), 0), students: gr.filter(x => x.pending).length };
  if (Array.isArray(om)) {
    const open = om.filter(e => e.status === 'open' && e.review > 0);
    d.omr = { review: open.reduce((a, e) => a + e.review, 0), exams: open.length, examId: open.length === 1 ? open[0].id : null, title: open.length === 1 ? open[0].title : null };
  }
  if (Array.isArray(q)) d.watch = q.filter(x => x.quality === 'watch').length;
  if (pr && Array.isArray(pr.students)) {
    d.students = { n: pr.students.length, active7: pr.students.filter(s => s.lastActive && new Date(s.lastActive).getTime() >= week).length,
      started: pr.students.filter(s => s.answered > 0).length };
    d.weak = (pr.weakObjectives || []).slice(0, 3).map(o => ({ code: o.code, text: o.text, pct: o.pct }));
  }
  return d;
}

async function load(api, courseId) {
  const hit = cache.get(courseId);
  if (hit && Date.now() - hit.at < 60000) return hit.data;
  let data;
  try { data = await api('/staff/home'); } catch { data = await fallback(api); }
  cache.set(courseId, { at: Date.now(), data: data || {} });
  return data || {};
}

// بطاقات «بانتظارك»: تظهر البطاقة فقط حين يكون فيها شيء
function todoCards(d, allowed) {
  const cards = [];
  if (allowed('comms') && d.help > 0) cards.push(['mail', `${cnt(d.help, ['طلب مساعدة', 'طلبا مساعدة', 'طلبات مساعدة', 'طلب مساعدة'])} من طلابك`, 'في رسائل ومهام آخر 14 يومًا', '#/comms']);
  if (allowed('grades') && d.grades?.pending > 0) {
    const who = d.grades.students;
    cards.push(['coin', `${cnt(d.grades.pending, ['درجة', 'درجتان', 'درجات', 'درجة'])} بانتظار الرصد`,
      who === 1 ? 'لطالب استبدل نقاطه' : `لـ ${cnt(who, ['طالب', 'طالبين', 'طلاب', 'طالبًا'])} استبدلوا نقاطهم`, '#/grades']);
  }
  if (allowed('omr') && d.omr?.review > 0) {
    const one = d.omr.exams === 1 && d.omr.examId;
    cards.push(['scan', `${cnt(d.omr.review, ['ورقة مسح تحتاج', 'ورقتا مسح تحتاجان', 'أوراق مسح تحتاج', 'ورقة مسح تحتاج'])} مراجعة`,
      one ? d.omr.title || '' : `في ${cnt(d.omr.exams, ['اختبار', 'اختبارين', 'اختبارات', 'اختبارًا'])}`, one ? `#/omr/${d.omr.examId}/review` : '#/omr']);
  }
  if (allowed('progress') && d.watch > 0) cards.push(['trend', `${cnt(d.watch, ['طالب يحتاج', 'طالبان يحتاجان', 'طلاب يحتاجون', 'طالبًا يحتاجون'])} متابعة`, 'إجابات سريعة جدًا أو قريبة من التخمين', '#/progress']);
  return cards;
}

function studentsBlock(d, esc) {
  const s = d.students;
  if (!s) return '';
  if (!s.n) return `<p class="muted th-none">لا يوجد طلاب مسندون لك على هذا المقرر بعد؛ يسندهم لك مالك المشروع.</p>`;
  // «الأضعف» فقط: لا يُعرض هدف أتقنه الطلاب (80% فأكثر) وإن كان ضمن أقل الأهداف نسبة
  const weak = (d.weak || []).filter(o => o.pct < 80);
  return `<div class="totals th-totals">
      <div class="total"><b>${num(s.n)}</b><span>طالبًا مسندًا لك</span></div>
      <div class="total"><b>${num(s.active7)}</b><span>تدرّبوا هذا الأسبوع</span></div>
      <div class="total"><b>${num(s.started)}</b><span>بدؤوا التدريب</span></div></div>
    ${weak.length ? `<div class="card th-weak"><h3>الأهداف الأضعف عند طلابك</h3><ol>${weak.map(o => `<li><a href="#/objective/${encodeURIComponent(o.code)}">${esc(o.text)}</a>
      <span class="badge ${o.pct < 50 ? 'bad' : 'warn'}">${num(o.pct)}% صحيحة</span></li>`).join('')}</ol>
      <a class="see-all" href="#/progress">كل تقدم الطلاب ${line('next', 16)}</a></div>` : ''}`;
}

export function pageTeacherHome(ctx) {
  const { esc, $app, api, state, allowed, select, head } = ctx;
  const cur = state.course;
  const ready = (state.courses || []).filter(c => c.status === 'ready');
  const actions = [
    ['exam', 'exam', 'إنشاء اختبار', '#/exam'],
    ['omr', 'scan', 'مسح أوراق الإجابة', '#/omr'],
    ['comms', 'mail', 'إرسال رسالة أو مهمة', '#/comms'],
    ['prep', 'target', 'مجموعة استعداد للاختبار', '#/prep'],
    ['progress', 'trend', 'تقدم الطلاب', '#/progress'],
  ].filter(([nav]) => allowed(nav));
  // معلم التحصيلي: دروس التأسيس للعرض في الحصة
  if (state.supabase && (state.courses || []).some(c => c.kind === 'tahsili')) actions.push(['foundation', 'layers', 'التأسيس في الحصة', '#/foundation']);
  const cols = actions.length <= 4 ? Math.max(actions.length, 2) : 3;
  $app.innerHTML = `${head}
    <section class="th-sec" id="th-todo" aria-live="polite"><h2 class="sec-h">بانتظارك</h2><p class="muted th-loading">جارٍ التحقق…</p></section>
    ${actions.length ? `<section class="qa th-sec" aria-labelledby="th-act-h"><h2 class="sec-h" id="th-act-h">إجراء سريع</h2>
      <div class="qa-grid c${cols}">${actions.map(([, ic, t, href]) => `<a class="qa-card" href="${href}"><span class="qa-ic">${line(ic, 24)}</span><span>${t}</span></a>`).join('')}</div></section>` : ''}
    <section class="th-sec" id="th-students" hidden><h2 class="sec-h">طلابي${cur ? ` <span class="muted small">في ${esc(cur.code || cur.title || '')}</span>` : ''}</h2><div></div></section>
    <section class="th-sec" aria-labelledby="th-courses-h"><h2 class="sec-h" id="th-courses-h">${ready.length === 1 ? 'مقرري' : 'مقرراتي'}</h2>
      ${ready.length ? `<ul class="th-courses">${ready.map(c => `<li class="${cur?.id === c.id ? 'current' : ''}">
        <div><b>${esc(c.kind === 'tahsili' ? c.title : c.code)}</b><span class="small muted">${c.kind === 'tahsili' ? 'التحصيلي' : `الصف ${esc(c.grade)} · الفصل الدراسي ${esc(c.term)}`}</span></div>
        <span class="small muted th-cnum">${num(c.students)} طالبًا · ${num(c.questions)} سؤالًا</span>
        ${cur?.id === c.id ? '<span class="badge brand">الحالي</span>' : ''}
        <button type="button" class="${cur?.id === c.id ? 'primary' : ''}" data-course="${c.id}">${cur?.id === c.id ? 'فتح المقرر' : 'الانتقال إليه'}</button></li>`).join('')}</ul>`
        : '<p class="muted">لا يوجد مقرر مسند لك بعد؛ يسنده لك مالك المشروع.</p>'}</section>`;
  $app.querySelectorAll('[data-course]').forEach(b => b.onclick = () => select(Number(b.dataset.course), true));

  if (!state.supabase || !cur) { $app.querySelector('#th-todo')?.remove(); return; }
  const todo = $app.querySelector('#th-todo');
  load(api, cur.id).then(d => {
    if (!todo.isConnected) return; // انتقل المعلم إلى صفحة أخرى قبل وصول الأرقام
    const cards = todoCards(d, allowed);
    const any = ['help', 'grades', 'omr', 'watch', 'students'].some(k => d[k] != null);
    if (!any) { todo.remove(); }
    else todo.querySelector('.th-loading').outerHTML = cards.length
      ? `<div class="th-todo n${cards.length}">${cards.map(([ic, t, sub, href]) => `<a class="th-card" href="${href}"><span class="th-ic">${line(ic, 22)}</span>
          <span><b>${esc(t)}</b><span class="small muted">${esc(sub)}</span></span>${line('next', 18)}</a>`).join('')}</div>`
      : `<p class="th-clear">${line('check', 20)}لا شيء ينتظرك الآن.</p>`;
    const sb = studentsBlock(d, esc), st = $app.querySelector('#th-students');
    if (sb && st) { st.lastElementChild.innerHTML = sb; st.hidden = false; }
  });
}
