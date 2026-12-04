import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 7-2 النموذج الكمي للذرة — الجزء a (الأهداف O01–O10): قصور نموذج بور (انهيار الذرة، مدار محدد)،
# النموذج الكمي والسحابة الإلكترونية (كالشكل 7-14 ص206)، الضوء المترابط وغير المترابط (كالشكل 7-15 ص207)،
# طرائق إثارة الذرات (ص207)، الانبعاث التلقائي والمحفز (كالشكل 7-16 ص208)، شروط الانبعاث المحفز.
# رموز الفصل 7 مائلة: E_1، E_2، h، f، r، n، v (السرعة حمراء)، والفوتون خط متموج أحمر كالكتاب.
import math, random

WAVE = '#c0392b'; LEVEL = '#7fb3d9'; NUC = '#c0392b'; ELEC = '#2f6fb5'; CLOUD = '#c0392b'


def wavy(x1, y1, x2, y2, color=WAVE, amp=6, n=3, w=2.2, head=True):
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); px, py = -dy / d, dx / d
    pts = [(x1 + dx * k / 80 + px * amp * math.sin(2 * math.pi * n * k / 80), y1 + dy * k / 80 + py * amp * math.sin(2 * math.pi * n * k / 80)) for k in range(81)]
    b = f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'
    if head: b += ARROW(pts[-4][0], pts[-4][1], x2 + dx / d * 9, y2 + dy / d * 9, color, w, 10)
    return b


def ephot(x, y, size=14, anchor='start', rhs='hf'):
    """E فوتون = hf: E مائل وحرف سفلي عربي «فوتون» كالكتاب، والكل باتجاه من اليسار لليمين."""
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


def nucleus(x, y, r=11):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#f3c7c2" stroke="{NUC}" stroke-width="2"/>' + T(x, y + 5.5, '+', 17, color=NUC, weight='bold')


def electron(x, y, r=8):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#d5e3f6" stroke="{ELEC}" stroke-width="1.6"/>' + T(x, y + 4.5, '−', 13, color=ELEC, weight='bold')


def cloud(cx, cy, n, seed, scale, count, rmax=99):
    """نقاط احتمالية كالشكل 7-14. عدد النقاط عند كل بعد r يتناسب مع احتمالية وجود الإلكترون عند هذا البعد:
    n=1: r²e^{-2r} (القمة عند نصف قطر بور)، n=2: r²(2−r)²e^{-r} (حلقة خارجية قمتها ≈ 5 أنصاف أقطار بور مع قلب صغير).
    scale = بكسل لكل نصف قطر بور."""
    rnd = random.Random(seed); b = ''
    for _ in range(count):
        if n == 1:
            r = rnd.gammavariate(3, 0.5)
            while r > rmax: r = rnd.gammavariate(3, 0.5)
        else:
            while True:
                r = rnd.uniform(0, min(16, rmax)); p = r * r * (2 - r) ** 2 * math.exp(-r)
                if rnd.uniform(0, 3.6) < p: break
        th = rnd.uniform(0, 2 * math.pi)
        x, y = cx + r * scale * math.cos(th), cy + r * scale * math.sin(th)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="{CLOUD}" opacity="0.8"/>'
    return b


# ───────── O01 ما تتوقعه النظرية الكهرومغناطيسية: إلكترون متسارع يشع طاقة فيقترب حلزونيًّا من النواة
def spiral():
    b = ''; cx, cy = 200, 170
    pts = []
    for k in range(0, 721):
        t = k / 720 * 4.3 * math.pi; r = 135 * math.exp(-0.17 * t)
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    b += f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{MUTED}" stroke-width="1.8" stroke-dasharray="6 4"/>'
    b += nucleus(cx, cy)
    ex, ey = pts[0]
    b += electron(ex, ey)
    # أسهم الحركة على المسار
    for k in (120, 330, 520):
        x1, y1 = pts[k]; x2, y2 = pts[k + 12]
        b += ARROW(x1, y1, x2, y2, MUTED, 1.8, 10)
    # إشعاع
    for k in (60, 260, 450):
        x, y = pts[k]; a = math.atan2(y - cy, x - cx)
        b += wavy(x + 12 * math.cos(a), y + 12 * math.sin(a), x + 62 * math.cos(a), y + 62 * math.sin(a), WAVE, 5, 2.5, 2)
    b += T(ex + 14, ey + 30, 'إلكترون', 13, 'start')
    save('c7l2-o01-spiral.svg', svg(420, 340, b))


