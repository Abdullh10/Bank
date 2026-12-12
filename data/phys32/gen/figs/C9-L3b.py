import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 9-3 وحدات بناء المادة — الجزء b (الأهداف O10–O18).
# كالكتاب: الكواركات كرات (العلوي u أصفر، والسفلي d أخضر) والرموز قائمة (u، d، e، W، Z، p، n)، وضديد الكوارك بخط فوقه
# (الشكل 9-16 ص272)؛ أشعة جاما خطوط متموجة حمراء (الشكل 9-15)؛ اضمحلال بيتا بنموذج الكوارك كالشكل 9-18 (ص276)؛
# المجال المغناطيسي أخضر (× داخل الصفحة)؛ مسارات حجرة الفقاعة كالشكل 9-17 والاختبار المقنن 9 (ص286)؛
# أنبوب جايجر–مولر كما يصفه النص (ص271، ص278)؛ بيانات مختبر «استكشاف الإشعاع» (ص278–279).
import math

U_FILL = '#f7c948'; U_EDGE = '#d39b12'; D_FILL = '#4caf6e'; D_EDGE = '#2e7d4a'; Q_FILL = '#d5d9e0'; Q_EDGE = '#8a93a3'
GAMMA = '#c0392b'; FIELD = '#1f7a4d'; W_FILL = '#c2477f'


def C(name, w, h, body): save(name, svg(w, h, body))


def quark(x, y, kind, charge=None, r=30, anti=False):
    """كرة كوارك: kind = 'u' أو 'd' أو '?'. anti يرسم خطًّا فوق الحرف (ضديد الكوارك). charge نص الشحنة أسفل الحرف."""
    fill, edge = {'u': (U_FILL, U_EDGE), 'd': (D_FILL, D_EDGE)}.get(kind, (Q_FILL, Q_EDGE))
    b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
    ty = y - 2 if charge else y + 8
    b += T(x, ty, kind, 24 if kind != '?' else 26, color=INK)
    if anti: b += L(x - 7, ty - 19, x + 7, ty - 19, INK, 2)
    if charge: b += T(x, y + 20, charge, 13, color=INK)
    return b


def wavy(x1, y1, x2, y2, color=GAMMA, amp=7, waves=4, w=2.4, head=True):
    ux, uy = x2 - x1, y2 - y1; d = math.hypot(ux, uy); ux, uy = ux / d, uy / d; nx, ny = -uy, ux
    pts = []
    n = 80; dd = d - (12 if head else 0)
    for k in range(n + 1):
        s = dd * k / n; a = amp * math.sin(2 * math.pi * waves * k / n)
        pts.append(f'{x1 + ux * s + nx * a:.1f},{y1 + uy * s + ny * a:.1f}')
    b = f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{w}"/>'
    if head: b += ARROW(x1 + ux * (dd - 2), y1 + uy * (dd - 2), x2, y2, color, w, 11)
    return b


def field_x(x0, y0, x1, y1, step=46):
    b = ''
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            b += L(x - 5, y - 5, x + 5, y + 5, FIELD, 1.6) + L(x - 5, y + 5, x + 5, y - 5, FIELD, 1.6); x += step
        y += step
    return b


def spiral(cx, cy, r0, turns, ccw, start_ang, shrink=0.55, color=INK, w=2.2):
    """حلزون يبدأ من نقطة على دائرة نصف قطرها r0 ويتناقص نصف قطره (فقد الطاقة). ccw: عكس عقارب الساعة على الشاشة."""
    pts = []; n = int(140 * turns)
    for k in range(n + 1):
        t = k / n; ang = start_ang + (1 if ccw else -1) * 2 * math.pi * turns * t
        r = r0 * (1 - shrink * t)
        pts.append(f'{cx + r * math.cos(ang):.1f},{cy - r * math.sin(ang):.1f}')
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'


# ───────────────────────── O10 تركيب البروتون والنيوترون
def o10():
    b = quark(150, 70, 'u') + quark(115, 125, 'd') + quark(185, 125, 'd')
    C('c9l3-o10-udd.svg', 300, 180, b)
    b = quark(150, 72, 'u', '+2/3 e', r=34) + quark(108, 132, 'd', '−1/3 e', r=34) + quark(192, 132, '?', r=34)
    C('c9l3-o10-missing.svg', 300, 190, b)
    b = quark(130, 70, 'u') + quark(95, 125, 'u') + quark(165, 125, 'd') + T(130, 185, 'الجسيم X', 16, weight='bold')
    b += quark(370, 70, 'u') + quark(335, 125, 'd') + quark(405, 125, 'd') + T(370, 185, 'الجسيم Y', 16, weight='bold')
    C('c9l3-o10-xy.svg', 500, 205, b)


