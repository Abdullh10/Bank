// أيقونات «إتقان»: رمز خطي بأسلوب القائمة الجانبية داخل بلاطة ملونة فاتحة (نفس أيقونات الوصول السريع).
// تُبنى رموزها مرة واحدة داخل «sprite» مخفي، وتُستعمل بـ <use> حتى تبقى الصفحة خفيفة.
// الألوان كلها من متغيرات CSS (أصناف ic-*) فتتبدل تلقائيًا في الوضع الليلي، ولا توجد أنماط مضمّنة (CSP).

const NS = 'http://www.w3.org/2000/svg';

// رمز كل فصل حسب رقمه في المقرر (كيمياء 2-1)
export const CHAPTER_ICONS = { 1: 'atom', 2: 'periodic', 3: 'crystal', 4: 'molecule', 5: 'calc', 6: 'drop', 7: 'bubbles' };

// لون البلاطة الافتراضي لكل رمز
const TONE = { notes: 'gold', team: 'teal', trophy: 'gold', coin: 'gold', mail: 'teal', check: 'green', cross: 'rose', spark: 'teal', practice: 'teal', history: 'gold', pie: 'teal', shield: 'green', essay: 'gold', mcq: 'teal' };
// أسماء أيقونات تستعمل رمزًا خطيًا باسم آخر
const LINE_OF = { reports: 'chart', progress: 'trend', students: 'users', team: 'users', objectives: 'target', lessons: 'book' };

let sprite = null;
const made = new Set();

function ensureSprite() {
  if (sprite && sprite.isConnected) return sprite;
  sprite = document.createElementNS(NS, 'svg');
  sprite.setAttribute('class', 'ic-sprite');
  sprite.setAttribute('aria-hidden', 'true');
  sprite.setAttribute('width', '0');
  sprite.setAttribute('height', '0');
  sprite.innerHTML = '';
  document.body.prepend(sprite);
  made.clear();
  return sprite;
}

function addSymbol(name, tone) {
  const id = `ic-${name}-${tone}`;
  if (made.has(id)) return id;
  const s = ensureSprite();
  // الرمز الخطي نفسه في القائمة الجانبية (24×24) مكبّرًا قليلًا في وسط بلاطة ملونة فاتحة (48×48)
  const glyph = LINES[LINE_OF[name] || name] || LINES.spark;
  const sym = document.createElementNS(NS, 'symbol');
  sym.setAttribute('id', id);
  sym.setAttribute('viewBox', '0 0 48 48');
  sym.innerHTML = `<rect x="3" y="3" width="42" height="42" rx="12" class="icf-bg"/>
    <g fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" transform="translate(10.8 10.8) scale(1.1)">${glyph}</g>`;
  s.append(sym);
  made.add(id);
  return id;
}

/** أيقونة في بلاطة: icon('home', 24) أو icon('trophy', 64, 'gold') */
export function icon(name, size = 24, tone = TONE[name] || 'navy', cls = '') {
  const id = addSymbol(name, tone);
  return `<svg class="ic ic-${tone}${cls ? ' ' + cls : ''}" width="${size}" height="${size}" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><use href="#${id}"/></svg>`;
}