# ───────── O01 نموذج بور: مدار دائري محدد بنصف قطر معين وإلكترون موقعه وسرعته محددان
def orbit():
    b = ''; cx, cy, R = 200, 165, 115
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += nucleus(cx, cy)
    b += L(cx, cy, cx + R, cy, MUTED, 1.6, '5 4')
    b += T(cx + 40, cy - 10, 'r', 16, italic=True) + T(cx + 58, cy + 24, '0.053 nm', 14)
    ex, ey = cx, cy - R
    b += electron(ex, ey)
    b += ARROW(ex - 12, ey, ex - 82, ey, C_VEL, 2.6, 11) + T(ex - 50, ey - 12, 'v', 17, color=C_VEL, italic=True, weight='bold')
    b += T(ex + 14, ey - 14, 'إلكترون', 13, 'start')
    b += T(cx, cy + R + 30, 'n = 1', 15, italic=True)
    save('c7l2-o01-orbit.svg', svg(420, 330, b))


# ───────── O02 نموذجان للذرة: (1) مدار محدد، (2) نقاط احتمالية
def two_models():
    b = ''
    cx, cy = 150, 150; R = 85
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="2"/>' + nucleus(cx, cy, 9) + electron(cx + R * math.cos(math.radians(40)), cy - R * math.sin(math.radians(40)), 7)
    b += T(cx, 300, '(1)', 16, weight='bold')
    cx2 = 430
    b += cloud(cx2, cy, 1, 7, 34, 900, 3.8) + nucleus(cx2, cy, 6)
    b += T(cx2, 300, '(2)', 16, weight='bold')
    b += L(290, 20, 290, 260, GRID, 1.5)
    save('c7l2-o02-two.svg', svg(580, 310, b))


def cloud_axes(cx, cy, half, ten, label):
    """محوران متعامدان وعلامتا «10 أضعاف» نصف قطر بور كالشكل 7-14."""
    b = L(cx - half, cy, cx + half, cy, INK, 2.2) + L(cx, cy - half, cx, cy + half, INK, 2.2)
    for s in (-1, 1):
        x = cx + s * ten
        b += L(x, cy - 6, x, cy + 6, INK, 2) + ARROW(x, cy + 62, x, cy + 10, INK, 1.4, 8)
        b += T(x, cy + 80, '10 أضعاف', 12)
    b += T(cx + half - 30, cy - half + 14, label, 16, italic=True)
    return b


# ───────── O03 مقطع السحابة الإلكترونية لمستويي الطاقة الأول والثاني (كالشكل 7-14)
def cloud12():
    b = ''
    cx1, cy = 170, 170; half = 150; ten = 110  # 10 أنصاف أقطار بور = 110 px في المستوى الأول
    b += cloud(cx1, cy, 1, 11, 11, 700, 14) + cloud_axes(cx1, cy, half, ten, 'n = 1')
    cx2 = 520
    b += cloud(cx2, cy, 2, 5, 11, 1500, 14) + cloud_axes(cx2, cy, half, ten, 'n = 2')
    save('c7l2-o03-cloud12.svg', svg(690, 340, b))


