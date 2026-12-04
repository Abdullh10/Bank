import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 7-2 النموذج الكمي للذرة — الجزء b (الأهداف O11–O19): الانبعاث المحفز (كالشكل 7-16b ص208)،
# ضخ الذرات الليزرية (كالشكل 7-17 ص209)، أنبوب الليزر بمرآتين متوازيتين إحداهما جزئية الانعكاس (ص209)،
# موجات دي برولي حول النواة (كالشكل 7-13 ص205)، أطياف وموجات، الألياف البصرية، حزمة الليزر وحزمة المصباح.
# رموز الفصل 7 مائلة: E_1، E_2، h، f، r، n، λ؛ والفوتون خط متموج أحمر كالكتاب. المستويات خطوط زرقاء فاتحة.
import math

WAVE = '#c0392b'; LEVEL = '#7fb3d9'; NUC = '#c0392b'; GLASS = '#e8f1f8'; MIRROR = '#6c7a89'


def wavy(x1, y1, x2, y2, color=WAVE, amp=6, n=3, w=2.2, head=True):
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); px, py = -dy / d, dx / d
    pts = [(x1 + dx * k / 80 + px * amp * math.sin(2 * math.pi * n * k / 80), y1 + dy * k / 80 + py * amp * math.sin(2 * math.pi * n * k / 80)) for k in range(81)]
    b = f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'
    if head: b += ARROW(pts[-4][0], pts[-4][1], x2 + dx / d * 9, y2 + dy / d * 9, color, w, 10)
    return b


def ephot(x, y, size=14, anchor='start', rhs='hf'):
    """E فوتون = hf: E مائل وحرف سفلي عربي «فوتون» كالكتاب."""
    sub = int(size * 0.7)
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{INK}" direction="ltr" {MATHFONT}>'
            f'<tspan font-style="italic">E</tspan><tspan dy="0.3em" font-size="{sub}" {FONT}>فوتون</tspan>'
            f'<tspan dy="-0.3em"> = </tspan><tspan font-style="italic">{rhs}</tspan></text>')


def ball(x, y, r=9, hollow=False):
    if hollow:
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
    return (f'<defs><radialGradient id="bg" cx="0.35" cy="0.35" r="0.7"><stop offset="0" stop-color="#cfe2ff"/>'
            f'<stop offset="0.55" stop-color="#3b7bd0"/><stop offset="1" stop-color="#1d4e91"/></radialGradient></defs>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="url(#bg)" stroke="#1d4e91" stroke-width="1"/>')


def nucleus(x, y, r=9):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#f3c7c2" stroke="{NUC}" stroke-width="2"/>' + T(x, y + 5, '+', 15, color=NUC, weight='bold')


def tag(x, y, s, size=15):
    return f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, s, size, weight='bold')


def lvl(x1, x2, y): return L(x1, y, x2, y, LEVEL, 2.4)


def wl_rgb(nm):
    w = nm
    if w < 440: r, g, b = -(w - 440) / 60, 0.0, 1.0
    elif w < 490: r, g, b = 0.0, (w - 440) / 50, 1.0
    elif w < 510: r, g, b = 0.0, 1.0, -(w - 510) / 20
    elif w < 580: r, g, b = (w - 510) / 70, 1.0, 0.0
    elif w < 645: r, g, b = 1.0, -(w - 645) / 65, 0.0
    else: r, g, b = 1.0, 0.0, 0.0
    f = 0.35 + 0.65 * (w - 380) / 40 if w < 420 else (0.35 + 0.65 * (750 - w) / 50 if w > 700 else 1.0)
    f = max(0.3, min(1, f))
    return '#%02x%02x%02x' % tuple(int(255 * (c * f) ** 0.8) for c in (r, g, b))


