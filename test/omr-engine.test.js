// اختبار محرك OMR على صور مُولَّدة من هندسة القالب نفسه، مع منظور ودوران وقلب وإضاءة متدرجة وضوضاء وتظليل بدرجات مختلفة.
// القاعدة الأهم: لا يُقرأ أي سؤال إجابةً خاطئة واضحة؛ ما ليس واضحًا يُعلَّم ملتبسًا أو مزدوجًا.
// هذه صور اصطناعية: لا تغني عن تجربة أوراق مطبوعة حقيقية بكاميرات حقيقية (ذلك في خطة التجربة الميدانية).
import test from 'node:test';
import assert from 'node:assert/strict';
import { readSheet, homography, project, BLANK, DOUBLE, AMBIGUOUS, rectify } from '../public/omr-engine.js';
import { A4_V1, A4_V2, HALF, HALF_V5, QUARTER, QUARTER_U, encodeStrip, decodeStrip, validCode, usernameOf, parseQr, qrText } from '../public/omr-template.js';

// ---------- مولّد صورة ورقة ----------
// marks: Map(موضع السؤال → [[رقم الدائرة من 1, شدة الرمادي], ...])
// L: قالب الورقة (الافتراضي A4 الإصدار 2، القالب المطبوع حاليًا)
function sheetShapes({ examId, sheetId, nItems, nOpts = 4, marks = new Map(), model = 1, modelLevel = 40, code = null, L = A4_V2 }) {
  const S = [], ms = L.markerSize, ST = L.strip;
  for (const [cx, cy] of L.markers) S.push({ rect: [cx - ms / 2, cy - ms / 2, cx + ms / 2, cy + ms / 2], v: 15 });
  encodeStrip({ version: L.version, examId, sheetId }).forEach((b, i) => { if (b) { const [x, y] = L.stripCell(i); S.push({ rect: [x - ST.cellW / 2, y - ST.cellH / 2, x + ST.cellW / 2, y + ST.cellH / 2], v: 15 }); } });
  const circle = (cx, cy, r, level) => { S.push({ ring: [cx, cy, r], v: 80 }); if (level != null) S.push({ disk: [cx, cy, r * 0.92], v: level }); };
  for (let i = 1; i <= nItems; i++) {
    const g = L.itemGeom(i, nItems), m = new Map(marks.get(i) || []);
    g.bubbles.slice(0, nOpts).forEach(([x, y], j) => {
      // حرف البديل الرمادي داخل الدائرة (قوالب lettersInside): خط عمودي وقوس تقريبيان بلون #9a9a9a
      if (L.lettersInside) { const r = L.bubbleR; S.push({ rect: [x - 0.12 * r, y - 0.4 * r, x + 0.12 * r, y + 0.35 * r], v: 154 }, { rect: [x - 0.35 * r, y + 0.2 * r, x + 0.35 * r, y + 0.36 * r], v: 154 }); }
      circle(x, y, L.bubbleR, m.get(j + 1));
    });
    // تظليل في موضع غير مطبوع
    for (const [k, lv] of m) if (k > nOpts) S.push({ disk: [g.bubbles[k - 1][0], g.bubbles[k - 1][1], L.bubbleR * 0.9], v: lv });
    S.push({ rect: [g.numX - 2, g.y - 1.2, g.numX, g.y + 1.2], v: 60 }); // رقم السؤال (تقريب)
  }
  [1, 2, 3, 4].forEach(k => circle(...L.modelBubble(k), L.model.r, k === model ? modelLevel : null));
  if (!sheetId && L.id) for (let c = 0; c < L.id.digits; c++) for (let d = 0; d < 10; d++) circle(...L.idBubble(c, d), L.id.r, code && Number(code[c]) === d ? 50 : null);
  // نص في الترويسة: خطوط رفيعة لا يجب أن تُحسب علامات
  const k0 = L.page.w / 210;
  for (let k = 0; k < (k0 < 1 ? 3 : 6); k++) S.push({ rect: [120 * k0 * 0.75 + 30 * k0, 14 * (k0 < 1 ? 1 : 2) + k * 5 * k0, 190 * k0, 14 * (k0 < 1 ? 1 : 2) + 1.2 * k0 + k * 5 * k0], v: 30 });
  S.L = L;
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
function shoot(S, { w = 900, h = 1250, corners, light = () => 1, noise = 6, seed = 1, L = S.L || A4_V2 }) {
  const H = homography(corners, L.markers); // صورة ← مم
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
      if (x < 0 || y < 0 || x > L.page.w || y > L.page.h) { acc += 90; continue; }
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
  const bits = encodeStrip({ version: 2, examId: 1234, sheetId: 98765 });
  assert.equal(bits.length, A4_V2.strip.n);
  assert.deepEqual(decodeStrip(bits), { version: 2, examId: 1234, sheetId: 98765 });
  assert.throws(() => encodeStrip({ examId: 1 }), 'الإصدار إلزامي');
  const bad = bits.slice(); bad[20] ^= 1;
  assert.equal(decodeStrip(bad), null, 'بت واحد خاطئ يرفضه CRC');
  assert.ok(validCode('12345'));
  assert.ok(!validCode('01234') && !validCode('123456') && !validCode('1234'));
  assert.equal(usernameOf('12345'), 'st12345');
  assert.deepEqual(parseQr(qrText(5, 9, 'Ab12')), { examId: 5, sheetId: 9, token: 'Ab12' });
  assert.equal(parseQr('https://x.com'), null);
  // المواضع داخل الورقة ولا تتداخل الدوائر
  for (const n of [5, 20, 30, 64, 100]) for (let i = 1; i <= n; i++) for (const [x, y] of A4_V2.itemGeom(i, n).bubbles) assert.ok(x - A4_V2.bubbleR > 12 && x + A4_V2.bubbleR < 198 && y < 275, `A4 ${n}/${i}`);
  // الأرباع: الأسئلة داخل الورقة وفوق الشريط، ولا تتداخل مع شبكة الرقم أو النموذج
  const clear = (L, n) => {
    const top = Math.min(...L.strip.rows) - L.strip.cellH / 2 - 1;
    for (let i = 1; i <= n; i++) for (const [x, y] of L.itemGeom(i, n).bubbles.slice(0, 5)) {
      assert.ok(x - L.bubbleR > 2 && x + L.bubbleR < L.page.w - 2 && y + L.bubbleR < top, `${L.name} ${n}/${i}`);
      if (L.id) assert.ok(y + L.bubbleR < L.id.boxY, `${L.name} ${n}/${i} فوق شبكة الرقم`);
      if (!L.id) assert.ok(y - L.bubbleR > L.model.y + L.model.r, `${L.name} ${n}/${i} تحت النموذج`);
    }
  };
  for (const n of [1, 10, 13, 26]) clear(QUARTER, n);
  for (const n of [1, 10, 20]) clear(QUARTER_U, n);
  assert.ok(QUARTER_U.idBubble(4, 9)[1] + QUARTER_U.id.r < Math.min(...QUARTER_U.strip.rows) - 2, 'شبكة الرقم فوق الشريط');
  // 20 سؤالًا: عمودان × 10 في كل قالب حالي
  for (const L of [A4_V2, QUARTER, QUARTER_U]) assert.deepEqual([L.rowsFor(20), L.columnsFor(20)], [10, 2], L.name);
  assert.equal(A4_V1.rowsFor(20), 25, 'الإصدار 1 القديم: عمود من 25');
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

test('الإصدار 2: 20 سؤالًا في عمودين × 10', () => {
  const ans = Array.from({ length: 20 }, (_, i) => ((i * 3) % 4) + 1);
  const S = sheetShapes({ examId: 21, sheetId: 8, nItems: 20, marks: keyMarks(ans), model: 2 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 4, persp: 0.05 }) }), { items: 20 });
  assert.ok(r.ok, r.error);
  assert.equal(r.layout, 2);
  assert.deepEqual(r.answers, ans);
});

