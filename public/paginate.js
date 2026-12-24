// تقسيم أوراق الاختبار إلى صفحات A4 قبل الطباعة، مع ترقيم مستقل لكل نموذج («صفحة 1 من 2» لكل نموذج)،
// بدل ترقيم المتصفح الذي يعدّ صفحات الملف كله ويضيف الرابط والتاريخ في الهامش.
// الصفحة بهامش صفر (@page) فلا يبقى للمتصفح مكان لترويسته وتذييله، والهوامش الفعلية حشوة داخل كل صفحة.
// تُقاس الورقة بعرض محتوى الصفحة (190 مم) ثم تُوزَّع وحداتها (الترويسة، عنوان كل سؤال، كل سؤال) على الصفحات
// دون قسمة سؤال بين صفحتين، ويبقى عنوان السؤال (وجدول الإجابة بعده) مع أول سؤال تحته.

const MM = 96 / 25.4;
// وضعان للصفحة:
// fixed: هامش الطباعة صفر (Chrome وEdge وFirefox)، فالصفحة A4 كاملة بحشوة 10 مم ورقمها في أسفلها؛ المحتوى حتى 273 مم بعرض 190 مم.
// flow: Safari وكل متصفحات iPhone/iPad تتجاهل الهامش الصفري وتضيف هوامشها وترويستها، فلا تُثبَّت الصفحة بارتفاع
//       (كان يفيض فتظهر صفحات فارغة)؛ يُترك للمتصفح هامشه، ويُقلَّل المحتوى (235 مم بعرض 180 مم) ليتسع دائمًا، والرقم تحته.
// التقسيم واحد في الوضعين (273 × 190 مم) فتكون صفحات النموذج نفسها في كل متصفح، وتطابق تقدير «صفحتان قدر الإمكان»؛
// وفي flow تُصغَّر الصفحة كلها بنسبة 235/273 (zoom) لتتسع داخل هوامش Safari بدل تقصير الصفحة (كان يزيد عدد الصفحات).
const MODES = { fixed: { h: 273, w: 190, zoom: 1 }, flow: { h: 273, w: 190, zoom: 235 / 273 } };
let CONTENT_H = MODES.fixed.h * MM;

// وحدات الورقة بالترتيب: كل ابن مباشر للورقة، إلا القوائم والأقسام فتُفتح إلى عناصرها
function atomsOf(paper) {
  const out = [];
  const walk = el => {
    for (const c of el.children) {
      if (c.matches('section.paper-q')) walk(c);
      else if (c.matches('ol.paper-mcq, ol.paper-essay, ol.key-list')) out.push(...c.children);
      else out.push(c);
    }
  };
  walk(paper);
  return out;
}
// عنوان سؤال أو جدول إجابة يبقى مع ما بعده
const keepNext = el => el.matches('.q-title, .answer-grid');

function pagesOf(paper) {
  const atoms = atomsOf(paper);
  const top = paper.getBoundingClientRect().top;
  const pages = [[]];
  let pageTop = 0;
  atoms.forEach((a, i) => {
    const r = a.getBoundingClientRect(), y0 = r.top - top, y1 = r.bottom - top;
    let cur = pages[pages.length - 1];
    if (cur.length && y1 - pageTop > CONTENT_H) {
      // ينقل معه ما قبله من عناوين حتى لا يبقى عنوان وحده آخر الصفحة
      const carry = [];
      while (cur.length > 1 && keepNext(cur[cur.length - 1])) carry.unshift(cur.pop());
      pages.push(cur = carry);
      pageTop = (carry.length ? carry[0].getBoundingClientRect().top - top : y0);
    }
    cur.push(a);
    if (cur.length === 1) pageTop = y0;
  });
  // «انتهت الأسئلة» لا تُطبع وحدها في صفحة: ينتقل معها آخر سؤال
  const last = pages[pages.length - 1], prev = pages[pages.length - 2];
  if (prev && last.length === 1 && last[0].matches('.paper-end') && prev.length > 1 && prev[prev.length - 1].matches('.pq')) {
    last.unshift(prev.pop());
    while (prev.length > 1 && keepNext(prev[prev.length - 1])) last.unshift(prev.pop());
  }
  return pages.filter(p => p.length);
}

