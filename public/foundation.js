// «التأسيس» في قسم الاستعداد للتحصيلي: خريطة المفاهيم، ومشغّل الدرس بمراحله السبع، وبطاقة الإتقان، والمراجعة والاعتماد.
// المحتوى من foundation_lesson، والتصحيح من foundation_answer بعد كل إجابة (الطالب لا يستلم المفاتيح قبل أن يجيب).
// الإتقان لا يُحسب هنا: تحسبه قاعدة البيانات من أداء الطالب (docs/tahsili-foundation-plan.md)، وإكمال الدرس لا يعني الإتقان.
// الصيغ والأرقام بوحداتها مكتوبة في المحتوى داخل ‎$…$‎ فيرسمها math.js من اليسار لليمين.

import { tahsiliScope, tahsiliNames } from './courses.js';
import { stemHtml } from './bidi.js';
import { qImages } from './media.js';
import { icon, line } from './icons.js';
import { startConceptPractice } from './student.js';

const LETTERS = ['أ', 'ب', 'ج', 'د'];
const STAGES = ['اكتشف ما تعرفه', 'اكتشف الفكرة', 'افهم المفهوم', 'شاهد التطبيق', 'اختبر فهمك', 'انطلق إلى التحصيلي', 'بطاقة الإتقان'];
export const STATES = {
  new: { t: 'لم يبدأ', cls: 's0' },
  learning: { t: 'قيد التعلم', cls: 's1' },
  review: { t: 'يحتاج مراجعة', cls: 's2' },
  mastered: { t: 'متقن', cls: 's3' },
};
// المواد: رقمها في قسم التحصيلي، وكتبها بترتيبها، ولون كل كتاب في رفّ الكتب (ألوان أيقونات الموقع نفسها).
// معرّف المفهوم يبدأ بمفتاح مادته (chem.…، phys.…، math.…)، ومعرّف الكتاب يكفي لمعرفة مادته.
const SUBJECTS = {
  chem: { num: 2, title: 'الكيمياء', books: { chem1: 'كيمياء 1', 'chem2-1': 'كيمياء 2-1', 'chem2-2': 'كيمياء 2-2', chem3: 'كيمياء 3' },
    tone: { chem1: 'teal', 'chem2-1': 'navy', 'chem2-2': 'green', chem3: 'gold' } },
  phys: { num: 3, title: 'الفيزياء', books: { phys1: 'فيزياء 1', phys2: 'فيزياء 2', 'phys3-1': 'فيزياء 3-1', 'phys3-2': 'فيزياء 3-2' },
    tone: { phys1: 'teal', phys2: 'navy', 'phys3-1': 'green', 'phys3-2': 'gold' } },
  math: { num: 4, title: 'الرياضيات', books: { 'math1-1': 'رياضيات 1-1', 'math1-2': 'رياضيات 1-2', 'math2-1': 'رياضيات 2-1', 'math2-2': 'رياضيات 2-2', 'math3-1': 'رياضيات 3-1', 'math3-2': 'رياضيات 3-2' },
    tone: { 'math1-1': 'teal', 'math1-2': 'navy', 'math2-1': 'green', 'math2-2': 'gold', 'math3-1': 'rose', 'math3-2': 'teal' } },
  bio: { num: 1, title: 'الأحياء', books: { bio1: 'أحياء 1', 'bio2-1': 'أحياء 2-1', 'bio3-1': 'أحياء 3-1', eco: 'علم البيئة' },
    tone: { bio1: 'teal', 'bio2-1': 'navy', 'bio3-1': 'green', eco: 'gold' } },
};
const SUBJ_KEY = 'itqan.foundation.subject';
let SK = (() => { try { return SUBJECTS[sessionStorage.getItem(SUBJ_KEY)] ? sessionStorage.getItem(SUBJ_KEY) : 'chem'; } catch { return 'chem'; } })();
const S = () => SUBJECTS[SK];
// المعلم الذي أُسندت له مواد محددة من التحصيلي: لا يظهر له غيرها (والمنع نفسه في قاعدة البيانات)
const allowedSubj = k => !tahsiliScope() || tahsiliScope().includes(SUBJECTS[k].num);
const myKeys = () => Object.keys(SUBJECTS).filter(allowedSubj);
const mySubjects = () => Object.entries(SUBJECTS).filter(([k]) => allowedSubj(k));
const useSubject = k => { if (!SUBJECTS[k]) return; SK = k; try { sessionStorage.setItem(SUBJ_KEY, k); } catch { /* تخزين غير متاح */ } };
const subjectOfBook = k => Object.keys(SUBJECTS).find(s => k in SUBJECTS[s].books);
const subjectOfConcept = id => (SUBJECTS[String(id).split('.')[0]] ? String(id).split('.')[0] : 'chem');
const ALL_BOOKS = Object.assign({}, ...Object.values(SUBJECTS).map(x => x.books));
export const subjectHref = k => `#/foundation/subject/${k}`;
// آخر درس عرضه المعلم والدروس التي عرضها: على هذا الجهاز فقط (تفضيل واجهة، لا بيانات طلاب)
const SHOWN_KEY = 'itqan.fd.shown';
const readShown = () => { try { return JSON.parse(localStorage.getItem(SHOWN_KEY)) || {}; } catch { return {}; } };
export const lastShown = () => Object.entries(readShown()).map(([id, v]) => ({ id, ...v })).filter(x => allowedSubj(subjectOfConcept(x.id))).sort((a, b) => b.at - a.at)[0] || null;
const markShown = (id, title) => { const all = readShown(); all[id] = { title, at: Date.now() };
  try { localStorage.setItem(SHOWN_KEY, JSON.stringify(Object.fromEntries(Object.entries(all).sort((a, b) => b[1].at - a[1].at).slice(0, 300)))); } catch { /* تخزين غير متاح */ } };
// ترتيب ثابت للبدائل عند المعلم: الترتيب نفسه على الآيباد وعلى شاشة العرض (حروف البدائل لا تتغير بين التحضير والحصة)
const seeded = (a, seed) => { let h = 2166136261; for (const ch of seed) h = Math.imul(h ^ ch.charCodeAt(0), 16777619);
  const r = [...a]; for (let i = r.length - 1; i > 0; i--) { h = Math.imul(h ^ (h >>> 15), 2246822507) >>> 0; const j = h % (i + 1); [r[i], r[j]] = [r[j], r[i]]; } return r; };
const NOTE_KEY = 'itqan.fd.tnote';
const noteSeen = () => { try { return !!localStorage.getItem(NOTE_KEY); } catch { return false; } };
const shuffle = a => { const r = [...a]; for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; } return r; };
const ttl = (ic, html, tag = 'h2', size = 30) => `<${tag} class="ttl">${icon(ic, size)}<span>${html}</span></${tag}>`;
// «كيمياء 2-1 · الدرس 5-3»: الأرقام بشرطة تُعزل من اليسار لليمين، وإلا انقلبت في السطر العربي («1-2»)
const ltr = (s, esc) => `<bdi dir="ltr">${esc(s)}</bdi>`;
const bookName = (k, esc) => (ALL_BOOKS[k] || k).replace(/^(\S+) (.+)$/, (_, w, n) => `${esc(w)} ${ltr(n, esc)}`);
const bookRef = (b, esc) => {
  const [k, l] = String(b).split(':');
  return `${bookName(k, esc)} · الدرس ${ltr(l, esc)}`;
};
const bookOrder = () => Object.keys(S().books);
const tone = k => SUBJECTS[subjectOfBook(k)]?.tone[k] || 'navy';
// فهارس الكتب (data/curriculum/<المادة>.json): الخريطة مرتبة بالمقررات ثم الفصول ثم الدروس كما في الكتاب
const curricula = {};
const loadCurriculum = (k = SK) => (curricula[k] ||= fetch(new URL(`../data/curriculum/${k}.json`, location.href))
  .then(r => (r.ok ? r.json() : null)).catch(() => null).then(d => { if (!d) delete curricula[k]; return d; }));
// موضع المفهوم: أول درس له في ترتيب كتب مادته (كيمياء 1 ثم 2-1 ثم 2-2 ثم 3)
const placeOf = c => {
  const BOOK_ORDER = Object.keys(SUBJECTS[subjectOfConcept(c.id)]?.books || {});
  const refs = (c.books || []).map(b => { const [k, l] = b.split(':'); const [ch, n] = l.split('-').map(Number); return { b, k, ch, n, i: BOOK_ORDER.indexOf(k) }; })
    .filter(r => r.i >= 0).sort((x, y) => x.i - y.i || x.ch - y.ch || x.n - y.n);
  return refs[0] || null;
};

// مستوى الجاهزية بدل نسبة منخفضة محبطة (توصية مستشار الطلاب)
export function readinessLevel(pct) {
  if (pct >= 80) return { t: 'ذهبي', cls: 'gold' };
  if (pct >= 50) return { t: 'فضي', cls: 'silver' };
  if (pct >= 25) return { t: 'برونزي', cls: 'bronze' };
  return { t: 'في البداية', cls: 'start' };
}

// نص المحتوى: فقرات بسطر فارغ، وقوائم «- »، و**عريض**. يُهرَّب أولًا، والصيغ ‎$…$‎ تبقى كما هي لـ math.js.
const inline = (s, esc) => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
export function rich(s, esc) {
  return String(s || '').split(/\n{2,}/).map(par => {
    const lines = par.split('\n');
    if (lines.every(l => l.startsWith('- '))) return `<ul>${lines.map(l => `<li>${inline(l.slice(2), esc)}</li>`).join('')}</ul>`;
    return `<p>${lines.map(l => inline(l, esc)).join('<br>')}</p>`;
  }).join('');
}

// ---------- بطاقة المدخل في صفحة «الاستعداد للتحصيلي» ----------
export async function foundationEntry(ctx, box) {
  const { api, esc, state } = ctx;
  if (!box || !state.supabase) return;
  let m;
  try { m = await api(`/foundation/map?subject=${SUBJECTS.chem.num}`); } catch { return; }
  const lessons = m.concepts.filter(c => c.lesson);
  if (!lessons.length || !box.isConnected) return;
  const lv = readinessLevel(m.readiness.pct);
  const started = m.concepts.some(c => c.state !== 'new' || c.stage > 0);
  box.innerHTML = `<div class="fd-entry">
    <div class="fd-entry-txt">${ttl('layers', 'التأسيس <span class="badge info">اختياري</span>', 'h2', 30)}
      <p class="muted">دروس قصيرة (نحو 7 دقائق) تبني الفكرة من أساسها قبل التجميعات، لمن يحتاجها.</p>
      ${m.resume ? `<p class="small">أكمل من حيث توقفت: <b>${esc(m.resume.title)}</b></p>` : ''}</div>
    <div class="fd-entry-side">${started ? `<span class="fd-level ${lv.cls}">${esc(lv.t)}</span><span class="small muted">أتقنت ${m.readiness.mastered} من ${m.readiness.total}</span>` : ''}
      <a class="btn primary" href="${m.resume ? `#/foundation/${encodeURIComponent(m.resume.id)}` : subjectHref('chem')}">${m.resume ? 'أكمل الدرس' : started ? 'خريطة التأسيس' : 'ابدأ التأسيس'} ←</a></div></div>`;
  box.hidden = false;
}

