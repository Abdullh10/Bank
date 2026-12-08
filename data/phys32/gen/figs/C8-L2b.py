import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 8-2 الأدوات الإلكترونية — الجزء b (الأهداف O06، O08، O09، O13): رموز ترانزستور npn وpnp وتركيب طبقاتهما
# كالشكل 8-12 (ص239: دائرة صفراء، والسهم على الباعث يبين اتجاه التيار الاصطلاحي؛ النوع p وردي والنوع n أزرق)،
# ودائرة ترانزستور npn تضخّم الجهد كالشكل 8-13 (ص239)، ودائرة بأميترات وفولتمتر كالشكل 8-20 (ص248).
# رموز الفصل 8 قائمة كالفصل 2: R_B، R_C، I_B، I_C، V_B، V_C، B، C، E. دوال الدوائر منسوخة من C2-L1a.py (بلا تعديل له).
import math

METER_FILL = '#e3dff2'; PLUS = '#c0392b'; TR_FILL = '#fbe27a'; P_FILL = '#f6c3b3'; N_FILL = '#b9c8ea'; CUR = '#1f5fa8'


def _unit(x1, y1, x2, y2):
    d = math.hypot(x2 - x1, y2 - y1); return (x2 - x1) / d, (y2 - y1) / d, d


def seg(x1, y1, x2, y2, comp=None, label=None, side=1, plus='start', lsize=14, ldist=None, extra_label=None):
    """سلك وفي منتصفه عنصر: 'R' مقاومة، 'bat' بطارية (plus = الطرف الموجب)، 'A' أميتر، 'V' فولتمتر (منسوخة من C2-L1a.py)."""
    ux, uy, d = _unit(x1, y1, x2, y2); nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    half = {'R': 26, 'bat': 13, 'A': 15, 'V': 15, None: 0}[comp]
    if comp is None: return L(x1, y1, x2, y2, INK, 2.2)
    b = L(x1, y1, mx - half * ux, my - half * uy, INK, 2.2) + L(mx + half * ux, my + half * uy, x2, y2, INK, 2.2)
    P = lambda s, t: (mx + s * ux + t * nx, my + s * uy + t * ny)
    if comp == 'R':
        pts = [P(-26, 0)] + [P(-26 + (k + 0.5) * 52 / 6, 9 * (1 if k % 2 == 0 else -1)) for k in range(6)] + [P(26, 0)]
        b += '<polyline points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
    elif comp == 'bat':
        offs = [-9, -3, 3, 9]; lens = [16, 8, 16, 8]
        if plus == 'end': offs = offs[::-1]
        for o, ln in zip(offs, lens):
            a, c = P(o, -ln), P(o, ln); b += L(a[0], a[1], c[0], c[1], INK, 2.6 if ln == 16 else 3.2)
        sg = -1 if plus == 'start' else 1
        pp = P(offs[0] + 6 * sg, -22); mm = P(offs[-1] - 6 * sg, -22)
        b += T(pp[0], pp[1] + 5, '+', 15, color=PLUS, weight='bold') + T(mm[0], mm[1] + 5, '−', 15, weight='bold')
    elif comp in ('A', 'V'):
        b += f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="15" fill="{METER_FILL}" stroke="{INK}" stroke-width="2"/>' + T(mx, my + 5.5, comp, 16)
    if label:
        dist = ldist or (half + 14 if comp != 'R' else 24)
        if comp == 'bat': dist = ldist or 42
        lp = P(0, -dist * side); b += T(lp[0], lp[1] + 5, label, lsize)
    if extra_label:
        t, s, dd = extra_label; lp = P(s, dd); b += T(lp[0], lp[1] + 5, t, lsize)
    return b


def wires(*pts): return ''.join(L(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INK, 2.2) for i in range(len(pts) - 1))
def C(name, w, h, body): save(name, svg(w, h, body))


