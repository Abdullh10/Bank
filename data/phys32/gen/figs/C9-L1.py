import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 9-1 (النواة) — الأهداف P32-C9-L1-O01..O10.
# قراءة الفصل 9 (ص 254–258): Z وA قائمان، رموز العناصر قائمة بأعداد علوية وسفلية يسارية، والطاقة E = mc² مائلة؛
# منحنى طاقة الربط لكل نيوكليون كالشكل 9-2 (ص 257): المحور الرأسي سالب من 0 إلى −10 MeV، وأدنى نقطة قرب ⁵⁶Fe.
# في نماذج الأنوية: البروتون أحمر والنيوترون رمادي كالشكل 9-1 (ص 254). قوى: أزرق C_FORCE.
import math

P_RED = '#d2442f'; N_GREY = '#c9ccd1'; P_EDGE = '#8e2a1c'; N_EDGE = '#7d838c'; HILITE = '#f2b705'

def ball(x, y, kind, r=12, edge=None):
    f, e = (P_RED, P_EDGE) if kind == 'p' else (N_GREY, N_EDGE)
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{edge or e}" stroke-width="{3 if edge else 1.4}"/>'

def hexpos(n, r, gap=1.5):
    """n مواقع متراصة سداسيًا (حلقات حول المركز) بلا تداخل، مرتبة من الأقرب للمركز."""
    d = 2 * r + gap; pts = []
    for i in range(-8, 9):
        for j in range(-8, 9):
            x = d * (i + j / 2); y = d * j * math.sqrt(3) / 2; pts.append((x, y))
    pts.sort(key=lambda p: (round(math.hypot(*p), 3), math.atan2(p[1], p[0])))
    return pts[:n]

def nucleus(cx, cy, order, r=12):
    """order: سلسلة من 'p' و'n' بترتيب المواقع من المركز للخارج."""
    return ''.join(ball(cx + x, cy + y, k, r) for (x, y), k in zip(hexpos(len(order), r), order))

def legend(x, y):
    return (ball(x, y, 'p', 9) + T(x - 16, y + 5, 'بروتون', 14, 'end') +
            ball(x - 95, y, 'n', 9) + T(x - 111, y + 5, 'نيوترون', 14, 'end'))

def iso(x, y, num, sym, size=15):
    """رمز نويدة بعدد كتلي علوي يساري (نصان منفصلان كي لا يتأثرا باتجاه النص)."""
    return T(x, y - size * 0.42, num, int(size * 0.72), 'start') + T(x + len(num) * size * 0.37 + 1, y, sym, size, 'start')

# ---------- منحنى طاقة الربط لكل نيوكليون (كالشكل 9-2) ----------
BE = [(2, -1.11), (3, -2.57), (4, -7.07), (6, -5.33), (7, -5.61), (9, -6.46), (10, -6.48), (11, -6.93), (12, -7.68),
      (14, -7.48), (16, -7.98), (19, -7.78), (20, -8.03), (24, -8.26), (28, -8.45), (32, -8.49), (40, -8.55), (48, -8.67),
      (56, -8.79), (62, -8.79), (75, -8.70), (90, -8.71), (107, -8.55), (120, -8.50), (138, -8.39), (160, -8.21),
      (184, -8.01), (197, -7.92), (208, -7.87), (238, -7.57)]
DOTS = [p for p in BE if p[0] in (2, 4, 12, 16, 56, 90, 120, 160, 208, 238)]

def be_curve(name, marks_letters=None, iso_labels=True, w=620, h=420):
    X, Y = graph(name, [{'pts': BE, 'color': BLUE, 'w': 2.6}], (0, 240), (-10, 0),
                 'عدد النيوكليونات A', 'معدل طاقة الربط لكل نيوكليون (MeV)', 20, 1, w=w, h=h)
    # أعيد الرسم مع الإضافات (graph يحفظ ثم نعيد الحفظ بالإضافات)
    extra = ''.join(DOT(X(a), Y(e), 3.2, INK) for a, e in DOTS if not marks_letters)
    if iso_labels:
        for a, e, num, sym, lx, ly in [(4, -7.07, '4', 'He', 26, -6.3), (12, -7.68, '12', 'C', 24, -9.45), (16, -7.98, '16', 'O', 40, -7.3), (56, -8.79, '56', 'Fe', 66, -9.5)]:
            extra += L(X(a), Y(e), X(lx) - 2, Y(ly) - 4, MUTED, 1) + iso(X(lx), Y(ly), num, sym)
    if marks_letters:
        for a, e, t, dx, dy in marks_letters:
            extra += DOT(X(a), Y(e), 5.5, INK, '#fff') + T(X(a) + dx, Y(e) + dy, t, 17, 'middle', INK, 'bold', True)
    graph(name, [{'pts': BE, 'color': BLUE, 'w': 2.6}], (0, 240), (-10, 0),
          'عدد النيوكليونات A', 'معدل طاقة الربط لكل نيوكليون (MeV)', 20, 1, w=w, h=h, extra=extra)

