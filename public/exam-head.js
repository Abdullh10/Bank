// ترويسة ورقة الاختبار: «الرسمية» (الثابتة) و«الحرة» (أسطر يكتبها المعلم، وشعار يرفعه، وجدول بيانات يختار خاناته).
// مشتركة بين المعاينة والطباعة وWord. إعدادات الحرة في header.free وتُحفظ مع الترويسة (في المتصفح، ومع نسخة الاختبار في التصحيح الآلي)،
// فكل قيمة تُنقّى في normFree قبل استعمالها: الاختيارات من قوائم ثابتة، والشعار صورة PNG/JPEG مضمّنة فقط.

// خانات الجدول: المفتاح، والعنوان، والقيمة (فارغة = يكتبها الطالب أو المصحح)
export const FIELDS = [
  ['name', 'اسم الطالب', () => ''], ['grade', 'الصف', h => h.grade], ['subject', 'المادة', h => h.subject],
  ['date', 'التاريخ', h => h.date], ['duration', 'الزمن', h => h.duration], ['section', 'الشعبة', () => ''],
  ['seat', 'رقم الجلوس', () => ''], ['year', 'العام الدراسي', h => h.year], ['teacher', 'معلم المادة', h => h.teacher],
  ['score', 'الدرجة', (h, total) => (total == null ? '' : `........ من ${total}`)],
];
export const CHOICES_FREE = {
  logo: [['org', 'شعار الجهة الحالي'], ['own', 'شعار أرفعه'], ['none', 'بلا شعار']],
  logoPos: [['center', 'الوسط'], ['right', 'اليمين'], ['left', 'اليسار']],
  logoSize: [['m', 'متوسط'], ['s', 'صغير'], ['l', 'كبير']],
  textSide: [['right', 'الأسطر يمينًا والجدول يسارًا'], ['left', 'الأسطر يسارًا والجدول يمينًا']],
  align: [['start', 'بداية السطر'], ['center', 'توسيط']],
  titleAt: [['text', 'آخر الأسطر'], ['below', 'سطر مستقل في الوسط أسفل الترويسة'], ['none', 'لا يظهر']],
  font: [['naskh', 'نسخ'], ['kufi', 'كوفي']],
  size: [['m', 'متوسط'], ['s', 'صغير'], ['l', 'كبير']],
  color: [['black', 'أسود'], ['navy', 'كحلي']],
  frame: [['none', 'بلا إطار'], ['box', 'إطار حول الترويسة'], ['line', 'خط أسفل الترويسة']],
};
const LOGO_RE = /^data:image\/(png|jpeg);base64,[A-Za-z0-9+/]+={0,2}$/, LOGO_MAX = 400000;
const MAX_LINES = 7, MAX_CUSTOM = 3;
const text = (v, n) => String(v ?? '').slice(0, n);

export function normFree(f, h = {}) {
  f = f && typeof f === 'object' ? f : {};
  const out = {};
  for (const [k, list] of Object.entries(CHOICES_FREE)) out[k] = list.some(([v]) => v === f[k]) ? f[k] : list[0][0];
  out.lines = typeof f.lines === 'string' ? text(f.lines, 600) : [h.org, h.dept, h.school].filter(Boolean).join('\n');
  out.fields = Array.isArray(f.fields) ? FIELDS.map(([k]) => k).filter(k => f.fields.includes(k)) : ['name', 'grade', 'subject', 'date', 'duration'];
  out.custom = Array.from({ length: MAX_CUSTOM }, (_, i) => ({ label: text(f.custom?.[i]?.label, 40), value: text(f.custom?.[i]?.value, 80) }));
  out.marks = !!f.marks;
  const d = f.logoData;
  out.logoData = d && typeof d.src === 'string' && d.src.length <= LOGO_MAX && LOGO_RE.test(d.src) && d.w > 0 && d.h > 0
    ? { src: d.src, w: Math.round(Number(d.w)), h: Math.round(Number(d.h)) } : null;
  return out;
}

// ما يُرسم فعلًا، بترتيبه من اليمين إلى اليسار؛ تستعمله الورقة وWord معًا فلا يختلفان
export function freePlan(h, total = null) {
  const f = normFree(h.free, h);
  const lines = f.lines.split('\n').map(s => s.trim()).filter(Boolean).slice(0, MAX_LINES);
  const title = text(h.title, 160);
  if (title && f.titleAt === 'text') lines.push(title);
  const cells = [...FIELDS.filter(([k]) => f.fields.includes(k)).map(([k, label, val]) => ({ k, label, value: text(val(h, total), 160) })),
    ...f.custom.filter(c => c.label.trim()).map(c => ({ k: 'custom', label: c.label.trim(), value: c.value.trim() }))];
  // اسم الطالب في صف كامل، وما بعده خانتان في كل صف، والأخيرة المفردة تأخذ الصف كله
  const rows = [];
  for (const c of cells) {
    const last = rows[rows.length - 1];
    if (c.k !== 'name' && last && last.length === 1 && last[0].k !== 'name') last.push(c); else rows.push([c]);
  }
  const logo = f.logo === 'org' ? 'org' : f.logo === 'own' && f.logoData ? 'own' : null;
  const sides = [lines.length ? 'text' : null, rows.length ? 'table' : null];
  if (f.textSide === 'left') sides.reverse();
  const order = f.logoPos === 'right' ? ['logo', ...sides] : f.logoPos === 'left' ? [...sides, 'logo'] : [sides[0], 'logo', sides[1]];
  // جانب فارغ والشعار في الوسط: يبقى مكانه فراغًا حتى يبقى الشعار في وسط الورقة
  const blocks = order.map(b => (b === 'logo' && !logo ? null : b === null && logo && f.logoPos === 'center' ? 'gap' : b)).filter(Boolean);
  return { f, lines, rows, logo, blocks, below: f.titleAt === 'below' ? title : '' };
}

