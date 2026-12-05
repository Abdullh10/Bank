// محرك قراءة ورقة الإجابة (OMR) بجافاسكربت خالصة دون مكتبات: يعمل في المتصفح وفي Node (للاختبار).
// المراحل: رمادي ← كشف العلامات الأربع (عتبة تكيفية + مكوّنات متصلة + شكل مصمت) ← تصحيح المنظور (Homography)
//   ← فك شريط الرمز مع التحقق CRC (يحسم الاتجاه وصحة الهندسة معًا) ← قياس تظليل كل دائرة نسبةً إلى بياض الورق حولها
//   ← معايرة العتبات لكل ورقة ← تصنيف كل سؤال: إجابة واحدة / فارغ / مزدوج / ملتبس.
// المبدأ: الشك لا يتحول إلى إجابة. كل ما ليس واضحًا يُعلَّم ملتبسًا فتُحال الورقة للمراجعة البشرية.
import { GROUPS, LAYOUTS, decodeStrip, validCode } from './omr-template.js';

export const BLANK = 0, DOUBLE = -1, AMBIGUOUS = -2;

// ---------- الصورة ----------
// من ImageData (RGBA) إلى رمادي؛ أو صورة رمادية جاهزة {gray, width, height}
export function toGray(img) {
  if (img.gray) return img;
  const { data, width, height } = img, n = width * height, gray = new Uint8Array(n);
  for (let i = 0, j = 0; i < n; i++, j += 4) gray[i] = (data[j] * 77 + data[j + 1] * 150 + data[j + 2] * 29) >> 8;
  return { gray, width, height };
}

function downsample(g, maxDim) {
  const f = Math.max(1, Math.ceil(Math.max(g.width, g.height) / maxDim));
  if (f === 1) return { ...g, f: 1 };
  const w = Math.floor(g.width / f), h = Math.floor(g.height / f), out = new Uint8Array(w * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    let s = 0;
    for (let yy = 0; yy < f; yy++) { const row = (y * f + yy) * g.width + x * f; for (let xx = 0; xx < f; xx++) s += g.gray[row + xx]; }
    out[y * w + x] = s / (f * f);
  }
  return { gray: out, width: w, height: h, f };
}

// قيمة رمادية بالاستيفاء الثنائي (NaN خارج الصورة)
function sampleAt(g, x, y) {
  if (!(x >= 0 && y >= 0 && x < g.width - 1 && y < g.height - 1)) return NaN;
  const x0 = x | 0, y0 = y | 0, fx = x - x0, fy = y - y0, i = y0 * g.width + x0, d = g.gray;
  return (d[i] * (1 - fx) + d[i + 1] * fx) * (1 - fy) + (d[i + g.width] * (1 - fx) + d[i + g.width + 1] * fx) * fy;
}