test('أوراق الإصدار 1 القديمة تبقى مقروءة بترتيبها (25 صفًا)', () => {
  const ans = Array.from({ length: 30 }, (_, i) => (i % 4) + 1);
  const S = sheetShapes({ examId: 22, sheetId: 9, nItems: 30, marks: keyMarks(ans), model: 1, L: A4_V1 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: -3 }) }), { items: 30 });
  assert.ok(r.ok, r.error);
  assert.equal(r.layout, 1);
  assert.deepEqual(r.answers, ans);
});

test('ربع صفحة شخصي: 26 سؤالًا بمنظور ودوران', () => {
  const ans = Array.from({ length: 26 }, (_, i) => ((i * 5) % 4) + 1);
  const S = sheetShapes({ examId: 31, sheetId: 4021, nItems: 26, marks: keyMarks(ans), model: 3, L: QUARTER });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 6, persp: 0.06 }), light: (x, y) => 0.75 + 0.25 * x }), { items: 26 });
  assert.ok(r.ok, r.error);
  assert.equal(r.layout, 3);
  assert.equal(r.strip.sheetId, 4021);
  assert.deepEqual(r.answers, ans);
  assert.equal(r.model, 3);
});

test('ربع صفحة شخصي مقلوب', () => {
  const ans = [2, 4, 1, 3, 2, 0, 1];
  const S = sheetShapes({ examId: 31, sheetId: 7, nItems: 7, marks: keyMarks(ans, PEN), model: 1, L: QUARTER });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 3, flip: true }) }), { items: 7 });
  assert.ok(r.ok, r.error);
  assert.deepEqual(r.answers, ans);
});

