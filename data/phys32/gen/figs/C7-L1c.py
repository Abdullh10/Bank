import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 7-1 (الجزء c: الأهداف O19–O28): مدارات بور ونصف قطرها، مخططات مستويات الطاقة كالشكل 7-12 (ص200)
# بخطوط أفقية زرقاء فاتحة معلّمة بقيم eV وبالرموز E1…E6 / n = 1…6، والانتقالات أسهم رأسية (الانبعاث إلى أسفل)،
# والفوتون خط متموج أحمر؛ نموذج تومسون والنموذج النووي، أنبوب تفريغ الغاز، منحنيات r وE مقابل n،
# إلكترون في مدار دائري (القوة زرقاء نحو المركز، والسرعة حمراء مماسية)، ونموذج مختبر «إيجاد حجم الذرة» (ص212).
# اصطلاح الفصل 7 (ص198–200): E، n، r، m، v، h، F مائلة غير عريضة (ومنها تسميتا v وF في رسم O27)؛ k وq قائمان؛ الوحدات قائمة.
import math

LEVEL = '#5aa0d8'      # خطوط مستويات الطاقة (أزرق فاتح كالشكل 7-12)
PHOTON = '#d0312d'     # الفوتون (أحمر متموج)
TRANS = '#1f2a44'      # أسهم الانتقال

def C(name, w, h, body): save(name, svg(w, h, body))

def wavy(x1, y1, x2, y2, color=PHOTON, amp=6, waves=3.5, w=2.2, arrow=True):
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; px, py = -uy, ux
    end = d - (10 if arrow else 0); pts = []
    for k in range(121):
        s = end * k / 120; a = amp * math.sin(2 * math.pi * waves * s / end)
        pts.append((x1 + ux * s + px * a, y1 + uy * s + py * a))
    b = '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'
    if arrow: b += ARROW(pts[-1][0] - ux * 2, pts[-1][1] - uy * 2, x2, y2, color, w, 10)
    return b

def E_lab(n): return f'E_{n}'

# مقياس رأسي غير خطي لمخطط مستويات الهيدروجين (كالشكل 7-12: المستويات العليا متقاربة)
FRAC = {-0.38: 0.0, -0.54: 0.065, -0.85: 0.165, -1.51: 0.35, -3.40: 0.62, -13.6: 1.0}
def ylev(E, top=40, bottom=390):
    # مواضع رأسية متزايدة التباعد نحو الأسفل (كالشكل 7-12، ليس بمقياس رسم)
    return top + (bottom - top) * FRAC[E]

H_LEVELS = [(1, '−13.6 eV', -13.6), (2, '−3.40 eV', -3.40), (3, '−1.51 eV', -1.51), (4, '−0.85 eV', -0.85), (5, '−0.54 eV', -0.54), (6, '−0.38 eV', -0.38)]

def ladder(levels, x1, x2, top=40, bottom=390, left_vals=True, right_n=True, hide=(), qmark=()):
    """levels = [(n, label, E)]. hide: n لا تُكتب قيمتها؛ qmark: n تُكتب قيمتها «؟»."""
    b = ''; ys = {}
    for n, lab, E in levels:
        y = ylev(E, top, bottom); ys[n] = y
        b += L(x1, y, x2, y, LEVEL, 2.4)
        if left_vals and n not in hide:
            b += T(x1 - 8, y + 5, '؟' if n in qmark else lab, 14, 'end')
        if right_n:
            b += T(x2 + 8, y + 5, E_lab(n), 15, 'start', italic=True) + T(x2 + 34, y + 5, f'n = {n}', 14, 'start', MUTED, italic=True)
    return b, ys

