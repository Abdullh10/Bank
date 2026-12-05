// تقسيم أوراق الاختبار إلى صفحات A4 قبل الطباعة، مع ترقيم مستقل لكل نموذج («صفحة 1 من 2» لكل نموذج)،
// بدل ترقيم المتصفح الذي يعدّ صفحات الملف كله ويضيف الرابط والتاريخ في الهامش.
// الصفحة بهامش صفر (@page) فلا يبقى للمتصفح مكان لترويسته وتذييله، والهوامش الفعلية حشوة داخل كل صفحة.
// تُقاس الورقة بعرض محتوى الصفحة (190 مم) ثم تُوزَّع وحداتها (الترويسة، عنوان كل سؤال، كل سؤال) على الصفحات
// دون قسمة سؤال بين صفحتين، ويبقى عنوان السؤال (وجدول الإجابة بعده) مع أول سؤال تحته.

const MM = 96 / 25.4;
const CONTENT_H = 273 * MM; // 297 − 10 (أعلى) − 14 (أسفل، فيها رقم الصفحة)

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
  return pages.filter(p => p.length);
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
export async function paginatePapers(out) {
  document.querySelector('.papers-paged')?.remove();
  const src = out.querySelector('.papers');
  if (!src) return null;
  // القياس بتنسيق الطباعة لا بتنسيق الشاشة الصغيرة
  const meas = Object.assign(document.createElement('div'), { className: 'pp-measure' });
  meas.append(src.cloneNode(true));
  document.body.append(meas);
  // صور الأسئلة: يُنتظر تحميلها (بحد أقصى 3 ثوانٍ) حتى يُحسب ارتفاعها الفعلي
  const imgs = [...meas.querySelectorAll('img')].filter(i => !i.complete);
  if (imgs.length) await Promise.race([Promise.all(imgs.map(i => i.decode().catch(() => {}))), new Promise(r => setTimeout(r, 3000))]);
  document.body.classList.add('pp-measuring');
  const paged = Object.assign(document.createElement('div'), { className: 'papers-paged' });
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

// Safari وكل متصفحات iPhone/iPad قد تفرض هوامش للطباعة: تُصغَّر الصفحة قليلًا لتتسع فلا تنقسم على صفحتين
export const isWebKit = () => {
  const ua = navigator.userAgent || '';
  return /AppleWebKit/.test(ua) && !/(Chrome|Chromium|Edg|OPR)\//.test(ua);
};

// قاعدة الصفحة بهامش صفر أثناء طباعة الاختبار فقط، عبر CSSOM (تسمح به سياسة أمان المحتوى بخلاف عنصر <style>)
let pageSheet = null;
/** يعيد false إن تعذّر (متصفح قديم): تبقى هوامش الطباعة العامة، فتُصغَّر الصفحات لتتسع داخلها. */
export function setPageRule(on) {
  if (!('adoptedStyleSheets' in document) || typeof CSSStyleSheet?.prototype?.replaceSync !== 'function') return false;
  if (!pageSheet) { pageSheet = new CSSStyleSheet(); pageSheet.replaceSync('@page { size: A4 portrait; margin: 0; }'); }
  const rest = document.adoptedStyleSheets.filter(x => x !== pageSheet);
  document.adoptedStyleSheets = on ? [...rest, pageSheet] : rest;
  return true;
}
