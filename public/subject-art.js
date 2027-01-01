// رسوم أغلفة المواد: مشهد SVG واحد لكل أيقونة مادة، بأبيض شفاف ولمسة دافئة واحدة ليصلح فوق ألوان المواد الستة.
// لغة موحّدة: الضوء من أعلى اليسار، العنصر الرئيس في x 10–260، وزخرفة خافتة يمينًا خلف العنوان. لا مرشّحات SVG (بطيئة على الآيباد).

const r1 = v => +v.toFixed(1);
const P = (x, y) => `${r1(x)} ${r1(y)}`;
const INK = '#06142b';
// التدرجات المشتركة؛ «~» بادئة المعرّف وتُستبدل في كل استدعاء
const GRADS = {
  h: ['r', '', [[0, '#fff', .3], [.55, '#fff', .1], [1, '#fff', 0]]], // هالة خلف العنصر
  b: ['r', 'cx=".36" cy=".3" r=".75"', [[0, '#fff', 1], [.45, '#f1f5fb', 1], [1, '#a9b8cf', 1]]], // كرة بيضاء
  w: ['r', 'cx=".36" cy=".3" r=".75"', [[0, '#fff6da', 1], [.4, '#ffd27a', 1], [1, '#e08a2c', 1]]], // كرة دافئة
  p: ['l', 'x2=".8" y2="1"', [[0, '#fff', 1], [1, '#c9d5e6', 1]]], // سطح أبيض مضاء
  q: ['l', 'x2=".8" y2="1"', [[0, '#fff', .5], [1, '#fff', .12]]], // زجاج
  a: ['l', 'x2=".6" y2="1"', [[0, '#ffe6a6', 1], [1, '#f2a540', 1]]], // سطح دافئ
  n: ['r', 'cx=".34" cy=".3" r=".8"', [[0, '#fff', .3], [.45, '#fff', 0], [.45, INK, 0], [1, INK, .68]]], // ليل الكرة
  g: ['l', 'x2="1" y2=".7"', [[0, '#f4fff0', 1], [1, '#a6dcae', 1]]], // نصل الورقة
  k: ['l', '', [[0, '#e6edf6', 1], [.3, '#fff', 1], [1, '#8b9dba', 1]]], // سطح أسطواني
  c: ['l', '', [[0, INK, 0], [.5, INK, .34], [1, INK, 0]]], // طيّة الكتاب
  s: ['r', '', [[0, INK, .42], [1, INK, 0]]], // ظل أرضي
};
const grad = (id, [t, at, stops]) => `<${t === 'r' ? 'radial' : 'linear'}Gradient id="~${id}" ${at}>${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a < 1 ? ` stop-opacity="${a}"` : ''}/>`).join('')}</${t === 'r' ? 'radial' : 'linear'}Gradient>`;
const ball = (x, y, r, f = 'b') => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="url(#~${f})"/>`;
const shadow = (x, y, rx, ry = 9) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="url(#~s)"/>`;
// منحنى أملس يمر بالنقاط (كاتمل–روم)
const smooth = (p, move = true) => p.slice(1).reduce((d, b, i) => {
  const a = p[i], z = p[i - 1] || a, c = p[i + 2] || b;
  return d + `C${P(a[0] + (b[0] - z[0]) / 6, a[1] + (b[1] - z[1]) / 6)} ${P(b[0] - (c[0] - a[0]) / 6, b[1] - (c[1] - a[1]) / 6)} ${P(b[0], b[1])}`;
}, move ? `M${P(...p[0])}` : '');
const seq = (n, f) => Array.from({ length: n }, (_, i) => f(i));

// ——— الكيمياء: دورق مخروطي، وجزيء ماء (زاوية 104.5°، الأكسجين أكبر)، وحلقة بنزين بروابط متبادلة
const hex = (x, y, r) => seq(6, i => [x + r * Math.sin(i * Math.PI / 3), y - r * Math.cos(i * Math.PI / 3)]);
const ring = (x, y, r) => `M${hex(x, y, r).map(p => P(...p)).join('L')}Z`;
function flask() {
  const v = hex(210, 68, 33), u = hex(210, 68, 25.5);
  const mix = (a, b, t) => P(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t);
  const dbl = [0, 2, 4].map(i => `M${mix(u[i], u[i + 1], .06)}L${mix(u[i], u[(i + 1) % 6], .94)}`).join('');
  const [ox, oy, L, th] = [212, 138, 34, 52.25 * Math.PI / 180];
  const H = [-1, 1].map(s => [ox + s * L * Math.sin(th), oy + L * Math.cos(th)]);
  const body = 'M88 42V82L44 168Q36 190 60 190H150Q174 190 166 168L122 82V42Z';
  return `<path d="${[[330, 50], [381.96, 50], [433.9, 50], [355.98, 95], [407.9, 95], [459.9, 95], [330, 140], [381.96, 140], [433.9, 140], [355.98, 185], [407.9, 185]].map(([x, y]) => ring(x, y, 30)).join('')}" stroke="#fff" stroke-opacity=".09" stroke-width="2" fill="none"/>
