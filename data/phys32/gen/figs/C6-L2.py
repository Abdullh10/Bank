import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 6-2 موجات المادة (الأهداف O01–O06): حيود الإلكترونات (تومسون، دافيسون وجيرمر)، تسريع إلكترون بين لوحين،
# تصادم فوتون بإلكترون (كالشكل 9-6 ص179)، كرة متحركة، سلّم الأطوال، خريطة المفاهيم، منحنى λ–p.
# رموز الفصل 6 مائلة (h، p، m، v، λ)، وفرق الجهد V قائم كما في المثال 3 ص178.
import math

BEAM = '#3d4a5c'; WAVE = '#c0392b'; METAL = '#9aa4b1'; E_BLUE = '#2f6fb5'; ORANGE_A = '#e08a1e'


def electron(x, y, r=8):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#d5e3f6" stroke="{INK}" stroke-width="1.4"/>' + T(x, y + 4.5, '−', 13, weight='bold')


def ball3d(x, y, r=13):
    g = f'<defs><radialGradient id="eg" cx="0.35" cy="0.35" r="0.7"><stop offset="0" stop-color="#cfe2ff"/><stop offset="0.55" stop-color="#3b7bd0"/><stop offset="1" stop-color="#1d4e91"/></radialGradient></defs>'
    return g + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="url(#eg)" stroke="#1d4e91" stroke-width="1"/>'


def wavy(x1, y1, x2, y2, color=WAVE, amp=7, n=3, w=2.4, head=False):
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); px, py = -dy / d, dx / d
    pts = [(x1 + dx * k / 80 + px * amp * math.sin(2 * math.pi * n * k / 80), y1 + dy * k / 80 + py * amp * math.sin(2 * math.pi * n * k / 80)) for k in range(81)]
    b = f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'
    if head: b += ARROW(pts[-3][0], pts[-3][1], x2 + dx / d * 8, y2 + dy / d * 8, color, w, 10)
    return b


def axes(ox, oy, lx, ly):
    return ARROW(ox, oy, ox + lx, oy, INK, 1.6, 9) + ARROW(ox, oy + 120, ox, oy - ly, INK, 1.6, 9) + T(ox + lx - 4, oy + 20, '+x', 14) + T(ox + 18, oy - ly + 4, '+y', 14)


# ───────── O02 تجربة تومسون: حزمة إلكترونات تعبر بلورة رقيقة جدًّا وتكوّن حلقات حيود على شاشة
def thomson():
    b = ''
    b += f'<rect x="20" y="105" width="80" height="50" rx="6" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>' + T(60, 135, 'مصدر', 13) + T(60, 175, 'مصدر إلكترونات', 12, color=MUTED)
    for x in (125, 160, 195):
        b += electron(x, 130, 7)
    b += ARROW(105, 108, 215, 108, C_VEL, 2.4, 10) + T(160, 98, 'v', 16, color=C_VEL, italic=True)
    b += f'<rect x="232" y="70" width="8" height="120" fill="#c9d3de" stroke="{INK}" stroke-width="1.6"/>' + T(236, 212, 'بلورة رقيقة جدًّا', 12, color=MUTED)
    cx, cy = 410, 130
    for r, op in ((70, '0.55'), (48, '0.8'), (28, '0.9')):
        b += L(240, 130, cx - 6, cy - r, MUTED, 1.1, '5 4') + L(240, 130, cx - 6, cy + r, MUTED, 1.1, '5 4')
    b += f'<rect x="{cx - 95}" y="{cy - 95}" width="190" height="190" rx="8" fill="#111418" stroke="{INK}" stroke-width="2"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="12" fill="#f4f6fa" opacity="0.95"/>'
    for r, w, op in ((28, 3, 0.85), (48, 4, 0.75), (70, 2.5, 0.6), (86, 2, 0.45)):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#f4f6fa" stroke-width="{w}" opacity="{op}"/>'
    b += T(cx, 248, 'الشاشة (منظر أمامي)', 12, color=MUTED)
    save('c6l2-o02-thomson.svg', svg(520, 262, b))


