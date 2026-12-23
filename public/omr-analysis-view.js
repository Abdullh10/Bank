// عرض التحليل التربوي (omr-analysis.js): لوحة تبويب النتائج، والتقرير المطبوع، وأوراق Excel. الرسوم SVG بلا مكتبات.
// كل ما يميَّز باللون يميَّز أيضًا بنقش أو شكل أو نص، فيُقرأ بالأبيض والأسود. التقرير لا يذكر أسماء الطلاب إلا بطلب صريح.
import { icon } from './icons.js';
import { plainMath } from './math.js';
import { stemHtml } from './bidi.js';
import { LETTERS } from './omr-template.js';
import { studentPct, pctText, MIN_N, STABLE_N, HARD, EASY, LOW_PCT } from './omr-analysis.js';

const fx = (x, d = 2) => (x == null || !Number.isFinite(x) ? '—' : x.toFixed(d).replace(/^-0(\.0+)?$/, '0$1').replace(/^-/, '−'));
const mk = x => (x == null || !Number.isFinite(x) ? '—' : String(Math.round(x * 100) / 100).replace(/^-/, '−'));
const pc = x => `${Math.round(100 * x)}%`;
const LTR = s => `<bdi dir="ltr">${s}</bdi>`;
const cut = (s, n) => (s.length > n ? s.slice(0, n).trimEnd() + '…' : s);
const stemText = q => plainMath(q.stem).replace(/\s+/g, ' ').trim();
const VERDICT_CLS = { keep: 'ok', review: 'warn', revise: 'bad', na: '' }, VERDICT_MARK = { keep: '●', review: '▲', revise: '■', na: '○' };
const verdictBadge = x => `<span class="badge ${VERDICT_CLS[x.verdict]}">${VERDICT_MARK[x.verdict]} ${x.verdict === 'na' ? 'لا يكفي للحكم' : x.verdictLabel}</span>`;

// ---------- الرسوم ----------
let uid = 0;
const svg = (w, h, label, inner) => `<svg class="oa-svg" dir="ltr" viewBox="0 0 ${w} ${h}" role="img" aria-label="${label}">${inner}</svg>`;
const hatch = id => `<defs><pattern id="${id}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect class="oa-hbg" width="5" height="5"/><rect class="oa-hfg" width="2.4" height="5"/></pattern></defs>`;

export function histogram(a) {
  const id = `oah${++uid}`, L = 30, R = 350, T = 26, B = 172, w = (R - L) / 10, top = Math.max(...a.bins, 1);
  const step = [1, 2, 5, 10, 20, 50, 100].find(s => top / s <= 5) || 200, yMax = Math.ceil(top / step) * step, y = v => B - (v / yMax) * (B - T);
  let s = hatch(id);
  for (let v = 0; v <= yMax; v += step) s += `<line class="oa-grid" x1="${L}" x2="${R}" y1="${y(v)}" y2="${y(v)}"/><text class="oa-t" x="${L - 6}" y="${y(v) + 3.5}" text-anchor="end">${v}</text>`;
  a.bins.forEach((c, i) => {
    const x = L + i * w;
    if (c) s += `<g><title>${i * 10}–${i === 9 ? 100 : (i + 1) * 10}%: ${c}</title><rect class="oa-hit" x="${x}" y="${T}" width="${w}" height="${B - T}"/><rect x="${x + 2}" y="${y(c)}" width="${w - 4}" height="${B - y(c)}" rx="2" ${i * 10 < LOW_PCT ? `fill="url(#${id})"` : 'class="oa-c1"'}/><text class="oa-v" x="${x + w / 2}" y="${y(c) - 4}" text-anchor="middle">${c}</text></g>`;
  });
  for (let i = 0; i <= 10; i++) s += `<text class="oa-t" x="${L + i * w}" y="${B + 14}" text-anchor="middle">${i * 10}</text>`;
  const cx = L + (LOW_PCT / 10) * w;
  s += `<line class="oa-cut" x1="${cx}" x2="${cx}" y1="14" y2="${B}"/><text class="oa-v" x="${cx + 4}" y="12">30%</text><text class="oa-t" x="${(L + R) / 2}" y="${B + 30}" text-anchor="middle">النسبة المئوية للدرجة</text>`;
  return svg(360, 206, `توزيع درجات ${a.n} من الطلاب؛ منهم ${a.low} أقل من 30%`, s);
}