${shadow(108, 191, 84)}${shadow(214, 184, 42, 6)}
<path d="${body}" fill="url(#~q)"/>
<path d="M66 134L50 169Q44 184 60 184H150Q166 184 160 169L144 134Z" fill="url(#~a)"/>
<ellipse cx="105" cy="134" rx="39" ry="6.5" fill="#fff3cf"/>
<g fill="#fff" fill-opacity=".55" stroke="#fff" stroke-width="1.5"><circle cx="84" cy="162" r="7"/><circle cx="112" cy="171" r="4.5"/><circle cx="124" cy="153" r="6"/><circle cx="102" cy="149" r="3"/><circle cx="104" cy="114" r="5"/><circle cx="111" cy="94" r="3.5"/><circle cx="102" cy="72" r="4"/></g>
<path d="${body}" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M95 50V84L62 150" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M137 118h-10M145 134h-14M152.5 150h-10" stroke="#fff" stroke-opacity=".8" stroke-width="2.5" stroke-linecap="round"/>
<rect x="79" y="32" width="52" height="11" rx="5.5" fill="url(#~p)"/>
<path d="M${v.map(p => P(...p)).join('L')}Z" fill="#fff" fill-opacity=".14"/>
<path d="M${v.map(p => P(...p)).join('L')}Z${dbl}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M${P(...H[0])}L${ox} ${oy}L${P(...H[1])}" stroke="#dbe4f0" stroke-width="7" fill="none"/>
${H.map(h => ball(h[0], h[1], 11.5)).join('')}${ball(ox, oy, 19, 'w')}`;
}

// ——— الفيزياء: ذرة ليثيوم متعادلة (3 بروتونات، 4 نيوترونات، 3 إلكترونات على مداراتها) وموجة جيبية خافتة
function atom() {
  const [cx, cy, a, b] = [134, 110, 91, 31];
  const at = (rot, t) => { const c = Math.cos(rot), s = Math.sin(rot), x = a * Math.cos(t), y = b * Math.sin(t); return [cx + x * c - y * s, cy + x * s + y * c]; };
  const R = [0, 60, 120], rad = d => d * Math.PI / 180;
  const half = (d, back) => { const p = at(rad(d), Math.PI), q = at(rad(d), 0); return `M${P(...p)}A${a} ${b} ${d} 0 ${back ? 1 : 0} ${P(...q)}`; };
  const e = [[0, 32], [60, 192], [120, 12]].map(([d, t]) => at(rad(d), rad(t)));
  const wave = smooth(seq(29, i => [256 + i * 9, 110 - 34 * Math.sin(i * Math.PI / 4)]));
  const n = [[-13, -9, 'b'], [12, -13, 'w'], [17, 7, 'b'], [-16, 11, 'w'], [2, 18, 'b'], [-1, -18, 'b'], [1, 1, 'w']];
  return `<path d="${wave}" stroke="#fff" stroke-opacity=".13" stroke-width="3" fill="none"/><path d="M256 110H480" stroke="#fff" stroke-opacity=".1" stroke-width="1.5" stroke-dasharray="5 6"/>