# ───────── الانبعاث المحفز: قبل/بعد (كالشكل 7-16b) — O11، O13
def stim(name):
    b = ''
    # قبل
    x1, x2, yt, yb = 60, 230, 90, 230
    b += lvl(x1, x2, yt) + lvl(x1, x2, yb)
    b += T(x1 - 10, yt + 5, 'E_2', 16, 'end', italic=True) + T(x1 - 10, yb + 5, 'E_1', 16, 'end', italic=True)
    b += ball(150, yt, 10)
    b += wavy(70, 30, 136, yt - 12, n=3.5)
    b += ephot(98, 26, 14)
    b += T(145, 280, 'قبل', 16, weight='bold')
    b += L(270, 15, 270, 295, GRID, 1.5)
    # بعد
    x1, x2 = 330, 520
    b += lvl(x1, x2, yt) + lvl(x1, x2, yb)
    b += T(x1 - 10, yt + 5, 'E_2', 16, 'end', italic=True) + T(x1 - 10, yb + 5, 'E_1', 16, 'end', italic=True)
    b += ball(400, yt, 10, hollow=True) + ARROW(400, yt + 11, 400, yb - 12, INK, 2.2, 10) + ball(400, yb, 10)
    b += wavy(420, 130, 540, 130, n=4) + wavy(420, 175, 540, 175, n=4)
    b += ephot(445, 117, 14) + ephot(445, 162, 14)
    b += T(430, 280, 'بعد', 16, weight='bold')
    save(name, svg(580, 300, b))


# ───────── ضخ الذرات الليزرية (كالشكل 7-17): أسهم مرقّمة 1–4
def pump_num(name, energies=None):
    b = ''
    yt, ym, yb = 50, 140, 330
    xl, xr = 120, 330
    b += lvl(xl - 50, xl + 60, yt) + lvl(xr - 60, xr + 60, yt) + lvl(xr - 60, xr + 60, ym) + lvl(xl - 50, xr + 60, yb)
    # 1: ضخ (سهم لأعلى) من الاستقرار إلى الإثارة
    b += ball(xl, yb, 9, hollow=True) + ARROW(xl, yb - 10, xl, yt + 11, INK, 2.4, 11) + ball(xl, yt, 9)
    # 2: تصادم (خط متقطع أفقي)
    b += L(xl + 14, yt, xr - 14, yt, INK, 2, '7 5')
    # 3: انبعاث ليزري من حالة الإثارة إلى المستوى الأوسط
    b += ball(xr, yt, 9, hollow=True) + ARROW(xr, yt + 10, xr, ym - 3, INK, 2.4, 11)
    b += wavy(xr + 8, (yt + ym) / 2 + 10, xr + 70, (yt + ym) / 2 - 18, n=3, amp=5)
    # 4: العودة إلى حالة الاستقرار
    b += ARROW(xr, ym + 3, xr, yb - 12, INK, 2.4, 11) + ball(xr, yb, 9)
    if energies is None:
        b += tag(xl - 26, 200, '1') + tag(225, yt - 22, '2') + tag(xr - 26, (yt + ym) / 2, '3') + tag(xr - 26, 240, '4')
        b += T(xl - 60, yt + 5, 'حالة إثارة', 13, 'end') + T(xl - 60, yb + 5, 'حالة استقرار', 13, 'end')
        save(name, svg(510, 360, f'<g transform="translate(60,0)">{b}</g>'))
    else:
        eh, em = energies
        b += T(xr + 70, yt + 5, f'{eh} eV', 14, 'start') + T(xr + 70, ym + 5, f'{em} eV', 14, 'start') + T(xr + 70, yb + 5, '0.00 eV', 14, 'start')
        b += T(xl - 60, yt + 5, 'حالة إثارة', 13, 'end') + T(xl - 60, yb + 5, 'حالة استقرار', 13, 'end')
        b += T(xl + 10, 225, 'ضخ', 13, 'start')
        save(name, svg(570, 360, f'<g transform="translate(60,0)">{b}</g>'))