// ---------- كشف العلامات ----------
function components(s) {
  const { gray, width: w, height: h } = s, n = w * h;
  // عتبة تكيفية: البكسل داكن إن كان أغمق بوضوح من متوسط ما حوله (يتحمّل تدرّج الإضاءة والظلال)
  const ii = new Float64Array((w + 1) * (h + 1));
  for (let y = 0; y < h; y++) { let r = 0; for (let x = 0; x < w; x++) { r += gray[y * w + x]; ii[(y + 1) * (w + 1) + x + 1] = ii[y * (w + 1) + x + 1] + r; } }
  const R = Math.max(8, Math.round(Math.max(w, h) / 36)), dark = new Uint8Array(n);
  for (let y = 0; y < h; y++) {
    const y0 = Math.max(0, y - R), y1 = Math.min(h, y + R + 1);
    for (let x = 0; x < w; x++) {
      const x0 = Math.max(0, x - R), x1 = Math.min(w, x + R + 1);
      const mean = (ii[y1 * (w + 1) + x1] - ii[y0 * (w + 1) + x1] - ii[y1 * (w + 1) + x0] + ii[y0 * (w + 1) + x0]) / ((x1 - x0) * (y1 - y0));
      const v = gray[y * w + x];
      dark[y * w + x] = v < mean * 0.78 && mean - v > 18 ? 1 : 0;
    }
  }
  const label = new Int32Array(n), stack = new Int32Array(n), out = [];
  let id = 0;
  for (let p = 0; p < n; p++) {
    if (!dark[p] || label[p]) continue;
    id++; let sp = 0; stack[sp++] = p; label[p] = id;
    let a = 0, sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0, minx = w, maxx = 0, miny = h, maxy = 0;
    while (sp) {
      const q = stack[--sp], x = q % w, y = (q / w) | 0;
      a++; sx += x; sy += y; sxx += x * x; syy += y * y; sxy += x * y;
      if (x < minx) minx = x; if (x > maxx) maxx = x; if (y < miny) miny = y; if (y > maxy) maxy = y;
      if (x > 0 && dark[q - 1] && !label[q - 1]) { label[q - 1] = id; stack[sp++] = q - 1; }
      if (x < w - 1 && dark[q + 1] && !label[q + 1]) { label[q + 1] = id; stack[sp++] = q + 1; }
      if (y > 0 && dark[q - w] && !label[q - w]) { label[q - w] = id; stack[sp++] = q - w; }
      if (y < h - 1 && dark[q + w] && !label[q + w]) { label[q + w] = id; stack[sp++] = q + w; }
    }
    if (a < 25) continue;
    const cx = sx / a, cy = sy / a, m20 = sxx / a - cx * cx, m02 = syy / a - cy * cy, m11 = sxy / a - cx * cy;
    // مربع مصمت (أو دائرة): (μ20+μ02)/مساحة = 1/6 تقريبًا مهما دار؛ والحلقات والنصوص والخطوط أكبر بكثير
    const compact = (m20 + m02) / a;
    const tr = m20 + m02, det = m20 * m02 - m11 * m11, disc = Math.sqrt(Math.max(0, tr * tr / 4 - det));
    const elong = (tr / 2 + disc) / Math.max(1e-9, tr / 2 - disc);
    if (compact > 0.145 && compact < 0.215 && elong < 3 && maxx - minx >= 4 && maxy - miny >= 4) out.push({ x: cx, y: cy, a });
  }
  return out;
}

const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const polyArea = p => Math.abs(p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0)) / 2;
// نسبة أبعاد مستطيل العلامات ونسبة مساحة العلامة إليه لكل قالب (A4 والربع متقاربان في النسبة)
const SHAPES = GROUPS.map(L => {
  const w = L.markers[1][0] - L.markers[0][0], h = L.markers[3][1] - L.markers[0][1];
  return { aspect: w / h, area: (L.markerSize * L.markerSize) / (w * h) };
});

// أفضل أربعة مرشحين يكوّنون رباعيًا محدبًا بنسبة أبعاد قريبة من مستطيل العلامات، والأكبر مساحةً
export function findMarkers(g) {
  const s = downsample(g, 900);
  const cands = components(s).sort((a, b) => b.a - a.a).slice(0, 14);
  let best = null;
  const k = cands.length;
  for (let a = 0; a < k; a++) for (let b = a + 1; b < k; b++) for (let c = b + 1; c < k; c++) for (let d = c + 1; d < k; d++) {
    const set = [cands[a], cands[b], cands[c], cands[d]];
    const areas = set.map(p => p.a);
    if (Math.max(...areas) / Math.min(...areas) > 3.2) continue;
    const mx = set.reduce((t, p) => t + p.x, 0) / 4, my = set.reduce((t, p) => t + p.y, 0) / 4;
    const pts = set.map(p => [p.x, p.y]).sort((p, q) => Math.atan2(p[1] - my, p[0] - mx) - Math.atan2(q[1] - my, q[0] - mx));
    if (![0, 1, 2, 3].every(i => cross(pts[i], pts[(i + 1) % 4], pts[(i + 2) % 4]) > 0)) continue;
    const s01 = dist(pts[0], pts[1]), s12 = dist(pts[1], pts[2]), s23 = dist(pts[2], pts[3]), s30 = dist(pts[3], pts[0]);
    if (Math.max(s01, s23) / Math.min(s01, s23) > 1.9 || Math.max(s12, s30) / Math.min(s12, s30) > 1.9) continue;
    const ar = (s01 + s23) / (s12 + s30), area = polyArea(pts);
    // نسبة مساحة العلامة إلى المستطيل متوقعة لكل قالب؛ نستبعد الرباعيات الصغيرة من دوائر مظللة متجاورة
    const ratio = (areas.reduce((x, y) => x + y, 0) / 4) / area;
    const ok = SHAPES.some(S => [S.aspect, 1 / S.aspect].some(t => ar / t > 0.65 && ar / t < 1.5) && ratio / S.area <= 3.5 && ratio / S.area >= 0.2);
    if (!ok) continue;
    if (!best || area > best.area) best = { area, pts };
  }
  if (!best) return null;
  // ترتيب ابتداءً من الأقرب لأعلى يسار الصورة، باتجاه عقارب الساعة (الاتجاه الحقيقي يحسمه شريط الرمز)
  const p = best.pts, start = p.reduce((bi, q, i) => (q[0] + q[1] < p[bi][0] + p[bi][1] ? i : bi), 0);
  return [0, 1, 2, 3].map(i => p[(start + i) % 4]).map(([x, y]) => [x * s.f + (s.f - 1) / 2, y * s.f + (s.f - 1) / 2]);
}