export function difficultyBars(items) {
  const id = `oad${++uid}`, L = 28, R = 318, T = 18, H = 19, B = T + items.length * H, x = p => L + p * (R - L);
  let s = hatch(id);
  for (const v of [0, 0.5, 1]) s += `<line class="oa-grid" x1="${x(v)}" x2="${x(v)}" y1="${T}" y2="${B}"/>`;
  for (const v of [HARD, EASY]) s += `<line class="oa-cut" x1="${x(v)}" x2="${x(v)}" y1="${T - 3}" y2="${B}"/><text class="oa-t" x="${x(v)}" y="${T - 7}" text-anchor="middle">${pc(v)}</text>`;
  s += items.map((it, i) => {
    const y = T + i * H;
    return `<g><title>السؤال ${it.number}: ${pc(it.p)} — ${it.band.label}</title><rect class="oa-hit" x="0" y="${y}" width="360" height="${H}"/><text class="oa-v" x="${L - 7}" y="${y + 13}" text-anchor="end">${it.number}</text>${
      it.p > 0 ? `<rect x="${L}" y="${y + 4}" width="${x(it.p) - L}" height="11" rx="2" ${it.band.key === 'hard' ? `fill="url(#${id})"` : 'class="oa-c1"'}/>` : ''}<text class="oa-v oa-halo" x="${x(it.p) + 5}" y="${y + 13}">${pc(it.p)}</text></g>`;
  }).join('');
  return svg(360, B + 4, `نسبة الإجابة الصحيحة للأسئلة ${items[0].number} إلى ${items[items.length - 1].number}`, s);
}

const shape = (v, x, y) => (v === 'review' ? `<path class="oa-c3" d="M${x} ${y - 6}L${x + 5.6} ${y + 4.4}H${x - 5.6}Z"/>` : v === 'revise' ? `<rect class="oa-c2" x="${x - 4.6}" y="${y - 4.6}" width="9.2" height="9.2"/>` : `<circle class="oa-c1" cx="${x}" cy="${y}" r="4.8"/>`);
export function scatter(a) {
  const L = 38, R = 300, T = 12, B = 214, lo = Math.min(-0.2, Math.floor(Math.min(...a.items.map(i => i.disc)) * 5) / 5);
  const X = p => L + p * (R - L), Y = d => B - ((d - lo) / (1 - lo)) * (B - T);
  let s = `<rect class="oa-z-bad" x="${L}" y="${Y(0.2)}" width="${R - L}" height="${B - Y(0.2)}"/><rect class="oa-z-mid" x="${L}" y="${Y(0.3)}" width="${R - L}" height="${Y(0.2) - Y(0.3)}"/>`;
  for (let i = Math.round(lo * 5); i <= 5; i++) s += `<line class="oa-grid" x1="${L}" x2="${R}" y1="${Y(i / 5)}" y2="${Y(i / 5)}"/><text class="oa-t" x="${L - 6}" y="${Y(i / 5) + 3.5}" text-anchor="end">${fx(i / 5, 1)}</text>`;
  for (let i = 0; i <= 5; i++) s += `<text class="oa-t" x="${X(i / 5)}" y="${B + 14}" text-anchor="middle">${i * 20}%</text>`;
  for (const v of [HARD, EASY]) s += `<line class="oa-cut" x1="${X(v)}" x2="${X(v)}" y1="${T}" y2="${B}"/>`;
  s += `<text class="oa-v" x="${R + 6}" y="${Y(0.65)}">تمييز جيد</text><text class="oa-v" x="${R + 6}" y="${Y(0.25) + 3.5}">حدّي</text><text class="oa-v" x="${R + 6}" y="${Y(0.1) + 6}">ضعيف</text>
    <text class="oa-t" x="${(L + R) / 2}" y="${B + 31}" text-anchor="middle">الصعوبة: نسبة الإجابة الصحيحة</text><text class="oa-t" transform="translate(9 ${(T + B) / 2}) rotate(-90)" text-anchor="middle">التمييز</text>`;
  // نقاط متطابقة تُجمع في علامة واحدة تحمل أرقامها كلها، بشكل أشدّها حاجة إلى المراجعة
  const rank = { keep: 0, na: 0, review: 1, revise: 2 }, pts = new Map();
  for (const it of a.items) {
    const x = Math.round(X(it.p) * 2) / 2, y = Math.round(Y(it.disc) * 2) / 2, k = `${x},${y}`, g = pts.get(k) || { x, y, its: [], v: 'keep' };
    g.its.push(it); if (rank[it.verdict] > rank[g.v]) g.v = it.verdict; pts.set(k, g);
  }
  const list = [...pts.values()].sort((p, q) => rank[q.v] - rank[p.v]), boxes = list.map(p => [p.x - 7, p.y - 7, p.x + 7, p.y + 7]);
  const free = b => b[0] > L && b[2] < R && b[1] > T - 8 && b[3] < B && !boxes.some(o => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1]);
  s += list.map(p => `<g><title>${p.its.map(it => `السؤال ${it.number}: الصعوبة ${pc(it.p)}، التمييز ${fx(it.disc)}، ${it.verdictLabel}`).join('\n')}</title><circle class="oa-hit" cx="${p.x}" cy="${p.y}" r="12"/>${shape(p.v, p.x, p.y)}</g>`).join('');
  for (const p of list) {
    if (a.items.length > 20 && p.v === 'keep') continue;
    const t = p.its.length > 3 ? `${p.its.slice(0, 2).map(i => i.number).join(',')}…` : p.its.map(i => i.number).join(','), w = t.length * 5.6 + 2;
    const spot = [[8, 4, 0], [-8 - w, 4, 0], [-w / 2, -8, 0], [-w / 2, 17, 0], [7, -5, 0], [7, 13, 0], [-7 - w, -5, 0], [-7 - w, 13, 0]].map(([dx, dy]) => [p.x + dx, p.y + dy]).find(([x, y]) => free([x, y - 8.5, x + w, y + 1.5]));
    if (!spot) continue;
    boxes.push([spot[0], spot[1] - 8.5, spot[0] + w, spot[1] + 1.5]);
    s += `<text class="oa-v oa-halo" x="${spot[0]}" y="${spot[1]}">${t}</text>`;
  }
  return svg(360, 250, 'العلاقة بين صعوبة كل سؤال وتمييزه؛ القيم كلها في جدول الأسئلة', s);
}
// شريط داخل جدول: ينمو من اليمين مع اتجاه الصفحة
const bar = (v, flagged) => { const id = `oab${++uid}`, w = Math.max(0, Math.min(100, 100 * v)); return `<svg class="oa-bar" dir="ltr" width="100%" height="12" aria-hidden="true">${flagged ? hatch(id) : ''}<rect class="oa-track" width="100%" height="12" rx="2"/>${w ? `<rect x="${100 - w}%" width="${w}%" height="12" rx="2" ${flagged ? `fill="url(#${id})"` : 'class="oa-c1"'}/>` : ''}</svg>`; };
const key = (cls, text) => `<span class="oa-key"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true">${cls}</svg>${text}</span>`;
const hatchKey = text => { const id = `oak${++uid}`; return key(`${hatch(id)}<rect x="1" y="1" width="12" height="12" rx="2" fill="url(#${id})"/>`, text); };
const solidKey = text => key('<rect class="oa-c1" x="1" y="1" width="12" height="12" rx="2"/>', text);