// ---------- الصفحة: الكتب، أو كتاب واحد، أو الدرس ----------
// #/foundation: كتب آخر مادة فُتحت · #/foundation/subject/phys: كتب مادة · #/foundation/book/chem2-1: فصول كتاب واحد
// #/foundation/<المفهوم>: الدرس. المادة تُعرف من الكتاب أو المفهوم نفسه.
export async function pageFoundation(ctx, arg, sub, extra) {
  if (ctx.teacher) teacherDefault(ctx.state);
  if (arg !== null && sub !== 'present' && arg !== 'qs') presentOff();
  if (ctx.teacher && tahsiliScope()) {
    const want = ['class', 'bank', 'subject'].includes(arg) ? sub : arg === 'book' ? subjectOfBook(decodeURIComponent(sub || ''))
      : arg === 'qs' ? decodeURIComponent(sub || '').split('~')[0] : arg ? subjectOfConcept(decodeURIComponent(arg)) : null;
    if (SUBJECTS[want] && !allowedSubj(want)) return notMine(ctx, want);
    if (!allowedSubj(SK)) useSubject(myKeys()[0]);
  }
  if (arg === 'class') { if (SUBJECTS[sub]) useSubject(sub); return classPage(ctx); }
  // أسئلة التجميعات للعرض: اختيار الوحدة، ثم العرض (qs/<المادة>~u<الوحدة> أو qs/<المادة>~c~<المفهوم>)
  if (arg === 'bank') { if (SUBJECTS[sub]) useSubject(sub); return bankPage(ctx); }
  if (arg === 'qs') return qsPage(ctx, decodeURIComponent(sub || ''));
  if (arg === 'subject') { if (!SUBJECTS[sub]) { location.replace('#/foundation'); return; } useSubject(sub); return mapPage(ctx, null); }
  if (arg === 'book') { const k = sub ? decodeURIComponent(sub) : null; if (subjectOfBook(k)) useSubject(subjectOfBook(k)); return mapPage(ctx, k); }
  if (arg && sub === 'plan') { useSubject(subjectOfConcept(arg)); return planPage(ctx, arg); }
  if (arg) { useSubject(subjectOfConcept(decodeURIComponent(arg))); return lessonPage(ctx, arg, sub === 'present', extra); }
  presentOff();
  return mapPage(ctx, null);
}
// رابط قديم أو محفوظ لمادة غير مسندة
function notMine({ esc, $app }, k) {
  presentOff();
  $app.innerHTML = `<div class="empty"><h2>${esc(SUBJECTS[k].title)} غير مسندة لك في التحصيلي</h2><p>المسند لك: ${esc(tahsiliNames(tahsiliScope()))}. لتغيير الإسناد تواصل مع مالك المشروع.</p>
    <a class="btn primary" href="${subjectHref(myKeys()[0])}">افتح ${esc(SUBJECTS[myKeys()[0]].title)}</a></div>`;
}
// المعلم: تُفتح مادة تخصصه أول مرة (من مقرراته غير التحصيلي)، ويبقى له التنقل بين المواد. تفضيل واجهة فقط لا صلاحية
let defaulted = false;
function teacherDefault(state) {
  if (defaulted) return;
  defaulted = true;
  try { if (sessionStorage.getItem(SUBJ_KEY)) return; } catch { /* تخزين غير متاح */ }
  const own = (state.courses || []).filter(c => c.kind !== 'tahsili');
  const k = Object.keys(SUBJECTS).find(x => own.some(c => c.subjectId === x))
    || Object.keys(SUBJECTS).find(x => own.some(c => `${c.subject || ''} ${c.code || ''} ${c.title || ''}`.includes(SUBJECTS[x].title.slice(2))));
  if (k) useSubject(k);
}
export const bookHref = k => `#/foundation/book/${encodeURIComponent(k)}`;

// «درس واحد · درسان · 3 دروس · 11 درسًا» (العدد مع المعدود كما يُكتب بالعربية)
const count = (n, [one, two, few, many]) => (n === 1 ? one : n === 2 ? two : `${n} ${n >= 3 && n <= 10 ? few : many}`);
const LESSONS = ['درس واحد', 'درسان', 'دروس', 'درسًا'];
// فصل وصل عنوانه من الفهرس ولم تصل عناوين دروسه بعد: لا نخترع دروسًا
const NO_LESSONS = 'عناوين الدروس لم تُدرج بعد';
const totalLessons = bk => bk.chapters.reduce((n, ch) => n + ch.lessons.length, 0);
const CHAPTERS = ['فصل واحد', 'فصلان', 'فصول', 'فصلًا'];
// الفصول المفتوحة في كل كتاب تبقى كما تركها المستخدم حين يعود إليه (أو بعد اعتماد درس)
const opened = {};
let lastConcept = null; // آخر درس فُتح: يُفتح فصله عند العودة إلى كتابه
let focusTitle = false; // الانتقال بين الكتب: ينتقل التركيز إلى عنوان الكتاب لقارئ الشاشة

