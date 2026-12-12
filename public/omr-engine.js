// محرك قراءة ورقة الإجابة (OMR) بجافاسكربت خالصة دون مكتبات: يعمل في المتصفح وفي Node (للاختبار).
// المراحل: رمادي ← كشف العلامات الأربع (عتبة تكيفية + مكوّنات متصلة + شكل مصمت) ← تصحيح المنظور (Homography)
//   ← فك شريط الرمز مع التحقق CRC (يحسم الاتجاه وصحة الهندسة معًا) ← قياس تظليل كل دائرة نسبةً إلى بياض الورق حولها
//   ← معايرة العتبات لكل ورقة ← تصنيف كل سؤال: إجابة واحدة / فارغ / مزدوج / ملتبس.
// المبدأ: الشك لا يتحول إلى إجابة. كل ما ليس واضحًا يُعلَّم ملتبسًا فتُحال الورقة للمراجعة البشرية.
import { GROUPS, LAYOUTS, decodeStrip, encodeStrip, validCode } from './omr-template.js';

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

// الرباعيات المحتملة للعلامات الأربع (محدبة، بنسبة أبعاد قريبة من مستطيل العلامات)، الأكبر مساحةً أولًا.
// لا نكتفي بالأكبر: مربعات داكنة في الخلفية (طاولة أو رزمة أوراق تحت الورقة) قد تكوّن رباعيًا أكبر،
// فيجرّب القارئ عدة رباعيات ويحسم الصحيح شريطُ الرمز.
export function findMarkerSets(g, max = 6) {
  const s = downsample(g, 900);
  const cands = components(s).sort((a, b) => b.a - a.a).slice(0, 18);
  const found = [];
  const k = cands.length;
  for (let a = 0; a < k; a++) for (let b = a + 1; b < k; b++) for (let c = b + 1; c < k; c++) for (let d = c + 1; d < k; d++) {
    const set = [cands[a], cands[b], cands[c], cands[d]];
    const areas = set.map(p => p.a);
    if (Math.max(...areas) / Math.min(...areas) > 14) continue;
    const mx = set.reduce((t, p) => t + p.x, 0) / 4, my = set.reduce((t, p) => t + p.y, 0) / 4;
    const ord = set.slice().sort((p, q) => Math.atan2(p.y - my, p.x - mx) - Math.atan2(q.y - my, q.x - mx));
    const pts = ord.map(p => [p.x, p.y]);
    if (![0, 1, 2, 3].every(i => cross(pts[i], pts[(i + 1) % 4], pts[(i + 2) % 4]) > 0)) continue;
    const s01 = dist(pts[0], pts[1]), s12 = dist(pts[1], pts[2]), s23 = dist(pts[2], pts[3]), s30 = dist(pts[3], pts[0]);
    // المنظور (جوال مائل) يكبّر العلامتين القريبتين؛ نقارن مساحة كل علامة بمقياس الورقة عندها (ضلعاها المجاوران)
    const sideAt = [(s30 + s01) / 2, (s01 + s12) / 2, (s12 + s23) / 2, (s23 + s30) / 2];
    const norm = ord.map((p, i) => p.a / (sideAt[i] * sideAt[i]));
    if (Math.max(...norm) / Math.min(...norm) > 2.6) continue;
    if (Math.max(s01, s23) / Math.min(s01, s23) > 1.9 || Math.max(s12, s30) / Math.min(s12, s30) > 1.9) continue;
    const ar = (s01 + s23) / (s12 + s30), area = polyArea(pts);
    // نسبة مساحة العلامة إلى المستطيل متوقعة لكل قالب؛ نستبعد الرباعيات الصغيرة من دوائر مظللة متجاورة
    const ratio = (areas.reduce((x, y) => x + y, 0) / 4) / area;
    const ok = SHAPES.some(S => [S.aspect, 1 / S.aspect].some(t => ar / t > 0.65 && ar / t < 1.5) && ratio / S.area <= 3.5 && ratio / S.area >= 0.2);
    if (!ok) continue;
    found.push({ area, pts, side: Math.sqrt(areas.reduce((x, y) => x + y, 0) / 4), even: Math.max(...norm) / Math.min(...norm) <= 1.6 });
  }
  // الأكبر مساحةً أولًا (العلامات في أطراف الورقة)، ومعها أكبر الرباعيات المتسقة الحجم بعد احتساب المنظور:
  // مربعات داكنة في الخلفية تكوّن مع العلامات رباعيات مختلطة أكبر لكنها غير متسقة، فلا تحجب الرباعي الحقيقي.
  found.sort((a, b) => b.area - a.area);
  const pick = [...new Set([...found.slice(0, max), ...found.filter(f => f.even).slice(0, Math.ceil(max / 2))])].sort((a, b) => b.area - a.area);
  return pick.map(({ pts: p, side }) => {
    // ترتيب ابتداءً من الأقرب لأعلى يسار الصورة، باتجاه عقارب الساعة (الاتجاه الحقيقي يحسمه شريط الرمز)
    const start = p.reduce((bi, q, i) => (q[0] + q[1] < p[bi][0] + p[bi][1] ? i : bi), 0);
    return [0, 1, 2, 3].map(i => p[(start + i) % 4]).map(([x, y]) => refineCorner(g, [x * s.f + (s.f - 1) / 2, y * s.f + (s.f - 1) / 2], side * s.f));
  });
}
export const findMarkers = g => findMarkerSets(g, 1)[0] || null;

