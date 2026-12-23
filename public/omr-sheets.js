// رسم أوراق الإجابة بصيغة SVG بوحدة المليمتر بالأبيض والأسود: ورقة A4 (القالب v2) أو ربع صفحة (v3، أربعة طلاب في الصفحة).
// الهندسة كلها من omr-template.js (المرجع نفسه الذي يقرأ به المحرك).
import { renderMath } from './math.js';
import { A4_V2, HALF, QUARTER, QUARTER_U, encodeStrip, LETTERS, USER_PREFIX, usernameOf, qrText } from './omr-template.js';
import { qrPath } from './omr-qr.js';

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const t = (x, y, s, size = 3.2, extra = '') => `<text x="${x}" y="${y}" font-size="${size}" ${extra}>${esc(s)}</text>`;
const rt = (x, y, s, size = 3.2, extra = '') => t(x, y, s, size, `direction="rtl" text-anchor="start" ${extra}`); // محاذاة يمين عند x
const ct = (x, y, s, size = 3.2, extra = '') => t(x, y, s, size, `direction="rtl" text-anchor="middle" ${extra}`);
// نص طويل: يصغر خطه حتى لا يتجاوز عرضه (بالتقريب) فيدخل منطقة الرمز
const fit = (s, size, maxMm) => Math.max(2.4, Math.min(size, maxMm / Math.max(1, String(s).length * 0.5)));
const circle = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#000" stroke-width="0.3"/>`;
// دائرة مظللة مطبوعة: نموذج الورقة الشخصية يُظلَّل تلقائيًا حسب التوزيع، فلا يحتاج الطالب إلى تظليله
const dot = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#000" stroke="#000" stroke-width="0.3" data-prefilled="1"/>`;

/**
 * ورقة واحدة.
 * exam: {id, title, header:{school, subject, ...}, models:[{index, label, items:[{n}]}]}
 * kind: 'personal' (sheet: {id, token, model}, student: {name, section, code}) أو 'unified'
 */
// يتسع ربع الصفحة للاختبار؟ الشخصية حتى 26 سؤالًا، والموحدة حتى 20
export const quarterFits = (exam, kind) => exam.models[0].items.length <= (kind === 'unified' ? QUARTER_U : QUARTER).maxItems;
// نصف الصفحة بقالبه الخاص (دوائر أكبر) حتى 54 سؤالًا؛ وما زاد يُطبع بقالب A4 مصغّرًا
export const halfFits = exam => exam.models[0].items.length <= HALF.maxItems;

// العلامات المرجعية وشريط الرمز (يحمل إصدار القالب)
function frame(L, examId, sheetId) {
  const parts = L.markers.map(([x, y]) => `<rect x="${x - L.markerSize / 2}" y="${y - L.markerSize / 2}" width="${L.markerSize}" height="${L.markerSize}" fill="#000"/>`);
  const S = L.strip;
  encodeStrip({ version: L.version, examId, sheetId }).forEach((b, i) => {
    if (b) { const [x, y] = L.stripCell(i); parts.push(`<rect x="${(x - S.cellW / 2).toFixed(2)}" y="${(y - S.cellH / 2).toFixed(2)}" width="${S.cellW}" height="${S.cellH}" fill="#000"/>`); }
  });
  return parts;
}

// شبكة الإجابات: رؤوس البدائل فوق كل عمود، ثم رقم السؤال ودوائره
function answersGrid(L, exam, nOpts, sizes) {
  const nItems = exam.models[0].items.length, rows = L.rowsFor(nItems), parts = [];
  for (let c = 0; c < L.columnsFor(nItems); c++) {
    const first = c * rows + 1, last = Math.min(nItems, first + rows - 1);
    const maxOpts = Math.max(...Array.from({ length: last - first + 1 }, (_, k) => nOpts(first + k)));
    const g = L.itemGeom(first, nItems);
    if (!L.lettersInside) for (let j = 0; j < maxOpts; j++) parts.push(ct(g.bubbles[j][0], L.grid.headY, LETTERS[j], sizes.head, 'font-weight="700"'));
  }
  for (let i = 1; i <= nItems; i++) {
    const g = L.itemGeom(i, nItems);
    parts.push(t(g.numX, g.y + sizes.num * 0.36, String(i), sizes.num, `text-anchor="end" font-weight="${i % 5 === 0 ? 800 : 500}"`));
    for (let j = 0; j < nOpts(i); j++) {
      parts.push(circle(...g.bubbles[j], L.bubbleR));
      // حرف البديل داخل الدائرة بلون رمادي فاتح: يرشد الطالب ولا يُحسب تظليلًا (القارئ يعاير الفارغ من الورقة نفسها)
      if (L.lettersInside) parts.push(ct(g.bubbles[j][0], g.bubbles[j][1] + L.bubbleR * 0.36, LETTERS[j], L.bubbleR * 1.05, 'fill="#9a9a9a"'));
    }
  }
  return parts;
}

