import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 7-1 (الجزء b: الأهداف O10–O18): جهاز طيف الامتصاص (كالشكل 7-7a ص195)، مطابقة طيف الامتصاص بطيف الانبعاث،
# طيف الهيدروجين المرئي (كالشكل 8-7 ص196)، المسار الحلزوني لإلكترون نموذج الكواكب (ص196)، مخطط مستويات طاقة الهيدروجين
# (كالشكل 12-7 ص200)، مداران حول النواة، سلم مستويات الطاقة (كالشكل 10-7 ص197)، انتقالات الفوتونات (كالشكل 11-7 ص198).
# اصطلاح الفصل 7: E وn وr مائلة، والوحدات قائمة؛ طيف الانبعاث خطوط ملونة على أسود، وطيف الامتصاص خطوط معتمة على طيف مستمر.
# (الدوال wl_rgb وstrip وwavy منسوخة من C7-L1a.py وC7-L1c.py دون تعديلهما.)
import math

LEVEL = '#5aa0d8'; PHOTON = '#d0312d'; TRANS = '#1f2a44'
LO, HI = 400, 750
# ألوان خطوط الهيدروجين كما يسردها الكتاب ص196: الأحمر، والأخضر، والأزرق، والبنفسجي (486 nm أخضر)
HCOL = {410: '#7a00d6', 434: '#2a3cff', 486: '#2fbf3a', 656: '#ff1a1a'}

def C(name, w, h, body): save(name, svg(w, h, body))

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

_gid = [0]
def strip(x, y, w, h, kind, lines=(), nums=False, numsize=12, tw=3.2, col=None):
    X = lambda nm: x + (nm - LO) / (HI - LO) * w
    b = ''
    if kind in ('cont', 'abs'):
        _gid[0] += 1; gid = f'b7g{_gid[0]}'
        stops = ''.join(f'<stop offset="{(nm - LO) / (HI - LO):.3f}" stop-color="{wl_rgb(nm)}"/>' for nm in range(LO, HI + 1, 10))
        b += f'<defs><linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>'
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})" stroke="{INK}" stroke-width="1.2"/>'
        for nm in lines:
            b += f'<rect x="{X(nm) - tw / 2:.1f}" y="{y}" width="{tw}" height="{h}" fill="#111"/>'
    else:
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0b0b0f" stroke="{INK}" stroke-width="1.2"/>'
        for nm in lines:
            b += f'<rect x="{X(nm) - tw / 2:.1f}" y="{y + 2}" width="{tw}" height="{h - 4}" fill="{(col or {}).get(nm, wl_rgb(nm))}"/>'
    if nums:
        for nm in lines:
            b += T(X(nm), y + h + 16, f'{nm}', numsize)
    return b

def scale(x, y, w, size=13):
    return T(x, y, f'{LO} nm', size, 'start', MUTED) + T(x + w, y, f'{HI} nm', size, 'end', MUTED)

def tag(x, y, s, size=15):
    return f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, s, size, weight='bold')

def wavy(x1, y1, x2, y2, color=PHOTON, amp=6, waves=3.5, w=2.2, arrow=True):
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; px, py = -uy, ux
    end = d - (10 if arrow else 0); pts = []
    for k in range(121):
        s = end * k / 120; a = amp * math.sin(2 * math.pi * waves * s / end)
        pts.append((x1 + ux * s + px * a, y1 + uy * s + py * a))
    b = '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'
    if arrow: b += ARROW(pts[-1][0] - ux * 2, pts[-1][1] - uy * 2, x2, y2, color, w, 10)
    return b