def transistor(cx, cy, kind='npn', r=32, labels=True, lead=30, fill=TR_FILL):
    """رمز الترانزستور كالشكل 8-12: دائرة صفراء، وخط القاعدة رأسي، والجامع إلى أعلى والباعث إلى أسفل يمينًا.
    npn: السهم على الباعث يتجه إلى الخارج (بعيدًا عن القاعدة)؛ pnp: يتجه إلى الداخل (نحو القاعدة).
    يعيد (svg, B, C, E) حيث B وC وE إحداثيات أطراف التوصيل."""
    bx = cx - 9; b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
    Bt = (cx - r - lead, cy); Ct = (cx + 17, cy - r - lead + 6); Et = (cx + 17, cy + r + lead - 6)
    b += L(Bt[0], cy, bx, cy, INK, 2.2) + L(bx, cy - 17, bx, cy + 17, INK, 3.2)
    b += L(bx, cy - 8, cx + 17, cy - 24, INK, 2.2) + L(cx + 17, cy - 24, Ct[0], Ct[1], INK, 2.2)
    ex0, ey0, ex1, ey1 = bx, cy + 8, cx + 17, cy + 24
    b += L(ex0, ey0, ex1, ey1, INK, 2.2) + L(ex1, ey1, Et[0], Et[1], INK, 2.2)
    a = math.atan2(ey1 - ey0, ex1 - ex0); hd = 11
    if kind == 'npn':
        tx, ty = ex0 + 0.78 * (ex1 - ex0), ey0 + 0.78 * (ey1 - ey0); ang = a
    else:
        tx, ty = ex0 + 0.30 * (ex1 - ex0), ey0 + 0.30 * (ey1 - ey0); ang = a + math.pi
    p1 = (tx - hd * math.cos(ang - 0.42), ty - hd * math.sin(ang - 0.42)); p2 = (tx - hd * math.cos(ang + 0.42), ty - hd * math.sin(ang + 0.42))
    b += f'<polygon points="{tx:.1f},{ty:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{INK}"/>'
    if labels:
        b += T(Bt[0] - 4, cy + 5, 'B', 16, 'end') + T(Ct[0] + 8, Ct[1] + 6, 'C', 16, 'start') + T(Et[0] + 8, Et[1] + 4, 'E', 16, 'start')
    return b, Bt, Ct, Et


def layers(x, y, order, w=64, thick=56, thin=18, labels=('C', 'B', 'E'), show_type=True):
    """تركيب الترانزستور كالشكل 8-12: ثلاث طبقات رأسية (أعلى، القاعدة الرقيقة، أسفل)، النوع p وردي والنوع n أزرق."""
    fills = {'p': P_FILL, 'n': N_FILL}; hs = [thick, thin, thick]; b = ''; yy = y + 8
    b += RECT(x - 3, y, w + 6, 8, INK, '#8a93a3', 1.2)
    mids = []
    for t, h in zip(order, hs):
        b += RECT(x, yy, w, h, INK, fills[t], 1.5); mids.append(yy + h / 2); yy += h
    b += RECT(x - 3, yy, w + 6, 8, INK, '#8a93a3', 1.2)
    top, bot = y, yy + 8
    b += L(x + w / 2, top, x + w / 2, top - 30, INK, 2.2) + L(x + w / 2, bot, x + w / 2, bot + 30, INK, 2.2) + L(x - 40, mids[1], x, mids[1], INK, 2.2)
    if labels:
        b += T(x + w / 2 + 12, top - 16, labels[0], 16, 'start') + T(x - 46, mids[1] + 5, labels[1], 16, 'end') + T(x + w / 2 + 12, bot + 26, labels[2], 16, 'start')
    if show_type:
        for t, m in zip(order, mids): b += T(x + w + 16, m + 5, t, 17, 'start')
    return b


# ───────────────────────── O06 تعريف الترانزستور
def o06():
    s, Bt, Ct, Et = transistor(170, 120, 'npn')
    C('c8l2-o06-symbol.svg', 300, 240, s)


# ───────────────────────── O08 التمييز بين npn وpnp
def o08():
    s1, *_ = transistor(130, 135, 'npn'); s2, *_ = transistor(390, 135, 'pnp')
    b = s1 + s2 + T(150, 30, '(1)', 17, weight='bold') + T(410, 30, '(2)', 17, weight='bold') + L(260, 20, 260, 250, GRID, 1.5)
    C('c8l2-o08-symbols.svg', 520, 260, b)
    C('c8l2-o08-pnp-layers.svg', 260, 260, layers(90, 50, 'pnp'))
    C('c8l2-o08-npn-layers.svg', 260, 260, layers(90, 50, 'npn'))