test('ربع صفحة موحد: اسم المستخدم والنموذج و20 سؤالًا', () => {
  const ans = Array.from({ length: 20 }, (_, i) => (i === 6 ? 0 : ((i * 7) % 4) + 1));
  const S = sheetShapes({ examId: 32, sheetId: 0, nItems: 20, marks: keyMarks(ans), model: 4, code: '70319', L: QUARTER_U });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: -5, persp: 0.05 }) }), { items: 20 });
  assert.ok(r.ok, r.error);
  assert.equal(r.layout, 4);
  assert.equal(r.id.code, '70319');
  assert.equal(r.model, 4);
  assert.deepEqual(r.answers, ans);
});

test('اختبار أكبر من سعة الربع يُرفض ولا يُخمَّن', () => {
  const S = sheetShapes({ examId: 33, sheetId: 0, nItems: 20, marks: keyMarks([1, 2, 3]), code: '12345', L: QUARTER_U });
  const r = readSheet(shoot(S, { corners: cornersFor({}) }), { items: 30 });
  assert.equal(r.ok, false);
  assert.equal(r.error, 'template');
});

test('رصاص خفيف جدًا في الورقة كلها يُقرأ (معايرة لكل ورقة)', () => {
  const ans = Array.from({ length: 20 }, (_, i) => (i % 6 === 5 ? 0 : ((i * 3) % 4) + 1));
  const S = sheetShapes({ examId: 41, sheetId: 6, nItems: 20, marks: keyMarks(ans, 200), model: 2, modelLevel: 200 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 4, persp: 0.05 }), light: (x, y) => 0.75 + 0.2 * x }), { items: 20 });
  assert.ok(r.ok, r.error);
  assert.deepEqual(r.answers, ans);
  assert.equal(r.model, 2);
});

test('تظليل رصاص خفيف بين إجابات بالقلم لا يُترك فارغًا بصمت', () => {
  const marks = keyMarks(Array.from({ length: 20 }, (_, i) => (i % 4) + 1), PEN);
  marks.set(5, [[2, 200]]); // خفيف جدًا مقارنةً بالقلم
  const S = sheetShapes({ examId: 42, sheetId: 7, nItems: 20, marks, model: 1 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: -3 }) }), { items: 20 });
  assert.ok(r.ok, r.error);
  assert.ok([2, AMBIGUOUS].includes(r.answers[4]), `السؤال 5: ${r.answers[4]}`);
});

test('رباعي مربعات داكنة في الخلفية أكبر من الورقة لا يمنع القراءة', () => {
  const ans = Array.from({ length: 10 }, (_, i) => (i % 4) + 1);
  const S = sheetShapes({ examId: 43, sheetId: 8, nItems: 10, marks: keyMarks(ans), model: 1 });
  const img = shoot(S, { w: 1000, h: 1400, corners: cornersFor({ w: 1000, h: 1400, scale: 0.6, rot: 5 }) });
  // أربعة مربعات داكنة على الطاولة حول الورقة (رزمة أوراق أو أغراض)
  for (const [cx, cy] of [[60, 60], [940, 70], [930, 1330], [70, 1320]]) for (let y = cy - 22; y < cy + 22; y++) for (let x = cx - 22; x < cx + 22; x++) img.gray[y * 1000 + x] = 20;
  const r = readSheet(img, { items: 10, candidates: [{ version: 2, examId: 43, sheetId: 8 }, { version: 2, examId: 43, sheetId: 0 }] });
  assert.ok(r.ok, r.error);
  assert.deepEqual(r.answers, ans);
});

