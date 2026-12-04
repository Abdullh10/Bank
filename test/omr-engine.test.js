// اختبار محرك OMR على صور مُولَّدة من هندسة القالب نفسه، مع منظور ودوران وقلب وإضاءة متدرجة وضوضاء وتظليل بدرجات مختلفة.
// القاعدة الأهم: لا يُقرأ أي سؤال إجابةً خاطئة واضحة؛ ما ليس واضحًا يُعلَّم ملتبسًا أو مزدوجًا.
// هذه صور اصطناعية: لا تغني عن تجربة أوراق مطبوعة حقيقية بكاميرات حقيقية (ذلك في خطة التجربة الميدانية).
import test from 'node:test';
import assert from 'node:assert/strict';
import { readSheet, homography, project, BLANK, DOUBLE, AMBIGUOUS, rectify } from '../public/omr-engine.js';
import { MARKERS, MARKER_SIZE, encodeStrip, decodeStrip, stripCell, STRIP, itemGeom, BUBBLE_R, ID, idBubble, modelBubble, MODEL, validCode, usernameOf, parseQr, qrText } from '../public/omr-template.js';

// ---------- مولّد صورة ورقة ----------
// marks: Map(موضع السؤال → [[رقم الدائرة من 1, شدة الرمادي], ...])
function sheetShapes({ examId, sheetId, nItems, nOpts = 4, marks = new Map(), model = 1, modelLevel = 40, code = null }) {
  const S = [];
  for (const [cx, cy] of MARKERS) S.push({ rect: [cx - MARKER_SIZE / 2, cy - MARKER_SIZE / 2, cx + MARKER_SIZE / 2, cy + MARKER_SIZE / 2], v: 15 });
  encodeStrip({ examId, sheetId }).forEach((b, i) => { if (b) { const [x, y] = stripCell(i); S.push({ rect: [x - STRIP.cellW / 2, y - STRIP.cellH / 2, x + STRIP.cellW / 2, y + STRIP.cellH / 2], v: 15 }); } });
  const circle = (cx, cy, r, level) => { S.push({ ring: [cx, cy, r], v: 80 }); if (level != null) S.push({ disk: [cx, cy, r * 0.92], v: level }); };
  for (let i = 1; i <= nItems; i++) {
    const g = itemGeom(i), m = new Map(marks.get(i) || []);
    g.bubbles.slice(0, nOpts).forEach(([x, y], j) => circle(x, y, BUBBLE_R, m.get(j + 1)));
    // تظليل في موضع غير مطبوع
    for (const [k, lv] of m) if (k > nOpts) S.push({ disk: [g.bubbles[k - 1][0], g.bubbles[k - 1][1], BUBBLE_R * 0.9], v: lv });
    S.push({ rect: [g.numX - 2, g.y - 1.2, g.numX, g.y + 1.2], v: 60 }); // رقم السؤال (تقريب)
  }
  [1, 2, 3, 4].forEach(k => circle(...modelBubble(k), MODEL.r, k === model ? modelLevel : null));
  if (!sheetId) for (let c = 0; c < ID.digits; c++) for (let d = 0; d < 10; d++) circle(...idBubble(c, d), ID.r, code && Number(code[c]) === d ? 50 : null);
  // نص في الترويسة: خطوط رفيعة لا يجب أن تُحسب علامات
  for (let k = 0; k < 6; k++) S.push({ rect: [120, 30 + k * 7, 190, 31.2 + k * 7], v: 30 });
  return S;
}
function paperAt(S, x, y) {
  let v = 245;
  for (const s of S) {
    if (s.rect) { const [a, b, c, d] = s.rect; if (x >= a && x <= c && y >= b && y <= d) v = Math.min(v, s.v); }
    else if (s.disk) { const [cx, cy, r] = s.disk; if ((x - cx) ** 2 + (y - cy) ** 2 <= r * r) v = Math.min(v, s.v); }
    else if (s.ring) { const [cx, cy, r] = s.ring; const dd = Math.hypot(x - cx, y - cy); if (Math.abs(dd - r) <= 0.15) v = Math.min(v, s.v); }
  }
  return v;
}
// تصوير: corners = مواضع العلامات الأربع في الصورة (بكسل)؛ light(x,y) عامل إضاءة؛ noise شدة الضوضاء
function shoot(S, { w = 900, h = 1250, corners, light = () => 1, noise = 6, seed = 1 }) {
  const H = homography(corners, MARKERS); // صورة ← مم
  // تقسيم الأشكال إلى خلايا 5 مم لتسريع التوليد
  const grid = new Map(), key = (i, j) => i * 1000 + j;
  for (const s of S) {
    const bb = s.rect || (s.disk ? [s.disk[0] - s.disk[2], s.disk[1] - s.disk[2], s.disk[0] + s.disk[2], s.disk[1] + s.disk[2]] : [s.ring[0] - s.ring[2] - 0.2, s.ring[1] - s.ring[2] - 0.2, s.ring[0] + s.ring[2] + 0.2, s.ring[1] + s.ring[2] + 0.2]);
    for (let i = Math.floor(bb[0] / 5); i <= Math.floor(bb[2] / 5); i++) for (let j = Math.floor(bb[1] / 5); j <= Math.floor(bb[3] / 5); j++) {
      if (!grid.has(key(i, j))) grid.set(key(i, j), []); grid.get(key(i, j)).push(s);
    }
  }
  let r = seed >>> 0; const rand = () => ((r = (r * 1664525 + 1013904223) >>> 0) / 4294967296);
  const gray = new Uint8Array(w * h);
  for (let py = 0; py < h; py++) for (let px = 0; px < w; px++) {
    let acc = 0;
    for (const [ox, oy] of [[0.25, 0.25], [0.75, 0.25], [0.25, 0.75], [0.75, 0.75]]) {
      const [x, y] = project(H, px + ox, py + oy);
      // خارج الورقة: خلفية طاولة داكنة متوسطة
      if (x < 0 || y < 0 || x > 210 || y > 297) { acc += 90; continue; }
      acc += paperAt(grid.get(key(Math.floor(x / 5), Math.floor(y / 5))) || [], x, y);
    }
    gray[py * w + px] = Math.max(0, Math.min(255, (acc / 4) * light(px / w, py / h) + (rand() - 0.5) * 2 * noise));
  }
  return { gray, width: w, height: h };
}
// مواضع العلامات في الصورة: ورقة تملأ معظم الإطار مع دوران ومنظور
function cornersFor({ w = 900, h = 1250, rot = 0, persp = 0, scale = 0.78, flip = false }) {
  const cx = w / 2, cy = h / 2, sx = (182 / 269) * h * scale / 2, sy = h * scale / 2;
  let pts = [[-sx, -sy], [sx, -sy], [sx, sy], [-sx, sy]];
  pts = pts.map(([x, y], i) => [x * (1 + (i < 2 ? -persp : persp)), y]); // أعلى الورقة أبعد (أضيق)
  const a = (rot * Math.PI) / 180;
  pts = pts.map(([x, y]) => [cx + x * Math.cos(a) - y * Math.sin(a), cy + x * Math.sin(a) + y * Math.cos(a)]);
  return flip ? [pts[2], pts[3], pts[0], pts[1]] : pts; // مقلوبة: العلامة العليا اليسرى في أسفل يمين الصورة
}
const PEN = 40, PENCIL = 110, LIGHT = 175, ERASED = 212;
const keyMarks = (answers, level = PENCIL) => new Map(answers.map((a, i) => [i + 1, a ? [[a, level]] : []]));