${shadow(134, 199, 66, 7)}
<path d="${R.map(d => half(d, 1)).join('')}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="3"/>
<circle cx="${cx}" cy="${cy}" r="46" fill="url(#~h)"/>
${n.map(([x, y, f]) => ball(cx + x, cy + y, 13, f)).join('')}
<path d="${R.map(d => half(d, 0)).join('')}" fill="none" stroke="#fff" stroke-width="3.5"/>
${e.map(p => `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="15" fill="url(#~h)"/>${ball(p[0], p[1], 8.5)}`).join('')}`;
}

// ——— الأحياء: ورقة بتعرّق ريشي محسوب على عرقها الأوسط، وعدسة تكبّر خلية نباتية
function leaf() {
  const B = [58, 166], T = [192, 30], dx = T[0] - B[0], dy = T[1] - B[1], len = Math.hypot(dx, dy), nx = dy / len, ny = -dx / len;
  const at = (t, w) => { const k = 9 * Math.sin(Math.PI * t) + w; return [B[0] + dx * t + nx * k, B[1] + dy * t + ny * k]; };
  const W = t => 94 * t ** .5 * (1 - t) ** .95;
  const ts = [0, .03, .09, .18, .3, .44, .58, .72, .84, .94, 1];
  const side = s => smooth(ts.map(t => at(t, s * W(t))));
  const mid = smooth([0, .2, .4, .6, .8, 1].map(t => at(t, 0)));
  const back = smooth([1, .8, .6, .4, .2, 0].map(t => at(t, 0)), false);
  const veins = s => seq(6, i => { const t = .08 + i * .135, e = t + .17 - i * .012; return `M${P(...at(t, 0))}Q${P(...at(t + .055, s * W(e) * .5))} ${P(...at(e, s * W(e) * .95))}`; }).join('');
  const [cx, cy] = [216, 146];
  return `<g transform="translate(300 250) scale(1.5)" stroke="#fff" stroke-opacity=".09" stroke-width="1.5" fill="none"><path d="M-10 -10Q40 -60 96 -160M10 -33Q44 -40 70 -36M28 -56Q62 -66 88 -62M45 -80Q76 -94 102 -92M60 -105Q88 -122 112 -122M8 -31Q4 -60 14 -84M27 -55Q20 -86 30 -112M44 -79Q38 -110 48 -138"/></g>