const chunk = (arr, n) => Array.from({ length: Math.ceil(arr.length / n) }, (_, i) => arr.slice(i * n, i * n + n));
const figure = (title, sub, inner, legend = '', cls = '') => `<figure class="oa-fig ${cls}"><figcaption><b>${title}</b>${sub ? `<span class="small muted">${sub}</span>` : ''}</figcaption>${inner}${legend ? `<div class="oa-legend">${legend}</div>` : ''}</figure>`;

export const basisText = exam => (Number(exam.essayMax) > 0
  ? 'النسبة من المجموع (الاختيار والمقالي) لمن أُدخلت درجته المقالية، ومن درجة الاختيار وحدها لمن لم تُدخل.' : 'النسبة من درجة الاختيار من متعدد.');

function figures(a, exam, print) {
  // على الشاشة: رسم الصعوبة بعرض البطاقة في عمودين؛ وفي الطباعة أشكال مستقلة لا تنقسم بين صفحتين
  const parts = chunk(a.items, print ? Math.min(15, Math.max(10, Math.ceil(a.items.length / 2))) : Math.max(10, Math.ceil(a.items.length / 2)));
  const legend = hatchKey('صعب (أقل من 30%)') + solidKey('30% فأكثر'), sub = 'نسبة الإجابة الصحيحة لكل سؤال. كلما قلّت النسبة كان السؤال أصعب.';
  const dist = figure('توزيع درجات الطلاب', `عدد الطلاب في كل فئة. ${basisText(exam)}`, histogram(a), hatchKey('أقل من 30%') + solidKey('30% فأكثر'));
  const both = a.items.some(i => i.disc != null) ? figure('الصعوبة والتمييز معًا', 'كل علامة سؤال برقمه. الأفضل أعلى الوسط.', scatter(a),
    key(shape('keep', 7, 7), 'يُحتفظ به') + key(shape('review', 7, 8), 'يُراجع') + (a.verdicts.revise.length ? key(shape('revise', 7, 7), 'يُعدّل أو يُستبعد') : ''))
    : figure('الصعوبة والتمييز معًا', '', `<div class="empty">${a.n < MIN_N ? `يظهر الرسم من ${MIN_N} طلاب فأكثر.` : 'درجات الطلاب متساوية، فلا يمكن حساب التمييز.'}</div>`);
  // في الطباعة: كل رسمين متجاورين صف واحد ينتقل كاملًا إلى الصفحة التالية إن لم تتسع له (paginate في omr-sheets.js)
  if (print) return [[dist, both], ...chunk(parts.map((p, i) => figure(`صعوبة الأسئلة${parts.length > 1 ? ` (${p[0].number}–${p[p.length - 1].number})` : ''}`, i ? '' : sub, difficultyBars(p), legend)), 2)]
    .map(r => `<div class="oa-frow">${r.join('')}</div>`).join('');
  return `<div class="oa-figs">
    ${dist}
    ${both}
    ${figure('صعوبة الأسئلة', sub, `<div class="oa-two">${parts.map(difficultyBars).join('')}</div>`, legend, 'oa-wide')}
  </div>`;
}

