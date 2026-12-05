// رئيسية المعلم «يومي»: ما ينتظر تصرّفه، ولمحة عن طلابه، وإجراءات يكررها، ومقرراته المسندة.
// المرحلة 1: الأرقام من الاستعلامات الموجودة أصلًا (تُجلب معًا بعد رسم الصفحة فلا تؤخرها،
// وتُحفظ دقيقة واحدة لكل مقرر). أي مصدر يتعذر (قاعدة لم تُحدَّث، أو الخادم المحلي) تُخفى بطاقته بصمت.
import { line } from './icons.js';

const num = n => Number(n || 0).toLocaleString('ar-SA-u-nu-latn');
const DAY = 86400000;
// العدد والمعدود: [مفرد، مثنى، جمع (3–10)، تمييز (11 فأكثر)]
const cnt = (n, [one, two, few, many]) => `${num(n)} ${n === 1 ? one : n === 2 ? two : n % 100 >= 3 && n % 100 <= 10 ? few : many}`;
const cache = new Map(); // رقم المقرر ← { at, data }
export const resetTeacherHome = () => cache.clear();

async function load(api, courseId) {
  const hit = cache.get(courseId);
  if (hit && Date.now() - hit.at < 60000) return hit.data;
  const [progress, quality, grades, omr, comms] = await Promise.allSettled([
    api('/teacher/progress'), api('/teacher/quality'), api('/teacher/grades'), api('/omr/list'), api('/staff/comms'),
  ]);
  const ok = r => (r.status === 'fulfilled' ? r.value : null);
  const data = { progress: ok(progress), quality: ok(quality), grades: ok(grades), omr: ok(omr), comms: ok(comms) };
  cache.set(courseId, { at: Date.now(), data });
  return data;
}

// بطاقات «بانتظارك»: تظهر البطاقة فقط حين يكون فيها شيء
function todoCards(d, allowed) {
  const cards = [];
  if (allowed('comms') && Array.isArray(d.comms)) {
    const since = Date.now() - 14 * DAY;
    const recent = d.comms.filter(c => c.status !== 'cancelled' && new Date(c.createdAt).getTime() >= since);
    const help = recent.reduce((a, c) => a + (Number(c.help) || 0), 0);
    if (help) cards.push(['mail', `${cnt(help, ['طلب مساعدة', 'طلبا مساعدة', 'طلبات مساعدة', 'طلب مساعدة'])} من طلابك`, 'في رسائل ومهام آخر 14 يومًا', '#/comms']);
  }
  if (allowed('grades') && Array.isArray(d.grades)) {
    const pending = d.grades.reduce((a, x) => a + (Number(x.pending) || 0), 0), who = d.grades.filter(x => x.pending).length;
    if (pending) cards.push(['coin', `${cnt(pending, ['درجة', 'درجتان', 'درجات', 'درجة'])} بانتظار الرصد`, `${who === 1 ? 'لطالب استبدل نقاطه' : `لـ ${cnt(who, ['طالب', 'طالبين', 'طلاب', 'طالبًا'])} استبدلوا نقاطهم`}`, '#/grades']);
  }
  if (allowed('omr') && Array.isArray(d.omr)) {
    const open = d.omr.filter(e => e.status === 'open' && e.review > 0), n = open.reduce((a, e) => a + e.review, 0);
    if (n) cards.push(['scan', `${cnt(n, ['ورقة مسح تحتاج', 'ورقتا مسح تحتاجان', 'أوراق مسح تحتاج', 'ورقة مسح تحتاج'])} مراجعة`, open.length === 1 ? open[0].title : `في ${cnt(open.length, ['اختبار', 'اختبارين', 'اختبارات', 'اختبارًا'])}`,
      open.length === 1 ? `#/omr/${open[0].id}/review` : '#/omr']);
  }
  if (allowed('progress') && Array.isArray(d.quality)) {
    const watch = d.quality.filter(q => q.quality === 'watch').length;
    if (watch) cards.push(['trend', `${cnt(watch, ['طالب يحتاج', 'طالبان يحتاجان', 'طلاب يحتاجون', 'طالبًا يحتاجون'])} متابعة`, 'إجابات سريعة جدًا أو قريبة من التخمين', '#/progress']);
  }
  return cards;
}

function studentsBlock(p, esc) {
  if (!p || !Array.isArray(p.students)) return '';
  if (!p.students.length) return `<p class="muted th-none">لا يوجد طلاب مسندون لك على هذا المقرر بعد؛ يسندهم لك مالك المشروع.</p>`;
  const week = Date.now() - 7 * DAY;
  const active7 = p.students.filter(s => s.lastActive && new Date(s.lastActive).getTime() >= week).length;
  const started = p.students.filter(s => s.answered > 0).length;
  const weak = (p.weakObjectives || []).slice(0, 3);
  return `<div class="totals th-totals">
      <div class="total"><b>${num(p.students.length)}</b><span>طالبًا مسندًا لك</span></div>
      <div class="total"><b>${num(active7)}</b><span>تدرّبوا هذا الأسبوع</span></div>
      <div class="total"><b>${num(started)}</b><span>بدؤوا التدريب</span></div></div>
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
    const any = Object.values(d).some(v => v != null);
    if (!any) { todo.remove(); }
    else todo.querySelector('.th-loading').outerHTML = cards.length
      ? `<div class="th-todo n${cards.length}">${cards.map(([ic, t, sub, href]) => `<a class="th-card" href="${href}"><span class="th-ic">${line(ic, 22)}</span>
          <span><b>${esc(t)}</b><span class="small muted">${esc(sub)}</span></span>${line('next', 18)}</a>`).join('')}</div>`
      : `<p class="th-clear">${line('check', 20)}لا شيء ينتظرك الآن.</p>`;
    const sb = studentsBlock(d.progress, esc), st = $app.querySelector('#th-students');
    if (sb && st) { st.lastElementChild.innerHTML = sb; st.hidden = false; }
  });
}