// مركز العلامة بدقة أجزاء البكسل على الصورة الكاملة (الكشف يجري على صورة مصغّرة): عتبة Otsu في نافذة حول العلامة
// ثم مركز المكوّن الداكن الذي يحوي الموضع المقدَّر. خطأ مليمتر واحد في العلامة يزيح الدوائر والشريط.
function refineCorner(g, [x0, y0], side) {
  const R = Math.max(4, Math.round(side * 0.85)), xa = Math.max(0, Math.round(x0 - R)), xb = Math.min(g.width - 1, Math.round(x0 + R));
  const ya = Math.max(0, Math.round(y0 - R)), yb = Math.min(g.height - 1, Math.round(y0 + R)), w = xb - xa + 1, h = yb - ya + 1;
  if (w < 5 || h < 5) return [x0, y0];
  const hist = new Float64Array(256);
  for (let y = ya; y <= yb; y++) for (let x = xa; x <= xb; x++) hist[g.gray[y * g.width + x]]++;
  let tot = w * h, sum = 0; for (let i = 0; i < 256; i++) sum += i * hist[i];
  let wb = 0, sb = 0, best = -1, thr = 128;
  for (let t = 0; t < 256; t++) { wb += hist[t]; if (!wb || wb === tot) continue; sb += t * hist[t]; const mb = sb / wb, mf = (sum - sb) / (tot - wb), v = wb * (tot - wb) * (mb - mf) ** 2; if (v > best) { best = v; thr = t; } }
  const dark = (x, y) => g.gray[y * g.width + x] <= thr;
  // أقرب بكسل داكن إلى الموضع المقدَّر
  let sx = -1, sy = -1, bd = Infinity;
  for (let y = ya; y <= yb; y++) for (let x = xa; x <= xb; x++) if (dark(x, y)) { const d = (x - x0) ** 2 + (y - y0) ** 2; if (d < bd) { bd = d; sx = x; sy = y; } }
  if (sx < 0 || bd > (side * 0.5) ** 2) return [x0, y0];
  const seen = new Uint8Array(w * h), st = [[sx, sy]]; seen[(sy - ya) * w + sx - xa] = 1;
  let n = 0, cx = 0, cy = 0, touches = false;
  while (st.length) {
    const [x, y] = st.pop(); n++; cx += x; cy += y;
    if (x === xa || x === xb || y === ya || y === yb) touches = true;
    for (const [u, v] of [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]]) {
      if (u < xa || u > xb || v < ya || v > yb) continue;
      const k = (v - ya) * w + u - xa; if (seen[k] || !dark(u, v)) continue; seen[k] = 1; st.push([u, v]);
    }
  }
  // مكوّن يلامس حافة النافذة ليس علامة منفصلة (ظل أو حافة ورقة): نُبقي التقدير الأول
  if (touches || n < side * side * 0.3) return [x0, y0];
  return [cx / n + 0.5 - 0.5, cy / n];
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