# ───────────────────────── O11 الفناء
def o11():
    # تصادم وجهًا لوجه بطاقة حركية مهملة: الزخم الكلي صفر، فيخرج شعاعا جاما في اتجاهين متعاكسين
    cx, cy = 210, 135
    b = ARROW(30, cy, cx - 12, cy, INK, 2.4) + T(40, cy - 14, 'e^−', 20) + ARROW(390, cy, cx + 12, cy, INK, 2.4) + T(380, cy - 14, 'e^+', 20)
    b += DOT(cx, cy, 5) + wavy(cx + 8, cy - 8, cx + 120, cy - 110) + wavy(cx - 8, cy + 8, cx - 120, cy + 110)
    b += T(cx + 138, cy - 112, 'γ', 22, 'start', GAMMA) + T(cx - 138, cy + 124, 'γ', 22, 'end', GAMMA)
    C('c9l3-o11-annih.svg', 420, 270, b)
    # الاتجاهات تحقق حفظ الزخم لزوج ساكن (المجموع المتجه للزخوم صفر): 250 keV عند 62.3°، و410 keV عند −57.2°، و360 keV عند 160°
    cx, cy = 230, 150
    def ray(e, ang, L):
        a = math.radians(ang); return cx + 10 * math.cos(a), cy - 10 * math.sin(a), cx + L * math.cos(a), cy - L * math.sin(a)
    b = DOT(cx, cy, 6) + T(cx - 16, cy + 30, 'موقع الفناء', 14, 'end')
    x1, y1, x2, y2 = ray(250, 62.3, 120); b += wavy(x1, y1, x2, y2, waves=3) + T(x2 + 10, y2 + 4, '250 keV', 16, 'start')
    x1, y1, x2, y2 = ray(410, -57.2, 125); b += wavy(x1, y1, x2, y2, waves=3) + T(x2 + 10, y2 + 12, '410 keV', 16, 'start')
    x1, y1, x2, y2 = ray(360, 160, 160); b += wavy(x1, y1, x2, y2, waves=4) + T(x2 - 8, y2 - 10, '?', 22, 'end', GAMMA, weight='bold')
    C('c9l3-o11-three.svg', 420, 300, b)


# ───────────────────────── O12 إنتاج الزوج في حجرة الفقاعة
def o12():
    W, H = 440, 380
    b = field_x(30, 30, 420, 360)
    vx, vy = 220, 230
    b += L(vx, 368, vx, vy + 6, MUTED, 2, '7 6') + T(vx + 10, 355, 'γ', 20, 'start', GAMMA)
    # المسار 1 ينحني يمينًا (مع عقارب الساعة)، والمسار 2 ينحني يسارًا (عكس عقارب الساعة)
    b += spiral(vx + 70, vy, 70, 2.3, False, math.pi, 0.75, '#1f5fa8', 2.4) + spiral(vx - 70, vy, 70, 2.3, True, 0, 0.75, '#b03a2e', 2.4)
    b += DOT(vx, vy, 4) + T(vx + 152, vy - 70, '1', 20, weight='bold', color='#1f5fa8') + T(vx - 152, vy - 70, '2', 20, weight='bold', color='#b03a2e')
    b += f'<rect x="236" y="8" width="198" height="30" fill="#fff" stroke="{GRID}"/>' + T(335, 29, 'المجال المغناطيسي داخل الصفحة', 13, color=FIELD)
    C('c9l3-o12-pair.svg', W, H, b)


# ───────────────────────── O13 اضمحلال بيتا بنموذج الكوارك (كالشكل 9-18)
def _baryon(x, y, ks, r=19):
    pos = [(x, y - 16), (x - 17, y + 12), (x + 17, y + 12)]
    return ''.join(quark(px, py, k, r=r) for (px, py), k in zip(pos, ks))


def _boson(x, y, label, fill=W_FILL):
    return f'<circle cx="{x}" cy="{y}" r="20" fill="{fill}" stroke="#7a2350" stroke-width="2"/>' + T(x, y + 6, label, 17, color='#fff', weight='bold')


