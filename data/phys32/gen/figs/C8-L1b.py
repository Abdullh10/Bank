import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 8-1 (الجزء b: الأهداف O11–O19): مخططات الحزم كالشكلين 5-8 و6-8b و8-8 (ص228، 231):
# حزمة التوصيل برتقالية وحزمة التكافؤ زرقاء، والإلكترون نقطة زرقاء داكنة، والفجوة دائرة حمراء مفرغة؛
# والتركيب البلوري كالشكل 7-8 (ص231): ذرات Si حمراء وأزواج إلكترونات التكافؤ نقاط زرقاء بينها.
# رموز الفصل 8 قائمة (Y2)، أما E وλ في علاقة الطاقة فمائلة كالفصلين 6 و7.
import math

COND = '#f4b13c'; VAL = '#6db3e3'; EL = '#1d4e89'; HOLE = '#d0312d'; SI = '#d93a2b'; PHOTON = '#d0312d'
METER_FILL = '#e3dff2'; PLUS = '#c0392b'

def C(name, w, h, body): save(name, svg(w, h, body))
def tag(x, y, s, size=16): return T(x, y, s, size, weight='bold')

# ───── مخطط الحزم
def band(x, y, w, h, kind, label=True, size=14):
    fill = COND if kind == 'c' else VAL
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'
    if label:
        b += T(x + max(w * 0.24, 58), y + h / 2 + 5, 'حزمة التوصيل' if kind == 'c' else 'حزمة التكافؤ', size)
    return b

def electron(x, y, lab=False):
    b = DOT(x, y, 5, EL)
    if lab: b += T(x + 12, y + 5, 'e^−', 13, 'start')
    return b

def hole(x, y): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="#fff" stroke="{HOLE}" stroke-width="2.2"/>'

def gap_arrow(x, y1, y2, text, size=14):
    b = L(x, y1, x, y2, INK, 1.4) + L(x - 6, y1, x + 6, y1, INK, 1.4) + L(x - 6, y2, x + 6, y2, INK, 1.4)
    b += T(x + 10, (y1 + y2) / 2 + 5, text, size, 'start')
    return b

def wavy(x1, y1, x2, y2, color=PHOTON, amp=6, waves=4, w=2.2, head=True):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; nx, ny = -uy, ux
    run = d - (12 if head else 0); pts = []
    for k in range(0, 101):
        s = run * k / 100; o = amp * math.sin(2 * math.pi * waves * k / 100)
        pts.append((x1 + ux * s + nx * o, y1 + uy * s + ny * o))
    b = '<polyline points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}"/>'
    if head: b += ARROW(x1 + ux * (run - 2), y1 + uy * (run - 2), x2, y2, color, w, 11)
    return b

def curved_jump(x1, y1, x2, y2, bend=-30, color=INK):
    mx, my = (x1 + x2) / 2 + bend, (y1 + y2) / 2
    a = math.atan2(y2 - my, x2 - mx); hd = 9
    p1 = (x2 - hd * math.cos(a - 0.4), y2 - hd * math.sin(a - 0.4)); p2 = (x2 - hd * math.cos(a + 0.4), y2 - hd * math.sin(a + 0.4))
    return (f'<path d="M {x1:.1f} {y1:.1f} Q {mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{color}" stroke-width="1.8"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')

# ───── التركيب البلوري 3×3
def lattice(ox, oy, d=92, r=23, center=('Si', SI), extra=None, hole_at=None, centre_color=None):
    """ذرات 3×3 ومركزها center=(نص، لون). extra=True: إلكترون زائد قرب الذرة المركزية؛ hole_at='right' إلخ: فجوة في رابطة المركز."""
    b = ''
    P = lambda i, j: (ox + i * d, oy + j * d)
    # أزواج الروابط
    for j in range(3):
        for i in range(3):
            x, y = P(i, j)
            if i < 2:
                mx = x + d / 2
                for k, dy in enumerate((-6, 6)):
                    if hole_at == 'right' and (i, j) == (1, 1) and k == 0: b += hole(mx, y + dy)
                    else: b += DOT(mx, y + dy, 3.6, EL)
            if j < 2:
                my = y + d / 2
                for dx in (-6, 6): b += DOT(x + dx, my, 3.6, EL)
            if i == 0: b += DOT(x - d / 2 + 6, y, 3.6, EL)
            if i == 2: b += DOT(x + d / 2 - 6, y, 3.6, EL)
            if j == 0: b += DOT(x, y - d / 2 + 6, 3.6, EL)
            if j == 2: b += DOT(x, y + d / 2 - 6, 3.6, EL)
    for j in range(3):
        for i in range(3):
            x, y = P(i, j)
            lab, col = center if (i, j) == (1, 1) else ('Si', SI)
            b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#7a1d14" stroke-width="1"/>' + T(x, y + 5, lab, 15, color='#fff')
    if extra:
        cx, cy = P(1, 1)
        b += DOT(cx + 30, cy + 26, 4.2, EL)
    return b