const svgWrap = (L, parts) => `<svg class="omr-sheet" data-layout="${L.version}" xmlns="http://www.w3.org/2000/svg" width="${L.page.w}mm" height="${L.page.h}mm" viewBox="0 0 ${L.page.w} ${L.page.h}"
    preserveAspectRatio="xMidYMid meet" font-family="'IBM Plex Sans Arabic', 'Noto Naskh Arabic', sans-serif" fill="#000">${parts.join('')}</svg>`;

// ورقة ربع صفحة شخصية (105 × 148.5 مم)
function quarterSvg({ exam, sheet, student, qrcode, nOpts, model }) {
  const L = QUARTER, h = exam.header || {}, parts = frame(L, exam.id, sheet.id);
  const R = 97; // الحافة اليمنى للنصوص
  let y = 14;
  if (h.school) { parts.push(rt(R, y, h.school, 2.3, 'fill="#333"')); y += 4.2; }
  parts.push(rt(R, y, exam.title, fit(exam.title, 3.1, 60), 'font-weight="700"')); y += 5.2;
  parts.push(rt(R, y, `الطالب: ${student.name}`, fit(student.name + 'الطالب: ', 3.1, 60), 'font-weight="700"')); y += 4.6;
  parts.push(rt(R, y, `${student.section ? 'الشعبة: ' + student.section + '   ' : ''}${usernameOf(student.code) || student.username || ''}`, 2.6)); y += 4.6;
  parts.push(rt(R, y, 'ظلّل الدائرة كاملةً؛ دائرة واحدة لكل سؤال.', 2.25, 'fill="#333"'));

  parts.push(`<rect x="${L.qr.x - 1.5}" y="${L.qr.y - 1.5}" width="${L.qr.size + 3}" height="${L.qr.size + 3}" fill="#fff"/>`);
  if (qrcode) parts.push(qrPath(qrcode, qrText(exam.id, sheet.id, sheet.token), L.qr.x, L.qr.y, L.qr.size));
  parts.push(ct(L.qr.x + L.qr.size / 2, L.qr.y + L.qr.size + 5, `النموذج (${model.label})`, 3.6, 'font-weight="800"'));
  parts.push(ct(L.qr.x + L.qr.size / 2, L.qr.y + L.qr.size + 8.6, `ورقة ${sheet.id}`, 2.1, 'fill="#444"'));

  parts.push(rt(R, L.model.y + 1.1, `نموذجك (${model.label}) مظلل:`, 2.7, 'font-weight="700"'));
  exam.models.forEach(m => { const [x, yy] = L.modelBubble(m.index); parts.push((m.index === model.index ? dot : circle)(x, yy, L.model.r), ct(x, yy - 3.4, m.label, 2.5)); });
  parts.push(...answersGrid(L, exam, nOpts, { head: 2.9, num: 2.8 }));
  return svgWrap(L, parts);
}

