import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 9-2 الاضمحلال النووي والتفاعلات النووية — الجزء a (الأهداف O01–O06):
# نفاذية الإشعاعات الثلاثة (ورقة، 6 mm ألومنيوم، عدة سنتيمترات رصاص — ص260)، تغيّر A وZ (الجدول 9-1)،
# انبعاث ألفا وبيتا كالشكل 9-3 (ص261)، سلسلة اضمحلال اليورانيوم 238، منحنى الاضمحلال كالشكل 9-4 (ص263).
# رموز النوى كما في الكتاب: رمز العنصر قائم، والعدد الكتلي أعلى اليسار والعدد الذري أسفل اليسار. A وZ وN قائمة.
import math, random

PROTON = '#d9534f'; NEUTRON = '#c9ccd3'; CURVE = '#1f4e99'


def nuclide(x, y, A, Z, sym, size=20, color=INK, anchor_left=True):
    """رمز نويدة كالكتاب: A أعلى اليسار وZ أسفل اليسار، والرمز قائم. x = بداية الرمز (يسار الحرف)."""
    s = int(size * 0.62)
    a, z = str(A).replace('-', '−'), str(Z).replace('-', '−')
    return (f'<text x="{x - 1:.1f}" y="{y - size * 0.42:.1f}" text-anchor="end" font-size="{s}" fill="{color}" {MATHFONT}>{esc(a)}</text>'
            f'<text x="{x - 1:.1f}" y="{y + size * 0.28:.1f}" text-anchor="end" font-size="{s}" fill="{color}" {MATHFONT}>{esc(z)}</text>'
            + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="start" font-size="{size}" fill="{color}" {MATHFONT}>ν</text>'
               f'<line x1="{x + size * 0.08:.1f}" y1="{y - size * 0.62:.1f}" x2="{x + size * 0.5:.1f}" y2="{y - size * 0.62:.1f}" stroke="{color}" stroke-width="1.4"/>'
               if sym == 'ν̄' else
               f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="start" font-size="{size}" fill="{color}" {MATHFONT}>{esc(sym)}</text>'))


def nucleus(cx, cy, R, seed=1, frac_p=0.42):
    """نواة كالشكل 9-3: كرات حمراء (بروتونات) ورمادية (نيوترونات) متراصة."""
    rnd = random.Random(seed); r = 7.5; b = ''
    pts = []
    k = 0
    while len(pts) < int((R / r) ** 2 * 0.9) and k < 4000:
        k += 1
        ang = rnd.uniform(0, 2 * math.pi); d = R * math.sqrt(rnd.uniform(0, 1))
        x, y = cx + d * math.cos(ang), cy + d * math.sin(ang)
        if all((x - a) ** 2 + (y - c) ** 2 > (1.55 * r) ** 2 for a, c in pts): pts.append((x, y))
    pts.sort(key=lambda p: p[1])
    for x, y in pts:
        c = PROTON if rnd.random() < frac_p else NEUTRON
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#8a8f99" stroke-width="0.8"/>'
    return b


def ball(cx, cy, color):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7.5" fill="{color}" stroke="#8a8f99" stroke-width="0.8"/>'


def fat_arrow(x, y, w=46):
    return f'<polygon points="{x},{y - 7} {x + w - 16},{y - 7} {x + w - 16},{y - 15} {x + w},{y} {x + w - 16},{y + 15} {x + w - 16},{y + 7} {x},{y + 7}" fill="#b9bec8" stroke="#8a8f99"/>'


def o01_penetration():
    w, h = 640, 300; b = ''
    # المصدر
    b += RECT(20, 105, 70, 110, INK, '#d6d9df') + T(55, 160, 'مصدر', 14) + T(55, 180, 'مشع', 14)
    xp, xa, xl = 250, 380, 500
    # الحواجز
    b += f'<rect x="{xp}" y="40" width="6" height="220" fill="#f7f1dc" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<rect x="{xa}" y="40" width="22" height="220" fill="#d5dde6" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<rect x="{xl}" y="40" width="90" height="220" fill="#7d828c" stroke="{INK}" stroke-width="1.5"/>'
    b += T(xp + 3, 30, 'ورقة', 14) + T(xa + 11, 14, 'ألومنيوم', 14) + T(xa + 11, 32, '6 mm', 14) + T(xl + 45, 30, 'رصاص', 14)
    b += T(xl + 45, 282, '(عدة سنتيمترات)', 13, color=MUTED)
    cols = ['#c46a10', '#6b3fa0', '#1f7a4d']
    ys = [125, 160, 195]
    ends = [xp - 2, xa - 2, xl + 70]
    for i, (y, xe, c) in enumerate(zip(ys, ends, cols)):
        b += L(92, y, xe, y, c, 3.2)
        b += f'<circle cx="{xe:.1f}" cy="{y}" r="4" fill="{c}"/>'
        b += T(150, y - 8, f'({i + 1})', 15, color=c, weight='bold')
    return save('c9l2-o01-penetration.svg', svg(w, h, b))


def o01_change():
    w, h = 620, 230; b = ''
    b += f'<rect x="20" y="45" width="200" height="120" rx="12" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>'
    b += T(120, 75, 'النواة قبل الاضمحلال', 15, weight='bold')
    b += T(120, 112, 'A = 214', 18) + T(120, 145, 'Z = 82', 18)
    b += fat_arrow(240, 105, 90)
    b += f'<rect x="350" y="45" width="200" height="120" rx="12" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>'
    b += T(450, 75, 'النواة بعد الاضمحلال', 15, weight='bold')
    b += T(450, 112, 'A = 214', 18) + T(450, 145, 'Z = 83', 18)
    b += ARROW(450, 168, 560, 215, MUTED, 2) + T(575, 210, 'جسيم', 14, 'start') + T(575, 228, 'منبعث', 14, 'start')
    return save('c9l2-o01-change.svg', svg(w, h, b))


def o02_thpa():
    w, h = 560, 250; b = ''
    b += nucleus(110, 150, 52, seed=4) + nuclide(150, 80, 234, 90, 'Th', 20)
    b += fat_arrow(190, 150, 60)
    b += nucleus(330, 150, 52, seed=7) + nuclide(300, 232, 234, 91, 'Pa', 20)
    b += ARROW(380, 135, 500, 130, INK, 2.2) + nuclide(500, 160, 0, -1, 'e', 20) + T(530, 160, 'β', 18, 'start')
    b += ARROW(368, 110, 470, 45, INK, 2.2) + nuclide(495, 60, 0, 0, 'ν̄', 20)
    return save('c9l2-o02-thpa.svg', svg(w, h, b))


def o03_alpha():
    w, h = 560, 250; b = ''
    b += nucleus(110, 150, 52, seed=11) + nuclide(150, 80, 222, 86, 'Rn', 20)
    b += fat_arrow(190, 150, 60)
    b += nucleus(330, 150, 50, seed=12) + T(330, 232, '؟', 24, weight='bold')
    # جسيم ألفا: 2 بروتون و2 نيوترون
    ax, ay = 470, 60
    b += ARROW(375, 118, 452, 76, INK, 2.2)
    b += ball(ax - 6, ay - 6, PROTON) + ball(ax + 7, ay - 5, NEUTRON) + ball(ax - 6, ay + 7, NEUTRON) + ball(ax + 7, ay + 7, PROTON)
    b += nuclide(500, 70, 4, 2, 'He', 20) + T(ax, 35, 'جسيم ألفا', 14)
    return save('c9l2-o03-alpha.svg', svg(w, h, b))


def o03_beta():
    w, h = 640, 250; b = ''
    b += nucleus(110, 150, 52, seed=21) + nuclide(150, 80, 210, 83, 'Bi', 20)
    b += fat_arrow(190, 150, 60)
    b += nucleus(330, 150, 52, seed=22) + T(330, 232, '؟', 24, weight='bold')
    b += ARROW(380, 140, 500, 135, INK, 2.2) + nuclide(500, 165, 0, -1, 'e', 20) + T(500, 195, 'جسيم بيتا', 14, 'start')
    b += ARROW(368, 112, 470, 48, INK, 2.2) + nuclide(495, 62, 0, 0, 'ν̄', 20) + T(525, 62, 'ضديد النيوترينو', 13, 'start')
    return save('c9l2-o03-beta.svg', svg(w, h, b))


def o03_chain():
    w, h = 660, 170; b = ''
    items = [(238, 92, 'U'), (234, 90, 'Th'), (234, 91, 'Pa'), None, (230, 90, 'Th')]
    xs = [40, 175, 310, 445, 580]
    for k, (x, it) in enumerate(zip(xs, items)):
        b += f'<rect x="{x - 32}" y="60" width="82" height="56" rx="10" fill="#eef2f8" stroke="{INK}" stroke-width="1.8"/>'
        if it: b += nuclide(x + 4, 96, it[0], it[1], it[2], 22)
        else: b += T(x + 9, 98, '؟', 24, weight='bold')
        if k < 4:
            b += ARROW(x + 54, 88, xs[k + 1] - 36, 88, INK, 2.2)
            b += T((x + 54 + xs[k + 1] - 36) / 2, 74, f'({k + 1})', 14, color=MUTED, weight='bold')
    b += T(330, 150, 'خطوات متتالية في سلسلة اضمحلال اليورانيوم 238', 14, color=MUTED)
    return save('c9l2-o03-chain.svg', svg(w, h, b))


def decay_pts(n_max=5, steps=200):
    return [(n_max * k / steps, 0.5 ** (n_max * k / steps)) for k in range(steps + 1)]


def o04_curve():
    # كالشكل 9-4: عدد الأنوية غير المضمحلة (كسر) مع مضاعفات عمر النصف 0–5
    X, Y = None, None
    w, h = 500, 380
    L0, R0, T0, B0 = 86, w - 30, 30, h - 60
    X = lambda x: L0 + x / 5 * (R0 - L0); Y = lambda y: B0 - y * (B0 - T0)
    b = ''
    for k in range(6): b += L(X(k), T0, X(k), B0, GRID, 1)
    for fy in (0.25, 0.5, 0.75, 1.0): b += L(L0, Y(fy), R0, Y(fy), GRID, 1)
    b += ARROW(L0, B0, R0 + 14, B0, INK, 2) + ARROW(L0, B0, L0, T0 - 14, INK, 2)
    for k in range(6): b += L(X(k), B0, X(k), B0 + 5, INK, 1.5) + T(X(k), B0 + 20, str(k), 14, color=MUTED)
    for fy, s in ((0, '0'), (0.25, '1/4'), (0.5, '1/2'), (0.75, '3/4'), (1.0, '1.0')):
        b += L(L0 - 5, Y(fy), L0, Y(fy), INK, 1.5) + T(L0 - 9, Y(fy) + 5, s, 14, 'end', MUTED)
    pts = ' '.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in decay_pts())
    b += f'<polyline points="{pts}" fill="none" stroke="{CURVE}" stroke-width="3"/>'
    b += T((L0 + R0) / 2, h - 18, 'مضاعفات عمر النصف', 15)
    b += T(24, (T0 + B0) / 2, 'عدد الأنوية غير المضمحلة', 15, rotate=-90)
    return save('c9l2-o04-curve.svg', svg(w, h, b))