# ───── محاور نوعية (دون أرقام)
def qaxes(x0, y0, w, h, xl, yl, size=14):
    b = ARROW(x0, y0, x0 + w, y0, INK, 2) + ARROW(x0, y0, x0, y0 - h, INK, 2)
    b += T(x0 + w / 2, y0 + 30, xl, size) + T(x0 - 18, y0 - h / 2, yl, size, rotate=-90)
    return b

def curve(pts, color, w=2.6, dash=''):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}"{da} stroke-linejoin="round"/>'

def fn_pts(x0, y0, w, h, f, n=60, a=0.04, b=0.96):
    return [(x0 + w * (a + (b - a) * k / n), y0 - h * f(a + (b - a) * k / n)) for k in range(n + 1)]

# ───── عناصر الدائرة (منسوخة ومبسطة من C2-L1a.py، والتسميات قائمة)
def _unit(x1, y1, x2, y2):
    d = math.hypot(x2 - x1, y2 - y1); return (x2 - x1) / d, (y2 - y1) / d, d
def wires(*pts): return ''.join(L(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INK, 2.2) for i in range(len(pts) - 1))
def seg(x1, y1, x2, y2, comp=None, plus='start'):
    ux, uy, d = _unit(x1, y1, x2, y2); nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    half = {'bat': 13, 'A': 15, 'box': 32, None: 0}[comp]
    if comp is None: return L(x1, y1, x2, y2, INK, 2.2)
    b = L(x1, y1, mx - half * ux, my - half * uy, INK, 2.2) + L(mx + half * ux, my + half * uy, x2, y2, INK, 2.2)
    P = lambda s, t: (mx + s * ux + t * nx, my + s * uy + t * ny)
    if comp == 'bat':
        offs = [-9, -3, 3, 9]; lens = [16, 8, 16, 8]
        if plus == 'end': offs = offs[::-1]
        for o, ln in zip(offs, lens):
            a, c = P(o, -ln), P(o, ln); b += L(a[0], a[1], c[0], c[1], INK, 2.6 if ln == 16 else 3.2)
        sg = -1 if plus == 'start' else 1
        pp = P(offs[0] + 6 * sg, -22); mm = P(offs[-1] - 6 * sg, -22)
        b += T(pp[0], pp[1] + 5, '+', 15, color=PLUS, weight='bold') + T(mm[0], mm[1] + 5, '−', 15, weight='bold')
    elif comp == 'A':
        b += f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="15" fill="{METER_FILL}" stroke="{INK}" stroke-width="2"/>' + T(mx, my + 5.5, 'A', 16)
    elif comp == 'box':
        b += f'<rect x="{mx - 13:.1f}" y="{my - 32:.1f}" width="26" height="64" fill="#e9e4d8" stroke="{INK}" stroke-width="2"/>'
    return b

# ═════════════════ O11 انخفاض موصلية أشباه الموصلات النقية
def o11():
    # شبه موصل نقي عند درجة حرارة الغرفة: قليل من الإلكترونات في حزمة التوصيل وقليل من الفجوات في حزمة التكافؤ
    b = band(40, 40, 300, 70, 'c') + band(40, 170, 300, 70, 'v')
    b += electron(210, 62) + electron(300, 88)
    b += hole(230, 192) + hole(310, 220)
    b += gap_arrow(370, 110, 170, '1.1 eV')
    b += T(190, 145, 'فجوة الطاقة الممنوعة', 13, color=MUTED)
    b += electron(70, 278) + T(82, 283, 'إلكترون حر', 13, 'start') + hole(210, 278) + T(222, 283, 'فجوة', 13, 'start')
    C('c8l1-o11-bands.svg', 460, 300, b)
    # مقارنة: (1) موصل حزمة توصيله مملوءة جزئيًّا، (2) شبه موصل نقي
    b = ''
    b += tag(110, 26, '(1)') + band(30, 40, 160, 80, 'c', False) + f'<rect x="30" y="80" width="160" height="40" fill="#3d86c6" opacity="0.55"/>'
    b += T(110, 66, 'حزمة التوصيل', 13) + band(30, 120, 160, 80, 'v', False) + T(110, 165, 'حزمة التكافؤ', 13)
    for k in range(9): b += electron(42 + k * 17, 96)
    b += tag(350, 26, '(2)') + band(270, 40, 160, 70, 'c') + band(270, 150, 160, 70, 'v')
    b += electron(395, 62) + hole(400, 190) + gap_arrow(450, 110, 150, '1.1 eV', 13)
    b += electron(70, 250) + T(82, 255, 'إلكترون حر', 13, 'start') + hole(230, 250) + T(242, 255, 'فجوة', 13, 'start')
    C('c8l1-o11-compare.svg', 520, 270, b)