def nucleus(x, y, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e2574c" stroke="{INK}" stroke-width="1.4"/>' + T(x, y + 5, '+', 15, color='#fff', weight='bold')

def electron(x, y, r=8, fill='#5aa0d8'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.3"/>' + T(x, y + 4.5, '−', 13, color='#fff', weight='bold')


# ───────── O10: جهاز طيف الامتصاص، والشاشة عليها «؟» (لا يُرسم الناتج)
def o10_setup():
    w, h = 660, 250; b = ''
    b += RECT(24, 100, 74, 46, INK, '#9aa5b4', 2) + RECT(98, 110, 12, 26, INK, '#cfd5de', 1.5)
    b += T(61, 172, 'جهاز عرض الضوء', 13)
    b += '<polygon points="110,113 215,117 215,129 110,133" fill="#fffbe6" stroke="#d8c97f" stroke-width="1"/>'
    b += T(160, 100, 'ضوء أبيض', 13, color=MUTED)
    b += f'<rect x="215" y="78" width="92" height="90" fill="#ffd98a" opacity="0.75" stroke="{ORANGE}" stroke-width="1.5"/>'
    b += T(261, 190, 'عيّنة غاز بارد', 13) + T(261, 208, '(بخار الصوديوم)', 13)
    b += '<polygon points="307,117 375,119 375,127 307,129" fill="#fffbe6" stroke="#d8c97f" stroke-width="1"/>'
    b += f'<polygon points="375,178 433,74 491,178" fill="#cfe6f7" stroke="{INK}" stroke-width="1.8"/>'
    b += T(433, 202, 'منشور', 13)
    b += '<polygon points="468,126 590,60 590,190 468,134" fill="#eeeeee" opacity="0.7"/>'
    b += f'<rect x="590" y="50" width="34" height="150" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
    b += T(607, 134, '؟', 26, weight='bold')
    b += T(607, 222, 'شاشة', 13)
    C('c7l1-o10-setup.svg', w, h, b)


# ───────── O10: طيف انبعاث غاز X (خطوط عند 468 و515 و640 nm)
def o10_emis():
    w, h = 560, 140; x, sw = 30, 500; b = ''
    b += T(w / 2, 24, 'طيف انبعاث الغاز X', 15, weight='bold')
    b += strip(x, 40, sw, 50, 'emis', (468, 515, 640), nums=True)
    b += scale(x, 128, sw)
    C('c7l1-o10-emis.svg', w, h, b)


# ───────── O10: طيف امتصاص عيّنة، وأربعة أطياف انبعاث مرقمة (المطابق: 2)
def o10_match():
    w, h = 600, 420; x, sw = 70, 500; b = ''
    b += T(x + sw / 2, 22, 'طيف امتصاص عيّنة غاز مجهول', 14, weight='bold')
    b += strip(x, 32, sw, 44, 'abs', (450, 545, 610))
    b += T(x + sw / 2, 112, 'أطياف انبعاث أربعة غازات', 14, weight='bold')
    rows = [('1', (470, 570, 640)), ('2', (450, 545, 610)), ('3', (450, 545, 690)), ('4', (425, 505, 585, 700))]
    y = 124
    for t, ls in rows:
        b += tag(36, y + 20, t) + strip(x, y, sw, 40, 'emis', ls)
        y += 64
    b += scale(x, y + 4, sw)
    C('c7l1-o10-match.svg', w, h, b)


# ───────── O10 (مقالي): طيف انبعاث الغاز X وطيف امتصاص عيّنة
def o10_compare():
    w, h = 580, 270; x, sw = 50, 500; b = ''
    b += T(x + sw / 2, 22, 'طيف انبعاث الغاز X', 14, weight='bold')
    b += strip(x, 32, sw, 44, 'emis', (468, 515, 640), nums=True)
    b += T(x + sw / 2, 138, 'طيف امتصاص العيّنة Y', 14, weight='bold')
    b += strip(x, 148, sw, 44, 'abs', (468, 515, 589, 640), nums=True)
    b += scale(x, 254, sw)
    C('c7l1-o10-compare.svg', w, h, b)


# ───────── O12: طيفا انبعاث مرقمان: (1) أربعة خطوط (الهيدروجين)، (2) خطوط كثيرة
def o12_two():
    w, h = 600, 200; x, sw = 70, 500; b = ''
    b += tag(36, 52, '1') + strip(x, 30, sw, 44, 'emis', (410, 434, 486, 656), col=HCOL)
    many = (413, 427, 455, 471, 493, 518, 535, 553, 577, 585, 600, 614, 631, 649, 660, 668, 706, 728)
    b += tag(36, 132, '2') + strip(x, 110, sw, 44, 'emis', many, tw=2.6)
    b += scale(x, 180, sw)
    C('c7l1-o12-two.svg', w, h, b)


# ───────── O12: الطيف المرئي لذرة الهيدروجين (كالشكل 8-7)
def o12_h():
    w, h = 560, 120; x, sw = 30, 500; b = ''
    b += strip(x, 16, sw, 56, 'emis', (410, 434, 486, 656), nums=True, col=HCOL)
    b += T(x, 108, 'nm', 13, 'start', MUTED)
    C('c7l1-o12-h.svg', w, h, b)


# ───────── O13: مسار حلزوني لإلكترون يقترب من النواة
def o13_spiral():
    w, h = 420, 320; cx, cy = 210, 160; b = ''
    pts = []
    for k in range(0, 721):
        t = k / 720 * 3.2 * 2 * math.pi
        r = 130 * (1 - k / 720) + 14 * (k / 720)
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{MUTED}" stroke-width="1.8" stroke-dasharray="6 4"/>'
    # أسهم اتجاه على المسار
    for k in (90, 300, 520):
        x1, y1 = pts[k]; x2, y2 = pts[k + 8]
        b += ARROW(x1, y1, x2, y2, INK, 1.8, 10)
    b += nucleus(cx, cy)
    b += electron(pts[0][0], pts[0][1])
    b += T(pts[0][0] + 12, pts[0][1] - 18, 'إلكترون', 13, 'start')
    b += L(cx + 8, cy + 8, cx + 150, cy + 140, MUTED, 1.2) + T(cx + 154, cy + 150, 'النواة', 13, 'start')
    C('c7l1-o13-spiral.svg', w, h, b)


# ───────── O14: مخطط مستويات طاقة الهيدروجين n = 1…6 ومستوى اللانهاية (0.00 eV)
FRAC = {0.0: 0.0, -0.38: 0.075, -0.54: 0.125, -0.85: 0.215, -1.51: 0.38, -3.40: 0.635, -13.6: 1.0}
LEVS = [(1, '−13.6 eV', -13.6), (2, '−3.40 eV', -3.40), (3, '−1.51 eV', -1.51), (4, '−0.85 eV', -0.85), (5, '−0.54 eV', -0.54), (6, '−0.38 eV', -0.38)]

def o14_levels():
    w, h = 470, 430; x1, x2 = 120, 330; top, bot = 40, 400; b = ''
    yv = lambda E: top + (bot - top) * FRAC[E]
    y0 = yv(0.0)
    b += L(x1, y0, x2, y0, MUTED, 2, '7 5') + T(x1 - 8, y0 + 5, '0.00 eV', 14, 'end') + T(x2 + 8, y0 + 5, 'n = ∞', 14, 'start', MUTED, italic=True)
    for n, lab, E in LEVS:
        y = yv(E)
        b += L(x1, y, x2, y, LEVEL, 2.4) + T(x1 - 8, y + 5, lab, 14, 'end')
        b += T(x2 + 8, y + 5, f'E_{n}', 15, 'start', italic=True) + T(x2 + 36, y + 5, f'n = {n}', 14, 'start', MUTED, italic=True)
    b += ARROW(40, bot, 40, top - 10, INK, 1.8, 10) + T(26, (top + bot) / 2, 'الطاقة تتزايد', 13, rotate=-90)
    C('c7l1-o14-levels.svg', w, h, b)


# ───────── O16: مداران حول النواة: الإلكترون A في n = 1 والإلكترون B في n = 3 (ليس بمقياس رسم)
def o16_orbits():
    w, h = 420, 340; cx, cy = 210, 170; b = ''
    for r, n in ((48, 1), (140, 3)):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{MUTED}" stroke-width="1.6"/>'
    b += nucleus(cx, cy)
    ax, ay = cx + 48 * math.cos(math.radians(40)), cy - 48 * math.sin(math.radians(40))
    bx, by = cx + 140 * math.cos(math.radians(140)), cy - 140 * math.sin(math.radians(140))
    b += electron(ax, ay) + T(ax + 14, ay - 8, 'A', 16, 'start', weight='bold')
    b += electron(bx, by) + T(bx - 14, by - 8, 'B', 16, 'end', weight='bold')
    b += T(cx + 34, cy + 58, 'n = 1', 14, 'start', MUTED, italic=True)
    b += T(cx + 100, cy + 128, 'n = 3', 14, 'start', MUTED, italic=True)
    b += T(cx, cy + 30, 'النواة', 12)
    C('c7l1-o16-orbits.svg', w, h, b)


# ───────── O17: تشبيه مستويات الطاقة بدرجات سلم يتناقص الارتفاع بينها (كالشكل 10-7)
def o17_ladder():
    w, h = 660, 330; b = ''
    ys = [270, 160, 112, 86, 70]   # الأول … الخامس: التباعد يتناقص كلما صعدنا
    names = ['الأول (حالة الاستقرار)', 'الثاني', 'الثالث', 'الرابع', 'الخامس']
    xl1, xl2 = 140, 250
    for y, nm in zip(ys, names):
        b += L(xl1, y, xl2, y, LEVEL, 2.4) + T(xl1 - 8, y + 5, nm, 13, 'end')
    b += L(xl1, 310, xl2, 310, MUTED, 1.6, '5 4') + T(xl1 - 8, 315, 'النواة', 13, 'end')
    b += ARROW(285, 300, 285, 50, ORANGE, 3, 12) + T(305, 180, 'طاقة متزايدة', 13, rotate=-90)
    # الدرج
    xs = 340; pts = [(xs, 310), (xs, ys[0])]
    x = xs
    for i, y in enumerate(ys):
        x += 46
        pts.append((x, y))
        if i + 1 < len(ys): pts.append((x, ys[i + 1]))
    pts += [(x + 40, ys[-1]), (x + 40, 310)]
    b += '<polygon points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in pts) + f'" fill="#f3dcc0" stroke="{INK}" stroke-width="1.6"/>'
    b += T(480, 300, 'درجات سلّم', 13)
    C('c7l1-o17-ladder.svg', w, h, b)


# ───────── O17: ثلاثة انتقالات انبعاث بين E3 وE2 وE1 مرقمة (1) و(2) و(3) (كالشكل 11-7)
def o17_trans():
    w, h = 480, 330; x1, x2 = 90, 400; b = ''
    y = {3: 70, 2: 150, 1: 285}
    for n in (3, 2, 1):
        b += L(x1, y[n], x2, y[n], LEVEL, 2.4) + T(x1 - 10, y[n] + 5, f'E_{n}', 16, 'end', italic=True)
    b += T(x2 + 6, y[1] + 22, 'حالة الاستقرار', 12, 'end', MUTED)
    for xa, a, c, t in ((150, 3, 1, '1'), (250, 2, 1, '2'), (350, 3, 2, '3')):
        b += f'<circle cx="{xa}" cy="{y[a]}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        b += ARROW(xa, y[a] + 7, xa, y[c] - 7, TRANS, 2.2, 10)
        b += f'<circle cx="{xa}" cy="{y[c]}" r="7" fill="#3b7bd0" stroke="{INK}" stroke-width="1"/>'
        ym = y[a] + 30
        b += wavy(xa + 6, ym, xa + 64, ym - 14, amp=5, waves=2.5)
        b += tag(xa - 22, (y[a] + y[c]) / 2 + 12, t, 13)
    C('c7l1-o17-trans.svg', w, h, b)


if __name__ == '__main__':
    for f in (o10_setup, o10_emis, o10_match, o10_compare, o12_two, o12_h, o13_spiral, o14_levels, o16_orbits, o17_ladder, o17_trans):
        f()