// شبكة اسم المستخدم: خانة «st» ثابتة ثم أعمدة الأرقام، وأرقام 0–9 في العمود الأيمن من الخانة
// title: عنوان فوق الشبكة؛ يُترك فارغًا حين يضيق المكان فوقها (الربع: العنوان يسارها)
function idGrid(L, { title, titleSize, digitSize }) {
  const ID = L.id, parts = [], box = Math.min(5.2, ID.dx - 0.6), bh = box + 0.4;
  if (title) parts.push(ct(ID.x0 + ((ID.digits - 2) * ID.dx) / 2, ID.boxY - 5.5, title, titleSize, 'font-weight="700"'));
  parts.push(`<rect x="${ID.x0 - ID.dx - box / 2}" y="${ID.boxY - bh / 2}" width="${box}" height="${bh}" fill="#e6e6e6" stroke="#000" stroke-width="0.25"/>`);
  parts.push(`<text x="${ID.x0 - ID.dx}" y="${ID.boxY + titleSize * 0.33}" font-size="${titleSize}" font-weight="700" text-anchor="middle" direction="ltr">${USER_PREFIX}</text>`);
  for (let c = 0; c < ID.digits; c++) {
    const [x] = L.idBubble(c, 0);
    parts.push(`<rect x="${x - box / 2}" y="${ID.boxY - bh / 2}" width="${box}" height="${bh}" fill="none" stroke="#000" stroke-width="0.25"/>`);
    for (let d = 0; d < 10; d++) parts.push(circle(...L.idBubble(c, d), ID.r));
  }
  for (let d = 0; d < 10; d++) parts.push(ct(ID.x0 - ID.dx, L.idBubble(0, d)[1] + digitSize * 0.38, String(d), digitSize));
  return parts;
}

// ورقة ربع صفحة موحدة (105 × 148.5 مم): الاسم والشعبة كتابةً، والأسئلة أعلاها، وشبكة اسم المستخدم أسفلها، والنموذج يسارًا
function quarterUnifiedSvg({ exam, nOpts }) {
  const L = QUARTER_U, parts = frame(L, exam.id, 0), R = 97;
  parts.push(ct(52.5, 9, exam.title, fit(exam.title, 2.6, 70), 'font-weight="700"'));
  parts.push(rt(R, 16, 'الاسم: ...................................... الشعبة: ..........', 2.7));
  parts.push(...answersGrid(L, exam, nOpts, { head: 2.6, num: 2.6 }));
  // لا عنوان فوق الشبكة: يلاصق السؤال العاشر؛ العنوان يسارها بمحاذاة خانة st
  parts.push(...idGrid(L, { title: '', titleSize: 2.7, digitSize: 2.3 }));
  parts.push(rt(L.id.x0 - L.id.dx - 4.5, L.id.boxY + 1, 'اسم المستخدم:', 2.8, 'font-weight="700"'));
  // يسار الشبكة: تعليمات قصيرة ثم رمز النموذج
  ['اكتب أرقام اسم المستخدم', 'بعد st في المربعات،', 'وظلّل تحت كل رقم.', 'دائرة واحدة لكل سؤال.'].forEach((line, i) => parts.push(rt(54, 92 + i * 4.4, line, 2.3, 'fill="#333"')));
  parts.push(rt(54, L.model.y - 9, 'ظلّل رمز النموذج:', 2.6, 'font-weight="700"'));
  exam.models.forEach(m => { const [x, yy] = L.modelBubble(m.index); parts.push(circle(x, yy, L.model.r), ct(x, yy - 3.2, m.label, 2.4)); });
  return svgWrap(L, parts);
}