def o13():
    W, H = 640, 250; y = 140
    b = _baryon(70, y, ['d', 'u', 'd']) + ARROW(110, y, 160, y, MUTED, 6, 16)
    b += _baryon(210, y, ['d', 'u', 'u']) + L(232, y - 28, 266, y - 62, INK, 2) + _boson(282, y - 78, 'W^−') + ARROW(298, y - 94, 322, y - 118, INK, 2)
    b += T(330, y + 6, 'ثم', 15)
    b += _boson(400, y, 'W^−') + ARROW(430, y, 470, y, MUTED, 6, 16)
    b += ARROW(490, y - 8, 600, y - 75, INK, 2) + T(612, y - 78, 'e^−', 18, 'start')
    b += ARROW(490, y + 8, 600, y + 75, INK, 2) + T(612, y + 92, 'ν', 19, 'start', italic=True) + L(612, y + 75, 622, y + 75, INK, 1.6)
    C('c9l3-o13-beta.svg', W, H, b)
    W, H = 520, 200; y = 105
    b = _baryon(80, y, ['u', 'u', 'd']) + T(80, y + 62, 'قبل', 15) + ARROW(125, y, 185, y, MUTED, 6, 16)
    b += _baryon(240, y, ['u', 'd', 'd']) + T(240, y + 62, 'بعد', 15) + ARROW(262, y - 25, 330, y - 75, INK, 2) + _boson(345, y - 80, 'W^+')
    b += ARROW(368, y - 80, 470, y - 80, MUTED, 4, 12) + T(480, y - 74, '?', 22, 'start', weight='bold')
    C('c9l3-o13-betaplus.svg', W, H, b)


# ───────────────────────── O14 عائلات الكواركات واللبتونات (من الجدول 9-3)
def o14():
    W, H = 560, 330
    cols = [('العائلة الأولى', [('u', '2.3 MeV/c²'), ('d', '4.8 MeV/c²'), ('e', '0.511 MeV/c²')]),
            ('العائلة الثانية', [('c', '1.275 GeV/c²'), ('s', '95 MeV/c²'), ('μ', '105.7 MeV/c²')]),
            ('العائلة الثالثة', [('t', '173.07 GeV/c²'), ('b', '4.18 GeV/c²'), ('τ', '1.777 GeV/c²')])]
    b = ''
    for i, (title, items) in enumerate(cols):
        x = 455 - i * 165
        b += T(x, 30, title, 15, weight='bold')
        for j, (sym, m) in enumerate(items):
            yy = 50 + j * 92; lep = j == 2
            b += f'<rect x="{x - 72}" y="{yy}" width="144" height="80" rx="8" fill="{"#dff0e3" if lep else "#fbe3cc"}" stroke="{"#5aa06e" if lep else "#d9955a"}" stroke-width="1.6"/>'
            b += T(x, yy + 34, sym, 24) + T(x, yy + 64, m, 13, color=MUTED)
    b += T(30, 140, 'كواركات', 14, rotate=-90) + T(30, 280, 'لبتونات', 14, rotate=-90)
    C('c9l3-o14-families.svg', W, H, b)


# ───────────────────────── O15 توحيد القوى
def o15():
    W, H = 560, 200
    box = lambda x, y, w, t, fill='#eef2f8': f'<rect x="{x}" y="{y}" width="{w}" height="54" rx="10" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>' + T(x + w / 2, y + 33, t, 15)
    b = box(330, 20, 210, 'القوة الكهرومغناطيسية') + box(330, 126, 210, 'القوة النووية الضعيفة')
    b += ARROW(330, 47, 250, 92, INK, 2.2) + ARROW(330, 153, 250, 108, INK, 2.2)
    b += f'<rect x="40" y="70" width="205" height="60" rx="10" fill="#fff6d6" stroke="{INK}" stroke-width="1.8"/>' + T(142, 108, '?', 26, weight='bold')
    C('c9l3-o15-unify.svg', W, H, b)