test('القالب: شريط الرمز ورقم التحقق ورمز QR', () => {
  const bits = encodeStrip({ examId: 1234, sheetId: 98765 });
  assert.equal(bits.length, STRIP.n);
  assert.deepEqual(decodeStrip(bits), { version: 1, examId: 1234, sheetId: 98765 });
  const bad = bits.slice(); bad[20] ^= 1;
  assert.equal(decodeStrip(bad), null, 'بت واحد خاطئ يرفضه CRC');
  assert.ok(validCode('12345'));
  assert.ok(!validCode('01234') && !validCode('123456') && !validCode('1234'));
  assert.equal(usernameOf('12345'), 'st12345');
  assert.deepEqual(parseQr(qrText(5, 9, 'Ab12')), { examId: 5, sheetId: 9, token: 'Ab12' });
  assert.equal(parseQr('https://x.com'), null);
  // المواضع داخل الورقة ولا تتداخل الدوائر
  for (let i = 1; i <= 100; i++) for (const [x, y] of itemGeom(i).bubbles) assert.ok(x - BUBBLE_R > 12 && x + BUBBLE_R < 198 && y < 275, `item ${i}`);
});

test('ورقة شخصية مائلة بمنظور: القراءة مطابقة', () => {
  const ans = Array.from({ length: 30 }, (_, i) => (i * 7) % 4 + 1);
  const S = sheetShapes({ examId: 5, sheetId: 77, nItems: 30, marks: keyMarks(ans), model: 2 });
  const img = shoot(S, { corners: cornersFor({ rot: 7, persp: 0.08 }), light: (x, y) => 0.8 + 0.2 * x * y });
  const r = readSheet(img, { items: s => (s.examId === 5 ? 30 : null) });
  assert.ok(r.ok, r.error);
  assert.deepEqual(r.strip.examId, 5); assert.equal(r.strip.sheetId, 77);
  assert.deepEqual(r.answers, ans);
  assert.equal(r.model, 2);
  assert.deepEqual(r.reasons, []);
  const crop = rectify(img, r.H);
  assert.ok(crop.width > 500 && crop.height > 400);
});

