# أدوات توليد أسئلة «نسمو»: تنسيق الأرقام والوحدات، وبناء سؤال اختيار من متعدد ثنائي اللغة.
# كل قيمة رقمية تُحسب هنا (لا تُكتب يدويًا)، والبدائل الخاطئة مبنية على أخطاء شائعة لكل منها سبب.
import json, math, os, random, re

SUP = str.maketrans('0123456789-+', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺')
SUB_BACK = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺', '0123456789-+')
NA = 6e23
# الكتل المولية التقريبية المستعملة في المرجع
M = dict(H=1, He=4, Li=7, C=12, N=14, O=16, Na=23, Mg=24, Al=27, S=32, Cl=35.5, Ar=40, Ca=40, Fe=56, Cu=63.5, Br=80, Ba=137.3, Hg=200.6)
BOOK = 'How to Get an A in Chemistry? (Villányi)'

def sig(x, n=3):
    """تقريب إلى n أرقام معنوية نصًا (دون صيغة علمية)."""
    if x == 0: return '0'
    from decimal import Decimal, ROUND_HALF_UP
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    q = Decimal(1).scaleb(-d)
    v = Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP)
    if abs(v) >= Decimal(10) ** (n - d):  # 9.9996 → 10.0 لا 10.00
        d -= 1; v = v.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return f'{v:f}' if d > 0 else str(int(v))

def sci(x, n=3):
    """صيغة علمية: 2.25×10²³ (أو رقم عادي إن كان بين 0.01 و 10000)."""
    if 0.01 <= abs(x) < 1e4: return sig(x, n)
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if m >= 10: m /= 10; e += 1
    return f'{sig(m, n)}×10{str(e).translate(SUP)}'

def u(x, unit, n=3, force_sci=False):
    v = sci(x, n) if (force_sci or not (0.01 <= abs(x) < 1e4)) else sig(x, n)
    return f'{v} {unit}'.strip()

def esc_pct(s):
    """داخل $…$ تكون % تعليقًا في LaTeX/KaTeX، فتُكتب \\%."""
    return re.sub(r'\$[^$]+\$', lambda m: re.sub(r'(?<!\\)%', r'\\%', m.group()), s)

def Q(ar, en, correct, wrong, expl, level='تطبيق', diff='متوسط', ref='', kind='حساب', shuffle_seed=None, images=None, stimulus=None, order='shuffle'):
    """correct: نص البديل الصحيح؛ wrong: [(نص، سبب الخطأ)] ثلاثة."""
    assert len(wrong) == 3, ar
    opts = [(correct, '')] + list(wrong)
    texts = [o[0] for o in opts]
    assert len(set(texts)) == 4, ('بدائل متطابقة', texts, ar)
    if order == 'asc':  # بدائل رقمية مرتبة تصاعديًا حسب أول رقم فيها
        num = lambda t: float(re.search(r'-?\d+(?:\.\d+)?', t.replace('×10', 'e').translate(SUB_BACK)).group())
        opts.sort(key=lambda o: num(o[0]))
    else:
        rnd = random.Random(shuffle_seed if shuffle_seed is not None else ar)
        rnd.shuffle(opts)
    ar, en, expl = esc_pct(ar), esc_pct(en), esc_pct(expl)
    q = {
        'stem': f'{ar}\n\n{en}',
        'options': [o[0] for o in opts],
        'correct_index': [o[0] for o in opts].index(correct),
        'explanation': expl,
        'distractor_notes': [o[1] for o in opts],
        'thinking_level': level,
        'difficulty': diff,
        'question_kind': kind,
        'source_ref': f'{BOOK} · {ref}' if ref else BOOK,
    }
    if images: q['images'] = images
    if stimulus: q['stimulus'] = stimulus
    return q

def write(path, lesson_ar, questions, source=BOOK):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf8') as f:
        json.dump({'meta': {'source': source + ' — ترجمة وتكييف', 'lesson': lesson_ar}, 'questions': questions}, f, ensure_ascii=False, indent=1)
    print(path, len(questions))

# ---- أدوات مشتركة للدفعات اللاحقة ----
def latex(x, n=3):
    """رقم بصيغة LaTeX داخل $…$: 2.25\\times10^{23}."""
    s = sci(x, n)
    if '×10' in s:
        m, e = s.split('×10'); e = e.translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-'))
        return f'{m}\\times10^{{{e}}}'
    return s

def NQ(ref, ar, en, ans, unit, wrong, expl, level='تطبيق', diff='متوسط', kind='حساب', images=None):
    """سؤال رقمي: ans و wrong قيم تُنسق بالوحدة (unit=None: نصوص جاهزة)."""
    f = (lambda v: u(v, unit)) if unit is not None else (lambda v: v)
    return Q(ar, en, f(ans), [(f(v), n) for v, n in wrong], expl, level=level, diff=diff, ref=ref, kind=kind, images=images)

def choice(ref, ar, en, correct, wrong, expl, level='تحليل', diff='متوسط', kind='استنتاج', images=None):
    return Q(ar, en, correct, wrong, expl, level=level, diff=diff, ref=ref, kind=kind, images=images)


# ---- السؤال المطوَّر (الدفعة 3 فصاعدًا): قصة + مطلوب + خطوات حل مرقمة ----
STEP = '①②③④⑤⑥⑦⑧⑨'
def XQ(ref, story, ask, correct, wrong, steps, level='تحليل', diff='صعب', kind='حساب', images=None, stimulus=None, order='shuffle', note=''):
    """story/ask: (عربي، إنجليزي). steps: خطوات الحل بالعربية (مع $…$). stimulus: {'headers': [...], 'rows': [[...]]}."""
    ar = f'{story[0]} {ask[0]}'.strip(); en = f'{story[1]} {ask[1]}'.strip()
    expl = ' '.join(f'{STEP[i]} {s}' for i, s in enumerate(steps)) + (f' {note}' if note else '')
    return Q(ar, en, correct, wrong, expl, level=level, diff=diff, ref=ref, kind=kind, images=images, stimulus=stimulus, order=order)

def MQ(ref, story, ask, parts, wrongs, steps, **kw):
    """سؤال متعدد الأجزاء: parts الأجزاء الصحيحة؛ wrongs: (رقم الجزء، القيمة الخاطئة، الملاحظة) — يُستبدل جزء واحد في كل مموّه."""
    J = lambda xs: ' · '.join(xs)
    W = []
    for i, v, n in wrongs:
        q = list(parts); q[i] = v; W.append((J(q), n))
    assert len({J(parts)} | {w for w, _ in W}) == 4, (ref, parts, W)
    return XQ(ref, story, ask, J(parts), W, steps, **kw)
