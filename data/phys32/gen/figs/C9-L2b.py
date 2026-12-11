import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 9-2 الاضمحلال النووي والتفاعلات النووية — الجزء b (الأهداف O07–O12):
# إنتاج نظير مشع بالقذف، ومسح PET، والتفاعل المتسلسل كالشكل 9-6 (ص266)، ومحطة الطاقة النووية كالشكل 9-8 (ص267)،
# واندماج الديوتيريوم والتريتيوم كالشكل 9-9 (ص268: البروتون أحمر والنيوترون رمادي)، ومنحنيات الاضمحلال كالشكل 9-4 (ص263)،
# وسلسلة بروتون–بروتون (ص268)، ومنحنى طاقة الربط لكل نيوكليون كالشكل 9-2 (ص257، محور سالب).
# رموز الأنوية قائمة مع العددين الكتلي والذري يسارًا كالكتاب.
import math

P_RED = '#d8432f'; N_GREY = '#b8bcc4'; NUC_EDGE = '#7a3b30'; HOT = '#f6b26b'; PIPE1 = '#e07a5f'; PIPE2 = '#5fa8b5'
WATER = '#cfe8f3'; SHELL = '#e9e6d4'; STEEL = '#c9d3df'; GAMMA = '#c0392b'


def nuc(x, y, A, Z, sym, size=18, anchor='start', color=INK):
    """رمز نواة كالكتاب: العدد الكتلي أعلى اليسار والذري أسفل اليسار، والرمز قائم. x = بداية الرمز (anchor='start') أو مركز المجموعة."""
    sub = int(size * 0.62); w_sc = max(len(str(A)), len(str(Z))) * sub * 0.55
    w_sym = len(sym) * size * 0.6
    if anchor == 'middle': x = x - (w_sc + w_sym) / 2 + w_sc
    b = f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="start" font-size="{size}" fill="{color}" {MATHFONT}>{esc(sym)}</text>'
    b += f'<text x="{x - 1:.1f}" y="{y - size * 0.52:.1f}" text-anchor="end" font-size="{sub}" fill="{color}" {MATHFONT}>{esc(A)}</text>'
    b += f'<text x="{x - 1:.1f}" y="{y + size * 0.22:.1f}" text-anchor="end" font-size="{sub}" fill="{color}" {MATHFONT}>{esc(Z)}</text>'
    return b


def ball(x, y, r, kind):
    c = P_RED if kind == 'p' else N_GREY
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{NUC_EDGE if kind == "p" else "#7d828c"}" stroke-width="1.2"/>'


