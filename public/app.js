// واجهة المنصة: تطبيق صفحة واحدة بوحدات ES دون أدوات بناء.
import { pageExam, resetExam } from './exam.js';
import { SUPABASE } from './config.js';
import { similarPairs } from './validate.js';
import { pageFoundation, lastShown } from './foundation.js';
import { pageStudentHome, pageStudentHistory, pageStudentRank, pageStudentBalance, pageStudentInbox, pageStudentPrep, pageStudentConfirm, resetStudentSession } from './student.js';
import { pageTeacherProgress, pageTeacherGrades, pageTeacherComms, pageTeacherPrep, pageAdminStudents, pageAdminTeam, pageAdminSettings, resetStaffState } from './staff.js';
import { pageDashboard } from './dashboard.js';
import { pageTeacherHome, resetTeacherHome } from './teacher-home.js';
import { pageImpact } from './impact.js';
import { pageNotes, notesCard, noteDialog, resetNotesState } from './notes.js';
import { PERMS, ROLE_NAMES, shortName, staffName } from './roles.js';
import { dailyLine } from './daily.js';
import { setPageRule } from './paginate.js';
import { pageCourses, pickCourse, rememberCourse, courseLine, isProgram, setTahsiliScope, tahsiliScope, tahsiliNames } from './courses.js';
import { pageSubjects, pageSubject, pageCompare, renderContext, pushRecent } from './subjects.js';
import { icon, line, hydrateIcons, CHAPTER_ICONS } from './icons.js';
import { startBidi, stemHtml, linkify } from './bidi.js';
import { startMath } from './math.js';
import { qImages, okImage, MAX_IMAGES } from './media.js';
import { hijri } from './dates.js';
const $app = document.getElementById('app');
const $dlg = document.getElementById('dlg');
const state = { user: null, selection: new Set(), courses: null, course: null, subjects: null };

// ---------- لمسات العرض ----------
hydrateIcons(document);
// سياسة أمان المحتوى في الخادم المحلي تمنع سمة style المضمّنة؛ تُطبَّق قيمها عبر CSSOM (مسموح) حتى تظهر أشرطة التقدم بنسبها الصحيحة.
// والحالات الفارغة تُزيَّن بأيقونة. لا يتغير أي سلوك.
function decorate(root) {
  if (!root.querySelectorAll) return;
  const styled = root.matches?.('[style]') ? [root, ...root.querySelectorAll('[style]')] : root.querySelectorAll('[style]');
  for (const el of styled) { const css = el.getAttribute('style'); if (css && el.style.cssText !== css && !el.style.cssText) el.style.cssText = css; }
  const empties = root.matches?.('.empty') ? [root] : root.querySelectorAll('.empty');
  for (const el of empties) if (!el.querySelector(':scope > .ic')) el.insertAdjacentHTML('afterbegin', icon('empty', 44));
}
new MutationObserver(list => { for (const m of list) m.addedNodes.forEach(n => n.nodeType === 1 && decorate(n)); })
  .observe(document.body, { childList: true, subtree: true });
// ارتفاع الترويسة الثابتة: يستعمله شريط أزرار التصدير في منشئ الاختبارات ليلتصق تحتها
const $top = document.querySelector('.topbar');
const syncTop = () => document.documentElement.style.setProperty('--tb-h',
  $top && getComputedStyle($top).position === 'sticky' && $top.offsetHeight ? $top.offsetHeight + 'px' : '0px');
if (window.ResizeObserver && $top) new ResizeObserver(syncTop).observe($top);
window.addEventListener('resize', syncTop);
const ttl = (ic, html, tag = 'h2', size = 30) => `<${tag} class="ttl">${icon(ic, size)}<span>${html}</span></${tag}>`;