${shadow(112, 190, 74, 8)}
<path d="M38 192Q44 176 ${P(...B)}" stroke="#c4e8c6" stroke-width="5.5" stroke-linecap="round" fill="none"/>
<path d="${side(-1)}${smooth([...ts].reverse().map(t => at(t, W(t))), false)}Z" fill="url(#~g)"/><path d="${side(-1)}${back}Z" fill="#0c4a2c" opacity=".2"/>
<g fill="none" stroke="#1d6b41" stroke-linecap="round" stroke-opacity=".6"><path d="${veins(1)}${veins(-1)}" stroke-width="2"/><path d="${mid}" stroke-width="3.5"/></g>
<path d="M150 92L186 124M143 104L188 166" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>
<circle cx="146" cy="98" r="8" fill="none" stroke="url(#~a)" stroke-width="3.5"/>
<circle cx="${cx + 3}" cy="${cy + 5}" r="42" fill="${INK}" opacity=".18"/>
<circle cx="${cx}" cy="${cy}" r="40" fill="url(#~p)"/>
<g transform="translate(${cx} ${cy})">
<path d="M-17 -28H16Q20 -28 22 -24L32 -3Q33 0 32 3L21 25Q19 29 15 29H-16Q-20 29 -22 25L-32 3Q-33 0 -32 -3L-21 -25Q-20 -28 -17 -28Z" fill="${INK}" fill-opacity=".14" stroke="${INK}" stroke-opacity=".5" stroke-width="4"/>
<path d="M-8 -14Q6 -20 15 -10T18 12Q8 20 -2 12T-8 -14Z" fill="#fff" stroke="${INK}" stroke-opacity=".25" stroke-width="1.5"/>
<g fill="#3c9a5f"><ellipse cx="-8" cy="-21" rx="7" ry="3.5"/><ellipse cx="24" cy="-3" rx="3.5" ry="6.5"/><ellipse cx="9" cy="22" rx="7" ry="3.5"/><ellipse cx="-22" cy="-9" rx="6.5" ry="3.5" transform="rotate(-62 -22 -9)"/></g></g>
${ball(cx - 15, cy + 10, 9, 'w')}<circle cx="${cx - 14}" cy="${cy + 11}" r="3" fill="#a3541a"/>`;
}

// ——— الوراثة: حلزون DNA يميني الدوران، خطوته إلى قطره ≈ 1.7 وفيه نحو 10 أزواج قواعد في اللفة
function dna() {
  const A = 43, H = 146, off = 2.35, K = 2 * Math.PI / H, E = 135;
  // z إلى الأعلى والأمام نحو الناظر = ‎-sin، فيصعد الجزء الأمامي يمينًا كما في الحلزون اليميني
  const X = (z, f) => A * Math.cos(K * z + f), D = (z, f) => -Math.sin(K * z + f);
  // أنصاف اللفات الأمامية (زاويتها من π إلى 2π) أو الخلفية؛ ‎.3642 تقريب بيزيه لنصف موجة الجيب
  const runs = front => [0, off].map(f => seq(5, n => 2 * n - 5 + (front ? 0 : 1)).map(n => {
    const z = (n * Math.PI - f) / K, x = X(z, f), h = H / 2, c = h * .3642;
    return `M${P(x, -z)}C${P(x, -z - c)} ${P(-x, -z - h + c)} ${P(-x, -z - h)}`;
  }).join('')).join('');
  const rungs = [['', ''], ['', '']];
  for (let z = 5 - E; z < E; z += H / 10) {
    const a = X(z, 0), b = X(z, off), m = (a + b) / 2, k = rungs[D(z, 0) + D(z, off) > 0 ? 1 : 0];
    k[0] += `M${P(a, -z)}H${r1(m)}`; k[1] += `M${P(m, -z)}H${r1(b)}`;
  }
  const pairs = ([u, v]) => `<path d="${v}" stroke="#fff"/><path d="${u}" stroke="#ffc663"/>`;
  const cells = [[330, 52, 26], [420, 96, 34], [338, 158, 30], [452, 184, 22]];
  return `<g fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="2">${cells.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}"/><circle cx="${x + r * .2}" cy="${y - r * .1}" r="${r1(r * .38)}"/>`).join('')}</g>
<g transform="translate(136 110) rotate(-18)" fill="none" stroke-linecap="round">
<path d="${runs(false)}" stroke="#fff" stroke-opacity=".48" stroke-width="10"/>
<g stroke-width="5.5" opacity=".62">${pairs(rungs[0])}</g><g stroke-width="6">${pairs(rungs[1])}</g>
<path d="${runs(true)}" stroke="${INK}" stroke-opacity=".26" stroke-width="16"/><path d="${runs(true)}" stroke="#cfdaea" stroke-width="12"/><path d="${runs(true)}" transform="translate(-2 -1)" stroke="#fff" stroke-width="6.5"/></g>`;
}

// ——— الرياضيات: منحنى تكعيبي دقيق (بيزيه مكافئ له تمامًا) ومماسه الحقيقي عند نقطة، ومخروط
function sigma() {
  const f = x => .28 * x ** 3 - 1.9 * x ** 2 + 3.3 * x + .9, g = x => .84 * x ** 2 - 3.8 * x + 3.3;
  const at = (x, y) => [56 + 31 * x, 164 - 37 * y];
  const arc = (a, b) => { const h = (b - a) / 3; return `C${P(...at(a + h, f(a) + g(a) * h))} ${P(...at(b - h, f(b) - g(b) * h))} ${P(...at(b, f(b)))}`; };
  const t = .78, tan = x => P(...at(x, f(t) + g(t) * (x - t))), [px, py] = at(t, f(t));
  const grid = `M${seq(5, i => `${87 + i * 31} 40V176`).join('M')}M${seq(3, i => `40 ${127 - i * 37}H212`).join('M')}`;
  return `<path d="M${seq(8, i => `${276 + i * 31} 0V220`).join('M')}M${seq(6, i => `262 ${16 + i * 37}H480`).join('M')}" stroke="#fff" stroke-opacity=".07" stroke-width="1.5"/><path d="M400 164L338 127A72 72 0 1 1 462 127Z" stroke="#fff" stroke-opacity=".1" stroke-width="2.5" fill="none"/>