# ───────────────────────── O09 دائرة بأميترين (كالشكل 8-20)
def meters_circuit(name, vb=None, rb=None, vc=None, rc=None, a1=None, a2=None, volt=False):
    """دائرة ترانزستور npn: البطارية V_B وأميتر A_1 والمقاومة R_B في دائرة القاعدة، والمقاومة R_C وأميتر A_2 والبطارية V_C
    في دائرة الجامع، وفولتمتر اختياري بين الجامع والباعث. القيم المعطاة تُكتب بجانب العناصر."""
    W = 600; H = 330; yb = 300
    s, Bt, Ct, Et = transistor(330, 185, 'npn', labels=False)
    b = s + T(Bt[0] + 6, Bt[1] - 8, 'B', 13) + T(Ct[0] - 12, Ct[1] + 10, 'C', 13) + T(Et[0] - 12, Et[1] - 2, 'E', 13)
    # دائرة القاعدة
    b += seg(80, yb, 80, 185, 'bat', None, side=-1, plus='end') + T(56, 248, vb or 'V_B', 14, 'end')
    b += seg(80, 185, 160, 185, 'A', extra_label=('A_1', 0, -28)) + seg(160, 185, Bt[0], 185, 'R')
    b += T((160 + Bt[0]) / 2, 222, rb or 'R_B', 14)
    if a1: b += T(120, 228, a1, 14)
    # دائرة الجامع
    xr = 470
    b += wires(Ct, (Ct[0], 50), (xr, 50)) + seg(xr, 50, xr, 130, 'R') + T(xr + 22, 95, rc or 'R_C', 14, 'start')
    b += seg(xr, 130, xr, 200, 'A', extra_label=('A_2', 0, -30)) + seg(xr, 200, xr, yb, 'bat', None, plus='start') + T(xr + 32, 256, vc or 'V_C', 14, 'start')
    if a2: b += T(xr + 24, 200, a2, 14, 'start')
    b += wires((80, yb), (xr, yb)) + wires(Et, (Et[0], yb)) + DOT(Et[0], yb, 4)
    if volt:
        xv = 405
        b += DOT(Ct[0], 110, 4) + wires((Ct[0], 110), (xv, 110)) + seg(xv, 110, xv, 260, 'V') + wires((xv, 260), (Et[0], 260)) + DOT(Et[0], 260, 4)
    C(name, W, H, b)


def o09():
    meters_circuit('c8l2-o09-meters.svg', a1='40 μA', a2='6.0 mA')
    meters_circuit('c8l2-o09-circuit.svg', vb='2.7 V', rb='1.00×10^5 Ω', vc='9.0 V', rc='1500 Ω')
    meters_circuit('c8l2-o09-e1.svg', vb='4.0 V', rb='1.50×10^5 Ω', vc='12 V', rc='1200 Ω', volt=True)


# ───────────────────────── O13 دائرة ترانزستور npn تضخّم الجهد (كالشكل 8-13)
def o13():
    W = 500; H = 340; yb = 310
    s, Bt, Ct, Et = transistor(250, 185, 'npn', labels=False)
    b = s + T(Bt[0] + 8, Bt[1] - 8, 'B', 13)
    b += seg(60, yb, 60, 185, 'bat', None, side=-1, plus='end') + T(18, 250, 'V_B', 15, 'start')
    b += wires((60, 185), (90, 185)) + seg(90, 185, Bt[0], 185, 'R') + T((90 + Bt[0]) / 2, 162, 'R_B', 15)
    b += ARROW(100, 212, 170, 212, CUR, 2.2, 9) + T(135, 234, 'I_B', 15)
    xr = 410
    b += wires(Ct, (Ct[0], 50), (xr, 50)) + seg(xr, 50, xr, 150, 'R') + T(xr + 22, 105, 'R_C', 15, 'start')
    b += seg(xr, 150, xr, yb, 'bat', None, plus='start') + T(xr + 34, 236, 'V_C', 15, 'start')
    b += ARROW(375, 72, 305, 72, CUR, 2.2, 9) + T(340, 96, 'I_C', 15)
    b += wires((60, yb), (xr, yb)) + wires(Et, (Et[0], yb)) + DOT(Et[0], yb, 4)
    C('c8l2-o13-circuit.svg', W, H, b)


if __name__ == '__main__':
    o06(); o08(); o09(); o13()
