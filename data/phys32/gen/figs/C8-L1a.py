import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 8-1 (الجزء a: الأهداف O01–O10): تجزؤ مستويات الطاقة وتكوّن الحزم (الشكل 1-8 ص224)،
# مخططات حزم الطاقة للموصل والعازل وشبه الموصل (الأشكال 2-8، 3-8 ص225، 5-8 ص228، 16-8 ص246)،
# حركة الإلكترونات في الموصل (الشكل 4-8 ص226)، الإلكترون والفجوة في شبه الموصل (الشكل 6-8b ص228)،
# وبلورة فلز تشارك كل ذرة فيها بإلكترونات حرة (المثال 1 ص226).
# اصطلاح الكتاب: حزمة التوصيل برتقالية، وحزمة التكافؤ زرقاء فاتحة بحافة زرقاء، والإلكترون نقطة زرقاء، والفجوة دائرة حمراء مفرغة.
# رموز الكميات قائمة (الفصل 8): E، eV.
import math

COND = '#f5a83a'; COND_E = '#d9861a'
VAL = '#7cbbe6'; VAL_E = '#2a6fb0'
HOLE = '#c0392b'; ELEC = '#1f5fa8'

def C(name, w, h, body): save(name, svg(w, h, body))

def band(x, y, w, h, kind, label=None, size=13):
    """مستطيل حزمة. kind: 'c' توصيل (برتقالي)، 'v' تكافؤ (أزرق)."""
    fill, edge = (COND, COND_E) if kind == 'c' else (VAL, VAL_E)
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{edge}" stroke-width="1.6"/>'
    b += L(x, y, x + w, y, VAL_E if kind == 'v' else COND_E, 2.4)
    if label: b += T(x + w / 2, y + h / 2 + 5, label, size)
    return b

def part_band(x, y, w, h, frac, size=13, label='حزمة توصيل'):
    """حزمة توصيل مملوءة جزئيًّا (كالشكل 16-8a): الجزء السفلي ملوّن والعلوي أبيض."""
    hf = h * frac
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{COND_E}" stroke-width="1.6"/>'
    b += f'<rect x="{x}" y="{y + h - hf:.1f}" width="{w}" height="{hf:.1f}" fill="{COND}"/>'
    b += L(x, y + h - hf, x + w, y + h - hf, COND_E, 1.2, '4 3')
    if label: b += T(x + w / 2, y + h - hf / 2 + 5, label, size)
    return b

def gap_arrow(x, y1, y2, text=None, size=14, side='end'):
    b = ARROW(x, (y1 + y2) / 2, x, y1 + 1, INK, 1.6, 8) + ARROW(x, (y1 + y2) / 2, x, y2 - 1, INK, 1.6, 8)
    if text: b += T(x + (8 if side == 'end' else -8), (y1 + y2) / 2 + 5, text, size, 'start' if side == 'end' else 'end')
    return b

def axis_energy(x, y_top, y_bot, label='الطاقة'):
    return ARROW(x, y_bot, x, y_top, INK, 2, 10) + T(x - 12, (y_top + y_bot) / 2, label, 14, rotate=-90)