# ───────── O03 سحابة المستوى الأول مع دائرة متقطعة نصف قطرها نصف قطر بور
def bohr_cloud():
    b = ''; cx, cy = 210, 170; sc = 46
    b += cloud(cx, cy, 1, 3, sc, 1100, 3.3)
    b += f'<circle cx="{cx}" cy="{cy}" r="{sc}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="7 5"/>'
    b += nucleus(cx, cy, 6)
    b += L(cx + 6, cy, cx + sc, cy, INK, 1.8)
    b += f'<rect x="{cx + 122}" y="{cy - 14}" width="80" height="24" fill="#fff" stroke="{INK}" stroke-width="1"/>' + T(cx + 162, cy + 4, '0.053 nm', 14)
    b += L(cx + sc, cy, cx + 122, cy, INK, 1, '2 3')
    b += T(cx + 20, 330, 'ذرة الهيدروجين', 14, 'start') + T(cx + 8, 330, 'n = 1', 15, 'end', italic=True)
    save('c7l2-o03-bohrcloud.svg', svg(440, 345, b))


# ───────── O04 سحابة إلكترونية ونقاط معلّمة P وQ وR
def regions():
    b = ''; cx, cy = 210, 175; sc = 40
    b += cloud(cx, cy, 1, 21, sc, 1300, 3.6) + nucleus(cx, cy, 6)
    pts = {'P': (cx + 20, cy - 12), 'Q': (cx + 100, cy + 70), 'R': (cx + 172, cy - 120)}
    for k, (x, y) in pts.items():
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>' + T(x + 12, y + 6, k, 17, 'start', weight='bold')
    save('c7l2-o04-regions.svg', svg(430, 345, b))


def wave_row(x0, x1, y, amp, lam, phase, color=WAVE, w=2.4):
    pts = [(x, y - amp * math.sin(2 * math.pi * (x - x0) / lam + phase)) for x in [x0 + k * (x1 - x0) / 200 for k in range(201)]]
    return f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'


# ───────── O07 مجموعتان من موجات الضوء: (1) مترابطة، (2) غير مترابطة (عكس ترتيب الكتاب)
def coh_sets():
    b = ''
    def group(x0, label, rows):
        g = ''
        for k, (amp, lam, ph) in enumerate(rows):
            g += wave_row(x0, x0 + 250, 50 + k * 50, amp, lam, ph)
        g += ARROW(x0, 250, x0 + 255, 250, INK, 1.6, 9) + T(x0 + 125, 272, 'الزمن', 13)
        g += T(x0 + 125, 22, label, 15, weight='bold')
        return g
    b += group(30, '(1)', [(12, 83.3, 0), (12, 83.3, 0), (12, 83.3, 0), (20, 83.3, 0)])
    b += group(330, '(2)', [(12, 100, 1.2), (10, 70, 0.3), (12, 90, 2.5), (20, 80, -1.0)])
    save('c7l2-o07-sets.svg', svg(610, 285, b))


# ───────── O07 مجموعة واحدة من ثلاث موجات وخطوط رأسية متقطعة عند القمم
def coh_single():
    b = ''; x0 = 40; lam = 100
    for k in range(3):
        b += wave_row(x0, x0 + 400, 60 + k * 55, 14, lam, 0)
    for j in range(4):
        x = x0 + lam / 4 + j * lam
        b += L(x, 30, x, 205, MUTED, 1.3, '5 4')
    b += ARROW(x0, 225, x0 + 405, 225, INK, 1.6, 9) + T(x0 + 200, 248, 'الزمن', 13)
    save('c7l2-o07-single.svg', svg(490, 262, b))


