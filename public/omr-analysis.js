// التحليل التربوي لأسئلة الاختيار من متعدد (نظرية القياس التقليدية). دوال خالصة (لا DOM) تُختبر في test/omr-analysis.test.js.
// المنهجية (الأسئلة ثنائية الدرجة ومتساوية الوزن، والنماذج كلها مجمّعة على السؤال الأصلي وبديله الأصلي):
//   الصعوبة p   = نسبة من أجاب إجابة صحيحة من كل من أدّى الاختبار (الفارغ والمزدوج خطأ، كما في الرصد).
//   التمييز D   = p في أعلى 27% − p في أدنى 27% من الدرجة الكلية (Kelley 1939).
//                 التعادل عند حد المجموعة: المتعادلون يتقاسمون المقاعد الباقية بأوزان متساوية، فحجم المجموعة ثابت
//                 والنتيجة لا تتغير بترتيب الأسماء.
//   r المصحّح   = ارتباط السؤال (0/1) بمجموع بقية الأسئلة دون السؤال نفسه (point-biserial مصحّح).
//   KR-20       = k/(k−1) × (1 − Σs²ᵢ / s²) بتباين العينة (n−1) في البسط والمقام معًا (والنتيجة نفسها بتباين المجتمع ما دام موحّدًا فيهما).
//   SEM         = s × √(1 − KR-20) بانحراف العينة، بوحدة درجة الاختبار.
//   تصنيف التمييز: Ebel & Frisbie (1991). البديل الفاعل: اختاره 5% فأكثر (Haladyna & Downing 1993).
//   نطاقات الصعوبة (0.30 و0.80) وحدود حجم العينة والأهداف أعراف عملية لا معيار واحد متفق عليه، وتُذكر كذلك في الواجهة.
import { mean, sd, pearson } from './impact-stats.js';
import { LETTERS as LET } from './omr-template.js';

export const MIN_N = 10;      // أقل من ذلك: لا تمييز ولا ثبات ولا حكم على السؤال
export const STABLE_N = 30;   // بين 10 و29: المؤشرات أولية ولا يُقترح استبعاد سؤال
export const LOW_PCT = 30;    // علامة الطالب: أقل من 30% تمامًا
export const HARD = 0.3, EASY = 0.8, FUNCTIONING = 0.05, MIN_OBJ_ITEMS = 3;

const sum = a => a.reduce((s, x) => s + x, 0);
const num = x => (Number.isFinite(x) ? x : null);
const median = a => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };

// ---------- علامة أقل من 30% ----------
// الأساس: المجموع (اختيار + مقالي) إن كان في الاختبار مقالي وأُدخلت درجته، وإلا فدرجة الاختيار من درجته.
// المقارنة بأعداد صحيحة (أربع منازل) فلا يُعدّ من نال 30% بالضبط دونها بسبب كسور الحاسب.
const int4 = x => Math.round(Number(x) * 1e4);
export function studentPct(r, exam) {
  const mcqMax = exam.items * Number(exam.mcqMark), withEssay = Number(exam.essayMax) > 0 && r.essay != null && r.essay !== '';
  const got = int4(r.score) + (withEssay ? int4(r.essay) : 0), max = int4(mcqMax) + (withEssay ? int4(exam.essayMax) : 0);
  return { withEssay, got: got / 1e4, max: max / 1e4, pct: max ? (100 * got) / max : null, low: max > 0 && got * 100 < LOW_PCT * max,
    bin: max ? Math.min(9, Math.floor((got * 10) / max)) : null };
}
// منزلة واحدة تُقتطع ولا تُقرّب: 29.97% لا تظهر «30%» بجانب علامة «أقل من 30%»
export const pctText = p => (p == null ? '—' : `${Math.floor(p * 10 + 1e-6) / 10}%`);