# ───────── O02 تجربة دافيسون وجيرمر: إلكترونات تنعكس وتحيد عن بلورة سميكة
def davisson():
    b = ''
    x0, x1, yt = 90, 430, 210
    b += f'<rect x="{x0}" y="{yt}" width="{x1 - x0}" height="80" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>'
    for row in range(4):
        for k in range(18):
            b += f'<circle cx="{x0 + 12 + k * 19 + (9 if row % 2 else 0):.1f}" cy="{yt + 12 + row * 18}" r="4.2" fill="#8fa3bb"/>'
    b += T((x0 + x1) / 2, 312, 'بلورة سميكة (ذرات مرتبة بنمط منتظم)', 12, color=MUTED)
    px, py = 260, yt
    b += f'<rect x="30" y="40" width="70" height="40" rx="6" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>' + T(65, 65, 'مصدر', 13)
    b += ARROW(100, 70, px - 4, py - 4, BEAM, 2.6, 11)
    for t in (0.35, 0.6):
        b += electron(100 + t * (px - 100), 70 + t * (py - 70) - 14, 6)
    b += T(120, 140, 'حزمة إلكترونات', 12, 'end', MUTED)
    for ang, w, dash in ((50, 1.4, '5 4'), (75, 3.6, ''), (100, 1.4, '5 4'), (125, 1.4, '5 4')):
        a = math.radians(ang); L2 = 160 if w > 2 else 110
        ex, ey = px + L2 * math.cos(a), py - L2 * math.sin(a)
        b += (ARROW(px, py, ex, ey, BEAM, w, 12) if not dash else L(px, py, ex, ey, BEAM, w, dash))
    a = math.radians(75); dx_, dy_ = px + 172 * math.cos(a), py - 172 * math.sin(a)
    b += f'<rect x="{dx_ - 20:.1f}" y="{dy_ - 26:.1f}" width="40" height="26" rx="5" fill="#fff7e0" stroke="{INK}" stroke-width="2" transform="rotate(-15 {dx_:.1f} {dy_:.1f})"/>'
    b += T(dx_ - 32, dy_ - 8, 'كاشف', 13, 'end')
    b += f'<path d="M {px + 205 * math.cos(math.radians(40)):.1f} {py - 205 * math.sin(math.radians(40)):.1f} A 205 205 0 0 0 {px + 205 * math.cos(math.radians(135)):.1f} {py - 205 * math.sin(math.radians(135)):.1f}" fill="none" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 5"/>'
    b += T(474, 104, 'يتحرك الكاشف', 12, 'end', MUTED) + T(474, 120, 'على هذا القوس', 12, 'end', MUTED)
    save('c6l2-o02-davisson.svg', svg(480, 325, b))


# ───────── O03 إلكترون يتسارع بين لوحين (كالمثال 3)
def plates(name, volts):
    b = ''
    lx, rx, yt, yb = 110, 330, 30, 230
    b += f'<rect x="{lx - 10}" y="{yt}" width="20" height="{yb - yt}" fill="#e3e8ef" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<rect x="{rx - 10}" y="{yt}" width="20" height="{yb - yt}" fill="#e3e8ef" stroke="{INK}" stroke-width="1.8"/>'
    b += L(lx, yb, lx, 262) + L(rx, yb, rx, 262) + L(lx, 262, 208, 262) + L(232, 262, rx, 262)
    b += L(208, 248, 208, 276, INK, 2.4) + L(216, 254, 216, 270, INK, 4) + L(224, 248, 224, 276, INK, 2.4) + L(232, 254, 232, 270, INK, 4)
    b += T(220, 296, volts, 15)
    b += T(lx, 290, '+', 20, color='#c0392b', weight='bold') + T(rx, 292, '−', 22, weight='bold')
    b += electron(rx - 24, 120, 7)
    b += ARROW(rx - 34, 120, rx - 104, 120, C_VEL, 2.6, 11) + T(rx - 70, 108, 'v', 17, color=C_VEL, italic=True)
    save(name, svg(440, 305, b))