# ───────── O08 ثلاث طرائق لإثارة الذرات (دون تسميتها)
def methods():
    b = ''
    # (1) غاز يُسخَّن: وعاء فوق لهب، ذرات تتحرك بسرعات كبيرة
    x0 = 20
    b += f'<rect x="{x0 + 20}" y="40" width="140" height="110" rx="8" fill="#f4f7fb" stroke="{INK}" stroke-width="2"/>'
    for x, y, deg in ((x0 + 50, 62, -30), (x0 + 105, 58, 200), (x0 + 140, 92, 120), (x0 + 75, 100, 60), (x0 + 48, 132, 160), (x0 + 112, 130, -20), (x0 + 145, 132, 250)):
        a = math.radians(deg)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#e9edf3" stroke="{INK}" stroke-width="1.4"/>' + ARROW(x + 7 * math.cos(a), y + 7 * math.sin(a), x + 24 * math.cos(a), y + 24 * math.sin(a), MUTED, 1.4, 6)
    fx = x0 + 90
    b += f'<path d="M {fx - 26} 192 Q {fx - 30} 170 {fx - 12} 158 Q {fx - 14} 172 {fx - 2} 176 Q {fx - 6} 160 {fx + 8} 150 Q {fx + 10} 166 {fx + 20} 170 Q {fx + 30} 160 {fx + 24} 192 Z" fill="#f5a623" stroke="#d35400" stroke-width="1.6"/>'
    b += T(x0 + 90, 232, '(1)', 15, weight='bold')
    # (2) إلكترون سريع يصطدم بذرة
    x1 = 230
    b += f'<circle cx="{x1 + 120}" cy="105" r="22" fill="#e9edf3" stroke="{INK}" stroke-width="1.8"/>' + T(x1 + 120, 142, 'ذرة', 13)
    b += electron(x1 + 25, 105, 8) + ARROW(x1 + 36, 105, x1 + 92, 105, C_VEL, 2.6, 10) + T(x1 + 62, 93, 'v', 16, color=C_VEL, italic=True, weight='bold')
    b += T(x1 + 85, 232, '(2)', 15, weight='bold')
    # (3) فوتون يصطدم بذرة
    x2 = 420
    b += f'<circle cx="{x2 + 120}" cy="105" r="22" fill="#e9edf3" stroke="{INK}" stroke-width="1.8"/>' + T(x2 + 120, 142, 'ذرة', 13)
    b += wavy(x2 + 10, 105, x2 + 88, 105, WAVE, 7, 3, 2.4) + T(x2 + 46, 82, 'hf', 15, italic=True, color=WAVE)
    b += T(x2 + 85, 232, '(3)', 15, weight='bold')
    b += L(215, 25, 215, 215, GRID, 1.5) + L(410, 25, 410, 215, GRID, 1.5)
    save('c7l2-o08-methods.svg', svg(600, 248, b))


# ───────── O08 مستويات طاقة ذرة وثلاثة فوتونات ساقطة
def levels_photons():
    b = ''; x0, x1 = 60, 260
    Y = lambda e: 250 - e * 40
    for e, lab in ((0, 'E_1'), (3.0, 'E_2'), (4.5, 'E_3')):
        b += L(x0, Y(e), x1, Y(e), LEVEL, 3) + T(x0 - 10, Y(e) + 5, lab, 16, 'end', italic=True) + T(x1 + 10, Y(e) + 5, f'{e:.1f} eV', 14, 'start')
    b += ball(150, Y(0), 9)
    b += T(x1 + 10, Y(0) + 26, 'مستوى الاستقرار', 12, 'start', MUTED)
    for k, (lab, en) in enumerate((('A', '2.0 eV'), ('B', '3.0 eV'), ('C', '3.5 eV'))):
        y = 60 + k * 55
        b += wavy(470, y, 390, y, WAVE, 6, 3, 2.2) + T(482, y + 6, lab, 16, 'start', weight='bold') + T(430, y - 14, en, 13)
    b += T(430, 228, 'فوتونات ساقطة', 13, color=MUTED)
    save('c7l2-o08-levels.svg', svg(540, 290, b))


def level_panel(x0, w, title, y2=60, y1=230):
    b = L(x0 + 30, y2, x0 + w - 10, y2, LEVEL, 2.4) + L(x0 + 30, y1, x0 + w - 10, y1, LEVEL, 2.4)
    b += T(x0 + 20, y2 + 5, 'E_2', 15, 'end', italic=True) + T(x0 + 20, y1 + 5, 'E_1', 15, 'end', italic=True)
    if title: b += T(x0 + w / 2, 285, title, 14, weight='bold')
    return b


# ───────── O09 الانبعاث التلقائي (كالشكل 7-16a دون عنوان)
def spont():
    b = level_panel(10, 230, '')
    x = 110
    b += ball(x, 60, 9, True) + ball(x, 230, 9)
    b += ARROW(x, 72, x, 218, INK, 2, 10)
    b += wavy(x + 12, 160, x + 70, 128, WAVE, 5, 2.5, 2) + ephot(x + 74, 172, 14)
    save('c7l2-o09-a.svg', svg(270, 265, b))


