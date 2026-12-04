// رسم أوراق الإجابة (القالب ITQ-OMR-A4-v1) بصيغة SVG بوحدة المليمتر، فتُطبع بأبعادها الحقيقية على A4 بالأبيض والأسود.
// الهندسة كلها من omr-template.js (المرجع نفسه الذي يقرأ به المحرك).
import { MARKERS, MARKER_SIZE, STRIP, stripCell, encodeStrip, itemGeom, columnsFor, ANS, BUBBLE_R, LETTERS, ID, idBubble, USER_PREFIX, usernameOf, MODEL, modelBubble, QR, TEMPLATE, qrText } from './omr-template.js';
import { qrPath } from './omr-qr.js';

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const t = (x, y, s, size = 3.2, extra = '') => `<text x="${x}" y="${y}" font-size="${size}" ${extra}>${esc(s)}</text>`;
const rt = (x, y, s, size = 3.2, extra = '') => t(x, y, s, size, `direction="rtl" text-anchor="start" ${extra}`); // محاذاة يمين عند x
const ct = (x, y, s, size = 3.2, extra = '') => t(x, y, s, size, `direction="rtl" text-anchor="middle" ${extra}`);
// نص طويل: يصغر خطه حتى لا يتجاوز عرضه (بالتقريب) فيدخل منطقة الرمز
const fit = (s, size, maxMm) => Math.max(2.4, Math.min(size, maxMm / Math.max(1, String(s).length * 0.5)));
const circle = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#000" stroke-width="0.3"/>`;

/**
 * ورقة واحدة.
 * exam: {id, title, header:{school, subject, ...}, models:[{index, label, items:[{n}]}]}
 * kind: 'personal' (sheet: {id, token, model}, student: {name, section, code}) أو 'unified'
 */