test('مطابقة الشريط بالرموز المتوقعة: ورقة اختبار آخر لا تُقبل', () => {
  const S = sheetShapes({ examId: 44, sheetId: 9, nItems: 5, marks: keyMarks([1, 2, 3, 4, 1]) });
  const r = readSheet(shoot(S, { corners: cornersFor({}) }), { items: s => (s.examId === 45 ? 5 : null), candidates: [{ version: 2, examId: 45, sheetId: 9 }, { version: 2, examId: 45, sheetId: 0 }] });
  assert.equal(r.ok, false);
});

test('نصف صفحة (الإصدار 6): دوائر كبيرة بحروف داخلها، 51 سؤالًا في 3 أعمدة بمنظور ودوران', () => {
  // كل الدوائر داخل الورقة وبعيدة عن الشريط والعلامات وعن بعضها
  for (const n of [1, 15, 16, 20, 51]) for (let i = 1; i <= n; i++) for (const [x, y] of HALF.itemGeom(i, n).bubbles) {
    assert.ok(x - HALF.bubbleR > 8 && x + HALF.bubbleR < 196 && y + HALF.bubbleR < 274 && y - HALF.bubbleR > HALF.model.y + HALF.model.r, `${n}/${i}`);
  }
  assert.ok(HALF.grid.rowH - 2 * HALF.bubbleR >= 1.8 && HALF.grid.dx - 2 * HALF.bubbleR >= 3, 'مسافة بين الدوائر');
  assert.ok(HALF.idBubble(4, 9)[1] + HALF.id.r < HALF.grid.y0 - HALF.bubbleR - 3, 'شبكة الرقم فوق الأسئلة');
  assert.equal(HALF.itemGeom(6, 20).y - HALF.itemGeom(5, 20).y, HALF.grid.rowH + HALF.grid.blockGap, 'فراغ بعد كل 5 أسئلة');
  assert.deepEqual([HALF.rowsFor(15), HALF.columnsFor(15)], [15, 1]);
  assert.deepEqual([HALF.rowsFor(20), HALF.columnsFor(20)], [10, 2]);
  assert.deepEqual([HALF.rowsFor(51), HALF.columnsFor(51)], [17, 3]);
  const ans = Array.from({ length: 51 }, (_, i) => (i * 7) % 9 === 0 ? 0 : ((i * 3) % 4) + 1);
  const S = sheetShapes({ examId: 41, sheetId: 512, nItems: 51, marks: keyMarks(ans), model: 2, L: HALF });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: -5, persp: 0.05 }) }), { items: 51 });
  assert.ok(r.ok, r.error);
  assert.equal(r.layout, 6);
  assert.equal(r.model, 2);
  assert.deepEqual(r.answers, ans);
});

test('نصف صفحة: رصاص خفيف بين حروف رمادية لا يضيع، والفارغ يبقى فارغًا', () => {
  const ans = Array.from({ length: 30 }, (_, i) => (i % 6 === 5 ? 0 : (i % 4) + 1));
  const S = sheetShapes({ examId: 44, sheetId: 9, nItems: 30, marks: keyMarks(ans, LIGHT), model: 1, L: HALF });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 2 }), noise: 8 }), { items: 30 });
  assert.ok(r.ok, r.error);
  assert.deepEqual(r.answers.map((a, i) => (a === ans[i] || a === AMBIGUOUS ? ans[i] : a)), ans, 'لا قراءة خاطئة');
  assert.ok(r.answers.filter((a, i) => a === ans[i]).length >= 27, r.answers.join());
});

test('أوراق نصف الصفحة من الإصدار 5 تبقى مقروءة', () => {
  const ans = Array.from({ length: 20 }, (_, i) => ((i * 3) % 4) + 1);
  const S = sheetShapes({ examId: 43, sheetId: 77, nItems: 20, marks: keyMarks(ans), model: 1, L: HALF_V5 });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 4 }) }), { items: 20 });
  assert.ok(r.ok, r.error);
  assert.equal(r.layout, 5);
  assert.deepEqual(r.answers, ans);
});

test('نصف صفحة موحدة (الإصدار 6): اسم المستخدم والنموذج، والورقة مقلوبة', () => {
  const ans = Array.from({ length: 20 }, (_, i) => ((i * 5) % 4) + 1);
  const S = sheetShapes({ examId: 42, sheetId: 0, nItems: 20, marks: keyMarks(ans, PEN), model: 1, code: '58204', L: HALF });
  const r = readSheet(shoot(S, { corners: cornersFor({ rot: 3, flip: true }) }), { items: 20 });
  assert.ok(r.ok, r.error);
  assert.equal(r.layout, 6);
  assert.equal(r.id.code, '58204');
  assert.deepEqual(r.answers, ans);
});
