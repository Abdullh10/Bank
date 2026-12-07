// قوالب ورقة الإجابة: المرجع الوحيد للهندسة (بالمليمتر) يستعمله الطابع (omr-sheets.js) والقارئ (omr-engine.js) معًا،
// فلا تختلف مواضع الدوائر المطبوعة عن المواضع المقروءة.
// رقم إصدار القالب يُكتب في شريط الرمز أسفل كل ورقة، فيعرف القارئ قالب الورقة التي أمامه:
//   1 = ITQ-OMR-A4-v1: ورقة A4، أعمدة ثابتة من 25 سؤالًا (أوراق طُبعت قبل 2026-12-05 وتبقى مقروءة).
//   2 = ITQ-OMR-A4-v2: ورقة A4، عدد الصفوف يتكيف مع عدد الأسئلة (20 سؤالًا = عمودان × 10).
//   3 = ITQ-OMR-Q-v3: ربع صفحة (105 × 148.5 مم) شخصية برمز QR، أربع أوراق في صفحة A4 تُقص على الخطوط، حتى 26 سؤالًا.
//   5 = ITQ-OMR-H-v5: ورقة A4 بالعلامات والشريط نفسيهما لكن بدوائر أكبر ومسافات أوسع، تُطبع مصغّرة في نصف صفحة (طالبان في الصفحة)
//       فتبقى دوائرها بعد التصغير قريبة من حجم دوائر A4 (حتى 54 سؤالًا في 3 أعمدة × 18).
//   6 = ITQ-OMR-H-v6: نصف صفحة بدوائر أكبر (بحجم دوائر A4 على الورق) وحرف البديل داخل كل دائرة، ومجموعات من 5 أسئلة
//       بينها فراغ (على نمط أوراق قياس وZipGrade)، حتى 51 سؤالًا (3 أعمدة × 17). الترويسة والرمز والنموذج كما في الإصدار 5.
//   4 = ITQ-OMR-QU-v4: ربع صفحة موحدة: الأسئلة أعلاها، وشبكة اسم المستخدم أسفلها يمينًا، والنموذج أسفلها يسارًا، حتى 20 سؤالًا.
// أي تغيير في المواضع = إصدار جديد، لا تعديل إصدار طُبعت به أوراق.
// الإحداثيات من الزاوية العليا اليسرى للورقة (x يمينًا، y لأسفل)، والورقة رأسية.

export const LETTERS = ['أ', 'ب', 'ج', 'د', 'هـ'];
export const MAX_OPTIONS = 5;
export const USER_PREFIX = 'st';

// ---------- شريط الرمز: بداية 110 + 48 بت بيانات + CRC-8 + نهاية 011 (62 خلية) ----------
//   البيانات: إصدار القالب (4 بت) + رقم الاختبار (20 بت) + رقم الورقة الشخصية (24 بت؛ 0 = ورقة موحدة)
const STRIP_BITS = 62;
const START = [1, 1, 0], END = [0, 1, 1];
export function crc8(bytes) {
  let c = 0;
  for (const b of bytes) {
    c ^= b;
    for (let k = 0; k < 8; k++) c = c & 0x80 ? ((c << 1) ^ 0x07) & 0xff : (c << 1) & 0xff;
  }
  return c;
}
const toBits = (v, n) => Array.from({ length: n }, (_, i) => (Math.floor(v / 2 ** (n - 1 - i)) & 1));
const fromBits = bits => bits.reduce((a, b) => a * 2 + b, 0);
export function encodeStrip({ version, examId, sheetId = 0 }) {
  if (!(version > 0 && version < 16)) throw new Error('إصدار القالب غير صالح');
  if (!(examId > 0 && examId < 2 ** 20)) throw new Error('رقم الاختبار خارج نطاق القالب');
  if (!(sheetId >= 0 && sheetId < 2 ** 24)) throw new Error('رقم الورقة خارج نطاق القالب');
  const data = [...toBits(version, 4), ...toBits(examId, 20), ...toBits(sheetId, 24)];
  const bytes = Array.from({ length: 6 }, (_, i) => fromBits(data.slice(i * 8, i * 8 + 8)));
  return [...START, ...data, ...toBits(crc8(bytes), 8), ...END];
}
export function decodeStrip(bits) {
  if (bits.length !== STRIP_BITS) return null;
  if (START.some((b, i) => bits[i] !== b) || END.some((b, i) => bits[STRIP_BITS - 3 + i] !== b)) return null;
  const data = bits.slice(3, 51), crc = fromBits(bits.slice(51, 59));
  const bytes = Array.from({ length: 6 }, (_, i) => fromBits(data.slice(i * 8, i * 8 + 8)));
  if (crc8(bytes) !== crc) return null;
  return { version: fromBits(data.slice(0, 4)), examId: fromBits(data.slice(4, 24)), sheetId: fromBits(data.slice(24, 48)) };
}