# ───────── O09 الانبعاث المحفز (كالشكل 7-16b): قبل وبعد
def stim():
    b = level_panel(10, 470, '')
    xa, xb = 150, 350
    b += wavy(60, 20, 135, 52, WAVE, 5, 2.5, 2) + ephot(40, 14, 13)
    b += ball(xa, 60, 9)
    b += ball(xb, 60, 9, True) + ball(xb, 230, 9) + ARROW(xb, 72, xb, 218, INK, 2, 10)
    b += wavy(xb + 12, 120, xb + 72, 92, WAVE, 5, 2.5, 2) + wavy(xb + 12, 175, xb + 72, 147, WAVE, 5, 2.5, 2)
    b += T(xb + 76, 120, 'hf', 14, 'start', italic=True) + T(xb + 76, 175, 'hf', 14, 'start', italic=True)
    b += T(xa, 262, 'قبل', 14, weight='bold') + T(xb, 262, 'بعد', 14, weight='bold')
    b += L(250, 25, 250, 245, GRID, 1.5)
    save('c7l2-o09-b.svg', svg(490, 278, b))


# ───────── O10 حالتان: فوتون طاقته E_2 − E_1 يقترب من ذرة مستقرة (1) ومن ذرة مثارة (2)
def cases():
    b = ''
    for k, (x0, excited) in enumerate(((10, False), (290, True))):
        b += level_panel(x0, 260, '')
        xa = x0 + 170
        if excited: b += ball(xa, 60, 9) + ball(xa, 230, 9, True)
        else: b += ball(xa, 60, 9, True) + ball(xa, 230, 9)
        b += wavy(x0 + 50, 140, x0 + 140, 140, WAVE, 6, 3, 2.2) + T(x0 + 95, 120, 'hf = E_2 − E_1', 13, italic=True)
        b += T(x0 + 140, 272, f'({k + 1})', 15, weight='bold')
    b += L(285, 25, 285, 255, GRID, 1.5)
    save('c7l2-o10-cases.svg', svg(570, 288, b))


# ───────── O10 أنبوبان من الذرات: (1) قليل من الذرات المثارة، (2) معظم الذرات مثارة
def tubes():
    b = ''
    def tube(y, label, excited_frac, seed):
        g = f'<rect x="60" y="{y}" width="420" height="80" rx="38" fill="#f4f7fb" stroke="{INK}" stroke-width="2"/>'
        rnd = random.Random(seed)
        n = 0
        for i in range(12):
            for j in range(2):
                x, yy = 95 + i * 32 + (14 if j else 0), y + 24 + j * 32
                exc = rnd.random() < excited_frac
                g += f'<circle cx="{x}" cy="{yy}" r="9" fill="{"#f5b041" if exc else "#d6dde7"}" stroke="{INK}" stroke-width="1.3"/>'
                if exc: g += T(x, yy + 4.5, '*', 13, weight='bold')
        g += T(30, y + 46, label, 15, weight='bold')
        return g
    b += tube(20, '(1)', 0.12, 2) + tube(130, '(2)', 0.85, 9)
    b += f'<circle cx="150" cy="242" r="9" fill="#f5b041" stroke="{INK}" stroke-width="1.3"/>' + T(150, 246.5, '*', 13, weight='bold') + T(166, 247, 'ذرة مثارة', 13, 'start')
    b += f'<circle cx="320" cy="242" r="9" fill="#d6dde7" stroke="{INK}" stroke-width="1.3"/>' + T(336, 247, 'ذرة في حالة الاستقرار', 13, 'start')
    save('c7l2-o10-tubes.svg', svg(510, 262, b))


if __name__ == '__main__':
    spiral(); orbit(); two_models(); cloud12(); bohr_cloud(); regions()
    coh_sets(); coh_single(); methods(); levels_photons(); spont(); stim(); cases(); tubes()