export function sheetSvg({ exam, kind, sheet = null, student = null, qrcode = null }) {
  const nItems = exam.models[0].items.length;
  const nOpts = i => Math.max(...exam.models.map(m => m.items[i - 1].n)); // البدائل المطبوعة لكل موضع (أكبرها بين النماذج)
  const personal = kind === 'personal';
  const model = personal ? exam.models.find(m => m.index === sheet.model) : null;
  const parts = [];

  // العلامات المرجعية وشريط الرمز
  for (const [x, y] of MARKERS) parts.push(`<rect x="${x - MARKER_SIZE / 2}" y="${y - MARKER_SIZE / 2}" width="${MARKER_SIZE}" height="${MARKER_SIZE}" fill="#000"/>`);
  encodeStrip({ examId: exam.id, sheetId: personal ? sheet.id : 0 }).forEach((b, i) => {
    if (b) { const [x, y] = stripCell(i); parts.push(`<rect x="${(x - STRIP.cellW / 2).toFixed(2)}" y="${y - STRIP.cellH / 2}" width="${STRIP.cellW}" height="${STRIP.cellH}" fill="#000"/>`); }
  });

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
    parts.push(ct(QR.x + QR.size / 2, QR.y + QR.size + 6, `النموذج (${model.label})`, 5.2, 'font-weight="800"'));
    parts.push(ct(QR.x + QR.size / 2, QR.y + QR.size + 11, `ورقة رقم ${sheet.id}`, 2.6, 'fill="#444"'));
  } else {
    parts.push(ct(ID.x0 + ((ID.digits - 2) * ID.dx) / 2, 27, 'اسم المستخدم', 3.4, 'font-weight="700"'));
    // خانة «st» ثابتة مطبوعة (لا تُظلَّل) فوق عمود أرقام 0–9
    parts.push(`<rect x="${ID.x0 - ID.dx - 2.6}" y="${ID.boxY - 3}" width="5.2" height="5.6" fill="#e6e6e6" stroke="#000" stroke-width="0.25"/>`);
    parts.push(`<text x="${ID.x0 - ID.dx}" y="${ID.boxY + 1.1}" font-size="3.4" font-weight="700" text-anchor="middle" direction="ltr">${USER_PREFIX}</text>`);
    for (let c = 0; c < ID.digits; c++) {
      const [x] = idBubble(c, 0);
      parts.push(`<rect x="${x - 2.6}" y="${ID.boxY - 3}" width="5.2" height="5.6" fill="none" stroke="#000" stroke-width="0.25"/>`);
      for (let d = 0; d < 10; d++) parts.push(circle(...idBubble(c, d), ID.r));
    }
    for (let d = 0; d < 10; d++) parts.push(ct(ID.x0 - 5.2, idBubble(0, d)[1] + 1.1, String(d), 2.8));
  }

  // رمز النموذج
  parts.push(rt(190, MODEL.y + 1.2, personal ? `ظلّل نموذجك (${model.label}):` : 'ظلّل رمز النموذج:', 3.2, 'font-weight="700"'));
  exam.models.forEach(m => {
    const [x, yy] = modelBubble(m.index);
    parts.push(circle(x, yy, MODEL.r), ct(x, yy - 3.6, m.label, 2.9));
  });

  // الإجابات
  const cols = columnsFor(nItems);
  for (let c = 0; c < cols; c++) {
    const first = c * ANS.rows + 1, last = Math.min(nItems, first + ANS.rows - 1);
    const maxOpts = Math.max(...Array.from({ length: last - first + 1 }, (_, k) => nOpts(first + k)));
    const g = itemGeom(first);
    for (let j = 0; j < maxOpts; j++) parts.push(ct(g.bubbles[j][0], ANS.headY, LETTERS[j], 3.2, 'font-weight="700"'));
  }
  for (let i = 1; i <= nItems; i++) {
    const g = itemGeom(i);
    parts.push(t(g.numX, g.y + 1.15, String(i), 3.1, `text-anchor="end" font-weight="${i % 5 === 0 ? 800 : 500}"`));
    for (let j = 0; j < nOpts(i); j++) parts.push(circle(...g.bubbles[j], BUBBLE_R));
  }
  parts.push(t(30, 277.5, `${TEMPLATE} · اختبار ${exam.id}${personal ? ' · ورقة ' + sheet.id : ' · موحّدة'}`, 2.4, 'fill="#444"'));
  parts.push(rt(180, 277.5, 'لا تكتب في هذا الشريط', 2.4, 'fill="#444"'));

  return `<svg class="omr-sheet" xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297"
    font-family="'IBM Plex Sans Arabic', 'Noto Naskh Arabic', sans-serif" fill="#000">${parts.join('')}</svg>`;
}

// قائمة أرقام الطلاب للورقة الموحدة (يوزعها المعلم قبل الاختبار)
export function codesListHtml(exam, roster) {
  const rows = roster.map((s, i) => `<tr><td>${i + 1}</td><td>${esc(s.name)}</td><td>${esc(s.section || '')}</td><td class="omr-code" dir="ltr">${esc(usernameOf(s.code) || '— (ورقة شخصية)')}</td></tr>`).join('');
  return `<div class="omr-codes"><h2>${esc(exam.title)} — أسماء المستخدمين للورقة الموحدة</h2>
    <table><thead><tr><th>م</th><th>الطالب</th><th>الشعبة</th><th>اسم المستخدم</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}

// طباعة: صفحات A4 بلا هوامش (الحجم الفعلي)؛ تُحذف بعد الطباعة
export async function printPages(pagesHtml) {
  document.querySelector('.omr-print')?.remove();
  const box = Object.assign(document.createElement('div'), { className: 'omr-print' });
  box.innerHTML = pagesHtml.map(p => `<div class="omr-page">${p}</div>`).join('');
  document.body.append(box);
  document.body.classList.add('omr-printing');
  if (document.fonts?.ready) await document.fonts.ready.catch(() => {});
  const done = () => { document.body.classList.remove('omr-printing'); box.remove(); window.removeEventListener('afterprint', done); };
  window.addEventListener('afterprint', done);
  window.print();
}