# ═════════════════ O13 الشوائب
def o13():
    b = lattice(60, 50, center=('X', '#2e8b57'))
    C('c8l1-o13-lattice.svg', 310, 290, b)

# ═════════════════ O14 النوع n والنوع p
def o14():
    b = tag(150, 22, '(1)') + lattice(58, 80, center=('X', '#2e8b57'), extra=True)
    b += L(182, 204, 207, 322, MUTED, 1.2) + T(207, 340, 'إلكترون زائد حر', 13)
    b += tag(470, 22, '(2)') + lattice(378, 80, center=('Y', '#7d3c98'), hole_at='right')
    b += L(518, 172, 531, 322, MUTED, 1.2) + T(531, 340, 'فجوة', 13)
    b += L(320, 20, 320, 330, GRID, 1.5)
    C('c8l1-o14-lattices.svg', 640, 350, b)
    # مستويات طاقة الشوائب: (1) قرب حزمة التكافؤ، (2) قرب حزمة التوصيل
    b = ''
    for k, (ox, lev) in enumerate(((30, 'low'), (300, 'high'))):
        b += tag(ox + 115, 24, f'({k+1})') + band(ox, 40, 230, 60, 'c') + band(ox, 220, 230, 60, 'v')
        ly = 202 if lev == 'low' else 118
        for dx in ((60, 150) if lev == 'low' else (120, 180)):
            for t in (0, 5, 10): b += L(ox + dx, ly + t - 5, ox + dx + 30, ly + t - 5, INK, 1.6)
        if lev == 'high':
            b += electron(ox + 135, ly - 10 + 2) + curved_jump(ox + 135, ly - 14, ox + 135, 84, bend=-26) + electron(ox + 135, 84)
        else:
            b += curved_jump(ox + 165, 248, ox + 165, ly - 3, bend=26) + electron(ox + 165, ly - 3) + hole(ox + 165, 252)
    b += electron(70, 312) + T(82, 317, 'إلكترون', 13, 'start') + hole(200, 312) + T(212, 317, 'فجوة', 13, 'start')
    b += L(285, 20, 285, 290, GRID, 1.5)
    C('c8l1-o14-levels.svg', 560, 330, b)