def o06_curve():
    # منحنى N/N0 مع عدد فترات عمر النصف n، بنقاط معلَّمة عند الأعداد الصحيحة 0–5
    w, h = 520, 390
    L0, R0, T0, B0 = 96, w - 30, 30, h - 62
    X = lambda x: L0 + x / 5 * (R0 - L0); Y = lambda y: B0 - y * (B0 - T0)
    b = ''
    for k in range(6): b += L(X(k), T0, X(k), B0, GRID, 1)
    for fy in (0.0625, 0.125, 0.25, 0.5, 1.0): b += L(L0, Y(fy), R0, Y(fy), GRID, 1, '4 4')
    b += ARROW(L0, B0, R0 + 14, B0, INK, 2) + ARROW(L0, B0, L0, T0 - 14, INK, 2)
    for k in range(6): b += L(X(k), B0, X(k), B0 + 5, INK, 1.5) + T(X(k), B0 + 20, str(k), 14, color=MUTED)
    for fy, s in ((0, '0'), (0.0625, '1/16'), (0.125, '1/8'), (0.25, '1/4'), (0.5, '1/2'), (1.0, '1')):
        b += L(L0 - 5, Y(fy), L0, Y(fy), INK, 1.5) + T(L0 - 9, Y(fy) + 4, s, 12 if fy < 0.2 else 14, 'end', MUTED)
    pts = ' '.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in decay_pts())
    b += f'<polyline points="{pts}" fill="none" stroke="{CURVE}" stroke-width="3"/>'
    for k in range(6): b += DOT(X(k), Y(0.5 ** k), 4.5, CURVE)
    b += T((L0 + R0) / 2, h - 18, 'عدد فترات عمر النصف n', 15)
    # عنوان المحور الرأسي: N/N0 بحرف سفلي
    b += (f'<text x="0" y="0" transform="translate(30 {(T0 + B0) / 2}) rotate(-90)" text-anchor="middle" font-size="15" fill="{INK}" {FONT} direction="rtl">'
          f'الكسر المتبقي <tspan {MATHFONT} direction="ltr" unicode-bidi="embed">N/N<tspan dy="0.3em" font-size="11">0</tspan><tspan dy="-0.3em"></tspan></tspan></text>')
    return save('c9l2-o06-curve.svg', svg(w, h, b))


if __name__ == '__main__':
    o01_penetration(); o01_change(); o02_thpa(); o03_alpha(); o03_beta(); o03_chain(); o04_curve(); o06_curve()