// ---------- هندسة مشتركة لكل قالب ----------
// grid: موضع شبكة الإجابات؛ rowsFor(n): عدد الصفوف في العمود لاختبار من n سؤالًا
function makeLayout(L) {
  const { grid, rowsFor } = L;
  L.columnsFor = n => Math.ceil(n / rowsFor(n));
  L.itemGeom = (i, n) => { // i من 1
    const rows = rowsFor(n), col = Math.floor((i - 1) / rows), row = (i - 1) % rows;
    // block/blockGap: فراغ إضافي بعد كل block صفوف (مجموعات من 5 أسئلة كأوراق قياس) يسهّل تتبع الصف على الطالب
    const right = grid.right - col * grid.colW, y = grid.y0 + row * grid.rowH + (grid.block ? Math.floor(row / grid.block) * grid.blockGap : 0);
    return { col, row, y, right, numX: right - grid.numDx, bubbles: Array.from({ length: MAX_OPTIONS }, (_, j) => [right - grid.firstDx - j * grid.dx, y]) };
  };
  L.modelBubble = k => [L.model.right - (k - 1) * L.model.dx, L.model.y]; // k من 1
  L.idBubble = L.id ? (c, d) => [L.id.x0 + c * L.id.dx, L.id.y0 + d * L.id.dy] : null;
  L.stripCell = i => L.strip.cell(i);
  return L;
}

// A4: العلامات والشريط مشتركة بين الإصدارين 1 و2 (فقط ترتيب الأسئلة يختلف)
const A4_BASE = {
  group: 'a4',
  page: { w: 210, h: 297 },
  markerSize: 8,
  markers: [[14, 14], [196, 14], [196, 283], [14, 283]],
  strip: (() => {
    const s = { y: 283, pitch: 2.4, cellW: 1.8, cellH: 4, n: STRIP_BITS };
    s.x0 = (210 - s.pitch * (s.n - 1)) / 2;
    s.cell = i => [s.x0 + i * s.pitch, s.y];
    return s;
  })(),
  grid: { right: 196, colW: 45.5, y0: 111, rowH: 6.6, firstDx: 11, dx: 6.4, numDx: 3.5, headY: 104 },
  bubbleR: 2.3,
  model: { y: 96, right: 150, dx: 8, r: 2.3 },
  qr: { x: 20, y: 26, size: 30 },
  // رقم الطالب (الورقة الموحدة) = أرقام اسم المستخدم بعد st: خانة «st» ثابتة ثم 5 أعمدة × الأرقام 0–9
  id: { digits: 5, x0: 30, dx: 6, y0: 41, dy: 5.2, r: 2.0, boxY: 33 },
  maxItems: 100,
  crop: [4, 4, 206, 293],
};
export const A4_V1 = makeLayout({ ...A4_BASE, version: 1, name: 'ITQ-OMR-A4-v1', rowsFor: () => 25 });
// 10 أسئلة أو أقل: عمود واحد؛ وإلا صفوف لا تقل عن 10 ويُوزَّع الباقي على 4 أعمدة كحد أقصى (100 سؤال = 4 × 25)
export const A4_V2 = makeLayout({ ...A4_BASE, version: 2, name: 'ITQ-OMR-A4-v2', rowsFor: n => (n <= 10 ? Math.max(1, n) : Math.min(25, Math.max(10, Math.ceil(n / 4)))) });

// ربع صفحة A4 (A6 تقريبًا): ورقة شخصية برمز QR، حتى 26 سؤالًا في عمودين.
// الشريط صفّان من 31 خلية (الخلايا 0–30 في الصف الأعلى، 31–61 في الأسفل) ليبقى عرض الخلية كما في A4.
export const QUARTER = makeLayout({
  version: 3, name: 'ITQ-OMR-Q-v3', group: 'quarter',
  page: { w: 105, h: 148.5 },
  markerSize: 6,
  markers: [[7, 7], [98, 7], [98, 141.5], [7, 141.5]],
  strip: (() => {
    const s = { pitch: 2.4, cellW: 1.8, cellH: 2.6, n: STRIP_BITS, rows: [139.7, 143.3], perRow: 31 };
    s.x0 = (105 - s.pitch * (s.perRow - 1)) / 2;
    s.cell = i => [s.x0 + (i % s.perRow) * s.pitch, s.rows[Math.floor(i / s.perRow)]];
    return s;
  })(),
  grid: { right: 97, colW: 44, y0: 59, rowH: 6.2, firstDx: 10, dx: 6.2, numDx: 3.2, headY: 53.5 },
  bubbleR: 2.3,
  model: { y: 46.5, right: 62, dx: 7, r: 2.3 },
  qr: { x: 10, y: 12.5, size: 22 },
  id: null,
  maxItems: 26,
  rowsFor: n => (n <= 13 ? Math.max(1, n) : Math.ceil(n / 2)),
  crop: [2, 2, 103, 146.5],
});