// ---------- المحاذاة المحلية ----------
// الهوموغرافيا تفترض ورقة مستوية؛ الورقة المنحنية أو الملتوية تزيح الدوائر عن مواضعها المحسوبة.
// لكل مجموعة دوائر (صف سؤال، عمود رقم، رموز النموذج) نبحث عن إزاحة صغيرة تطابق الحلقات المطبوعة نفسها:
// حلقة داكنة عند نصف القطر وورق فاتح خارجها مباشرة (يصح للدائرة الفارغة والمظللة معًا).
const RING24 = Array.from({ length: 24 }, (_, i) => [Math.cos((i * Math.PI) / 12), Math.sin((i * Math.PI) / 12)]);
function ringContrast(g, H, cx, cy, r) {
  let on = 0, out = 0;
  for (const [a, b] of RING24) {
    const p1 = project(H, cx + a * r, cy + b * r), p2 = project(H, cx + a * (r + 0.8), cy + b * (r + 0.8));
    const v1 = sampleAt(g, p1[0], p1[1]), v2 = sampleAt(g, p2[0], p2[1]);
    if (Number.isNaN(v1) || Number.isNaN(v2)) return NaN;
    on += v1; out += v2;
  }
  return (out - on) / RING24.length;
}
const SHIFTS = (() => { const a = []; for (let y = -1.5; y <= 1.501; y += 0.25) for (let x = -1.5; x <= 1.501; x += 0.25) a.push([+x.toFixed(2), +y.toFixed(2)]); return a; })();
// أفضل إزاحة لمجموعة مراكز، وقوة الحلقات عندها (بدرجات الرمادي) مقارنةً بالموضع المحسوب
function alignGroup(g, H, pts, r) {
  let best = { dx: 0, dy: 0, c: -Infinity }, c0 = NaN;
  for (const [dx, dy] of SHIFTS) {
    let s = 0, n = 0;
    for (const [x, y] of pts) { const v = ringContrast(g, H, x + dx, y + dy, r); if (!Number.isNaN(v)) { s += v; n++; } }
    if (!n) continue;
    const c = s / n;
    if (!dx && !dy) c0 = c;
    if (c > best.c) best = { dx, dy, c };
  }
  return { ...best, c0 };
}
// تنعيم إزاحات الصفوف في العمود الواحد (وسيط 5 صفوف): صف مظلل كثيفًا لا يشذ عن جيرانه
function smoothShifts(list) {
  return list.map((_, i) => {
    const w = list.slice(Math.max(0, i - 2), i + 3);
    return { dx: median(w.map(v => v.dx)), dy: median(w.map(v => v.dy)) };
  });
}