test('ورقة مقلوبة رأسًا على عقب تُقرأ صحيحة', () => {
  const ans = Array.from({ length: 12 }, (_, i) => (i % 3) + 1);
  const S = sheetShapes({ examId: 9, sheetId: 3, nItems: 12, nOpts: 3, marks: keyMarks(ans, PEN), model: 1 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: -4, flip: true }) }), { items: 12 });
  assert.ok(r.ok, r.error);
  assert.deepEqual(r.answers, ans);
});

test('ورقة موحدة: رقم الطالب ورمز النموذج', () => {
  const full = '48217';
  const ans = [1, 2, 3, 4, 0, 2, 1, 3, 4, 1];
  const S = sheetShapes({ examId: 12, sheetId: 0, nItems: 10, marks: keyMarks(ans), model: 3, code: full });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 3, persp: 0.05 }) }), { items: 10 });
  assert.ok(r.ok, r.error);
  assert.equal(r.strip.sheetId, 0);
  assert.equal(r.id.code, full);
  assert.equal(r.model, 3);
  assert.deepEqual(r.answers, ans, 'الفارغ يُقرأ صفرًا');
});

test('رقم طالب ناقص أو مزدوج لا يُخمَّن', () => {
  const S = sheetShapes({ examId: 12, sheetId: 0, nItems: 5, marks: keyMarks([1, 1, 1, 1, 1]), model: 1, code: null });
  const r = readSheet(shoot(S, { corners: cornersFor({}) }), { items: 5 });
  assert.ok(r.ok);
  assert.equal(r.id.code, null);
  assert.ok(r.reasons.includes('id_unreadable'));
});