// البدائل في أقل عدد من الأسطر يتسع لها عرض الصفحة فعلًا (بالقياس لا بعدد الحروف): صف واحد، ثم عمودان، ثم بديل في كل سطر
const OPT_CLS = { 4: 'n4', 3: '', 2: 'two', 1: 'stack' };
function fitOptions(root) {
  const boxes = [...root.querySelectorAll('.pq-opts')];
  root.classList.add('pp-natural');
  const need = boxes.map(b => Math.max(0, ...[...b.children].map(s => s.getBoundingClientRect().width)));
  root.classList.remove('pp-natural');
  const plan = boxes.map((b, i) => {
    const cs = getComputedStyle(b), gap = parseFloat(cs.columnGap) || 0, w = b.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const fits = n => need[i] <= (w - gap * (n - 1)) / n - 1;
    const n = b.children.length;
    return (n === 3 || n === 4) && fits(n) ? n : n > 1 && fits(2) ? 2 : 1;
  });
  const cls = plan.map(n => ('pq-opts ' + OPT_CLS[n]).trim());
  boxes.forEach((b, i) => { b.className = cls[i]; });
  return cls;
}

// يعيد بناء صفحة من وحداتها مع آبائها (القسم والقائمة) بنسخ سطحية، ويضبط بداية الترقيم في القوائم
function buildPage(paper, atoms) {
  const root = paper.cloneNode(false);
  const made = new Map([[paper, root]]);
  const holder = el => {
    if (made.has(el)) return made.get(el);
    const parent = holder(el.parentElement);
    const copy = el.cloneNode(false);
    if (el.tagName === 'OL') copy.setAttribute('start', String([...el.children].indexOf(atoms.find(a => a.parentElement === el)) + 1));
    parent.append(copy);
    made.set(el, copy);
    return copy;
  };
  atoms.forEach(a => holder(a.parentElement).append(a.cloneNode(true)));
  return root;
}

/** يبني من أوراق out نسخة الطباعة مقسمة إلى صفحات، ويعيد عنصرها. */
export async function paginatePapers(out, mode = 'fixed') {
  document.querySelector('.papers-paged')?.remove();
  const src = out.querySelector('.papers');
  if (!src) return null;
  CONTENT_H = MODES[mode].h * MM;
  // القياس بتنسيق الطباعة لا بتنسيق الشاشة الصغيرة
  const meas = Object.assign(document.createElement('div'), { className: 'pp-measure' });
  meas.style.width = MODES[mode].w + 'mm';
  meas.append(src.cloneNode(true));
  document.body.append(meas);
  // صور الأسئلة: يُنتظر تحميلها (بحد أقصى 3 ثوانٍ) حتى يُحسب ارتفاعها الفعلي
  const imgs = [...meas.querySelectorAll('img')].filter(i => !i.complete);
  if (imgs.length) await Promise.race([Promise.all(imgs.map(i => i.decode().catch(() => {}))), new Promise(r => setTimeout(r, 3000))]);
  document.body.classList.add('pp-measuring');
  fitOptions(meas);
  const paged = Object.assign(document.createElement('div'), { className: 'papers-paged pp-' + mode });
  if (MODES[mode].zoom !== 1) paged.style.setProperty('--pp-zoom', MODES[mode].zoom.toFixed(3));
  for (const set of meas.querySelectorAll('.set-student, .set-key')) {
    const box = Object.assign(document.createElement('div'), { className: set.className });
    for (const paper of set.querySelectorAll(':scope > .paper')) {
      const pages = pagesOf(paper);
      pages.forEach((atoms, i) => {
        const page = Object.assign(document.createElement('div'), { className: 'ppage' });
        page.append(buildPage(paper, atoms));
        if (pages.length > 1) page.insertAdjacentHTML('beforeend', `<div class="ppage-no">صفحة ${i + 1} من ${pages.length}</div>`);
        box.append(page);
      });
    }
    paged.append(box);
  }
  meas.remove();
  document.body.classList.remove('pp-measuring');
  // مباشرة تحت body (كأوراق الإجابة) فلا يؤثر فيها تخطيط الصفحة والقائمة الجانبية
  document.body.append(paged);
  return paged;
}

