import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 8-2 (الجزء a: الدايود — الأهداف O01، O02، O03، O04، O05، O07، O12، O14، O15).
# رموز الكميات في الفصل 8 قائمة كما يطبعها الكتاب (V_b، V_d، I، R)، ورمز الدايود كما في المثال 4 (ص 237):
# مثلث يشير إلى اتجاه التيار الاصطلاحي وخط عرضي عند رأسه. دوال الدوائر منسوخة من C2-L1a.py (لا يُعدَّل).
import math

METER_FILL = '#e3dff2'; PLUS = '#c0392b'
P_FILL = '#f6cfc2'; N_FILL = '#c3d0f0'; METAL = '#9aa3ad'; HOLE = '#b03a2e'; ELEC = '#1f3f8f'; LIGHT = '#d4351c'

def _unit(x1, y1, x2, y2):
    d = math.hypot(x2 - x1, y2 - y1); return (x2 - x1) / d, (y2 - y1) / d, d

def wavy(x1, y1, x2, y2, color=LIGHT, amp=4, n=3, w=2):
    ux, uy, d = _unit(x1, y1, x2, y2); nx, ny = -uy, ux; pts = []
    for k in range(61):
        s = k / 60 * (d - 9); a = amp * math.sin(2 * math.pi * n * k / 60)
        pts.append((x1 + s * ux + a * nx, y1 + s * uy + a * ny))
    b = '<polyline points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}"/>'
    hx, hy = x2, y2; bx, by = x2 - 10 * ux, y2 - 10 * uy
    b += f'<polygon points="{hx:.1f},{hy:.1f} {bx + 5 * nx:.1f},{by + 5 * ny:.1f} {bx - 5 * nx:.1f},{by - 5 * ny:.1f}" fill="{color}"/>'
    return b

def seg(x1, y1, x2, y2, comp=None, label=None, side=1, plus='start', lsize=14, ldist=None, extra_label=None, var=False):
    """سلك وفي منتصفه عنصر: 'R' مقاوم، 'bat' بطارية (plus: الطرف الموجب)، 'lamp' مصباح، 'A'/'V'/'mA' جهاز قياس،
    'M' محرك، 'D' دايود يشير مثلثه من البداية إلى النهاية (اتجاه التيار الاصطلاحي)، 'LED' دايود مشع للضوء.
    var=True يرسم سهم البطارية المتغيرة كما في المثال 4."""
    ux, uy, d = _unit(x1, y1, x2, y2); nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    half = {'R': 26, 'bat': 13, 'lamp': 14, 'A': 15, 'V': 15, 'mA': 16, 'M': 16, 'D': 11, 'LED': 11, None: 0}[comp]
    if comp is None: return L(x1, y1, x2, y2, INK, 2.2)
    b = L(x1, y1, mx - half * ux, my - half * uy, INK, 2.2) + L(mx + half * ux, my + half * uy, x2, y2, INK, 2.2)
    P = lambda s, t: (mx + s * ux + t * nx, my + s * uy + t * ny)
    if comp == 'R':
        pts = [P(-26, 0)]
        for k in range(6): pts.append(P(-26 + (k + 0.5) * 52 / 6, 9 * (1 if k % 2 == 0 else -1)))
        pts.append(P(26, 0))
        b += '<polyline points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
    elif comp == 'bat':
        offs = [-9, -3, 3, 9]; lens = [16, 8, 16, 8]
        if plus == 'end': offs = offs[::-1]
        for o, ln in zip(offs, lens):
            a, c = P(o, -ln), P(o, ln); b += L(a[0], a[1], c[0], c[1], INK, 2.6 if ln == 16 else 3.2)
        sg = -1 if plus == 'start' else 1
        pp = P(offs[0] + 6 * sg, -24); mm = P(offs[-1] - 6 * sg, -24)
        b += T(pp[0], pp[1] + 5, '+', 15, color=PLUS, weight='bold') + T(mm[0], mm[1] + 5, '−', 15, weight='bold')
        if var:
            a, c = P(-20, 20), P(20, -20); b += ARROW(a[0], a[1], c[0], c[1], INK, 1.6, 8)
    elif comp == 'lamp':
        b += f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="14" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
        a = P(-14, 0); c = P(14, 0); l1 = P(-4, -9); l2 = P(4, -9); q1 = P(-6, 6); q2 = P(6, 6)
        b += f'<path d="M {a[0]:.1f} {a[1]:.1f} L {P(-6,0)[0]:.1f} {P(-6,0)[1]:.1f} C {l1[0]:.1f} {l1[1]:.1f} {l2[0]:.1f} {l2[1]:.1f} {P(0,0)[0]:.1f} {P(0,0)[1]:.1f} C {q1[0]:.1f} {q1[1]:.1f} {q2[0]:.1f} {q2[1]:.1f} {P(6,0)[0]:.1f} {P(6,0)[1]:.1f} L {c[0]:.1f} {c[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    elif comp in ('A', 'V', 'mA', 'M'):
        r = 15 if comp in ('A', 'V') else 16
        b += f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r}" fill="{METER_FILL}" stroke="{INK}" stroke-width="2"/>' + T(mx, my + 5, comp, 14 if comp == 'mA' else 16)
    elif comp in ('D', 'LED'):
        t1, t2, t3 = P(-11, -11), P(-11, 11), P(9, 0)
        b += f'<polygon points="{t1[0]:.1f},{t1[1]:.1f} {t2[0]:.1f},{t2[1]:.1f} {t3[0]:.1f},{t3[1]:.1f}" fill="{INK}"/>'
        b += L(t1[0], t1[1], t2[0], t2[1], INK, 2.2)  # قاعدة المثلث
        c1, c2 = P(9, -12), P(9, 12); b += L(c1[0], c1[1], c2[0], c2[1], INK, 2.8)
        b += L(mx - 11 * ux, my - 11 * uy, mx + 9 * ux, my + 9 * uy, INK, 2.2)
        if comp == 'LED':
            for s in (-7, 5):
                a = P(s, 15); c = P(s + 16, 46); b += wavy(a[0], a[1], c[0], c[1], LIGHT, 3, 2, 2)
    if label:
        dist = ldist or (half + 14 if comp != 'R' else 24)
        if comp == 'bat': dist = ldist or 42
        lp = P(0, -dist * side); b += T(lp[0], lp[1] + 5, label, lsize)
    if extra_label:
        t, s, dd = extra_label; lp = P(s, dd); b += T(lp[0], lp[1] + 5, t, lsize)
    return b