async function mapPage(ctx, bookId) {
  const { api, esc, $app, fail, toast } = ctx;
  const reviewer = !!ctx.reviewer;
  const classLink = () => `<a class="btn" href="#/foundation/bank/${SK}">${line('mcq', 17)}أسئلة التجميعات</a><a class="btn" href="#/foundation/class">${line('users', 17)}إتقان طلابي</a>`;
  const [m, admin, cls] = await Promise.all([api(`/foundation/map?subject=${S().num}`), reviewer ? api('/foundation/admin').catch(() => null) : null,
    ctx.teacher && bookId ? api(`/foundation/class?subject=${S().num}`).catch(() => null) : null]);
  const shown = ctx.teacher ? readShown() : {};
  // إتقان طلاب المعلم في المفهوم (من الدالة نفسها لصفحة «إتقان طلابي»): يظهر فقط حين يكون للمعلم طلاب
  const classOf = id => { if (!cls?.students?.length) return '';
    const n = cls.students.length, mm = cls.students.filter(x => x.states[id] === 'mastered').length, rv = cls.students.filter(x => x.states[id] === 'review').length;
    return `<span class="small fd-cls">أتقنه ${mm} من ${n}${rv ? ` · <span class="fc-rv">يحتاج مراجعة ${rv}</span>` : ''}</span>`; };
  const byId = Object.fromEntries(m.concepts.map(c => [c.id, c]));
  const status = Object.fromEntries((admin || []).map(a => [a.id, a]));
  const core = m.concepts.filter(c => c.scope === 'core');
  const visible = core.filter(c => c.lesson);
  const lv = readinessLevel(m.readiness.pct);
  const cur = await loadCurriculum();
  const book = k => cur?.books?.find(x => x.id === k);
  const lessonTitle = ref => book(ref.split(':')[0])?.chapters.flatMap(ch => ch.lessons).find(l => l.id === ref)?.title;
  const placed = (core.length ? m.concepts : []).map(c => ({ c, p: placeOf(c) })).filter(x => x.p)
    .sort((x, y) => x.p.i - y.p.i || x.p.ch - y.p.ch || x.p.n - y.p.n);
  // الكتب بترتيبها: من الفهرس إن وُجد، وإلا من مواضع المفاهيم
  const books = cur ? bookOrder().filter(k => book(k)) : bookOrder().filter(k => placed.some(x => x.p.k === k));
  if (bookId && !books.includes(bookId)) { location.replace(subjectHref(SK)); return; }
  const going = c => c.lesson && c.stage > 0 && !c.completed;
  // ملخص مجموعة مفاهيم: المتاح منها، وما أكمله الطالب، وما أتقنه (الإكمال غير الإتقان)، وحالة الاعتماد للفريق
  const teacher = !!m.teacher;
  const tally = cs => ({
    ready: cs.filter(c => c.lesson).length, done: cs.filter(c => c.lesson && c.completed).length, going: cs.filter(going).length,
    mastered: cs.filter(c => c.state === 'mastered').length, started: cs.some(c => c.state !== 'new' || c.stage > 0),
    approved: cs.filter(c => status[c.id]?.status === 'approved').length, draft: cs.filter(c => status[c.id]?.status === 'draft').length,
  });
  const inBook = k => placed.filter(x => x.p.k === k).map(x => x.c);
  const prereqNote = c => {
    const weak = c.prereqs.map(id => byId[id]).filter(p => p && p.scope === 'core' && p.state !== 'mastered');
    return weak.length ? `<span class="small muted">يُستحسن قبله: ${weak.map(p => esc(p.title)).join('، ')}</span>` : '';
  };
  const stBadge = st => (m.preview ? '' : `<span class="fd-st ${st.cls}">${st.t}</span>`);
  // here: الدرس المعروض فيه المفهوم، فلا يتكرر في السطر (تُذكر مواضعه الأخرى فقط)
  const row = (c, here) => {
    const st = STATES[c.state] || STATES.new;
    const a = status[c.id];
    const refs = (c.books || []).filter(r => r !== here);
    const go = teacher ? (c.lesson ? `<a class="linklike fd-prep" href="#/foundation/${encodeURIComponent(c.id)}">تحضير</a><a class="linklike fd-prep" href="#/foundation/${encodeURIComponent(c.id)}/plan">خطة الحصة</a>` : '<span class="small muted">الدرس قيد الإعداد</span>')
      : c.lesson ? `<a class="btn ${c.state === 'review' || going(c) ? 'primary' : ''}" href="#/foundation/${encodeURIComponent(c.id)}">${
      m.preview ? 'معاينة' : going(c) ? 'أكمل الدرس' : c.state === 'review' ? 'راجع الدرس' : c.completed ? 'افتح الدرس' : 'ابدأ الدرس'}</a>` : '<span class="small muted">الدرس قيد الإعداد</span>';
    return `<li class="fd-node" data-concept="${esc(c.id)}">
      <span class="fd-dot ${st.cls}" aria-hidden="true"></span>
      <div class="fd-node-body"><b>${esc(c.title)}</b>
        ${refs.length ? `<span class="small muted">${here ? 'يرد أيضًا في ' : ''}${refs.map(r => `${bookRef(r, esc)}${lessonTitle(r) ? `: ${esc(lessonTitle(r))}` : ''}`).join('، ')}</span>` : ''}
        <span class="small muted">${c.scope === 'stub' ? 'مفهوم سابق تعتمد عليه الدروس التالية · ' : ''}${c.minutes ? `نحو ${c.minutes} دقائق · ` : ''}${c.questions ? `${c.questions} سؤالًا في التجميعات` : 'لا أسئلة مربوطة بعد'}${c.completed ? ' · أكملت الدرس' : ''}</span>
        ${m.preview ? '' : prereqNote(c)}${teacher ? `${classOf(c.id)}${shown[c.id] ? '<span class="small fd-shown">عرضته في الحصة</span>' : ''}` : ''}
        ${a?.status ? `<span class="small">${a.status === 'approved' ? '<span class="badge ok">معتمد</span>' : '<span class="badge warn">مسودة</span>'} النسخة ${a.version} · ${a.learners ? `بدأه ${a.learners} من الطلاب` : 'لم يبدأه طالب بعد'}</span>` : ''}</div>
      <div class="fd-node-acts">${stBadge(st)}
        ${go}
        ${teacher && c.lesson ? `<a class="btn fd-show-btn" href="#/foundation/${encodeURIComponent(c.id)}/present" data-present title="اعرض في الحصة">${line('screen', 16)}اعرض</a>` : ''}
        ${!m.preview && c.questions ? `<button type="button" class="fd-quick" data-quick="${esc(c.id)}">${line('next', 15)}تحدٍّ سريع</button>` : ''}
        ${a?.status ? `<button type="button" data-status="${esc(c.id)}" data-to="${a.status === 'approved' ? 'draft' : 'approved'}">${a.status === 'approved' ? 'إرجاع إلى مسودة' : 'اعتماد الدرس'}</button>` : ''}</div>
    </li>`;
  };
  // درس يغطيه مفهوم شُرح في كتاب سابق (مثل التركيب النسبي في كيمياء 1 و 2-1): بطاقة إحالة بحالة الإتقان نفسها وزر يفتح الدرس
  const linked = c => {
    const st = STATES[c.state] || STATES.new, p = placeOf(c);
    return `<li class="fd-node fd-link" data-concept="${esc(c.id)}">
      <span class="fd-dot ${st.cls}" aria-hidden="true"></span>
      <div class="fd-node-body"><b>${esc(c.title)}</b>
        <span class="small fd-where">${line('book', 14)}مشروح في ${bookName(p.k, esc)} · الفصل ${ltr(String(p.ch), esc)} · الإتقان مشترك بين الكتابين</span></div>
      <div class="fd-node-acts">${stBadge(st)}
        ${c.lesson ? `<a class="btn" href="#/foundation/${encodeURIComponent(c.id)}">${teacher ? 'افتح الدرس' : m.preview ? 'معاينة' : c.completed ? 'افتح الدرس' : 'اذهب إلى الدرس'}</a>` : '<span class="small muted">الدرس قيد الإعداد</span>'}</div>
    </li>`;
  };
  // سطر الملخص: للطالب المتاح والمكتمل والمتقن، وللفريق المعتمد والمسودات. أرقام حقيقية فقط، وبلا «0 من …» محبط قبل البدء
  const summary = (t, short) => {
    if (teacher) return t.ready ? `<span class="small">دروس جاهزة للعرض: <b>${t.ready}</b></span>` : '<span class="small muted">دروس التأسيس قيد الإعداد</span>';
    if (m.preview) return `${t.approved ? `<span class="badge ok">${t.approved} معتمد</span>` : ''}${t.draft ? `<span class="badge warn">${t.draft} مسودة</span>` : ''}${!t.approved && !t.draft ? '<span class="small muted">لا دروس بعد</span>' : ''}`;
    if (!t.ready) return '<span class="small muted">دروس التأسيس قيد الإعداد</span>';
    const avail = `<span class="small">دروس التأسيس المتاحة: <b>${t.ready}</b></span>`;
    if (!t.started && !t.done) return `${avail}${short ? '' : '<span class="small muted">لم تبدأ بعد</span>'}`;
    return `${avail}<span class="small">أكملت ${t.done} من ${t.ready}</span>${t.mastered ? `<span class="fd-st s3">أتقنت ${t.mastered}</span>` : ''}${
      short ? '' : `<span class="bar ok fd-bar-mini" role="img" aria-label="أكملت ${t.done} من ${t.ready} دروس متاحة"><span style="width:${Math.round(100 * t.done / t.ready)}%"></span></span>`}`;
  };
  const who = teacher ? ' (عرض المعلم)' : ' (معاينة الفريق)';
  const crumbs = bookId
    ? `<div class="crumbs">${m.preview ? '' : '<a href="#/tahsili">الاستعداد للتحصيلي</a> ‹ '}<a href="${subjectHref(SK)}">التأسيس · ${esc(S().title)}${m.preview ? who : ''}</a> ‹ ${bookName(bookId, esc)}</div>`
    : `<div class="crumbs">${m.preview ? `التأسيس${who}` : '<a href="#/tahsili">الاستعداد للتحصيلي</a> ‹ التأسيس'}</div>`;
  const previewNote = teacher ? (noteSeen() ? `<div class="fd-tbar">${classLink()}</div>` : `<div class="notice info fd-tnote"><span>دروس التأسيس المعتمدة فقط، بإجاباتها وتفسيراتها لتشرح بها. اضغط «اعرض» بجانب الدرس لعرضه على الشاشة. إجاباتك لا تُحفظ.</span>
      <span class="actions">${classLink()}<button type="button" class="linklike" id="fd-tnote-x">فهمت</button></span></div>`)
    : m.preview ? `<p class="notice info">معاينة: يرى الفريق كل الدروس ومنها المسودات، ولا تُحفظ إجاباته. الطالب لا يرى الدرس حتى يُعتمد.${reviewer ? '' : ' الاعتماد للمراجع العلمي ومالك المشروع.'}</p>` : '';

  if (!bookId) {
    // ---------- المواد: تظهر للفريق كل مادة لها مفاهيم، وللطالب كل مادة فيها درس منشور ----------
    const shown = (await Promise.all(mySubjects().map(async ([k, x]) => {
      if (k === SK) return k;
      const mm = await api(`/foundation/map?subject=${x.num}`).catch(() => null);
      return mm && (mm.preview && !mm.teacher ? mm.concepts.length : mm.concepts.some(c => c.lesson)) ? k : null;
    }))).filter(Boolean);
    const subjNav = shown.length > 1 ? `<nav class="fd-switch fd-subj" aria-label="المادة">${shown.map(k => `<a href="${subjectHref(k)}" class="${k === SK ? 'on' : ''}" ${k === SK ? 'aria-current="page"' : ''} data-subject="${k}"><span>${esc(SUBJECTS[k].title)}</span></a>`).join('')}</nav>` : '';
    // ---------- بطاقات الكتب ----------
    const tile = k => {
      const bk = book(k), t = tally(inBook(k));
      const chs = bk?.chapters.length, total = bk?.chapters.reduce((n, ch) => n + ch.lessons.length, 0);
      return `<li><a class="card fd-tile t-${tone(k)}" href="${bookHref(k)}" data-book="${esc(k)}">
        <span class="fd-tile-top">${icon('book', 44, tone(k))}${bk?.grade ? `<span class="fd-tile-grade small">${esc(bk.grade)}</span>` : ''}</span>
        <h3 class="fd-tile-name">${bookName(k, esc)}</h3>
        ${bk ? `<span class="small muted">${count(chs, CHAPTERS)}${total ? ` · ${count(total, LESSONS)}` : ''}</span>` : ''}
        <span class="fd-tile-sum">${summary(t)}</span>
        <span class="fd-tile-go small">افتح الكتاب ${line('next', 15)}</span>
      </a></li>`;
    };
    $app.innerHTML = `${crumbs}
      ${subjNav}
      <section class="hero banner fd-hero"><div class="hero-ic">${icon('layers', 64)}<div>
        <span class="eyebrow">${icon('spark', 18)} ${teacher ? 'للعرض في حصص التحصيلي' : 'اختياري لمن يحتاج بناء الأساس'}</span>
        <h1>التأسيس · ${esc(S().title)}</h1>
        <p class="muted">${teacher ? 'لكل مفهوم درس قصير بسبع مراحل، ثم أسئلة من التجميعات. اعرضه على طلابك مرحلة مرحلة، واكشف الإجابة بعد أن يجيبوا.'
          : 'لكل مفهوم درس قصير بسبع مراحل، ثم أسئلة من التجميعات. حالة المفهوم تتغير بأدائك في الأسئلة، لا بمجرد إكمال الدرس.'}</p></div></div></section>
      ${previewNote}
      ${(!m.preview || teacher) && !visible.length ? '<p class="notice info">لم تُنشر دروس التأسيس بعد؛ ستظهر هنا حين يعتمدها المراجع.</p>' : ''}
      ${m.resume && !m.preview ? `<section class="card fd-resume"><span>${icon('history', 28)} أكمل من حيث توقفت: <b>${esc(m.resume.title)}</b> · ${esc(STAGES[Math.min(m.resume.stage, 7) - 1] || '')}</span>
        <a class="btn primary" href="#/foundation/${encodeURIComponent(m.resume.id)}">أكمل ←</a></section>` : ''}
      <section class="fd-shelf" aria-labelledby="fd-shelf-h">
        <div class="section-title"><h2 id="fd-shelf-h" class="ttl">${icon('book', 30)}<span>اختر الكتاب</span></h2></div>
        <ul class="fd-books">${books.map(tile).join('')}</ul>
      </section>
      ${m.preview ? '' : `<div class="grid2 fd-top">
        <section class="card fd-ready">${ttl('target', 'جاهزيتي للتحصيلي')}
          <div class="fd-ready-row"><span class="fd-level big ${lv.cls}">${esc(lv.t)}</span>
            <div><b>${m.readiness.pct}%</b> <span class="small muted">تقديري</span><div class="bar"><span style="width:${m.readiness.pct}%"></span></div>
            <span class="small">أتقنت ${m.readiness.mastered} من ${m.readiness.total} مفاهيم أساسية</span></div></div>
          <p class="small muted">تقدير داخلي في «إتقان» يزن كل مفهوم بعدد أسئلته في التجميعات، وليس درجة رسمية ولا توقعًا لدرجة هيئة تقويم التعليم (قياس).</p>
        </section>
        <section class="card">${ttl('chart', 'كيف تتغير حالة المفهوم؟')}
          <ul class="fd-legend">${Object.entries(STATES).map(([k, s]) => `<li><span class="fd-dot ${s.cls}"></span><b>${s.t}</b> <span class="small muted">${{
            new: 'لم تجب عن أسئلته بعد.', learning: 'بدأت، والأداء لم يثبت بعد.',
            review: 'أخطأت في آخر إجابتين بعد أداء جيد، أو مضى 21 يومًا على إتقانه.',
            mastered: '4 صحيحة على الأقل من آخر 5 إجابات، في جلستين مختلفتين وبمستويين مختلفين.' }[k]}</span></li>`).join('')}</ul>
        </section></div>`}`;
    $app.querySelectorAll('.fd-tile').forEach(a => { a.addEventListener('click', () => { focusTitle = true; }); });
    bindNote(ctx, () => mapPage(ctx, bookId));
    return;
  }

  // ---------- كتاب واحد: فصوله قابلة للطي، وكل درس من الكتاب بمفاهيمه ----------
  const bk = book(bookId), inThis = placed.filter(x => x.p.k === bookId), t = tally(inThis.map(x => x.c));
  const bi = books.indexOf(bookId), prevB = books[bi - 1], nextB = books[bi + 1];
  const chId = n => `fd-ch-${bookId}-${n}`;
  const lessonItems = l => {
    // المفهوم المشروح في هذا الدرس، وإلا مفهوم شُرح في كتاب سابق، وإلا «قيد الإعداد» بلا أزرار
    const own = inThis.filter(x => x.p.b === l.id).map(x => row(x.c, l.id)).join('');
    if (own) return own;
    const also = m.concepts.filter(c => (c.books || []).includes(l.id) && placeOf(c)?.b !== l.id);
    if (also.length) return also.map(linked).join('');
    return `<li class="fd-node fd-todo"><span class="fd-dot s0" aria-hidden="true"></span>
      <div class="fd-node-body"><span class="small muted">درس التأسيس قيد الإعداد</span></div></li>`;
  };
  let chapters = [];
  if (bk) {
    chapters = bk.chapters.map(ch => ({ ch, t: tally(inThis.filter(x => x.p.ch === ch.number).map(x => x.c)), cs: inThis.filter(x => x.p.ch === ch.number).map(x => x.c) }));
    if (!opened[bookId]) {
      // يُفتح فصل آخر درس زاره، أو فصل الدرس الجاري، أو أول فصل فيه درس متاح لم يكمله، وإلا الفصل الأول
      const pick = chapters.find(x => x.cs.some(c => c.id === lastConcept)) || chapters.find(x => x.cs.some(c => c.id === m.resume?.id))
        || chapters.find(x => x.cs.some(going)) || (teacher ? chapters.find(x => x.cs.some(c => c.lesson)) : null) || (m.preview ? null : chapters.find(x => x.cs.some(c => c.lesson && !c.completed))) || chapters[0];
      opened[bookId] = new Set(pick ? [pick.ch.number] : []);
    } else if (lastConcept) {
      const back = chapters.find(x => x.cs.some(c => c.id === lastConcept));
      if (back) opened[bookId].add(back.ch.number);
    }
  }
  const open = opened[bookId] || new Set();
  const allOpen = () => chapters.length && chapters.every(x => open.has(x.ch.number));
  const chapter = ({ ch, t: ct }) => {
    const isOpen = open.has(ch.number);
    return `<section class="card fd-chap" data-ch="${ch.number}">
      <h2 class="fd-chap-h"><button type="button" class="fd-chap-btn" aria-expanded="${isOpen}" aria-controls="${chId(ch.number)}" data-toggle="${ch.number}">
        <span class="fd-chap-n" aria-hidden="true">${ltr(String(ch.number), esc)}</span>
        <span class="fd-chap-txt"><span class="fd-chap-k small">الفصل ${ltr(String(ch.number), esc)}</span><span class="fd-chap-t">${esc(ch.title)}</span>
          <span class="fd-chap-meta"><span class="small muted">${ch.lessons.length ? count(ch.lessons.length, LESSONS) : NO_LESSONS}</span>${summary(ct, true)}</span></span>
        ${line('chev', 22, 'fd-chev')}
      </button></h2>
      <div class="fd-chap-body" id="${chId(ch.number)}" ${isOpen ? '' : 'hidden'}>
        ${ch.lessons.length ? '' : `<p class="small muted fd-nolessons">${NO_LESSONS}</p>`}<ol class="fd-lessons">${ch.lessons.map(l => `<li class="fd-les">
          <h3 class="fd-les-h"><span class="fd-les-n">${ltr(l.id.split(':')[1], esc)}</span><span>${esc(l.title)}</span></h3>
          <ul class="fd-map">${lessonItems(l)}</ul></li>`).join('')}</ol>
      </div></section>`;
  };
  const sw = k => `<a href="${bookHref(k)}" class="${k === bookId ? 'on' : ''}" ${k === bookId ? 'aria-current="page"' : ''} data-book="${esc(k)}"><span>${bookName(k, esc)}</span></a>`;
  $app.innerHTML = `${crumbs}
    <nav class="fd-switch" aria-label="كتب ${esc(S().title)}">${books.map(sw).join('')}</nav>
    ${previewNote}
    <header class="card fd-bookhead">
      ${icon('book', 56, tone(bookId))}
      <div class="fd-bookhead-txt">
        <h1 id="fd-book-title" tabindex="-1">${bookName(bookId, esc)}</h1>
        <p class="small muted">${bk?.grade ? `${esc(bk.grade)} · ` : ''}${bk ? `${count(bk.chapters.length, CHAPTERS)}${totalLessons(bk) ? ` · ${count(totalLessons(bk), LESSONS)}` : ''}` : ''}</p>
        <div class="fd-bookhead-sum">${summary(t)}</div>
      </div>
    </header>
    ${bk ? `<div class="fd-chaps-bar"><span class="small muted">اضغط على الفصل لعرض دروسه</span>
      <button type="button" id="fd-all" aria-controls="${chapters.map(x => chId(x.ch.number)).join(' ')}">${allOpen() ? 'اطوِ كل الفصول' : 'افتح كل الفصول'}</button></div>
      ${chapters.map(chapter).join('')}`
    : `<section class="card"><ul class="fd-map">${inThis.map(x => row(x.c)).join('')}</ul></section>`}
    <nav class="fd-pager" aria-label="الكتاب السابق والتالي">
      ${prevB ? `<a class="btn" href="${bookHref(prevB)}" data-book="${esc(prevB)}">${line('prev', 16)}<span>${bookName(prevB, esc)}</span></a>` : '<span></span>'}
      <a class="btn" href="${subjectHref(SK)}">كل الكتب</a>
      ${nextB ? `<a class="btn" href="${bookHref(nextB)}" data-book="${esc(nextB)}"><span>${bookName(nextB, esc)}</span>${line('next', 16)}</a>` : '<span></span>'}
    </nav>`;
  lastConcept = null;
  bindNote(ctx, () => mapPage(ctx, bookId));
  const setOpen = (btn, on) => {
    const n = Number(btn.dataset.toggle);
    btn.setAttribute('aria-expanded', String(on));
    document.getElementById(chId(n)).hidden = !on;
    if (on) open.add(n); else open.delete(n);
  };
  const allBtn = document.getElementById('fd-all');
  const syncAll = () => { if (allBtn) allBtn.textContent = allOpen() ? 'اطوِ كل الفصول' : 'افتح كل الفصول'; };
  $app.querySelectorAll('[data-toggle]').forEach(b => { b.onclick = () => { setOpen(b, b.getAttribute('aria-expanded') !== 'true'); syncAll(); }; });
  if (allBtn) allBtn.onclick = () => { const on = !allOpen(); $app.querySelectorAll('[data-toggle]').forEach(b => setOpen(b, on)); syncAll(); };
  $app.querySelectorAll('a[data-book]').forEach(a => { a.addEventListener('click', () => { focusTitle = true; }); });
  if (focusTitle) { focusTitle = false; document.getElementById('fd-book-title')?.focus({ preventScroll: true }); }
  $app.querySelectorAll('[data-quick]').forEach(b => { b.onclick = () => startConceptPractice(ctx, b.dataset.quick, b); });
  $app.querySelectorAll('[data-status]').forEach(b => {
    b.onclick = async () => {
      b.disabled = true;
      const id = b.dataset.status;
      try {
        await api('/foundation/status', { method: 'POST', body: { concept: id, status: b.dataset.to } });
        toast(b.dataset.to === 'approved' ? 'اعتُمد الدرس وصار يظهر للطلاب' : 'أُرجع الدرس إلى مسودة');
        await mapPage(ctx, bookId);
        // يبقى التركيز على زر الدرس نفسه بعد إعادة الرسم (لوحة المفاتيح وقارئ الشاشة)
        $app.querySelector(`[data-status="${CSS.escape(id)}"]`)?.focus({ preventScroll: true });
      } catch (e) { fail(e); b.disabled = false; }
    };
  });
}