// ---------- شريط الرمز ----------
// قيم الخلايا الـ62 بإزاحة صغيرة (dx, dy بالمليمتر) تعوّض خطأ المنظور أو انحناء الورقة عند الشريط
function stripValues(g, H, L, dx, dy) {
  const vals = [], S = L.strip, ax = S.cellW / 3, by = S.cellH * 0.3;
  for (let i = 0; i < S.n; i++) {
    const [cx, cy] = L.stripCell(i);
    let s = 0;
    for (const [a, b] of INNER) { const [x, y] = project(H, cx + dx + a * ax, cy + dy + b * by); const v = sampleAt(g, x, y); if (Number.isNaN(v)) return null; s += v; }
    vals.push(s / INNER.length);
  }
  return vals;
}
// قراءة ليّنة: درجة سواد كل خلية بين 0 و1، بمرجعين للداكن والفاتح من خلايا البداية والنهاية المعروفة،
// يتدرجان على طول الشريط (ظل على أحد طرفيه). يعيد null إن لم يظهر شريط بتباين كافٍ.
function softStrip(vals) {
  const n = vals.length, dL = (vals[0] + vals[1]) / 2, dR = (vals[n - 1] + vals[n - 2]) / 2, lL = vals[2], lR = vals[n - 3];
  if (lL - dL < 20 || lR - dR < 20) return null;
  const d = vals.map((v, i) => { const t = i / (n - 1), dk = dL + (dR - dL) * t, lt = lL + (lR - lL) * t; return Math.min(1, Math.max(0, (lt - v) / (lt - dk))); });
  return { d, contrast: ((lL - dL) / lL + (lR - dR) / lR) / 2, sharp: d.reduce((s, x) => s + Math.abs(x - 0.5), 0) / n };
}
// قراءات الشريط في هذه الهندسة بإزاحات صغيرة. الإزاحة الأفقية أقل من ربع خطوة الخلايا (2.4 مم):
// نصف خطوة يضع العينات في الفراغات البيضاء بين الخلايا فتبدو «واضحة» وهي خاطئة.
const STRIP_SHIFTS = [[0, 0], [0, -0.6], [0, 0.6], [-0.5, 0], [0.5, 0], [-0.5, -0.6], [0.5, -0.6], [-0.5, 0.6], [0.5, 0.6], [0, -1.2], [0, 1.2], [-0.5, -1.2], [0.5, -1.2], [-0.5, 1.2], [0.5, 1.2]];
function readStrip(g, H, L) {
  const reads = [];
  for (const [dx, dy] of STRIP_SHIFTS) {
    const vals = stripValues(g, H, L, dx, dy); if (!vals) continue;
    const s = softStrip(vals); if (!s) continue;
    // فك صارم (CRC) حين تكون كل خلية حاسمة: لمعرفة ورقة اختبار آخر أو العمل دون قائمة متوقعة
    const info = s.d.every(x => Math.abs(x - 0.5) > 0.15) ? decodeStrip(s.d.map(x => (x > 0.5 ? 1 : 0))) : null;
    reads.push({ ...s, dx, dy, info });
  }
  if (!reads.length) return null;
  return { reads, info: reads.find(r => r.info)?.info || null, contrast: reads[0].contrast };
}
const CODES = new Map();
const codeOf = c => { const k = `${c.version}.${c.examId}.${c.sheetId}`; if (!CODES.has(k)) CODES.set(k, encodeStrip(c)); return CODES.get(k); };
// مطابقة القراءة الليّنة مع الرموز المتوقعة (أوراق هذا الاختبار): مجموع اتفاق الخلايا (من 62)
const stripScore = (d, bits) => bits.reduce((s, b, i) => s + (b ? d[i] : 1 - d[i]), 0);