// ---------- تصحيح المنظور ----------
export function homography(src, dst) {
  const A = [], bv = [];
  for (let i = 0; i < 4; i++) {
    const [x, y] = src[i], [u, v] = dst[i];
    A.push([x, y, 1, 0, 0, 0, -u * x, -u * y]); bv.push(u);
    A.push([0, 0, 0, x, y, 1, -v * x, -v * y]); bv.push(v);
  }
  for (let c = 0; c < 8; c++) {
    let piv = c;
    for (let r = c + 1; r < 8; r++) if (Math.abs(A[r][c]) > Math.abs(A[piv][c])) piv = r;
    if (Math.abs(A[piv][c]) < 1e-12) return null;
    [A[c], A[piv]] = [A[piv], A[c]]; [bv[c], bv[piv]] = [bv[piv], bv[c]];
    for (let r = 0; r < 8; r++) {
      if (r === c) continue;
      const f = A[r][c] / A[c][c];
      for (let k = c; k < 8; k++) A[r][k] -= f * A[c][k];
      bv[r] -= f * bv[c];
    }
  }
  const h = bv.map((v, i) => v / A[i][i]);
  return [h[0], h[1], h[2], h[3], h[4], h[5], h[6], h[7], 1];
}
export const project = (H, x, y) => { const w = H[6] * x + H[7] * y + H[8]; return [(H[0] * x + H[1] * y + H[2]) / w, (H[3] * x + H[4] * y + H[5]) / w]; };