// أيقونات خطية صغيرة بلون النص (للأزرار والحقول)
const LINES = {
  // رموز المواد (تُرسم بيضاء داخل بلاطة بلون المادة؛ القائمة نفسها في admin_save_subject بقاعدة البيانات)
  flask: '<path d="M9 3h6M10 3v6.2L4.6 18.4A1.7 1.7 0 0 0 6.1 21h11.8a1.7 1.7 0 0 0 1.5-2.6L14 9.2V3"/><path d="M7.2 15h9.6"/>',
  atom: '<ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(-60 12 12)"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
  leaf: '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19l8-8"/>',
  sigma: '<path d="M17 5H7l6 7-6 7h10"/>',
  globe: '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.6 5.2 3.6 8.5s-1.2 6.1-3.6 8.5c-2.4-2.4-3.6-5.2-3.6-8.5S9.6 5.9 12 3.5z"/>',
  book: '<path d="M12 6.5c-2.4-1.8-5.2-2.2-8-1.8v13c2.8-.4 5.6 0 8 1.8 2.4-1.8 5.2-2.2 8-1.8v-13c-2.8-.4-5.6 0-8 1.8z"/><path d="M12 6.5v13"/>',
  dna: '<path d="M7 3c0 6 10 6 10 12s-10 3-10 6M17 3c0 6-10 6-10 12s10 3 10 6"/><path d="M8.5 7h7M8.5 17h7"/>',
  calc: '<rect x="5.5" y="3" width="13" height="18" rx="2.4"/><path d="M8.5 6.5h7v3h-7zM9 13h.01M12 13h.01M15 13h.01M9 17h.01M12 17h.01M15 17h.01"/>',
  swap: '<path d="M7 4 4 7l3 3M4 7h12M17 20l3-3-3-3M20 17H8"/>',
  chev: '<path d="m7 10 5 5 5-5"/>',
  trash: '<path d="M4 7h16M10 11v6M14 11v6"/><path d="M6 7l1 13h10l1-13M9 7V4h6v3"/>',
  user: '<circle cx="12" cy="8.5" r="3.8"/><path d="M4.8 20c.6-3.9 3.6-6.4 7.2-6.4s6.6 2.5 7.2 6.4"/>',
  lock: '<rect x="5" y="10.5" width="14" height="10" rx="2.4"/><path d="M8.3 10.5V8a3.7 3.7 0 0 1 7.4 0v2.5"/>',
  key: '<circle cx="7.5" cy="15.5" r="4"/><path d="M10.4 12.6 19.5 3.5M16 7l2.5 2.5M13.8 9.2l2 2"/>',
  eye: '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
  eyeOff: '<path d="M3 3l18 18"/><path d="M10.6 5.6A9.6 9.6 0 0 1 12 5.5c6 0 9.5 6.5 9.5 6.5a17 17 0 0 1-3 3.8M6.6 6.7C4 8.4 2.5 12 2.5 12S6 18.5 12 18.5c1.6 0 3-.4 4.2-1"/><path d="M9.9 9.9a3 3 0 0 0 4.2 4.2"/>',
  logout: '<path d="M14 4.5h3.5a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H14"/><path d="M10 8 6 12l4 4M6 12h9.5"/>',
  print: '<path d="M7 9V4h10v5"/><rect x="4" y="9" width="16" height="7.5" rx="2"/><path d="M7 14h10v6H7z"/>',
  chart: '<path d="M4 20h16"/><path d="M7.5 16.5v-4M12 16.5V7M16.5 16.5v-6.5"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  search: '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.6-4.6"/>',
  clock: '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>',
  check: '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
  cross: '<path d="m6.5 6.5 11 11M17.5 6.5l-11 11"/>',
  close: '<path d="m7 7 10 10M17 7 7 17"/>',
  next: '<path d="m14.5 6-6 6 6 6"/>',
  prev: '<path d="m9.5 6 6 6-6 6"/>',
  flag: '<path d="M6 21V4M6 5h11l-2.2 3.6L17 12H6"/>',
  download: '<path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/>',
  // رموز القائمة الجانبية والوصول السريع (خطية رمادية بأسلوب واحد)
  panel: '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M15 4.5v15"/><path d="m8.5 9.5 2.5 2.5-2.5 2.5"/>',
  home: '<path d="M4 11 12 4.5l8 6.5"/><path d="M6 9.5V19.5h12V9.5"/><path d="M10 19.5V15h4v4.5"/>',
  layers: '<path d="M12 4 3.5 8.5 12 13l8.5-4.5z"/><path d="m3.5 12.5 8.5 4.5 8.5-4.5"/><path d="m3.5 16.5 8.5 4.5 8.5-4.5"/>',
  bank: '<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M9.6 9.4a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.4"/><path d="M12 16.6h.01"/>',
  exam: '<rect x="5" y="4.5" width="14" height="16" rx="2.5"/><path d="M9 4.5V3h6v1.5"/><path d="m9 13 2.2 2.2L15.5 11"/>',
  sound: '<path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path d="M15.5 9a4.2 4.2 0 0 1 0 6M18 6.5a7.8 7.8 0 0 1 0 11"/>',
  mute: '<path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path d="m16 9.5 5 5M21 9.5l-5 5"/>',
  scan: '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
  target: '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1" fill="currentColor"/>',
  trophy: '<path d="M7.5 4h9v5a4.5 4.5 0 0 1-9 0z"/><path d="M7.5 5.5H4.5v1a3 3 0 0 0 3 3M16.5 5.5h3v1a3 3 0 0 1-3 3"/><path d="M12 13.5v3.5M8.5 20h7M9.5 17h5"/>',
  trend: '<path d="m4 17 5.5-5.5 4 3.5L20 8"/><path d="M15 8h5v5"/>',
  mail: '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="m4.5 7.5 7.5 5.5 7.5-5.5"/>',
  coin: '<circle cx="12" cy="12" r="8.5"/><path d="M14.6 9.4c-.5-.9-1.5-1.4-2.6-1.4-1.5 0-2.7.8-2.7 2s1.1 1.6 2.7 2 2.7.8 2.7 2-1.2 2-2.7 2c-1.2 0-2.2-.6-2.7-1.5M12 6.5v11"/>',
  notes: '<path d="M5.5 4.5h13a2 2 0 0 1 2 2v8.5a2 2 0 0 1-2 2H11L7 20.5V17H5.5a2 2 0 0 1-2-2V6.5a2 2 0 0 1 2-2z"/><path d="M8 9h8M8 12.5h5"/>',
  screen: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
  expand: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
  users: '<circle cx="9.5" cy="8.5" r="3.5"/><path d="M3 19.5c.4-3.6 3-6 6.5-6s6.1 2.4 6.5 6"/><path d="M15.5 5.3a3.3 3.3 0 0 1 0 6.4M18 13.8c1.7.8 2.8 2.6 3 5.2"/>',
  practice: '<path d="M9 3.5h6M10 3.5v6L4.8 18.3A1.6 1.6 0 0 0 6.2 20.5h11.6a1.6 1.6 0 0 0 1.4-2.2L14 9.5v-6"/><path d="M7.4 15h9.2"/>',
  // رموز المحتوى والفصول والمؤشرات (تُستعمل داخل البلاطات)
  chapters: '<rect x="3.5" y="4.5" width="4.5" height="15" rx="1.2"/><rect x="9.5" y="4.5" width="4.5" height="15" rx="1.2"/><path d="m15.4 5.9 3.4-.9 3.3 13.1-3.4.9z"/><path d="M3.5 8.5H8M9.5 8.5H14"/>',
  mcq: '<circle cx="6" cy="7" r="1.8"/><circle cx="6" cy="12" r="1.8" fill="currentColor"/><circle cx="6" cy="17" r="1.8"/><path d="M10.5 7h9M10.5 12h9M10.5 17h9"/>',
  essay: '<path d="M4 6.5h9M4 11h6M4 15.5h4"/><path d="m17.3 5.2 2.5 2.5-7.6 7.6-3.4.9.9-3.4z"/>',
  empty: '<path d="M3.5 13.5 6.5 5h11l3 8.5V18a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 18z"/><path d="M3.5 13.5h5l1.2 2.5h4.6l1.2-2.5h5"/>',
  shield: '<path d="M12 3.5 19 6.3v5.4c0 4.3-2.9 7.4-7 8.8-4.1-1.4-7-4.5-7-8.8V6.3z"/><path d="m8.8 12 2.2 2.2 4.2-4.4"/>',
  pie: '<path d="M11 4.6a7.9 7.9 0 1 0 8.4 8.4H11z"/><path d="M14 3.5a7 7 0 0 1 6.5 6.5H14z"/>',
  sliders: '<path d="M4 7h16M4 12h16M4 17h16"/><circle cx="8" cy="7" r="2" fill="currentColor"/><circle cx="15.5" cy="12" r="2" fill="currentColor"/><circle cx="10" cy="17" r="2" fill="currentColor"/>',
  medal: '<circle cx="12" cy="14.5" r="5"/><path d="M9 10.2 6.5 3.5h4l1.5 3.8M15 10.2l2.5-6.7h-4"/>',
  spark: '<path d="M11 3.5c.7 4.4 2.1 5.8 6.5 6.5-4.4.7-5.8 2.1-6.5 6.5-.7-4.4-2.1-5.8-6.5-6.5 4.4-.7 5.8-2.1 6.5-6.5z"/><path d="M18 15c.3 1.6.8 2.1 2.5 2.5-1.7.4-2.2.9-2.5 2.5-.3-1.6-.8-2.1-2.5-2.5 1.7-.4 2.2-.9 2.5-2.5z"/>',
  upload: '<path d="M4.5 15v3.5a1.5 1.5 0 0 0 1.5 1.5h12a1.5 1.5 0 0 0 1.5-1.5V15"/><path d="M12 15V4.5M7.5 9 12 4.5 16.5 9"/>',
  periodic: '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
  crystal: '<path d="M12 3.5 19.5 7.7v8.6L12 20.5l-7.5-4.2V7.7z"/><path d="M4.5 7.7 12 12l7.5-4.3M12 12v8.5"/>',
  molecule: '<circle cx="12" cy="6" r="2.5"/><circle cx="6" cy="17" r="2.5"/><circle cx="18" cy="17" r="2.5"/><path d="m10.8 8.2-3.6 6.6M13.2 8.2l3.6 6.6M8.5 17h7"/>',
  drop: '<path d="M12 3.5c3.6 4.6 6.2 7.8 6.2 11.2a6.2 6.2 0 0 1-12.4 0c0-3.4 2.6-6.6 6.2-11.2z"/><path d="M9.2 15a2.8 2.8 0 0 0 2.8 2.8"/>',
  bubbles: '<circle cx="9" cy="14.5" r="5"/><circle cx="17" cy="8" r="3.5"/><circle cx="17.5" cy="17.5" r="2"/>',
  history: '<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/><path d="M12 8v4.5l3 2"/>',
};
export function line(name, size = 18, cls = '') {
  return `<svg class="li${cls ? ' ' + cls : ''}" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${LINES[name] || ''}</svg>`;
}

/** يملأ العناصر <i data-icon="home" data-size="22"></i> بالأيقونات (للعناصر الثابتة في index.html) */
export function hydrateIcons(root = document) {
  root.querySelectorAll('i[data-icon]').forEach(el => {
    el.outerHTML = icon(el.dataset.icon, Number(el.dataset.size) || 22, el.dataset.tone || undefined);
  });
  // <i data-line="home"></i>: أيقونة خطية بلون النص (القائمة الجانبية)
  root.querySelectorAll('i[data-line]').forEach(el => { el.outerHTML = line(el.dataset.line, Number(el.dataset.size) || 20); });
}