// ربع صفحة موحدة: علامات الربع الشخصي وشريطه نفسهما (المجموعة نفسها عند القراءة)
export const QUARTER_U = makeLayout({
  ...QUARTER, version: 4, name: 'ITQ-OMR-QU-v4',
  grid: { right: 97, colW: 44, y0: 28, rowH: 5.5, firstDx: 9.5, dx: 6, numDx: 3.2, headY: 23 },
  bubbleR: 2.1,
  model: { y: 128, right: 44, dx: 7, r: 2.1 },
  qr: null,
  id: { digits: 5, x0: 68, dx: 6, y0: 90.5, dy: 4.7, r: 1.8, boxY: 84 },
  maxItems: 20,
  rowsFor: n => (n <= 10 ? Math.max(1, n) : Math.ceil(n / 2)),
});

// نصف صفحة: تُطبع الورقة بمقياس ≈ 0.66 (مع هامش قص)، فالدوائر هنا أكبر بنحو مرة ونصف من A4 لتبقى مريحة للتظليل.
// العلامات والشريط كما في A4 (مجموعة القراءة نفسها)، والإصدار في الشريط يحدد مواضع الدوائر.
export const HALF_V5 = makeLayout({
  ...A4_BASE, version: 5, name: 'ITQ-OMR-H-v5',
  grid: { right: 196, colW: 60, y0: 116, rowH: 8.8, firstDx: 14, dx: 9.4, numDx: 5, headY: 107.5 },
  bubbleR: 3.1,
  model: { y: 97, right: 146, dx: 10.5, r: 3.1 },
  qr: { x: 20, y: 24, size: 32 },
  id: { digits: 5, x0: 32, dx: 7.8, y0: 42.5, dy: 5.8, r: 2.5, boxY: 34 },
  maxItems: 54,
  // 12 سؤالًا أو أقل: عمود واحد؛ وإلا 10 صفوف على الأقل وحتى 18، في 3 أعمدة كحد أقصى
  rowsFor: n => (n <= 12 ? Math.max(1, n) : Math.min(18, Math.max(10, Math.ceil(n / 3)))),
});

// القالب الحالي لنصف الصفحة: دوائر نصف قطرها 3.5 (≈ 2.3 مم على الورق، كدوائر A4) والحرف داخلها
export const HALF = makeLayout({
  ...HALF_V5, version: 6, name: 'ITQ-OMR-H-v6',
  grid: { right: 196, colW: 62, y0: 116, rowH: 9, firstDx: 15, dx: 10.6, numDx: 5.5, headY: 107.5, block: 5, blockGap: 2.5 },
  bubbleR: 3.5,
  model: { ...HALF_V5.model, r: 3.5, dx: 11 },
  lettersInside: true,
  maxItems: 51,
  // 15 سؤالًا أو أقل: عمود واحد؛ وإلا 10 صفوف على الأقل وحتى 17، في 3 أعمدة كحد أقصى
  rowsFor: n => (n <= 15 ? Math.max(1, n) : Math.min(17, Math.max(10, Math.ceil(n / 3)))),
});

export const LAYOUTS = { 1: A4_V1, 2: A4_V2, 3: QUARTER, 4: QUARTER_U, 5: HALF_V5, 6: HALF };
// القالب الحالي للطباعة: A4_V2 (والربع QUARTER عند اختياره)
export const TEMPLATE = A4_V2.name;
// مجموعات الهندسة التي يجربها القارئ: علامات وشريط كل مجموعة (الإصدار المقروء يحدد ترتيب الأسئلة)
export const GROUPS = [A4_V1, QUARTER];

// يطابق _omr_code_of في قاعدة البيانات: 5 أرقام أولها ليس صفرًا
export const validCode = c => /^[1-9]\d{4}$/.test(String(c || ''));
export const usernameOf = c => (c ? USER_PREFIX + c : '');

// نص رمز QR: ITQ1.<الاختبار>.<الورقة>.<الرمز السري> (الورقة الموحدة: ITQ1.<الاختبار>.0)
export const qrText = (examId, sheetId = 0, token = '') => `ITQ1.${examId}.${sheetId}${token ? '.' + token : ''}`;
export function parseQr(t) {
  const m = /^ITQ1\.(\d+)\.(\d+)(?:\.([A-Za-z0-9]+))?$/.exec(String(t || '').trim());
  return m ? { examId: Number(m[1]), sheetId: Number(m[2]), token: m[3] || null } : null;
}