# ───────────────────────── O16 أنبوب جايجر–مولر ومسارات الكواشف
def o16():
    W, H = 600, 280
    b = f'<rect x="120" y="70" width="380" height="120" rx="6" fill="#f3e2cf" stroke="#b5733a" stroke-width="4"/>'
    b += f'<rect x="124" y="74" width="372" height="112" fill="#eef4fb" stroke="none"/>'
    b += L(118, 74, 118, 186, '#7fb3d5', 5) + L(150, 130, 540, 130, INK, 2.5) + L(540, 130, 540, 239, INK, 2) + L(310, 190, 310, 239, '#b5733a', 2)
    b += f'<rect x="355" y="222" width="80" height="34" rx="4" fill="#e3dff2" stroke="{INK}" stroke-width="1.6"/>' + T(395, 244, 'فرق جهد', 13)
    b += L(310, 239, 355, 239, INK, 2) + L(435, 239, 540, 239, INK, 2)
    b += f'<rect x="494" y="122" width="12" height="16" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'  # عازل عند خروج السلك
    b += wavy(20, 130, 112, 130, GAMMA, 6, 3) + T(40, 110, 'إشعاع', 13)
    b += T(160, 60, 'A', 18, weight='bold') + L(160, 64, 175, 74, MUTED, 1.4)
    b += T(118, 215, 'B', 18, weight='bold') + L(118, 200, 118, 188, MUTED, 1.4)
    b += T(420, 118, 'C', 18, weight='bold') + T(250, 160, 'غاز', 14, color=MUTED)
    C('c9l3-o16-geiger.svg', W, H, b)
    W, H = 460, 330
    b = f'<rect x="10" y="10" width="440" height="310" fill="#f5f8fc" stroke="{INK}" stroke-width="1.5"/>'
    b += L(20, 300, 440, 210, INK, 2) + L(30, 60, 440, 120, INK, 2)
    px, py = 230, 170
    b += f'<path d="M {px} {py} Q {px + 80} {py - 40} {px + 190} {py - 110}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M {px} {py} Q {px + 90} {py + 30} {px + 200} {py + 20}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += DOT(px, py, 3.5) + T(px - 12, py + 6, 'P', 17, 'end', weight='bold')
    C('c9l3-o16-vtrack.svg', W, H, b)


# ───────────────────────── O17 الهادرونات
def o17():
    b = quark(110, 80, 'u', r=36) + quark(190, 80, 'd', r=36, anti=True)
    C('c9l3-o17-pion.svg', 300, 160, b)
    b = quark(150, 68, 'u', r=32, anti=True) + quark(112, 128, 'u', r=32, anti=True) + quark(188, 128, 'd', r=32, anti=True)
    C('c9l3-o17-antip.svg', 300, 180, b)


# ───────────────────────── O18 مختبر استكشاف الإشعاع
BG = 30
DIST = [2, 4, 6, 8, 10, 12, 14]
K = 6400   # المعدل المصحح × d² (cpm·cm²)


def o18():
    corr = [K / d ** 2 for d in DIST]
    pts = list(zip(DIST, corr)); smooth = [(x / 10, K / (x / 10) ** 2) for x in range(19, 141)]
    graph('c9l3-o18-curve.svg', [{'pts': smooth, 'color': BLUE, 'w': 2}, {'pts': pts, 'color': BLUE, 'dots': True, 'w': 0}], (0, 14), (0, 1800), 'البعد d (cm)', 'المعدل المصحح (cpm)',
          xstep=2, ystep=200, w=540, h=380)
    inv = [(1 / d ** 2, K / d ** 2) for d in DIST]
    graph('c9l3-o18-line.svg', [{'pts': [(0, 0), (0.25, 1600)], 'color': BLUE, 'w': 2}, {'pts': inv, 'color': BLUE, 'dots': True, 'w': 0}],
          (0, 0.30), (0, 2000), '1/d² (1/cm²)', 'المعدل المصحح (cpm)', xstep=0.05, ystep=400, w=540, h=380)
    # تركيب التجربة: مصدر على مسطرة وأنبوب جايجر على بعد d، موصول بعداد
    W, H = 560, 230
    b = f'<rect x="30" y="150" width="500" height="26" fill="#f4e7b8" stroke="{INK}" stroke-width="1.5"/>'
    for k in range(0, 21):
        x = 50 + k * 22; b += L(x, 150, x, 150 + (12 if k % 5 == 0 else 7), INK, 1.2)
    b += f'<rect x="60" y="120" width="40" height="30" rx="4" fill="#f1c40f" stroke="{INK}" stroke-width="1.5"/>' + T(80, 108, 'المصدر', 14)
    b += f'<rect x="270" y="122" width="170" height="26" rx="6" fill="#ecf0f1" stroke="{INK}" stroke-width="1.5"/>' + L(270, 122, 270, 148, '#7fb3d5', 5)
    b += T(355, 112, 'أنبوب جايجر–مولر', 14) + L(440, 135, 480, 135, INK, 2) + L(480, 135, 480, 70, INK, 2)
    b += f'<rect x="430" y="30" width="110" height="44" rx="6" fill="#e3dff2" stroke="{INK}" stroke-width="1.6"/>' + T(485, 58, 'العداد', 14)
    b += L(80, 200, 270, 200, INK, 1.4) + L(80, 192, 80, 208, INK, 1.4) + L(270, 192, 270, 208, INK, 1.4) + T(175, 222, 'd', 17, italic=True)
    C('c9l3-o18-setup.svg', W, H, b)


if __name__ == '__main__':
    o10(); o11(); o12(); o13(); o14(); o15(); o16(); o17(); o18()