# ═════════════════ O15 المجسات الحرارية ومقاييس الضوء
def o15():
    x0, y0, w, h = 70, 250, 330, 210
    b = qaxes(x0, y0, w, h, 'درجة الحرارة', 'المقاومة')
    b += curve(fn_pts(x0, y0, w, h, lambda t: 0.28 + 0.5 * t), BLUE) + T(x0 + w * 0.97, y0 - h * 0.77 - 10, '1', 16, weight='bold', color=BLUE)
    b += curve(fn_pts(x0, y0, w, h, lambda t: 0.08 + 0.82 * math.exp(-3.2 * t)), RED) + T(x0 + w * 0.97, y0 - h * 0.12 - 12, '2', 16, weight='bold', color=RED)
    C('c8l1-o15-rt.svg', 440, 300, b)
    # دائرة: بطارية وأميتر وقطعة شبه موصلة يسقط عليها ضوء
    b = seg(60, 230, 60, 70, 'bat', plus='end') + wires((60, 70), (160, 70)) + seg(160, 70, 260, 70, 'A') + wires((260, 70), (330, 70))
    b += seg(330, 70, 330, 230, 'box') + wires((330, 230), (60, 230))
    for k in range(3): b += wavy(452, 82 + k * 14, 352, 122 + k * 22, '#d98a00', 5, 3.5, 2)
    b += f'<circle cx="472" cy="98" r="16" fill="#fde9a8" stroke="#d98a00" stroke-width="2"/>' + T(470, 134, 'مصدر ضوء', 13)
    b += T(330, 262, 'مادة شبه موصلة', 13)
    C('c8l1-o15-light.svg', 520, 280, b)
    # أربعة منحنيات للمقاومة مقابل شدة الضوء
    b = ''
    fs = [lambda t: 0.15 + 0.7 * t, lambda t: 0.1 + 0.8 * math.exp(-3 * t), lambda t: 0.5, lambda t: 0.15 + 2.6 * t * (1 - t)]
    for k, f in enumerate(fs):
        ox = 50 + (k % 2) * 260; oy = 175 + (k // 2) * 205
        b += tag(ox + 100, oy - 140, f'({k+1})', 15) + qaxes(ox, oy, 190, 120, 'شدة الضوء', 'المقاومة', 13)
        b += curve(fn_pts(ox, oy, 190, 120, f), INK, 2.4)
    C('c8l1-o15-shapes.svg', 520, 420, b)

# ═════════════════ O17 أثر درجة الحرارة في الموصلية
def o17():
    x0, y0, w, h = 70, 250, 330, 210
    b = qaxes(x0, y0, w, h, 'درجة الحرارة', 'الموصلية')
    b += curve(fn_pts(x0, y0, w, h, lambda t: 0.06 + 0.9 * t ** 2.2), GREEN) + T(x0 + w * 0.96 + 4, y0 - h * 0.86 - 10, 'A', 16, weight='bold', color=GREEN)
    b += curve(fn_pts(x0, y0, w, h, lambda t: 0.82 - 0.42 * t), PURPLE) + T(x0 + w * 0.97 + 4, y0 - h * 0.42 - 12, 'B', 16, weight='bold', color=PURPLE)
    C('c8l1-o17-sigma.svg', 440, 300, b)

# ═════════════════ O18 الفجوات
def o18():
    # ثلاث لقطات متتالية لصف من مواقع الإلكترونات بين لوحين: السالب يسارًا والموجب يمينًا
    b = ''
    xs = [110 + 70 * k for k in range(6)]
    rows = [(60, 4), (150, 3), (240, 2)]
    for n, (y, hp) in enumerate(rows):
        b += tag(40, y + 5, f'({n+1})', 15)
        for k, x in enumerate(xs):
            b += hole(x, y) if k == hp else electron(x, y)
        if n < 2:
            b += curved_jump(xs[hp - 1], y - 8, xs[hp] - 4, y - 9, bend=0) if False else ''
            b += f'<path d="M {xs[hp-1]:.1f} {y-9:.1f} Q {(xs[hp-1]+xs[hp])/2:.1f} {y-36:.1f} {xs[hp]-3:.1f} {y-11:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
            b += f'<polygon points="{xs[hp]-3:.1f},{y-11:.1f} {xs[hp]-13:.1f},{y-17:.1f} {xs[hp]-8:.1f},{y-23:.1f}" fill="{INK}"/>'
    b += f'<rect x="72" y="20" width="10" height="250" fill="#9aa4b4"/>' + T(77, 292, '−', 20, weight='bold')
    b += f'<rect x="508" y="20" width="10" height="250" fill="#9aa4b4"/>' + T(513, 292, '+', 20, color=PLUS, weight='bold')
    b += electron(160, 318) + T(172, 323, 'إلكترون', 13, 'start') + hole(300, 318) + T(312, 323, 'فجوة', 13, 'start')
    C('c8l1-o18-hop.svg', 580, 335, b)
    # تحرر إلكترون حراريًّا: إلكترون في حزمة التوصيل وموقع فارغ في حزمة التكافؤ
    b = band(40, 40, 280, 70, 'c') + band(40, 180, 280, 70, 'v')
    b += curved_jump(250, 202, 250, 80, bend=40) + electron(250, 78) + hole(250, 207)
    b += L(256, 212, 340, 280, MUTED, 1.2) + T(342, 296, '؟', 18, weight='bold')
    C('c8l1-o18-bands.svg', 380, 310, b)

# ═════════════════ O19 الطول الموجي وفجوة الطاقة
def o19():
    # امتصاص فوتون يثير إلكترونًا عبر فجوة 1.1 eV
    b = band(150, 40, 260, 70, 'c') + band(150, 190, 260, 70, 'v')
    b += curved_jump(340, 212, 340, 84, bend=36) + electron(340, 80) + hole(340, 216)
    b += wavy(40, 302, 332, 224, PHOTON, 6, 5) + T(62, 280, 'إشعاع', 14)
    b += gap_arrow(430, 110, 190, '', 14) + T(442, 155, 'E', 14, 'start', italic=True) + T(454, 155, ' = 1.1 eV', 14, 'start')
    C('c8l1-o19-absorb.svg', 540, 320, b)
    # دايود مشع للضوء: انتقال إلكترون من حزمة التوصيل إلى حزمة التكافؤ وانبعاث ضوء
    b = band(100, 40, 260, 70, 'c') + band(100, 190, 260, 70, 'v')
    b += electron(250, 80) + curved_jump(250, 84, 250, 210, bend=36) + electron(250, 214)
    b += wavy(290, 150, 470, 150, PHOTON, 6, 4) + T(400, 185, 'λ', 15, 'end', italic=True) + T(402, 185, ' = 620 nm', 14, 'start')
    b += gap_arrow(60, 110, 190, '؟', 15)
    C('c8l1-o19-led.svg', 500, 280, b)

if __name__ == '__main__':
    o11(); o13(); o14(); o15(); o17(); o18(); o19()