${shadow(124, 194, 104)}
<rect x="36" y="35" width="186" height="156" rx="14" fill="${INK}" opacity=".16"/>
<rect x="30" y="28" width="186" height="156" rx="14" fill="url(#~q)" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>
<path d="${grid}" stroke="#fff" stroke-opacity=".22" stroke-width="1.5"/>
<path d="M${P(...at(2.5, 0))}L${P(...at(2.5, f(2.5)))}${arc(2.5, 4.3)}L${P(...at(4.3, 0))}Z" fill="#fff" fill-opacity=".34"/>
<path d="M56 176V42M44 164H206" stroke="#fff" stroke-width="3" stroke-linecap="round"/><path d="M50 46L56 36L62 46ZM202 158L212 164L202 170Z" fill="#fff" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/>
<path d="M${r1(px)} ${r1(py)}V164" stroke="#fff" stroke-opacity=".8" stroke-width="2" stroke-dasharray="4 5"/>
<path d="M${P(...at(0, f(0)))}${arc(0, 4.62)}" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/>
<path d="M${tan(-.35)}L${tan(2.05)}" stroke="url(#~a)" stroke-width="4" stroke-linecap="round"/>
${ball(px, py, 7.5, 'w')}
${shadow(228, 183, 46, 9)}
<path d="M224 92L190.2 172.8A34 10 0 0 0 257.8 172.8Z" fill="url(#~k)"/>
<path d="M190.2 172.8A34 10 0 0 1 257.8 172.8" fill="none" stroke="${INK}" stroke-opacity=".4" stroke-width="1.8" stroke-dasharray="4 4"/>`;
}

// ——— الحساب: آلة حاسبة بعملياتها الأربع، ومكعب متساوي القياس
function calc() {
  // شاشة سباعية المقاطع: 3.14159
  const S = ['M1.5 0h5', 'M8 1.5v5', 'M8 9.5v5', 'M1.5 16h5', 'M0 9.5v5', 'M0 1.5v5', 'M1.5 8h5'];
  const N = { 1: [1, 2], 3: [0, 1, 2, 3, 6], 4: [1, 2, 5, 6], 5: [0, 2, 3, 5, 6], 9: [0, 1, 2, 3, 5, 6] };
  const lcd = [3, 1, 4, 1, 5, 9].map((d, i) => `<path transform="translate(${-38.5 + i * 13 + (i ? 3 : 0)} -54)" d="${N[d].map(k => S[k]).join('')}"/>`).join('');
  const X = [-34, -11.3, 11.3, 34], Y = [-14, 7, 28, 49];
  const keys = Y.map((y, r) => X.map((x, c) => (r === 3 && c === 2 ? '' : `<rect x="${r1(x - 9.5)}" y="${y - 7.5}" width="${r === 3 && c === 1 ? 41.6 : 19}" height="15" rx="4" fill="${c === 3 ? 'url(#~a)' : '#fff'}"/>`)).join('')).join('');
  const op = { p: 'm-4 0h8m-4 -4v8', m: 'm-4 0h8', x: 'm-3 -3l6 6m0 -6l-6 6', d: 'm-4 0h8m-4 -4v.1m0 7.8v.1' };
  const bg = [[300, 40, 'p'], [360, 84, 'x'], [428, 46, 'd'], [300, 130, 'm'], [420, 132, 'p'], [352, 178, 'd'], [462, 186, 'x']];
  return `<g stroke="#fff" stroke-opacity=".1" stroke-width="1.5" stroke-linecap="round">${bg.map(([x, y, k]) => `<path transform="translate(${x} ${y}) scale(3.4)" d="M0 0${op[k]}"/>`).join('')}</g>