// ---------- إتقان طلابي (للمعلم): حالة طلابه في مفاهيم المادة، ومقترح لما يُشرح في الحصة ----------
// الحالة من أداء الطلاب في الأسئلة (قاعدة البيانات)، وإكمال الدرس يُعرض منفصلًا عنها.
let fcSection = '';
async function classPage(ctx) {
  const { api, esc, $app } = ctx;
  const [m, cl] = await Promise.all([api(`/foundation/map?subject=${S().num}`), api(`/foundation/class?subject=${S().num}`)]);
  const sections = [...new Set(cl.students.map(x => x.section).filter(Boolean))].sort((a, b) => a.localeCompare(b, 'ar'));
  if (fcSection && !sections.includes(fcSection)) fcSection = '';
  const studs = cl.students.filter(x => !fcSection || x.section === fcSection);
  const N = studs.length;
  const order = c => { const p = placeOf(c); return p ? [p.i, p.ch, p.n] : [99, 0, 0]; };
  const cs = m.concepts.filter(c => c.lesson && c.scope === 'core')
    .sort((a, b) => { const x = order(a), y = order(b); return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; });
  const stat = c => {
    const t = { s3: 0, s2: 0, s1: 0, done: 0, review: [], learning: [] };
    studs.forEach(x => {
      const st = x.states[c.id];
      if (st === 'mastered') t.s3++;
      else if (st === 'review') { t.s2++; t.review.push(x); } else if (st === 'learning') { t.s1++; t.learning.push(x); }
      if (x.done.includes(c.id)) t.done++;
    });
    t.s0 = N - t.s3 - t.s2 - t.s1;
    // الحاجة: من بدأ المفهوم ولم يثبت أداؤه (يحتاج مراجعة وزنه 1، قيد التعلم نصف)، مضروبة في عدد أسئلة المفهوم في التجميعات.
    // المفهوم الذي لم يبدأه أحد لا يتقدم على مفهوم يتعثر فيه الطلاب فعلًا.
    t.need = N ? (t.s2 + t.s1 * 0.5) / N : 0;
    t.score = t.need * (c.questions || 0);
    return t;
  };
  const rows = cs.map(c => ({ c, t: stat(c) }));
  const byQ = (a, b) => b.c.questions - a.c.questions;
  const struggling = rows.filter(r => r.c.questions > 0 && r.t.score > 0).sort((a, b) => b.t.score - a.t.score || byQ(a, b));
  // ستة مقترحات: ما يتعثر فيه الطلاب أولًا، ثم أكثر المفاهيم أسئلة مما لم يبدؤوه بعد
  const pick = [...struggling, ...rows.filter(r => r.c.questions > 0 && !r.t.score && r.t.s3 < N).sort(byQ)].slice(0, 6);
  const active = rows.filter(r => r.t.s3 + r.t.s2 + r.t.s1 + r.t.done > 0);
  const who = x => esc(x.name || x.username);
  const dist = t => `<span class="fc-dist" role="img" aria-label="متقن ${t.s3}، يحتاج مراجعة ${t.s2}، قيد التعلم ${t.s1}، لم يبدأ ${t.s0}">${
    [['s3', t.s3], ['s2', t.s2], ['s1', t.s1]].map(([k, v]) => (v ? `<span class="${k}" style="width:${(100 * v / N).toFixed(1)}%"></span>` : '')).join('')}</span>`;
  const names = (label, xs) => (xs.length ? `<span class="small"><b>${label}:</b> ${xs.slice(0, 8).map(who).join('، ')}${xs.length > 8 ? ` و${xs.length - 8} غيرهم` : ''}</span>` : '');
  const anyData = rows.some(r => r.t.s3 + r.t.s2 + r.t.s1 > 0);
  const card = ({ c, t }) => `<li class="card">
    <h3>${esc(c.title)}</h3>
    <span class="small muted">${(c.books || []).slice(0, 1).map(b => bookRef(b, esc)).join('')} · ${c.questions} سؤالًا في التجميعات</span>
    ${N && anyData && t.s3 + t.s2 + t.s1 === 0 ? '<span class="small muted">لم يبدأه طلابك بعد · من أكثر المفاهيم أسئلة في التجميعات</span>' : ''}
    ${N && anyData && t.s3 + t.s2 + t.s1 > 0 ? `${dist(t)}<ul class="fc-counts"><li class="s3">متقن <b>${t.s3}</b></li><li class="s2">يحتاج مراجعة <b>${t.s2}</b></li><li class="s1">قيد التعلم <b>${t.s1}</b></li><li class="s0">لم يبدأ <b>${t.s0}</b></li></ul>
      <span class="small muted">أكمل الدرس ${t.done} من ${N} (الإكمال غير الإتقان)</span>${names('يحتاج مراجعة', t.review)}` : ''}
    <div class="fc-acts"><a class="btn fd-show-btn" href="#/foundation/${encodeURIComponent(c.id)}/present">${line('screen', 16)}اعرض</a>
      <a class="linklike" href="#/foundation/${encodeURIComponent(c.id)}/plan">خطة الحصة</a>
      ${N ? `<button type="button" class="linklike" data-send="${esc(c.id)}">أرسل لطلابي</button>` : ''}</div></li>`;
  const perStudent = studs.map(x => {
    const v = Object.values(x.states);
    return { x, s3: v.filter(st => st === 'mastered').length, s2: v.filter(st => st === 'review').length, s1: v.filter(st => st === 'learning').length, done: x.done.length };
  });
  const nav = mySubjects().length < 2 ? '' : `<nav class="fd-switch fd-subj" aria-label="المادة">${mySubjects().map(([k, x]) => `<a href="#/foundation/class/${k}" class="${k === SK ? 'on' : ''}" ${k === SK ? 'aria-current="page"' : ''}><span>${esc(x.title)}</span></a>`).join('')}</nav>`;
  $app.innerHTML = `<div class="crumbs"><a href="${subjectHref(SK)}">التأسيس · ${esc(S().title)}</a> ‹ إتقان طلابي</div>
    ${nav}
    <section class="hero banner fd-hero"><div class="hero-ic">${icon('users', 60)}<div>
      <h1>إتقان طلابي · ${esc(S().title)}</h1>
      <p class="muted">حالة كل مفهوم من أداء طلابك في أسئلته، وإكمال الدرس خطوة منفصلة لا تعني الإتقان. المقترح للحصة يقدّم المفهوم الأضعف عند طلابك والأكثر أسئلة في التجميعات.</p></div></div></section>
    ${sections.length > 1 ? `<div class="fc-filters"><label for="fc-sec">الشعبة</label><select id="fc-sec"><option value="">كل الشعب (${cl.students.length})</option>${
      sections.map(x => `<option value="${esc(x)}" ${x === fcSection ? 'selected' : ''}>${esc(x)} (${cl.students.filter(y => y.section === x).length})</option>`).join('')}</select></div>` : ''}
    ${!cl.students.length ? '<p class="notice info">لا يوجد طلاب مسندون لك في التحصيلي بعد. المقترح أدناه مرتب بعدد أسئلة المفهوم في التجميعات فقط.</p>'
      : `<p class="small muted">${count(N, ['طالب واحد', 'طالبان', 'طلاب', 'طالبًا'])}${fcSection ? ` في ${esc(fcSection)}` : ''} · بدأ دروس التأسيس في ${esc(S().title)}: ${studs.filter(x => Object.keys(x.states).length || x.done.length).length}</p>`}
    ${cs.length ? `<section aria-labelledby="fc-pick-h"><div class="section-title"><h2 id="fc-pick-h" class="ttl">${icon('target', 30)}<span>${anyData ? 'ابدأ حصتك بهذا' : 'الأكثر ورودًا في التجميعات'}</span></h2></div>
      ${anyData ? '' : `<p class="small muted">${N ? 'لم يُجب طلابك عن أسئلة هذه المادة بعد؛ ' : ''}يظهر المقترح المبني على أداء طلابك بعد أن يجيبوا. هذه أكثر المفاهيم أسئلة في التجميعات.</p>`}
      ${N && anyData ? '<div class="fc-legend"><span><i class="s3"></i>متقن</span><span><i class="s2"></i>يحتاج مراجعة</span><span><i class="s1"></i>قيد التعلم</span><span><i class="s0"></i>لم يبدأ</span></div>' : ''}
      <ul class="fc-pick">${pick.map(card).join('')}</ul></section>` : '<p class="notice info">لا توجد دروس تأسيس معتمدة في هذه المادة بعد.</p>'}
    ${N ? `<section class="card"><h2 class="ttl">${icon('chart', 28)}<span>خريطة الإتقان</span></h2>
      ${active.length ? `<p class="small muted">كل خلية حالة طالب في مفهوم: م متقن، ر يحتاج مراجعة، ت قيد التعلم، والفارغة لم يبدأ. و● تعني أنه أكمل الدرس.</p>
        <div class="table-wrap fc-heat-wrap"><table class="fc-heat"><thead><tr><th class="fc-who">الطالب</th>${active.map(({ c }) => `<th><a href="#/foundation/${encodeURIComponent(c.id)}" title="${esc(c.title)}"><span>${esc(c.title)}</span></a></th>`).join('')}</tr></thead>
        <tbody>${studs.map(x => `<tr><th class="fc-who">${who(x)}${x.section ? ` <span class="small muted">${esc(x.section)}</span>` : ''}</th>${active.map(({ c }) => {
          const st = x.states[c.id], k = { mastered: ['s3', 'م'], review: ['s2', 'ر'], learning: ['s1', 'ت'] }[st] || ['s0', ''];
          return `<td class="${k[0]}" title="${esc(STATES[st || 'new'].t)}">${k[1]}${x.done.includes(c.id) ? '<i>●</i>' : ''}</td>`; }).join('')}</tr>`).join('')}</tbody></table></div>`
        : `<p class="muted">لم يبدأ طلابك دروس التأسيس في ${esc(S().title)} بعد.</p>`}</section>
    <section class="card"><h2 class="ttl">${icon('users', 28)}<span>الطلاب</span></h2>
      <div class="table-wrap"><table class="data-table fc-table"><thead><tr><th>الطالب</th><th>الشعبة</th><th class="num">مفاهيم متقنة</th><th class="num">تحتاج مراجعة</th><th class="num">قيد التعلم</th><th class="num">دروس أكملها</th></tr></thead>
        <tbody>${perStudent.map(r => `<tr><td>${who(r.x)}</td><td>${esc(r.x.section || '—')}</td><td class="num">${r.s3}</td><td class="num">${r.s2}</td><td class="num">${r.s1}</td><td class="num">${r.done}</td></tr>`).join('')}</tbody></table></div>
    </section>` : ''}`;
  document.getElementById('fc-sec')?.addEventListener('change', e => { fcSection = e.target.value; classPage(ctx); });
  $app.querySelectorAll('[data-send]').forEach(b => { b.onclick = () => sendDialog(ctx, { id: b.dataset.send, title: cs.find(c => c.id === b.dataset.send)?.title || '' }, studs); });
}