export function sheetSvg({ exam, kind, sheet = null, student = null, qrcode = null, size = 'a4' }) {
  const nItems = exam.models[0].items.length;
  const nOpts = i => Math.max(...exam.models.map(m => m.items[i - 1].n)); // البدائل المطبوعة لكل موضع (أكبرها بين النماذج)
  const personal = kind === 'personal';
  const model = personal ? exam.models.find(m => m.index === sheet.model) : null;
  if (size === 'quarter' && quarterFits(exam, kind)) return personal ? quarterSvg({ exam, sheet, student, qrcode, nOpts, model }) : quarterUnifiedSvg({ exam, nOpts });
  const half = size === 'half' && halfFits(exam);
  const L = half ? HALF : A4_V2, QR = L.qr, ID = L.id, MODEL = L.model;
  const parts = frame(L, exam.id, personal ? sheet.id : 0);

  // الترويسة (يمين)
  const h = exam.header || {};
  let y = 25;
  if (h.school) { parts.push(rt(190, y, h.school, 3.2, 'fill="#333"')); y += 5.5; }
  parts.push(rt(190, y, exam.title, fit(exam.title, 4.4, 128), 'font-weight="700"')); y += 6.5;
  parts.push(rt(190, y, 'ورقة الإجابة' + (h.subject ? ` — ${h.subject}` : ''), 3.4)); y += 7;
  if (personal) {
    parts.push(rt(190, y, `الطالب: ${student.name}`, fit(student.name + 'الطالب: ', 3.8, 128), 'font-weight="700"')); y += 5.5;
    parts.push(rt(190, y, `${student.section ? 'الشعبة: ' + student.section + '   ' : ''}اسم المستخدم: ${usernameOf(student.code) || student.username || '—'}`, 3.2)); y += 6;
  } else {
    parts.push(rt(190, y, 'اسم الطالب: .............................................', 3.6)); y += 6.5;
    parts.push(rt(190, y, 'الشعبة: ..................', 3.4)); y += 6;
  }
  const tips = [
    'ظلّل الدائرة كاملةً بقلم رصاص أو قلم أزرق/أسود.',
    'دائرة واحدة لكل سؤال؛ لا تضع ✓ ولا ×.',
    'عند التغيير امسح التظليل السابق جيدًا.',
    personal ? 'لا تكتب على الرمز المربع ولا قرب المربعات السوداء.' : 'اكتب أرقام اسم المستخدم بعد st وظلّل كل رقم تحته.',
  ];
  parts.push(`<rect x="108" y="${y - 3.5}" width="84" height="${tips.length * 4.6 + 3}" rx="1.5" fill="none" stroke="#000" stroke-width="0.25"/>`);
  tips.forEach((s, i) => parts.push(rt(189, y + 1.2 + i * 4.6, '• ' + s, 2.9)));

  // يسار: رمز QR (شخصية) أو شبكة رقم الطالب (موحدة)
  if (personal) {
    parts.push(`<rect x="${QR.x - 2}" y="${QR.y - 2}" width="${QR.size + 4}" height="${QR.size + 4}" fill="#fff"/>`);
    if (qrcode) parts.push(qrPath(qrcode, qrText(exam.id, sheet.id, sheet.token), QR.x, QR.y, QR.size));
    parts.push(ct(QR.x + QR.size / 2, QR.y + QR.size + 6.5, `النموذج (${model.label})`, half ? 6 : 5.2, 'font-weight="800"'));
    parts.push(ct(QR.x + QR.size / 2, QR.y + QR.size + (half ? 12 : 11), `ورقة رقم ${sheet.id}`, half ? 3.2 : 2.6, 'fill="#444"'));
  } else {
    parts.push(...idGrid(L, { title: 'اسم المستخدم', titleSize: half ? 4 : 3.4, digitSize: half ? 3.4 : 2.8 }));
  }

  // رمز النموذج
  parts.push(rt(190, MODEL.y + 1.2, personal ? `نموذجك (${model.label}) مظلل مسبقًا:` : 'ظلّل رمز النموذج:', 3.2, 'font-weight="700"'));
  exam.models.forEach(m => {
    const [x, yy] = L.modelBubble(m.index);
    parts.push((personal && m.index === model.index ? dot : circle)(x, yy, MODEL.r), ct(x, yy - MODEL.r - 1.3, m.label, half ? 3.8 : 2.9));
  });

  // الإجابات
  parts.push(...answersGrid(L, exam, nOpts, half ? { head: 4.4, num: 4.2 } : { head: 3.2, num: 3.1 }));
  parts.push(t(30, 277.5, `${L.name} · اختبار ${exam.id}${personal ? ' · ورقة ' + sheet.id : ' · موحّدة'}`, 2.4, 'fill="#444"'));
  parts.push(rt(180, 277.5, 'لا تكتب في هذا الشريط', 2.4, 'fill="#444"'));

  return svgWrap(L, parts);
}