def cluster(cx, cy, n_p, n_n, r=7, seed=1):
    """نواة كعنقود من البروتونات (أحمر) والنيوترونات (رمادي) مرتبة في حلقات متحدة المركز."""
    kinds = []
    for i in range(n_p + n_n):
        kinds.append('p' if (i * n_p) // (n_p + n_n) != ((i + 1) * n_p) // (n_p + n_n) else 'n')
    pts = [(0, 0)]; ring = 1
    while len(pts) < len(kinds):
        k = 6 * ring
        for j in range(k):
            a = 2 * math.pi * j / k + ring * 0.4; pts.append((ring * 1.55 * r * math.cos(a), ring * 1.55 * r * math.sin(a)))
        ring += 1
    pts = pts[:len(kinds)]
    order = sorted(range(len(pts)), key=lambda i: pts[i][1] - pts[i][0] * 0.3)
    return ''.join(ball(cx + pts[i][0], cy + pts[i][1], r, kinds[i]) for i in order)


def wavy(x1, y1, x2, y2, color=GAMMA, amp=5, waves=5, w=2.2, head=10):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; nx, ny = -uy, ux
    L1 = d - head; pts = []
    for i in range(61):
        s = L1 * i / 60; o = amp * math.sin(2 * math.pi * waves * i / 60)
        pts.append((x1 + ux * s + nx * o, y1 + uy * s + ny * o))
    b = '<polyline points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}"/>'
    tx, ty = x2, y2; bx, by = x2 - ux * head, y2 - uy * head
    b += f'<polygon points="{tx:.1f},{ty:.1f} {bx + nx * 5:.1f},{by + ny * 5:.1f} {bx - nx * 5:.1f},{by - ny * 5:.1f}" fill="{color}"/>'
    return b


def C(name, w, h, body): save(name, svg(w, h, body))


# ---------------- O07: إنتاج نظير مشع بالقذف ببروتون ----------------
def o07_bombard():
    b = ''
    b += T(330, 26, 'قذف نواة مستقرة ببروتون عالي الطاقة', 16, weight='bold')
    b += ball(40, 120, 8, 'p') + nuc(30, 98, 1, 1, 'H', 17) + ARROW(52, 120, 118, 120, C_VEL, 2.5)
    b += T(60, 160, 'بروتون', 14)
    b += cluster(165, 120, 8, 10, 7) + nuc(150, 72, 18, 8, 'O', 19) + T(165, 178, 'نواة مستقرة', 14)
    b += f'<polygon points="232,112 262,112 262,104 282,120 262,136 262,128 232,128" fill="#9aa3b2"/>'
    b += cluster(350, 120, 9, 9, 7) + T(350, 72, '?', 26, weight='bold') + T(350, 178, 'نواة ناتجة مشعة', 14)
    b += ball(470, 95, 8, 'n') + ARROW(482, 90, 560, 60, C_VEL, 2.5) + nuc(470, 72, 1, 0, 'n', 17) + T(520, 108, 'نيوترون', 14)
    b += T(330, 215, 'البروتون أحمر، والنيوترون رمادي', 13, color=MUTED)
    C('c9l2-o07-bombard.svg', 620, 230, b)


# ---------------- O07: مسح PET ----------------
def o07_pet():
    cx, cy, R = 260, 210, 160; b = ''
    for k in range(36):
        a = 2 * math.pi * k / 36
        x, y = cx + R * math.cos(a), cy + R * math.sin(a); deg = math.degrees(a)
        hit = k in (3, 21)
        b += f'<rect x="{x - 9:.1f}" y="{y - 14:.1f}" width="18" height="28" fill="{"#f4d03f" if hit else STEEL}" stroke="{INK}" stroke-width="1.2" transform="rotate({deg:.1f} {x:.1f} {y:.1f})"/>'
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="88" ry="105" fill="#fbe3d6" stroke="{INK}" stroke-width="2"/>'
    px, py = cx + 18, cy + 8
    b += cluster(cx - 30, cy - 30, 5, 5, 5) + nuc(cx - 38, cy - 58, 18, 9, 'F', 16)
    b += ARROW(cx - 18, cy - 18, px - 6, py - 5, '#8e44ad', 2)
    b += T(cx - 52, cy + 5, 'e', 15, italic=False, color='#8e44ad') + T(cx - 44, cy - 2, '+', 12, color='#8e44ad')
    b += DOT(px + 26, py + 28, 5, '#2471a3') + T(px + 40, py + 50, 'e', 15, color='#2471a3') + T(px + 48, py + 43, '−', 12, color='#2471a3')
    b += ARROW(px + 22, py + 24, px + 6, py + 6, '#2471a3', 2)
    b += f'<circle cx="{px}" cy="{py}" r="7" fill="#fff59d" stroke="{GAMMA}" stroke-width="1.5"/>'
    a1 = 2 * math.pi * 3 / 36; a2 = 2 * math.pi * 21 / 36
    b += wavy(px + 8 * math.cos(a1), py + 8 * math.sin(a1), cx + (R - 16) * math.cos(a1), cy + (R - 16) * math.sin(a1))
    b += wavy(px + 8 * math.cos(a2), py + 8 * math.sin(a2), cx + (R - 16) * math.cos(a2), cy + (R - 16) * math.sin(a2))
    b += T(cx, 28, 'حلقة الكواشف حول رأس المريض', 15, weight='bold')
    b += T(470, 120, 'كاشف', 14) + L(452, 126, cx + R * math.cos(a1) + 10, cy + R * math.sin(a1) - 8, MUTED, 1)
    C('c9l2-o07-pet.svg', 540, 400, b)


# ---------------- O08: التفاعل المتسلسل ----------------
def o08_chain():
    b = ''; W, H = 820, 430
    def U(x, y): return cluster(x, y, 7, 9, 6) + nuc(x - 10, y - 28, 235, 92, 'U', 13)
    def frag(x, y):
        return cluster(x, y - 20, 4, 5, 5) + nuc(x + 16, y - 26, 92, 36, 'Kr', 12) + cluster(x, y + 20, 5, 6, 5) + nuc(x + 18, y + 30, 141, 56, 'Ba', 12)
    def nn(x, y): return ball(x, y, 6, 'n')
    b += nn(30, 215) + nuc(22, 196, 1, 0, 'n', 12) + ARROW(38, 215, 70, 215, INK, 1.8)
    b += U(95, 215) + ARROW(122, 215, 150, 215, '#8a93a3', 4, 10) + frag(180, 215)
    ys = [90, 215, 340]
    for y in ys:
        b += nn(240, 215 + (y - 215) * 0.35) + ARROW(248, 215 + (y - 215) * 0.35, 322, y, INK, 1.8)
        b += U(350, y) + ARROW(378, y, 404, y, '#8a93a3', 4, 10) + frag(434, y)
        for dy in (-34, 0, 34):
            yy = y + dy; b += nn(498, yy) + ARROW(506, yy, 560 + (abs(dy) // 34) * 6, yy + dy * 0.4, INK, 1.6)
    b += T(95, 280, 'الجيل الأول', 13, color=MUTED) + T(350, 405, 'الجيل الثاني', 13, color=MUTED) + T(600, 405, 'نيوترونات الجيل الثالث', 13, color=MUTED)
    b += T(410, 28, 'البروتون أحمر، والنيوترون رمادي', 13, color=MUTED)
    C('c9l2-o08-chain.svg', 680, 420, b)


# ---------------- O09: محطة الطاقة النووية ----------------
def reactor(name, labels=True):
    b = ''; W, H = 760, 440
    b += RECT(0, 360, W, 80, '#d6d2c4', '#e8e4d6', 0)
    b += f'<rect x="470" y="368" width="290" height="72" fill="{WATER}"/>'
    # الدرع الواقية (قبة)
    b += f'<path d="M 40 360 L 40 140 Q 40 60 200 60 Q 360 60 360 140 L 360 360 Z" fill="{SHELL}" stroke="#a8a28a" stroke-width="3"/>'
    # المفاعل
    b += f'<rect x="72" y="170" width="100" height="150" rx="40" fill="#fde9b6" stroke="{INK}" stroke-width="2"/>'
    for k in range(6): b += RECT(84 + k * 14, 220, 8, 80, '#b5651d', '#f0a35e', 1)
    b += L(70, 150, 175, 150, '#555', 4)
    for k in range(7): b += L(80 + k * 14, 150, 80 + k * 14, 262, '#555', 3)
    # المولد البخاري والمبادل الحراري
    b += f'<rect x="220" y="100" width="90" height="220" rx="30" fill="#eef4f8" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="222" y="220" width="86" height="98" rx="10" fill="#bfe1ea"/>'
    coil = 'M 172 200 L 236 200 L 236 280 ' + ' '.join(f'Q {244 + i * 16} 300 {252 + i * 16} 280 Q {260 + i * 16} 240 {268 + i * 16} 280' for i in range(2)) + ' L 290 330 L 140 330 L 140 320'
    b += f'<path d="{coil}" fill="none" stroke="{PIPE1}" stroke-width="7" stroke-linejoin="round"/>'
    b += f'<circle cx="190" cy="330" r="10" fill="{PIPE1}" stroke="{INK}" stroke-width="1.5"/>'
    # أنبوب البخار إلى التوربين
    b += f'<path d="M 265 100 L 265 80 L 560 80 L 560 120" fill="none" stroke="#c9a9a6" stroke-width="7"/>'
    b += ARROW(265, 92, 265, 70, INK, 1.5, 7)
    # التوربين والمولد
    b += RECT(510, 120, 100, 44, INK, STEEL, 2) + RECT(610, 128, 40, 28, INK, '#555', 1.5)
    for k in range(6): b += L(614 + k * 6, 128, 614 + k * 6, 156, '#ddd', 1.5)
    b += L(650, 142, 700, 142, '#777', 6)
    # المكثف
    b += f'<rect x="520" y="185" width="80" height="120" rx="26" fill="#eef4f8" stroke="{INK}" stroke-width="2"/>'
    b += ARROW(560, 164, 560, 190, INK, 1.5, 7)
    b += f'<path d="M 490 400 L 490 250 L 540 250 Q 548 230 556 250 Q 564 270 572 250 L 630 250 L 630 400" fill="none" stroke="{PIPE2}" stroke-width="7" stroke-linejoin="round"/>'
    b += f'<path d="M 560 305 L 560 340 L 300 340 L 300 318" fill="none" stroke="{PIPE2}" stroke-width="7"/>'
    b += f'<circle cx="430" cy="340" r="10" fill="{PIPE2}" stroke="{INK}" stroke-width="1.5"/><circle cx="510" cy="330" r="10" fill="{PIPE2}" stroke="{INK}" stroke-width="1.5"/>'
    if labels:
        lab = [(200, 40, 'الدرع الواقية للمفاعل', 200, 62), (110, 125, 'قضبان التحكم', 110, 150), (95, 345, 'مفاعل', 110, 300),
               (330, 30, 'بخار', 265, 76), (420, 115, 'مولد بخاري', 300, 140), (420, 200, 'مبادل حراري', 290, 270),
               (580, 40, 'توربين بخار (يولد كهرباء)', 580, 118), (690, 250, 'مكثف', 600, 240), (190, 385, 'مضخة', 190, 342),
               (430, 385, 'مضخة', 430, 352), (650, 330, 'مضخة', 522, 330), (640, 425, 'كمية كبيرة من الماء', 640, 405)]
        for x, y, t, px, py in lab:
            b += T(x, y, t, 14, weight='bold')
            if abs(px - x) + abs(py - y) > 30: b += L(x, y + (6 if py > y else -14), px, py, MUTED, 1)
    else:
        num = [(105, 125, '1', 110, 150), (120, 350, '2', 120, 300), (430, 200, '3', 290, 270), (640, 100, '4', 600, 125), (680, 250, '5', 600, 240), (430, 385, '6', 430, 352)]
        for x, y, t, px, py in num:
            b += L(x, y, px, py, MUTED, 1.2) + f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}" stroke-width="1.8"/>' + T(x, y + 5.5, t, 15, weight='bold')
    C(name, W, H, b)


# ---------------- O10: اندماج الديوتيريوم والتريتيوم (الشكل 9-9) ----------------
def o10_dt():
    b = ''
    b += ball(60, 90, 10, 'p') + ball(78, 98, 10, 'n') + nuc(50, 60, 2, 1, 'H', 18) + T(70, 135, 'ديوتيريوم', 14)
    b += ball(60, 200, 10, 'p') + ball(78, 190, 10, 'n') + ball(70, 212, 10, 'n') + nuc(50, 168, 3, 1, 'H', 18) + T(70, 245, 'تريتيوم', 14)
    b += ARROW(100, 100, 175, 140, INK, 2) + ARROW(100, 192, 175, 155, INK, 2)
    b += f'<polygon points="200,140 228,140 228,132 248,148 228,164 228,156 200,156" fill="#9aa3b2"/>'
    b += ball(300, 140, 10, 'p') + ball(318, 140, 10, 'n') + ball(300, 158, 10, 'n') + ball(318, 158, 10, 'p')
    b += nuc(285, 112, 4, 2, 'He', 18) + T(310, 195, 'هيليوم', 14)
    b += ball(430, 90, 10, 'n') + ARROW(350, 128, 420, 96, INK, 2) + nuc(445, 80, 1, 0, 'n', 18) + T(440, 125, 'نيوترون', 14)
    b += T(250, 270, 'البروتون أحمر، والنيوترون رمادي', 13, color=MUTED)
    C('c9l2-o10-dt.svg', 520, 290, b)


# ---------------- O11: منحنيات الاضمحلال ----------------
def decay_pts(N0, T, tmax, n=120): return [(tmax * i / n, N0 * 0.5 ** (tmax * i / n / T)) for i in range(n + 1)]


def o11_graphs():
    yl = 'عدد الأنوية غير المضمحلة N'
    graph('c9l2-o11-a.svg', [{'pts': decay_pts(800, 6, 24), 'color': BLUE}], (0, 24), (0, 800), 'الزمن (h)', yl, xstep=2, ystep=100, w=560, h=380)
    graph('c9l2-o11-b.svg', [{'pts': decay_pts(1200, 20, 80), 'color': BLUE}], (0, 80), (0, 1200), 'الزمن (s)', yl, xstep=10, ystep=100, w=560, h=420)
    graph('c9l2-o11-two.svg', [{'pts': decay_pts(1000, 2, 12), 'color': BLUE, 'label': 'A', 'at': (1.6, 1000 * 0.5 ** 0.8), 'dx': -22, 'dy': -4},
                                {'pts': decay_pts(1000, 6, 12), 'color': RED, 'label': 'B', 'at': (8, 1000 * 0.5 ** (8 / 6)), 'dx': 6, 'dy': -10}],
          (0, 12), (0, 1000), 'الزمن (min)', yl, xstep=1, ystep=100, w=560, h=400)
    graph('c9l2-o11-e.svg', [{'pts': decay_pts(1600, 5, 25), 'color': BLUE}], (0, 25), (0, 1600), 'الزمن (يوم)', yl, xstep=2.5, ystep=200, w=580, h=400)


def o11_frac():
    """كالشكل 9-4: الكسر المتبقي من الأنوية غير المضمحلة مع مضاعفات عمر النصف، بشبكة دقيقة."""
    w, h = 560, 400; L0, R0, T0, B0 = 86, w - 30, 40, h - 60
    X = lambda x: L0 + x / 5 * (R0 - L0); Y = lambda y: B0 - y * (B0 - T0)
    b = RECT(L0, 8, R0 - L0, 26, '#1e8449', '#1e8449', 0) + T((L0 + R0) / 2, 27, 'الأنوية المتبقية كدالة رياضية مع الزمن', 14, color='#fff', weight='bold')
    for i in range(11): b += L(X(i * 0.5), T0, X(i * 0.5), B0, GRID, 1)
    for j in range(9): b += L(L0, Y(j / 8), R0, Y(j / 8), GRID, 1)
    b += ARROW(L0, B0, R0 + 14, B0, INK, 2) + ARROW(L0, B0, L0, T0 - 6, INK, 2)
    for i in range(6): b += L(X(i), B0, X(i), B0 + 5, INK, 1.5) + T(X(i), B0 + 20, str(i), 13, color=MUTED)
    fr = ['0', '1/8', '1/4', '3/8', '1/2', '5/8', '3/4', '7/8', '1']
    for j in range(9): b += L(L0 - 5, Y(j / 8), L0, Y(j / 8), INK, 1.5) + T(L0 - 9, Y(j / 8) + 4.5, fr[j], 13, 'end', MUTED)
    pts = ' '.join(f'{X(5 * i / 150):.1f},{Y(0.5 ** (5 * i / 150)):.1f}' for i in range(151))
    b += f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="3"/>'
    b += T((L0 + R0) / 2, h - 16, 'مضاعفات عمر النصف', 14) + T(22, (T0 + B0) / 2, 'عدد الأنوية غير المضمحلة (كسر من الأصلية)', 13, rotate=-90)
    C('c9l2-o11-frac.svg', w, h, b)


# ---------------- O12: سلسلة بروتون–بروتون ----------------
def o12_pp(name, unknown):
    b = ''; y1, y2, y3 = 70, 170, 270
    def p(x, y): return ball(x, y, 9, 'p')
    def n(x, y): return ball(x, y, 9, 'n')
    arrow = lambda x, y: f'<polygon points="{x},{y - 6} {x + 22},{y - 6} {x + 22},{y - 12} {x + 38},{y} {x + 22},{y + 12} {x + 22},{y + 6} {x},{y + 6}" fill="#9aa3b2"/>'
    plus = lambda x, y: T(x, y + 6, '+', 20)
    b += T(40, y1 + 6, '(1)', 15, weight='bold')
    b += p(110, y1) + nuc(100, y1 - 18, 1, 1, 'H', 15) + plus(140, y1) + p(170, y1) + nuc(160, y1 - 18, 1, 1, 'H', 15) + arrow(200, y1)
    b += p(268, y1) + n(286, y1) + nuc(262, y1 - 18, 2, 1, 'H', 15) + plus(320, y1) + DOT(350, y1, 6, '#8e44ad') + nuc(345, y1 - 16, 0, '+1', 'e', 15)
    b += plus(380, y1) + DOT(410, y1, 4, '#555') + nuc(405, y1 - 14, 0, 0, 'ν', 15)
    b += T(40, y2 + 6, '(2)', 15, weight='bold')
    b += p(110, y2) + nuc(100, y2 - 18, 1, 1, 'H', 15) + plus(140, y2) + p(170, y2) + n(188, y2) + nuc(164, y2 - 18, 2, 1, 'H', 15) + arrow(215, y2)
    if unknown == 2:
        b += T(290, y2 + 9, '?', 28, weight='bold')
    else:
        b += p(280, y2) + p(298, y2) + n(289, y2 + 15) + nuc(276, y2 - 18, 3, 2, 'He', 15)
    b += plus(330, y2) + wavy(352, y2, 400, y2, GAMMA, 4, 4, 2, 8) + T(412, y2 + 6, 'γ', 18, italic=True, color=GAMMA)
    b += T(40, y3 + 6, '(3)', 15, weight='bold')
    b += p(100, y3) + p(118, y3) + n(109, y3 + 15) + nuc(94, y3 - 18, 3, 2, 'He', 15) + plus(145, y3)
    b += p(170, y3) + p(188, y3) + n(179, y3 + 15) + nuc(164, y3 - 18, 3, 2, 'He', 15) + arrow(215, y3)
    b += p(280, y3) + n(298, y3) + n(280, y3 + 16) + p(298, y3 + 16) + nuc(274, y3 - 18, 4, 2, 'He', 15) + plus(330, y3)
    b += p(360, y3) + nuc(350, y3 - 18, 1, 1, 'H', 15) + p(395, y3) + nuc(385, y3 - 18, 1, 1, 'H', 15)
    b += T(250, 330, 'البروتون أحمر، والنيوترون رمادي', 13, color=MUTED)
    C(name, 470, 345, b)


def o12_be():
    data = [(1, 0), (2, -1.11), (3, -2.57), (4, -7.07), (6, -5.33), (7, -5.61), (9, -6.46), (12, -7.68), (14, -7.48), (16, -7.98), (20, -8.03),
            (24, -8.26), (28, -8.45), (40, -8.55), (56, -8.79), (62, -8.79), (80, -8.71), (100, -8.6), (120, -8.5), (141, -8.33), (160, -8.2),
            (180, -8.05), (200, -7.91), (220, -7.72), (235, -7.59), (238, -7.57)]
    X, Y = graph('c9l2-o12-be.svg', [{'pts': data, 'color': BLUE, 'dots': True}], (0, 240), (-10, 0), 'عدد النيوكليونات A',
                 'طاقة الربط لكل نيوكليون (MeV)', xstep=20, ystep=2, w=620, h=400,
                 extra='')
    # تسميات بعض الأنوية
    s = open(os.path.join(OUT, 'c9l2-o12-be.svg'), encoding='utf-8').read()
    add = nuc(X(4) + 6, Y(-7.07) + 22, 4, 2, 'He', 13) + nuc(X(56) - 8, Y(-8.79) + 24, 56, 26, 'Fe', 13) + nuc(X(235) - 22, Y(-7.59) - 12, 235, 92, 'U', 13) + nuc(X(2) + 10, Y(-1.11) + 4, 2, 1, 'H', 13)
    s = s.replace('\n</svg>', add + '\n</svg>'); open(os.path.join(OUT, 'c9l2-o12-be.svg'), 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    o07_bombard(); o07_pet(); o08_chain(); reactor('c9l2-o09-reactor.svg', True); reactor('c9l2-o09-reactor-num.svg', False)
    o10_dt(); o11_graphs(); o11_frac(); o12_pp('c9l2-o12-pp-q.svg', 2); o12_pp('c9l2-o12-pp.svg', 0); o12_be()