test('الحالات الصعبة: مزدوج، ممسوح، خفيف، خارج البدائل — لا قراءة خاطئة واضحة', () => {
  const marks = new Map([
    [1, [[2, PENCIL]]],                 // واضح
    [2, [[1, PENCIL], [3, PENCIL]]],    // مزدوج
    [3, [[2, PENCIL], [4, ERASED]]],    // إجابة مع بقايا مسح
    [4, [[3, ERASED]]],                 // مسح فقط
    [5, []],                            // فارغ
    [6, [[4, PEN]]],                    // قلم
    [7, [[5, PENCIL]]],                 // تظليل في موضع غير مطبوع (سؤال بأربعة بدائل)
    [8, [[1, LIGHT]]],                  // تظليل خفيف وحيد
  ]);
  for (let i = 9; i <= 20; i++) marks.set(i, [[(i % 4) + 1, PENCIL]]);
  const S = sheetShapes({ examId: 7, sheetId: 1, nItems: 20, marks, model: 1 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 5, persp: 0.06 }), noise: 8 }), { items: 20 });
  assert.ok(r.ok, r.error);
  const a = r.answers;
  assert.equal(a[0], 2);
  assert.equal(a[1], DOUBLE);
  assert.ok([2, AMBIGUOUS].includes(a[2]), `بقايا المسح: ${a[2]}`);
  assert.ok([BLANK, AMBIGUOUS].includes(a[3]), `المسح وحده: ${a[3]}`);
  assert.equal(a[4], BLANK);
  assert.equal(a[5], 4);
  assert.equal(a[6], 5, 'يُبلَّغ الموضع 5 فترفضه قاعدة البيانات (خارج البدائل)');
  assert.ok([1, AMBIGUOUS].includes(a[7]), `الخفيف: ${a[7]}`);
  for (let i = 9; i <= 20; i++) assert.equal(a[i - 1], (i % 4) + 1);
  // القاعدة: كل إجابة مقروءة بموضع محدد هي فعلًا ما ظلله الطالب
  a.forEach((v, i) => { if (v >= 1) assert.ok((marks.get(i + 1) || []).some(([k]) => k === v), `item ${i + 1} read ${v}`); });
});

test('إضاءة ضعيفة متدرجة وظل جانبي', () => {
  const ans = Array.from({ length: 25 }, (_, i) => ((i * 3) % 4) + 1);
  const S = sheetShapes({ examId: 3, sheetId: 44, nItems: 25, marks: keyMarks(ans), model: 4 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: -9, persp: 0.1 }), light: (x, y) => 0.42 + 0.45 * x + 0.1 * y, noise: 10 }), { items: 25 });
  assert.ok(r.ok, r.error);
  r.answers.forEach((v, i) => assert.ok(v === ans[i] || v === AMBIGUOUS, `item ${i + 1}: ${v} vs ${ans[i]}`));
  assert.equal(r.answers.filter((v, i) => v === ans[i]).length >= 20, true, 'معظم الأسئلة تُقرأ');
});

test('علامة مرجعية مغطاة: لا قراءة إطلاقًا', () => {
  const S = sheetShapes({ examId: 3, sheetId: 1, nItems: 5, marks: keyMarks([1, 2, 3, 4, 1]) }).filter((s, i) => i !== 2);
  const r = readSheet(shoot(S, { corners: cornersFor({}) }), { items: 5 });
  assert.equal(r.ok, false);
});

test('ورقة اختبار غير معروف لا تُقرأ', () => {
  const S = sheetShapes({ examId: 99, sheetId: 1, nItems: 5, marks: keyMarks([1, 2, 3, 4, 1]) });
  const r = readSheet(shoot(S, { corners: cornersFor({}) }), { items: s => (s.examId === 5 ? 5 : null) });
  assert.equal(r.ok, false);
  assert.equal(r.error, 'unknown_exam');
});

test('100 سؤال بأعمدة أربعة', () => {
  const ans = Array.from({ length: 100 }, (_, i) => (i * 11) % 5 === 0 ? 0 : ((i * 5) % 4) + 1);
  const S = sheetShapes({ examId: 2, sheetId: 5, nItems: 100, marks: keyMarks(ans, PEN), model: 1 });
  const r = readSheet(shoot(S, { w: 1100, h: 1500, corners: cornersFor({ w: 1100, h: 1500, rot: 2, persp: 0.04 }) }), { items: 100 });
  assert.ok(r.ok, r.error);
  assert.deepEqual(r.answers, ans);
});