def wires(*pts): return ''.join(L(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INK, 2.2) for i in range(len(pts) - 1))
def node(x, y): return DOT(x, y, 4, INK)
def tag(x, y, s, size=16): return T(x, y, s, size, weight='bold')
def C(name, w, h, body): save(name, svg(w, h, body))
def bat_left(x, yb, yt, label=None, var=False, ldist=44):
    return seg(x, yb, x, yt, 'bat', label, side=-1, plus='end', ldist=ldist, var=var)
def iarrow(x1, y, x2, label='I', dy=24):
    return ARROW(x1, y + dy, x2, y + dy, INK, 1.8, 9) + T((x1 + x2) / 2, y + dy + 20, label, 14)

def pn_block(x, y, w, h, deplete=0.0, carriers=True, labels=True, contacts=True, seed=3):
    """قطعة دايود pn كالشكل 8-9a: يسار p (فجوات دوائر مفرغة)، يمين n (إلكترونات نقاط)، وصلة في المنتصف.
    deplete: نصف عرض المنطقة الخالية من الناقلات حول الوصلة (px)."""
    xm = x + w / 2; b = ''
    b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w/2:.1f}" height="{h}" fill="{P_FILL}" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<rect x="{xm:.1f}" y="{y:.1f}" width="{w/2:.1f}" height="{h}" fill="{N_FILL}" stroke="{INK}" stroke-width="1.6"/>'
    if contacts:
        b += f'<rect x="{x-9:.1f}" y="{y-3:.1f}" width="9" height="{h+6}" fill="{METAL}" stroke="{INK}" stroke-width="1.4"/>'
        b += f'<rect x="{x+w:.1f}" y="{y-3:.1f}" width="9" height="{h+6}" fill="{METAL}" stroke="{INK}" stroke-width="1.4"/>'
    if carriers:
        rows = max(3, int(h // 22)); cols = 4
        for r in range(rows):
            yy = y + (r + 0.5) * h / rows
            for c in range(cols):
                xp = x + 14 + c * ((w / 2 - deplete - 22) / (cols - 1 if cols > 1 else 1))
                xn = xm + deplete + 8 + c * ((w / 2 - deplete - 22) / (cols - 1 if cols > 1 else 1))
                b += f'<circle cx="{xp:.1f}" cy="{yy:.1f}" r="4.2" fill="#fff" stroke="{HOLE}" stroke-width="1.8"/>'
                b += f'<circle cx="{xn:.1f}" cy="{yy:.1f}" r="4.2" fill="{ELEC}"/>'
    if labels:
        b += T(x + w / 4, y - 10, 'النوع p', 14) + T(xm + w / 4, y - 10, 'النوع n', 14)
    return b

def legend(x, y):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="#fff" stroke="{HOLE}" stroke-width="1.8"/>' + T(x - 10, y + 5, 'فجوة', 13, 'end')
            + f'<circle cx="{x-70:.1f}" cy="{y:.1f}" r="4.2" fill="{ELEC}"/>' + T(x - 80, y + 5, 'إلكترون حر', 13, 'end'))

def marker(x, y, s, tx, ty):
    """رقم/حرف دليل داخل دائرة يشير بخط إلى (x, y)."""
    return L(tx, ty, x, y, MUTED, 1.4) + DOT(x, y, 2.5, MUTED) + f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + T(tx, ty + 5, s, 14, weight='bold')

# ───────────────────────── O01 تعريف الدايود وتركيبه
def o01():
    b = pn_block(80, 70, 300, 90, deplete=22, labels=False)
    b += L(80, 115, 30, 115, INK, 4) + L(389, 115, 440, 115, INK, 4)
    b += marker(110, 100, '1', 60, 40) + marker(230, 150, '2', 230, 200) + marker(350, 100, '3', 400, 40)
    b += legend(420, 230)
    C('c8l2-o01-pn.svg', 470, 250, b)
    b = seg(40, 60, 260, 60, 'D') + DOT(40, 60, 5, INK, '#fff') + DOT(260, 60, 5, INK, '#fff')
    b += T(40, 100, '(1)', 15, weight='bold') + T(260, 100, '(2)', 15, weight='bold')
    C('c8l2-o01-symbol.svg', 300, 120, b)

# ───────────────────────── O02 منحنى التيار–الجهد (الشكل 8-10)
def diode_I(v, vk=0.70, i0=12.0, s=0.04, cap=22.0):
    return min(cap, i0 * (math.exp((v - vk) / s) - math.exp(-vk / s)))
def iv_pts(lo=-3.0, hi=1.0, **kw):
    pts = []; v = lo
    while v <= hi + 1e-9:
        i = diode_I(v, **kw); pts.append((v, i))
        if i >= kw.get('cap', 22.0): break
        v += 0.005
    return pts
def o02():
    graph('c8l2-o02-iv.svg', [{'pts': iv_pts(), 'color': BLUE}], (-3, 1), (-5, 20), 'فرق الجهد (V)', 'التيار الكهربائي (mA)', 0.5, 5, w=480, h=360)
    X, Y = graph.last
    ex = ''.join(DOT(X(v), Y(i), 5, INK) + T(X(v) + dx, Y(i) + dy, s, 16, weight='bold') for v, i, s, dx, dy in
                 [(-2.0, diode_I(-2.0), 'A', 0, -14), (0.3, diode_I(0.3), 'B', -4, -14), (0.71, diode_I(0.71), 'C', -18, 4)])
    graph('c8l2-o02-points.svg', [{'pts': iv_pts(), 'color': BLUE}], (-3, 1), (-5, 20), 'فرق الجهد (V)', 'التيار الكهربائي (mA)', 0.5, 5, w=480, h=360, extra=ex)
    # فرعان متوازيان كالشكل 8-18: دايود ومصباح في كل فرع، والدايودان متعاكسان
    b = bat_left(50, 230, 60) + wires((50, 60), (330, 60)) + wires((50, 230), (330, 230))
    b += seg(190, 60, 190, 140, 'D') + seg(190, 140, 190, 230, 'lamp', 'L_1', side=1, ldist=30)
    b += seg(330, 140, 330, 60, 'D') + seg(330, 140, 330, 230, 'lamp', 'L_2', side=1, ldist=30)
    b += node(190, 60) + node(190, 230)
    C('c8l2-o02-lamps.svg', 400, 260, b)
    # ثلاث دوائر كالشكل 8-17
    W = 250; b = ''
    for k in range(3):
        ox = k * W
        b += bat_left(ox + 40, 210, 80, ldist=40) + wires((ox + 200, 80), (ox + 200, 120)) + seg(ox + 200, 120, ox + 200, 180, 'lamp') + wires((ox + 200, 180), (ox + 200, 210), (ox + 40, 210))
        if k == 0: b += wires((ox + 40, 80), (ox + 80, 80)) + seg(ox + 160, 80, ox + 80, 80, 'D') + wires((ox + 160, 80), (ox + 200, 80))
        if k == 1: b += wires((ox + 40, 80), (ox + 60, 80)) + seg(ox + 60, 80, ox + 120, 80, 'D') + seg(ox + 180, 80, ox + 120, 80, 'D') + wires((ox + 180, 80), (ox + 200, 80))
        if k == 2:
            b += wires((ox + 40, 80), (ox + 80, 80), (ox + 80, 50)) + wires((ox + 80, 80), (ox + 80, 110))
            b += seg(ox + 80, 50, ox + 160, 50, 'D') + seg(ox + 160, 110, ox + 80, 110, 'D')
            b += wires((ox + 160, 50), (ox + 160, 110)) + wires((ox + 160, 80), (ox + 200, 80)) + node(ox + 80, 80) + node(ox + 160, 80)
        b += tag(ox + 125, 245, f'({k+1})', 16)
    for k in (1, 2): b += L(k * W - 10, 30, k * W - 10, 250, GRID, 1.5)
    C('c8l2-o02-three.svg', 3 * W - 10, 265, b)

# ───────────────────────── O03 الدايود المشع للضوء
def o03():
    W = 280; b = ''
    for k in range(2):
        ox = k * W
        b += bat_left(ox + 50, 220, 70) + wires((ox + 50, 70), (ox + 80, 70)) + seg(ox + 80, 70, ox + 200, 70, 'R') + wires((ox + 200, 70), (ox + 220, 70))
        b += (seg(ox + 220, 70, ox + 220, 220, 'LED') if k == 0 else seg(ox + 220, 220, ox + 220, 70, 'LED')) + wires((ox + 220, 220), (ox + 50, 220))
        b += tag(ox + 140, 262, f'({k+1})')
    b += L(W - 5, 30, W - 5, 270, GRID, 1.5)
    C('c8l2-o03-circuits.svg', 2 * W, 280, b)
    # وصلة دايود منحاز أماميًّا: إلكترونات تتجه من n نحو الوصلة وفجوات من p نحوها، وموضع X عند الوصلة
    b = pn_block(80, 110, 320, 100, deplete=0, carriers=False)
    for r in range(3):
        yy = 130 + r * 30
        for c in range(3):
            xp = 100 + c * 36; xn = 290 + c * 36
            b += f'<circle cx="{xp:.1f}" cy="{yy:.1f}" r="4.2" fill="#fff" stroke="{HOLE}" stroke-width="1.8"/>' + ARROW(xp + 7, yy, xp + 25, yy, HOLE, 1.6, 6)
            b += f'<circle cx="{xn+22:.1f}" cy="{yy:.1f}" r="4.2" fill="{ELEC}"/>' + ARROW(xn + 15, yy, xn - 3, yy, ELEC, 1.6, 6)
    b += wavy(240, 105, 262, 55, LIGHT, 3.5, 3, 2.2) + wavy(240, 105, 216, 55, LIGHT, 3.5, 3, 2.2)
    b += marker(240, 160, 'X', 240, 245)
    b += L(71, 160, 30, 160, INK, 2.2) + L(409, 160, 450, 160, INK, 2.2)
    b += T(30, 145, '+', 18, color=PLUS, weight='bold') + T(450, 145, '−', 18, weight='bold')
    b += legend(450, 280)
    C('c8l2-o03-junction.svg', 480, 300, b)

# ───────────────────────── O05 الحسابات في دائرة الدايود (المثال 4)
def ex_circ(name, r_label, i_label, right, vb_label='V_b', var=True, w=520, h=290, vlabel=None):
    b = bat_left(70, 250, 60, vb_label, var=var, ldist=46) + wires((70, 60), (170, 60)) + seg(170, 60, 290, 60, 'R', r_label, ldist=26) + wires((290, 60), (380, 60))
    if i_label: b += iarrow(200, 60, 270, i_label)
    b += right + wires((380, 250), (70, 250))
    C(name, w, h, b)
def o05():
    ex_circ('c8l2-o05-a.svg', 'R = 330 Ω', 'I = 14 mA', seg(380, 60, 380, 250, 'D', 'V_d = 0.70 V', side=1, ldist=66))
    ex_circ('c8l2-o05-e1.svg', 'R = 560 Ω', 'I = 8.0 mA', seg(380, 60, 380, 250, 'D', 'V_d = 0.70 V', side=1, ldist=66))
    ex_circ('c8l2-o05-two.svg', 'R = 470 Ω', 'I = 10 mA', seg(380, 60, 380, 155, 'D', 'V_d = 0.70 V', side=1, ldist=66) + seg(380, 155, 380, 250, 'D', 'V_d = 0.70 V', side=1, ldist=66))
    ex_circ('c8l2-o05-led.svg', 'R = 360 Ω', None, seg(380, 60, 380, 250, 'LED') + L(420, 110, 420, 200, MUTED, 1.2) + L(412, 110, 428, 110, MUTED, 1.2) + L(412, 200, 428, 200, MUTED, 1.2) + T(432, 160, '1.8 V', 14, 'start'),
            vb_label='9.0 V', var=False, w=490)
    ex_circ('c8l2-o05-rev.svg', 'R = 470 Ω', None, seg(380, 250, 380, 60, 'D'), vb_label='6.0 V', var=False)
    # منحنيا دايودين مشعين للضوء كالشكل 8-23
    def led(vk):
        pts = []; v = 0.0
        while v <= 3.0:
            i = 0.040 * math.exp((v - vk) / 0.09) - 0.040 * math.exp(-vk / 0.09)
            pts.append((v, min(i, 0.05)))
            if i >= 0.05: break
            v += 0.01
        return pts
    X0, Y0 = None, None
    # المحور الأفقي بخطوة 0.2 V ليُقرأ الجهد من الشبكة دون طباعة القيمة المطلوبة على الرسم (القاعدة X)
    graph('c8l2-o05-ledsiv.svg', [{'pts': led(1.8), 'color': RED}, {'pts': led(2.4), 'color': GREEN}], (0, 3), (0, 0.05), 'فرق الجهد (V)', 'التيار (A)', 0.2, 0.01, w=560, h=360)
    X, Y = graph.last
    ex = L(X(0), Y(0.040), X(2.4), Y(0.040), MUTED, 1.4, '5 4')
    for v, s, c in [(1.8, '(1)', RED), (2.4, '(2)', GREEN)]:
        ex += L(X(v), Y(0.040), X(v), Y(0), MUTED, 1.4, '5 4') + DOT(X(v), Y(0.040), 4.5, c) + T(X(v) - 26, Y(0.046), s, 15, color=c, weight='bold')
    graph('c8l2-o05-ledsiv.svg', [{'pts': led(1.8), 'color': RED}, {'pts': led(2.4), 'color': GREEN}], (0, 3), (0, 0.05), 'فرق الجهد (V)', 'التيار (A)', 0.2, 0.01, w=560, h=360, extra=ex)

# ───────────────────────── O07 الانحياز الأمامي والعكسي (الشكل 8-9b، c)
def bias_panel(ox, forward, label):
    b = pn_block(ox + 50, 140, 220, 70, carriers=False, contacts=False)
    b += wires((ox + 50, 175), (ox + 20, 175), (ox + 20, 60), (ox + 110, 60)) + seg(ox + 110, 60, ox + 170, 60, 'bat', plus='start' if forward else 'end')
    b += seg(ox + 170, 60, ox + 270, 60, 'R', 'R', side=1, ldist=24) + wires((ox + 270, 60), (ox + 300, 60), (ox + 300, 175), (ox + 270, 175))
    b += tag(ox + 160, 250, label)
    return b
def o07():
    b = bias_panel(0, True, '(1)') + bias_panel(330, False, '(2)') + L(320, 30, 320, 260, GRID, 1.5)
    C('c8l2-o07-bias.svg', 650, 270, b)

# ───────────────────────── O12 طبقة النضوب
def o12():
    b = pn_block(80, 70, 300, 90, deplete=26)
    b += L(80, 115, 30, 115, INK, 4) + L(389, 115, 440, 115, INK, 4)
    b += marker(130, 115, '1', 120, 205) + marker(230, 115, '2', 230, 205) + marker(335, 115, '3', 340, 205)
    b += legend(420, 245)
    C('c8l2-o12-points.svg', 470, 265, b)
    # لحظة تكوّن الوصلة: إلكترونات تعبر من n إلى p
    b = pn_block(80, 70, 300, 110, deplete=0, carriers=True, contacts=False)
    for yy in (95, 125, 155):
        b += ARROW(250, yy, 205, yy, ELEC, 2, 8)
    b += T(230, 215, 'الوصلة', 13) + L(230, 70, 230, 198, MUTED, 1.2, '4 3')
    b += legend(420, 250)
    C('c8l2-o12-diffuse.svg', 470, 270, b)

# ───────────────────────── O14 التقويم
def o14():
    # جهد الدخل المتناوب وجهد الخرج بعد دايود واحد
    def sine(half=False):
        pts = []
        for k in range(201):
            t = 2.0 * k / 200; v = math.sin(2 * math.pi * t)
            pts.append((t, max(v, 0) if half else v))
        return pts
    w, h = 300, 220; parts = []
    for k, (title, half) in enumerate([('جهد الدخل', False), ('جهد الخرج', True)]):
        ox = k * (w + 20); L0, R0, T0, B0 = ox + 40, ox + w - 10, 40, 200
        Xf = lambda t: L0 + t / 2.0 * (R0 - L0 - 10); Yf = lambda v: (T0 + B0) / 2 - v * 60
        s = ARROW(L0, Yf(0), R0, Yf(0), INK, 1.8, 9) + ARROW(L0, B0, L0, T0 - 10, INK, 1.8, 9)
        s += T(R0 - 4, Yf(0) + 20, 't', 15, italic=True) + T(L0 + 14, T0 - 4, 'V', 15, 'start') + T(L0 - 12, Yf(0) + 5, '0', 13, color=MUTED)
        s += '<polyline points="' + ' '.join(f'{Xf(t):.1f},{Yf(v):.1f}' for t, v in sine(half)) + f'" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        s += T((L0 + R0) / 2, 22, title, 15, weight='bold')
        parts.append(s)
    C('c8l2-o14-waves.svg', 2 * w + 20, h, ''.join(parts) + L(w + 10, 20, w + 10, 210, GRID, 1.5))
    # (1) دايود واحد على التوالي مع المحرك (2) أربعة دايودات (قنطرة) والمحرك في وسطها
    b = ''
    b += DOT(40, 80, 5, INK, '#fff') + DOT(40, 200, 5, INK, '#fff') + T(40, 62, 'a', 15, italic=True) + T(40, 230, 'b', 15, italic=True)
    b += seg(45, 80, 160, 80, 'D') + wires((160, 80), (220, 80)) + seg(220, 80, 220, 200, 'M') + wires((220, 200), (45, 200))
    b += tag(130, 285, '(1)')
    # (2) قنطرة كالشكل 8-22c: عمودان رأسيان بين السلكين العلوي (a) والسفلي (b)، والمحرك أفقيًّا بين منتصفيهما.
    # العمود الأيسر: D1 من العلوي إلى المنتصف الأيسر (سهمه إلى أسفل)، وD3 من السفلي إلى المنتصف الأيسر (سهمه إلى أعلى)؛
    # العمود الأيمن: D2 من المنتصف الأيمن إلى العلوي (سهمه إلى أعلى)، وD4 من المنتصف الأيمن إلى السفلي (سهمه إلى أسفل).
    ox = 290; yt, ym, yb = 70, 160, 250; xl, xr = ox + 110, ox + 240; cx = (xl + xr) / 2
    b += wires((ox + 30, yt), (xr, yt)) + wires((ox + 30, yb), (xr, yb))
    b += seg(xl, yt, xl, ym, 'D') + seg(xl, yb, xl, ym, 'D') + seg(xr, ym, xr, yt, 'D') + seg(xr, ym, xr, yb, 'D')
    b += wires((xl, ym), (cx - 16, ym)) + seg(cx - 30, ym, cx + 30, ym, 'M') + wires((cx + 16, ym), (xr, ym))
    b += DOT(ox + 30, yt, 5, INK, '#fff') + DOT(ox + 30, yb, 5, INK, '#fff')
    b += T(ox + 30, yt - 14, 'a', 15, italic=True) + T(ox + 30, yb + 26, 'b', 15, italic=True)
    for p in ((xl, yt), (xl, ym), (xl, yb), (xr, ym)): b += node(*p)
    for x, y, t, a in [(xl - 22, (yt + ym) / 2 + 5, 'D_1', 'end'), (xl - 22, (ym + yb) / 2 + 5, 'D_3', 'end'),
                       (xr + 22, (yt + ym) / 2 + 5, 'D_2', 'start'), (xr + 22, (ym + yb) / 2 + 5, 'D_4', 'start')]:
        b += T(x, y, t, 14, a)
    b += tag(cx, 285, '(2)')
    b += L(270, 30, 270, 290, GRID, 1.5)
    C('c8l2-o14-motor.svg', 600, 300, b)

# ───────────────────────── O15 مختبر الفيزياء: تيار الدايود وجهده
def o15():
    b = seg(60, 250, 60, 60, 'bat', '0–12 V DC', side=-1, plus='end', ldist=58, var=True)
    b += wires((60, 60), (110, 60)) + seg(110, 60, 230, 60, 'R', '100 Ω', ldist=26) + wires((230, 60), (300, 60))
    b += seg(300, 60, 300, 250, 'D') + T(270, 160, 'دايود', 13, 'end')
    b += node(300, 60) + node(300, 250) + wires((300, 60), (380, 60)) + seg(380, 60, 380, 250, 'V') + wires((380, 250), (300, 250))
    b += T(398, 120, '+', 15, color=PLUS, weight='bold') + T(398, 205, '−', 15, weight='bold')
    b += wires((300, 250), (220, 250)) + seg(220, 250, 140, 250, 'mA') + wires((140, 250), (60, 250))
    b += T(205, 236, '+', 15, color=PLUS, weight='bold') + T(155, 236, '−', 15, weight='bold')
    C('c8l2-o15-circuit.svg', 430, 290, b)
    def rise(vk, s):
        pts = []; v = 0.0
        while v <= 2.0:
            i = 40 * math.exp((v - vk) / s) - 40 * math.exp(-vk / s)
            pts.append((v, min(i, 42)))
            if i >= 42: break
            v += 0.005
        return pts
    X, Y = None, None
    graph('c8l2-o15-curves.svg', [{'pts': rise(0.78, 0.045), 'color': BLUE}, {'pts': rise(1.95, 0.06), 'color': RED}, {'pts': [(0, 0), (2.0, 20)], 'color': GREEN}],
          (0, 2.0), (0, 40), 'الهبوط في الجهد (V)', 'التيار (mA)', 0.2, 5, w=520, h=360)
    X, Y = graph.last
    ex = T(X(0.82) + 16, Y(30), '(1)', 15, color=BLUE, weight='bold') + T(X(1.98) - 22, Y(36), '(2)', 15, color=RED, weight='bold') + T(X(1.45), Y(14.5) - 16, '(3)', 15, color=GREEN, weight='bold')
    graph('c8l2-o15-curves.svg', [{'pts': rise(0.78, 0.045), 'color': BLUE}, {'pts': rise(1.95, 0.06), 'color': RED}, {'pts': [(0, 0), (2.0, 20)], 'color': GREEN}],
          (0, 2.0), (0, 40), 'الهبوط في الجهد (V)', 'التيار (mA)', 0.2, 5, w=520, h=360, extra=ex)

if __name__ == '__main__':
    o01(); o02(); o03(); o05(); o07(); o12(); o14(); o15()