// ---------- مؤشرات الاختبار ----------
function indicators(a) {
  const t = a.test, early = a.n < STABLE_N ? ' (تقدير أولي)' : '';
  const kr = t.kr20 == null ? (a.n < MIN_N ? `يُحسب من ${MIN_N} طلاب فأكثر` : 'لا يمكن حسابه لهذه البيانات')
    : { مرتفع: 'ثبات مرتفع: الدرجات متسقة', مقبول: 'ثبات مقبول لاختبار صفي', 'مقبول بحذر': 'ثبات يُقبل بحذر: لا تعتمد على هذه الدرجة وحدها', منخفض: 'ثبات منخفض: لا تبنِ قرارًا مهمًا على هذه الدرجة وحدها' }[t.reliability] + early;
  return [
    ['المتوسط', `${mk(t.mean)} من ${mk(a.max)}`, `${pc(t.mean / a.max)} من درجة الاختيار`],
    ['الوسيط', mk(t.median), 'نصف الطلاب عند هذه الدرجة أو أعلى'],
    ['الانحراف المعياري', mk(t.sd), 'مقدار تباعد الدرجات عن المتوسط'],
    ['مدى الدرجات', `من ${mk(t.min)} إلى ${mk(t.max)}`, 'أدنى درجة وأعلى درجة'],
    ['متوسط الصعوبة', fx(t.meanP), t.meanP > EASY ? 'الاختبار سهل عمومًا' : t.meanP < HARD ? 'الاختبار صعب عمومًا' : t.meanP < 0.5 ? 'الاختبار أميل إلى الصعوبة' : 'صعوبة الاختبار متوسطة'],
    ['متوسط التمييز', fx(t.meanD), t.meanD == null ? kr : (t.meanD >= 0.3 ? 'الأسئلة تفرّق جيدًا بين المستويات' : t.meanD >= 0.2 ? 'تفريق الأسئلة بين المستويات حدّي' : 'تفريق الأسئلة بين المستويات ضعيف') + early],
    ['الثبات KR-20', fx(t.kr20), kr],
    ['الخطأ المعياري للقياس', t.sem == null ? '—' : `± ${mk(t.sem)}`, t.sem == null ? kr : 'قد تبتعد درجة الطالب عن مستواه الحقيقي بهذا القدر تقريبًا'],
  ];
}
const nums = l => l.join('، ');
const Q = l => `${l.length > 1 ? 'الأسئلة' : 'السؤال'} ${nums(l)}`;
const tiles = a => `<dl class="oa-tiles">${indicators(a).map(([k, v, n]) => `<div><dt>${k}</dt><dd><b>${/[ء-ي]/.test(v) ? v : LTR(v)}</b><span>${n}</span></dd></div>`).join('')}</dl>`;
function summary(a) {
  if (a.n < MIN_N) return '';
  const v = a.verdicts, bits = [`يُحتفظ به: <b>${v.keep.length}</b>`, `يُراجع: <b>${v.review.length}</b>${v.review.length ? ` (${Q(v.review)})` : ''}`];
  if (v.revise.length || a.n >= STABLE_N) bits.push(`يُعدّل أو يُستبعد: <b>${v.revise.length}</b>${v.revise.length ? ` (${Q(v.revise)})` : ''}`);
  const mis = a.items.filter(x => x.miskey).map(x => x.number), hard = a.items.filter(x => x.band.key === 'hard' && !x.miskey).map(x => x.number);
  return `<ul class="oa-sum"><li><b>الحكم على الأسئلة:</b> ${bits.join(' · ')}</li>${mis.length ? `<li><b>تحقق من المفتاح:</b> ${Q(mis)}</li>` : ''}${
    hard.length ? `<li><b>أولوية إعادة الشرح:</b> ${Q(hard)} (أصاب فيها أقل من 30% من الطلاب)</li>` : ''}</ul>`;
}
const warnings = a => a.warnings.map(w => `<div class="notice oa-warn">${w}</div>`).join('');