${shadow(122, 194, 78)}${shadow(222, 187, 44, 8)}
<g transform="translate(108 110) rotate(-9)">
<rect x="-46" y="-70" width="108" height="150" rx="15" fill="${INK}" opacity=".3"/>
<rect x="-50" y="-74" width="108" height="150" rx="15" fill="#9dafc8"/>
<rect x="-54" y="-78" width="108" height="150" rx="15" fill="url(#~p)"/>
<rect x="-44" y="-65" width="88" height="37" rx="7" fill="${INK}" opacity=".82"/><path d="M-44 -38V-58Q-44 -65 -37 -65H14L-14 -28H-37Q-44 -28 -44 -35Z" fill="#fff" opacity=".1"/>
<g stroke="#ffe2a0" stroke-width="2.6" stroke-linecap="round" fill="none">${lcd}<path d="M-26.5 -38v.1"/></g>
<g transform="translate(1.5 2.5)" fill="${INK}" opacity=".2">${keys.replace(/ fill="[^"]*"/g, '')}</g>${keys}
<g stroke="#5a3208" stroke-width="2.6" stroke-linecap="round" fill="none"><path d="M34 -14${op.d}M34 7${op.x}M34 28${op.m}M34 49${op.p}"/><path d="M-5 46.5h10m-10 5h10" stroke="#3b4a63"/></g></g>
<g transform="translate(222 148)" stroke="#fff" stroke-width="2" stroke-linejoin="round"><path d="M0 -38L33 -19V19L0 38L-33 19V-19Z" fill="url(#~p)"/><path d="M-33 -19L0 0V38L-33 19Z" fill="${INK}" fill-opacity=".16"/><path d="M33 -19L0 0V38L33 19Z" fill="${INK}" fill-opacity=".36"/></g>`;
}

// ——— الأرض والفضاء: الكرة الأرضية بإسقاط عمودي (مركزه 42° شرقًا و18° شمالًا) وميل المحور 23.4°، والقمر في مداره
const LAND = 'M9 34l0 2-4 9-1 0-2 0 1-8 3-2 2-2 1 1zM59 15l-2 0-4-9 1 0 3 3 2 5zM64 3l-1 7-2 1 0-5 2-8 1 4zM-24 -46l-2 2 0 3-1 2-4 0 4-3 0-3 2-1zM6 -26l1 1 0 3 4 0-2-3 2-1-1-1-1 1-2-3 2-1 0-2-3 1-2 1 2 3zM27 -60l10 5-11-6 5 3 12 9 11 14 0 1-3-4-1 2-1-2 1 3 1 1 1-1 1 3 3 4 2 6 0 7-2-1 0 3 3 4 1 4-2 5 0-2-3-2 0 5 2 3 1 4-1-1-3-4-2-9 0-1-2 2 0-3-4-4-3 2-2 7-2 1 1 7-2 3-5-9-2-6-2 1-4-4-5 1-4-1-1-1-3 1-5-4-1 0 1 3 2 3 1-1 0 2 3 0 2-3 0 2 4 2-2 4-3 3-7 3-5 2-1-5-8-13 0-1-1 2-2-3 5 9 0 4 6 7 0 1 2 2 7-2 0 1-3 8-10 9-1 2 3 9-7 4 1 4-3 1 0 3-3 3-8 0-5-6-6-9 1-7-2-6-3-5 1-4-1-2-3 0-1-3-6 0-4-1-3-4-2-10 3-8 3-4 4-2 2-3 3-3 2 2 4-1 7 1-2 4 7 5 3-3 6 3 5 0 3-6-8-1-1-3 7-2 4 1 3 0 0-2-4-2 2-2-4 1 1 1-2 1-1-1 1-1-2-1-3 4 1 2-6 0 1 2-1 2-1 0-1-6-3-4-1 1 3 5-1-1-2 3 0-2-3-6-4 1-5 5-4 0-2-1 3-7 5 2 2-3-1-3 2 1 0-1 8-2 2-3 2-1-2 3 5 1 3-3 1 1 0-2 4 0-4-1 1-2 2-2-4 2-1 2-3 3-2 0 0-3-2 0 1-3 10-4 4-1 4 2 0 2-3-1 1 3 1-1 3-1 0-2 1 1 3-1 3 0-1-1 4 1-2-2 0-2 5 5 0-2-3-3 1 1 0-1 1 0-1-1 1 0-1-1 1-2-1 0 5 1 2-1 0-1 3 1-3-2 1-1-1 0 1 0-5-2 11 3zM-32 -58l5-2-13 9-1 0 1-1-1 0 8-5zM-66 1l3 16 2 8-4-11-1-11zM-7 -62l-2 1 1 1-12 4-7 0-6 2 6-4 12-5 3 0 5 1z';
function globe() {
  const R = 66, rad = Math.PI / 180, s0 = Math.sin(18 * rad), c0 = Math.cos(18 * rad);
  // خطوط الطول والعرض كل 30°، والجزء المرئي منها فقط
  const pt = (lon, lat) => { const l = lon * rad, p = lat * rad, c = Math.cos(p); return [R * c * Math.sin(l), -R * (c0 * Math.sin(p) - s0 * c * Math.cos(l)), s0 * Math.sin(p) + c0 * c * Math.cos(l)]; };
  const vis = a => { const k = a.filter(p => p[2] >= -.02); return k.length > 2 ? smooth(k) : ''; };
  const net = [-72, -42, -12, 18, 48, 78].map(l => vis(seq(13, i => pt(l, -90 + i * 15)))).join('') + [-30, 0, 30].map(p => vis(seq(25, i => pt(-180 + i * 15, p)))).join('');
  const star = (x, y, r) => `M${x} ${y - r}Q${x} ${y} ${x + r} ${y}Q${x} ${y} ${x} ${y + r}Q${x} ${y} ${x - r} ${y}Q${x} ${y} ${x} ${y - r}Z`;
  const orb = 'rotate(-20 128 108)';
  return `<path d="${star(300, 46, 9)}${star(372, 84, 6)}${star(440, 40, 11)}${star(330, 150, 6)}${star(424, 158, 8)}" fill="#fff" opacity=".2"/><g fill="#fff" opacity=".16"><circle cx="340" cy="30" r="2"/><circle cx="404" cy="112" r="2"/><circle cx="286" cy="104" r="2"/><circle cx="376" cy="186" r="2"/><circle cx="462" cy="96" r="2"/></g>
<path d="${star(34, 44, 8)}${star(222, 168, 7)}" fill="#fff" opacity=".8"/>
${shadow(128, 198, 70, 8)}
<path d="M18 108A110 27 0 0 1 238 108" transform="${orb}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2.5"/>
<circle cx="128" cy="108" r="73" fill="#fff" opacity=".14"/>
<g transform="translate(128 108) rotate(23.4)"><path d="M0 60V78" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/><circle r="${R}" fill="#4f7fb8"/><circle r="${R}" fill="#fff" opacity=".06"/>
<path d="${net}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.3"/>
<path d="${LAND}" fill="#dcf3d3" fill-rule="evenodd"/><path d="M0 -62.8V-80" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></g>
<circle cx="128" cy="108" r="${R}" fill="url(#~n)"/><circle cx="128" cy="108" r="${R}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2"/>
<g transform="${orb}"><path d="M18 108A110 27 0 0 0 238 108" fill="none" stroke="#fff" stroke-width="3.5"/></g>
<g transform="translate(43.3 153.3)">${ball(0, 0, 15, 'w')}<g fill="#a3541a" opacity=".35"><circle cx="-4" cy="-3" r="3"/><circle cx="5" cy="2" r="2.2"/><circle cx="-2" cy="7" r="2"/></g></g>`;
}

// ——— أي مادة أخرى: كتاب مفتوح بشريط دافئ وقلم
function book() {
  const page = (s, dy = 0) => { const x = v => 128 + s * v; return `M128 ${74 + dy}C${x(18)} ${54 + dy} ${x(62)} ${48 + dy} ${x(98)} ${58 + dy}V${158 + dy}C${x(62)} ${148 + dy} ${x(18)} ${154 + dy} 128 ${174 + dy}Z`; };
  const ln = (s, y, e) => `M${128 + s * 17} ${y - 8}C${128 + s * 36} ${y - 20} ${128 + s * e * .75} ${y - 21} ${128 + s * e} ${y - 17}`;
  const bg = (y, o) => `<path d="M270 ${y}C300 ${y - 26} 346 ${y - 26} 376 ${y}C406 ${y - 26} 452 ${y - 26} 482 ${y}" opacity="${o}"/>`;
  return `<g stroke="#fff" stroke-width="2.5" fill="none">${[40, 72, 104, 136, 168, 200].map(y => bg(y, .09)).join('')}</g>
${shadow(128, 190, 116, 10)}
<path d="M22 68Q22 62 28 62H228Q234 62 234 68V170Q234 176 228 176H146Q140 184 128 184T110 176H28Q22 176 22 170Z" fill="${INK}" opacity=".42"/>
<g fill="#b4c2d6">${[-1, 1].map(s => `<path d="${page(s, 8)}"/>`).join('')}</g><g fill="#dbe3ee">${[-1, 1].map(s => `<path d="${page(s, 4)}"/>`).join('')}</g>
<path d="${page(-1)}" fill="url(#~p)"/><path d="${page(1)}" fill="url(#~p)"/>
<path d="M90 56.8C106 59 120 65 128 74C136 65 150 59 166 56.8V155.5C150 158 136 164 128 174C120 164 106 158 90 155.5Z" fill="url(#~c)"/>
<path d="${[88, 104, 120, 136].map((y, i) => ln(-1, y, i === 3 ? 58 : 84)).join('')}${[88, 152].map(y => ln(1, y, 84)).join('')}" stroke="${INK}" stroke-opacity=".32" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M44 54L60 51V96L51 89L44 98Z" fill="url(#~a)"/>
<path d="M150 87C172 76 192 76 212 80V127C192 123 172 124 150 133Z" fill="${INK}" opacity=".14"/>
<g transform="translate(206 104) rotate(32)"><path d="M-5 -74H13V44L4 66L-5 44Z" fill="${INK}" opacity=".16"/><path d="M-9 -66H9V42H-9Z" fill="url(#~a)"/><path d="M3 -66H9V42H3Z" fill="#a3541a" opacity=".35"/><path d="M-9 -66V-72Q-9 -78 -3 -78H3Q9 -78 9 -72V-66Z" fill="#fff"/><path d="M-9 42H9L0 64Z" fill="#fff3d6"/><path d="M-3.3 56H3.3L0 64Z" fill="${INK}"/></g>`;
}

const SCENES = { flask, atom, leaf, dna, sigma, calc, globe, book };
const cache = {};
let uid = 0;

/** رسم غلاف المادة بحسب رمز أيقونتها؛ المعرّفات فريدة لكل نسخة */
export function subjectArt(key) {
  const k = Object.hasOwn(SCENES, key) ? key : 'book';
  if (!cache[k]) {
    const art = `<circle cx="130" cy="108" r="150" fill="url(#~h)"/>` + SCENES[k]();
    const used = Object.keys(GRADS).filter(g => art.includes(`#~${g})`));
    cache[k] = `<svg class="s-art" viewBox="0 0 480 220" preserveAspectRatio="xMinYMid slice" aria-hidden="true" focusable="false"><defs>${used.map(g => grad(g, GRADS[g])).join('')}</defs>${art}</svg>`;
  }
  const id = `sa${++uid}`;
  return cache[k].replaceAll('~', id);
}