# ───────── O19: مدارات بور n = 1، 2، 3 (نصف القطر ∝ n²)
def o19_orbits():
    w, h = 460, 400; cx, cy = 230, 205; s = 18.5; b = ''
    for n in (3, 2, 1):
        r = s * n * n
        b += f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{MUTED}" stroke-width="1.8"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="#d9534f" stroke="{INK}" stroke-width="1"/>' + T(cx, cy + 4, '+', 10, weight='bold', color='#fff')
    # تسميات المدارات
    for n in (1, 2, 3):
        r = s * n * n; a = math.radians(-35 - 8 * n)
        b += T(cx + (r + 4) * math.cos(a) + 22, cy + (r + 4) * math.sin(a) - 4, f'n = {n}', 15, 'start', italic=True)
    # إلكترون على المدار الثالث
    ex, ey = cx - s * 9 * math.cos(math.radians(30)), cy + s * 9 * math.sin(math.radians(30))
    b += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="7" fill="#d5e3f6" stroke="{INK}" stroke-width="1.3"/>' + T(ex, ey + 4.5, '−', 12, weight='bold')
    # نصف القطر الأول
    b += ARROW(cx, cy, cx, cy + s - 1, INK, 1.6, 7)
    b += T(cx - 96, cy + 112, 'r_1', 16, 'end', INK, italic=True) + T(cx - 92, cy + 112, '= 0.053 nm', 15, 'start')
    b += L(cx - 4, cy + 14, cx - 70, cy + 96, MUTED, 1.1, '3 3')
    b += T(cx, h - 10, 'الرسم ليس بمقياس رسم للنواة', 12, color=MUTED)
    C('c7l1-o19-orbits.svg', w, h, b)

# ───────── O19: سلّم مستويات الهيدروجين، قيمة E1 فقط والمستوى الرابع «؟»
def o19_ladder():
    w, h = 420, 420; b = ''
    bb, ys = ladder(H_LEVELS[:5], 120, 300, hide=(2, 3, 5), qmark=(4,))
    b += bb
    b += ARROW(34, 395, 34, 40, INK, 1.8, 9) + T(20, 220, 'طاقة متزايدة', 13, rotate=-90, color=MUTED)
    C('c7l1-o19-ladder.svg', w, h, b)

# ───────── O20: مستوى الطاقة الصفرية (n = ∞) وسهم التأين من E2
def o20_zero():
    w, h = 460, 430; x1, x2 = 130, 310; b = ''
    yz = 40
    b += L(x1, yz, x2, yz, INK, 2, '7 5') + T(x1 - 8, yz + 5, '0 eV', 14, 'end') + T(x2 + 8, yz + 5, 'n = ∞', 14, 'start', MUTED, italic=True)
    b += T((x1 + x2) / 2, yz - 12, 'الطاقة الصفرية (الإلكترون بعيد جدًّا عن الذرة)', 12, color=MUTED)
    bb, ys = ladder(H_LEVELS[:4], x1, x2, top=yz + 22, bottom=400)
    b += bb
    b += ARROW(250, ys[2] - 3, 250, yz + 4, '#6b3fa0', 2.6, 11) + f'<rect x="258" y="{(ys[3] + ys[2]) / 2 - 13:.1f}" width="22" height="24" fill="#fff"/>' + T(262, (ys[3] + ys[2]) / 2 + 7, '؟', 20, 'start', '#6b3fa0', 'bold')
    b += f'<circle cx="250" cy="{ys[2]:.1f}" r="6" fill="#3b7bd0" stroke="{INK}" stroke-width="1"/>'
    C('c7l1-o20-zero.svg', w, h, b)

# ───────── O21: مجموعات الانتقالات A وB وC (كالشكل 7-12)
def o21_series():
    w, h = 560, 452; x1, x2 = 120, 430; b = ''
    bb, ys = ladder(H_LEVELS, x1, x2, top=40, bottom=410)
    b += bb
    groups = [('A', 160, 1, (2, 3, 4)), ('B', 260, 2, (3, 4, 5)), ('C', 360, 3, (4, 5, 6))]
    for lab, x0, nf, starts in groups:
        for k, ni in enumerate(starts):
            x = x0 + k * 18
            b += ARROW(x, ys[ni], x, ys[nf] - 1, TRANS, 1.9, 8)
        b += f'<rect x="{x0 - 4}" y="{ys[nf] + 8:.1f}" width="44" height="22" rx="4" fill="#fff" stroke="{MUTED}" stroke-width="1"/>'
        b += T(x0 + 18, ys[nf] + 25, lab, 15, weight='bold')
    C('c7l1-o21-series.svg', w, h, b)