const GLOSSARY = [
  ['الصعوبة (p)', `نسبة من أجاب إجابة صحيحة. 0.70 تعني أن 70% أصابوا، فالرقم الأعلى سؤال أسهل. نستخدم الحدود الشائعة: أقل من 0.30 صعب، و0.30–0.80 متوسط، وأعلى من 0.80 سهل. وهي عرف عملي تختلف فيه المراجع.`],
  ['التمييز (D)', 'الفرق بين نسبة إصابة أعلى 27% من الطلاب وأدنى 27%. ‏0.40 فأكثر جيد جدًا، و0.30–0.39 جيد، و0.20–0.29 حدّي يحتاج إلى تحسين، وأقل من 0.20 ضعيف (<bdi dir="ltr">Ebel & Frisbie, 1991</bdi>). والسالب يعني أن الأضعف أصابوا أكثر من الأقوى. عند تعادل الدرجات في حد المجموعة يتقاسم المتعادلون المقاعد بالتساوي.'],
  ['ارتباط السؤال ببقية الاختبار (r)', 'هل من أصاب هذا السؤال أدّى أفضل في بقية الأسئلة؟ يُحسب دون السؤال نفسه حتى لا يتضخم. الموجب مرغوب، والقريب من الصفر أو السالب يستدعي المراجعة.'],
  ['البديل الفاعل', 'خيار خطأ اختاره 5% من الطلاب فأكثر (<bdi dir="ltr">Haladyna & Downing, 1993</bdi>). البديل الذي لا يختاره أحد لا يضيف شيئًا، والبديل الذي يجذب المتفوقين قد تكون صياغته ملتبسة أو المفتاح خطأ.'],
  ['الثبات (KR-20)', 'مدى اتساق أسئلة الاختبار، وأعلى قيمة له 1 (<bdi dir="ltr">Kuder & Richardson, 1937</bdi>). نعرض 0.70 فأكثر مقبولًا للاختبار الصفي و0.80 فأكثر مرتفعًا. ينخفض في الاختبار القصير وحين تتقارب مستويات الطلاب. لا يدل وحده على صدق الاختبار.'],
  ['الخطأ المعياري للقياس (SEM)', 'هامش الخطأ التقريبي حول درجة الطالب. الفرق الصغير بين درجتين ضمن هذا الهامش قد لا يعني فرقًا حقيقيًا.'],
];
const glossary = () => `<dl class="oa-gloss" data-split>${GLOSSARY.map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('')}</dl>
  <p class="small muted">تُجمع النماذج كلها على السؤال الأصلي وبدائله الأصلية. الفارغ والمزدوج يُحسبان خطأ كما في الرصد. عدد الطلاب أقل من ${MIN_N}: لا يُحسب التمييز والثبات. من ${MIN_N} إلى ${STABLE_N - 1}: تقدير أولي. (هذان الحدّان عمليان.) والمؤشرات تساعد حكم المعلم ولا تحل محله.</p>
  <p class="small muted" dir="ltr">Kelley (1939), J. Educational Psychology 30(1), 17–24 · Kuder & Richardson (1937), Psychometrika 2(3), 151–160 · Ebel & Frisbie (1991), Essentials of Educational Measurement · Haladyna & Downing (1993), Educational and Psychological Measurement 53(4), 999–1010</p>`.replace(/ & /g, ' &amp; ');

const objectives = (a, esc) => `<div class="oa-obj" data-split>${a.objectives.map(o => `<div class="oa-objrow"><div><b>${LTR(esc(o.code))}</b><span class="small muted">${Q(o.items)}</span></div>
    <div class="oa-objbar">${bar(o.mastery, o.mastery < 0.5)}<b>${pc(o.mastery)}</b></div><div>${o.label}${o.few ? `<span class="small muted">${o.items.length === 1 ? 'سؤال واحد' : 'سؤالان'}: مؤشر مبدئي</span>` : ''}</div></div>`).join('')}</div>
  <p class="small muted">متوسط نسبة الإجابة الصحيحة في أسئلة الهدف. 80% فأكثر متقن، ومن 50% إلى أقل من 80% إتقان جزئي، وأقل من 50% يحتاج إلى إعادة تدريس (حدود عملية). لا يُحكم على الهدف من سؤال أو سؤالين.</p>`;

function optionsTable(x, esc) {
  return `<table class="oa-opts"><thead><tr><th>البديل</th><th class="oa-barcol">من اختاره</th><th></th><th>أعلى 27%</th><th>أدنى 27%</th></tr></thead><tbody>
    ${x.options.map(o => `<tr${o.correct ? ' class="oa-key-row"' : ''}><td><b>${LETTERS[o.index]}</b> ${esc(o.text)}${o.correct ? ' <span class="badge ok">✓ الصحيحة</span>' : o.functioning ? '' : ' <span class="badge">غير فاعل</span>'}${o.attractsUpper ? ' <span class="badge warn">▲ جذب الأعلى</span>' : ''}</td>
      <td>${bar(o.share, !o.correct)}</td><td>${pc(o.share)} <span class="small muted">(${o.count})</span></td><td>${o.upper == null ? '—' : pc(o.upper)}</td><td>${o.lower == null ? '—' : pc(o.lower)}</td></tr>`).join('')}
  </tbody></table>${x.blank || x.double || x.other ? `<p class="small muted">${[x.blank && `فارغ: ${x.blank}`, x.double && `أكثر من إجابة: ${x.double}`, x.other && `غير محدد: ${x.other}`].filter(Boolean).join(' · ')}</p>` : ''}`;
}
const where = (x, label) => Object.entries(x.q.positions || {}).map(([m, p]) => `(${label(Number(m))}) ${p}`).join('، ');