export const ORG_LOGO = 'assets/org-logo.png';
export function freeHead(h, esc, total = null) {
  const { f, lines, rows, logo, blocks, below } = freePlan(h, total);
  const part = {
    text: () => `<div class="pf-text">${lines.map(l => `<div>${esc(l)}</div>`).join('')}</div>`,
    logo: () => `<div class="pf-logo"><img src="${logo === 'own' ? f.logoData.src : ORG_LOGO}" alt="الشعار"></div>`,
    gap: () => '<div class="pf-gap"></div>',
    table: () => `<table class="pf-table">${rows.map(r => `<tr>${r.map(c => `<th>${esc(c.label)}</th><td${r.length === 1 ? ' colspan="3"' : ''}>${esc(c.value)}</td>`).join('')}</tr>`).join('')}</table>`,
  };
  const cls = `pf-${f.frame} pf-f-${f.font} pf-s-${f.size} pf-l-${f.logoSize} pf-c-${f.color} pf-a-${f.align}`;
  return `<header class="paper-free ${cls}"><div class="pf-row">${blocks.map(b => part[b]()).join('')}</div>${below ? `<div class="pf-title">${esc(below)}</div>` : ''}</header>`;
}

export function officialHead(h, esc) {
  return `
    <header class="paper-head">
      <div class="ph-right">
        <div>${esc(h.country)}</div><div>${esc(h.org)}</div><div>${esc(h.dept)}</div><div class="ph-school">${esc(h.school)}</div>
      </div>
      <div class="ph-logo"><img src="${ORG_LOGO}" alt="شعار ${esc(h.org)}"></div>
      <div class="ph-left">
        <div class="ph-title">${esc(h.title)}</div>
        <div>العام الدراسي ${esc(h.year)}</div>
        <div>المادة: <b>${esc(h.subject)}</b></div>
        <div>الزمن: ${esc(h.duration)}</div>
      </div>
    </header>
    <table class="paper-info">
      <tr><th>اسم الطالب</th><td colspan="3"></td><th>رقم الجلوس</th><td class="w-num"></td></tr>
      <tr><th>الصف</th><td>${esc(h.grade)}</td><th>الشعبة</th><td class="w-num"></td><th>التاريخ</th><td>${esc(h.date)}</td></tr>
    </table>`;
}

// الشعار المرفوع: يُصغَّر ويُعاد ترميزه في المتصفح (لا يُرفع إلى أي خادم)، فيبقى صغيرًا مع الترويسة المحفوظة
export async function readLogo(file) {
  if (!/^image\//.test(file?.type || '')) throw new Error('اختر ملف صورة (PNG أو JPEG أو SVG)');
  if (file.size > 10 * 1024 * 1024) throw new Error('حجم الصورة أكبر من 10 ميغابايت');
  const url = URL.createObjectURL(file);
  try {
    const img = new Image();
    await new Promise((res, rej) => { img.onload = res; img.onerror = () => rej(new Error('تعذر فتح الصورة؛ جرّب صيغة PNG أو JPEG')); img.src = url; });
    const w0 = img.naturalWidth || 480, h0 = img.naturalHeight || 480;
    const draw = (max, type) => {
      // SVG بلا أبعاد أو صغيره يُرسم كبيرًا ليبقى واضحًا في الطباعة؛ وصورة النقاط لا تُكبَّر
      const k = file.type === 'image/svg+xml' ? max / Math.max(w0, h0) : Math.min(1, max / Math.max(w0, h0));
      const c = document.createElement('canvas');
      c.width = Math.max(1, Math.round(w0 * k)); c.height = Math.max(1, Math.round(h0 * k));
      const g = c.getContext('2d');
      if (type === 'image/jpeg') { g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); }
      g.drawImage(img, 0, 0, c.width, c.height);
      return { src: c.toDataURL(type, 0.88), w: c.width, h: c.height };
    };
    for (const [max, type] of [[600, 'image/png'], [400, 'image/png'], [600, 'image/jpeg'], [400, 'image/jpeg']]) {
      const r = draw(max, type);
      if (r.src.length <= LOGO_MAX && LOGO_RE.test(r.src)) return r;
    }
    throw new Error('تعذر تصغير الصورة؛ جرّب صورة أبسط');
  } finally { URL.revokeObjectURL(url); }
}
// بيانات الشعار المضمّن لملف Word
export const logoBytes = src => Uint8Array.from(atob(src.split(',')[1]), c => c.charCodeAt(0));