function bindNote(ctx, again) {
  document.getElementById('fd-tnote-x')?.addEventListener('click', () => { try { localStorage.setItem(NOTE_KEY, '1'); } catch { /* تخزين غير متاح */ } again(); });
}

// ---------- أسئلة التجميعات في الحصة ----------
// يختار المعلم وحدة فتُعرض أسئلتها المعتمدة سؤالًا سؤالًا: يجيب الطلاب، ثم «اكشف الإجابة» (التفسير وسبب خطأ كل بديل).
const ORDERS = { book: 'بترتيب الوحدة', weak: 'أخطاء طلابي أولًا', year: 'الأحدث ورودًا في التحصيلي' };
const QS_KEY = 'itqan.fd.qs';
const qsPrefs = () => { try { return { order: 'book', count: 20, ...JSON.parse(sessionStorage.getItem(QS_KEY)) }; } catch { return { order: 'book', count: 20 }; } };
const saveQs = p => { try { sessionStorage.setItem(QS_KEY, JSON.stringify(p)); } catch { /* تخزين غير متاح */ } };
export const qsHref = (k, unit, concept) => `#/foundation/qs/${encodeURIComponent(`${k}~${concept ? `c~${concept}` : `u${unit}`}`)}`;

async function bankPage(ctx) {
  const { api, esc, $app } = ctx;
  const d = await api(`/foundation/bank?subject=${S().num}`);
  const pr = qsPrefs();
  const units = d.units.filter(u => u.questions > 0);
  const nav = mySubjects().length < 2 ? '' : `<nav class="fd-switch fd-subj" aria-label="المادة">${mySubjects().map(([k, x]) => `<a href="#/foundation/bank/${k}" class="${k === SK ? 'on' : ''}" ${k === SK ? 'aria-current="page"' : ''}><span>${esc(x.title)}</span></a>`).join('')}</nav>`;
  $app.innerHTML = `<div class="crumbs"><a href="${subjectHref(SK)}">التأسيس · ${esc(S().title)}</a> ‹ أسئلة التجميعات</div>
    ${nav}
    <header class="fd-pagehead">${ttl('mcq', `أسئلة التجميعات للحصة · ${esc(S().title)}`, 'h1', 34)}
      <p class="muted">اختر وحدة فتُعرض أسئلتها المعتمدة على الشاشة سؤالًا سؤالًا. يجيب الطلاب، ثم تكشف الإجابة وتفسيرها وسبب خطأ كل بديل.</p></header>
    <section class="card fc-filters fb-opts">
      <label for="fb-order">الترتيب</label><select id="fb-order">${Object.entries(ORDERS).map(([k, t]) => `<option value="${k}" ${pr.order === k ? 'selected' : ''}>${t}</option>`).join('')}</select>
      <label for="fb-count">عدد الأسئلة</label><select id="fb-count">${[10, 20, 30].map(n => `<option ${pr.count === n ? 'selected' : ''}>${n}</option>`).join('')}</select>
      <span class="small muted">«أخطاء طلابي أولًا» يرتب بأول إجابة لكل طالب من طلابك في التدريب ودروس التأسيس.</span>
    </section>
    ${units.length ? `<ul class="fb-units">${units.map(u => `<li class="card"><span class="fb-n">${ltr(String(u.number), esc)}</span>
        <div><b>${esc(u.title)}</b><span class="small muted">${u.questions} سؤالًا معتمدًا</span></div>
        <a class="btn fd-show-btn" href="${qsHref(SK, u.number)}">${line('screen', 16)}اعرض</a></li>`).join('')}</ul>`
      : '<p class="notice info">لا توجد أسئلة معتمدة في هذه المادة بعد.</p>'}`;
  const save = () => saveQs({ order: $app.querySelector('#fb-order').value, count: Number($app.querySelector('#fb-count').value) });
  $app.querySelector('#fb-order').onchange = save; $app.querySelector('#fb-count').onchange = save;
}

let Q = null; // عرض الأسئلة الجاري
async function qsPage(ctx, key) {
  const { api } = ctx;
  const m = /^(chem|phys|math|bio)~(?:u(\d{1,3})|c~([a-z0-9][a-z0-9._-]{1,100}))$/.exec(key);
  if (!m) { location.replace('#/foundation/bank'); return; }
  const pr = qsPrefs();
  if (!Q || Q.key !== key || Q.order !== pr.order || Q.count !== pr.count) {
    useSubject(m[1]);
    const qp = new URLSearchParams({ subject: SUBJECTS[m[1]].num, order: pr.order, count: pr.count, ...(m[2] ? { unit: m[2] } : { concept: m[3] }) });
    const data = await api(`/foundation/bank?${qp}`);
    Q = { key, order: pr.order, count: pr.count, data, i: 0, shown: {}, chosen: {}, back: m[3] ? `#/foundation/${encodeURIComponent(m[3])}` : `#/foundation/bank/${m[1]}` };
  }
  document.documentElement.classList.add('fd-presenting');
  qsRender(ctx);
}