// ---------- لوحة تبويب النتائج ----------
export function analysisHtml(a, { esc, exam, label, section }) {
  const lab = m => esc(label(m));
  return `<section class="card omr-ia" style="margin-top:1rem">
    <div class="actions" style="justify-content:space-between"><h3 class="ttl" style="margin:0">${icon('chart', 24)}<span>التحليل التربوي للاختبار${section ? ` — الشعبة ${esc(section)}` : ''}</span></h3>
      <span class="actions"><label class="oa-names small"><input type="checkbox" id="oa-names"> إرفاق أسماء من هم أقل من 30%</label><button type="button" id="oa-print">طباعة التحليل</button></span></div>
    <p class="small muted">يشمل التحليل ${a.n === 1 ? 'طالبًا واحدًا' : `${a.n} من الطلاب`}${section ? ' في هذه الشعبة' : ''}، ويخص أسئلة الاختيار من متعدد. الطباعة تتيح الحفظ بصيغة PDF.</p>
    ${warnings(a)}
    ${tiles(a)}
    ${summary(a)}
    ${figures(a, exam, false)}
    ${a.objectives.length ? `<h4>الإتقان حسب الهدف</h4>${objectives(a, esc)}` : ''}
    <h4>تحليل كل سؤال</h4><p class="small muted">اضغط السؤال لعرض البدائل وأسباب الحكم والتوصية.</p>
    <div class="oa-items">${a.items.map(x => `<details class="oa-item"><summary><b class="oa-no">${x.number}</b><span class="oa-stem">${esc(cut(stemText(x.q), 110))}</span>
        <span class="oa-nums"><span>الصعوبة <b>${pc(x.p)}</b></span><span>التمييز <b>${LTR(fx(x.disc))}</b></span></span>${verdictBadge(x)}</summary>
      <div class="oa-body"><div class="oa-full">${stemHtml(x.q.stem, esc)}</div>
        <p class="small muted">${x.q.objective ? `الهدف ${esc(x.q.objective)} · ` : ''}موضعه في النماذج: ${where(x, lab)}</p>
        <p class="oa-facts"><span>الصعوبة: <b>${fx(x.p)}</b> (${x.band.label})</span><span>التمييز: <b>${LTR(fx(x.disc))}</b> (${x.discBand.label})</span><span>الارتباط ببقية الاختبار: <b>${LTR(fx(x.rpb))}</b></span></p>
        <div class="table-scroll">${optionsTable(x, esc)}</div>
        <p><b>الحكم:</b> ${x.verdictLabel}${x.verdict !== 'na' && a.n < STABLE_N ? ' (أولي)' : ''}</p><ul>${x.reasons.map(r => `<li>${r}</li>`).join('')}</ul>
        <p><b>توصية تدريسية:</b> ${x.teach.join(' ')}</p></div></details>`).join('')}</div>
    <details class="oa-help"><summary>شرح المؤشرات وطريقة الحساب</summary>${glossary()}</details>
  </section>`;
}