# ───────── موجات من مصدرين (مرقّمتان 1 و2) — O13
def wave_sets(name):
    b = ''
    def wave(x0, y, lam, ph, amp, w=230, color=WAVE):
        pts = ' '.join(f'{x0 + k * w / 120:.1f},{y - amp * math.sin(2 * math.pi * (k * w / 120) / lam + ph):.1f}' for k in range(121))
        return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"/>'
    for x0, lab, sets in ((40, '1', [(0, 14), (2.2, 9), (4.1, 12), (1.1, 16)]), (330, '2', [(0, 12), (0, 12), (0, 12), (0, 12)])):
        for i, (ph, amp) in enumerate(sets):
            b += wave(x0, 60 + i * 50, 80, ph, amp)
        b += ARROW(x0, 255, x0 + 235, 255, INK, 1.6, 9) + T(x0 + 118, 278, 'الزمن', 13)
        b += tag(x0 + 118, 18, lab)
    save(name, svg(600, 292, b))


# ───────── طيفان: A خطوط عدة، B خط واحد — O14
def spectra(name):
    lo, hi = 400, 750; x, w, h = 70, 460, 46
    X = lambda nm: x + (nm - lo) / (hi - lo) * w
    b = ''
    for y, lab, lines in ((30, 'A', (585.2, 588.2, 594.5, 609.6, 614.3, 633.4, 640.2, 650.6, 692.9, 703.2)), (120, 'B', (632.8,))):
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0b0b0f" stroke="{INK}" stroke-width="1.2"/>'
        for nm in lines: b += f'<rect x="{X(nm) - 1.5:.1f}" y="{y + 2}" width="3" height="{h - 4}" fill="{wl_rgb(nm)}"/>'
        b += tag(x - 30, y + h / 2, lab)
    for nm in (400, 450, 500, 550, 600, 650, 700, 750):
        b += L(X(nm), 172, X(nm), 178, INK, 1.4) + T(X(nm), 194, str(nm), 12, color=MUTED)
    b += L(x, 172, x + w, 172, INK, 1.4) + T(x + w / 2, 218, 'الطول الموجي (nm)', 13)
    save(name, svg(560, 230, b))


# ───────── مستويات ذرة ليزرية بأربعة مستويات (طاقة فوق الاستقرار) — O14
def four_levels(name):
    b = ''
    Y = lambda e: {0.00: 300, 0.14: 262, 2.10: 110, 2.55: 62}[e]  # مقياس غير خطي ليتضح المستويان القريبان
    levels = [(1, 0.00), (2, 0.14), (3, 2.10), (4, 2.55)]
    for n, e in levels:
        b += lvl(130, 360, Y(e)) + T(120, Y(e) + 5, f'E_{n}', 16, 'end', italic=True) + T(370, Y(e) + 5, f'{e:.2f} eV', 14, 'start')
    b += ARROW(245, Y(2.10) + 3, 245, Y(0.14) - 4, INK, 2.4, 11) + wavy(252, 175, 315, 145, n=3, amp=5)
    b += T(230, 195, 'انبعاث ليزري', 13, 'end')
    b += T(245, 340, 'الطاقة فوق مستوى الاستقرار (الرسم ليس بمقياس رسم)', 13, color=MUTED)
    save(name, svg(470, 360, b))


# ───────── الألياف البصرية — O15
def fiber(name):
    b = ''
    b += f'<rect x="20" y="95" width="90" height="56" rx="6" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>' + T(65, 128, 'ليزر', 14)
    for k, x in enumerate((122, 148, 174)):
        b += f'<rect x="{x}" y="113" width="16" height="20" fill="{WAVE}" opacity="0.85"/>'
    b += T(160, 90, 'نبضات', 12, color=MUTED)
    # ليف مستقيم طويل بحزمة متعرجة
    x0, x1, yt, yb = 210, 520, 100, 146
    b += f'<rect x="{x0}" y="{yt - 8}" width="{x1 - x0}" height="{yb - yt + 16}" rx="8" fill="#f4f7fb" stroke="{MUTED}" stroke-width="1.6"/>'
    b += f'<rect x="{x0}" y="{yt}" width="{x1 - x0}" height="{yb - yt}" fill="{GLASS}" stroke="{INK}" stroke-width="1.4"/>'
    pts = []; x = x0; y = (yt + yb) / 2; up = True; step = 34
    pts.append((x, y)); x += step / 2; y = yt; pts.append((x, y))
    while x + step <= x1:
        x += step; y = yb if y == yt else yt; pts.append((x, y))
    b += f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{WAVE}" stroke-width="2"/>'
    b += T((x0 + x1) / 2, 190, 'ليف بصري', 14)
    b += f'<rect x="540" y="95" width="90" height="56" rx="6" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>' + T(585, 128, 'مستقبل', 14)
    b += ARROW(x1, 123, 536, 123, WAVE, 2, 9)
    save(name, svg(650, 210, b))


