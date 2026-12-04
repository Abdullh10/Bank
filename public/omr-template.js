// قالب ورقة الإجابة ITQ-OMR-A4-v1: المرجع الوحيد للهندسة (بالمليمتر) يستعمله الطابع (omr-sheets.js) والقارئ (omr-engine.js) معًا،
// فلا تختلف مواضع الدوائر المطبوعة عن المواضع المقروءة. أي تغيير في المواضع = إصدار قالب جديد (v2) لا تعديل هذا.
// الإحداثيات من الزاوية العليا اليسرى للورقة (x يمينًا، y لأسفل)، والورقة A4 رأسية.

export const TEMPLATE = 'ITQ-OMR-A4-v1';
export const TEMPLATE_VERSION = 1;
export const PAGE = { w: 210, h: 297 };

// أربع علامات مرجعية سوداء مصمتة (مربع 8 مم): مراكزها بترتيب أعلى يسار، أعلى يمين، أسفل يمين، أسفل يسار
export const MARKER_SIZE = 8;
export const MARKERS = [[14, 14], [196, 14], [196, 283], [14, 283]];

// شريط الرمز (أسفل الورقة بين العلامتين): بداية 110 + 48 بت بيانات + CRC-8 + نهاية 011
//   البيانات: إصدار القالب (4 بت) + رقم الاختبار (20 بت) + رقم الورقة الشخصية (24 بت؛ 0 = ورقة موحدة)
export const STRIP = { y: 283, pitch: 2.4, cellW: 1.8, cellH: 4, n: 62 };
STRIP.x0 = (PAGE.w - STRIP.pitch * (STRIP.n - 1)) / 2; // مركز الخلية الأولى
export const stripCell = i => [STRIP.x0 + i * STRIP.pitch, STRIP.y];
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

export function encodeStrip({ version = TEMPLATE_VERSION, examId, sheetId = 0 }) {
  if (!(examId > 0 && examId < 2 ** 20)) throw new Error('رقم الاختبار خارج نطاق القالب');
  if (!(sheetId >= 0 && sheetId < 2 ** 24)) throw new Error('رقم الورقة خارج نطاق القالب');
  const data = [...toBits(version, 4), ...toBits(examId, 20), ...toBits(sheetId, 24)];
  const bytes = Array.from({ length: 6 }, (_, i) => fromBits(data.slice(i * 8, i * 8 + 8)));
  return [...START, ...data, ...toBits(crc8(bytes), 8), ...END];
}
export function decodeStrip(bits) {
  if (bits.length !== STRIP.n) return null;
  if (START.some((b, i) => bits[i] !== b) || END.some((b, i) => bits[STRIP.n - 3 + i] !== b)) return null;
  const data = bits.slice(3, 51), crc = fromBits(bits.slice(51, 59));
  const bytes = Array.from({ length: 6 }, (_, i) => fromBits(data.slice(i * 8, i * 8 + 8)));
  if (crc8(bytes) !== crc) return null;
  return { version: fromBits(data.slice(0, 4)), examId: fromBits(data.slice(4, 24)), sheetId: fromBits(data.slice(24, 48)) };
}

// منطقة الإجابات: 4 أعمدة × 25 سؤالًا (حتى 100)، العمود الأول يمينًا. في كل صف: رقم السؤال ثم دوائر أ ب ج د هـ من اليمين لليسار.
export const LETTERS = ['أ', 'ب', 'ج', 'د', 'هـ'];
export const MAX_ITEMS = 100;
export const MAX_OPTIONS = 5;
export const BUBBLE_R = 2.3;
export const ANS = { cols: 4, rows: 25, right: 196, colW: 45.5, y0: 111, rowH: 6.6, firstDx: 11, dx: 6.4, numDx: 3.5, headY: 104 };
export function itemGeom(i) { // i من 1
  const col = Math.floor((i - 1) / ANS.rows), row = (i - 1) % ANS.rows;
  const right = ANS.right - col * ANS.colW, y = ANS.y0 + row * ANS.rowH;
  return { col, row, y, right, numX: right - ANS.numDx, bubbles: Array.from({ length: MAX_OPTIONS }, (_, j) => [right - ANS.firstDx - j * ANS.dx, y]) };
}
export const columnsFor = n => Math.ceil(n / ANS.rows);

// رقم الطالب (الورقة الموحدة): 7 أعمدة (الرقم الأول يسارًا كما يُكتب) × الأرقام 0–9
export const ID = { digits: 7, x0: 24, dx: 6, y0: 41, dy: 5.2, r: 2.0, boxY: 33 };
export const idBubble = (c, d) => [ID.x0 + c * ID.dx, ID.y0 + d * ID.dy];

// رمز النموذج: أ ب ج د من اليمين لليسار
export const MODEL = { y: 96, right: 150, dx: 8, r: BUBBLE_R };
export const modelBubble = k => [MODEL.right - (k - 1) * MODEL.dx, MODEL.y]; // k من 1

// موضع رمز QR للورقة الشخصية (مكان شبكة رقم الطالب نفسه)
export const QR = { x: 20, y: 26, size: 30 };

// رقم تحقق لون (Luhn): يطابق _omr_luhn في قاعدة البيانات
export function luhnDigit(s) {
  let sum = 0;
  for (let i = 0; i < s.length; i++) {
    let d = Number(s[s.length - 1 - i]);
    if (i % 2 === 0) { d *= 2; if (d > 9) d -= 9; }
    sum += d;
  }
  return (10 - (sum % 10)) % 10;
}
export const validCode = c => /^[1-9]\d{6}$/.test(c) && luhnDigit(c.slice(0, 6)) === Number(c[6]);

// نص رمز QR: ITQ1.<الاختبار>.<الورقة>.<الرمز السري> (الورقة الموحدة: ITQ1.<الاختبار>.0)
export const qrText = (examId, sheetId = 0, token = '') => `ITQ1.${examId}.${sheetId}${token ? '.' + token : ''}`;
export function parseQr(t) {
  const m = /^ITQ1\.(\d+)\.(\d+)(?:\.([A-Za-z0-9]+))?$/.exec(String(t || '').trim());
  return m ? { examId: Number(m[1]), sheetId: Number(m[2]), token: m[3] || null } : null;
}