be_curve('c9l1-be-curve.svg')
be_curve('c9l1-be-curve-pqrs.svg', iso_labels=False,
         marks_letters=[(2, -1.11, 'P', 16, -6), (56, -8.79, 'Q', 0, 26), (120, -8.50, 'S', 0, 26), (238, -7.57, 'R', -4, 26)])

# ---------- نماذج أنوية (كالشكل 9-1) لثلاث نويدات ----------
def models3(name, specs, w=600, h=230):
    b = ''; cxs = [w * 5 / 6, w / 2, w / 6]
    for (lab, order), cx in zip(specs, cxs):
        b += nucleus(cx, 95, order, 13) + T(cx, 185, lab, 16, weight='bold')
    b += legend(w - 30, 215)
    save(name, svg(w, h + 10, b))

models3('c9l1-o01-models.svg', [('(1)', 'pnpnpn'), ('(2)', 'pnpnpnn'), ('(3)', 'pnpnppn')])

# نواة واحدة لعدّ مكوناتها (O02): 5 بروتونات و6 نيوترونات
def model1(name, order, w=340, h=250):
    b = nucleus(w / 2, 105, order, 15) + legend(w - 40, 225)
    save(name, svg(w, h, b))

model1('c9l1-o02-nucleus.svg', 'pnpnnpnpnpn')

# ---------- طيف الكتلة للنيون (O10) ----------
def ne_spectrum(name, w=520, h=330):
    X, Y = graph(name, [], (18, 24), (0, 100), 'الكتلة (u)', 'النسبة المئوية لعدد الذرات (%)', 1, 20, w=w, h=h)
    ex = ''
    for m, pct in [(20, 91), (22, 9)]:
        ex += f'<rect x="{X(m) - 14:.1f}" y="{Y(pct):.1f}" width="28" height="{Y(0) - Y(pct):.1f}" fill="{BLUE}" stroke="{INK}" stroke-width="1.2"/>'
        ex += T(X(m), Y(pct) - 8, f'{pct}%', 14, weight='bold')
    graph(name, [], (18, 24), (0, 100), 'الكتلة (u)', 'النسبة المئوية لعدد الذرات (%)', 1, 20, w=w, h=h, extra=ex)

ne_spectrum('c9l1-o10-ne-spectrum.svg')

# ---------- مخطط الطاقة: نيوكليونات منفصلة ونواة (O06) ----------
def energy_diagram(name, w=520, h=320):
    b = ARROW(70, 290, 70, 22, INK, 2) + T(36, 160, 'الطاقة', 15, rotate=-90)
    y0, y1 = 70, 240
    b += L(70, y0, 470, y0, INK, 2.4) + T(62, y0 + 5, '0', 15, 'end')
    for k, kind in enumerate('pnpn'):
        b += ball(290 + k * 34, y0 - 22, kind, 11)
    b += T(250, y0 - 16, 'نيوكليونات منفصلة ومتباعدة', 14, 'end')
    b += L(70, y1, 470, y1, INK, 2.4)
    b += nucleus(330, y1 - 26, 'pnnp', 11)
    b += T(250, y1 - 12, 'النواة', 15, 'end')
    b += ARROW(180, (y0 + y1) / 2, 180, y0 + 4, MUTED, 1.8) + ARROW(180, (y0 + y1) / 2, 180, y1 - 4, MUTED, 1.8)
    b += T(205, (y0 + y1) / 2 + 6, '؟', 22, weight='bold')
    b += legend(470, 300)
    save(name, svg(w, h + 10, b))

energy_diagram('c9l1-o06-energy.svg')