# ───────── O23: انتقال من E4 إلى E2 في الهيدروجين مع فوتون منبعث
def o23_trans():
    w, h = 520, 440; x1, x2 = 120, 400; b = ''
    bb, ys = ladder(H_LEVELS, x1, x2, top=40, bottom=410)
    b += bb
    x = 230
    b += f'<circle cx="{x}" cy="{ys[4]:.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    b += ARROW(x, ys[4] + 6, x, ys[2] - 6, TRANS, 2.2, 10)
    b += f'<circle cx="{x}" cy="{ys[2]:.1f}" r="6" fill="#3b7bd0" stroke="{INK}" stroke-width="1"/>'
    ym = (ys[3] + ys[2]) / 2
    b += wavy(x + 8, ym, x + 110, ym + 6)
    b += T(x + 118, ym + 12, 'فوتون', 14, 'start', PHOTON)
    C('c7l1-o23-trans.svg', w, h, b)

# ───────── O23: ذرة افتراضية بأربعة مستويات وثلاثة انتقالات انبعاث 1 و2 و3
ATOM = [(4, '−0.80 eV', -0.80), (3, '−2.40 eV', -2.40), (2, '−4.10 eV', -4.10), (1, '−8.60 eV', -8.60)]
def o23_atom():
    w, h = 480, 400; x1, x2 = 120, 360; b = ''
    yv = lambda E: 40 + (370 - 40) * (-E - 0.8) / (8.6 - 0.8)
    ys = {}
    for n, lab, E in ATOM:
        y = yv(E); ys[n] = y
        b += L(x1, y, x2, y, LEVEL, 2.4) + T(x1 - 8, y + 5, lab, 14, 'end') + T(x2 + 8, y + 5, E_lab(n), 15, 'start', italic=True)
    for lab, x, a, c in (('1', 170, 4, 1), ('2', 240, 4, 2), ('3', 310, 3, 2)):
        b += ARROW(x, ys[a], x, ys[c] - 1, TRANS, 2.1, 9)
        b += T(x + 10, ys[a] + 30, lab, 15, 'start', INK, 'bold')
    C('c7l1-o23-atom.svg', w, h, b)

# ───────── O24: نموذجان X (تومسون) وY (النموذج النووي)
def o24_models():
    w, h = 560, 300; b = ''
    # X: كرة موجبة موزعة بانتظام فيها إلكترونات
    cx, cy, R = 140, 140, 95
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#f6d7c8" stroke="{INK}" stroke-width="2"/>'
    import random; random.seed(3)
    for _ in range(22):
        a = random.uniform(0, 2 * math.pi); r = R * math.sqrt(random.uniform(0.02, 0.85))
        b += T(cx + r * math.cos(a), cy + r * math.sin(a) + 5, '+', 14, color='#b03a2e', weight='bold')
    for a, r in ((0.4, 50), (1.6, 70), (2.6, 35), (3.7, 62), (4.9, 45), (5.7, 75), (0.0, 0)):
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#d5e3f6" stroke="{INK}" stroke-width="1.2"/>' + T(x, y + 4.5, '−', 12, weight='bold')
    b += T(cx, 270, 'X', 18, weight='bold')
    # Y: نواة صغيرة جدًّا وإلكترونات بعيدة
    cx, cy = 420, 140
    for r in (45, 80):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="4 4"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="4" fill="#d9534f" stroke="{INK}" stroke-width="0.8"/>'
    for a, r in ((0.5, 45), (3.4, 45), (1.4, 80), (2.6, 80), (4.6, 80), (5.8, 80)):
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#d5e3f6" stroke="{INK}" stroke-width="1.2"/>' + T(x, y + 4.5, '−', 12, weight='bold')
    b += T(cx, 270, 'Y', 18, weight='bold')
    b += T(280, 292, 'الرسمان ليسا بمقياس رسم', 12, color=MUTED)
    C('c7l1-o24-models.svg', w, h, b)