// ---------- التصنيف ----------
// معايرة لكل ورقة (كما تفعل تطبيقات التصحيح المتخصصة): مستوى الدائرة الفارغة وتذبذبه من الدوائر غير الأغمق في صفوفها،
// ومستوى التظليل الفعلي في هذه الورقة من أغمق دائرة في الصفوف المظللة. العتبتان نسبيتان بينهما:
// رصاص خفيف في ورقة كلها خفيفة يُقرأ، وبقايا مسح أفتح بوضوح من تظليل الورقة لا تُحسب إجابة.
// others: الدوائر غير الأغمق في كل صف (فارغة غالبًا)؛ itemTops: أغمق دائرة في كل صف
export function thresholds(allFills, itemTops, others = allFills) {
  const base = median(allFills);
  const emptyHi = quantile(others, 0.98); // أعلى مستوى للفارغ (ضوضاء، حلقة مطبوعة، ظل)
  const floor = Math.max(base + 0.06, emptyHi + 0.04);
  const marks = itemTops.filter(t => t >= floor + 0.02), strong = marks.length >= 2 ? median(marks) : Math.max(0.5, floor + 0.2);
  const span = Math.max(0, strong - base);
  const lo = Math.max(floor, base + 0.3 * span);
  const hi = Math.max(lo + 0.03, base + 0.55 * span);
  return { base, lo, hi, floor, emptyHi, strong };
}
// fills: تظليل المواضع؛ يعيد الموضع (من 1) أو فارغ/مزدوج/ملتبس، مع هامش الثقة
export function classify(fills, T) {
  const order = fills.map((f, i) => [f, i]).sort((a, b) => b[0] - a[0]);
  const [top, ti] = order[0], second = order[1] ? order[1][0] : 0;
  // أفتح من تظليل الورقة لكنه أغمق بوضوح من الفارغ (رصاص خفيف بين إجابات بالقلم، أو بقايا مسح): مراجعة لا «فارغ»
  if (top < T.lo) return T.floor != null && top >= T.floor + 0.03 ? { value: AMBIGUOUS, margin: 0 } : { value: BLANK, margin: T.lo - top };
  if (second >= T.hi) return { value: DOUBLE, margin: second - T.hi };
  if (top >= T.hi && second < T.lo && top - second >= Math.max(0.06, 0.5 * (top - T.base))) return { value: ti + 1, margin: Math.min(top - T.hi, T.lo - second) };
  return { value: AMBIGUOUS, margin: 0 };
}