# ───────── موجة دي برولي حول النواة
def orbit_wave(cx, cy, R, n, a=11, extra=0.55):
    """دائرة المستوى (أسود) وموجة دي برولي (أحمر) r = R + a sin(nθ). إن كان n غير صحيح تمتد الموجة قليلًا بعد دورة كاملة لتظهر عدم انغلاقها."""
    b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="2"/>'
    tmax = 2 * math.pi + (0 if abs(n - round(n)) < 1e-9 else extra)
    N = 600; pts = []
    for k in range(N + 1):
        th = tmax * k / N; r = R + a * math.sin(n * th)
        pts.append((cx + r * math.cos(th - math.pi / 2), cy + r * math.sin(th - math.pi / 2)))
    b += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{WAVE}" stroke-width="2.2" stroke-linejoin="round"/>'
    b += nucleus(cx, cy, 6)
    return b


def orbits(name, cases):
    b = ''; w = 200 * len(cases)
    for i, (lab, n) in enumerate(cases):
        cx = 100 + 200 * i
        b += orbit_wave(cx, 105, 66, n) + tag(cx, 205, lab)
    save(name, svg(w, 225, b))


def orbit_r(name, n):
    b = orbit_wave(170, 160, 105, n, 12)
    b += ARROW(170, 160, 170 + 105 * math.cos(math.radians(-30)) - 1, 160 - 105 * math.sin(math.radians(-30)) - 1, INK, 1.8, 9)
    b += T(170 + 52 * math.cos(math.radians(-30)) + 4, 160 - 52 * math.sin(math.radians(-30)) - 8, 'r', 17, italic=True)
    save(name, svg(340, 320, b))


# ───────── أنبوب الليزر بمرآتين متوازيتين
def tube(name, numbered=False):
    b = ''
    x0, x1, yt, yb = 90, 470, 70, 170
    b += f'<rect x="{x0}" y="{yt}" width="{x1 - x0}" height="{yb - yt}" rx="10" fill="{GLASS}" stroke="{INK}" stroke-width="2"/>'
    # ذرات
    import random
    rnd = random.Random(7)
    for _ in range(26):
        b += f'<circle cx="{rnd.uniform(x0 + 25, x1 - 25):.1f}" cy="{rnd.uniform(yt + 15, yb - 15):.1f}" r="4.5" fill="#3b7bd0" opacity="0.75"/>'
    # فوتونات تسير باتجاهي المرآتين
    b += wavy(180, 100, 280, 100, n=4, amp=5) + wavy(390, 140, 290, 140, n=4, amp=5) + wavy(300, 118, 420, 118, n=4.5, amp=5)
    # المرآتان: اليسرى سميكة معتمة واليمنى أرق (جزئية الانعكاس) في الصيغة المرقمة فقط
    b += f'<rect x="{x0 - 22}" y="{yt - 25}" width="16" height="{yb - yt + 50}" fill="{MIRROR}" stroke="{INK}" stroke-width="1.6"/>'
    if numbered:
        b += f'<rect x="{x1 + 6}" y="{yt - 25}" width="16" height="{yb - yt + 50}" fill="#b9c6d3" stroke="{INK}" stroke-width="1.6"/>'
        b += f'<rect x="{x1 + 26}" y="{(yt + yb) / 2 - 6}" width="140" height="12" fill="{WAVE}" opacity="0.9"/>' + ARROW(x1 + 160, (yt + yb) / 2, x1 + 180, (yt + yb) / 2, WAVE, 3, 14)
        b += tag(x0 - 14, yb + 50, '1') + tag((x0 + x1) / 2, yb + 30, '2') + tag(x1 + 14, yb + 50, '3') + tag(x1 + 100, (yt + yb) / 2 - 30, '4')
        save(name, svg(680, 245, b))
    else:
        b += f'<rect x="{x1 + 6}" y="{yt - 25}" width="16" height="{yb - yt + 50}" fill="{MIRROR}" stroke="{INK}" stroke-width="1.6"/>'
        b += T(x0 - 14, yt - 35, 'X', 18, weight='bold', italic=True) + T(x1 + 14, yt - 35, 'Y', 18, weight='bold', italic=True)
        b += T((x0 + x1) / 2, yb + 30, 'أنبوب زجاجي فيه ذرات ليزرية', 13, color=MUTED)
        save(name, svg(560, 215, b))