# ───────── O25: أنبوب تفريغ الغاز موصول بفرق جهد عالٍ
def o25_tube():
    w, h = 520, 330; b = ''
    x0, x1, yc = 130, 390, 140
    glow = '<defs><radialGradient id="gl" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd2dc"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient></defs>'
    b += glow + f'<ellipse cx="{(x0 + x1) / 2}" cy="{yc}" rx="170" ry="60" fill="url(#gl)"/>'
    b += f'<rect x="{x0}" y="{yc - 22}" width="{x1 - x0}" height="44" rx="22" fill="#f7c6d3" fill-opacity="0.75" stroke="{INK}" stroke-width="2"/>'
    for x in (x0 + 10, x1 - 24):
        b += f'<rect x="{x}" y="{yc - 14}" width="14" height="28" fill="#9aa4b1" stroke="{INK}" stroke-width="1.4"/>'
    b += L(x0 + 10, yc, x0 - 30, yc, INK, 2) + L(x0 - 30, yc, x0 - 30, 260, INK, 2)
    b += L(x1, yc, x1 + 30, yc, INK, 2) + L(x1 + 30, yc, x1 + 30, 260, INK, 2)
    b += L(x0 - 30, 260, 200, 260, INK, 2) + L(320, 260, x1 + 30, 260, INK, 2)
    b += f'<rect x="200" y="240" width="120" height="40" rx="6" fill="#eef2f8" stroke="{INK}" stroke-width="2"/>' + T(260, 266, 'فرق جهد عالٍ', 14)
    b += T(x0 + 17, yc - 34, 'قطب فلزي', 13, color=MUTED) + T(x1 - 17, yc - 34, 'قطب فلزي', 13, color=MUTED)
    b += T((x0 + x1) / 2, yc + 6, 'غاز', 15)
    b += T((x0 + x1) / 2, 40, 'أنبوب زجاجي', 13, color=MUTED) + L((x0 + x1) / 2, 46, (x0 + x1) / 2, yc - 24, MUTED, 1, '3 3')
    C('c7l1-o25-tube.svg', w, h, b)

# ───────── O26: أربعة منحنيات 1–4 لكمية مقابل عدد الكم الرئيس n
def o26_graphs():
    w, h = 600, 490; b = ''
    panels = [(1, 40, 20, lambda n: 0.9 * n), (2, 330, 20, lambda n: 0.18 * n * n), (3, 40, 245, lambda n: 4.5 / (n * n)), (4, 330, 245, lambda n: -4.5 / (n * n))]
    for lab, ox, oy, f in panels:
        pw, ph = 230, 170; L0, B0 = ox + 30, oy + (ph if lab != 4 else 18)
        if lab == 4:  # المحور الأفقي في الأعلى والقيم سالبة
            b += L(L0, oy + 18, L0 + pw - 20, oy + 18, INK, 1.8) + L(L0, oy + 18, L0, oy + ph + 10, INK, 1.8)
            b += T(L0 - 6, oy + 23, '0', 12, 'end', MUTED)
            Y = lambda v: oy + 18 + (-v) / 4.6 * (ph - 12)
        else:
            b += L(L0, B0, L0 + pw - 20, B0, INK, 1.8) + L(L0, B0, L0, oy + 6, INK, 1.8)
            b += T(L0 - 6, B0 + 5, '0', 12, 'end', MUTED)
            Y = lambda v, B0=B0: B0 - v / 4.6 * (ph - 12)
        X = lambda n, L0=L0: L0 + n * 36
        pts = [(X(k / 20), Y(f(k / 20))) for k in range(20, 106)]
        b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        for n in range(1, 6):
            b += DOT(X(n), Y(f(n)), 3.6, BLUE)
            ty = (oy + 18 - 8) if lab == 4 else (B0 + 16)
            b += T(X(n), ty, str(n), 12, color=MUTED)
        b += T(L0 + pw - 14, (oy + 18 + 5) if lab == 4 else (B0 + 5), 'n', 15, 'start', italic=True)
        by = oy + ph + 22
        b += f'<rect x="{ox + pw / 2}" y="{by}" width="30" height="26" rx="4" fill="#fff" stroke="{MUTED}" stroke-width="1"/>'
        b += T(ox + pw / 2 + 15, by + 19, str(lab), 16, weight='bold')
    C('c7l1-o26-graphs.svg', w, h, b)

