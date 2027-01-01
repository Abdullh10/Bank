// تعدد المقررات: الصفحة الأولى بعد الدخول (بطاقة لكل مقرر)، وتذكّر المقرر المختار على هذا الجهاز.
// المقرر «قيد الإعداد» يفتحه مالك المشروع فقط ليتابع إعداده؛ ويظهر لغيره باهتًا.
import { icon, line } from './icons.js';

const KEY = 'itqan-course';
const num = n => Number(n || 0).toLocaleString('ar-SA-u-nu-latn');
const pct = (a, b) => (b ? Math.round((100 * (a || 0)) / b) : 0);
// لون بطاقة كل صف
const TONE = { 'الأول الثانوي': 'teal', 'الثاني الثانوي': 'navy', 'الثالث الثانوي': 'gold' };

export const rememberedCourse = () => { try { return Number(localStorage.getItem(KEY)) || null; } catch { return null; } };
export const rememberCourse = id => { try { localStorage.setItem(KEY, String(id)); } catch { /* التخزين غير متاح */ } };

// المقرر الذي يُعرض: المختار سابقًا إن كان متاحًا لهذا الحساب، وإلا أول مقرر جاهز
export function pickCourse(list, wanted, isOwner) {
  const usable = c => c && (c.status === 'ready' || isOwner);
  return [wanted, rememberedCourse()].map(id => list.find(c => c.id === id)).find(usable)
    || list.find(c => c.status === 'ready') || list[0] || null;
}

// مواد التحصيلي بأرقامها في البرنامج، وما أُسند منها للمعلم الحالي (null = المواد كلها). عرض فقط: المنع في قاعدة البيانات
export const TAHSILI_SUBJECTS = [[1, 'الأحياء'], [2, 'الكيمياء'], [3, 'الفيزياء'], [4, 'الرياضيات']];
let scope = null;
export const setTahsiliScope = nums => { scope = nums?.length ? nums.map(Number) : null; };
export const tahsiliScope = () => scope;
export const tahsiliNames = nums => TAHSILI_SUBJECTS.filter(([n]) => !nums?.length || nums.includes(n)).map(([, t]) => t).join(' و');
// البرامج التي ليست مقررًا دراسيًا لمادة واحدة: «الاستعداد للتحصيلي» (أسئلته اختيار من متعدد فقط)
export const isProgram = c => c?.kind === 'tahsili';
export const courseLine = c => (!c ? '' : c.kind === 'tahsili' ? `${c.title || c.code} · ${tahsiliNames(scope)}` : `${c.code} · الصف ${c.grade} · الفصل الدراسي ${c.term}`);

// معلم مقيَّد بمواد من التحصيلي: أرقام التقدم والترتيب محسوبة على مادته وحدها، فقد تختلف عما يراه الطالب لمواده كلها
export const scopeNote = (course, esc) => (course?.kind === 'tahsili' && scope
  ? `<p class="notice info">الأرقام في هذه الصفحة، ومنها النقاط والترتيب و«النخبة»، محسوبة على ${esc(tahsiliNames(scope))} وحدها؛ فقد يختلف الترتيب عن قائمة التميّز التي يراها الطالب لمواد التحصيلي كلها.</p>` : '');

export function pageCourses(ctx) {
  const { esc, $app, courses, current, isOwner, select } = ctx;
  const card = c => {
    const ready = c.status === 'ready', open = ready || isOwner, isCur = current?.id === c.id;
    return `<article class="course-card ${ready ? '' : 'preparing'} ${isCur ? 'current' : ''}" ${open ? '' : 'aria-disabled="true"'}>
      <div class="cc-head">${icon(isProgram(c) ? 'exam' : 'chapters', 54, isProgram(c) ? 'gold' : TONE[c.grade] || 'navy')}
        <div><h2>${esc(c.kind === 'tahsili' ? c.title : c.code)}</h2><p>${c.kind === 'tahsili' ? `${tahsiliNames(scope)}<br>للمرحلة الثانوية كاملة` : `الصف ${esc(c.grade)}<br>الفصل الدراسي ${esc(c.term)}`}</p></div></div>
      <div class="cc-status">${ready ? `<span class="badge ok">${line('check', 14)} متاح</span>` : `<span class="badge warn">${line('clock', 14)} قيد الإعداد</span>`}
        ${isCur ? '<span class="badge brand">المقرر الحالي</span>' : ''}</div>
      ${ready ? `<dl class="cc-nums"><div><dt>هدفًا</dt><dd>${num(c.objectives)}</dd></div><div><dt>سؤالًا</dt><dd>${num(c.questions)}</dd></div>
          <div><dt>معتمدة</dt><dd>${pct(c.approved, c.questions)}%</dd></div><div><dt>طالبًا</dt><dd>${num(c.students)}</dd></div></dl>`
        : `<p class="small muted cc-note">${c.eta ? `متوقع: ${esc(c.eta)}` : 'يُضاف محتواه قريبًا: الأهداف وبنك الأسئلة والتدريب.'}</p>`}
      ${open ? `<button type="button" class="${ready ? 'primary' : ''}" data-course="${c.id}">${ready ? 'دخول المقرر' : 'متابعة الإعداد (للمالك)'}</button>` : ''}
    </article>`;
  };
  $app.innerHTML = `
    <div class="hero banner courses-hero">
      <div class="hero-ic"><img class="banner-mark" src="assets/itqan-mark.svg" alt="" width="74" height="74">
        <div><span class="eyebrow">${icon('spark', 18)} إتقان · منصة بنك الأسئلة والتدريب</span><h1>المقررات</h1>
          <p class="muted">اختر المقرر لتصفح أهدافه وبنك أسئلته وإنشاء اختباراته.</p></div></div>
      ${current?.status === 'ready' || (current && isOwner) ? `<div class="actions no-print"><button type="button" class="primary" data-course="${current.id}">${line('next', 17)}متابعة ${esc(current.code)}</button></div>` : ''}
    </div>
    <div class="course-grid">${courses.map(card).join('')}</div>`;
  $app.querySelectorAll('[data-course]').forEach(b => b.onclick = () => select(Number(b.dataset.course), true));
}