function qsRender(ctx) {
  const { esc, $app } = ctx;
  const d = Q.data, n = d.questions.length, q = d.questions[Q.i];
  const dim = (() => { try { return localStorage.getItem('itqan.fd.dim') === '1'; } catch { return false; } })();
  const title = d.concept?.title || d.unit?.title || '';
  if (!q) {
    $app.innerHTML = `<div class="fd-run fd-present"><div class="fd-tools"><a class="btn" id="fd-endshow" href="${Q.back}">${line('cross', 17)}خروج من العرض</a></div>
      <p class="notice info">لا توجد أسئلة معتمدة هنا بعد.</p></div>`;
    return;
  }
  const shown = !!Q.shown[q.id], pick = Q.chosen[q.id];
  const notes = q.distractorNotes || [];
  const opts = q.options.map((o, i) => {
    const cls = shown ? (i === q.correctIndex ? 'ok' : i === pick ? 'bad' : 'dim') : i === pick ? 'picked' : '';
    return `<button type="button" class="opt st-opt ${cls}" data-pick="${i}" ${shown ? 'disabled' : ''} aria-pressed="${i === pick}">
      <span class="letter">${LETTERS[i]}</span><span>${inline(o, esc)}</span>${cls === 'ok' ? `<span class="st-mark">${line('check', 16)}</span>` : ''}</button>`;
  }).join('');
  const fb = shown ? `<div class="notice ok st-fb" role="status"><strong>${icon('check', 26)}<span>الإجابة الصحيحة: (${LETTERS[q.correctIndex]})</span></strong>
      ${q.explanation ? `<p>${inline(q.explanation, esc)}</p>` : ''}
      ${notes.some((x, i) => x && i !== q.correctIndex) ? `<p><b>لماذا البدائل الأخرى خطأ؟</b></p><ul class="fd-others-list">${q.options.map((_, i) => (i !== q.correctIndex && notes[i] ? `<li><b>(${LETTERS[i]})</b> ${inline(notes[i], esc)}</li>` : '')).join('')}</ul>` : ''}
      ${q.classAnswered ? `<p class="small fb-class">من طلابك: أجاب عنه ${q.classAnswered}، وأخطأ فيه ${q.classWrong} في أول محاولة.</p>` : ''}</div>` : '';
  $app.innerHTML = `<div class="fd-run fd-present${dim ? ' fd-dim' : ''}">
    <header class="fd-head"><h1>أسئلة التجميعات · ${esc(title)}</h1>
      <div class="fd-qbar" role="img" aria-label="السؤال ${Q.i + 1} من ${n}"><span style="width:${(100 * (Q.i + 1) / n).toFixed(1)}%"></span></div>
      <div class="fd-stagename"><b>${Q.i + 1}/${n}</b> ${esc(ORDERS[Q.order])}${d.total > n ? ` · من ${d.total} سؤالًا` : ''}</div></header>
    <div class="fd-tools"><span class="small fd-keys">الأسهم للتنقل · R لكشف الإجابة · F ملء الشاشة</span>
      <button type="button" id="fd-dim" aria-pressed="${dim}">${line('eye', 17)}${dim ? 'فصل مضاء' : 'قاعة معتمة'}</button>
      <button type="button" id="fd-fs">${line('expand', 17)}ملء الشاشة</button><a class="btn" id="fd-endshow" href="${Q.back}">${line('cross', 17)}خروج من العرض</a></div>
    <div class="fd-body"><section class="card fd-q">
      ${q.examYear ? `<span class="badge year">ورد في تحصيلي ${q.examYear}</span>` : ''}
      <div class="st-stem">${stemHtml(q.stem, esc)}</div>
      ${qImages(q.images, 'q-figs st-figs')}
      ${q.stimulus ? `<div class="table-wrap"><table class="data-table"><thead><tr>${q.stimulus.headers.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead>
        <tbody>${q.stimulus.rows.map(r => `<tr>${r.map(x => `<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>` : ''}
      <div class="st-opts">${opts}</div>
      ${fb}
      <div class="fd-qtools">${shown ? '' : `<button type="button" class="fd-reveal">${line('eye', 16)}اكشف الإجابة</button>`}</div>
    </section></div>
    <nav class="fd-bar"><div>
      ${Q.i > 0 ? `<button type="button" id="fd-back">${line('prev', 17)}السابق</button>` : ''}
      ${Q.i < n - 1 ? `<button type="button" class="primary" id="fd-next">السؤال التالي${line('next', 17)}</button>` : `<a class="btn primary" href="${Q.back}">انتهت الأسئلة</a>`}
    </div></nav></div>`;
  const go = i => { Q.i = Math.max(0, Math.min(n - 1, i)); qsRender(ctx); window.scrollTo(0, 0); };
  document.getElementById('fd-next')?.addEventListener('click', () => go(Q.i + 1));
  document.getElementById('fd-back')?.addEventListener('click', () => go(Q.i - 1));
  document.getElementById('fd-fs')?.addEventListener('click', fullscreen);
  document.getElementById('fd-dim')?.addEventListener('click', () => {
    try { localStorage.setItem('itqan.fd.dim', localStorage.getItem('itqan.fd.dim') === '1' ? '0' : '1'); } catch { /* تخزين غير متاح */ }
    qsRender(ctx);
  });
  $app.querySelector('.fd-reveal')?.addEventListener('click', () => { Q.shown[q.id] = true; qsRender(ctx); });
  // اختيار الصف (اختياري): يُعلَّم البديل الذي اختاره الطلاب قبل الكشف، ولا يُحفظ شيء
  $app.querySelectorAll('[data-pick]').forEach(b => { b.onclick = () => { const v = Number(b.dataset.pick); Q.chosen[q.id] = Q.chosen[q.id] === v ? undefined : v; qsRender(ctx); }; });
}

// ---------- خطة حصة 45 دقيقة (للمعلم) ----------
// تُبنى من محتوى الدرس المعتمد نفسه ومن حالة طلاب المعلم في المتطلبات السابقة. تُطبع، وكل مقطع يُفتح في وضع العرض من مرحلته.
async function planPage(ctx, id) {
  const { api, esc, $app } = ctx;
  const [d, cls] = await Promise.all([api(`/foundation/lesson?id=${encodeURIComponent(id)}`), api(`/foundation/class?subject=${S().num}`).catch(() => null)]);
  const c = d.content, k = c.card, studs = cls?.students || [], N = studs.length;
  const cnt = (pid, sts) => studs.filter(x => sts.includes(x.states[pid] || 'new')).length;
  const preState = pid => (cnt(pid, ['new']) === N ? 'لم يبدأه طلابك بعد'
    : `متقن ${cnt(pid, ['mastered'])} · يحتاج مراجعة ${cnt(pid, ['review'])} · قيد التعلم ${cnt(pid, ['learning'])} · لم يبدأ ${cnt(pid, ['new'])}`);
  const pres = st => `<a class="btn fd-show-btn no-print" href="#/foundation/${encodeURIComponent(id)}/present/${st}">${line('screen', 15)}اعرض</a>`;
  // الحروف بترتيب العرض نفسه عند المعلم (ثابت لكل سؤال)، فما في الخطة المطبوعة يطابق ما على الشاشة
  const ord = key => seeded([...Array(4).keys()].slice(0, (key === 'warm' ? c.warm : c.check.find(q => q.id === key)).options.length), `${id}|${key}`);
  const optsLine = (q, key) => ord(key).map((o, pos) => `${LETTERS[pos]}) ${inline(q.options[o], esc)}${o === q.correct ? ' ✓' : ''}`).join(' · ');
  const ans = (q, key) => { const pos = ord(key).indexOf(q.correct); return `${LETTERS[pos]}) ${inline(q.options[q.correct], esc)}`; };
  const sec = (min, t, body, st) => `<section class="card fp-sec"><div class="fp-h"><span class="fp-min">${min} د</span><h2>${t}</h2>${st ? pres(st) : ''}</div>${body}</section>`;
  const pre = d.prereqs.map(p => `<li><b>${esc(p.title)}</b>${N ? ` <span class="small muted">· ${preState(p.id)}</span>` : ''}
    ${p.lesson ? ` <a class="no-print" href="#/foundation/${encodeURIComponent(p.id)}/present">اعرضه</a>` : ''}</li>`).join('');
  $app.innerHTML = `<div class="fd-plan">
    <div class="crumbs no-print"><a href="${subjectHref(SK)}">التأسيس · ${esc(S().title)}</a> ‹ <a href="#/foundation/${encodeURIComponent(id)}">${esc(d.concept.title)}</a> ‹ خطة الحصة</div>
    <header class="fd-pagehead">${ttl('notes', `خطة حصة: ${esc(d.concept.title)}`, 'h1', 34)}
      <p class="muted">${(d.concept.books || []).map(b => bookRef(b, esc)).join(' · ')} · 45 دقيقة تقريبًا${N ? ` · ${count(N, ['طالب واحد', 'طالبان', 'طلاب', 'طالبًا'])}` : ''}</p>
      <div class="actions no-print"><button type="button" id="fp-print">${line('print', 16)}طباعة الخطة</button>
        <a class="btn" href="${qsHref(SK, null, id)}">${line('mcq', 16)}أسئلة التجميعات</a>
        <button type="button" id="fp-send">${line('mail', 16)}أرسل لطلابي</button>
        <a class="btn fd-show-btn" href="#/foundation/${encodeURIComponent(id)}/present">${line('screen', 16)}اعرض الدرس كاملًا</a></div></header>
    ${sec(3, 'التشخيص', `<p>${inline(c.warm.stem, esc)}</p><p class="small">${optsLine(c.warm, 'warm')}</p>
      <p class="small muted">اطلب من الطلاب الإجابة قبل الشرح، ثم انتقل دون كشف الإجابة إن أردت العودة إليه بعد الشرح.</p>`, 1)}
    ${pre ? sec(5, 'المتطلبات السابقة', `<ul>${pre}</ul>${N ? '' : '<p class="small muted">تظهر حالة طلابك في كل متطلب حين يبدؤون دروس التأسيس.</p>'}`) : ''}
    ${sec(pre ? 15 : 20, 'الشرح', `<ol>${c.cards.map(x => `<li><b>${esc(x.title)}</b></li>`).join('')}</ol>
      <p><b>مثال محلول:</b> ${inline(c.example.question, esc)} <span class="small muted">(${c.example.steps.length} خطوات)</span></p>`, 3)}
    ${sec(7, 'التحقق من الفهم', `<ol>${c.check.map(q => `<li>${inline(q.stem, esc)} <span class="small">الإجابة: ${ans(q, q.id)}</span></li>`).join('')}</ol>`, 5)}
    ${sec(10, 'أسئلة التجميعات', `<p>${d.bank.length ? `أسئلة من التجميعات المعتمدة على هذا المفهوم، تُعرض سؤالًا سؤالًا مع الكشف والتفسير.` : 'لا أسئلة معتمدة مربوطة بالمفهوم بعد.'}</p>
      ${d.bank.length ? `<a class="btn fd-show-btn no-print" href="${qsHref(SK, null, id)}">${line('screen', 15)}اعرض أسئلة المفهوم</a>` : ''}`)}
    ${sec(5, 'الخاتمة: بطاقة الإتقان', `<dl class="fp-card"><dt>الفكرة</dt><dd>${inline(k.idea, esc)}</dd><dt>الطريقة</dt><dd>${inline(k.method, esc)}</dd>
      ${k.formula ? `<dt>القانون</dt><dd class="fd-eq">${inline(k.formula, esc)}</dd>` : ''}<dt>الخطأ الشائع</dt><dd>${inline(k.mistake, esc)}</dd></dl>`, 7)}
    <section class="card fp-sec"><div class="fp-h"><h2>بعد الحصة</h2></div>
      <p>أرسل الدرس لطلابك ليكملوه ويجيبوا عن أسئلته: حالة كل طالب في «إتقان طلابي» تتغير بأدائه في الأسئلة، لا بإكمال الدرس.</p></section>
  </div>`;
  $app.querySelector('#fp-print').onclick = () => window.print();
  $app.querySelector('#fp-send').onclick = () => sendDialog(ctx, { id, title: d.concept.title }, studs);
}

// ---------- «أرسل لطلابي»: رسالة فيها زر يفتح درس التأسيس (أداة التواصل الموجودة) ----------
// الرابط يُحمل في نص الرسالة برمز [[fd:<المفهوم>]] فيعرضه صندوق رسائل الطالب زرًّا (student.js)؛ ولا يفتح الطالب إلا درسًا معتمدًا.
function sendDialog(ctx, concept, studs) {
  const { api, esc, toast } = ctx;
  const sections = [...new Set(studs.map(x => x.section).filter(Boolean))].sort((a, b) => a.localeCompare(b, 'ar'));
  const weak = studs.filter(x => ['review', 'learning'].includes(x.states[concept.id]));
  const dlg = document.createElement('dialog');
  dlg.className = 'bal-dlg fd-send';
  const title = `راجع درس: ${concept.title}`.slice(0, 80);
  dlg.innerHTML = `<form method="dialog"><h2>أرسل الدرس لطلابي</h2>
    <fieldset class="st-rep-opts"><legend class="small muted">إلى من؟</legend>
      <label class="st-radio"><input type="radio" name="fs-to" value="all" checked> كل طلابي${studs.length ? ` (${studs.length})` : ''}</label>
      ${sections.length > 1 ? `<label class="st-radio"><input type="radio" name="fs-to" value="section"> شعبة: <select id="fs-sec">${sections.map(x => `<option>${esc(x)}</option>`).join('')}</select></label>` : ''}
      ${weak.length ? `<label class="st-radio"><input type="radio" name="fs-to" value="weak"> من يحتاج مراجعة أو قيد التعلم فيه (${weak.length})</label>` : ''}
    </fieldset>
    <label for="fs-title" class="small">العنوان</label><input id="fs-title" maxlength="80" value="${esc(title)}">
    <label for="fs-body" class="small">الرسالة</label>
    <textarea id="fs-body" dir="auto" maxlength="420" rows="3">ادخل إلى درس التأسيس «${esc(concept.title)}» من الزر أدناه، وأكمل مراحله، ثم حل التحدي السريع في آخره.</textarea>
    <p class="small muted">تصل في «رسائل معلمي» ومعها زر «افتح الدرس».</p>
    <p class="notice bad small" id="fs-err" hidden></p>
    <div class="actions"><button type="button" class="primary" id="fs-send">أرسل</button><button value="no">إلغاء</button></div></form>`;
  document.body.append(dlg);
  dlg.addEventListener('close', () => dlg.remove());
  dlg.querySelector('#fs-send').onclick = async e => {
    const to = dlg.querySelector('[name=fs-to]:checked').value, err = dlg.querySelector('#fs-err');
    const target = to === 'section' ? { mode: 'section', section: dlg.querySelector('#fs-sec').value }
      : to === 'weak' ? { mode: 'students', students: weak.map(x => x.id) } : { mode: 'all' };
    const body = `${dlg.querySelector('#fs-body').value.trim()}\n[[fd:${concept.id}]]`;
    const btn = e.currentTarget; btn.disabled = true;
    try {
      await api('/staff/comms', { method: 'POST', body: { kind: 'message', title: dlg.querySelector('#fs-title').value.trim(), body, target } });
      dlg.close(); toast('أُرسل الدرس لطلابك');
    } catch (x) { btn.disabled = false; err.textContent = x.message; err.hidden = false; }
  };
  dlg.showModal();
}

function figDialog(im, esc) {
  const dlg = document.createElement('dialog');
  dlg.className = 'fd-zoom';
  dlg.setAttribute('aria-label', im.alt || 'الرسم');
  dlg.innerHTML = `<div class="dlg-head"><b>الرسم مكبّرًا <span class="muted small">(اسحبه لترى بقيته)</span></b><button type="button" class="linklike" id="fz-x">إغلاق</button></div>
    <div class="fz-body"><img src="${esc(im.getAttribute('src'))}" alt="${esc(im.alt || '')}"></div>`;
  document.body.append(dlg);
  dlg.querySelector('#fz-x').onclick = () => dlg.close();
  dlg.onclick = e => { if (e.target === dlg) dlg.close(); };
  dlg.onclose = () => dlg.remove();
  dlg.showModal();
}

// ---------- مشغّل الدرس ----------
let L = null; // الدرس الجاري

async function lessonPage(ctx, id, present = false, startAt) {
  const { api } = ctx;
  lastConcept = id;
  if (!L || L.id !== id) {
    const [data, map] = await Promise.all([api(`/foundation/lesson?id=${encodeURIComponent(id)}`), api(`/foundation/map?subject=${S().num}`)]);
    const saved = data.progress && !data.progress.completed ? Math.max(0, Math.min(6, data.progress.stage - 1)) : 0;
    L = { id, data, map, stage: saved, reached: data.progress?.stage || 0, answers: {}, orders: {}, step: 0, card: 0, sim: null };
  }
  // العرض في الحصة: للمعلم والفريق فقط (الطالب لا يملك وضع المعاينة)
  L.present = present && !!L.data.preview;
  // من خطة الحصة: يبدأ العرض من المرحلة المطلوبة (present/<رقم المرحلة من 1 إلى 7>)
  if (L.present && /^[1-7]$/.test(String(startAt || ''))) { L.stage = Number(startAt) - 1; if (L.stage === 3) L.step = Math.max(L.step, 1); }
  if (present && !L.present) { location.replace(`#/foundation/${encodeURIComponent(id)}`); return; }
  document.documentElement.classList.toggle('fd-presenting', L.present);
  if (L.present && L.data.teacher) markShown(id, L.data.concept.title);
  render(ctx);
}

// ---------- العرض في الحصة ----------
// شاشة كاملة بخط كبير، والأسهم تنقل بين المراحل (السهم الأيسر: التالي في الواجهة العربية)، و«اكشف الإجابة» بعد أن يجيب الطلاب
function presentOff() {
  document.documentElement.classList.remove('fd-presenting');
  if (document.fullscreenElement) document.exitFullscreen?.().catch(() => {});
}
const fullscreen = () => {
  if (document.fullscreenElement) document.exitFullscreen?.().catch(() => {});
  else document.documentElement.requestFullscreen?.().catch(() => {});
};
window.addEventListener('hashchange', () => { if (!/\/present(\/[1-7])?$|^#\/foundation\/qs\//.test(location.hash)) presentOff(); });
document.addEventListener('keydown', e => {
  if (!document.querySelector('.fd-present') || e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.target.closest?.('input, textarea, select, [contenteditable]')) return;
  const click = id => { const b = document.getElementById(id); if (b && !b.disabled) { e.preventDefault(); b.click(); } };
  // البطاقات: السهم يقلب البطاقة أولًا، ثم ينتقل إلى المرحلة التالية بعد آخرها (وكذلك للخلف)
  const cards = document.getElementById('fd-deck') && L?.present && L.stage === 2 ? L.data.content.cards.length : 0;
  if (e.key === 'ArrowLeft' || e.key === 'PageDown') click(cards && L.card < cards - 1 ? 'fd-cnext' : 'fd-next');
  else if (e.key === 'ArrowRight' || e.key === 'PageUp') click(cards && L.card > 0 ? 'fd-cprev' : 'fd-back');
  else if (e.key === 'Escape' && !document.fullscreenElement) click('fd-endshow');
  else if (/^[rRق]$/.test(e.key)) { const b = document.querySelector('.fd-present .fd-reveal'); if (b) { e.preventDefault(); b.click(); } }
  else if (/^[fFب]$/.test(e.key)) { e.preventDefault(); fullscreen(); }
  else if (/^[dDي]$/.test(e.key)) click('fd-dim');
});

const titleOf = (id) => L.map.concepts.find(c => c.id === id)?.title || id;
const mine = () => L.map.concepts.find(c => c.id === L.id);
// كتاب الدرس: أول موضع له في ترتيب الكتب، وإليه تعود روابط «فصول الكتاب»
const homeBook = () => placeOf(L.data.concept)?.k || null;

function save(ctx) {
  const st = L.stage + 1;
  if (L.data.preview || st <= L.reached) return;
  L.reached = st;
  ctx.api('/foundation/save', { method: 'POST', body: { concept: L.id, stage: st }, keep: true }).catch(() => {});
}

function canNext() {
  const c = L.data.content;
  if (L.data.preview) return true; // المعلم والفريق: يتنقلون بين المراحل بلا شرط الإجابة
  if (L.stage === 0) return !!L.answers.warm;
  if (L.stage === 4) return c.check.every(q => L.answers[q.id]);
  if (L.stage === 5) return L.data.bank.every(q => L.answers['b' + q.id]);
  return true;
}

function render(ctx) {
  const { esc, $app } = ctx;
  const d = L.data, c = d.content;
  const books = (d.concept.books || []).map(b => bookRef(b, esc)).join(' · ');
  const home = homeBook();
  const id = encodeURIComponent(L.id);
  const dim = (() => { try { return localStorage.getItem('itqan.fd.dim') === '1'; } catch { return false; } })();
  const tools = !d.preview ? '' : L.present
    ? `<div class="fd-tools"><span class="small fd-keys">الأسهم للتنقل · R لكشف الإجابة · F ملء الشاشة</span>
        <button type="button" id="fd-dim" aria-pressed="${dim}">${line('eye', 17)}${dim ? 'فصل مضاء' : 'قاعة معتمة'}</button>
        <button type="button" id="fd-fs">${line('expand', 17)}ملء الشاشة</button><a class="btn" id="fd-endshow" href="#/foundation/${id}">${line('cross', 17)}خروج من العرض</a></div>`
    : `<div class="fd-tools">${d.teacher ? '<span class="small muted">تحضير الدرس: الإجابات ظاهرة لك، ولا تُحفظ</span>' : ''}${d.teacher ? `<a class="btn" href="#/foundation/${id}/plan">${line('notes', 17)}خطة الحصة</a>` : ''}<button type="button" class="primary fd-show-btn" id="fd-show">${line('screen', 17)}اعرض في الحصة</button></div>`;
  $app.innerHTML = `<div class="fd-run${L.present ? ` fd-present${dim ? ' fd-dim' : ''}` : ''}${d.preview && !L.present ? ' fd-wide' : ''}">
    <div class="crumbs">${d.preview ? '' : '<a href="#/tahsili">الاستعداد للتحصيلي</a> ‹ '}<a href="${subjectHref(SK)}">التأسيس · ${esc(S().title)}</a> ‹ ${home ? `<a href="${bookHref(home)}">${bookName(home, esc)}</a>` : 'الكيمياء'}</div>
    <header class="fd-head">
      <h1>${esc(d.concept.title)}</h1>
      <div class="small fd-meta">${books}${c.minutes ? ` · نحو ${c.minutes} دقائق` : ''}${d.preview && !d.teacher ? ` · <span class="badge ${d.status === 'approved' ? 'ok' : 'warn'}">${d.status === 'approved' ? 'معتمد' : 'مسودة'} · النسخة ${d.version}</span>` : ''}</div>
      <div class="fd-steps" role="list" aria-label="مراحل الدرس">${STAGES.map((s, i) => `<button type="button" role="listitem" class="${i < L.stage ? 'on' : i === L.stage ? 'now' : ''}" data-go="${i}" ${i <= Math.max(L.stage, L.reached - 1) || d.preview ? '' : 'disabled'} aria-label="${i + 1}. ${s}" title="${s}"></button>`).join('')}</div>
      <div class="fd-stagename"><b>${L.stage + 1}/7</b> ${STAGES[L.stage]}</div>
    </header>
    ${tools}
    <div class="fd-body" id="fd-body">${stageHtml(ctx)}</div>
    <nav class="fd-bar"><div>
      ${L.stage > 0 ? `<button type="button" id="fd-back">${line('prev', 17)}السابق</button>` : L.present ? '' : `<a class="btn" href="${home ? bookHref(home) : subjectHref(SK)}">${home ? 'فهرس الكتاب' : 'الخريطة'}</a>`}
      ${L.stage < 6 ? `<button type="button" class="primary" id="fd-next" ${canNext() ? '' : 'disabled'}>${L.stage === 1 && c.discover?.sim && !simDone() ? 'تخطَّ' : L.stage === 3 && L.step < c.example.steps.length ? 'الخطوة التالية' : 'التالي'}${line('next', 17)}</button>` : ''}
    </div></nav>
  </div>`;
  bind(ctx);
  if (L.stage === 6) cardStage(ctx);
}

function go(ctx, i) {
  L.stage = i;
  if (i === 3) L.step = Math.max(L.step, 1);
  save(ctx);
  render(ctx);
  window.scrollTo(0, 0);
}

function bind(ctx) {
  const { $app } = ctx;
  const c = L.data.content;
  document.getElementById('fd-show')?.addEventListener('click', () => {
    // الشاشة الكاملة تحتاج نقرة المستخدم نفسها، فتُطلب قبل الانتقال
    if (window.matchMedia('(min-width: 700px)').matches) document.documentElement.requestFullscreen?.().catch(() => {});
    location.hash = `#/foundation/${encodeURIComponent(L.id)}/present`;
  });
  document.getElementById('fd-fs')?.addEventListener('click', fullscreen);
  document.getElementById('fd-dim')?.addEventListener('click', () => {
    try { localStorage.setItem('itqan.fd.dim', localStorage.getItem('itqan.fd.dim') === '1' ? '0' : '1'); } catch { /* تخزين غير متاح */ }
    render(ctx);
  });
  $app.querySelectorAll('[data-go]').forEach(b => { b.onclick = () => go(ctx, Number(b.dataset.go)); });
  // تكبير الرسم: الضغط على رسم الدرس يفتحه بعرضه الكامل (يُمرَّر أفقيًا على الهاتف) فتُقرأ تسمياته
  $app.querySelectorAll('.fd-figs img').forEach(im => {
    im.classList.add('fd-zoomable'); im.tabIndex = 0; im.setAttribute('role', 'button'); im.title = 'اضغط لتكبير الرسم';
    const open = () => figDialog(im, ctx.esc);
    im.onclick = open;
    im.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } };
  });
  document.getElementById('fd-back')?.addEventListener('click', () => go(ctx, L.stage - 1));
  document.getElementById('fd-next')?.addEventListener('click', () => {
    if (L.stage === 3 && L.step < c.example.steps.length) { L.step++; render(ctx); document.querySelector('.fd-ws:last-of-type')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); return; }
    go(ctx, L.stage + 1);
  });
  // الأسئلة
  $app.querySelectorAll('.fd-q').forEach(box => {
    box.querySelectorAll('.st-opt:not([disabled])').forEach(b => { b.onclick = () => answer(ctx, box.dataset.key, Number(b.dataset.orig), box); });
    box.querySelector('.fd-reveal')?.addEventListener('click', () => answer(ctx, box.dataset.key, null, box));
    box.querySelector('.fd-again')?.addEventListener('click', () => { delete L.answers[box.dataset.key]; const y = window.scrollY; render(ctx); window.scrollTo(0, y); });
    box.querySelector('.fd-others')?.addEventListener('click', e => { box.querySelector('.fd-others-list').hidden = false; e.currentTarget.remove(); });
  });
  // المحاكاة
  if (L.stage === 1 && c.discover?.sim) bindSim(ctx);
  // البطاقات
  if (L.stage === 2) bindDeck();
  document.getElementById('fd-redo')?.addEventListener('click', () => go(ctx, 2));
  if (L.stage === 3) document.getElementById('fd-step')?.addEventListener('click', () => { L.step++; render(ctx); });
}

// ---------- الأسئلة ----------
function qHtml(q, key, esc, bank) {
  const res = L.answers[key];
  L.orders[key] ||= L.data.preview ? seeded([...q.options.keys()], `${L.id}|${key}`) : shuffle([...q.options.keys()]);
  const order = L.orders[key];
  return `<div class="fd-q" data-key="${key}">
    ${bank ? `<div class="small muted">${q.examYear ? `<span class="badge year">ورد في تحصيلي ${q.examYear}</span> ` : ''}سؤال من التجميعات</div>` : ''}
    <div class="st-stem">${bank ? stemHtml(q.stem, esc) : inline(q.stem, esc)}</div>
    ${qImages(q.images, 'q-figs st-figs')}
    ${bank && q.stimulus ? `<div class="table-wrap"><table class="data-table"><thead><tr>${q.stimulus.headers.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead>
      <tbody>${q.stimulus.rows.map(r => `<tr>${r.map(x => `<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>` : ''}
    <div class="st-opts" role="radiogroup">${order.map((orig, pos) => {
      let cls = '';
      if (res) cls = orig === res.correctIndex ? 'ok' : orig === res.choice ? 'bad' : 'dim';
      return `<button type="button" class="opt st-opt ${cls}" data-orig="${orig}" ${res ? 'disabled' : ''} role="radio" aria-checked="${!!res && orig === res.choice}">
        <span class="letter">${LETTERS[pos]}</span><span>${inline(q.options[orig], esc)}</span>${cls === 'ok' ? `<span class="st-mark">${line('check', 16)}</span>` : cls === 'bad' ? `<span class="st-mark">${line('cross', 16)}</span>` : ''}</button>`;
    }).join('')}</div>
    ${res ? fbHtml(res, q, order, esc) : ''}
    ${L.data.preview ? `<div class="fd-qtools">${res ? `<button type="button" class="linklike fd-again">${line('prev', 15)}أعد السؤال</button>`
      : `<button type="button" class="fd-reveal">${line('eye', 16)}اكشف الإجابة</button>`}</div>` : ''}
  </div>`;
}

function fbHtml(res, q, order, esc) {
  const notes = res.distractorNotes || [];
  const pos = o => LETTERS[order.indexOf(o)];
  const others = [...q.options.keys()].filter(o => o !== res.correctIndex && o !== res.choice && notes[o]);
  const open = res.revealed || L.present; // في العرض والكشف تظهر أسباب خطأ البدائل مباشرة ليشرحها المعلم
  return `<div class="notice ${res.correct ? 'ok' : 'bad'} st-fb" role="status">
    <strong>${icon(res.correct ? 'check' : 'cross', 26)}<span>${res.revealed ? `الإجابة الصحيحة: (${pos(res.correctIndex)})` : res.correct ? 'إجابة صحيحة' : `ليست هذه. الصحيح: (${pos(res.correctIndex)})`}</span></strong>
    ${!res.correct && notes[res.choice] ? `<p><b>لماذا (${pos(res.choice)}) ليست صحيحة؟</b> ${inline(notes[res.choice], esc)}</p>` : ''}
    ${res.explanation ? `<p>${inline(res.explanation, esc)}</p>` : ''}
    ${others.length ? `${open ? `<p><b>${res.revealed ? 'لماذا البدائل خطأ؟' : 'سبب خطأ البدائل الأخرى'}</b></p>` : '<button type="button" class="linklike fd-others">سبب خطأ البدائل الأخرى</button>'}
      <ul class="fd-others-list" ${open ? '' : 'hidden'}>${others.map(o => `<li><b>(${pos(o)})</b> ${inline(notes[o], esc)}</li>`).join('')}</ul>` : ''}
  </div>`;
}

async function answer(ctx, key, choice, box) {
  const { api, fail } = ctx;
  const cur = L;
  box.querySelectorAll('.st-opt').forEach(x => { x.disabled = true; });
  // الكشف (choice = null): يُرسل أي اختيار صالح ليعود المفتاح والتفسير، ولا يُحفظ شيء للمعلم والفريق
  const reveal = choice === null;
  const item = key === 'warm' ? L.data.content.warm : L.data.content.check?.find(q => q.id === key);
  const send = reveal ? (Number.isInteger(item?.correct) ? item.correct : 0) : choice;
  const body = key.startsWith('b') ? { concept: L.id, question: Number(key.slice(1)), choice: send } : { concept: L.id, item: key, choice: send };
  try {
    const r = await api('/foundation/answer', { method: 'POST', body, keep: true });
    cur.answers[key] = reveal ? { ...r, correct: true, revealed: true, choice: r.correctIndex } : { ...r, choice };
  } catch (e) { fail(e); }
  if (L === cur && document.querySelector('.fd-run')) { const y = window.scrollY; render(ctx); window.scrollTo(0, y); }
}

// ---------- المراحل ----------
function stageHtml(ctx) {
  const { esc } = ctx;
  const d = L.data, c = d.content;
  switch (L.stage) {
    case 0: return `<section class="card">
      <p class="fd-lead fd-tip">${d.preview ? 'سؤال تمهيدي يكشف ما يعرفه الطلاب قبل الشرح: اعرضه، واستطلع إجاباتهم، ثم اكشف الإجابة.' : 'قبل أن نبدأ: سؤال واحد يكشف ما تعرفه. لا يدخل في حالة إتقانك، فأجب بما تظنه.'}</p>
      ${qHtml(c.warm, 'warm', esc)}
      ${weakPrereqs(esc)}</section>`;
    case 1: return `<section class="card">
      ${(c.discover?.blocks || []).map(b => rich(b, esc)).join('')}${qImages(c.discover?.images, 'q-figs fd-figs')}
      ${c.discover?.sim ? `<div id="fd-sim">${simHtml(esc)}</div>` : ''}
      ${c.discover?.after && (!c.discover.sim || simDone()) ? `<div class="fd-after">${rich(c.discover.after, esc)}</div>` : ''}
      ${c.discover?.sim ? '<p class="small muted fd-tip">هذه المرحلة اختيارية: يمكنك التخطي إلى شرح المفهوم.</p>' : ''}</section>`;
    case 2: return `<div class="fd-deck" id="fd-deck">${c.cards.map((k, i) => `<section class="card fd-cardx" aria-label="${i + 1} من ${c.cards.length}"><h3>${esc(k.title)}</h3>${rich(k.body, esc)}${qImages(k.images, 'q-figs fd-figs')}</section>`).join('')}</div>
      <div class="fd-dots"><button type="button" id="fd-cprev" aria-label="البطاقة السابقة">${line('prev', 17)}</button>
        ${c.cards.map((_, i) => `<span class="${i === L.card ? 'on' : ''}"></span>`).join('')}
        <button type="button" id="fd-cnext" aria-label="البطاقة التالية">${line('next', 17)}</button></div>
      <p class="small muted fd-center fd-tip">اسحب البطاقات أو استخدم الأسهم</p>`;
    case 3: return `<section class="card"><h3 class="fd-h3">مثال محلول</h3><p>${inline(c.example.question, esc)}</p>${qImages(c.example.images, 'q-figs fd-figs')}
      ${c.example.steps.slice(0, L.step).map(s => `<div class="fd-ws"><b>${esc(s.title)}</b><div>${inline(s.body, esc)}</div></div>`).join('')}
      ${L.step < c.example.steps.length ? `<button type="button" id="fd-step">${line('plus', 16)}اعرض الخطوة ${L.step + 1} من ${c.example.steps.length}</button>` : ''}</section>`;
    case 4: {
      const done = c.check.filter(q => L.answers[q.id]), ok = done.filter(q => L.answers[q.id].correct).length;
      return `<section class="card"><p class="fd-lead fd-tip">${d.preview ? 'ثلاثة أسئلة قصيرة للتحقق من الفهم بعد الشرح. في المنصة تدخل أول إجابة للطالب عن كل سؤال في حالة إتقانه.' : 'ثلاثة أسئلة قصيرة. تدخل أول إجابة عن كل سؤال في حالة إتقانك.'}</p>
        ${c.check.map((q, i) => `<div class="fd-qn">السؤال ${i + 1} من ${c.check.length}</div>${qHtml(q, q.id, esc)}`).join('<hr class="fd-hr">')}
        ${done.length === c.check.length && !d.preview ? (ok >= 2 ? `<p class="notice ok">أحسنت: ${ok} من ${c.check.length}. انطلق الآن إلى أسئلة من التجميعات.</p>`
          : `<div class="notice info fd-remedy"><b>الفكرة تحتاج وقفة أخرى، وهذا طبيعي.</b> إجاباتك الصحيحة ${ok} من ${c.check.length}.
              <p>راجع بطاقات المفهوم ثم عُد إلى الأسئلة، أو ابدأ بما يسبقه:</p>
              <div class="actions"><button type="button" id="fd-redo">${line('prev', 16)}راجع بطاقات المفهوم</button>
              ${d.prereqs.filter(p => p.lesson && p.state !== 'mastered').map(p => `<a class="btn" href="#/foundation/${encodeURIComponent(p.id)}">${esc(p.title)}</a>`).join('')}</div></div>`) : ''}
      </section>`;
    }
    case 5: return `<section class="card"><p class="fd-lead">أسئلة حقيقية من التجميعات على هذا المفهوم.</p>
      ${d.bank.length ? d.bank.map(q => qHtml(q, 'b' + q.id, esc, true)).join('<hr class="fd-hr">') : '<p class="notice info">لا توجد أسئلة معتمدة لهذا المفهوم بعد.</p>'}</section>`;
    case 6: return '<div id="fd-card"><p class="muted">جارٍ تحميل بطاقة الإتقان…</p></div>';
  }
  return '';
}

function weakPrereqs(esc) {
  const weak = L.data.prereqs.filter(p => p.state !== 'mastered' && p.lesson);
  if (!weak.length || L.data.preview) return '';
  return `<p class="small muted fd-pre">${icon('layers', 20)} يعتمد هذا الدرس على: ${weak.map(p => `<a href="#/foundation/${encodeURIComponent(p.id)}">${esc(p.title)}</a> <span class="fd-st ${STATES[p.state].cls}">${STATES[p.state].t}</span>`).join('، ')}</p>`;
}

// ---------- محاكاة الجسيمات ----------
function simState() {
  const s = L.data.content.discover.sim;
  L.sim ||= { left: s.reactants.map(r => r.n), made: 0, runs: 0 };
  return L.sim;
}
const canRun = () => { const s = L.data.content.discover.sim, st = simState(); return s.reactants.every((r, i) => st.left[i] >= r.coef); };
const simDone = () => !!L.sim && !canRun();

function simHtml(esc) {
  const s = L.data.content.discover.sim, st = simState();
  const mol = (cls, gone) => `<i class="fd-mol ${cls}${gone ? ' gone' : ''}"></i>`;
  const pool = (f, n, used, cls) => `<div class="fd-pool"><div class="fd-pool-h">$${esc(f)}$</div><div class="fd-mols">${
    Array.from({ length: n }, (_, i) => mol(cls, i >= n - used)).join('')}</div><div class="small">بقي ${n - used}</div></div>`;
  const last = !canRun();
  return `<div class="fd-sim">
    ${s.reactants.map((r, i) => pool(r.f, r.n, r.n - st.left[i], 'c' + i)).join('')}
    <div class="fd-pool prod"><div class="fd-pool-h">$${esc(s.product.f)}$</div><div class="fd-mols">${Array.from({ length: st.made }, () => mol('c2')).join('')}</div><div class="small">تكوّن ${st.made}</div></div>
  </div>
  <p class="fd-simmsg" aria-live="polite">${st.runs === 0 ? 'اضغط «نفّذ التفاعل» وراقب ما يحدث للجسيمات.'
    : last ? `توقف التفاعل بعد ${st.runs} ${st.runs === 1 ? 'مرة' : 'مرات'}: لم يعد يكفي من ${s.reactants.filter((r, i) => st.left[i] < r.coef).map(r => `$${esc(r.f)}$`).join(' و ')}.`
    : `نُفّذ التفاعل ${st.runs} ${st.runs === 1 ? 'مرة' : 'مرات'}: كل مرة تستهلك ${s.reactants.map(r => `$${r.coef}$ من $${esc(r.f)}$`).join(' و ')}، وتنتج $${s.product.coef}$ من $${esc(s.product.f)}$.`}</p>
  <div class="actions"><button type="button" class="primary" id="fd-run" ${last ? 'disabled' : ''}>نفّذ التفاعل</button><button type="button" id="fd-reset">أعد من البداية</button></div>`;
}

function bindSim(ctx) {
  const s = L.data.content.discover.sim;
  document.getElementById('fd-run')?.addEventListener('click', () => {
    if (!canRun()) return;
    const st = simState();
    s.reactants.forEach((r, i) => { st.left[i] -= r.coef; });
    st.made += s.product.coef; st.runs++;
    if (simDone()) render(ctx); // يظهر الاستنتاج ويتغير زر «تخطَّ» إلى «التالي»
    else { document.getElementById('fd-sim').innerHTML = simHtml(ctx.esc); bindSim(ctx); }
  });
  document.getElementById('fd-reset')?.addEventListener('click', () => { L.sim = null; render(ctx); });
}

// ---------- البطاقات القابلة للسحب ----------
function bindDeck() {
  const deck = document.getElementById('fd-deck');
  if (!deck) return;
  const cards = [...deck.children], dots = [...document.querySelectorAll('.fd-dots span')];
  // نحرّك شريط البطاقات وحده: scrollIntoView كان يحرّك الصفحة كلها معه فتقفز الشاشة
  const center = (c, behavior) => { const d = deck.getBoundingClientRect(), r = c.getBoundingClientRect();
    deck.scrollTo({ left: deck.scrollLeft + (r.left + r.width / 2) - (d.left + d.width / 2), behavior }); };
  const show = i => { L.card = Math.max(0, Math.min(cards.length - 1, i)); center(cards[L.card], 'smooth'); };
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting && e.intersectionRatio > .6) { L.card = cards.indexOf(e.target); dots.forEach((d, j) => d.classList.toggle('on', j === L.card)); }
  }), { root: deck, threshold: [.6] });
  cards.forEach(c => io.observe(c));
  document.getElementById('fd-cprev').onclick = () => show(L.card - 1);
  document.getElementById('fd-cnext').onclick = () => show(L.card + 1);
  if (L.card) center(cards[L.card], 'instant');
}

// ---------- بطاقة الإتقان ----------
async function cardStage(ctx) {
  const { api, esc } = ctx;
  const cur = L, k = L.data.content.card;
  if (!L.data.preview) {
    try { L.map = await api(`/foundation/map?subject=${SUBJECTS[subjectOfConcept(L.id)].num}`); } catch { /* تبقى البيانات السابقة */ }
  }
  if (L !== cur) return;
  const box = document.getElementById('fd-card');
  if (!box) return;
  const me = mine();
  const st = STATES[me?.state] || STATES.new;
  const need = !me ? '' : me.state === 'mastered' ? 'أداؤك ثابت في هذا المفهوم. عُد إليه بتحدٍّ سريع بعد أيام ليبقى متقنًا.'
    : me.state === 'review' ? 'أخطأت مؤخرًا بعد أداء جيد: راجع البطاقة ثم جرّب تحديًا سريعًا.'
    : 'لتصل إلى «متقن»: 4 إجابات صحيحة على الأقل من آخر 5، في جلستين مختلفتين وبمستويين مختلفين. جرّب تحديًا سريعًا الآن، وآخر غدًا.';
  const next = L.data.next.filter(n => L.map.concepts.find(c => c.id === n.id)?.lesson);
  const links = (k.links || []).filter(id => !next.some(n => n.id === id));
  box.innerHTML = `<section class="card fd-mc">
      <h3>${icon('medal', 26)} بطاقة الإتقان: ${esc(L.data.concept.title)}</h3>
      <dl>
        <dt>الفكرة</dt><dd>${inline(k.idea, esc)}</dd>
        <dt>الطريقة</dt><dd>${inline(k.method, esc)}</dd>
        ${k.formula ? `<dt>القانون</dt><dd class="fd-eq">${inline(k.formula, esc)}</dd>` : ''}
        <dt>متى تستخدمه؟</dt><dd>${inline(k.when, esc)}</dd>
        <dt>الخطأ الشائع</dt><dd>${inline(k.mistake, esc)}</dd>
      </dl>
    </section>
    ${L.data.preview ? '' : `<section class="card fd-state">
      <div class="fd-state-row"><span class="fd-st big ${st.cls}">${st.t}</span>
        <span class="small muted">${me?.last5 ? `${me.correct5} صحيحة من آخر ${me.last5} إجابات` : 'لم تُحتسب لك إجابات بعد'}</span></div>
      <p class="small">${esc(need)}</p>
      <p class="small muted">إكمال الدرس خطوة، والإتقان يُقاس بأدائك في الأسئلة.</p>
      <div class="actions">
        ${me?.questions ? `<button type="button" class="primary" id="fd-quick">${line('next', 16)}تحدٍّ سريع (5 أسئلة)</button>` : ''}
        <a class="btn" href="${homeBook() ? bookHref(homeBook()) : subjectHref(SK)}">${homeBook() ? 'العودة إلى فصول الكتاب' : 'خريطة التأسيس'}</a></div>
    </section>`}
    ${next.length || links.length ? `<section class="card">${ttl('next', 'بعد هذا المفهوم')}<ul class="fd-next">${
      next.map(n => `<li><a href="#/foundation/${encodeURIComponent(n.id)}">${esc(n.title)}</a></li>`).join('')}${
      links.map(id => `<li>${esc(titleOf(id))}</li>`).join('')}</ul></section>` : ''}`;
  document.getElementById('fd-quick')?.addEventListener('click', e => startConceptPractice(ctx, L.id, e.currentTarget, true));
  // المعلم في آخر الدرس: يرسله لطلابه ليكملوه ويجيبوا عن أسئلته
  if (L.data.teacher) {
    box.insertAdjacentHTML('beforeend', `<section class="card fd-after-class"><p>انتهى الدرس. أرسله لطلابك ليكملوه ويجيبوا عن أسئلته، فتتغير حالتهم في «إتقان طلابي».</p>
      <div class="actions"><button type="button" class="primary" id="fd-send">${line('mail', 16)}أرسل لطلابي</button>
      <a class="btn" href="${qsHref(subjectOfConcept(L.id), null, L.id)}">${line('mcq', 16)}أسئلة التجميعات على المفهوم</a></div></section>`);
    document.getElementById('fd-send').onclick = async e => {
      const b = e.currentTarget; b.disabled = true;
      const cls = await api(`/foundation/class?subject=${SUBJECTS[subjectOfConcept(L.id)].num}`).catch(() => null);
      b.disabled = false;
      sendDialog(ctx, { id: L.id, title: L.data.concept.title }, cls?.students || []);
    };
  }
}

export const resetFoundation = () => { L = null; };