# ───────── O04 تصادم فوتون بإلكترون (قبل/بعد) كالشكل 9-6
def collision(name, labels=True):
    b = ''
    # (a) قبل التصادم
    ox, oy = 160, 120
    b += axes(ox, oy, 120, 95)
    b += wavy(40, oy, ox - 16, oy, WAVE, 8, 2.5, 2.4) + T(52, oy + 30, 'λ', 17, italic=True) + T(70, oy - 22, 'فوتون', 13)
    b += ball3d(ox, oy)
    b += T(ox + 26, oy + 45, 'إلكترون', 13, 'start')
    if labels: b += T(ox + 26, oy + 78, 'الزخم = 0', 13, 'start')
    b += T(ox, 268, 'قبل التصادم', 14, weight='bold')
    # (b) بعد التصادم
    ox2 = 440
    b += axes(ox2, oy, 120, 95)
    a = math.radians(35)
    b += L(ox2, oy, ox2 + 80 * math.cos(a), oy - 80 * math.sin(a), INK, 1.4, '5 4')
    b += wavy(ox2 + 80 * math.cos(a), oy - 80 * math.sin(a), ox2 + 160 * math.cos(a), oy - 160 * math.sin(a), WAVE, 8, 1.6, 2.4)
    b += T(ox2 + 160 * math.cos(a) + 18, oy - 160 * math.sin(a) + 14, "λ′", 17, italic=True)
    a2 = math.radians(-50)
    ex, ey = ox2 + 85 * math.cos(a2), oy - 85 * math.sin(a2)
    b += L(ox2, oy, ex, ey, INK, 1.4, '5 4') + ball3d(ex, ey)
    b += ARROW(ex + 6, ey + 10, ex + 22, ey + 36, ORANGE_A, 2.6, 9)
    if labels:
        b += T(ox2 - 14, oy - 70, 'يزداد الطول', 13, 'end') + T(ox2 - 14, oy - 52, 'الموجي للفوتون', 13, 'end')
        b += T(ox2 - 14, oy + 40, 'يزداد زخم', 13, 'end') + T(ox2 - 14, oy + 58, 'الإلكترون', 13, 'end')
    b += T(ox2, 268, 'بعد التصادم', 14, weight='bold')
    b += L(300, 20, 300, 250, GRID, 1.5)
    save(name, svg(620, 282, b))


# ───────── O05 كرة تنس متحركة (قطرها وسرعتها)
def ball():
    b = ''
    cx, cy, r = 250, 130, 85
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d8e64a" stroke="#7a8420" stroke-width="2.5"/>'
    b += f'<path d="M {cx - 60} {cy - 60} Q {cx - 15} {cy} {cx - 60} {cy + 60}" fill="none" stroke="#f8f8f0" stroke-width="5"/>'
    b += f'<path d="M {cx + 60} {cy - 60} Q {cx + 15} {cy} {cx + 60} {cy + 60}" fill="none" stroke="#f8f8f0" stroke-width="5"/>'
    b += L(120, cy - r, 140, cy - r, INK, 1.6) + L(120, cy + r, 140, cy + r, INK, 1.6) + ARROW(130, cy, 130, cy - r + 1, INK, 1.6, 8) + ARROW(130, cy, 130, cy + r - 1, INK, 1.6, 8)
    b += f'<rect x="56" y="{cy - 12}" width="68" height="24" fill="#fff"/>' + T(90, cy + 5, '0.065 m', 15)
    b += ARROW(cx + 10, cy, cx + 175, cy, C_VEL, 3, 12) + T(cx + 182, cy + 5, '40 m/s', 15, 'start', C_VEL)
    save('c6l2-o05-ball.svg', svg(500, 260, b))