# ---------- عمودا الكتلة: مجموع كتل النيوكليونات وكتلة النواة (O06) ----------
def mass_bars(name, w=540, h=330):
    """محور الكتلة يبدأ من 3.990 u (مكسور) كي يظهر الفرق الصغير."""
    base = 280; m0 = 3.990; sc = 200 / (4.031882 - m0)
    b = L(40, base, 500, base, INK, 2)
    for x, val, lab, fill in [(150, 4.031882, 'مجموع كتل بروتونين ونيوترونين منفصلة', N_GREY), (370, 4.002603, 'كتلة نواة الهيليوم', '#f0c9c1')]:
        hgt = (val - m0) * sc
        b += f'<rect x="{x - 45}" y="{base - hgt:.1f}" width="90" height="{hgt:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
        # علامة كسر المحور عند قاعدة العمود
        b += f'<path d="M {x - 52} {base - 14} l 104 -8 M {x - 52} {base - 6} l 104 -8" stroke="#fff" stroke-width="5"/>'
        b += f'<path d="M {x - 52} {base - 14} l 104 -8 M {x - 52} {base - 6} l 104 -8" stroke="{INK}" stroke-width="1.2"/>'
        b += T(x, base - hgt - 10, f'{val:.6f} u', 15, weight='bold') + T(x, base + 22, lab, 13.5)
    top = base - (4.031882 - m0) * sc; low = base - (4.002603 - m0) * sc
    b += L(195, top, 480, top, MUTED, 1.3, '5 4') + L(415, low, 480, low, MUTED, 1.3, '5 4')
    b += ARROW(470, (top + low) / 2, 470, top + 2, INK, 1.6, 8) + ARROW(470, (top + low) / 2, 470, low - 2, INK, 1.6, 8)
    b += T(484, (top + low) / 2 + 7, '؟', 20, 'start', weight='bold')
    b += T(270, 328, 'المحور الرأسي مكسور: لا يبدأ من الصفر', 12.5, color=MUTED)
    save(name, svg(w, h + 14, b))

mass_bars('c9l1-o06-massbars.svg')

# ---------- القوى بين بروتونين متجاورين في النواة (O04) ----------
def two_protons(name, w=520, h=252):
    cy = 115; x1, x2 = 228, 292
    b = f'<circle cx="260" cy="{cy}" r="98" fill="#f7f3ea" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="6 5"/>'
    b += ball(x1, cy, 'p', 30) + ball(x2, cy, 'p', 30) + T(x1, cy + 6, 'p', 18, color='#fff', weight='bold', italic=False) + T(x2, cy + 6, 'p', 18, color='#fff', weight='bold', italic=False)
    # القوتان المؤثرتان في البروتون الأيسر فقط، تبدأ كل منهما من البروتون: (1) قصيرة نحو اليسار، (2) أطول نحو اليمين
    b += ARROW(x1 - 30, cy, x1 - 95, cy, C_FORCE, 3) + T(x1 - 104, cy + 6, '(1)', 15, 'end', C_FORCE, 'bold')
    b += L(x1, cy + 30, x1, cy + 46, C_FORCE, 2) + ARROW(x1, cy + 46, x1 + 150, cy + 46, C_FORCE, 3) + T(x1 + 160, cy + 52, '(2)', 15, 'start', C_FORCE, 'bold')
    b += T(260, h - 8, 'القوتان المؤثرتان في البروتون الأيسر', 14)
    save(name, svg(w, h, b))

two_protons('c9l1-o04-forces.svg')

# ---------- نواة ثقيلة: بروتونان متباعدان وبروتون ملاصق لنيوترون (O04) ----------
def heavy_nucleus(name, w=440, h=330):
    cx, cy, r = 210, 150, 11
    pos = hexpos(91, r, 1.0)
    order = ''.join('p' if (k * 7) % 5 in (0, 2) else 'n' for k in range(91))
    b = ''
    far = max(pos, key=lambda p: p[0]); near = min(pos, key=lambda p: p[0])
    for (x, y), k in zip(pos, order):
        if (x, y) == far or (x, y) == near: k = 'p'
        b += ball(cx + x, cy + y, k, r)
    # تمييز البروتونين المتباعدين
    for (x, y), lab, dx in [(near, '1', -26), (far, '2', 26)]:
        b += ball(cx + x, cy + y, 'p', r, HILITE) + T(cx + x + dx, cy + y + 6, lab, 17, weight='bold')
    b += L(cx + near[0], cy + 128, cx + far[0], cy + 128, INK, 1.4) + L(cx + near[0], cy + 120, cx + near[0], cy + 136, INK, 1.4) + L(cx + far[0], cy + 120, cx + far[0], cy + 136, INK, 1.4)
    b += T(cx, cy + 150, '≈ 10^{−14} m', 14) + legend(w - 20, 312)
    save(name, svg(w, h + 14, b))

heavy_nucleus('c9l1-o04-heavy.svg')