// ---------- قياس التظليل ----------
const INNER = (() => { const pts = []; for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) if (i * i + j * j <= 5) pts.push([i / 2.5, j / 2.5]); return pts; })();
const RING = Array.from({ length: 12 }, (_, i) => [Math.cos((i * Math.PI) / 6), Math.sin((i * Math.PI) / 6)]);
const median = a => { const s = [...a].sort((x, y) => x - y); return s.length ? (s.length % 2 ? s[s.length >> 1] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : NaN; };
const quantile = (a, q) => { const s = [...a].sort((x, y) => x - y); return s[Math.min(s.length - 1, Math.max(0, Math.round(q * (s.length - 1))))]; };

// تظليل الدائرة: 1 − (متوسط داخلها ÷ بياض الورق حولها). الحافة المطبوعة خارج منطقة القياس.
function bubbleFill(g, H, cx, cy, r) {
  let inner = 0, n = 0;
  for (const [a, b] of INNER) { const [x, y] = project(H, cx + a * r * 0.6, cy + b * r * 0.6); const v = sampleAt(g, x, y); if (Number.isNaN(v)) return null; inner += v; n++; }
  const ring = [];
  for (const [a, b] of RING) { const [x, y] = project(H, cx + a * (r + 0.8), cy + b * (r + 0.8)); const v = sampleAt(g, x, y); if (Number.isNaN(v)) return null; ring.push(v); }
  const white = Math.max(1, quantile(ring, 0.75));
  return { fill: Math.max(0, 1 - inner / n / white), white };
}

// ---------- شريط الرمز ----------
function readStrip(g, H, L) {
  const vals = [], S = L.strip, ax = S.cellW / 3, by = S.cellH * 0.3;
  for (let i = 0; i < S.n; i++) {
    const [cx, cy] = L.stripCell(i);
    let s = 0;
    for (const [a, b] of INNER) { const [x, y] = project(H, cx + a * ax, cy + b * by); const v = sampleAt(g, x, y); if (Number.isNaN(v)) return null; s += v; }
    vals.push(s / INNER.length);
  }
  // العتبة من خلايا البداية والنهاية المعروفة (داكن: 0،1،60،61 — فاتح: 2،59)
  const darkRef = (vals[0] + vals[1] + vals[60] + vals[61]) / 4, lightRef = (vals[2] + vals[59]) / 2;
  if (lightRef - darkRef < 25) return null;
  const t = (darkRef + lightRef) / 2, margin = (lightRef - darkRef) * 0.2;
  if (vals.some(v => Math.abs(v - t) < margin)) return null; // خلية غير حاسمة: لا نخمّن
  const info = decodeStrip(vals.map(v => (v < t ? 1 : 0)));
  return info && { ...info, contrast: (lightRef - darkRef) / lightRef };
}

// ---------- التصنيف ----------
export function thresholds(allFills, itemTops) {
  const base = median(allFills);
  const low = allFills.filter(f => f <= base), mad = median(low.map(f => base - f)) || 0;
  const lo = base + Math.max(0.12, 5 * mad);
  const marks = itemTops.filter(t => t >= lo), strong = marks.length ? median(marks) : 0.5;
  const hi = Math.max(base + 0.18, Math.min(base + 0.35, 0.55 * strong));
  return { base, lo, hi };
}
// fills: تظليل المواضع؛ يعيد الموضع (من 1) أو فارغ/مزدوج/ملتبس، مع هامش الثقة
export function classify(fills, T) {
  const order = fills.map((f, i) => [f, i]).sort((a, b) => b[0] - a[0]);
  const [top, ti] = order[0], second = order[1] ? order[1][0] : 0;
  if (top < T.lo) return { value: BLANK, margin: T.lo - top };
  if (second >= T.hi) return { value: DOUBLE, margin: second - T.hi };
  if (top >= T.hi && second < T.lo && top - second >= 0.12) return { value: ti + 1, margin: Math.min(top - T.hi, T.lo - second) };
  return { value: AMBIGUOUS, margin: 0 };
}

// ---------- القراءة الكاملة ----------
// opts.items: عدد أسئلة الاختبار، أو دالة تأخذ معلومات الشريط {examId, sheetId} وتعيد العدد (أو null لورقة غير معروفة)
export function readSheet(img, opts = {}) {
  const g = toGray(img);
  const corners = findMarkers(g);
  if (!corners) return { ok: false, error: 'no_markers' };
  // كل قالب له مواضع علامات وشريط؛ الشريط المقروء (مع CRC) يحسم القالب والاتجاه معًا
  let H = null, strip = null, L = null;
  for (const G of GROUPS) for (let rot = 0; rot < 4 && !strip; rot++) {
    const dst = [0, 1, 2, 3].map(i => corners[(i + rot) % 4]);
    const h = homography(G.markers, dst);
    if (!h) continue;
    const s = readStrip(g, h, G);
    if (s && LAYOUTS[s.version]?.group === G.group) { H = h; strip = s; L = LAYOUTS[s.version]; }
  }
  if (!strip) return { ok: false, error: 'no_strip', corners };
  const nItems = typeof opts.items === 'function' ? opts.items(strip) : (opts.items ?? 0);
  if (!nItems) return { ok: false, error: 'unknown_exam', strip, corners };
  if (nItems > L.maxItems) return { ok: false, error: 'template', strip, corners };
  const n = nItems;

  const reasons = new Set();
  const items = [];
  for (let i = 1; i <= n; i++) {
    const fills = [], whites = [];
    for (const [x, y] of L.itemGeom(i, n).bubbles) { const m = bubbleFill(g, H, x, y, L.bubbleR); if (!m) return { ok: false, error: 'out_of_frame', strip, corners }; fills.push(m.fill); whites.push(m.white); }
    items.push({ fills, whites });
  }
  const modelM = [1, 2, 3, 4].map(k => bubbleFill(g, H, ...L.modelBubble(k), L.model.r));
  // الربع لا يُطبع إلا شخصيًا (بلا شبكة رقم طالب)؛ ورقة موحدة فيه تبقى بلا هوية فتُحال للمراجعة على الخادم (no_identity)
  const idM = strip.sheetId || !L.id ? null : Array.from({ length: L.id.digits }, (_, c) => Array.from({ length: 10 }, (_, d) => bubbleFill(g, H, ...L.idBubble(c, d), L.id.r)));
  if (modelM.some(m => !m) || (idM && idM.flat().some(m => !m))) return { ok: false, error: 'out_of_frame', strip, corners };

  // بياض الورق العام، والإضاءة غير المتجانسة (انعكاس ضوء أو ظل) على مستوى الدائرة
  const allWhite = items.flatMap(it => it.whites), paper = median(allWhite);
  if (paper < 70) reasons.add('dark');
  const allFills = items.flatMap(it => it.fills).concat(modelM.map(m => m.fill));
  const T = thresholds(allFills, items.map(it => Math.max(...it.fills)));
  const answers = items.map(it => {
    const c = classify(it.fills, T);
    // انعكاس (أبيض من الورق بوضوح) أو ظل شديد حول الدائرة: لا نثق بالقراءة
    if (it.whites.some(w => w > paper * 1.18 || w < paper * 0.55)) { reasons.add('glare'); return { ...c, value: AMBIGUOUS, glare: true }; }
    return c;
  });
  const model = classify(modelM.map(m => m.fill), T);
  let id = null;
  if (idM) {
    const digits = idM.map(col => classify(col.map(m => m.fill), T).value);
    const okDigits = digits.every(d => d >= 1);
    const code = okDigits ? digits.map(d => d - 1).join('') : null;
    id = { digits, code: validCode(code) ? code : null, raw: code };
    if (!id.code) reasons.add('id_unreadable');
  }
  if (!(model.value >= 1)) reasons.add('model_unreadable');
  // منظور حاد جدًا: تُحسب القراءة لكنها تُحال للمراجعة
  const sides = [0, 1, 2, 3].map(i => dist(corners[i], corners[(i + 1) % 4]));
  if (Math.max(sides[0], sides[2]) / Math.min(sides[0], sides[2]) > 1.6 || Math.max(sides[1], sides[3]) / Math.min(sides[1], sides[3]) > 1.6) reasons.add('perspective');
  if (strip.contrast < 0.25) reasons.add('quality');

  return {
    ok: true, strip, layout: L.version, crop: L.crop, corners, H, thresholds: T, paper,
    answers: answers.map(a => a.value),
    margins: answers.map(a => +a.margin.toFixed(3)),
    fills: items.map(it => it.fills.map(f => +f.toFixed(3))),
    model: model.value >= 1 ? model.value : null, modelFills: modelM.map(m => +m.fill.toFixed(3)),
    id, reasons: [...reasons],
  };
}

// صورة مصحَّحة المنظور لمنطقة من الورقة (رمادية) للمراجعة البشرية؛ mm: [x0, y0, x1, y1]
export function rectify(img, H, mm = [10, 100, 200, 275], pxPerMm = 3) {
  const g = toGray(img), [x0, y0, x1, y1] = mm;
  const w = Math.round((x1 - x0) * pxPerMm), h = Math.round((y1 - y0) * pxPerMm), out = new Uint8ClampedArray(w * h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const [x, y] = project(H, x0 + (i + 0.5) / pxPerMm, y0 + (j + 0.5) / pxPerMm);
    const v = sampleAt(g, x, y);
    out[j * w + i] = Number.isNaN(v) ? 255 : v;
  }
  return { gray: out, width: w, height: h };
}