# ───────── O05 سلّم لوغاريتمي للأطوال مع نقطتين P وQ
def scale():
    b = ''
    x0, x1, y = 40, 600, 120
    lo, hi = -36, 0
    X = lambda e: x0 + (e - lo) / (hi - lo) * (x1 - x0)
    b += ARROW(x0 - 10, y, x1 + 22, y, INK, 2, 10)
    for e in range(lo, hi + 1, 4):
        b += L(X(e), y - 6, X(e), y + 6, INK, 1.5) + T(X(e), y + 26, '10^{' + str(e).replace('-', '−') + '}', 13, color=MUTED)
    b += T((x0 + x1) / 2, y + 56, 'الطول (m) — مقياس لوغاريتمي', 13, color=MUTED)
    marks = [(-10, 'قطر ذرة / تباعد ذرات بلورة', -1), (-1.2, 'قطر الكرة', -1)]
    for e, t, s in marks:
        b += L(X(e), y, X(e), y - 42, MUTED, 1.4, '4 3') + DOT(X(e), y, 4.5, INK) + T(X(e), y - 50, t, 12, color=INK)
    for e, t in ((-33.5, 'Q'), (-10.1, 'P')):
        b += ARROW(X(e), y + 70 - 4, X(e), y + 8, INK, 2.4, 10) + T(X(e), y + 92, t, 17, color=INK, weight='bold')
    save('c6l2-o05-scale.svg', svg(640, 230, b))


# ───────── O06 خريطة مفاهيم (blank: المواقع الفارغة تُعرض «؟» أو فارغة)
def cmap(name, texts):
    b = ''
    nodes = {'top': (320, 50), 'L': (180, 140), 'R': (460, 140), 'L1': (80, 235), 'L2': (230, 235), 'R1': (410, 235), 'R2': (560, 235)}
    for a, c in (('top', 'L'), ('top', 'R'), ('L', 'L1'), ('L', 'L2'), ('R', 'R1'), ('R', 'R2')):
        b += L(*nodes[a], *nodes[c], INK, 1.8)
    for k, (x, y) in nodes.items():
        big = k in ('top', 'L', 'R')
        rx, ry = (90, 30) if big else (68, 26)
        b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#e8f0e6" stroke="{INK}" stroke-width="1.6"/>'
        t = texts.get(k, '')
        if t: b += T(x, y + 5, t, 14 if t != '؟' else 20, weight='bold', color=(C_FORCE if t == '؟' or t.isdigit() else INK))
    save(name, svg(640, 275, b))


# ───────── منحنى λ مقابل p لجسيم متحرك
def lam_p():
    h = 6.63
    pts = [(p / 10, h / (p / 10)) for p in range(9, 81)]
    w, h_ = 520, 380; cxl = (78 + w - 26) / 2; cyl = (18 + h_ - 52) / 2
    ex = T(cxl + 40, h_ - 12, 'الزخم', 14, 'start') + T(cxl + 34, h_ - 12, '(×10^{−24} kg.m/s)', 14, 'end')
    ex += T(20, cyl - 40, 'طول موجة دي برولي', 14, rotate=-90) + T(20, cyl + 70, '(×10^{−10} m)', 14, rotate=-90)
    graph('c6l2-o01-lamp.svg', [{'pts': pts, 'color': BLUE}], (0, 8), (0, 8), '', '', 1, 1,
          w=w, h=h_, marks=[(3.0, h / 3.0, 'A'), (6.0, h / 6.0, 'B')], extra=ex)


if __name__ == '__main__':
    thomson(); davisson()
    plates('c6l2-o03-plates150.svg', '150 V'); plates('c6l2-o03-plates50.svg', '50.0 V')
    collision('c6l2-o04-collision.svg', True); collision('c6l2-o04-collision-q.svg', False)
    ball(); scale()
    cmap('c6l2-o06-map.svg', {'top': 'الطبيعة المزدوجة', 'L': '؟', 'R': 'خصائص الجسيمات', 'L1': 'تداخل', 'L2': 'الحيود', 'R1': 'الكتلة', 'R2': 'الزخم'})
    cmap('c6l2-o06-map-blank.svg', {'top': '1', 'L': '2', 'R': 'خصائص الجسيمات', 'L1': 'تداخل', 'L2': '3', 'R1': '4', 'R2': '5'})
    lam_p()