// ---------- الترويسة وكشف الدرجات المطبوع ----------
// تتكرر مختصرة في الصفحات التالية (data-repeat في paginate)
const today = () => { const d = new Date(), z = n => String(n).padStart(2, '0'); return LTR(`${d.getFullYear()}/${z(d.getMonth() + 1)}/${z(d.getDate())}`); };
function brandHead(kicker, { esc, exam, section }) {
  const h = exam.header || {};
  return `<header class="op-head" data-repeat><div class="op-brand"><img src="assets/itqan-mark.svg" alt=""><div><b>إتقان</b><span>منصة بنك الأسئلة والتدريب</span></div></div>
    <div class="op-title"><span>${kicker}${section ? ` — الشعبة ${esc(section)}` : ''}</span><h2>${esc(exam.title)}</h2></div>
    <div class="op-meta">${[h.school, [h.subject, h.grade].filter(Boolean).join(' · ')].filter(Boolean).map(x => `<span>${esc(x)}</span>`).join('')}<span>${today()}</span></div></header>`;
}
// كشف مستقل لكل شعبة بملخصها. missing: [{name, section}] ممن لم تُرصد درجاتهم؛ notes: ملاحظات ورقة الطالب
export function gradesHtml(results, { esc, exam, label, missing = [], notes }) {
  const essay = Number(exam.essayMax) > 0, max = exam.items * Number(exam.mcqMark), by = x => x.section || '';
  const sections = [...new Set([...results, ...missing].map(by))].sort((a, b) => a.localeCompare(b, 'ar', { numeric: true }));
  return sections.map(sec => {
    const list = results.filter(r => by(r) === sec).sort((a, b) => a.name.localeCompare(b.name, 'ar')).map(r => ({ r, s: studentPct(r, exam) }));
    const ps = list.map(x => x.s.pct), avg = ps.reduce((a, b) => a + b, 0) / (ps.length || 1), gone = missing.filter(m => by(m) === sec).map(m => m.name).filter(Boolean);
    const stats = [['عدد الطلاب', list.length], ['متوسط النسبة', pctText(ps.length ? avg : null)], ['أعلى نسبة', pctText(ps.length ? Math.max(...ps) : null)], ['أدنى نسبة', pctText(ps.length ? Math.min(...ps) : null)], ['أقل من 30%', list.filter(x => x.s.low).length]];
    return `<div class="omr-keypage omr-respage op-page">${brandHead('كشف درجات الطلاب', { esc, exam, section: sec })}
      <dl class="op-stats">${stats.map(([k, v]) => `<div><dt>${k}</dt><dd>${LTR(v)}</dd></div>`).join('')}</dl>
      ${list.length ? `<table class="op-table${essay ? ' op-essay' : ''}"><thead><tr><th>م</th><th>اسم الطالب</th><th>النموذج</th><th>الاختيار<small>من ${mk(max)}</small></th>${essay ? `<th>المقالي<small>من ${mk(Number(exam.essayMax))}</small></th><th>المجموع<small>من ${mk(max + Number(exam.essayMax))}</small></th>` : ''}<th>النسبة</th><th>ملاحظات</th></tr></thead><tbody>
      ${list.map(({ r, s }, i) => `<tr class="${i % 2 ? 'op-alt' : ''}${s.low ? ' op-low' : ''}"><td>${i + 1}</td><td class="op-name">${esc(r.name)}</td><td>${esc(label(r.model))}</td><td class="${essay ? '' : 'op-score'}">${mk(Number(r.score))}</td>${
        essay ? `<td>${r.essay == null ? '—' : mk(Number(r.essay))}</td><td class="op-score">${r.essay == null ? '—' : mk(Number(r.score) + Number(r.essay))}</td>` : ''}<td class="op-pct"><b>${LTR(pctText(s.pct))}</b><i><u style="width:${Math.max(0, Math.min(100, s.pct || 0))}%"></u></i></td><td class="op-note">${s.low ? '<span class="omr-plow">▼ أقل من 30%</span>' : ''}${notes(r).map(esc).join('<br>')}</td></tr>`).join('')}</tbody></table>` : ''}
      ${gone.length ? `<p class="op-missing"><b>لم تُرصد درجاتهم (${gone.length}):</b> ${gone.map(esc).join('، ')}</p>` : ''}
      ${essay && list.length ? `<p class="op-foot">${basisText(exam)}</p>` : ''}</div>`;
  });
}

// ---------- التقرير المطبوع ----------
export function reportHtml(a, { esc, exam, label, section, lowList }) {
  const lab = m => esc(label(m));
  const pages = [`<div class="omr-keypage oa-report">${brandHead('التحليل التربوي للأسئلة', { esc, exam, section })}
    <p>عدد الطلاب ${a.n} · عدد الأسئلة ${a.k}</p>
    ${warnings(a)}${tiles(a)}
    ${summary(a)}${figures(a, exam, true)}
    ${a.objectives.length ? `<h3>الإتقان حسب الهدف</h3>${objectives(a, esc)}` : ''}
    <h3>تحليل الأسئلة</h3>
    <table class="oa-ptable"><thead><tr><th>م</th><th>السؤال</th><th>الصعوبة</th><th>التمييز</th><th>الارتباط</th><th>البدائل (✓ الصحيحة)</th><th>فارغ / مزدوج</th><th>الحكم والتوصية</th></tr></thead><tbody>
    ${a.items.map(x => `<tr><td>${x.number}</td><td class="oa-r">${esc(cut(stemText(x.q), 130))}${exam.models?.length > 1 ? `<div class="oa-s">${where(x, lab)}</div>` : ''}</td><td>${fx(x.p)}<div class="oa-s">${x.band.label}</div></td><td>${LTR(fx(x.disc))}<div class="oa-s">${x.disc == null ? '' : x.discBand.label}</div></td><td>${LTR(fx(x.rpb))}</td>
      <td class="oa-r oa-popt">${x.options.map(o => `<div>${o.correct ? `<b>${LETTERS[o.index]} ${pc(o.share)} ✓</b>` : `${LETTERS[o.index]} ${pc(o.share)}${o.attractsUpper ? ' ▲' : ''}`}</div>`).join('')}</td><td>${x.blank} / ${x.double}</td>
      <td class="oa-r"><b>${VERDICT_MARK[x.verdict]} ${x.verdictLabel}</b><div class="oa-s">${x.reasons.join('؛ ')}.</div><div class="oa-s">${x.teach.join(' ')}</div></td></tr>`).join('')}</tbody></table>
    <p class="oa-s">▲ بجانب البديل: اختاره الأعلى أداءً أكثر من الأدنى.</p>
    <h3>شرح المؤشرات وطريقة الحساب</h3>${glossary()}</div>`];
  if (lowList) pages.push(`<div class="omr-keypage oa-lowpage op-page">${brandHead('الطلاب الحاصلون على أقل من 30%', { esc, exam, section })}<p>${basisText(exam)}</p>
    ${lowList.length ? `<table class="op-table"><thead><tr><th>م</th><th>الطالب</th><th>الشعبة</th><th>الدرجة</th><th>من</th><th>النسبة</th></tr></thead><tbody>${lowList.map(({ r, s }, i) => `<tr class="${i % 2 ? 'op-alt' : ''}"><td>${i + 1}</td><td class="op-name">${esc(r.name)}</td><td>${esc(r.section || '')}</td><td>${mk(s.got)}</td><td>${mk(s.max)}</td><td>${pctText(s.pct)}</td></tr>`).join('')}</tbody></table>` : '<p>لا يوجد طلاب أقل من 30%.</p>'}</div>`);
  return pages;
}
export const lowStudents = (results, exam) => results.map(r => ({ r, s: studentPct(r, exam) })).filter(x => x.s.low).sort((p, q) => p.s.pct - q.s.pct || p.r.name.localeCompare(q.r.name, 'ar'));