// ---------- أدوات ----------
// المصطلح المعتمد للمصدر: «الكتاب المدرسي». البيانات المخزنة تقول «المذكرة»، ويُستبدل المصطلح عند العرض فقط
// حتى لا تتغير ملفات الأسئلة (تغييرها يلغي قرار الاعتماد المرتبط ببصمة كل ملف).
const term = s => String(s ?? '').replace(/\s*[–-]?\s*\(مسارات\)|\s*[–-]\s*مسارات|مسارات\s*/g, '').replace(/للمذكرة/g, 'للكتاب المدرسي').replace(/المذكرة/g, 'الكتاب المدرسي').replace(/مذكرة/g, 'الكتاب المدرسي');
// مراجع المصدر تُعرض دون أرقام صفحات ولا «ورقة عمل»: الأرقام المخزنة لصفحات المذكرة ولا تطابق صفحات الكتاب المدرسي.
const cleanRef = s => {
  const t = term(s);
  if (/^محتوى مكمّل/.test(t)) return 'محتوى مكمّل (غير موجود في الكتاب المدرسي)';
  return t
    .replace(/(الصفحات|صفحات|ص)\s*\.?\s*\d+(\s*(?:[–\-،,]|و)\s*(?:ص\s*)?\d+)*/g, '')
    .replace(/(تابع\s+)?ورقة(\s+عمل)?\s*\d*\s*:?\s*/g, '')
    .replace(/\(\s*\)/g, '').replace(/\(\s+/g, '(').replace(/\s+\)/g, ')')
    .replace(/\s*—\s*/g, ' — ').replace(/(\s—\s*)+$/g, '').replace(/^\s*—\s*/, '')
    .replace(/(\s—\s){2,}/g, ' — ').replace(/\s+([؛،.)])/g, '$1').replace(/\s{2,}/g, ' ').trim();
};
const escRaw = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
// للعرض: المصطلح المعتمد؛ وفي حقول التحرير يُستخدم escRaw حتى لا يتغير النص المخزن عند الحفظ.
const esc = s => term(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const pct = (a, b) => (b ? Math.round((100 * (a || 0)) / b) : 0);
// حروف البدائل: ثلاثة (أ ب ج) أو أربعة (أ ب ج د) حسب عدد بدائل السؤال
const LETTERS = ['أ', 'ب', 'ج', 'د'];

// أوضاع التشغيل: خادم محلي (api/) ← Supabase (إن ضُبط config.js). لا توجد نسخة عامة: المحتوى للحسابات المفعّلة فقط.
let supa = null;
async function useSupabase() {
  if (!SUPABASE?.url || !SUPABASE?.key) return false;
  try {
    supa = await import('./supa.js');
    supa.onSignedOut(() => { if (state.user) { toast('انتهت الجلسة؛ سجّل الدخول مرة أخرى', true); signedOut(); } });
    await supa.initSupabase(SUPABASE);
    state.supabase = true;
    return true;
  } catch (e) { console.warn('تعذر الاتصال بـ Supabase', e); supa = null; return false; }
}

// القراءة التي تصل بعد انتقال المستخدم إلى صفحة أخرى تُهمل حتى لا تكتب الصفحة القديمة فوق الجديدة.
let routeSeq = 0;
const STALE = Object.assign(new Error('stale'), { stale: true });
// البنك كاملًا يُحمَّل مرة واحدة ويُحفظ في الذاكرة (بنك الأسئلة ومنشئ الاختبارات وأوراق الأسئلة)،
// ويُمسح بعد أي كتابة أو عند الخروج حتى لا يُعرض محتوى قديم.
let bankCache = null;
async function api(path, opts = {}) {
  const seq = routeSeq;
  // read: طلب POST لا يغيّر البيانات (مثل جلب مفتاح اختبار) فلا يُمسح البنك المحفوظ
  const write = opts.method && opts.method !== 'GET' && !opts.read;
  if (write) bankCache = null;
  let data;
  if (path === '/bank' && !write) data = await (bankCache ||= apiRaw('/bank').catch(e => { bankCache = null; throw e; }));
  else data = await apiRaw(path, opts);
  if (write) bankCache = null;
  // قراءة أو كتابة انتهت بعد انتقال المستخدم: لا تُرسم الصفحة القديمة فوق الجديدة (الكتابة نفسها تمت)
  // keep: الطلبات التي يجب حفظ نتيجتها حتى لو انتقل المستخدم (مثل إجابة الطالب)
  if (seq !== routeSeq && !opts.keep) throw STALE;
  return data;
}

async function apiRaw(path, opts = {}) {
  if (state.supabase) {
    try { return await supa.supaApi(path, opts); } catch (e) {
      // أُوقفت حسابات الطلاب والصفحة مفتوحة: تظهر شاشة السبب مرة واحدة بدل رسالة خطأ لكل طلب
      if (!e?.paused || state.user?.role !== 'student') throw e;
      if (!state.user.paused) { state.user.paused = { reason: e.message.replace(/^.*?السبب:\s*/, '') }; route(); }
      throw STALE;
    }
  }
  if (state.offline) throw new Error('تعذر الاتصال بقاعدة البيانات؛ تحقق من الإنترنت ثم أعد تحميل الصفحة.');
  const { method = 'GET', body } = opts;
  const res = await fetch('api' + path, {
    method, credentials: 'same-origin',
    headers: body ? { 'Content-Type': 'application/json' } : {},
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json().catch(() => null);
  // لا يوجد خادم (مثل GitHub Pages): ننتقل إلى نسخة العرض الثابتة.
  if (data === null && path === '/me') {
    if (await useSupabase()) {
      try { return await supa.supaApi(path, opts); } catch (e) { if (e?.status === 503) { state.supabase = true; throw e; } console.warn(e); state.supabase = false; }
    }
    state.offline = true; return { user: null };
  }
  if (!res.ok || data === null) throw Object.assign(new Error(data?.error || 'تعذر تنفيذ الطلب'), { errors: data?.errors, status: res.status });
  return data;
}

function toast(msg, error = false) {
  const t = document.createElement('div');
  t.className = 'toast' + (error ? ' error' : '');
  t.setAttribute('role', error ? 'alert' : 'status');
  t.textContent = msg;
  document.body.append(t);
  setTimeout(() => t.remove(), error ? 6000 : 3000);
}
// يمنع النقر المزدوج: الزر يُعطَّل حتى ينتهي الطلب (فلا يُنشأ سؤال أو نسخة مرتين)
const guard = fn => async function (e) {
  const b = e?.currentTarget;
  if (b?.dataset.busy) return;
  if (b) { b.dataset.busy = '1'; b.disabled = true; }
  try { await fn.call(this, e); } finally { if (b) { delete b.dataset.busy; b.disabled = false; } }
};

const fail = e => {
  if (e?.stale) return;
  if (e?.status === 401 && state.user) { toast('انتهت الجلسة؛ سجّل الدخول مرة أخرى', true); return signedOut(); }
  toast(e.errors?.length ? e.errors.join('، ') : e.message, true);
};

// الصلاحيات حسب الدور (roles.js)، وقاعدة البيانات تفرض الشيء نفسه في دوالها المحمية.
const can = perm => !!PERMS[state.user?.role]?.includes(perm);
const isReviewer = () => can('review');
// البنك محمي (Supabase): لا طباعة للبنك، والإجابات في صفحة كل هدف، ومفتاح الاختبار لأسئلته فقط
const protectedBank = () => state.supabase && !can('fullbank');

// ---------- المقرر المختار ----------
const $brandSub = document.getElementById('brand-sub');
const BRAND_DEFAULT = $brandSub?.textContent || '';
function showCourseLine() {
  const c = state.user?.role === 'student' ? studentHeaderCourse() : state.course;
  if ($brandSub) $brandSub.textContent = c ? courseLine(c) : BRAND_DEFAULT;
  // من صفحات الإدارة (المواد) يُدخل اختيار المقرر إليه؛ ومن داخل مقرر يبدّله وتبقى الصفحة نفسها
  renderContext({ esc, state, isOwner: can('edit'), choose: id => (state.adminView ? setCourse(id, true) : switchCourse(id)) });
  // عنوان أدوات المقرر في القائمة الجانبية يسمّي المقرر الذي تعمل عليه
  const h = document.querySelector('.nav .nav-group h6');
  if (h) h.textContent = state.course && state.user && state.user.role !== 'student' ? `المقرر: ${state.course.code}` : 'المحتوى';
}
// الطالب: مقرر المادة المختارة في تبويبات المواد (student.js)، وإلا مقرره الأول
function studentHeaderCourse() {
  const cs = state.user.courses || [];
  let sid = null; try { sid = localStorage.getItem('itqan.student.subject.v1'); } catch { /* التخزين غير متاح */ }
  return (sid && cs.find(c => !isProgram(c) && c.subjectId === sid)) || cs[0];
}
window.addEventListener('itqan-subject', () => showCourseLine());
// قائمة المقررات (مرة بعد الدخول). الخادم المحلي القديم لا يعرف المقررات: مقرر واحد من /stats.
async function ensureCourses() {
  if (!state.courses) {
    try {
      if (!state.supabase) throw 0;
      // المواد (لمبدّل السياق ورئيسية المالك). قاعدة لم تُرقَّ بعد إلى المواد: تبقى الواجهة على المقررات وحدها
      [state.courses, state.subjects] = await Promise.all([apiRaw('/courses'), apiRaw('/subjects').catch(() => [])]);
    }
    catch {
      const s = await apiRaw('/stats');
      state.courses = [{ id: s.course?.id || 1, code: s.course?.code || 'كيمياء 2-1', title: s.course?.title, grade: s.course?.grade || 'الثاني الثانوي',
        term: s.course?.term || 'الأول', status: 'ready', objectives: s.objectives?.n, questions: s.questions?.n, approved: s.questions?.approved, students: 0 }];
    }
  }
  if (!state.course) setCourse(pickCourse(state.courses, null, can('edit'))?.id, false);
}
// تغيير المقرر: كل ما يخص المقرر السابق يُمسح (البنك المحفوظ، التحديد، الاختبار قيد الإعداد)
function setCourse(id, go) {
  const c = state.courses?.find(x => x.id === id);
  if (!c) return;
  if (state.course?.id !== c.id) {
    state.course = c; bankCache = null; state.selection.clear(); resetExam();
    for (const k in bankFilter) delete bankFilter[k];
    supa?.setCourse(c.id); rememberCourse(c.id); pushRecent(c.id);
  }
  showCourseLine();
  if (go) { if (location.hash === '#/course') route(); else location.hash = '#/course'; }
}
// التبديل من مبدّل الترويسة: يتغير المقرر وتبقى الصفحة نفسها (البنك يبقى بنكًا). صفحات عنصر بعينه من المقرر السابق
// (فصل، هدف، دراسة أثر) تنتقل إلى قائمتها في المقرر الجديد.
function switchCourse(id) {
  if (state.course?.id === id) return;
  setCourse(id, false);
  const [, page, arg] = (location.hash.replace(/^#/, '') || '/').split('/');
  if (page === 'chapter' || page === 'objective') location.hash = '#/chapters';
  else if (page === 'impact' && arg) location.hash = '#/impact';
  else route();
}
// بعد إضافة مادة أو مقرر أو تغيير إسناد: تُعاد قراءة المقررات والمواد، ثم يُفتح الرابط المطلوب أو تُعاد الصفحة الحالية
async function refreshCourses(hash) {
  const cur = state.course?.id;
  state.courses = null; state.subjects = null; state.course = null;
  await ensureCourses();
  if (cur && state.courses.some(c => c.id === cur)) setCourse(cur, false);
  if (hash && location.hash !== hash) location.hash = hash; else route();
}

const OBJ_STATUS = { pending: ['بانتظار المراجعة', ''], approved: ['معتمد', 'ok'], returned: ['أُعيد للتعديل', 'bad'] };
const Q_STATUS = {
  generated: ['مسودة مولدة', 'info'], in_review: ['قيد المراجعة', 'warn'],
  needs_revision: ['يحتاج إلى تعديل', 'bad'], approved: ['معتمد علميًا وتربويًا', 'ok'],
};
const AI_STATUS_KIND = {
  'سليم ويعتمد': 'ok', 'يحتاج إلى تحسين الصياغة': 'warn', 'يحتاج إلى فصل إلى هدفين': 'warn',
  'يحتاج إلى مراجعة علمية': 'bad', 'يحتاج إلى تحقق من المصدر': 'bad',
};
const COVERAGE_KIND = { 'مغطى': 'ok', 'جزئي': 'warn', 'غير موجود': 'bad' };
const badge = (text, kind = '') => `<span class="badge ${kind}">${esc(text)}</span>`;
// المعلم والمشرف والمدير يرون حالتين فقط (قيد الاعتماد / معتمد)؛ تفاصيل سير العمل الداخلي لمالك المشروع والمراجع.
const EXT_OBJ_STATUS = { pending: ['قيد الاعتماد', ''], approved: ['معتمد', 'ok'], returned: ['قيد الاعتماد', ''] };
const EXT_Q_STATUS = { generated: ['قيد الاعتماد', 'info'], in_review: ['قيد الاعتماد', 'info'], needs_revision: ['قيد الاعتماد', 'info'], approved: ['معتمد', 'ok'] };
const internalView = () => can('review') || can('edit');
const objBadge = s => badge(...(internalView() ? OBJ_STATUS : EXT_OBJ_STATUS)[s] || [s]);
const qBadge = s => badge(...(internalView() ? Q_STATUS : EXT_Q_STATUS)[s] || [s]);

function bar(value, total, cls = '') {
  return `<div class="bar ${cls}" role="progressbar" aria-valuenow="${pct(value, total)}" aria-valuemin="0" aria-valuemax="100">
    <span style="width:${pct(value, total)}%"></span></div>`;
}

// سنة ورود السؤال في اختبار التحصيل الدراسي (أسئلة التجميعات)
const yearBadge = q => (q.examYear ? ` <span class="badge year" title="سنة ورود السؤال في اختبار التحصيل الدراسي">ورد في تحصيلي ${q.examYear}</span>` : '');
// في قسم «الاستعداد للتحصيلي» الفصل مادة (الأحياء، الكيمياء، …)
const chWord = () => (state.course?.kind === 'tahsili' ? 'المادة' : 'الفصل');
// أسئلة التحصيلي اختيار من متعدد فقط (لا مقالي فيه)
const noEssay = () => isProgram(state.course);

function stimulusTable(s) {
  if (!s) return '';
  return `<div class="table-wrap"><table class="data-table"><thead><tr>${s.headers.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead>
    <tbody>${s.rows.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
}
const list = (arr, tag = 'ul') => (arr?.length ? `<${tag}>${arr.map(x => `<li>${esc(typeof x === 'string' ? x : x.element ?? x.description)}</li>`).join('')}</${tag}>` : '');

// ---------- الترويسة والجلسة ----------
function renderUserbox() {
  setTahsiliScope(state.user?.tahsili);
  showCourseLine();
  const box = document.getElementById('userbox');
  if (state.user) {
    const u = state.user, short = shortName(u.displayName) || u.displayName || '؟';
    const shown = ['student', 'pending'].includes(u.role) ? u.displayName : staffName(u.displayName) || u.displayName;
    box.innerHTML = `<span class="avatar" aria-hidden="true">${esc(short.trim().charAt(0))}</span>
      <span class="who"><b title="${esc(u.displayName)}">${esc(shown)}</b><span>${ROLE_NAMES[state.user.role] || ''}</span></span>
      <button type="button" id="logout" title="تسجيل الخروج">${line('logout', 17)}<span>خروج</span></button>`;
    box.querySelector('#logout').onclick = async () => { state.user = null; await apiRaw('/logout', { method: 'POST' }).catch(() => {}); signedOut(); };
  } else {
    box.innerHTML = `<a class="btn" href="#/login">تسجيل الدخول</a>`;
  }
}

// ---------- الصفحات ----------
async function pageHome() {
  const s = await api('/stats');
  const o = s.objectives, q = s.questions;
  const chapters = await api('/chapters');
  const tv = tahsiliView(), tk = state.course?.kind === 'tahsili';
  $app.innerHTML = `
    <div class="hero banner${tv ? ' th-hero' : ''}">
      <div class="hero-ic">
        <img class="banner-mark" src="assets/itqan-mark.svg" alt="" width="74" height="74">
        <div>
          <span class="eyebrow">${icon('spark', 18)} إتقان · منصة بنك الأسئلة والتدريب</span>
          <h1>${esc(s.course?.title || s.course?.code || 'المقرر')}</h1>
          <p class="muted">${esc(s.course?.grade)} · الفصل الدراسي ${esc(s.course?.term)} · ${esc(s.course?.country)}</p>
          ${s.course?.id === 1 ? `<p class="small muted">بنية المقرر: ${esc(s.course?.structure_source)}<br>مصدر المحتوى: الكتاب المدرسي — كيمياء 2-1، الصف الثاني الثانوي، الفصل الدراسي الأول 1448هـ</p>` : ''}
        </div>
      </div>
      <div class="actions no-print">
        ${tv ? `<a class="btn primary" href="#/foundation">${icon('layers', 22, 'navy')}دروس التأسيس</a><a class="btn" href="#/foundation/class">إتقان طلابي</a>`
          : `<a class="btn primary" href="#/chapters">${icon('chapters', 22, 'navy')}تصفح ${tk ? 'المواد' : 'الفصول'}</a>`}
        ${can('bank') ? '<a class="btn" href="#/bank">بنك الأسئلة</a>' : ''}
        ${tv ? '' : `<a class="btn" href="${can('edit') && state.course?.subjectId && state.subjects?.length ? '#/subject/' + encodeURIComponent(state.course.subjectId) : '#/'}">${line('prev', 16)}كل المقررات</a>`}
      </div>
    </div>
    ${s.course?.status === 'preparing' ? `<p class="notice warn">هذا المقرر <b>قيد الإعداد</b> ولا يظهر لغير مالك المشروع. تُضاف أهدافه وأسئلته في مرحلة المحتوى.</p>` : ''}
    ${tv ? classroomPanel() : ''}
    <div class="grid kpi">
      ${kpi(s.chapters, tk ? 'مواد' : 'فصول', 'chapters')}${kpi(s.lessons, tk ? 'وحدات' : 'دروس', 'lessons')}${kpi(o.n, 'هدفًا تعليميًا', 'objectives')}
      ${kpi(q.mcq || 0, 'سؤال اختيار من متعدد', 'mcq')}${noEssay() ? '' : kpi(q.essay || 0, 'سؤالًا مقاليًا', 'essay')}
    </div>
    ${tv ? '' : `<section class="card course-status" style="margin-top:1rem">
      <div class="section-title">${ttl('shield', 'حالة المقرر')}${can('dashboard') ? `<a class="see-all" href="#/reports">كل المؤشرات ${line('next', 16)}</a>` : ''}</div>
      <div class="levels">
        ${progress('الأهداف المعتمدة', o.approved, o.n, 'ok')}
        ${progress('الأسئلة المعتمدة', q.approved, q.n, 'ok')}
        ${progress('أهداف اكتملت أسئلتها المعتمدة', s.coverage.approved_complete, o.n, 'ok')}
      </div>
    </section>`}
    ${tv ? '' : foundationCard()}
    <div class="section-title">${ttl('chapters', tk ? 'المواد' : 'الفصول')}<a class="see-all" href="#/chapters">عرض الكل ${line('next', 16)}</a></div>
    <div class="grid cards">${chapters.map(chapterCard).join('')}</div>`;
}
// معلم مسند له التحصيلي: يفتح «التأسيس» للعرض في الحصة ومتابعة إتقان طلابه (الدروس المعتمدة فقط)
const tahsiliTeacher = () => state.user?.role === 'viewer' && (state.courses || []).some(c => c.kind === 'tahsili');
// واجهة معلم التحصيلي: حين يكون المقرر الحالي هو التحصيلي (المسار نفسه مسموح له من أي مقرر)
const tahsiliView = () => state.user?.role === 'viewer' && state.course?.kind === 'tahsili' && !!state.supabase;
// «حصتي»: أول ما يراه معلم التحصيلي في صفحة المقرر: آخر درس عرضه، ومداخل الحصة
function classroomPanel() {
  const last = lastShown();
  return `<section class="card th-class">
    <div class="th-class-txt">${ttl('screen', `حصة التحصيلي${tahsiliScope() ? ` · ${tahsiliNames(tahsiliScope())}` : ''}`)}
      <p class="muted">اعرض دروس التأسيس المعتمدة لمادتك على الشاشة مرحلة مرحلة، ثم تابع إتقان طلابك في مفاهيمها.</p></div>
    <div class="th-class-acts">
      ${last ? `<a class="th-go primary" href="#/foundation/${encodeURIComponent(last.id)}/present"><span class="small">تابع آخر درس عرضته</span><b>${esc(last.title)}</b></a>` : ''}
      <a class="th-go" href="#/foundation"><span class="small">اختر درسًا</span><b>دروس التأسيس</b></a>
      <a class="th-go" href="#/foundation/bank"><span class="small">للعرض في الحصة</span><b>أسئلة التجميعات</b></a>
      <a class="th-go" href="#/foundation/class"><span class="small">بعد الحصة</span><b>إتقان طلابي</b></a>
      ${can('exam') ? '<a class="th-go" href="#/exam"><span class="small">من التجميعات</span><b>إنشاء اختبار</b></a>' : ''}
    </div></section>`;
}
const foundationCard = () => (state.course?.kind !== 'tahsili' || !state.supabase ? ''
  : isReviewer() ? `<section class="card fd-resume"><span>${icon('layers', 28)} <b>التأسيس</b>: دروس المفاهيم ومراجعتها واعتمادها قبل ظهورها للطلاب</span><a class="btn primary" href="#/foundation">معاينة ومراجعة ←</a></section>`
  : tahsiliTeacher() ? `<section class="card fd-resume"><span>${icon('layers', 28)} <b>التأسيس</b>: دروس المفاهيم المعتمدة للعرض في الحصة، وإتقان طلابك فيها</span><span class="actions"><a class="btn" href="#/foundation/class">إتقان طلابي</a><a class="btn primary" href="#/foundation">دروس التأسيس ←</a></span></section>` : '');
const kpi = (v, l, ic = 'reports', tone) => `<div class="card">${icon(ic, 46, tone)}<div class="value">${esc(v ?? 0)}</div><div class="label">${esc(l)}</div></div>`;
const progress = (label, v, t, cls = '') => `<div class="progress-line"><span>${esc(label)}</span>
  <span class="muted small">${v || 0} من ${t || 0} (${pct(v, t)}%)</span>${bar(v, t, cls)}</div>`;

function chapterCard(c) {
  return `<a class="card chapter-card" href="#/chapter/${c.number}">
    <div class="ch-head"><span class="ch-ic">${icon(CHAPTER_ICONS[c.number] || 'practice', 50)}<span class="chapter-num">${c.number}</span></span>
      <div><span class="ch-kicker">${chWord()} ${c.number}</span><h3>${esc(c.title)}</h3></div></div>
    ${tahsiliView() ? `<div class="meta-row">${c.questions ? badge(`${c.questions} سؤالًا من التجميعات`, 'brand') : badge('أسئلتها قيد الإعداد')}</div>` : `<div class="meta-row">${badge(`${c.lessons} دروس`)}${badge(`${c.objectives} هدفًا`)}${badge(`${c.questions} سؤالًا`, c.questions ? 'brand' : '')}</div>
    <div class="progress-line small"><span>الأهداف المعتمدة</span><span class="muted">${c.approved || 0}/${c.objectives}</span>${bar(c.approved, c.objectives, 'ok')}</div>`}
  </a>`;
}

async function pageChapters() {
  const chapters = await api('/chapters');
  $app.innerHTML = `<div class="crumbs"><a href="#/course">المقرر</a> ‹ الفصول</div>
    <div class="hero"><div class="hero-ic">${icon('chapters', 52)}<div><h1>${state.course?.kind === 'tahsili' ? 'مواد الاختبار ووحداتها' : 'فصول المقرر'}</h1><p class="muted">مرتبة وفق ملف أهداف المقرر المعتمد في المشروع.</p></div></div></div>
    ${foundationCard()}
    <div class="grid cards">${chapters.map(chapterCard).join('')}</div>`;
}

async function pageChapter(n) {
  const ch = await api('/chapters/' + n);
  $app.innerHTML = `<div class="crumbs"><a href="#/course">المقرر</a> ‹ <a href="#/chapters">الفصول</a> ‹ ${chWord()} ${ch.number}</div>
    <div class="hero"><div class="hero-ic">${icon(CHAPTER_ICONS[ch.number] || 'chapters', 52)}<div><h1>${chWord()} ${ch.number}: ${esc(ch.title)}</h1></div></div></div>
    ${ch.lessons.map(l => `
      <section class="card lesson" id="lesson-${l.number}">
        <div class="lesson-head">
          ${ttl('lessons', `${state.course?.kind === 'tahsili' ? `الوحدة ${l.number}` : `الدرس ${ch.number}-${l.number}`}: ${esc(l.title)}`, 'h2', 32)}
          <span class="meta-row">${badge(`${l.objectives.length} هدفًا`)}
            ${badge(`${l.objectives.filter(o => o.reviewStatus === 'approved').length} معتمد`, 'ok')}</span>
        </div>
        ${l.source_note ? `<p class="small muted">${esc(l.source_note)}</p>` : ''}
        <ul class="obj-list">${l.objectives.map(o => `
          <li>
            <span class="obj-code">${esc(o.code)}</span>
            <a class="obj-text" href="#/objective/${encodeURIComponent(o.code)}">${esc(o.approvedText || o.originalText)}</a>
            <span class="obj-badges">${objBadge(o.reviewStatus)}
              ${noEssay() ? (o.mcq ? badge(`${o.mcq} سؤالًا`, 'brand') : badge('لا أسئلة بعد'))
                : o.mcq + o.essay ? badge(`${o.mcq}/${o.requiredMcq} اختيار · ${o.essay}/${o.requiredEssay} مقالي`,
                o.mcq >= o.requiredMcq && o.essay >= o.requiredEssay ? 'brand' : 'warn') : badge('لا أسئلة بعد')}
              ${o.memoCoverage ? badge('الكتاب المدرسي: ' + o.memoCoverage, COVERAGE_KIND[o.memoCoverage]) : ''}</span>
          </li>`).join('')}
        </ul>
      </section>`).join('')}`;
}

// ---------- صفحة الهدف ----------
const objState = { mode: 'test', answers: {} };

// الخروج (أو انتهاء الجلسة): تُمسح كل حالة المستخدم السابق من الجهاز قبل عرض صفحة الدخول.
function signedOut() {
  resetStudentSession(); prepOpen = false; prepAt = 0; resetExam(); resetStaffState(); resetTeacherHome(); resetNotesState(); bankCache = null;
  for (const k in bankFilter) delete bankFilter[k];
  state.selection.clear();
  Object.assign(objState, { mode: 'test', answers: {} });
  if ($dlg.open) $dlg.close();
  state.user = null; state.courses = null; state.course = null; state.subjects = null; supa?.setCourse(null); showCourseLine(); renderUserbox();
  if (location.hash && location.hash !== '#/') location.hash = '#/'; else route();
}

async function pageObjective(code) {
  const data = await api('/objectives/' + encodeURIComponent(code));
  const { objective: o, supplement: s, questions } = data;
  // رابط هدف من مقرر آخر: يصبح مقرره هو المختار
  if (o.courseId && state.course && o.courseId !== state.course.id) setCourse(o.courseId, false);
  if (!data.answersIncluded && objState.mode === 'review') objState.mode = 'test';
  const mcq = questions.filter(q => q.type === 'mcq'), essay = questions.filter(q => q.type === 'essay');
  const active = q => !q.excluded;
  const idx = data.lessonNav.indexOf(o.code);
  $app.innerHTML = `
    <div class="crumbs"><a href="#/course">المقرر</a> ‹ <a href="#/chapter/${o.chapter.number}">${chWord()} ${o.chapter.number}: ${esc(o.chapter.title)}</a>
      ‹ <a href="#/chapter/${o.chapter.number}">الدرس ${o.chapter.number}-${o.lesson.number}: ${esc(o.lesson.title)}</a></div>
    <div class="print-only"><h2>${esc(o.chapter.title)} — ${esc(o.lesson.title)}</h2></div>
    <div class="hero">
      <div><span class="obj-code">${esc(o.code)}${o.originalCode ? ` (سابقًا ${esc(o.originalCode)})` : ''}</span>
        <h1>${esc(o.approvedText || o.proposedText || o.originalText)}</h1>
        <div class="meta-row">${objBadge(o.reviewStatus)}${o.thinkingLevel ? badge('مستوى التفكير: ' + o.thinkingLevel, 'brand') : ''}
          ${o.memoCoverage ? badge('تغطية الكتاب المدرسي: ' + o.memoCoverage, COVERAGE_KIND[o.memoCoverage]) : ''}</div></div>
      <div class="actions no-print">
        ${idx > 0 ? `<a class="btn" href="#/objective/${data.lessonNav[idx - 1]}">→ الهدف السابق</a>` : ''}
        ${idx < data.lessonNav.length - 1 ? `<a class="btn" href="#/objective/${data.lessonNav[idx + 1]}">الهدف التالي ←</a>` : ''}
      </div>
    </div>

    <section class="card no-print">
      ${ttl('objectives', 'معلومات الهدف')}
      <div class="text-compare">
        ${internalView() ? `<div class="text-box"><h4>نص الهدف الأصلي (من ملف الأهداف)</h4>${esc(o.originalText)}</div>
        <div class="text-box"><h4>الصياغة المقترحة (مراجعة آلية — غير معتمدة)</h4>${esc(o.proposedText || '—')}
          ${o.splitInto.length ? `<div class="small" style="margin-top:.35rem"><strong>أهداف مقترحة بالفصل:</strong>${list(o.splitInto)}</div>` : ''}</div>` : ''}
        <div class="text-box"><h4>${internalView() ? 'الصياغة المعتمدة' : 'نص الهدف'}</h4>${o.approvedText ? esc(o.approvedText) : `<span class="muted">${internalView() ? 'لم تُعتمد بعد' : 'قيد الاعتماد'}</span>`}</div>
      </div>
      <dl class="kv" style="margin-top:.85rem">
        <dt>الفصل والدرس</dt><dd>${esc(o.chapter.title)} ‹ ${esc(o.lesson.title)}</dd>
        ${internalView() ? `<dt>حالة المراجعة الآلية</dt><dd>${o.aiReviewStatus ? badge(o.aiReviewStatus, AI_STATUS_KIND[o.aiReviewStatus]) : '—'}
          ${o.revisionType ? `<span class="small muted"> · نوع التعديل: ${esc(o.revisionType)}</span>` : ''}</dd>
        ${o.revisionReason ? `<dt>سبب التعديل</dt><dd>${esc(o.revisionReason)}</dd>` : ''}` : ''}
        <dt>مستوى التفكير</dt><dd>${esc(o.thinkingLevel || '—')}</dd>
        <dt>نوع المعرفة</dt><dd>${esc(o.knowledgeType || '—')}</dd>
        <dt>المفاهيم المرتبطة</dt><dd>${o.concepts.map(c => badge(c)).join(' ') || '—'}</dd>
        <dt>المرجع في الكتاب المدرسي</dt><dd>${o.memoNote ? esc(cleanRef(o.memoNote)) : '—'}</dd>
        ${o.duplicateOf ? `<dt>تكرار</dt><dd>${badge('مكرر للهدف ' + o.duplicateOf, 'warn')}</dd>` : ''}
      </dl>
      ${isReviewer() ? reviewPanel(o) : ''}
    </section>

    ${s ? supplementCard(s) : ''}

    <section class="card" id="mcq-section">
      <div class="section-title" style="margin-top:0">
        ${ttl('mcq', `أسئلة الاختيار من متعدد <span class="muted small">(${mcq.filter(active).length} من ${o.requiredMcq} مطلوبة)</span>`)}
        <div class="actions no-print">
          <div class="seg" role="group" aria-label="نمط العرض">
            ${modeBtn('test', 'وضع الاختبار')}${modeBtn('practice', 'تدريب فوري')}${data.answersIncluded ? modeBtn('review', 'وضع المراجعة') : ''}
          </div>
          ${protectedBank() ? '' : `<button type="button" data-print="student">${line('print', 17)}طباعة دون حلول</button>
          ${data.answersIncluded ? `<button type="button" data-print="teacher">${line('print', 17)}طباعة مع الحلول</button>` : ''}`}
          ${can('edit') ? `<button type="button" class="primary" data-add="mcq">+ سؤال اختيار</button>` : ''}
        </div>
      </div>
      ${modeHint(data.answersIncluded)}
      <div id="mcq-list">${mcq.length ? mcq.map(q => mcqCard(q, data.answersIncluded)).join('') : '<div class="empty">لا توجد أسئلة اختيار لهذا الهدف بعد.</div>'}</div>
      ${objState.mode === 'test' && mcq.length ? `<div class="actions no-print" style="margin-top:.8rem"><button type="button" class="primary" id="finish-test">إنهاء الاختبار وعرض النتيجة</button><span id="test-result"></span></div>` : ''}
    </section>

    ${noEssay() ? '' : `<section class="card" id="essay-section">
      <div class="section-title" style="margin-top:0">
        ${ttl('essay', `الأسئلة المقالية <span class="muted small">(${essay.filter(active).length} من ${o.requiredEssay} مطلوبة)</span>`)}
        ${can('edit') ? `<button type="button" class="primary no-print" data-add="essay">+ سؤال مقالي</button>` : ''}
      </div>
      ${essay.length ? essay.map(q => essayCard(q, data.answersIncluded)).join('') : '<div class="empty">لا توجد أسئلة مقالية لهذا الهدف بعد.</div>'}
    </section>`}
    ${can('notes') && state.supabase ? '<section class="card no-print" id="notes-card"></section>' : ''}`;
  bindObjective(o, questions, s);
  if (can('notes') && state.supabase) notesCard(nctx(), document.getElementById('notes-card'), o, questions, s);
}

const modeBtn = (m, label) => `<button type="button" class="${objState.mode === m ? 'on' : ''}" data-mode="${m}">${label}</button>`;
function modeHint(answers) {
  const t = {
    test: 'وضع الاختبار: لا تظهر الإجابات الصحيحة؛ اختر إجاباتك ثم اضغط «إنهاء الاختبار».',
    practice: 'التدريب الفوري: تظهر التغذية الراجعة مباشرة بعد اختيار كل إجابة.',
    review: 'وضع المراجعة: تظهر الإجابات والتفسيرات وأدوات المراجعة.',
  };
  return `<p class="notice info no-print">${t[objState.mode]}${!answers ? (state.user ? ' الإجابات لا تُعرض هنا لحسابك؛ يصلك مفتاح الإجابة مع كل اختبار تنشئه من «منشئ الاختبارات».'
    : ' الإجابات النموذجية للأسئلة المقالية تظهر للمعلمين والمراجعين بعد تسجيل الدخول.') : ''}</p>`;
}

function reviewPanel(o) {
  const owner = can('edit');
  return `<div class="card review-panel">
    ${ttl('shield', 'مراجعة الهدف واعتماده', 'h3', 28)}
    ${owner ? `<div class="field"><label for="approved-text">الصياغة التي ستُعتمد</label>
      <textarea dir="auto" id="approved-text">${esc(o.approvedText || o.proposedText || o.originalText)}</textarea></div>
    <div class="form-grid">
      <div class="field"><label for="req-mcq">عدد أسئلة الاختيار المطلوب</label><input id="req-mcq" type="number" min="0" max="30" value="${o.requiredMcq}"></div>
      ${noEssay() ? '' : `<div class="field"><label for="req-essay">عدد الأسئلة المقالية المطلوب</label><input id="req-essay" type="number" min="0" max="30" value="${o.requiredEssay}"></div>`}
    </div>` : `<p class="small muted">يُعتمد الهدف بصياغته الحالية. لاقتراح صياغة أخرى اكتب «ملاحظة» في أسفل الصفحة، ويطّلع عليها مالك المشروع.</p>`}
    <div class="field"><label for="review-note">سبب القرار (إلزامي عند الإعادة)</label><textarea dir="auto" id="review-note"></textarea></div>
    <div class="actions">
      <button type="button" class="ok" data-review="approve">اعتماد الهدف</button>
      <button type="button" class="danger" data-review="return">إعادة للتعديل</button>
      <button type="button" data-review="reset">إلغاء الاعتماد</button>
      ${owner ? '<button type="button" id="save-counts">حفظ الأعداد المطلوبة</button>' : ''}
    </div></div>`;
}

function supplementCard(s) {
  return `<section class="card no-print">
    <div class="section-title" style="margin-top:0">${ttl('spark', 'المحتوى العلمي المكمّل')}
      <span class="meta-row">${objBadge(s.reviewStatus)}${internalView() ? badge(s.confidence === 'high' ? 'ثقة مرتفعة' : 'يحتاج تحققًا من الصياغة', s.confidence === 'high' ? 'brand' : 'warn') : ''}</span></div>
    ${internalView()
      ? '<p class="notice">هذا المحتوى أكمله الوكيل التربوي (ذكاء اصطناعي) لأن الكتاب المدرسي تركته فراغًا أو لم تتناوله؛ <strong>ليس من نص الكتاب المدرسي</strong> ولا يُعد معتمدًا حتى يعتمده مراجع.</p>'
      : '<p class="notice">محتوى مكمّل لما لم يتناوله الكتاب المدرسي بما يكفي؛ <strong>ليس من نص الكتاب المدرسي</strong>.</p>'}
    ${s.memoBasis ? `<p><strong>ما يقدمه الكتاب المدرسي:</strong> ${esc(cleanRef(s.memoBasis))}</p>` : ''}
    <p id="sup-text">${esc(cleanRef(s.supplement))}</p>
    ${s.keyPoints.length ? `<h3>نقاط أساسية</h3>${list(s.keyPoints)}` : ''}
    ${s.misconceptions.length ? `<h3>تصورات خاطئة شائعة</h3>${list(s.misconceptions)}` : ''}
    ${s.scientificNotes ? `<p class="small muted"><strong>ملاحظات علمية:</strong> ${esc(cleanRef(s.scientificNotes))}</p>` : ''}
    ${isReviewer() ? `<div class="actions">
      <button type="button" class="ok" data-sup="approve">اعتماد المحتوى</button>
      ${can('edit') ? '<button type="button" data-sup="edit">تعديل</button>' : ''}
      <button type="button" class="danger" data-sup="return">إعادة للمراجعة</button></div>` : ''}
  </section>`;
}

function qMeta(q) {
  return `<span class="meta-row">${qBadge(q.status)}${q.thinkingLevel ? badge(q.thinkingLevel) : ''}${q.difficulty ? badge(q.difficulty) : ''}
    ${q.questionKind ? badge(q.questionKind) : ''}${q.excluded ? badge('مستبعد', 'bad') : ''}</span>`;
}

function mcqCard(q, answers) {
  const mode = objState.mode, chosen = objState.answers[q.id];
  const showKey = mode === 'review' && answers;
  const opts = q.options.map((op, i) => {
    let cls = 'opt';
    if (showKey && i === q.correctIndex) cls += ' correct';
    if (chosen?.checked) { if (i === chosen.correctIndex) cls += ' correct'; else if (i === chosen.choice) cls += ' wrong'; }
    else if (chosen && chosen.choice === i) cls += ' selected';
    const inner = `<span class="letter">${LETTERS[i]})</span><span>${esc(op)}</span>`;
    return mode === 'review' ? `<li class="${cls}">${inner}</li>`
      : `<li><button type="button" class="${cls}" data-choose="${q.id}:${i}" aria-pressed="${chosen?.choice === i}">${inner}</button></li>`;
  }).join('');
  // الحل يُطبع في نسخة المعلم فقط (يُخفى في نسخة الطالب عبر CSS)
  const key = answers ? `<div class="answer ${showKey ? '' : 'print-only'}">
      <h4>الإجابة الصحيحة: ${LETTERS[q.correctIndex]}) ${esc(q.options[q.correctIndex])}</h4>
      <div>${esc(q.explanation)}</div>
      ${q.distractorNotes?.some(Boolean) ? `<h4>سبب خطأ البدائل الأخرى</h4><ul>${q.distractorNotes.map((n, i) => n ? `<li>${LETTERS[i]}) ${esc(n)}</li>` : '').join('')}</ul>` : ''}
      ${q.sourceRef ? `<div class="small muted">المرجع: ${esc(cleanRef(q.sourceRef))}</div>` : ''}
    </div>` : '';
  const feedback = chosen?.checked && mode === 'practice' ? `<div class="notice ${chosen.correct ? 'ok' : 'bad'}" style="margin-top:.5rem">
      ${chosen.correct ? 'إجابة صحيحة.' : `إجابة غير صحيحة؛ الصحيحة (${LETTERS[chosen.correctIndex]}).`} ${esc(chosen.explanation)}
      ${!chosen.correct && chosen.distractorNote ? `<div class="small">${esc(chosen.distractorNote)}</div>` : ''}</div>` : '';
  return `<article class="q ${q.excluded ? 'excluded' : ''}" id="q-${q.id}">
    <div class="q-head"><span class="q-num">سؤال ${q.number}</span>${yearBadge(q)}${mode === 'review' ? qMeta(q) : ''}</div>
    <div class="q-stem">${stemHtml(q.stem, esc)}</div>${stimulusTable(q.stimulus)}${qImages(q.images)}
    <ol class="opts">${opts}</ol>${feedback}${key}
    ${showKey ? reviewTools(q) : ''}
  </article>`;
}

function essayCard(q, answers) {
  const body = answers ? `<details class="answer-wrap" ${objState.mode === 'review' ? 'open' : ''}><summary class="no-print btn" style="margin-top:.5rem">الإجابة النموذجية وسلم التصحيح</summary>
    <div class="answer">
      <h4>الإجابة النموذجية</h4><div>${esc(q.modelAnswer)}</div>
      ${q.answerElements?.length ? `<h4>عناصر الإجابة الأساسية</h4>${list(q.answerElements)}` : ''}
      ${q.solutionSteps?.length ? `<h4>خطوات الحل</h4>${list(q.solutionSteps, 'ol')}` : ''}
      ${q.marks?.length ? `<h4>توزيع الدرجات (${q.marks.reduce((a, m) => a + Number(m.marks || 0), 0)} درجات)</h4>
        <ul>${q.marks.map(m => `<li>${esc(m.element)}: ${esc(m.marks)}</li>`).join('')}</ul>` : ''}
      ${q.rubric?.length ? `<h4>سلم التصحيح</h4><div class="table-wrap"><table class="data-table"><tbody>
        ${q.rubric.map(r => `<tr><th>${esc(r.level)}</th><td>${esc(r.description)}</td></tr>`).join('')}</tbody></table></div>` : ''}
      ${q.commonErrors?.length ? `<h4>أخطاء علمية شائعة ينبغي الانتباه إليها</h4>${list(q.commonErrors)}` : ''}
      ${q.sourceRef ? `<div class="small muted">المرجع: ${esc(cleanRef(q.sourceRef))}</div>` : ''}
    </div></details>` : '';
  return `<article class="q ${q.excluded ? 'excluded' : ''}" id="q-${q.id}">
    <div class="q-head"><span class="q-num">سؤال مقالي ${q.number}</span>${yearBadge(q)}${answers ? qMeta(q) : ''}</div>
    <div class="q-stem">${stemHtml(q.stem, esc)}</div>${stimulusTable(q.stimulus)}${qImages(q.images)}${body}
    ${objState.mode === 'review' && answers ? reviewTools(q) : ''}
  </article>`;
}

function reviewTools(q) {
  const ac = q.autoCheck;
  return `<details class="no-print" style="margin-top:.5rem"><summary class="small muted">التحقق الآلي ${ac ? (ac.passed ? '— اجتاز' : '— يوجد تنبيهات') : ''} وملاحظات المراجع</summary>
      ${ac ? `<ul class="checks">${ac.checks.map(c => `<li class="${c.ok ? '' : 'fail'}">${esc(c.label)}</li>`).join('')}</ul>
      <p class="small muted">التحقق الآلي يفحص البنية فقط ولا يُعد مراجعة علمية بشرية.</p>` : ''}
      ${q.reviewerNotes ? `<p class="small"><strong>ملاحظات المراجع:</strong> ${esc(q.reviewerNotes)}</p>` : ''}
    </details>
    ${isReviewer() ? `<div class="q-tools">
      <button type="button" class="ok" data-qstatus="${q.id}:approved">اعتماد</button>
      <button type="button" data-qstatus="${q.id}:in_review">قيد المراجعة</button>
      <button type="button" class="danger" data-qstatus="${q.id}:needs_revision">يحتاج إلى تعديل</button>
      ${can('notes') && state.supabase ? `<button type="button" data-qnote="${q.id}">${line('plus', 15)}ملاحظة</button>` : ''}
      ${can('edit') ? `<button type="button" data-qedit="${q.id}">تعديل</button>
      <button type="button" data-qdup="${q.id}">نسخ</button>
      <button type="button" data-qexclude="${q.id}:${q.excluded ? 0 : 1}">${q.excluded ? 'إرجاع' : 'استبعاد'}</button>` : ''}
      <button type="button" data-qhist="${q.id}">سجل التعديلات</button>
    </div>` : ''}`;
}

function bindObjective(o, questions, s) {
  const reload = () => pageObjective(o.code).catch(fail);
  $app.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { objState.mode = b.dataset.mode; objState.answers = {}; reload(); });
  $app.querySelectorAll('[data-print]').forEach(b => b.onclick = () => printAs(b.dataset.print));
  $app.querySelectorAll('[data-choose]').forEach(b => b.onclick = async () => {
    const [id, i] = b.dataset.choose.split(':').map(Number);
    if (objState.answers[id]?.checked) return;
    if (objState.mode === 'practice') {
      try { objState.answers[id] = { choice: i, checked: true, ...(await api(`/questions/${id}/check`, { method: 'POST', body: { choice: i } })) }; }
      catch (e) { return fail(e); }
    } else objState.answers[id] = { choice: i };
    reload();
  });
  const finish = document.getElementById('finish-test');
  if (finish) finish.onclick = async () => {
    const mcq = questions.filter(q => q.type === 'mcq' && !q.excluded);
    let right = 0;
    try {
      for (const q of mcq) {
        const a = objState.answers[q.id];
        if (!a) continue;
        const r = await api(`/questions/${q.id}/check`, { method: 'POST', body: { choice: a.choice } });
        objState.answers[q.id] = { ...a, ...r, checked: true };
        if (r.correct) right++;
      }
    } catch (e) { return fail(e); }
    objState.mode = 'practice';
    await reload();
    toast(`النتيجة: ${right} من ${mcq.length}`);
  };
  $app.querySelectorAll('[data-review]').forEach(b => b.onclick = guard(async () => {
    try {
      await api(`/objectives/${o.code}/review`, { method: 'POST', body: {
        action: b.dataset.review, approved_text: document.getElementById('approved-text')?.value ?? null, note: document.getElementById('review-note').value } });
      toast('تم حفظ قرار المراجعة'); reload();
    } catch (e) { fail(e); }
  }));
  const sc = document.getElementById('save-counts');
  if (sc) sc.onclick = guard(async () => {
    try {
      await api(`/objectives/${o.code}`, { method: 'PATCH', body: {
        required_mcq: Number(document.getElementById('req-mcq').value), required_essay: noEssay() ? 0 : Number(document.getElementById('req-essay').value) } });
      toast('تم حفظ الأعداد المطلوبة'); reload();
    } catch (e) { fail(e); }
  });
  $app.querySelectorAll('[data-sup]').forEach(b => b.onclick = guard(async () => {
    const action = b.dataset.sup;
    if (action === 'edit') return editSupplement(o.code, s?.supplement || '', reload);
    let note = '';
    if (action === 'return') { note = prompt('سبب الإعادة للمراجعة:') || ''; if (!note.trim()) return; }
    try { await api(`/objectives/${o.code}/supplement-review`, { method: 'POST', body: { action, note } }); toast('تم الحفظ'); reload(); }
    catch (e) { fail(e); }
  }));
  $app.querySelectorAll('[data-qstatus]').forEach(b => b.onclick = guard(async () => {
    const [id, status] = b.dataset.qstatus.split(':');
    let note = null;
    if (status === 'needs_revision') { note = prompt('ما المطلوب تعديله؟') || ''; if (!note.trim()) return; }
    try { await api(`/questions/${id}/status`, { method: 'POST', body: { status, note } }); toast('تم تحديث حالة السؤال'); reload(); }
    catch (e) { fail(e); }
  }));
  $app.querySelectorAll('[data-qexclude]').forEach(b => b.onclick = guard(async () => {
    const [id, ex] = b.dataset.qexclude.split(':').map(Number);
    let note = '';
    if (ex) { note = prompt('سبب الاستبعاد (يُحفظ في سجل التعديلات):') || ''; if (!note.trim()) return; }
    try { await api(`/questions/${id}/exclude`, { method: 'POST', body: { excluded: !!ex, note } }); reload(); } catch (e) { fail(e); }
  }));
  $app.querySelectorAll('[data-qdup]').forEach(b => b.onclick = guard(async () => {
    try { await api(`/questions/${b.dataset.qdup}/duplicate`, { method: 'POST' }); toast('أُنشئت نسخة من السؤال'); reload(); } catch (e) { fail(e); }
  }));
  $app.querySelectorAll('[data-qedit]').forEach(b => b.onclick = () => {
    const q = questions.find(x => x.id === Number(b.dataset.qedit));
    openEditor(q.type, q, async body => { await api(`/questions/${q.id}`, { method: 'PATCH', body }); }, reload);
  });
  $app.querySelectorAll('[data-add]').forEach(b => b.onclick = () =>
    openEditor(b.dataset.add, null, async body => { await api(`/objectives/${o.code}/questions`, { method: 'POST', body: { ...body, type: b.dataset.add } }); }, reload,
      // سؤال جديد بعدد بدائل أسئلة الهدف نفسه (كيمياء 3 أربعة، وكيمياء 2-1 ثلاثة)
      Math.max(3, ...questions.filter(x => x.type === 'mcq').map(x => x.options.length))));
  $app.querySelectorAll('[data-qhist]').forEach(b => b.onclick = () => showHistory(Number(b.dataset.qhist)));
  $app.querySelectorAll('[data-qnote]').forEach(b => b.onclick = () => {
    const q = questions.find(x => x.id === Number(b.dataset.qnote));
    noteDialog(nctx(), { code: o.code, entity: 'question', question: q }, reload);
  });
}
// سياق صفحات الملاحظات ولوحة المؤشرات
const nctx = () => ({ api, esc, fail, toast, $app, state, can, dialog, guard, badge, ttl, course: state.course, done: () => route() });

function printAs(kind) {
  document.body.classList.remove('print-student', 'print-teacher');
  document.body.classList.add('print-' + kind);
  window.print();
}

// ---------- النوافذ ----------
function dialog(title, body, buttons) {
  $dlg.innerHTML = `<div class="dlg-head"><h2 style="margin:0">${esc(title)}</h2><button type="button" data-close aria-label="إغلاق">${line('close', 18)}</button></div>
    <div class="dlg-body">${body}</div><div class="dlg-foot">${buttons}<button type="button" data-close>إغلاق</button></div>`;
  $dlg.querySelectorAll('[data-close]').forEach(b => b.onclick = () => $dlg.close());
  $dlg.showModal();
  return $dlg;
}

function editSupplement(code, text, done) {
  const d = dialog('تعديل المحتوى المكمّل', `<label for="sup-edit">النص</label><textarea dir="auto" id="sup-edit" style="min-height:12rem">${escRaw(text)}</textarea>
    <label for="sup-note" style="margin-top:.6rem">ملاحظة التعديل</label><input dir="auto" id="sup-note">`,
  `<button type="button" class="primary" id="sup-save">حفظ (يبقى بانتظار الاعتماد)</button>`);
  d.querySelector('#sup-save').onclick = guard(async () => {
    try {
      await api(`/objectives/${code}/supplement-review`, { method: 'POST', body: {
        action: 'reset', supplement: d.querySelector('#sup-edit').value, note: d.querySelector('#sup-note').value } });
      d.close(); toast('تم حفظ التعديل'); done();
    } catch (e) { fail(e); }
  });
}

const LEVEL_OPTS = ['تذكر', 'فهم', 'تطبيق', 'تحليل', 'تقويم', 'إبداع'];
const sel = (id, opts, v) => `<select id="${id}"><option value="">—</option>${opts.map(o => `<option ${o === v ? 'selected' : ''}>${o}</option>`).join('')}</select>`;
const lines = a => (a || []).map(x => typeof x === 'string' ? x : '').join('\n');
const pairs = (a, k1, k2) => (a || []).map(x => `${x[k1]} | ${x[k2]}`).join('\n');
const parseLines = v => v.split('\n').map(s => s.trim()).filter(Boolean);
const parsePairs = (v, k1, k2, num) => parseLines(v).map(l => {
  const [a, ...b] = l.split('|');
  return { [k1]: a.trim(), [k2]: num ? Number(b.join('|').trim()) : b.join('|').trim() };
});

// nOpts: عدد بدائل السؤال الجديد (حسب أسئلة الهدف نفسه)؛ ويمكن تغييره في النافذة
function openEditor(type, q, save, done, nOpts = 3) {
  q = q || { options: Array(nOpts).fill(''), correctIndex: 0 };
  const opts4 = [...q.options, '', '', '', ''].slice(0, 4);
  const common = `
    <div class="field"><label for="e-stem">نص السؤال</label><textarea dir="auto" id="e-stem">${escRaw(q.stem)}</textarea>
      <p class="small muted">للرموز الرياضية اكتب الصيغة بين علامتي <span dir="ltr">$</span>، مثل <span dir="ltr" data-no-math>$x^2 + \\frac{1}{2}$</span>، أو بين <span dir="ltr">$$</span> و<span dir="ltr">$$</span> لصيغة في سطر مستقل.</p>
      <div class="e-preview" id="e-prev" aria-live="polite" hidden></div></div>
    <div class="field"><span class="label">صور السؤال <span class="small muted">(حتى ${MAX_IMAGES} صور، 1 ميغابايت للصورة)</span></span>
      <div class="e-imgs" id="e-imgs"></div>
      <div class="e-img-add">
        ${state.supabase ? `<label class="btn" for="e-img-file">رفع صورة</label><input type="file" id="e-img-file" accept="image/png,image/jpeg,image/webp,image/gif" hidden>` : ''}
        <input dir="ltr" id="e-img-path" placeholder="أو مسار من الموقع: qimg/…">
        <button type="button" id="e-img-addpath">إضافة المسار</button>
      </div></div>
    <div class="form-grid">
      <div class="field"><label for="e-level">مستوى التفكير</label>${sel('e-level', LEVEL_OPTS, q.thinkingLevel)}</div>
      <div class="field"><label for="e-diff">درجة الصعوبة</label>${sel('e-diff', ['سهل', 'متوسط', 'صعب'], q.difficulty)}</div>
      <div class="field"><label for="e-kind">نوع السؤال</label><input dir="auto" id="e-kind" value="${escRaw(q.questionKind)}"></div>
      <div class="field"><label for="e-src">المرجع</label><input dir="auto" id="e-src" value="${escRaw(q.sourceRef)}"></div>
      ${state.course?.kind === 'tahsili' || q.examYear ? `<div class="field"><label for="e-year">سنة الورود في التحصيلي <span class="small muted">(فارغة إن لم تُعرف)</span></label><input dir="ltr" id="e-year" type="number" min="2000" max="2100" value="${q.examYear ?? ''}"></div>` : ''}
    </div>`;
  const mcq = `<div class="field"><label for="e-n">عدد البدائل</label>
      <select id="e-n"><option value="3" ${q.options.length !== 4 ? 'selected' : ''}>ثلاثة (أ ب ج)</option><option value="4" ${q.options.length === 4 ? 'selected' : ''}>أربعة (أ ب ج د)</option></select></div>
    ${opts4.map((op, i) => `
      <div class="field" data-optfield="${i}"><label for="e-opt${i}">البديل ${LETTERS[i]} ${i === q.correctIndex ? '(الصحيح حاليًا)' : ''}</label>
        <input dir="auto" id="e-opt${i}" value="${escRaw(op)}"></div>`).join('')}
    <div class="field"><label for="e-correct">الإجابة الصحيحة</label>
      <select id="e-correct">${LETTERS.map((l, i) => `<option value="${i}" ${i === q.correctIndex ? 'selected' : ''}>${l}</option>`).join('')}</select></div>
    <div class="field"><label for="e-expl">تفسير الإجابة الصحيحة</label><textarea dir="auto" id="e-expl">${escRaw(q.explanation)}</textarea></div>
    <div class="field"><label for="e-dist">سبب خطأ البدائل (سطر لكل بديل بالترتيب، واترك سطر الصحيح فارغًا)</label>
      <textarea dir="auto" id="e-dist">${escRaw((q.distractorNotes || q.options.map(() => '')).join('\n'))}</textarea></div>`;
  const essay = `
    <div class="field"><label for="e-model">الإجابة النموذجية</label><textarea dir="auto" id="e-model" style="min-height:7rem">${escRaw(q.modelAnswer)}</textarea></div>
    <div class="field"><label for="e-elems">عناصر الإجابة (سطر لكل عنصر)</label><textarea dir="auto" id="e-elems">${escRaw(lines(q.answerElements))}</textarea></div>
    <div class="field"><label for="e-steps">خطوات الحل (سطر لكل خطوة)</label><textarea dir="auto" id="e-steps">${escRaw(lines(q.solutionSteps))}</textarea></div>
    <div class="field"><label for="e-marks">توزيع الدرجات (العنصر | الدرجة)</label><textarea dir="auto" id="e-marks">${escRaw(pairs(q.marks, 'element', 'marks'))}</textarea></div>
    <div class="field"><label for="e-rubric">سلم التصحيح (المستوى | الوصف)</label><textarea dir="auto" id="e-rubric">${escRaw(pairs(q.rubric, 'level', 'description'))}</textarea></div>
    <div class="field"><label for="e-errors">الأخطاء الشائعة (سطر لكل خطأ)</label><textarea dir="auto" id="e-errors">${escRaw(lines(q.commonErrors))}</textarea></div>`;
  const d = dialog(q.id ? `تعديل السؤال ${q.number}` : (type === 'mcq' ? 'سؤال اختيار جديد' : 'سؤال مقالي جديد'),
    `${q.stimulus ? '<p class="notice info">جدول البيانات المرفق بالسؤال يبقى كما هو.</p>' : ''}${common}${type === 'mcq' ? mcq : essay}
     <p class="small muted">أي تعديل على سؤال معتمد يعيده إلى «قيد المراجعة»، ويُحفظ الإصدار السابق في سجل التعديلات.</p>`,
    `<button type="button" class="primary" id="e-save">حفظ</button>`);
  // البديل «د» وخيار الإجابة «د» يظهران فقط مع أربعة بدائل
  const syncN = () => {
    const n = Number(d.querySelector('#e-n')?.value || 3);
    d.querySelectorAll('[data-optfield]').forEach(f => { f.hidden = Number(f.dataset.optfield) >= n; });
    d.querySelectorAll('#e-correct option').forEach(o => { o.hidden = o.disabled = Number(o.value) >= n; });
    const c = d.querySelector('#e-correct'); if (c && Number(c.value) >= n) c.value = '0';
  };
  if (type === 'mcq') { d.querySelector('#e-n').onchange = syncN; syncN(); }
  // معاينة الصيغ الرياضية أثناء الكتابة (يرسمها math.js)
  const prev = d.querySelector('#e-prev'), stemEl = d.querySelector('#e-stem');
  const syncPrev = () => { prev.hidden = !stemEl.value.includes('$'); prev.textContent = stemEl.value; };
  stemEl.addEventListener('input', syncPrev); syncPrev();
  // الصور: تعديلها محلي حتى «حفظ»
  const imgs = (q.images || []).map(im => ({ src: im.src, alt: im.alt || '' }));
  const imgBox = d.querySelector('#e-imgs');
  const drawImgs = () => {
    imgBox.innerHTML = imgs.length ? imgs.map((im, i) => `<div class="e-img"><img src="${escRaw(im.src)}" alt="">
      <input dir="auto" data-alt="${i}" value="${escRaw(im.alt)}" placeholder="وصف الصورة (يظهر تحتها ويقرؤه قارئ الشاشة)" maxlength="200">
      <button type="button" class="danger" data-rm="${i}">حذف</button></div>`).join('') : '<p class="small muted">لا توجد صور.</p>';
    imgBox.querySelectorAll('[data-alt]').forEach(x => { x.oninput = () => { imgs[x.dataset.alt].alt = x.value; }; });
    imgBox.querySelectorAll('[data-rm]').forEach(b => { b.onclick = () => { imgs.splice(Number(b.dataset.rm), 1); drawImgs(); }; });
  };
  const addImg = src => {
    if (imgs.length >= MAX_IMAGES) return toast(`الصور ${MAX_IMAGES} على الأكثر`, true);
    if (!okImage({ src })) return toast('مسار غير مسموح: من مجلد qimg/ في الموقع، أو صورة مرفوعة', true);
    imgs.push({ src, alt: '' }); drawImgs();
  };
  drawImgs();
  d.querySelector('#e-img-addpath').onclick = () => { const x = d.querySelector('#e-img-path'); addImg(x.value.trim()); if (imgs.some(im => im.src === x.value.trim())) x.value = ''; };
  const file = d.querySelector('#e-img-file');
  if (file) file.onchange = guard(async () => {
    const f = file.files[0]; file.value = '';
    if (!f) return;
    if (imgs.length >= MAX_IMAGES) return toast(`الصور ${MAX_IMAGES} على الأكثر`, true);
    try { toast('جارٍ رفع الصورة…'); addImg(await supa.uploadQuestionImage(f)); } catch (e) { fail(e); }
  });
  const v = id => d.querySelector('#' + id).value;
  d.querySelector('#e-save').onclick = guard(async () => {
    const body = { stem: v('e-stem'), thinking_level: v('e-level') || null, difficulty: v('e-diff') || null,
      question_kind: v('e-kind'), source_ref: v('e-src'), stimulus: q.stimulus || null, images: imgs,
      ...(d.querySelector('#e-year') ? { exam_year: v('e-year') } : {}) };
    if (type === 'mcq') {
      const idx = [...Array(Number(v('e-n'))).keys()];
      Object.assign(body, { options: idx.map(i => v('e-opt' + i)), correct_index: Number(v('e-correct')),
        explanation: v('e-expl'), distractor_notes: idx.map(i => v('e-dist').split('\n')[i] || '') });
    }
    else Object.assign(body, { model_answer: v('e-model'), answer_elements: parseLines(v('e-elems')), solution_steps: parseLines(v('e-steps')),
      marks: parsePairs(v('e-marks'), 'element', 'marks', true), rubric: parsePairs(v('e-rubric'), 'level', 'description'), common_errors: parseLines(v('e-errors')) });
    try { await save(body); d.close(); toast('تم الحفظ'); done(); } catch (e) { fail(e); }
  });
}

async function showHistory(id) {
  try {
    const rows = await api(`/questions/${id}/revisions`);
    const names = { create: 'إنشاء', edit: 'تعديل', status: 'تغيير الحالة', exclude: 'استبعاد', restore: 'إرجاع', duplicate: 'نسخ' };
    dialog('سجل تعديلات السؤال', rows.length ? `<div class="table-wrap"><table class="list"><thead><tr><th>التاريخ</th><th>المستخدم</th><th>الإجراء</th><th>ملاحظة</th></tr></thead>
      <tbody>${rows.map(r => `<tr><td class="ltr">${esc(r.at)}</td><td>${esc(r.user || 'النظام')}</td><td>${esc(names[r.action] || r.action)}
      ${r.action === 'status' ? `: ${esc(Q_STATUS[r.after_json?.status]?.[0] || '')}` : ''}</td><td>${esc(r.note || '')}</td></tr>`).join('')}</tbody></table></div>`
      : '<div class="empty">لا توجد تعديلات مسجلة؛ السؤال على حالته المولدة.</div>', '');
  } catch (e) { fail(e); }
}

// ---------- بنك الأسئلة ----------
const bankFilter = {};
const BANK_CHUNK = 60;
// التصفية في المتصفح على البنك المحفوظ (نفس قواعد الخادم): لا طلب جديد عند تغيير أي مرشح.
function filterBank(all, f) {
  const q = (f.q || '').trim();
  return all.filter(x => (!f.chapter || x.chapter.number === Number(f.chapter)) && (!f.lesson || x.lesson.number === Number(f.lesson))
    && (!f.objective || x.objectiveCode === f.objective) && (!f.type || x.type === f.type) && (!f.level || x.thinkingLevel === f.level)
    && (!f.difficulty || x.difficulty === f.difficulty) && (!f.status || x.status === f.status)
    && (!q || x.stem.includes(q) || (x.options || []).some(o => String(o).includes(q))));
}
async function pageBank() {
  const [chapters, bank] = await Promise.all([api('/chapters'), api('/bank')]);
  if (noEssay()) delete bankFilter.type; // مرشح «مقالي» من مقرر آخر يُفرغ بنك التحصيلي دون أن يظهر
  const lessons = bankFilter.chapter
    ? [...new Map(bank.questions.filter(x => x.chapter.number === Number(bankFilter.chapter)).map(x => [x.lesson.number, x.lesson])).values()].sort((a, b) => a.number - b.number)
    : [];
  const res = { questions: filterBank(bank.questions, bankFilter) };
  const answers = !!state.user;
  const f = (k, label, opts) => `<div><label for="f-${k}">${label}</label><select id="f-${k}" data-f="${k}"><option value="">الكل</option>
    ${opts.map(([v, t]) => `<option value="${esc(v)}" ${String(bankFilter[k] || '') === String(v) ? 'selected' : ''}>${esc(t)}</option>`).join('')}</select></div>`;
  const countText = () => `${res.questions.length} سؤالًا ${state.selection.size ? `· المحدد للاختبار: ${state.selection.size}` : ''}`;
  $app.innerHTML = `<div class="crumbs no-print"><a href="#/course">المقرر</a> ‹ بنك الأسئلة</div>
    <div class="hero no-print"><div class="hero-ic">${icon('bank', 52)}<div><h1>بنك الأسئلة</h1><p class="muted">بحث وتصفية وإنشاء أوراق أسئلة لهدف أو درس أو فصل أو اختبار شامل.</p></div></div>
      <div class="actions">${isReviewer() ? (state.supabase
        ? `<button class="btn" data-export="questions">تصدير الأسئلة CSV</button><button class="btn" data-export="objectives">تصدير الأهداف CSV</button>`
        : `<a class="btn" href="api/export/questions.csv">تصدير الأسئلة CSV</a><a class="btn" href="api/export/objectives.csv">تصدير الأهداف CSV</a>`) : ''}</div></div>
    <section class="card no-print">
      <div class="filters">
        ${f('chapter', 'الفصل', chapters.map(c => [c.number, `${c.number}. ${c.title}`]))}
        ${f('lesson', 'الدرس', lessons.map(l => [l.number, `${l.number}. ${l.title}`]))}
        ${noEssay() ? '' : f('type', 'نوع السؤال', [['mcq', 'اختيار من متعدد'], ['essay', 'مقالي']])}
        ${f('level', 'مستوى التفكير', LEVEL_OPTS.map(l => [l, l]))}
        ${f('difficulty', 'الصعوبة', [['سهل', 'سهل'], ['متوسط', 'متوسط'], ['صعب', 'صعب']])}
        ${f('status', internalView() ? 'حالة المراجعة' : 'حالة الاعتماد', internalView() ? Object.entries(Q_STATUS).map(([k, [t]]) => [k, t]) : [['approved', 'معتمد'], ['generated', 'قيد الاعتماد']])}
        <div><label for="f-q">بحث بالكلمات</label><input id="f-q" value="${esc(bankFilter.q || '')}" placeholder="مثال: الفوتون"></div>
        <div class="actions"><button type="button" class="primary" id="f-apply">${line('search', 17)}بحث</button><button type="button" id="f-clear">مسح</button></div>
      </div>
    </section>
    <div class="section-title no-print"><h2 id="bank-count">${countText()}</h2>
      <div class="actions">
        ${protectedBank() ? '' : `<button type="button" id="sel-all">تحديد نتائج البحث</button><button type="button" id="sel-none">إلغاء التحديد</button>
        <button type="button" data-sheet="student">ورقة الطالب</button>
        ${answers ? `<button type="button" data-sheet="teacher">نسخة المعلم (مع الإجابات)</button>` : ''}`}
        <button type="button" id="similar">اكتشاف المتشابهة</button>
      </div></div>
    <p class="small muted no-print">${protectedBank() ? 'البنك للاطلاع: الإجابات تظهر في صفحة كل هدف، وأوراق الاختبار تُنشأ من «منشئ الاختبارات».'
      : 'الورقة تُنشأ من الأسئلة المحددة، وإن لم تحدد شيئًا فمن نتائج البحث الحالية. لإنشاء ورقة هدف أو درس أو فصل اختر التصفية المناسبة.'}</p>
    <div id="similar-out"></div>
    <div id="bank-list">${res.questions.length ? '' : '<div class="empty">لا توجد أسئلة مطابقة.</div>'}</div>
    <div class="actions no-print bank-more" id="bank-more-wrap" hidden><button type="button" id="bank-more"></button></div>`;
  // العرض على دفعات: أول 60 بطاقة، ثم المزيد عند الاقتراب من نهاية القائمة (رسم 2580 بطاقة دفعة واحدة كان يستغرق ثوانٍ طويلة على الآيباد)
  const list = document.getElementById('bank-list'), moreWrap = document.getElementById('bank-more-wrap'), moreBtn = document.getElementById('bank-more');
  let shown = 0, io = null;
  const renderMore = () => {
    const next = res.questions.slice(shown, shown + BANK_CHUNK);
    list.insertAdjacentHTML('beforeend', next.map(q => bankRow(q)).join(''));
    shown += next.length;
    const left = res.questions.length - shown;
    moreWrap.hidden = left <= 0;
    moreBtn.textContent = `عرض المزيد (${left} متبقيًا)`;
    if (left <= 0 && io) { io.disconnect(); io = null; }
  };
  renderMore();
  moreBtn.onclick = renderMore;
  if ('IntersectionObserver' in window && shown < res.questions.length) {
    io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) renderMore(); }, { rootMargin: '600px' });
    io.observe(moreWrap);
  }
  const rerender = () => pageBank().catch(fail);
  $app.querySelectorAll('[data-f]').forEach(s => s.onchange = () => {
    bankFilter[s.dataset.f] = s.value; if (s.dataset.f === 'chapter') delete bankFilter.lesson; rerender();
  });
  document.getElementById('f-apply').onclick = () => { bankFilter.q = document.getElementById('f-q').value.trim(); rerender(); };
  document.getElementById('f-q').onkeydown = e => { if (e.key === 'Enter') document.getElementById('f-apply').click(); };
  document.getElementById('f-clear').onclick = () => { for (const k in bankFilter) delete bankFilter[k]; rerender(); };
  $app.querySelectorAll('[data-export]').forEach(b => b.onclick = async () => {
    b.disabled = true;
    try { await supa.exportCsv(b.dataset.export); } catch (e) { fail(e); } finally { b.disabled = false; }
  });
  // التحديد دون إعادة بناء الصفحة
  const syncCount = () => { document.getElementById('bank-count').textContent = countText(); };
  if (!protectedBank()) document.getElementById('sel-all').onclick = () => {
    res.questions.forEach(q => state.selection.add(q.id));
    list.querySelectorAll('[data-pick]').forEach(c => { c.checked = true; }); syncCount();
  };
  if (!protectedBank()) document.getElementById('sel-none').onclick = () => {
    state.selection.clear(); list.querySelectorAll('[data-pick]').forEach(c => { c.checked = false; }); syncCount();
  };
  list.onchange = e => {
    const c = e.target.closest('[data-pick]'); if (!c) return;
    const id = Number(c.dataset.pick); c.checked ? state.selection.add(id) : state.selection.delete(id); syncCount();
  };
  $app.querySelectorAll('[data-sheet]').forEach(b => b.onclick = () => buildSheet(b.dataset.sheet, res.questions));
  document.getElementById('similar').onclick = () => {
    if (res.questions.length > 900) return fail(new Error('اختر فصلًا أو درسًا أولًا: اكتشاف المتشابهة يعمل على 900 سؤال كحد أقصى'));
    const pairs = similarPairs(res.questions);
    document.getElementById('similar-out').innerHTML = `<div class="notice ${pairs.length ? '' : 'ok'}">${pairs.length
      ? 'أزواج متشابهة للمراجعة: ' + pairs.map(p => `#${p.a} و#${p.b} (${p.score}%)`).join('، ')
      : 'لا توجد أسئلة متشابهة بدرجة مرتفعة ضمن النتائج.'}</div>`;
  };
}

function bankRow(q) {
  return `<article class="q" id="q-${q.id}">
    <div class="q-head"><label class="actions" style="margin:0;color:var(--ink)">${protectedBank() ? '' : `<input type="checkbox" style="width:auto" data-pick="${q.id}" ${state.selection.has(q.id) ? 'checked' : ''}>`}
      <span class="q-num">#${q.id} · ${q.type === 'mcq' ? 'اختيار' : 'مقالي'}</span>${yearBadge(q)}</label>${qMeta(q)}</div>
    <div class="small muted">${chWord()} ${q.chapter.number} ‹ ${esc(q.lesson.title)} ‹ <a href="#/objective/${encodeURIComponent(q.objectiveCode)}">${esc(q.objectiveCode)}</a>: ${esc(q.objectiveText)}</div>
    <div class="q-stem">${stemHtml(q.stem, esc)}</div>${stimulusTable(q.stimulus)}${qImages(q.images)}
    ${q.type === 'mcq' ? `<ol class="opts">${q.options.map((o, i) => `<li class="opt ${state.user && i === q.correctIndex ? 'correct' : ''}"><span class="letter">${LETTERS[i]})</span><span>${esc(o)}</span></li>`).join('')}</ol>` : ''}
  </article>`;
}

function buildSheet(kind, current) {
  const picked = state.selection.size ? current.filter(q => state.selection.has(q.id)) : current;
  if (state.selection.size && picked.length < state.selection.size) toast('بعض الأسئلة المحددة خارج نتائج البحث الحالية ولن تظهر؛ امسح التصفية لإظهارها.', true);
  if (!picked.length) return toast('لا توجد أسئلة لإنشاء الورقة', true);
  const teacher = kind === 'teacher';
  const mcq = picked.filter(q => q.type === 'mcq'), essay = picked.filter(q => q.type === 'essay');
  const defTitle = `اختبار ${state.course?.title || state.course?.code || ''}`.trim();
  const title = prompt('عنوان الورقة:', defTitle) ?? defTitle;
  const w = `<div class="card"><h1>${esc(title)}</h1><p>${teacher ? 'نسخة المعلم — مع الإجابات ومفتاح التصحيح' : 'الاسم: ........................ الصف: ........'}</p></div>
    ${mcq.length ? `<h2 style="margin-top:1rem">أولًا: اختر الإجابة الصحيحة</h2>${mcq.map((q, n) => `<div class="q"><div class="q-stem">${n + 1}. ${stemHtml(q.stem, esc)}</div>${stimulusTable(q.stimulus)}${qImages(q.images)}
      <ol class="opts">${q.options.map((o, i) => `<li class="opt ${teacher && i === q.correctIndex ? 'correct' : ''}"><span class="letter">${LETTERS[i]})</span><span>${esc(o)}</span></li>`).join('')}</ol>
      ${teacher ? `<div class="answer"><strong>الإجابة: ${LETTERS[q.correctIndex]}</strong> — ${esc(q.explanation)}</div>` : ''}</div>`).join('')}` : ''}
    ${essay.length ? `<h2 style="margin-top:1rem">ثانيًا: الأسئلة المقالية</h2>${essay.map((q, n) => `<div class="q"><div class="q-stem">${n + 1}. ${stemHtml(q.stem, esc)}</div>${stimulusTable(q.stimulus)}${qImages(q.images)}
      ${teacher ? `<div class="answer"><h4>الإجابة النموذجية</h4>${esc(q.modelAnswer)}
        ${q.marks?.length ? `<h4>توزيع الدرجات</h4><ul>${q.marks.map(m => `<li>${esc(m.element)}: ${esc(m.marks)}</li>`).join('')}</ul>` : ''}</div>`
        : '<div style="height:7rem;border-bottom:1px dashed var(--line)"></div>'}</div>`).join('')}` : ''}
    ${teacher && mcq.length ? `<div class="card" style="margin-top:1rem"><h2>مفتاح الإجابات</h2><p>${mcq.map((q, n) => `${n + 1}) ${LETTERS[q.correctIndex]}`).join(' — ')}</p></div>` : ''}`;
  $app.innerHTML = `<div class="actions no-print" style="margin-bottom:1rem"><button type="button" class="primary" id="do-print">طباعة</button>
    <button type="button" id="back">رجوع إلى البنك</button></div>${w}`;
  document.getElementById('do-print').onclick = () => printAs(teacher ? 'teacher' : 'student');
  document.getElementById('back').onclick = () => pageBank().catch(fail);
}

// ---------- التقارير ----------
async function pageReports() {
  const s = await api('/stats');
  const o = s.objectives, q = s.questions;
  const maxLevel = Math.max(1, ...s.levels.map(l => l.n));
  const maxCh = Math.max(1, ...s.byChapter.map(c => c.questions));
  $app.innerHTML = `<div class="crumbs"><a href="#/course">المقرر</a> ‹ التقارير</div>
    <div class="hero"><div class="hero-ic">${icon('reports', 52)}<div><h1>التقارير والمؤشرات</h1>
    <p class="muted">تُحسب كل الأرقام لحظيًا من قاعدة البيانات.</p></div></div></div>
    <div class="grid kpi">${kpi(o.n, 'إجمالي الأهداف', 'objectives')}${kpi(o.reviewed || 0, 'أهداف روجعت', 'shield', 'navy')}${kpi(o.approved || 0, 'أهداف معتمدة', 'check')}
      ${kpi(o.returned || 0, 'أهداف تحتاج إلى تعديل', 'essay')}${kpi(q.mcq || 0, 'أسئلة اختيار', 'mcq')}${noEssay() ? '' : kpi(q.essay || 0, 'أسئلة مقالية', 'essay', 'navy')}
      ${kpi(q.approved || 0, 'أسئلة معتمدة', 'check')}${kpi((q.n || 0) - (q.approved || 0), 'أسئلة تحتاج إلى مراجعة', 'bank', 'gold')}</div>
    <div class="grid cards" style="margin-top:1rem">
      <section class="card">${ttl('objectives', 'توزيع الأهداف حسب مستوى التفكير')}<p class="small muted">تصنيف مقترح آليًا حتى يعتمده المراجع.</p>
        <div class="levels">${s.levels.map(l => `<div class="progress-line"><span>${esc(l.level)}</span><span class="muted small">${l.n}</span>${bar(l.n, maxLevel)}</div>`).join('')}</div></section>
      <section class="card">${ttl('reports', 'توزيع الأسئلة حسب الفصول')}
        <div class="levels">${s.byChapter.map(c => `<div class="progress-line"><span>${c.number}. ${esc(c.title)}</span><span class="muted small">${c.questions}</span>${bar(c.questions, maxCh)}</div>`).join('')}</div></section>
      <section class="card">${ttl('pie', 'اكتمال التغطية التقويمية')}<div class="levels">
        ${progress('أهداف لها العدد المطلوب من الأسئلة', s.coverage.complete, o.n)}
        ${progress('أهداف بدأ إنتاج أسئلتها', s.coverage.started, o.n)}
        ${progress('أهداف اكتملت أسئلتها المعتمدة', s.coverage.approved_complete, o.n, 'ok')}</div></section>
    </div>
    ${isReviewer() ? `<section class="card" style="margin-top:1rem">${ttl('history', 'آخر التعديلات')}<div id="revs" class="table-wrap">جارٍ التحميل…</div></section>` : ''}`;
  if (isReviewer()) {
    const rows = await api('/revisions?limit=50');
    document.getElementById('revs').innerHTML = rows.length ? `<table class="list"><thead><tr><th>التاريخ</th><th>المستخدم</th><th>العنصر</th><th>الإجراء</th><th>ملاحظة</th></tr></thead>
      <tbody>${rows.map(r => `<tr><td class="ltr">${esc(r.at)}</td><td>${esc(r.user || '')}</td><td>${esc(r.entity)} #${r.entity_id}</td><td>${esc(r.action)}</td><td>${esc(r.note || '')}</td></tr>`).join('')}</tbody></table>`
      : '<div class="empty">لا توجد تعديلات بعد.</div>';
  }
}

// ---------- تسجيل الدخول ----------
const LOGO = '<img class="login-logo logo-light" src="assets/itqan-logo.svg?v=2" alt="إتقان" width="520" height="422"><img class="login-logo logo-dark" src="assets/itqan-logo-dark.svg?v=2" alt="إتقان" width="520" height="422"><p class="login-tag">منصة بنك الأسئلة والتدريب<span dir="ltr">Question Bank &amp; Training Platform</span></p>';

function pageLogin() {
  $app.innerHTML = `<div class="login-wrap"><div class="login-card">
    ${LOGO}
    <h1>${icon('lock', 28)}<span>تسجيل الدخول</span></h1>
    ${state.offline ? '<p class="notice bad">تعذر الاتصال بقاعدة البيانات؛ تحقق من الإنترنت ثم أعد تحميل الصفحة.</p>' : ''}
    <form id="login-form" novalidate>
      <div class="field"><label for="l-user">اسم المستخدم</label>
        <div class="in-ic">${line('key', 19)}<input id="l-user" dir="ltr" autocomplete="username" autocapitalize="none" spellcheck="false" placeholder="أدخل اسم المستخدم" required></div></div>
      <div class="field"><label for="l-pass">كلمة المرور</label>
        <div class="pass-wrap in-ic">${line('lock', 19)}<input id="l-pass" type="password" dir="ltr" autocomplete="current-password" placeholder="أدخل كلمة المرور" required>
        <button type="button" class="pass-toggle" id="l-show" aria-pressed="false" aria-label="إظهار كلمة المرور" title="إظهار كلمة المرور">${line('eye', 20)}</button></div></div>
      <button class="primary" type="submit" id="l-submit">دخول</button>
    </form>
    <p class="login-foot">الدخول للحسابات المصرّح لها فقط. للحصول على حساب أو استعادة كلمة المرور تواصل مع المشرف.</p>
  </div></div>`;
  const user = document.getElementById('l-user'), pass = document.getElementById('l-pass'), btn = document.getElementById('l-submit');
  user.focus();
  const eyeBtn = document.getElementById('l-show');
  eyeBtn.onclick = () => {
    const show = pass.type === 'password';
    pass.type = show ? 'text' : 'password';
    const label = show ? 'إخفاء كلمة المرور' : 'إظهار كلمة المرور';
    eyeBtn.innerHTML = line(show ? 'eyeOff' : 'eye', 20);
    eyeBtn.setAttribute('aria-pressed', String(show));
    eyeBtn.setAttribute('aria-label', label); eyeBtn.title = label;
    pass.focus();
  };
  document.getElementById('login-form').onsubmit = async e => {
    e.preventDefault();
    if (!user.value.trim() || !pass.value) { toast('اكتب اسم المستخدم وكلمة المرور', true); return; }
    btn.disabled = true; btn.textContent = 'جارٍ الدخول…';
    try {
      const r = await api('/login', { method: 'POST', body: { username: user.value, password: pass.value } });
      state.user = r.user; renderUserbox();
      if (r.user.role !== 'pending' && !r.user.paused) toast('مرحبًا ' + r.user.displayName);
      location.hash = '#/'; route();
    } catch (err) { fail(err); btn.disabled = false; btn.textContent = 'دخول'; }
  };
}

// حساب أُنشئ ولم يحدد المشرف دوره بعد: لا يرى أي محتوى.
function pagePending() {
  $app.innerHTML = `<div class="login-wrap"><div class="login-card">
    ${LOGO}
    <h1>${icon('history', 28)}<span>حسابك بانتظار التفعيل</span></h1>
    <p class="muted">مرحبًا ${esc(state.user.displayName)}. سيظهر لك المحتوى بعد أن يحدد المشرف صلاحيتك.</p>
    <button type="button" class="primary" id="p-out">تسجيل الخروج</button>
  </div></div>`;
  document.getElementById('p-out').onclick = async () => { state.user = null; await apiRaw('/logout', { method: 'POST' }).catch(() => {}); signedOut(); };
}

// إيقاف مؤقت لكل حسابات الطلاب (من صفحة الحسابات): يرى الطالب السبب، ويعود بزر واحد بعد إعادة التفعيل
async function recheckPause() {
  const r = await supa.supaApi('/me');
  if (!r.user) { signedOut(); return true; }
  state.user = r.user; renderUserbox(); route();
  return !r.user.paused;
}
function pagePaused() {
  const p = state.user.paused;
  $app.innerHTML = `<div class="login-wrap"><div class="login-card st-paused">
    ${LOGO}
    <h1>${icon('history', 28)}<span>حسابات الطلاب موقوفة مؤقتًا</span></h1>
    <p>مرحبًا ${esc(state.user.displayName)}</p>
    <div class="notice" role="status"><b>السبب</b><p dir="auto">${linkify(p.reason, escRaw)}</p></div>
    <p class="small muted">الإيقاف لجميع الطلاب. تدريبك ونقاطك محفوظة، وستعود المنصة كما تركتها عند إعادة التفعيل.</p>
    <button type="button" class="primary" id="pz-retry">تحقق الآن</button>
    <button type="button" id="pz-out">تسجيل الخروج</button>
  </div></div>`;
  document.getElementById('pz-retry').onclick = guard(async () => {
    try { toast(await recheckPause() ? 'أُعيد تفعيل حسابك، أهلًا بعودتك' : 'ما زالت الحسابات موقوفة'); } catch (e) { fail(e); }
  });
  document.getElementById('pz-out').onclick = async () => { state.user = null; await apiRaw('/logout', { method: 'POST' }).catch(() => {}); signedOut(); };
}

// ---------- الموجّه ----------
// عدّاد الرسائل غير المقروءة في قائمة الطالب: استعلام خفيف واحد كل 45 ثانية على الأكثر
let inboxAt = 0;
function setInboxBadge(n) {
  const el = document.getElementById('nav-unread'); if (!el) return; el.textContent = n > 9 ? '9+' : String(n); el.hidden = !n;
  document.getElementById('menu-dot').hidden = !n;
}
async function refreshInboxBadge() {
  if (Date.now() - inboxAt < 45000) return;
  inboxAt = Date.now();
  try { setInboxBadge((await supa.supaApi('/student/comms/summary')).unread || 0); } catch { /* العدّاد اختياري */ }
}
// «الاستعداد للاختبار» يظهر في قائمة الطالب فقط حين يفتح له معلمه مجموعة (يُحدَّث كل 45 ثانية على الأكثر، وفورًا عند فتح القسم)
let prepOpen = false, prepAt = 0;
async function refreshPrepNav(force) {
  if (!force && Date.now() - prepAt < 45000) return;
  prepAt = Date.now();
  try { prepOpen = (await supa.supaApi('/student/prep')).length > 0; } catch { return; }
  document.querySelectorAll('.nav a[data-nav="prep"][data-perm="student"]').forEach(a => { a.hidden = !prepOpen; });
}
const COURSE_NAV = new Set(['course', 'bank', 'exam', 'progress', 'comms', 'reports', 'impact']);
async function route() {
  const seq = ++routeSeq;
  // نافذة تحرير مفتوحة لا تبقى بعد الانتقال (مثل السحب للرجوع على الآيباد)
  if ($dlg.open) $dlg.close();
  setDrawer(false);
  const hash = location.hash.replace(/^#/, '') || '/';
  const [, page, arg] = hash.split('/');
  subtabsFor = null;
  const navKey = page === 'foundation' && state.user?.role !== 'student' ? 'foundation' : NAV_OF[page] || page || 'home';
  document.querySelectorAll('[data-nav]').forEach(a => a.classList.toggle('active', a.dataset.nav === navKey));
  document.body.classList.remove('print-student', 'print-teacher', 'exam-printing', 'xprint-student', 'xprint-key', 'xprint-all');
  document.querySelector('.papers-paged')?.remove(); setPageRule(null); // إن لم يُطلق المتصفح afterprint
  // المنصة مغلقة: بلا دخول تظهر صفحة الدخول فقط، والحساب غير المفعّل يرى رسالة الانتظار.
  const locked = !state.user || state.user.role === 'pending' || !!state.user.paused;
  document.body.classList.toggle('locked', locked);
  document.body.classList.remove('booting');
  if (locked) { if (state.user?.paused) pagePaused(); else if (state.user) pagePending(); else pageLogin(); window.scrollTo(0, 0); return; }
  // القائمة حسب الدور: الطالب يرى «تدرّب» و«سجلي» فقط، و«حسابات الطلاب» للمشرف.
  const role = state.user.role, isStudent = role === 'student';
  document.querySelectorAll('[data-perm]').forEach(a => {
    const p = a.dataset.perm;
    a.hidden = !(p === 'student' ? isStudent && (!['rank', 'balance', 'inbox'].includes(a.dataset.nav) || state.supabase)
      && (a.dataset.nav !== 'tahsili' || (state.user.courses || []).some(c => c.kind === a.dataset.nav))
      && (a.dataset.nav !== 'prep' || (state.supabase && prepOpen))
      : p === 'staff' ? !isStudent : staffAllowed(a.dataset.nav, p));
  });
  subtabsFor = isStudent || (page === 'omr' && arg) ? null : page;
  const ctx = { api, esc, fail, toast, $app, state, done: () => route() };
  if (isStudent) {
    if (state.supabase && page !== 'inbox') refreshInboxBadge();
    if (state.supabase) refreshPrepNav(page === 'prep');
    try {
      if (!state.user.profileConfirmed) pageStudentConfirm(ctx);
      else if (page === 'history') await pageStudentHistory(ctx);
      else if (page === 'rank' && state.supabase) await pageStudentRank(ctx);
      else if (page === 'balance' && state.supabase) await pageStudentBalance(ctx);
      else if (page === 'inbox' && state.supabase) { await pageStudentInbox(ctx); setInboxBadge(0); inboxAt = Date.now(); }
      else if (page === 'tahsili') await pageStudentHome(ctx, page);
      else if (page === 'foundation' && state.supabase) await pageFoundation(ctx, arg ? decodeURIComponent(arg) : null, hash.split('/')[3]);
      else if (page === 'prep' && state.supabase) await pageStudentPrep(ctx);
      else {
        if (page) location.replace('#/');
        await pageStudentHome(ctx);
        // الوصول السريع فوق إعداد التدريب (لا يظهر أثناء جلسة جارية ولا في ملخصها)
        if (!page && seq === routeSeq && $app.querySelector('.st-setup')) $app.insertAdjacentHTML('afterbegin', quickAccess(['home']));
      }
    } catch (e) {
      if (e?.status === 401) return fail(e);
      if (!e?.stale && seq === routeSeq) $app.innerHTML = `<div class="notice bad">${esc(e.message)}</div>`;
    }
    window.scrollTo(0, 0);
    return;
  }
  try {
    await ensureCourses();
    if (seq !== routeSeq) return;
    // مستوى الإدارة (للمالك): المواد ومقارنتها والحسابات؛ الترويسة تتبع الصفحة لا آخر مقرر مختار
    state.adminView = can('edit') && state.subjects?.length && (!page || page === 'subject' || page === 'compare' || page === 'students')
      ? { subjectId: page === 'subject' ? decodeURIComponent(arg || '') : null } : null;
    document.body.classList.toggle('admin-level', !!state.adminView);
    // أدوات المقرر تختفي من القائمة الجانبية في صفحات الإدارة، وتعود عند الدخول إلى مقرر
    document.querySelectorAll('.nav [data-nav]').forEach(a => {
      if (COURSE_NAV.has(a.dataset.nav) && a.dataset.perm !== 'student') a.classList.toggle('adm-off', !!state.adminView);
    });
    showCourseLine();
    // «دروس التأسيس» في القائمة: لمعلم التحصيلي حين يكون المقرر الحالي هو التحصيلي
    const fdNav = document.querySelector('.nav [data-nav="foundation"]');
    if (fdNav) fdNav.hidden = !tahsiliView();
    if (!state.course && state.supabase && page !== 'login') {
      $app.innerHTML = `<div class="empty"><h2>لا يوجد مقرر مسند لحسابك بعد</h2><p>يسند مالك المشروع المقررات والطلاب للمعلم من «حسابات الفريق»؛ تواصل معه ثم أعد فتح الصفحة.</p></div>`;
      return;
    }
    // رئيسية مالك المشروع: «المواد» (تبقى صفحة المقررات لغيره، وللقاعدة التي لم تُرقَّ بعد إلى المواد)
    const sctx = { esc, $app, state, api, fail, toast, select: setCourse, refresh: refreshCourses };
    if (!page && can('edit') && state.subjects?.length) { await pageSubjects(sctx); homeTop(); }
    // المعلم: رئيسية «يومي» (ما ينتظره، وإجراءات سريعة، وطلابه، ومقرراته)
    else if (!page && role === 'viewer') pageTeacherHome({ esc, $app, api, state, select: setCourse, head: homeHead(), tahsili: tahsiliView(), panel: tahsiliView() ? classroomPanel() : '',
      allowed: nav => staffAllowed(nav, NAV_PERM[nav] || nav) });
    else if (!page) { pageCourses({ esc, $app, courses: state.courses, current: state.course, isOwner: can('edit'), select: setCourse }); homeTop(true); }
    else if (page === 'subject' && can('edit') && state.subjects?.length) await pageSubject(sctx, decodeURIComponent(arg || ''));
    else if (page === 'compare' && can('edit') && state.subjects?.length) await pageCompare(sctx);
    else if (page === 'foundation' && (isReviewer() || tahsiliTeacher()) && state.supabase)
      await pageFoundation({ ...ctx, reviewer: isReviewer(), teacher: !isReviewer() }, arg ? decodeURIComponent(arg) : null, hash.split('/')[3], hash.split('/')[4]);
    else if (page === 'course') await pageHome();
    else if (page === 'chapters') await pageChapters();
    else if (page === 'chapter') await pageChapter(arg);
    else if (page === 'objective') { objState.answers = {}; await pageObjective(decodeURIComponent(arg)); }
    else if (page === 'bank' && can('bank')) await pageBank();
    else if (page === 'reports') await (state.supabase ? pageDashboard(nctx()) : pageReports());
    else if (page === 'exam' && can('exam')) await pageExam({ api, esc, fail, toast, $app, course: state.course, protectedBank: protectedBank(), noEssay: noEssay(),
      saveOmr: can('omr') && state.supabase ? payload => import('./omr.js').then(m => m.openSaveDialog(nctx(), payload)).catch(fail) : null });
    else if (page === 'omr' && can('omr') && state.supabase) await (await import('./omr.js')).pageOmr(nctx(), arg, hash.split('/')[3]);
    else if (page === 'impact' && can('impact') && state.supabase) await pageImpact(ctx, arg ? decodeURIComponent(arg) : '');
    else if (page === 'progress' && can('progress')) await pageTeacherProgress(ctx);
    else if (page === 'grades' && can('progress') && state.supabase) await pageTeacherGrades(ctx);
    else if (page === 'comms' && ['admin', 'viewer'].includes(role) && state.supabase) await pageTeacherComms(ctx);
    else if (page === 'prep' && ['admin', 'viewer'].includes(role) && state.supabase) await pageTeacherPrep(ctx);
    else if (page === 'notes' && can('notes') && state.supabase) await pageNotes(nctx());
    else if (page === 'students' && can('accounts')) await pageAdminStudents(ctx);
    else if (page === 'team' && can('accounts') && state.supabase) await pageAdminTeam(ctx);
    else if (page === 'settings' && can('accounts') && state.supabase) await pageAdminSettings(ctx);
    else if (page === 'login') location.hash = '#/';
    else $app.innerHTML = '<div class="empty">الصفحة غير موجودة أو غير متاحة لدورك.</div>';
  } catch (e) {
    if (e?.stale || seq !== routeSeq) return;
    if (e?.status === 401 && state.user) return fail(e);
    $app.innerHTML = `<div class="notice bad">${esc(e.message)}</div>`;
  }
  window.scrollTo(0, 0);
}

// ---------- رئيسية الفريق: ترحيب ووصول سريع ----------
// بطاقات الوصول السريع تُشتق من روابط القائمة الظاهرة لهذا الحساب بعد تطبيق صلاحيات دوره،
// فلا تظهر بطاقة لصفحة لا يملك فتحها. skip: أقسام لا تُكرَّر (الصفحة الحالية).
function quickAccess(skip = []) {
  const seen = new Set();
  const links = [...document.querySelectorAll('.nav a[data-nav]:not([hidden])')]
    .filter(a => !skip.includes(a.dataset.nav) && !seen.has(a.getAttribute('href')) && seen.add(a.getAttribute('href')));
  if (!links.length) return '';
  return `<section class="qa no-print" aria-labelledby="qa-h"><h2 class="sec-h" id="qa-h">الوصول السريع</h2>
    <div class="qa-grid c${qaCols(links.length)}">${links.map(a => `<a class="qa-card" href="${escRaw(a.getAttribute('href'))}"><span class="qa-ic">${a.querySelector('svg.li')?.outerHTML || ''}</span>
      <span>${esc(a.querySelector('span')?.textContent.trim())}</span></a>`).join('')}</div></section>`;
}
// عدد الأعمدة يوزّع البطاقات صفوفًا متوازنة (6 ← 3+3 لا 5+1)
const qaCols = n => (n <= 4 ? Math.max(n, 2) : n <= 6 || n === 9 ? 3 : 4);
const dayFmt = new Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura-nu-latn', { weekday: 'long' });
// withTotals: أرقام مختصرة من قائمة المقررات المحمّلة أصلًا (لا استعلام إضافي)؛ رئيسية المالك تعرض أرقامها بنفسها
// الصلاحية التي يتبعها كل قسم (لأقسام يُستدل عليها بالاسم في رئيسية المعلم)
const NAV_PERM = { comms: 'progress', prep: 'progress', grades: 'progress' };
function homeHead() {
  const u = state.user, name = staffName(u.displayName) || u.displayName || '';
  const msg = ['viewer', 'admin'].includes(u.role) ? `<p class="daily-line">${esc(dailyLine('teacher'))}</p>` : '';
  return `<header class="home-head"><h1>مرحبًا، ${esc(name)}</h1>${msg}
    <p><span>${esc(ROLE_NAMES[u.role] || '')}</span><span>${dayFmt.format(new Date())}، ${hijri(new Date())}</span></p></header>`;
}
function homeTop(withTotals) {
  const ready = (state.courses || []).filter(c => c.status === 'ready');
  const sum = k => ready.reduce((a, c) => a + (Number(c[k]) || 0), 0);
  const n = v => Number(v || 0).toLocaleString('ar-SA-u-nu-latn');
  const totals = withTotals && ready.length ? `<div class="totals home-totals">
      <div class="total"><b>${n(ready.length)}</b><span>${ready.length === 1 ? 'مقرر متاح' : 'مقررات متاحة'}</span></div>
      <div class="total"><b>${n(sum('objectives'))}</b><span>هدفًا تعليميًا</span></div>
      <div class="total"><b>${n(sum('questions'))}</b><span>سؤالًا · ${pct(sum('approved'), sum('questions'))}% معتمدة</span></div>
      <div class="total"><b>${n(sum('students'))}</b><span>طالبًا</span></div></div>` : '';
  $app.insertAdjacentHTML('afterbegin', `${homeHead()}${quickAccess(['home'])}${totals}`);
}

// صفحات تعمل على قاعدة Supabase فقط (لا يوفرها الخادم المحلي القديم)
const SUPABASE_ONLY = ['notes', 'impact', 'omr'];
// هل يفتح حساب الفريق هذا القسم؟ (نفس شروط الموجّه؛ تُستعمل للقائمة وللتبويبات)
function staffAllowed(nav, perm) {
  if (nav === 'compare') return can('edit') && !!state.subjects?.length;
  return can(perm) && (state.supabase || !(SUPABASE_ONLY.includes(perm) || ['grades', 'comms', 'prep'].includes(nav)))
    && (!['comms', 'prep'].includes(nav) || ['admin', 'viewer'].includes(state.user?.role));
}

// ---------- أقسام مدمجة: صفحات متقاربة تظهر تبويبات داخل قسم واحد في القائمة ----------
// كل تبويب يبقى بمساره القديم (#/notes، #/grades، #/prep...) فلا تنكسر الروابط المحفوظة.
const SECTIONS = {
  bank: { label: 'أقسام بنك الأسئلة', tabs: [['bank', 'الأسئلة', 'bank', 'bank'], ['notes', 'ملاحظات المراجعة', 'notes', 'notes']] },
  progress: { label: 'أقسام متابعة الطلاب', tabs: [['progress', 'تقدم الطلاب', 'progress', 'progress'], ['grades', 'رصيد الدرجات', 'coin', 'progress']] },
  reports: { label: 'أقسام المؤشرات', tabs: [['reports', 'مؤشرات المقرر', 'reports', 'dashboard'], ['compare', 'مقارنة المواد', 'pie', 'edit']] },
  exam: { label: 'أقسام الاختبارات', tabs: [['exam', 'إنشاء اختبار', 'exam', 'exam'], ['omr', 'التصحيح الآلي', 'check', 'omr']] },
  comms: { label: 'أقسام التواصل والمهام', tabs: [['comms', 'الرسائل والمهام', 'mail', 'progress'], ['prep', 'الاستعداد للاختبار', 'objectives', 'progress']] },
};
// الصفحة ← عنصر القائمة الذي يضيء لها
const NAV_OF = { foundation: 'tahsili', notes: 'bank', grades: 'progress', prep: 'comms', chapters: 'course', chapter: 'course', objective: 'course',
  omr: 'exam', team: 'students', settings: 'students', subject: 'home', compare: 'reports' };
let subtabsFor = null;
function subtabsHtml(page) {
  const sec = SECTIONS[NAV_OF[page] || page];
  if (!sec || !sec.tabs.some(t => t[0] === page)) return '';
  const tabs = sec.tabs.filter(([nav, , , perm]) => staffAllowed(nav, perm));
  if (tabs.length < 2) return '';
  return `<div class="seg subtabs no-print" role="tablist" aria-label="${sec.label}">${tabs.map(([nav, t, ic]) =>
    `<a class="btn ${nav === page ? 'on' : ''}" href="#/${nav}" role="tab" aria-selected="${nav === page}">${icon(ic, 22)}${t}</a>`).join('')}</div>`;
}
// الصفحات تعيد رسم نفسها بعد الحفظ والتصفية؛ فيُعاد وضع التبويبات أعلاها كلما استُبدل محتواها
new MutationObserver(() => {
  if (!subtabsFor || $app.querySelector(':scope > .subtabs')) return;
  const html = subtabsHtml(subtabsFor);
  if (!html) return;
  const crumbs = $app.querySelector(':scope > .crumbs');
  if (crumbs) crumbs.insertAdjacentHTML('afterend', html); else $app.insertAdjacentHTML('afterbegin', html);
}).observe($app, { childList: true });
window.addEventListener('hashchange', route);

// القائمة الجانبية: تُفتح بزر الثلاث شرطات، وتُغلق بالاختيار أو بالخلفية أو بزر الإغلاق أو بـ Esc.
const $drawer = document.getElementById('drawer'), $drawerBd = document.getElementById('drawer-bd'), $menuBtn = document.getElementById('menu-btn');
function setDrawer(open) {
  if ($drawer.classList.contains('open') === open) return;
  $drawer.classList.toggle('open', open);
  $drawer.inert = !open;
  $drawer.setAttribute('aria-hidden', String(!open));
  $menuBtn.setAttribute('aria-expanded', String(open));
  document.body.classList.toggle('drawer-open', open);
  if (open) {
    $drawerBd.hidden = false;
    requestAnimationFrame(() => $drawerBd.classList.add('show'));
    ($drawer.querySelector('.nav a.active:not([hidden])') || $drawer.querySelector('.nav a:not([hidden])'))?.focus({ preventScroll: true });
  } else {
    $drawerBd.classList.remove('show');
    setTimeout(() => { if (!$drawer.classList.contains('open')) $drawerBd.hidden = true; }, 250);
    if ($drawer.contains(document.activeElement)) $menuBtn.focus({ preventScroll: true });
  }
}
$menuBtn.onclick = () => setDrawer(!$drawer.classList.contains('open'));
// سطح المكتب (1024px فأكثر): القائمة ثابتة بجانب المحتوى (لا خلفية ولا حبس للتركيز)، وتُطوى إلى شريط أيقونات
// بزر «طي القائمة»، ويُتذكر الاختيار على هذا الجهاز. اللوحي والجوال: القائمة المنزلقة كما هي.
const SIDE_KEY = 'itqan-side', wide = matchMedia('(min-width: 1024px)'), $sideBtn = document.getElementById('side-toggle');
function setCollapsed(on, save) {
  document.documentElement.classList.toggle('side-collapsed', on);
  const label = on ? 'توسيع القائمة' : 'طي القائمة';
  $sideBtn.setAttribute('aria-expanded', String(!on));
  $sideBtn.title = label; $sideBtn.querySelector('span').textContent = label;
  // الشريط المطوي يُخفي العناوين: يظهر اسم القسم تلميحًا عند المرور
  $drawer.querySelectorAll('.nav a').forEach(a => { if (on && wide.matches) a.title = a.querySelector('span').textContent.trim(); else a.removeAttribute('title'); });
  if (save) try { localStorage.setItem(SIDE_KEY, on ? 'collapsed' : 'open'); } catch { /* التخزين غير متاح */ }
}
function syncSide() {
  if (wide.matches) {
    $drawer.classList.remove('open'); document.body.classList.remove('drawer-open');
    $drawerBd.classList.remove('show'); $drawerBd.hidden = true;
    $drawer.inert = false; $drawer.removeAttribute('aria-hidden'); $menuBtn.setAttribute('aria-expanded', 'false');
  } else if (!$drawer.classList.contains('open')) { $drawer.inert = true; $drawer.setAttribute('aria-hidden', 'true'); }
  setCollapsed(document.documentElement.classList.contains('side-collapsed'));
}
let sideSaved = null; try { sideSaved = localStorage.getItem(SIDE_KEY); } catch { /* التخزين غير متاح */ }
document.documentElement.classList.toggle('side-collapsed', sideSaved === 'collapsed');
// حركة الطي عند النقر فقط: لا تتحرك القائمة عند أول رسم أو بعد الدخول (كانت تُلتقط نصف مطوية فتقص العناوين)
$sideBtn.onclick = () => { document.documentElement.classList.add('side-anim'); setCollapsed(!document.documentElement.classList.contains('side-collapsed'), true); };
wide.addEventListener('change', syncSide);
syncSide();
$drawerBd.onclick = () => setDrawer(false);
document.getElementById('drawer-x').onclick = () => setDrawer(false);
$drawer.addEventListener('click', e => { if (e.target.closest('a')) setDrawer(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && $drawer.classList.contains('open')) setDrawer(false); });
// رابط إلى الصفحة الحالية نفسها (مثل «بنك الأسئلة» من ورقة الأسئلة) لا يطلق hashchange؛ يُعاد عرض الصفحة
document.addEventListener('click', e => {
  const a = e.target.closest?.('a[href^="#/"]');
  if (a && a.getAttribute('href') === (location.hash || '#/') && !e.defaultPrevented) { e.preventDefault(); route(); }
});
window.addEventListener('afterprint', () => document.body.classList.remove('print-student', 'print-teacher'));
// على الموقع المنشور لا يوجد خادم محلي: نتصل بـ Supabase مباشرة بدل انتظار طلب api/me الفاشل.
// حتى تكتمل معرفة الجلسة تبقى شاشة الانتظار، فلا تظهر المنصة لحظة ثم تُستبدل بصفحة الدخول.
const LOCAL_HOST = /^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname);
// نُشر إصدار أحدث من المحفوظ في المتصفح؟ (version.json لا يُحفظ أبدًا) تُجلب الصفحة من الخادم ثم يُعاد تحميلها مرة واحدة،
// فيظهر التحديث فور النشر بدل انتظار انتهاء ذاكرة المتصفح.
async function reloadIfNewer() {
  const cur = document.querySelector('meta[name="itqan-version"]')?.content;
  if (!cur || LOCAL_HOST) return false;
  try {
    const ctl = new AbortController(), t = setTimeout(() => ctl.abort(), 2500);
    const { v } = await (await fetch('version.json', { cache: 'no-store', signal: ctl.signal })).json();
    clearTimeout(t);
    if (!v || v === cur) return false;
    const key = 'itqan-reloaded-' + v;
    if (sessionStorage.getItem(key)) return false; // لا حلقة إعادة تحميل
    sessionStorage.setItem(key, '1');
    await fetch(location.pathname, { cache: 'reload' }).catch(() => {});
    location.reload();
    return true;
  } catch { return false; }
}
(async () => {
  if (await reloadIfNewer()) return new Promise(() => {}); // تبقى شاشة الانتظار حتى يكتمل إعادة التحميل
  if (!LOCAL_HOST) await useSupabase();
  // عند الازدحام قد يتأخر التحقق من الحساب: نعيد المحاولة خلف شاشة الانتظار، ولا نعرض صفحة الدخول إلا إن لم تكن هناك جلسة فعلًا
  for (let i = 0; ; i++) {
    try { return await api('/me'); } catch (e) {
      if (e?.status === 401 || !state.supabase || i >= 3) throw e;
      await new Promise(r => setTimeout(r, 900 * 2 ** i + Math.random() * 600));
    }
  }
})().then(r => { state.user = r.user; renderUserbox(); route(); }).catch(e => {
  if (state.supabase && e?.status !== 401) return pageBusy();
  renderUserbox(); route();
});

// الخادم مشغول ولم نتمكن من التحقق من الحساب: لا نعرض صفحة الدخول (الجلسة قائمة)، بل زر إعادة محاولة
function pageBusy() {
  document.body.classList.add('locked');
  document.body.classList.remove('booting');
  $app.innerHTML = `<div class="empty"><h2>المنصة مشغولة الآن</h2><p>كثرة المستخدمين في هذه اللحظة. لم يُسجَّل خروجك؛ اضغط للمحاولة مرة أخرى.</p>
    <button type="button" class="primary" id="busy-retry">إعادة المحاولة</button></div>`;
  document.getElementById('busy-retry').onclick = () => location.reload();
}

// الرجوع إلى تبويب بقي مفتوحًا طويلًا (مثل الآيباد): قد تكون الجلسة انتهت، فنتحقق منها خلف شاشة الانتظار
// بدل عرض الصفحة القديمة ثم الانتقال فجأة إلى صفحة الدخول.
let hiddenAt = 0;
document.addEventListener('visibilitychange', async () => {
  if (document.hidden) { hiddenAt = Date.now(); return; }
  // شاشة الإيقاف المؤقت: يكفي الرجوع إلى التبويب ليعرف الطالب أنه أُعيد تفعيله
  if (state.supabase && state.user?.paused) { recheckPause().catch(() => {}); return; }
  if (!state.supabase || !state.user || Date.now() - hiddenAt < 10 * 60 * 1000) return;
  document.body.classList.add('locked', 'booting');
  try {
    const r = await supa.supaApi('/me');
    if (!r.user) { state.user = null; signedOut(); return; }
    state.user = r.user; renderUserbox();
  } catch (e) { if (e?.status === 401) { state.user = null; signedOut(); return; } }
  if (!state.user) return;
  // الجلسة سليمة: تبقى الصفحة كما هي (دون إعادة رسم تُضيع اختبارًا قيد الإعداد أو تدريبًا قيد الحل)
  document.body.classList.toggle('locked', state.user.role === 'pending');
  document.body.classList.remove('booting');
  if (state.user.paused) route();
});

// عرض الأرقام والوحدات والصيغ داخل النص العربي بترتيبها الصحيح (عرض فقط؛ لا يُكتب في البيانات)
startMath(document.body);
startBidi(document.body);