// ---------- مجموعتا 27% ----------
export function groupWeights(scores, k, top = true) {
  const w = scores.map(() => 0);
  let left = k;
  for (const v of [...new Set(scores)].sort((a, b) => (top ? b - a : a - b))) {
    if (left <= 0) break;
    const at = scores.flatMap((s, i) => (s === v ? [i] : [])), share = Math.min(1, left / at.length);
    for (const i of at) w[i] = share;
    left -= share * at.length;
  }
  return w;
}

export const difficultyBand = p => (p < HARD ? { key: 'hard', label: 'صعب' } : p <= EASY ? { key: 'mid', label: 'متوسط' } : { key: 'easy', label: 'سهل' });
// يُقرَّب إلى منزلتين قبل التصنيف كما تُعرض القيمة
export function discriminationBand(d) {
  if (d == null) return { key: 'na', label: 'غير محسوب' };
  const v = Math.round(d * 100) / 100;
  return v < 0 ? { key: 'neg', label: 'سالب' } : v < 0.2 ? { key: 'poor', label: 'ضعيف' } : v < 0.3 ? { key: 'marginal', label: 'حدّي' }
    : v < 0.4 ? { key: 'good', label: 'جيد' } : { key: 'high', label: 'جيد جدًا' };
}
export const reliabilityBand = r => (r == null ? null : r >= 0.8 ? 'مرتفع' : r >= 0.7 ? 'مقبول' : r >= 0.6 ? 'مقبول بحذر' : 'منخفض');
export const VERDICTS = { keep: 'يُحتفظ به', review: 'يُراجع', revise: 'يُعدّل أو يُستبعد', na: 'العينة لا تكفي للحكم' };

const pc = x => `${Math.round(100 * x)}%`;

function judge(x, n) {
  const reasons = [], teach = [];
  const chance = x.nOptions >= 2 ? 1 / x.nOptions : null, db = discriminationBand(x.disc), pr = Math.round(x.p * 100) / 100;
  const top = x.options.filter(o => !o.correct).sort((a, b) => b.share - a.share)[0];
  let verdict = 'na';
  if (n >= MIN_N) {
    if (x.miskey) { verdict = 'review'; reasons.push(`تحقق من مفتاح الإجابة أولًا: اختار الطلاب الأعلى أداءً البديل ${LET[x.miskey.index]} أكثر من الإجابة المعتمدة`); }
    else if (db.key === 'neg') { verdict = 'revise'; reasons.push('التمييز سالب: أصاب فيه الأدنى أداءً أكثر من الأعلى'); }
    else if (db.key === 'poor' && x.p > EASY) { verdict = 'review'; reasons.push(x.p === 1 ? 'أجاب عنه الجميع، فلا يفرّق بين المستويات؛ يُبقى إن كان يقيس هدفًا أساسيًا' : 'سؤال سهل، والسهل يضعف تمييزه بطبيعته؛ يُبقى إن كان يقيس هدفًا أساسيًا'); }
    else if (db.key === 'poor') { verdict = 'revise'; reasons.push('التمييز ضعيف (أقل من 0.20)'); }
    else if (db.key === 'marginal') { verdict = 'review'; reasons.push('التمييز حدّي (0.20–0.29) ويحتاج عادة إلى تحسين'); }
    else { verdict = 'keep'; reasons.push(`التمييز ${db.label}`); }
    if (x.rpb != null && x.rpb < 0 && db.key !== 'neg') { if (verdict === 'keep') verdict = 'review'; reasons.push('ارتباطه ببقية الاختبار سالب'); }
    if (verdict === 'revise' && n < STABLE_N) { verdict = 'review'; reasons.push(`حكم أولي: عدد الطلاب أقل من ${STABLE_N}، فلا يُستبعد السؤال بهذه البيانات وحدها`); }
    const pull = x.options.filter(o => o.attractsUpper && !(x.miskey && o.index === x.miskey.index));
    if (pull.length) reasons.push(`${pull.length > 1 ? 'البدائل' : 'البديل'} ${pull.map(o => LET[o.index]).join('، ')} جذب الأعلى أداءً أكثر من الأدنى: راجع صياغته`);
    const dead = x.options.filter(o => !o.correct && !o.functioning);
    if (dead.length && x.p <= 0.9) reasons.push(`${dead.length > 1 ? 'بدائل غير فاعلة' : 'بديل غير فاعل'} (${dead.map(o => LET[o.index]).join('، ')}): اختاره أقل من 5%`);
  } else reasons.push(`عدد الطلاب أقل من ${MIN_N}: تُعرض النسب دون حكم على جودة السؤال`);
  if (chance != null && pr <= Math.round(chance * 100) / 100) reasons.push(`نسبة الصواب لا تتجاوز مستوى التخمين (${pc(chance)} لـ${x.nOptions} بدائل)`);
  if (x.blank / x.n >= 0.15) reasons.push(`تركه ${pc(x.blank / x.n)} فارغًا: راجع وضوحه وكفاية وقت الاختبار`);

  if (x.miskey) teach.push('لا تبنِ عليه قرارًا تدريسيًا قبل التأكد من المفتاح.');
  else {
    if (x.p < HARD) teach.push('أعد شرح المفهوم للصف كله ثم قِسه بسؤال جديد.');
    else if (x.p < 0.5) teach.push('خصص مراجعة للمفهوم مع أمثلة محلولة.');
    else if (x.p <= EASY) teach.push('يكفي تدريب إضافي لمن أخطأ فيه.');
    else teach.push('أتقنه معظم الطلاب؛ لا يحتاج إلى إعادة شرح.');
    if (top && top.count >= 2 && top.share >= 0.2) teach.push(`ناقش الخطأ الشائع في البديل ${LET[top.index]} (اختاره ${pc(top.share)}).`);
  }
  return { verdict, verdictLabel: VERDICTS[verdict], reasons, teach };
}