// قائمة أرقام الطلاب للورقة الموحدة (يوزعها المعلم قبل الاختبار)
export function codesListHtml(exam, roster) {
  const rows = roster.map((s, i) => `<tr><td>${i + 1}</td><td>${esc(s.name)}</td><td>${esc(s.section || '')}</td><td class="omr-code" dir="ltr">${esc(usernameOf(s.code) || '— (ورقة شخصية)')}</td></tr>`).join('');
  return `<div class="omr-codes"><h2>${esc(exam.title)} — أسماء المستخدمين للورقة الموحدة</h2>
    <table><thead><tr><th>م</th><th>الطالب</th><th>الشعبة</th><th>اسم المستخدم</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}

// متصفحات WebKit (Safari وكل متصفحات iPhone/iPad) تضيف هوامش وترويسة وتذييلًا للطباعة ولا تلتزم بهوامش @page:
// الورقة بطول A4 كاملًا تتجاوز المساحة القابلة للطباعة فتنقسم على صفحتين (الثانية فارغة). لذلك تُصغَّر فيها لتتسع دائمًا.
// التصغير لا يضر القراءة: المحرك يقيس من العلامات الأربع مهما كان الحجم.
const isWebKitPrint = () => {
  const ua = navigator.userAgent || '';
  return /AppleWebKit/.test(ua) && !/(Chrome|Chromium|Edg|OPR)\//.test(ua);
};

/**
 * طباعة أوراق أو مستندات، كل عنصر في صفحة A4 مستقلة، ثم تُحذف بعد الطباعة.
 * mode: 'sheet' ورقة A4 لكل صفحة | 'half' ورقتان A4 مصغّرتان (A5) في كل صفحة مع خط القص | 'quad' أربع أوراق ربع صفحة في كل صفحة مع خطوط القص
 *       | 'doc' مستند نصي متدفق (قوائم ومفاتيح)
 */
// تقسيم المستندات إلى صفحات قبل الطباعة: Safari يتجاهل break-inside داخل الجداول والأعمدة ولا يكرر رأس الجدول، فيقطع
// الرسوم والصفوف بين صفحتين. هنا يُقاس كل جزء بعرض الورقة، وما لا تتسع له الصفحة ينتقل كاملًا إلى التالية مع عنوانه.
// يُقسم الجدول بين صفوفه (مع تكرار رأسه)، والعنصر [data-split] بين أبنائه، وما عداهما قطعة واحدة.
// المقاس بوحدات CSS: Safari يحجز هوامشه ويصغّر الصفحة (≈ 163 × 233 مم على A4) فيؤخذ أقل منه.
function paginate(box) {
  const [w, h] = isWebKitPrint() ? [162, 224] : [186, 266], limit = h * 96 / 25.4;
  box.classList.add('omr-measure'); box.style.width = w + 'mm';
  for (const page of [...box.children]) {
    const src = page.querySelector('.omr-doc > *');
    if (!src || src.getBoundingClientRect().height <= limit) continue;
    for (const t of src.querySelectorAll(':scope > table')) {
      // أعمدة ثابتة العرض في كل الصفحات
      const cells = [...(t.tHead?.rows[0]?.cells || [])], ws = cells.map(c => c.getBoundingClientRect().width), all = ws.reduce((a, b) => a + b, 0);
      if (all) { cells.forEach((c, i) => { c.style.width = (100 * ws[i]) / all + '%'; }); t.style.tableLayout = 'fixed'; }
    }
    // الترويسة [data-repeat] تتكرر مختصرة في الصفحات التالية
    const rep = src.querySelector(':scope > [data-repeat]'); let base = 0;
    let root, last = page;
    const open = () => {
      const p = page.cloneNode(false), d = page.firstElementChild.cloneNode(false);
      root = src.cloneNode(false); d.append(root); p.append(d); last.after(p);
      if (rep && last !== page) { const m = rep.cloneNode(true); m.classList.add('mini'); root.append(m); base = 1; }
      last = p;
    };
    const over = () => root.getBoundingClientRect().height > limit;
    // ينقل العناوين الملاصقة في آخر الصفحة إلى الصفحة الجديدة، فلا يبقى عنوان دون محتواه
    const turn = () => {
      const carry = [];
      while (root.children.length > base + 1 && /^H[2-4]$/.test(root.lastElementChild.tagName)) { carry.unshift(root.lastElementChild); root.lastElementChild.remove(); }
      open(); root.append(...carry);
    };
    open();
    for (const el of [...src.children]) {
      const table = el.tagName === 'TABLE' && el.tBodies.length === 1, parts = table ? [...el.tBodies[0].rows] : 'split' in el.dataset ? [...el.children] : null;
      if (!parts) {
        root.append(el);
        if (over() && root.children.length > base + 1) { el.remove(); turn(); root.append(el); }
        continue;
      }
      let shell, into;
      const shellIn = () => {
        shell = el.cloneNode(false); into = shell;
        if (table) { if (el.tHead) shell.append(el.tHead.cloneNode(true)); into = el.tBodies[0].cloneNode(false); shell.append(into); }
        root.append(shell);
      };
      shellIn();
      for (const x of parts) {
        into.append(x);
        if (!over()) continue;
        const alone = into.children.length === 1;
        if (alone && root.children.length === base + 1) continue; // أطول من صفحة كاملة: لا مفر من تركه
        x.remove(); if (alone) shell.remove();
        turn(); shellIn(); into.append(x);
      }
    }
    page.remove();
  }
  box.classList.remove('omr-measure'); box.style.width = '';
}

export async function printPages(items, { mode = 'doc', title = '' } = {}) {
  document.querySelector('.omr-print')?.remove();
  document.getElementById('omr-page-rule')?.remove();
  let pages;
  if (mode === 'quad') {
    pages = [];
    for (let i = 0; i < items.length; i += 4) {
      const four = items.slice(i, i + 4);
      pages.push(`<div class="omr-a4 omr-quad">${four.map(x => `<div class="omr-cell">${x}</div>`).join('')}${'<div class="omr-cell"></div>'.repeat(4 - four.length)}</div>`);
    }
  } else if (mode === 'half') {
    // نصف الصفحة: ورقة A4 نفسها (القالب v2) مصغّرة إلى A5 ومُدارة ربع دورة لتملأ نصف الصفحة (210 × 148.5 مم).
    // نسبة الأبعاد والعلامات الأربع كما في A4، فيقرؤها المحرك كورقة A4 دون أي تغيير (يقيس من العلامات مهما كان الحجم).
    // هامش 8 مم (بمقياس القالب، ≈ 5 مم على الورق) حول الورقة ليسهل القص دون الاقتراب من العلامات
    const P = 8, turn = x => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-P} ${-P} ${297 + 2 * P} ${210 + 2 * P}" preserveAspectRatio="xMidYMid meet"><g transform="translate(297 0) rotate(90)">${
      x.replace(/width="([\d.]+)mm" height="([\d.]+)mm"/, 'width="$1" height="$2"')}</g></svg>`;
    pages = [];
    for (let i = 0; i < items.length; i += 2) {
      const two = items.slice(i, i + 2);
      pages.push(`<div class="omr-a4 omr-half">${two.map(x => `<div class="omr-cell">${turn(x)}</div>`).join('')}${two.length < 2 ? '<div class="omr-cell"></div>' : ''}</div>`);
    }
  } else if (mode === 'sheet') pages = items.map(x => `<div class="omr-a4">${x}</div>`);
  else pages = items.map(x => `<div class="omr-doc">${x}</div>`);
  const box = Object.assign(document.createElement('div'), { className: 'omr-print' + (isWebKitPrint() ? ' omr-fit' : '') });
  box.innerHTML = pages.map(p => `<div class="omr-page">${p}</div>`).join('');
  // قاعدة الصفحة عامة (لا صفحة مسماة) لأن Safari لا يدعم الصفحات المسماة؛ تُضاف أثناء الطباعة فقط فلا تمس طباعة بقية المنصة
  const rule = Object.assign(document.createElement('style'), { id: 'omr-page-rule', textContent: `@page { size: A4 portrait; margin: ${mode === 'doc' ? '12mm' : '0'}; }` });
  document.head.append(rule);
  document.body.append(box);
  document.body.classList.add('omr-printing');
  if (mode === 'doc') {
    // الصيغ الرياضية تُرسم قبل فتح نافذة الطباعة (وإن تعذر تحميلها طُبع نصها)، ثم إطاران ليكتمل ضبط اتجاه الأرقام
    const wait = ms => new Promise(r => setTimeout(r, ms));
    await Promise.race([renderMath(box).catch(() => {}), wait(4000)]);
    await Promise.race([new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))), wait(200)]);
  }
  if (document.fonts?.ready) await document.fonts.ready.catch(() => {});
  await Promise.race([Promise.all([...box.querySelectorAll('img')].map(i => i.decode?.().catch(() => {}))), new Promise(r => setTimeout(r, 3000))]);
  if (mode === 'doc') paginate(box);
  // اسم ملف PDF المقترح
  const old = document.title;
  if (title) document.title = title;
  const done = () => { if (title) document.title = old; document.body.classList.remove('omr-printing'); box.remove(); rule.remove(); window.removeEventListener('afterprint', done); };
  window.addEventListener('afterprint', done);
  window.print();
}