# ───────── O27: إلكترون في مدار دائري حول بروتون
def o27_orbit():
    w, h = 440, 380; cx, cy, r = 210, 190, 125; b = ''
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{MUTED}" stroke-width="1.6" stroke-dasharray="6 5"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="13" fill="#f2b8b5" stroke="{INK}" stroke-width="1.4"/>' + T(cx, cy + 6, '+', 17, weight='bold')
    T_ = math.radians(-40); ex, ey = cx + r * math.cos(T_), cy + r * math.sin(T_)
    b += L(cx, cy, ex, ey, MUTED, 1.2, '4 4') + T((cx + ex) / 2 - 8, (cy + ey) / 2 + 20, 'r', 17, italic=True)
    # السرعة مماسية (عكس عقارب الساعة على الشاشة)
    tx, ty = math.sin(T_), -math.cos(T_)
    b += ARROW(ex, ey, ex + 80 * tx, ey + 80 * ty, C_VEL, 3, 12) + T(ex + 80 * tx + 14, ey + 80 * ty + 2, 'v', 19, 'start', C_VEL, italic=True)
    # القوة نحو المركز (زرقاء) تبدأ من الإلكترون
    ux, uy = (cx - ex) / r, (cy - ey) / r
    b += ARROW(ex, ey, ex + 62 * ux, ey + 62 * uy, C_FORCE, 3, 12) + T(ex + 62 * ux - 14, ey + 62 * uy - 8, 'F', 19, 'end', C_FORCE, italic=True)
    b += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="10" fill="#d5e3f6" stroke="{INK}" stroke-width="1.4"/>' + T(ex, ey + 5, '−', 15, weight='bold')
    b += T(cx + 30, cy + 40, 'بروتون', 13, 'start', MUTED) + T(ex + 16, ey - 14, 'إلكترون', 13, 'start', MUTED)
    C('c7l1-o27-orbit.svg', w, h, b)

# ───────── O28: صندوق (منظر علوي) فيه ثلاث كؤوس وكرات صغيرة مبعثرة
def o28_box():
    w, h = 560, 420; b = ''
    x0, y0, W_, H_ = 80, 50, 400, 300  # 10 px لكل 1 cm
    b += f'<rect x="{x0}" y="{y0}" width="{W_}" height="{H_}" fill="#f3ead9" stroke="{INK}" stroke-width="2.4"/>'
    cups = [(170, 130), (340, 150), (240, 270)]
    for x, y in cups:
        b += f'<circle cx="{x}" cy="{y}" r="40" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>'
    import random; random.seed(7)
    for _ in range(90):
        x, y = random.uniform(x0 + 8, x0 + W_ - 8), random.uniform(y0 + 8, y0 + H_ - 8)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#e08a1e"/>'
    b += ARROW(x0 + 200, y0 - 20, x0, y0 - 20, INK, 1.4, 8) + ARROW(x0 + 200, y0 - 20, x0 + W_, y0 - 20, INK, 1.4, 8)
    b += f'<rect x="{x0 + 168}" y="{y0 - 31}" width="64" height="20" fill="#fff"/>' + T(x0 + 200, y0 - 15, '40.0 cm', 14)
    b += ARROW(x0 + W_ + 22, y0 + 150, x0 + W_ + 22, y0, INK, 1.4, 8) + ARROW(x0 + W_ + 22, y0 + 150, x0 + W_ + 22, y0 + H_, INK, 1.4, 8)
    b += f'<rect x="{x0 + W_ + 10}" y="{y0 + 140}" width="64" height="20" fill="#fff"/>' + T(x0 + W_ + 42, y0 + 155, '30.0 cm', 14)
    x, y = cups[1]
    b += L(x - 40, y, x + 40, y, INK, 1.4) + T(x, y - 8, '8.0 cm', 13)
    b += T(280, h - 22, 'منظر علوي: صندوق فيه ثلاث كؤوس متماثلة وكرات صغيرة سقطت عشوائيًّا', 13, color=MUTED)
    C('c7l1-o28-box.svg', w, h, b)

if __name__ == '__main__':
    o19_orbits(); o19_ladder(); o20_zero(); o21_series(); o23_trans(); o23_atom(); o24_models(); o25_tube(); o26_graphs(); o27_orbit(); o28_box()