# ───────── حزمة مصباح يدوي وحزمة ليزر نحو جدار بعيد — O18
def beams(name):
    b = ''
    wx = 560
    b += L(wx, 15, wx, 285, INK, 3)
    # A مصباح: مخروط واسع
    b += f'<rect x="20" y="58" width="60" height="30" rx="5" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>'
    b += f'<polygon points="80,64 {wx},10 {wx},136 80,82" fill="#f7e08a" opacity="0.55"/>'
    b += tag(50, 40, 'A')
    # B ليزر: حزمة ضيقة
    b += f'<rect x="20" y="198" width="60" height="30" rx="5" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="80" y="211" width="{wx - 80}" height="4" fill="{WAVE}"/>' + f'<circle cx="{wx}" cy="213" r="4" fill="{WAVE}"/>'
    b += tag(50, 180, 'B')
    b += T(wx + 14, 150, 'جدار بعيد', 13, 'start', MUTED, rotate=None)
    save(name, svg(650, 300, b))


# ───────── أربع مجموعات موجات A–D — O18
def wave_groups(name):
    b = ''
    def wave(x0, y, lam, ph, amp=10, w=230):
        pts = ' '.join(f'{x0 + k * w / 150:.1f},{y - amp * math.sin(2 * math.pi * (k * w / 150) / lam + ph):.1f}' for k in range(151))
        return f'<polyline points="{pts}" fill="none" stroke="{WAVE}" stroke-width="2.2"/>'
    groups = {'A': [(70, 0)] * 3, 'B': [(70, 0), (70, 2.0), (70, 4.0)], 'C': [(46, 0), (70, 0), (100, 0)], 'D': [(46, 1.3), (70, 3.5), (100, 0.4)]}
    pos = {'A': (40, 30), 'B': (330, 30), 'C': (40, 190), 'D': (330, 190)}
    for k, (x0, y0) in pos.items():
        for i, (lam, ph) in enumerate(groups[k]):
            b += wave(x0, y0 + 30 + i * 34, lam, ph)
        b += tag(x0 + 248, y0 + 64, k)
    save(name, svg(620, 340, b))


if __name__ == '__main__':
    stim('c7l2-o11-stim.svg')
    pump_num('c7l2-o12-pump-num.svg')
    pump_num('c7l2-o12-pump-ev.svg', ('3.10', '1.14'))
    wave_sets('c7l2-o13-sources.svg')
    stim('c7l2-o13-stim.svg')
    spectra('c7l2-o14-spectra.svg')
    four_levels('c7l2-o14-levels.svg')
    fiber('c7l2-o15-fiber.svg')
    orbits('c7l2-o16-abc.svg', [('A', 4), ('B', 4.7), ('C', 6)])
    orbit_r('c7l2-o16-n5.svg', 5)
    orbits('c7l2-o16-xyz.svg', [('X', 3), ('Y', 2.9), ('Z', 5)])
    tube('c7l2-o17-tube-xy.svg')
    tube('c7l2-o17-tube-num.svg', numbered=True)
    beams('c7l2-o18-beams.svg')
    wave_groups('c7l2-o18-waves.svg')