def electron(x, y, r=5): return DOT(x, y, r, ELEC)
def hole(x, y, r=5.5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{HOLE}" stroke-width="2"/>'

# ───────────── O04: تجزؤ مستويات الطاقة عند تقارب ذرتين، ثم أربع ذرات، ثم ذرات عديدة (كالشكل 1-8)
def _split_panel(ox, oy, n, shade, pw=210, ph=230, labels=None):
    """لوحة طاقة–مسافة. n عدد المنحنيات لكل مستوى؛ shade لتظليل الحزم."""
    b = ''
    ax0, ay0 = ox + 30, oy + ph - 30     # أصل المحورين
    b += ARROW(ax0, ay0, ax0 + pw - 30, ay0, INK, 2, 10) + ARROW(ax0, ay0, ax0, oy + 6, INK, 2, 10)
    b += T(ax0 - 14, (oy + ay0) / 2, 'الطاقة', 13, rotate=-90)
    b += T(ax0 + (pw - 30) / 2, ay0 + 22, 'المسافة بين الذرات', 13)
    xs = [ax0 + 18 + i * 3 for i in range(int((pw - 70) / 3))]
    def f(x):  # مقدار التجزؤ: كبير عند المسافات الصغيرة ويتلاشى عند الكبيرة
        d = (x - ax0 - 18) / (pw - 70)
        return math.exp(-d / 0.28)
    def curves(E0, spread, col, n):
        out = []; paths = ''
        for k in range(n):
            c = -1 + 2 * k / (n - 1) if n > 1 else 0
            pts = [(x, E0 - spread * c * f(x) + 10 * f(x) ** 2 * (1 if c > 0 else 0.4)) for x in xs]
            out.append(pts)
            paths += '<polyline points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="{col}" stroke-width="1.8"/>'
        return out, paths
    up_E, lo_E = oy + 70, oy + 150
    cu, pu = curves(up_E, 38, COND_E, n)
    cl, pl = curves(lo_E, 26, VAL_E, n)
    if shade:
        for cs, fill in ((cu, COND), (cl, VAL)):
            top = cs[-1]; bot = cs[0]
            poly = ' '.join(f'{x:.1f},{y:.1f}' for x, y in top) + ' ' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in reversed(bot))
            b += f'<polygon points="{poly}" fill="{fill}" opacity="0.45"/>'
    b += pu + pl
    if labels:
        # خط رأسي متقطع عند مسافة الاتزان في البلورة، مع ثلاثة مواضع معلّمة
        xe = xs[len(xs) // 5]
        ft = f(xe)
        u_top, u_bot = up_E - 38 * ft + 10 * ft * ft, up_E + 38 * ft + 4 * ft * ft
        l_top, l_bot = lo_E - 26 * ft + 10 * ft * ft, lo_E + 26 * ft + 4 * ft * ft
        b += L(xe, oy + 14, xe, ay0, MUTED, 1.2, '4 3')
        for (yy, t) in zip(((u_top + u_bot) / 2, (u_bot + l_top) / 2, (l_top + l_bot) / 2), labels):
            b += L(xe, yy, ox + pw + 4, yy, MUTED, 1.1) + f'<circle cx="{ox + pw + 18}" cy="{yy:.1f}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + T(ox + pw + 18, yy + 5, t, 14, weight='bold')
    return b

def tagbox(x, y, s):
    return f'<rect x="{x - 13}" y="{y - 13}" width="26" height="24" rx="4" fill="#fde7b0" stroke="{INK}" stroke-width="1.3"/>' + T(x, y + 5, s, 15, weight='bold')

def o04_split():
    w, h = 720, 290; b = ''
    for i, (n, s, t, lab) in enumerate(((2, False, 'ذرتان', 'a'), (4, False, 'أربع ذرات', 'b'), (9, True, 'ذرات عديدة', 'c'))):
        ox = 20 + i * 235
        b += tagbox(ox + 40, 18, lab) + T(ox + 120, 23, t, 15, weight='bold')
        b += _split_panel(ox, 40, n, s)
    C('c8l1-o04-split.svg', w, h, b)

def o04_label():
    w, h = 340, 290; b = ''
    b += _split_panel(20, 30, 9, True, pw=260, ph=250, labels=('1', '2', '3'))
    C('c8l1-o04-label.svg', w, h, b)

# ───────────── مخطط الحزم الثلاثي (كالشكل 16-8): موصل، وفجوة صغيرة، وفجوة كبيرة، بترتيب يختاره السؤال
def _diagram(x, kind, top=40, bw=130, vh=56):
    yv = 170  # أعلى حزمة التكافؤ
    b = band(x, yv, bw, vh, 'v')
    if kind == 'cond':
        b += part_band(x, yv - 60, bw, 60, 0.5, label=None)
    elif kind == 'semi':
        b += band(x, yv - 18 - 50, bw, 50, 'c')
    elif kind == 'ins':
        b += band(x, yv - 100 - 50, bw, 50, 'c')
    return b

def three(name, order, tags=('a', 'b', 'c')):
    w, h = 560, 290; b = ''
    for i, (k, t) in enumerate(zip(order, tags)):
        x = 40 + i * 175
        b += _diagram(x, k)
        b += tagbox(x + 65, 262, t)
    b += axis_energy(22, 20, 226)
    C(name, w, h, b)

# ───────────── O06: أربع مواد X وY وZ وW بفجوات مختلفة (رسم بمقياس تقريبي)
def o06_four():
    w, h = 660, 340; b = ''
    mats = (('A', 5.5), ('B', 0.7), ('C', 9.0), ('D', 1.1))
    s = 18  # px لكل eV
    base = 270
    for i, (t, g) in enumerate(mats):
        x = 60 + i * 150
        b += band(x, base - 50, 110, 50, 'v')
        b += band(x, base - 50 - g * s - 36, 110, 36, 'c')
        b += gap_arrow(x + 22, base - 50 - g * s, base - 50, None)
        if g * s > 24: b += T(x + 34, base - 50 - g * s / 2 + 5, f'E = {fmt(g)} eV', 14, 'start')
        else: b += T(x + 55, base - 50 - g * s - 46, f'E = {fmt(g)} eV', 14)
        b += tagbox(x + 55, base + 30, t)
    b += axis_energy(26, 20, 270)
    C('c8l1-o06-four.svg', w, h, b)

def o06_pair():
    """كالشكل 2-8: مخططا حزم لمادتين X وY بفجوتين 5.5 eV و1.1 eV."""
    w, h = 520, 330; b = ''
    s = 26; base = 290
    for i, (t, g) in enumerate((('X', 1.1), ('Y', 5.5))):
        x = 70 + i * 220
        b += band(x, base - 46, 150, 46, 'v', 'حزمة تكافؤ')
        yc = base - 46 - g * s
        b += band(x, yc - 40, 150, 40, 'c', 'حزمة توصيل')
        b += gap_arrow(x + 20, yc, base - 46, f'E = {fmt(g)} eV', 14)
        b += T(x + 75, 316, f'المادة {t}', 16, weight='bold')
    b += axis_energy(30, 30, 290)
    C('c8l1-o06-pair.svg', w, h, b)

# ───────────── O07: مخطط الموصل (كالشكل 3-8): حزمة توصيل مملوءة جزئيًّا
def o07_conductor():
    w, h = 360, 320; b = ''
    x, bw = 90, 200
    b += band(x, 200, bw, 90, 'v', 'حزمة تكافؤ')
    b += part_band(x, 70, bw, 130, 0.45, label=None)
    b += T(x + bw / 2, 70 + 130 - 130 * 0.45 / 2 + 5, 'مستويات مشغولة', 13)
    b += T(x + bw / 2, 70 + 130 * 0.55 / 2 + 5, 'مستويات متاحة فارغة', 13, color=MUTED)
    b += T(x + bw / 2, 58, 'موصل', 15, weight='bold')
    b += axis_energy(50, 60, 290)
    C('c8l1-o07-conductor.svg', w, h, b)

# ───────────── O07: إلكترونات في سلك فلزي بين طرفين − و+ (كالشكل 4-8)
def o07_wire():
    w, h = 600, 250; b = ''
    x0, x1, y0, y1 = 60, 540, 50, 170
    b += f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="30" fill="#d9925b" stroke="#8a4b22" stroke-width="2"/>'
    paths = [
        [(120, 100), (150, 80), (138, 120), (170, 135), (160, 95), (190, 110)],
        [(250, 140), (285, 118), (262, 92), (300, 80), (290, 125), (320, 135)],
        [(380, 90), (410, 125), (398, 78), (432, 100), (420, 140), (455, 118)],
    ]
    for p in paths:
        b += '<polyline points="' + ' '.join(f'{x},{y}' for x, y in p) + f'" fill="none" stroke="{HOLE}" stroke-width="1.6"/>'
        for x, y in p: b += electron(x, y, 4)
    b += L(x0, 205, x1, 205, INK, 1.5)
    b += L(x0, 197, x0, 213, INK, 1.5) + L(x1, 197, x1, 213, INK, 1.5)
    b += T(x0 + 8, 232, '−', 22, 'start', weight='bold') + T(x1 - 8, 232, '+', 22, 'end', weight='bold')
    b += f'<rect x="{(x0 + x1) / 2 - 16}" y="193" width="32" height="24" fill="#fff"/>' + T((x0 + x1) / 2, 211, 'V', 17)
    b += T(x0 - 6, 40, 'A', 16, 'start', weight='bold') + T(x1 + 6, 40, 'B', 16, 'end', weight='bold')
    C('c8l1-o07-wire.svg', w, h, b)

# ───────────── O08: بلورة فلز، كل ذرة تشارك بإلكترونين حرين (كرسم المثال 1)
def o08_lattice(name='c8l1-o08-lattice.svg', sym='Mg', ne=2):
    w, h = 420, 330; b = ''
    for r in range(3):
        for c in range(3):
            cx, cy = 80 + c * 120, 70 + r * 105
            b += f'<circle cx="{cx}" cy="{cy}" r="30" fill="#d93a32" stroke="#9e231d" stroke-width="1.5"/>' + T(cx, cy + 6, sym, 16, color='#fff', weight='bold')
            for k in range(ne):
                ex = cx + 18 + k * 15; ey = cy + 44
                b += electron(ex, ey, 4.5)
            b += T(cx - 14, cy + 49, 'e^−', 14, 'end', MUTED)
    C(name, w, h, b)

# ───────────── O09: مخطط حزم مادة عازلة (كالشكل 5-8a)
def o09_insulator():
    w, h = 420, 320; b = ''
    x, bw = 110, 220
    b += band(x, 228, bw, 62, 'v')
    b += T(x + bw / 2, 250, 'حزمة تكافؤ', 13)
    b += band(x, 52, bw, 62, 'c', 'حزمة توصيل')
    b += gap_arrow(x + 24, 114, 228, 'E = 9 eV', 15)
    b += T(x + bw - 8, 176, 'فجوة ممنوعة', 14, 'end', MUTED)
    for k in range(9): b += electron(x + 30 + k * 20, 274, 4.5)
    b += axis_energy(70, 40, 296)
    C('c8l1-o09-insulator.svg', w, h, b)

# ───────────── O10: شبه موصل عند الصفر المطلق وعند درجة حرارة الغرفة (كالشكلين 5-8b و6-8b)
def o10_temps():
    w, h = 620, 320; b = ''
    for i, room in enumerate((False, True)):
        x, bw = 80 + i * 280, 220
        b += band(x, 196, bw, 70, 'v')
        b += band(x, 60, bw, 70, 'c')
        b += gap_arrow(x + 20, 130, 196, 'E = 1.1 eV', 14)
        for k in range(10):
            ex = x + 22 + k * 20
            if room and k in (3, 7):
                b += hole(ex, 226)
            else:
                b += electron(ex, 226, 4.5)
        if room:
            b += electron(x + 22 + 3 * 20 + 6, 100, 4.5) + electron(x + 22 + 7 * 20 - 4, 86, 4.5)
        b += tagbox(x + bw / 2, 296, 'ab'[i])
    b += axis_energy(40, 40, 270)
    C('c8l1-o10-temps.svg', w, h, b)

def o10_single():
    """شبه موصل: فجوة صغيرة (الشكل 5-8b) دون قيمة عددية مع إلكترون انتقل إلى حزمة التوصيل وفجوة في حزمة التكافؤ."""
    w, h = 420, 300; b = ''
    x, bw = 110, 220
    b += band(x, 170, bw, 80, 'v')
    b += band(x, 40, bw, 80, 'c')
    b += T(x + 80, 215, 'حزمة تكافؤ', 13) + T(x + 80, 85, 'حزمة توصيل', 13)
    b += gap_arrow(x + 22, 120, 170, None)
    b += T(x + 40, 150, 'فجوة ممنوعة', 13, 'start', MUTED)
    b += electron(x + 180, 95, 5) + T(x + 192, 100, 'e^−', 14, 'start')
    b += hole(x + 180, 200) + T(x + 192, 205, 'فجوة', 13, 'start')
    b += ARROW(x + 180, 193, x + 180, 104, INK, 1.6, 9).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="5 3"')
    b += axis_energy(70, 30, 260)
    C('c8l1-o10-single.svg', w, h, b)

if __name__ == '__main__':
    o04_split(); o04_label()
    three('c8l1-o07-three.svg', ('ins', 'cond', 'semi'))
    three('c8l1-o09-three.svg', ('semi', 'ins', 'cond'))
    three('c8l1-o10-three.svg', ('cond', 'ins', 'semi'))
    o06_four(); o06_pair(); o07_conductor(); o07_wire(); o08_lattice(); o09_insulator(); o10_temps(); o10_single()