// ---------- Excel ----------
// [اسم الورقة، الصفوف]. الأرقام خلايا رقمية، والنصوص تُكتب نصًا (نوع s) فلا يُنفَّذ ما يبدأ بـ = صيغةً.
export function analysisSheets(a, { exam, results, label }) {
  const r2 = (x, d = 2) => (x == null || !Number.isFinite(x) ? '' : Math.round(x * 10 ** d) / 10 ** d), p1 = x => (x == null ? '' : r2(100 * x, 1)), t = a.test;
  const low = lowStudents(results, exam);
  return [
    ['ملخص الاختبار', [['المؤشر', 'القيمة'], ['الاختبار', exam.title], ['عدد الطلاب', a.n], ['عدد الأسئلة', a.k], ['الدرجة العظمى للاختيار', a.max],
      ['المتوسط', r2(t.mean)], ['الوسيط', r2(t.median)], ['الانحراف المعياري (n−1)', r2(t.sd)], ['أعلى درجة', r2(t.max)], ['أدنى درجة', r2(t.min)],
      ['متوسط الصعوبة', r2(t.meanP)], ['متوسط التمييز', r2(t.meanD)], ['متوسط الارتباط المصحّح', r2(t.meanR)], ['الثبات KR-20', r2(t.kr20)], ['الخطأ المعياري للقياس', r2(t.sem)], ['عدد الطلاب أقل من 30%', a.low],
      [], ['فئة النسبة %', 'عدد الطلاب'], ...a.bins.map((c, i) => [`${i * 10} – ${i === 9 ? 100 : `أقل من ${(i + 1) * 10}`}`, c]),
      [], ['ملاحظات', basisText(exam)], ...a.warnings.map(w => ['', w])]],
    ['تحليل الأسئلة', [['#', 'السؤال', 'الهدف', 'المواضع في النماذج', 'الصعوبة', 'مستوى الصعوبة', 'التمييز', 'مستوى التمييز', 'الارتباط المصحّح', 'أعلى 27% صواب %', 'أدنى 27% صواب %', 'فارغ', 'مزدوج', 'الحكم', 'الأسباب', 'التوصية التدريسية'],
      ...a.items.map(x => [x.number, stemText(x.q), x.q.objective || '', where(x, label), r2(x.p), x.band.label, r2(x.disc), x.discBand.label, r2(x.rpb), p1(x.upperP), p1(x.lowerP), x.blank, x.double, x.verdictLabel, x.reasons.join('؛ '), x.teach.join(' ')])]],
    ['تحليل البدائل', [['السؤال', 'البديل', 'نص البديل', 'الصحيحة', 'العدد', 'النسبة %', 'أعلى 27% %', 'أدنى 27% %', 'فاعل (5% فأكثر)', 'جذب الأعلى أداءً'],
      ...a.items.flatMap(x => x.options.map(o => [x.number, LETTERS[o.index], plainMath(String(o.text ?? '')), o.correct ? 'نعم' : '', o.count, p1(o.share), p1(o.upper), p1(o.lower), o.correct ? '' : o.functioning ? 'نعم' : 'لا', o.attractsUpper ? 'نعم' : '']))]],
    ...(a.objectives.length ? [['الأهداف', [['الهدف', 'عدد الأسئلة', 'أرقام الأسئلة', 'نسبة الإتقان %', 'القراءة', 'ملاحظة'], ...a.objectives.map(o => [o.code, o.items.length, nums(o.items), p1(o.mastery), o.label, o.few ? 'أقل من 3 أسئلة: مؤشر مبدئي' : ''])]]] : []),
    ['الطلاب دون 30%', [['الطالب', 'الشعبة', 'الدرجة', 'من', 'النسبة %', 'الأساس'], ...low.map(({ r, s }) => [r.name, r.section || '', r2(s.got), r2(s.max), Math.floor(s.pct * 10 + 1e-6) / 10, s.withEssay ? 'الاختيار والمقالي' : 'الاختيار'])]],
  ];
}