/**
 * @param {{exam, questions, results}} data ناتج omr_results
 * @param results الدرجات المطلوب تحليلها (مثل شعبة واحدة)؛ كل الدرجات إن لم تُمرَّر
 */
export function analyzeExam(data, results = data.results) {
  const qs = data.questions, k = qs.length, n = results.length, mark = Number(data.exam.mcqMark);
  const out = { n, k, max: k * mark, warnings: [], items: [], objectives: [] };
  if (!n || !k) return out;
  const maps = results.map(r => new Map((r.items || []).map(it => [it[0], it])));
  const X = maps.map(m => qs.map(q => (m.get(q.id)?.[2] ? 1 : 0)));
  const totals = X.map(sum);
  const g = Math.max(1, Math.round(n * 0.27)), spread = new Set(totals).size > 1;
  const wU = groupWeights(totals, g, true), wL = groupWeights(totals, g, false);
  const canD = n >= MIN_N && spread;
  const share = (w, col) => sum(col.map((v, i) => v * w[i])) / g;

  out.groupSize = g;
  out.items = qs.map((q, j) => {
    const col = X.map(r => r[j]), opts = q.options || [];
    // الفارغ والمزدوج كلاهما بلا بديل في بنود النتيجة؛ يفرّق بينهما سجل القراءة: 0 فارغ، −1 أكثر من تظليل
    const kind = results.map((r, i) => {
      const ch = maps[i].get(q.id)?.[1];
      if (ch != null) return ch;
      const raw = r.answers?.[(q.positions?.[r.model] || 0) - 1];
      return raw === 0 ? 'blank' : raw === -1 ? 'double' : 'other';
    });
    const count = v => kind.filter(z => z === v).length;
    const options = opts.map((text, o) => {
      const c = kind.map(z => (z === o ? 1 : 0)), correct = o === q.correct, cnt = sum(c);
      const upper = canD ? share(wU, c) : null, lower = canD ? share(wL, c) : null;
      return { index: o, text, correct, count: cnt, share: cnt / n, upper, lower, functioning: correct || cnt / n >= FUNCTIONING,
        // فرق طالب واحد على الأقل، فلا تُرفع العلامة لكسر ناتج من تقاسم المتعادلين
        attractsUpper: !correct && canD && cnt / n >= FUNCTIONING && (upper - lower) * g >= 1 - 1e-9 };
    });
    const p = mean(col), disc = canD ? share(wU, col) - share(wL, col) : null;
    const rpb = canD ? num(pearson(col, totals.map((t, i) => t - col[i]))) : null;
    const key = options.find(o => o.correct);
    const miskey = canD && key ? options.filter(o => o.attractsUpper && o.upper > key.upper + 1e-9 && o.count >= 3).sort((a, b) => b.upper - a.upper)[0] || null : null;
    const item = { number: j + 1, q, n, correct: sum(col), p, band: difficultyBand(p), disc, discBand: discriminationBand(disc), rpb, options, nOptions: opts.length,
      upperP: canD ? share(wU, col) : null, lowerP: canD ? share(wL, col) : null, blank: count('blank'), double: count('double'), other: count('other'), miskey,
      optimal: opts.length >= 2 ? (1 + 1 / opts.length) / 2 : null };
    return Object.assign(item, judge(item, n));
  });

  const scores = results.map(r => Number(r.score)), s2 = n > 1 ? sd(totals) ** 2 : 0;
  const sdMarks = n > 1 ? sd(scores) : null;
  const kr = n >= MIN_N && k >= 2 && s2 > 0 ? (k / (k - 1)) * (1 - sum(qs.map((_, j) => sd(X.map(r => r[j])) ** 2)) / s2) : null;
  const discs = out.items.map(x => x.disc).filter(d => d != null), rs = out.items.map(x => x.rpb).filter(d => d != null);
  out.test = { mean: mean(scores), median: median(scores), sd: sdMarks, min: Math.min(...scores), max: Math.max(...scores),
    kr20: kr, reliability: reliabilityBand(kr), sem: kr != null && kr >= 0 ? sdMarks * Math.sqrt(1 - Math.min(1, kr)) : null,
    meanP: mean(out.items.map(x => x.p)), meanD: discs.length ? mean(discs) : null, meanR: rs.length ? mean(rs) : null };
  const pcts = results.map(r => studentPct(r, data.exam));
  out.bins = Array.from({ length: 10 }, (_, b) => pcts.filter(x => x.bin === b).length);
  out.low = pcts.filter(x => x.low).length;
  out.verdicts = Object.fromEntries(Object.keys(VERDICTS).map(v => [v, out.items.filter(x => x.verdict === v).map(x => x.number)]));

  const codes = [...new Set(qs.map(q => q.objective).filter(Boolean))];
  out.objectives = codes.map(code => {
    const its = out.items.filter(x => x.q.objective === code), m = mean(its.map(x => x.p));
    return { code, items: its.map(x => x.number), mastery: m, few: its.length < MIN_OBJ_ITEMS, label: m >= 0.8 ? 'متقن' : m >= 0.5 ? 'إتقان جزئي' : 'يحتاج إلى إعادة تدريس' };
  }).sort((a, b) => a.mastery - b.mastery);

  if (n < MIN_N) out.warnings.push(`عدد الطلاب ${n} فقط. يلزم ${MIN_N} على الأقل لحساب التمييز والثبات، فتُعرض النسب والرسوم الوصفية دون حكم على جودة الأسئلة.`);
  else if (n < STABLE_N) out.warnings.push(`عدد الطلاب ${n} (أقل من ${STABLE_N}): مؤشرات التمييز والثبات أولية وقد تتغير كثيرًا مع دفعة أخرى، فلا يُستبعد سؤال بناءً عليها وحدها.`);
  if (n >= MIN_N && !spread) out.warnings.push('درجات الطلاب كلها متساوية، فلا يمكن حساب التمييز ولا الثبات.');
  if (k < 10) out.warnings.push(`عدد الأسئلة ${k}: الاختبار القصير ينخفض ثباته بطبيعته.`);
  if (kr != null && kr < 0) out.warnings.push('معامل الثبات سالب: الأسئلة لا تتسق في قياس شيء واحد، أو في المفتاح خطأ، أو العينة صغيرة.');
  return out;
}
