// «التأسيس» في قسم الاستعداد للتحصيلي: خريطة المفاهيم، ومشغّل الدرس بمراحله السبع، وبطاقة الإتقان، والمراجعة والاعتماد.
// المحتوى من foundation_lesson، والتصحيح من foundation_answer بعد كل إجابة (الطالب لا يستلم المفاتيح قبل أن يجيب).
// الإتقان لا يُحسب هنا: تحسبه قاعدة البيانات من أداء الطالب (docs/tahsili-foundation-plan.md)، وإكمال الدرس لا يعني الإتقان.
// الصيغ والأرقام بوحداتها مكتوبة في المحتوى داخل ‎$…$‎ فيرسمها math.js من اليسار لليمين.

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
// معرّف المفهوم يبدأ بمفتاح مادته (chem.…، phys.…)، ومعرّف الكتاب يكفي لمعرفة مادته.
const SUBJECTS = {
  chem: { num: 2, title: 'الكيمياء', books: { chem1: 'كيمياء 1', 'chem2-1': 'كيمياء 2-1', 'chem2-2': 'كيمياء 2-2', chem3: 'كيمياء 3' },
    tone: { chem1: 'teal', 'chem2-1': 'navy', 'chem2-2': 'green', chem3: 'gold' } },
  phys: { num: 3, title: 'الفيزياء', books: { phys1: 'فيزياء 1', phys2: 'فيزياء 2', 'phys3-1': 'فيزياء 3-1', 'phys3-2': 'فيزياء 3-2' },
    tone: { phys1: 'teal', phys2: 'navy', 'phys3-1': 'green', 'phys3-2': 'gold' } },
};
const SUBJ_KEY = 'itqan.foundation.subject';
let SK = (() => { try { return SUBJECTS[sessionStorage.getItem(SUBJ_KEY)] ? sessionStorage.getItem(SUBJ_KEY) : 'chem'; } catch { return 'chem'; } })();
const S = () => SUBJECTS[SK];
const useSubject = k => { if (!SUBJECTS[k]) return; SK = k; try { sessionStorage.setItem(SUBJ_KEY, k); } catch { /* تخزين غير متاح */ } };
const subjectOfBook = k => Object.keys(SUBJECTS).find(s => k in SUBJECTS[s].books);
const subjectOfConcept = id => (SUBJECTS[String(id).split('.')[0]] ? String(id).split('.')[0] : 'chem');
const ALL_BOOKS = Object.assign({}, ...Object.values(SUBJECTS).map(x => x.books));
export const subjectHref = k => `#/foundation/subject/${k}`;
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
      <p class="muted">دروس قصيرة (نحو 7 دقائق) تبني الفكرة من أساسها قبل التجميعات، لمن يحتاجها. الكيمياء أولًا.</p>
      ${m.resume ? `<p class="small">أكمل من حيث توقفت: <b>${esc(m.resume.title)}</b></p>` : ''}</div>
    <div class="fd-entry-side">${started ? `<span class="fd-level ${lv.cls}">${esc(lv.t)}</span><span class="small muted">أتقنت ${m.readiness.mastered} من ${m.readiness.total}</span>` : ''}
      <a class="btn primary" href="${m.resume ? `#/foundation/${encodeURIComponent(m.resume.id)}` : subjectHref('chem')}">${m.resume ? 'أكمل الدرس' : started ? 'خريطة التأسيس' : 'ابدأ التأسيس'} ←</a></div></div>`;
  box.hidden = false;
}

// ---------- الصفحة: الكتب، أو كتاب واحد، أو الدرس ----------
// #/foundation: كتب آخر مادة فُتحت · #/foundation/subject/phys: كتب مادة · #/foundation/book/chem2-1: فصول كتاب واحد
// #/foundation/<المفهوم>: الدرس. المادة تُعرف من الكتاب أو المفهوم نفسه.
export async function pageFoundation(ctx, arg, sub) {
  if (arg === 'subject') { if (!SUBJECTS[sub]) { location.replace('#/foundation'); return; } useSubject(sub); return mapPage(ctx, null); }
  if (arg === 'book') { const k = sub ? decodeURIComponent(sub) : null; if (subjectOfBook(k)) useSubject(subjectOfBook(k)); return mapPage(ctx, k); }
  if (arg) { useSubject(subjectOfConcept(decodeURIComponent(arg))); return lessonPage(ctx, arg); }
  return mapPage(ctx, null);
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
  const [m, admin] = await Promise.all([api(`/foundation/map?subject=${S().num}`), reviewer ? api('/foundation/admin').catch(() => null) : null]);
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
    const go = c.lesson ? `<a class="btn ${c.state === 'review' || going(c) ? 'primary' : ''}" href="#/foundation/${encodeURIComponent(c.id)}">${
      m.preview ? 'معاينة' : going(c) ? 'أكمل الدرس' : c.state === 'review' ? 'راجع الدرس' : c.completed ? 'افتح الدرس' : 'ابدأ الدرس'}</a>` : '<span class="small muted">الدرس قيد الإعداد</span>';
    return `<li class="fd-node" data-concept="${esc(c.id)}">
      <span class="fd-dot ${st.cls}" aria-hidden="true"></span>
      <div class="fd-node-body"><b>${esc(c.title)}</b>
        ${refs.length ? `<span class="small muted">${here ? 'يرد أيضًا في ' : ''}${refs.map(r => `${bookRef(r, esc)}${lessonTitle(r) ? `: ${esc(lessonTitle(r))}` : ''}`).join('، ')}</span>` : ''}
        <span class="small muted">${c.scope === 'stub' ? 'مفهوم سابق تعتمد عليه الدروس التالية · ' : ''}${c.minutes ? `نحو ${c.minutes} دقائق · ` : ''}${c.questions ? `${c.questions} سؤالًا في التجميعات` : 'لا أسئلة مربوطة بعد'}${c.completed ? ' · أكملت الدرس' : ''}</span>
        ${m.preview ? '' : prereqNote(c)}
        ${a?.status ? `<span class="small">${a.status === 'approved' ? '<span class="badge ok">معتمد</span>' : '<span class="badge warn">مسودة</span>'} النسخة ${a.version} · ${a.learners ? `بدأه ${a.learners} من الطلاب` : 'لم يبدأه طالب بعد'}</span>` : ''}</div>
      <div class="fd-node-acts">${stBadge(st)}
        ${go}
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
        ${c.lesson ? `<a class="btn" href="#/foundation/${encodeURIComponent(c.id)}">${m.preview ? 'معاينة' : c.completed ? 'افتح الدرس' : 'اذهب إلى الدرس'}</a>` : '<span class="small muted">الدرس قيد الإعداد</span>'}</div>
    </li>`;
  };
  // سطر الملخص: للطالب المتاح والمكتمل والمتقن، وللفريق المعتمد والمسودات. أرقام حقيقية فقط، وبلا «0 من …» محبط قبل البدء
  const summary = (t, short) => {
    if (m.preview) return `${t.approved ? `<span class="badge ok">${t.approved} معتمد</span>` : ''}${t.draft ? `<span class="badge warn">${t.draft} مسودة</span>` : ''}${!t.approved && !t.draft ? '<span class="small muted">لا دروس بعد</span>' : ''}`;
    if (!t.ready) return '<span class="small muted">دروس التأسيس قيد الإعداد</span>';
    const avail = `<span class="small">دروس التأسيس المتاحة: <b>${t.ready}</b></span>`;
    if (!t.started && !t.done) return `${avail}${short ? '' : '<span class="small muted">لم تبدأ بعد</span>'}`;
    return `${avail}<span class="small">أكملت ${t.done} من ${t.ready}</span>${t.mastered ? `<span class="fd-st s3">أتقنت ${t.mastered}</span>` : ''}${
      short ? '' : `<span class="bar ok fd-bar-mini" role="img" aria-label="أكملت ${t.done} من ${t.ready} دروس متاحة"><span style="width:${Math.round(100 * t.done / t.ready)}%"></span></span>`}`;
  };
  const crumbs = bookId
    ? `<div class="crumbs">${m.preview ? '' : '<a href="#/tahsili">الاستعداد للتحصيلي</a> ‹ '}<a href="${subjectHref(SK)}">التأسيس · ${esc(S().title)}${m.preview ? ' (معاينة الفريق)' : ''}</a> ‹ ${bookName(bookId, esc)}</div>`
    : `<div class="crumbs">${m.preview ? 'التأسيس (معاينة الفريق)' : '<a href="#/tahsili">الاستعداد للتحصيلي</a> ‹ التأسيس'}</div>`;
  const previewNote = m.preview ? `<p class="notice info">معاينة: يرى الفريق كل الدروس ومنها المسودات، ولا تُحفظ إجاباته. الطالب لا يرى الدرس حتى يُعتمد.${reviewer ? '' : ' الاعتماد للمراجع العلمي ومالك المشروع.'}</p>` : '';

  if (!bookId) {
    // ---------- المواد: تظهر للفريق كل مادة لها مفاهيم، وللطالب كل مادة فيها درس منشور ----------
    const shown = (await Promise.all(Object.entries(SUBJECTS).map(async ([k, x]) => {
      if (k === SK) return k;
      const mm = await api(`/foundation/map?subject=${x.num}`).catch(() => null);
      return mm && (mm.preview ? mm.concepts.length : mm.concepts.some(c => c.lesson)) ? k : null;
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
        <span class="eyebrow">${icon('spark', 18)} اختياري لمن يحتاج بناء الأساس</span>
        <h1>التأسيس · ${esc(S().title)}</h1>
        <p class="muted">لكل مفهوم درس قصير بسبع مراحل، ثم أسئلة من التجميعات. حالة المفهوم تتغير بأدائك في الأسئلة، لا بمجرد إكمال الدرس.</p></div></div></section>
      ${previewNote}
      ${!m.preview && !visible.length ? '<p class="notice info">لم تُنشر دروس التأسيس بعد؛ ستظهر هنا حين يعتمدها المراجع.</p>' : ''}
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
        || chapters.find(x => x.cs.some(going)) || (m.preview ? null : chapters.find(x => x.cs.some(c => c.lesson && !c.completed))) || chapters[0];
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

// ---------- مشغّل الدرس ----------
let L = null; // الدرس الجاري

async function lessonPage(ctx, id) {
  const { api } = ctx;
  lastConcept = id;
  if (!L || L.id !== id) {
    const [data, map] = await Promise.all([api(`/foundation/lesson?id=${encodeURIComponent(id)}`), api(`/foundation/map?subject=${S().num}`)]);
    const saved = data.progress && !data.progress.completed ? Math.max(0, Math.min(6, data.progress.stage - 1)) : 0;
    L = { id, data, map, stage: saved, reached: data.progress?.stage || 0, answers: {}, orders: {}, step: 0, card: 0, sim: null };
  }
  render(ctx);
}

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
  $app.innerHTML = `<div class="fd-run">
    <div class="crumbs">${d.preview ? '' : '<a href="#/tahsili">الاستعداد للتحصيلي</a> ‹ '}<a href="${subjectHref(SK)}">التأسيس · ${esc(S().title)}</a> ‹ ${home ? `<a href="${bookHref(home)}">${bookName(home, esc)}</a>` : 'الكيمياء'}</div>
    <header class="fd-head">
      <h1>${esc(d.concept.title)}</h1>
      <div class="small fd-meta">${books}${c.minutes ? ` · نحو ${c.minutes} دقائق` : ''}${d.preview ? ` · <span class="badge ${d.status === 'approved' ? 'ok' : 'warn'}">${d.status === 'approved' ? 'معتمد' : 'مسودة'} · النسخة ${d.version}</span>` : ''}</div>
      <div class="fd-steps" role="list" aria-label="مراحل الدرس">${STAGES.map((s, i) => `<button type="button" role="listitem" class="${i < L.stage ? 'on' : i === L.stage ? 'now' : ''}" data-go="${i}" ${i <= Math.max(L.stage, L.reached - 1) || d.preview ? '' : 'disabled'} aria-label="${i + 1}. ${s}" title="${s}"></button>`).join('')}</div>
      <div class="fd-stagename"><b>${L.stage + 1}/7</b> ${STAGES[L.stage]}</div>
    </header>
    <div class="fd-body" id="fd-body">${stageHtml(ctx)}</div>
    <nav class="fd-bar"><div>
      ${L.stage > 0 ? `<button type="button" id="fd-back">${line('prev', 17)}السابق</button>` : `<a class="btn" href="${home ? bookHref(home) : subjectHref(SK)}">${home ? 'فصول الكتاب' : 'الخريطة'}</a>`}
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
  $app.querySelectorAll('[data-go]').forEach(b => { b.onclick = () => go(ctx, Number(b.dataset.go)); });
  document.getElementById('fd-back')?.addEventListener('click', () => go(ctx, L.stage - 1));
  document.getElementById('fd-next')?.addEventListener('click', () => {
    if (L.stage === 3 && L.step < c.example.steps.length) { L.step++; render(ctx); document.querySelector('.fd-ws:last-of-type')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); return; }
    go(ctx, L.stage + 1);
  });
  // الأسئلة
  $app.querySelectorAll('.fd-q').forEach(box => {
    box.querySelectorAll('.st-opt:not([disabled])').forEach(b => { b.onclick = () => answer(ctx, box.dataset.key, Number(b.dataset.orig), box); });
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
  L.orders[key] ||= shuffle([...q.options.keys()]);
  const order = L.orders[key];
  return `<div class="fd-q" data-key="${key}">
    ${bank ? `<div class="small muted">${q.examYear ? `<span class="badge year">ورد في تحصيلي ${q.examYear}</span> ` : ''}سؤال من التجميعات</div>` : ''}
    <div class="st-stem">${bank ? stemHtml(q.stem, esc) : inline(q.stem, esc)}</div>
    ${bank ? qImages(q.images, 'q-figs st-figs') : ''}
    ${bank && q.stimulus ? `<div class="table-wrap"><table class="data-table"><thead><tr>${q.stimulus.headers.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead>
      <tbody>${q.stimulus.rows.map(r => `<tr>${r.map(x => `<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>` : ''}
    <div class="st-opts" role="radiogroup">${order.map((orig, pos) => {
      let cls = '';
      if (res) cls = orig === res.correctIndex ? 'ok' : orig === res.choice ? 'bad' : 'dim';
      return `<button type="button" class="opt st-opt ${cls}" data-orig="${orig}" ${res ? 'disabled' : ''} role="radio" aria-checked="${!!res && orig === res.choice}">
        <span class="letter">${LETTERS[pos]}</span><span>${inline(q.options[orig], esc)}</span>${cls === 'ok' ? `<span class="st-mark">${line('check', 16)}</span>` : cls === 'bad' ? `<span class="st-mark">${line('cross', 16)}</span>` : ''}</button>`;
    }).join('')}</div>
    ${res ? fbHtml(res, q, order, esc) : ''}
  </div>`;
}

function fbHtml(res, q, order, esc) {
  const notes = res.distractorNotes || [];
  const pos = o => LETTERS[order.indexOf(o)];
  const others = [...q.options.keys()].filter(o => o !== res.correctIndex && o !== res.choice && notes[o]);
  return `<div class="notice ${res.correct ? 'ok' : 'bad'} st-fb" role="status">
    <strong>${icon(res.correct ? 'check' : 'cross', 26)}<span>${res.correct ? 'إجابة صحيحة' : `ليست هذه. الصحيح: (${pos(res.correctIndex)})`}</span></strong>
    ${!res.correct && notes[res.choice] ? `<p><b>لماذا (${pos(res.choice)}) ليست صحيحة؟</b> ${inline(notes[res.choice], esc)}</p>` : ''}
    ${res.explanation ? `<p>${inline(res.explanation, esc)}</p>` : ''}
    ${others.length ? `<button type="button" class="linklike fd-others">سبب خطأ البدائل الأخرى</button>
      <ul class="fd-others-list" hidden>${others.map(o => `<li><b>(${pos(o)})</b> ${inline(notes[o], esc)}</li>`).join('')}</ul>` : ''}
  </div>`;
}

async function answer(ctx, key, choice, box) {
  const { api, fail } = ctx;
  const cur = L;
  box.querySelectorAll('.st-opt').forEach(x => { x.disabled = true; });
  const body = key.startsWith('b') ? { concept: L.id, question: Number(key.slice(1)), choice } : { concept: L.id, item: key, choice };
  try {
    const r = await api('/foundation/answer', { method: 'POST', body, keep: true });
    cur.answers[key] = { ...r, choice };
  } catch (e) { fail(e); }
  if (L === cur && document.querySelector('.fd-run')) { const y = window.scrollY; render(ctx); window.scrollTo(0, y); }
}

// ---------- المراحل ----------
function stageHtml(ctx) {
  const { esc } = ctx;
  const d = L.data, c = d.content;
  switch (L.stage) {
    case 0: return `<section class="card">
      <p class="fd-lead">قبل أن نبدأ: سؤال واحد يكشف ما تعرفه. لا يدخل في حالة إتقانك، فأجب بما تظنه.</p>
      ${qHtml(c.warm, 'warm', esc)}
      ${weakPrereqs(esc)}</section>`;
    case 1: return `<section class="card">
      ${(c.discover?.blocks || []).map(b => rich(b, esc)).join('')}
      ${c.discover?.sim ? `<div id="fd-sim">${simHtml(esc)}</div>` : ''}
      ${c.discover?.after && (!c.discover.sim || simDone()) ? `<div class="fd-after">${rich(c.discover.after, esc)}</div>` : ''}
      ${c.discover?.sim ? '<p class="small muted">هذه المرحلة اختيارية: يمكنك التخطي إلى شرح المفهوم.</p>' : ''}</section>`;
    case 2: return `<div class="fd-deck" id="fd-deck">${c.cards.map((k, i) => `<section class="card fd-cardx" aria-label="${i + 1} من ${c.cards.length}"><h3>${esc(k.title)}</h3>${rich(k.body, esc)}</section>`).join('')}</div>
      <div class="fd-dots"><button type="button" id="fd-cprev" aria-label="البطاقة السابقة">${line('prev', 17)}</button>
        ${c.cards.map((_, i) => `<span class="${i === L.card ? 'on' : ''}"></span>`).join('')}
        <button type="button" id="fd-cnext" aria-label="البطاقة التالية">${line('next', 17)}</button></div>
      <p class="small muted fd-center">اسحب البطاقات أو استخدم الأسهم</p>`;
    case 3: return `<section class="card"><h3 class="fd-h3">مثال محلول</h3><p>${inline(c.example.question, esc)}</p>
      ${c.example.steps.slice(0, L.step).map(s => `<div class="fd-ws"><b>${esc(s.title)}</b><div>${inline(s.body, esc)}</div></div>`).join('')}
      ${L.step < c.example.steps.length ? `<button type="button" id="fd-step">${line('plus', 16)}اعرض الخطوة ${L.step + 1} من ${c.example.steps.length}</button>` : ''}</section>`;
    case 4: {
      const done = c.check.filter(q => L.answers[q.id]), ok = done.filter(q => L.answers[q.id].correct).length;
      return `<section class="card"><p class="fd-lead">ثلاثة أسئلة قصيرة. تدخل أول إجابة عن كل سؤال في حالة إتقانك.</p>
        ${c.check.map((q, i) => `<div class="fd-qn">السؤال ${i + 1} من ${c.check.length}</div>${qHtml(q, q.id, esc)}`).join('<hr class="fd-hr">')}
        ${done.length === c.check.length ? (ok >= 2 ? `<p class="notice ok">أحسنت: ${ok} من ${c.check.length}. انطلق الآن إلى أسئلة من التجميعات.</p>`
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
}

export const resetFoundation = () => { L = null; };