// Safari وكل متصفحات iPhone/iPad (ومنها Chrome على iPad) تفرض هوامشها في الطباعة
export const isWebKit = () => {
  const ua = navigator.userAgent || '';
  return /AppleWebKit/.test(ua) && !/(Chrome|Chromium|Edg|OPR)\//.test(ua);
};

// قاعدة الصفحة أثناء طباعة الاختبار فقط، عبر CSSOM (تسمح به سياسة أمان المحتوى بخلاف عنصر <style>):
// fixed بهامش صفر فلا يبقى للمتصفح مكان للرابط والتاريخ؛ flow بهامش عادي ودون ترقيم الصفحات العام (لكل نموذج ترقيمه).
const RULES = {
  fixed: '@page { size: A4 portrait; margin: 0; }',
  flow: '@page { size: A4 portrait; margin: 10mm 10mm 12mm; @bottom-center { content: none; } }',
};
let pageSheet = null;
/** يعيد false إن تعذّر (متصفح قديم). */
export function setPageRule(mode) {
  if (!('adoptedStyleSheets' in document) || typeof CSSStyleSheet?.prototype?.replaceSync !== 'function') return false;
  const rest = document.adoptedStyleSheets.filter(x => x !== pageSheet);
  if (!mode) { document.adoptedStyleSheets = rest; return true; }
  if (!pageSheet) pageSheet = new CSSStyleSheet();
  try { pageSheet.replaceSync(RULES[mode]); } catch { pageSheet.replaceSync(RULES[mode].replace(/@bottom-center[^}]*}/, '')); }
  document.adoptedStyleSheets = [...rest, pageSheet];
  return true;
}

/** وضع الصفحة المناسب لهذا المتصفح */
export const printMode = () => (isWebKit() || !('adoptedStyleSheets' in document) ? 'flow' : 'fixed');

/** عدد صفحات الطباعة لأطول نسخة طالب في out (بالتقسيم نفسه المستخدم عند الطباعة)؛ لاختيار التنسيق «صفحتان قدر الإمكان». */
export async function studentPages(out) {
  const papers = [...out.querySelectorAll('.set-student > .paper')];
  if (!papers.length) return 0;
  CONTENT_H = MODES.fixed.h * MM;
  const meas = Object.assign(document.createElement('div'), { className: 'pp-measure' });
  meas.style.width = MODES.fixed.w + 'mm';
  const box = Object.assign(document.createElement('div'), { className: 'papers' }), set = Object.assign(document.createElement('div'), { className: 'set-student' });
  papers.forEach(p => set.append(p.cloneNode(true)));
  box.append(set); meas.append(box); document.body.append(meas);
  const imgs = [...meas.querySelectorAll('img')].filter(i => !i.complete);
  if (imgs.length) await Promise.race([Promise.all(imgs.map(i => i.decode().catch(() => {}))), new Promise(r => setTimeout(r, 3000))]);
  document.body.classList.add('pp-measuring');
  try {
    // المعاينة على الشاشة تتبع توزيع البدائل نفسه
    const cls = fitOptions(set);
    papers.flatMap(p => [...p.querySelectorAll('.pq-opts')]).forEach((b, i) => { b.className = cls[i]; });
    return Math.max(...[...set.children].map(p => pagesOf(p).length));
  }
  finally { meas.remove(); document.body.classList.remove('pp-measuring'); }
}