// ---------- القراءة الكاملة ----------
// opts.items: عدد أسئلة الاختبار، أو دالة تأخذ معلومات الشريط {examId, sheetId} وتعيد العدد (أو null لورقة غير معروفة)
// opts.candidates: الرموز المتوقعة [{version, examId, sheetId}] (أوراق الاختبار المفتوح في الماسح). معها يُقبل الشريط
//   بمطابقة أقرب رمز متوقع حتى لو كانت خلايا قليلة غير واضحة، بشرط اتفاق عالٍ وفارق واضح عن ثاني أقرب رمز.
//   (لا يمكن أن تُقبل ورقة غريبة: الرمز يجب أن يطابق ورقة من أوراق هذا الاختبار نفسه.)
export function readSheet(img, opts = {}) {
  const g = toGray(img);
  const sets = findMarkerSets(g);
  if (!sets.length) return { ok: false, error: 'no_markers' };
  const cands = (opts.candidates || []).filter(c => LAYOUTS[c.version]);
  // كل قالب له مواضع علامات وشريط؛ الشريط المقروء يحسم الرباعي الصحيح والقالب والاتجاه معًا
  let H = null, strip = null, L = null, corners = sets[0], foreign = null;
  const scores = new Map(); // أعلى اتفاق لكل رمز متوقع، مع الهندسة التي أعطته
  const ranked = () => [...scores.values()].sort((a, b) => b.score - a.score);
  for (const set of sets) {
    for (const G of GROUPS) for (let rot = 0; rot < 4; rot++) {
      const dst = [0, 1, 2, 3].map(i => set[(i + rot) % 4]);
      const h = homography(G.markers, dst);
      if (!h) continue;
      const s = readStrip(g, h, G);
      if (!s) continue;
      if (cands.length) {
        for (const c of cands) {
          if (LAYOUTS[c.version].group !== G.group) continue;
          const bits = codeOf(c), k = `${c.version}.${c.sheetId}`;
          for (const rd of s.reads) {
            const sc = stripScore(rd.d, bits);
            if (!scores.has(k) || sc > scores.get(k).score) scores.set(k, { score: sc, c, h, s: rd, set });
          }
        }
      }
      if (s.info && LAYOUTS[s.info.version]?.group === G.group) {
        if (!cands.length || cands.some(c => c.version === s.info.version && c.examId === s.info.examId && c.sheetId === s.info.sheetId)) {
          if (!strip) { H = h; strip = { ...s.info, contrast: s.contrast }; L = LAYOUTS[s.info.version]; corners = set; }
        } else foreign = foreign || { info: s.info, set, h, contrast: s.contrast };
      }
    }
    const [b1, b2] = ranked();
    if (strip || (b1 && b1.score >= 56 && b1.score - (b2?.score ?? 0) >= 6)) break;
  }
  // المطابقة الليّنة: 52 من 62 على الأقل، وتفوق واضح (5 خلايا) على أي رمز متوقع آخر
  const [best, next] = ranked();
  if (!strip && best && best.score >= 52 && best.score - (next?.score ?? 0) >= 5) {
    H = best.h; L = LAYOUTS[best.c.version]; corners = best.set;
    strip = { version: best.c.version, examId: best.c.examId, sheetId: best.c.sheetId, contrast: best.s.contrast, soft: +best.score.toFixed(1) };
  }
  if (!strip && foreign) {
    // شريط سليم لكنه ليس من الرموز المتوقعة: ورقة اختبار آخر (رسالة واضحة)، أو ورقة من هذا الاختبار ملغاة
    // أو صدرت بعد فتح الماسح (تُقرأ ويحسم الخادم حالتها)
    const nI = typeof opts.items === 'function' ? opts.items(foreign.info) : opts.items;
    if (!nI) return { ok: false, error: 'unknown_exam', strip: foreign.info, corners: foreign.set };
    H = foreign.h; L = LAYOUTS[foreign.info.version]; corners = foreign.set; strip = { ...foreign.info, contrast: foreign.contrast };
  }
  if (!strip) return { ok: false, error: 'no_strip', corners };
  const nItems = typeof opts.items === 'function' ? opts.items(strip) : (opts.items ?? 0);
  if (!nItems) return { ok: false, error: 'unknown_exam', strip, corners };
  if (nItems > L.maxItems) return { ok: false, error: 'template', strip, corners };
  const n = nItems;

  const reasons = new Set();
  // المحاذاة: إزاحة كل صف سؤال (منعّمة داخل عمودها)، وعمود كل رقم، ورموز النموذج
  const geoms = Array.from({ length: n }, (_, k) => L.itemGeom(k + 1, n));
  const rowAl = geoms.map(gm => alignGroup(g, H, gm.bubbles.slice(0, 4), L.bubbleR));
  if (rowAl.some(a => Number.isNaN(a.c0) && a.c === -Infinity)) return { ok: false, error: 'out_of_frame', strip, corners };
  const byCol = new Map();
  geoms.forEach((gm, k) => { if (!byCol.has(gm.col)) byCol.set(gm.col, []); byCol.get(gm.col).push(k); });
  const rowShift = new Array(n);
  for (const ks of byCol.values()) smoothShifts(ks.map(k => rowAl[k])).forEach((v, j) => { rowShift[ks[j]] = v; });
  // الحلقات المطبوعة يجب أن تظهر حيث نقرأ؛ وإلا فالهندسة خاطئة (ورقة منحنية بشدة أو علامة مغطاة): لا نقرأ إطلاقًا
  const ringAt = geoms.map((gm, k) => { let s = 0, m = 0; for (const [x, y] of gm.bubbles.slice(0, 2)) { const v = ringContrast(g, H, x + rowShift[k].dx, y + rowShift[k].dy, L.bubbleR); if (!Number.isNaN(v)) { s += v; m++; } } return m ? s / m : 0; });
  const ringLevel = median(ringAt);
  // الحلقات باهتة عمومًا (نسبةً إلى تباين الورق مع العلامات السوداء) = صورة مهتزة أو غير مركّزة؛
  // وإلا فضعف بعضها = ورقة منحنية أو مطوية
  const ringBad = !(ringLevel >= 6) || ringAt.filter(v => v < Math.max(4, ringLevel * 0.35)).length > Math.max(1, n * 0.1);
  if (ringBad) {
    const inkL = median(corners.map(([x, y]) => sampleAt(g, x, y)).filter(v => !Number.isNaN(v)));
    const pg = []; for (let i = 1; i < 10; i++) for (let j = 1; j < 10; j++) { const [x, y] = project(H, L.page.w * i / 10, L.page.h * j / 10); const v = sampleAt(g, x, y); if (!Number.isNaN(v)) pg.push(v); }
    pg.sort((a, b) => a - b);
    const span = (pg.length ? pg[Math.floor(pg.length * 0.9)] : 255) - (Number.isFinite(inkL) ? inkL : 0);
    return { ok: false, error: ringLevel / Math.max(25, span) < 0.12 ? 'blur' : 'alignment', strip, corners };
  }
  const items = [];
  for (let k = 0; k < n; k++) {
    const fills = [], whites = [], { dx, dy } = rowShift[k];
    for (const [x, y] of geoms[k].bubbles) { const m = bubbleFill(g, H, x + dx, y + dy, L.bubbleR); if (!m) return { ok: false, error: 'out_of_frame', strip, corners }; fills.push(m.fill); whites.push(m.white); }
    items.push({ fills, whites });
  }
  const mPts = [1, 2, 3, 4].map(k => L.modelBubble(k)), mAl = alignGroup(g, H, mPts.slice(0, 2), L.model.r);
  const modelM = mPts.map(([x, y]) => bubbleFill(g, H, x + mAl.dx, y + mAl.dy, L.model.r));
  // الربع لا يُطبع إلا شخصيًا (بلا شبكة رقم طالب)؛ ورقة موحدة فيه تبقى بلا هوية فتُحال للمراجعة على الخادم (no_identity)
  const idM = strip.sheetId || !L.id ? null : Array.from({ length: L.id.digits }, (_, c) => {
    const pts = Array.from({ length: 10 }, (_, d) => L.idBubble(c, d)), a = alignGroup(g, H, pts, L.id.r);
    return pts.map(([x, y]) => bubbleFill(g, H, x + a.dx, y + a.dy, L.id.r));
  });
  if (modelM.some(m => !m) || (idM && idM.flat().some(m => !m))) return { ok: false, error: 'out_of_frame', strip, corners };

  // بياض الورق العام، والإضاءة غير المتجانسة (انعكاس ضوء أو ظل) على مستوى الدائرة
  const allWhite = items.flatMap(it => it.whites), paper = median(allWhite);
  if (paper < 70) reasons.add('dark');
  const allFills = items.flatMap(it => it.fills).concat(modelM.map(m => m.fill));
  const others = items.flatMap(it => { const s = [...it.fills].sort((a, b) => b - a); return s.slice(1); });
  const T = thresholds(allFills, items.map(it => Math.max(...it.fills)), others);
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
  // الحدة: تباين حلقات الدوائر المطبوعة (خط 0.3 مم) نسبةً إلى تباين العلامات السوداء مع الورق.
  // التمويه (اهتزاز اليد أو قبل ضبط التركيز) يمحو الخط الرفيع أولًا فتنخفض النسبة، بغض النظر عن بعد الجوال أو الإضاءة
  const ink = median(corners.map(([x, y]) => sampleAt(g, x, y)).filter(v => !Number.isNaN(v)));
  const sharp = +(ringLevel / Math.max(25, paper - (Number.isFinite(ink) ? ink : 0))).toFixed(3);

  return {
    ok: true, strip, layout: L.version, crop: L.crop, corners, H, thresholds: T, paper,
    answers: answers.map(a => a.value),
    margins: answers.map(a => +a.margin.toFixed(3)),
    fills: items.map(it => it.fills.map(f => +f.toFixed(3))),
    model: model.value >= 1 ? model.value : null, modelFills: modelM.map(m => +m.fill.toFixed(3)),
    id, reasons: [...reasons], sharp,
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

