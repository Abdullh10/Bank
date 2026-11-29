import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 5-1 تفاعلات المجالات الكهربائية والمغناطيسية والمادة — الجزء a (الأهداف O01–O06):
# طبيعة الإلكترون والموجات، أنبوب أشعة المهبط، تجربتا تومسون مع الإلكترونات والبروتونات، مسائل أنبوب أشعة المهبط، النظائر.
# اصطلاحات الفصل 5 كالكتاب (ص 138–140): المجال المغناطيسي أخضر (× داخل الورقة، • خارجها) ورمزه B قائم،
# السرعة حمراء ورمزها v مائل، القوة زرقاء ورمزها F_B (الحرف السفلي B قائم)، r مائل، E قائم.
# اتجاهات الانحراف متحقق منها بـ F = q v × B (موجب: v→ يمين وB داخل الورقة ⇒ القوة إلى أعلى؛ الإلكترون عكسها).
import math

C_FIELD = '#1e8449'; GLASS = '#e3f1f6'; GLASS_D = '#7fa9b8'; BEAM = '#3d8fd6'; METAL = '#9aa3ad'; METAL_D = '#5b6676'
PLUS = '#c0392b'; ION = '#d35400'

def C(name, w, h, body): save(name, svg(w, h, body))
def cross(x, y, s=5.5, c=C_FIELD, w=2): return L(x - s, y - s, x + s, y + s, c, w) + L(x - s, y + s, x + s, y - s, c, w)
def fdot(x, y, r=4, c=C_FIELD): return DOT(x, y, r, c)
def grid(x0, y0, x1, y1, kind='into', dx=40, dy=40, clear=()):
    b = ''; y = y0
    while y <= y1 + 0.1:
        x = x0
        while x <= x1 + 0.1:
            if not any(a <= x <= c and bb <= y <= d for a, bb, c, d in clear):
                b += cross(x, y) if kind == 'into' else fdot(x, y)
            x += dx
        y += dy
    return b
def lab_B(x, y, s='B', size=18, anchor='middle'): return T(x, y, s, size, anchor, C_FIELD, italic=False)
def lab_v(x, y, s='v', size=19, anchor='middle'): return T(x, y, s, size, anchor, C_VEL, italic=True)
def lab_FB(x, y, size=18, anchor='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{C_FORCE}" {MATHFONT}><tspan font-style="italic">F</tspan><tspan dy="0.3em" font-size="{int(size * 0.72)}">B</tspan></text>'
def lab_r(x, y, s='r', size=18, anchor='middle'): return T(x, y, s, size, anchor, INK, italic=True)
def electron(x, y, r=9): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#d5e3f6" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, '−', 15, weight='bold')
def proton(x, y, r=9): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#f6d5d0" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, '+', 15, weight='bold')
def num(x, y, n, lx, ly):
    return L(x, y, lx, ly, MUTED, 1.2) + f'<circle cx="{lx}" cy="{ly}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + T(lx, ly + 5, str(n), 14, weight='bold')
def arc(cx, cy, r, a0, a1, color=INK, w=2, dash='', sweep=None):
    """قوس دائري مركزه (cx,cy) من الزاوية a0 إلى a1 (بالدرجات، بإحداثيات الشاشة: 0 يمين، 90 أسفل)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if abs(a1 - a0) > 180 else 0
    sw = (1 if a1 > a0 else 0) if sweep is None else sweep
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="M {x0:.1f} {y0:.1f} A {r} {r} 0 {large} {sw} {x1:.1f} {y1:.1f}" fill="none" stroke="{color}" stroke-width="{w}"{da}/>'
def battery_h(x, y, plus_right=True, label='V'):
    """بطارية أفقية كالشكل 1-5: خطوط رأسية طويلة رفيعة (موجب) وقصيرة سميكة، والإشارة + بالأحمر."""
    b = ''; offs = [-9, -3, 3, 9]; lens = [8, 15, 8, 15] if plus_right else [15, 8, 15, 8]
    for o, ln in zip(offs, lens): b += L(x + o, y - ln, x + o, y + ln, INK, 2.4 if ln == 15 else 3.4)
    b += T(x + (20 if plus_right else -20), y - 12, '+', 17, color=PLUS, weight='bold')
    if label: b += T(x, y + 32, label, 16, italic=False)
    return b
def plate(x, y, w, h=8, sign=None):
    b = RECT(x, y, w, h, METAL_D, '#c3cad3', 1.5)
    if sign: b += T(x + w + 14, y + h - 1, sign, 17, color=PLUS if sign == '+' else INK, weight='bold')
    return b
def tube_outline(x0, x1, yc, neck=24, bulb=80, bx=None):
    """أنبوب زجاجي: عنق ضيق ثم انتفاخ نحو الشاشة (اليمين)."""
    bx = bx or (x1 - 120)
    d = (f'M {x0} {yc - neck} L {bx} {yc - neck} C {bx + 50} {yc - neck} {x1 - 40} {yc - bulb} {x1} {yc - bulb} '
         f'L {x1} {yc + bulb} C {x1 - 40} {yc + bulb} {bx + 50} {yc + neck} {bx} {yc + neck} L {x0} {yc + neck} '
         f'C {x0 - 30} {yc + neck} {x0 - 30} {yc - neck} {x0} {yc - neck} Z')
    return f'<path d="{d}" fill="{GLASS}" stroke="{GLASS_D}" stroke-width="2"/>'
def screen(x, yc, h):
    return f'<ellipse cx="{x}" cy="{yc}" rx="9" ry="{h}" fill="#cfe9c9" stroke="#6a9f62" stroke-width="2"/>'
def anode_disc(x, yc, h=20):
    return RECT(x - 4, yc - h, 8, h - 4, METAL_D, METAL, 1.2) + RECT(x - 4, yc + 4, 8, h - 4, METAL_D, METAL, 1.2)

# ───────── O01 طبيعة الإلكترون والموجات الكهرومغناطيسية
def o01():
    W = 230; H = 230; b = ''
    for k in range(4):
        ox = k * W; b += T(ox + W / 2, 28, f'({k + 1})', 17, weight='bold')
        if k: b += L(ox, 12, ox, H - 10, GRID, 1.5)
    # (1) إلكترون ساكن
    b += electron(W / 2, 120) + T(W / 2, 200, 'إلكترون ساكن', 15)
    # (2) إلكترون يتحرك بسرعة ثابتة: مخطط حركة بمسافات وأسهم متساوية
    ox = W
    for i in range(4):
        x = ox + 30 + i * 52
        b += DOT(x, 120, 4.5, INK) + ARROW(x + 5, 98, x + 37, 98, C_VEL, 2.2, 9)
    b += electron(ox + 30 + 3 * 52, 120, 8) + lab_v(ox + 200, 90, anchor='start')
    b += T(ox + W / 2, 185, 'يتحرك في خط مستقيم', 15) + T(ox + W / 2, 207, 'بسرعة ثابتة', 15)
    # (3) إلكترون يهتز في سلك هوائي متصل بمصدر متناوب
    ox = 2 * W; cx = ox + W / 2
    b += L(cx, 50, cx, 150, '#b5651d', 5) + electron(cx + 22, 100, 8)
    b += ARROW(cx + 44, 100, cx + 44, 66, C_VEL, 2.2, 9) + ARROW(cx + 44, 100, cx + 44, 134, C_VEL, 2.2, 9)
    b += L(cx, 150, cx, 160, INK, 2) + f'<circle cx="{cx}" cy="172" r="12" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<path d="M {cx - 7} 172 C {cx - 4} 164 {cx - 1} 164 {cx} 172 S {cx + 4} 180 {cx + 7} 172" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += T(cx, 205, 'يهتز ذهابًا وإيابًا', 15) + T(cx, 225, 'في سلك هوائي', 15)
    # (4) إلكترون ساكن داخل مجال مغناطيسي منتظم (لا تؤثر فيه قوة مغناطيسية فيبقى ساكنًا)
    ox = 3 * W
    b += grid(ox + 55, 65, ox + 175, 165, 'into', 40, 33, clear=[(ox + 90, 100, ox + 140, 140)]) + electron(ox + W / 2, 120)
    b += lab_B(ox + 200, 68) + T(ox + W / 2, 195, 'إلكترون ساكن داخل', 15) + T(ox + W / 2, 217, 'مجال مغناطيسي', 15)
    C('c5l1-o01-cases.svg', 4 * W, H + 6, b)

    # مقالي 2: هوائي إرسال متصل بمصدر تيار متناوب، وإلكترون في السلك يهتز
    b = ''
    cx = 200
    b += L(cx, 40, cx, 150, '#b5651d', 6) + L(cx, 190, cx, 300, '#b5651d', 6)
    b += L(cx, 150, cx, 158, INK, 2) + L(cx, 182, cx, 190, INK, 2)
    b += f'<circle cx="{cx}" cy="170" r="13" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<path d="M {cx - 8} 170 C {cx - 5} 161 {cx - 1} 161 {cx} 170 S {cx + 5} 179 {cx + 8} 170" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += L(cx - 16, 170, cx - 60, 170, MUTED, 1.2) + T(cx - 66, 176, 'مصدر تيار متناوب', 15, 'end')
    b += electron(cx + 22, 85, 8) + ARROW(cx + 42, 85, cx + 42, 52, C_VEL, 2.2, 9) + ARROW(cx + 42, 85, cx + 42, 118, C_VEL, 2.2, 9)
    b += L(cx - 6, 60, cx - 50, 60, MUTED, 1.2) + T(cx - 56, 66, 'هوائي', 15, 'end')
    b += T(cx + 62, 90, 'إلكترون يهتز', 14, 'start')
    C('c5l1-o01-antenna.svg', 400, 330, b)

# ───────── O02 أنبوب أشعة المهبط
def tube_parts(numbered):
    """أنبوب تومسون كالشكل 1-5 بأجزاء مرقمة. numbered: قاموس من اسم الجزء إلى رقمه."""
    yc = 190; b = tube_outline(70, 640, yc, 50, 105, 470)
    # المهبط (يسار) والمصعد بشقين
    b += RECT(78, yc - 18, 10, 36, METAL_D, '#7d8794', 1.5)
    b += anode_disc(190, yc) + anode_disc(240, yc)
    # الصفيحتان
    b += plate(330, yc - 34, 110) + plate(330, yc + 26, 110)
    # وجه قطب المغناطيس خلف الأنبوب في منطقة الصفيحتين
    i = b.index('<rect'); b = b[:i] + f'<circle cx="385" cy="{yc}" r="62" fill="#c9ced6" stroke="{METAL_D}" stroke-width="2" opacity="0.75"/>' + b[i:]
    # الحزمة والشاشة
    b += screen(632, yc, 88) + L(88, yc, 626, yc, BEAM, 3) + DOT(626, yc, 4.5, '#2f7a2a')
    # البطارية بين المهبط والمصعد، والموجب إلى المصعد
    b += L(83, yc - 18, 83, 70, INK, 2) + L(83, 70, 160, 70, INK, 2) + battery_h(175, 70, True) + L(190, 70, 215, 70, INK, 2) + L(215, 70, 215, yc - 22, INK, 2)
    b += L(190, yc - 22, 240, yc - 22, INK, 2)
    pos = {'cathode': (83, yc + 18, 83, yc + 75), 'anode': (240, yc + 20, 230, yc + 85), 'plates': (430, yc + 34, 470, yc + 110),
           'magnet': (360, yc - 52, 330, yc - 120), 'screen': (636, yc - 70, 610, yc - 130)}
    for part, n in numbered.items():
        x, y, lx, ly = pos[part]; b += num(x, y, n, lx, ly)
    return b
def o02():
    C('c5l1-o02-tube.svg', 680, 320, tube_parts({'screen': 1, 'plates': 2, 'cathode': 3, 'anode': 4, 'magnet': 5}))
    # قطبان X (يسار) وY (يمين) داخل أنبوب مفرغ، والطرف الموجب للبطارية موصول بـ X
    yc = 170; b = tube_outline(60, 520, yc, 34, 34, 440)
    b += RECT(110, yc - 26, 12, 52, METAL_D, '#7d8794', 1.5) + RECT(450, yc - 26, 12, 52, METAL_D, '#7d8794', 1.5)
    b += T(116, yc + 58, 'X', 18, italic=False, weight='bold') + T(456, yc + 58, 'Y', 18, italic=False, weight='bold')
    b += L(116, yc - 26, 116, 60, INK, 2) + L(116, 60, 270, 60, INK, 2) + battery_h(285, 60, False) + L(300, 60, 456, 60, INK, 2) + L(456, 60, 456, yc - 26, INK, 2)
    C('c5l1-o02-electrodes.svg', 580, 250, b)

# ───────── O03 تجربة تومسون مع الإلكترونات
def deflect_region(x0, x1, yc, gap=70, with_plates=True, signs=True, B='into', blabel=True):
    b = ''
    if with_plates:
        b += plate(x0, yc - gap / 2 - 8, x1 - x0, 8, '+' if signs else None) + plate(x0, yc + gap / 2, x1 - x0, 8, '−' if signs else None)
    b += grid(x0 + 18, yc - gap / 2 + 14, x1 - 10, yc + gap / 2 - 10, B, 34, 28, clear=[(x0, yc - 9, x1, yc + 9)])
    if blabel: b += lab_B(x1 - 4, yc - gap / 2 - 18, anchor='end') if not with_plates else lab_B(x0 - 10, yc - gap / 2 - 14)
    return b
def o03():
    # الشكل: البقعتان O (حزمة غير منحرفة) وP (بعد إزالة المجال الكهربائي)
    yc = 160; b = ''
    b += plate(120, yc - 50, 190, 8) + plate(120, yc + 42, 190, 8)
    b += grid(140, yc - 28, 300, yc + 30, 'into', 32, 29, clear=[(120, yc - 8, 320, yc + 8)])
    b += lab_B(108, yc - 56)
    b += L(30, yc, 600, yc, BEAM, 3)
    # بعد إزالة E: الإلكترون (يتحرك يمينًا وB داخل الورقة) ينحرف إلى أسفل في قوس داخل منطقة المجال ثم يستقيم
    R = 1000; cx, cy = 120, yc + R; a_end = math.degrees(math.asin(190 / R))
    b += arc(cx, cy, R, -90, -90 + a_end, BEAM, 2.5, '7 5')
    ex, ey = cx + R * math.sin(math.radians(a_end)), cy - R * math.cos(math.radians(a_end))
    slope = math.tan(math.radians(a_end)); x2 = 600; y2 = ey + slope * (x2 - ex)
    b += L(ex, ey, x2, y2, BEAM, 2.5, '7 5')
    b += f'<rect x="600" y="{yc - 110}" width="14" height="220" fill="#cfe9c9" stroke="#6a9f62" stroke-width="2"/>'
    b += DOT(600, yc, 5, '#2f7a2a') + DOT(600, y2, 5, '#2f7a2a')
    b += T(628, yc + 6, 'O', 17, 'start', italic=False) + T(628, y2 + 6, 'P', 17, 'start', italic=False)
    b += T(560, 40, 'الشاشة', 15)
    b += electron(40, yc - 26, 8) + ARROW(54, yc - 26, 92, yc - 26, C_VEL, 2.4, 10) + lab_v(100, yc - 30, anchor='start')
    C('c5l1-o03-spots.svg', 680, 300, b)
    # الشكل: منطقة الصفيحتين والمجال المغناطيسي، والحزمة تدخل من اليسار (لسؤال الإلكترونات الأسرع)
    yc = 150; b = plate(140, yc - 60, 280, 8, '+') + plate(140, yc + 52, 280, 8, '−')
    b += grid(160, yc - 36, 410, yc + 40, 'into', 36, 30, clear=[(140, yc - 10, 430, yc + 10)])
    b += lab_B(128, yc - 70)
    b += L(20, yc, 140, yc, BEAM, 3) + electron(60, yc, 9) + ARROW(76, yc - 22, 118, yc - 22, C_VEL, 2.4, 10) + lab_v(126, yc - 26, anchor='start')
    C('c5l1-o03-fast.svg', 470, 260, b)
    # مقالي 2: إعدادات تجربة تومسون كالشكل 1-5 مبسطة بأسماء الأجزاء
    yc = 190; b = tube_outline(70, 680, yc, 50, 108, 500)
    b += f'<circle cx="420" cy="{yc}" r="64" fill="#c9ced6" stroke="{METAL_D}" stroke-width="2" opacity="0.75"/>'
    b += RECT(78, yc - 18, 10, 36, METAL_D, '#7d8794', 1.5) + anode_disc(200, yc, 24) + anode_disc(250, yc, 24)
    b += plate(360, yc - 38, 120) + plate(360, yc + 30, 120)
    b += T(498, yc - 30, '+', 17, color=PLUS, weight='bold') + T(498, yc + 40, '−', 17, weight='bold')
    b += grid(372, yc - 18, 470, yc + 20, 'into', 32, 34, clear=[(360, yc - 8, 480, yc + 8)])
    b += screen(672, yc, 92) + L(88, yc, 666, yc, BEAM, 3) + DOT(666, yc, 4.5, '#2f7a2a')
    b += L(83, yc - 18, 83, 70, INK, 2) + L(83, 70, 170, 70, INK, 2) + battery_h(185, 70, True) + L(200, 70, 225, 70, INK, 2) + L(225, 70, 225, yc - 26, INK, 2) + L(200, yc - 26, 250, yc - 26, INK, 2)
    b += L(83, yc + 18, 83, yc + 70, MUTED, 1.2) + T(83, yc + 88, 'المهبط', 14)
    b += L(225, yc + 26, 225, yc + 70, MUTED, 1.2) + T(225, yc + 88, 'المصعد والشقوق', 14)
    b += L(440, yc + 38, 470, yc + 110, MUTED, 1.2) + T(470, yc + 128, 'صفيحتا الانحراف', 14)
    b += L(400, yc - 60, 380, yc - 118, MUTED, 1.2) + T(380, yc - 126, 'مغناطيس (المجال داخل الورقة)', 14)
    b += lab_B(452, yc - 50)
    b += L(676, yc - 80, 650, yc - 130, MUTED, 1.2) + T(650, yc - 138, 'طبقة فلورسنت', 14)
    C('c5l1-o03-setup.svg', 720, 340, b)

# ───────── O04 تجربة تومسون مع البروتونات
def o04():
    # الإلكترون (يمينًا، B داخل الورقة) ينحرف إلى أسفل بنصف قطر صغير؛ والمسارات المرشحة للبروتون
    yc = 170; x0 = 120; b = grid(150, 40, 560, 310, 'into', 41, 40, clear=[(100, yc - 12, 600, yc + 12), (530, 55, 600, 85), (530, 255, 600, 290), (250, 55, 290, 85)])
    b += lab_B(585, 40, anchor='start')
    b += RECT(40, yc - 16, 80, 32, MUTED, '#eef2f8', 1.2) + T(80, yc + 6, 'مصدر', 13)
    b += L(120, yc, 150, yc, INK, 2.5)
    r_e = 95
    b += arc(150, yc + r_e, r_e, -90, 0, BEAM, 3) + RECT(256, yc + 84, 112, 26, '#fff', '#fff', 0) + T(262, yc + 103, 'مسار الإلكترون', 14, 'start', color=BEAM)
    # المسارات المرشحة
    R1 = 900
    b += arc(150, yc - R1, R1, 90, 90 - math.degrees(math.asin(400 / R1)), INK, 2, '7 5', sweep=0)
    x1e = 150 + 400; y1e = yc - R1 + R1 * math.cos(math.asin(400 / R1))
    b += T(x1e + 12, y1e - 4, '(1)', 15, 'start', weight='bold')
    b += arc(150, yc - r_e, r_e, 90, 0, INK, 2, '7 5', sweep=0) + T(262, yc - 98, '(2)', 15, 'start', weight='bold')
    b += arc(150, yc + R1, R1, -90, -90 + math.degrees(math.asin(400 / R1)), INK, 2, '7 5')
    y3e = yc + R1 - R1 * math.cos(math.asin(400 / R1))
    b += T(x1e + 12, y3e + 16, '(3)', 15, 'start', weight='bold')
    r4 = 55
    b += arc(150, yc - r4, r4, 90, 0, INK, 2, '7 5', sweep=0) + T(212, yc - 60, '(4)', 15, 'start', weight='bold')
    b += ARROW(122, yc - 16, 150, yc - 16, C_VEL, 2.2, 9) + lab_v(136, yc - 24)
    C('c5l1-o04-paths.svg', 640, 330, b)
    # مقالي 1: أنبوب تومسون بعد تعديله: عكس المجال بين القطبين وإضافة غاز الهيدروجين
    yc = 170; b = tube_outline(70, 640, yc, 52, 100, 480)
    b += RECT(100, yc - 26, 12, 52, METAL_D, '#7d8794', 1.5)
    b += RECT(226, yc - 30, 10, 24, METAL_D, METAL, 1.2) + RECT(226, yc + 6, 10, 24, METAL_D, METAL, 1.2)
    b += L(106, yc - 26, 106, 60, INK, 2) + L(106, 60, 155, 60, INK, 2) + battery_h(170, 60, False) + L(185, 60, 231, 60, INK, 2) + L(231, 60, 231, yc - 30, INK, 2)
    b += plate(330, yc - 40, 120) + plate(330, yc + 32, 120) + grid(345, yc - 20, 440, yc + 22, 'into', 32, 34, clear=[(330, yc - 8, 450, yc + 8)])
    b += L(236, yc, 626, yc, ION, 3) + DOT(626, yc, 4.5, '#2f7a2a') + screen(632, yc, 84)
    for xx in (140, 170, 200): b += proton(xx, yc + (12 if xx == 170 else -12), 7)
    b += L(150, yc + 34, 150, yc + 95, '#7d8794', 8) + T(150, yc + 118, 'غاز الهيدروجين', 14)
    b += L(400, yc + 40, 420, yc + 100, MUTED, 1.2) + T(420, yc + 118, 'مجالان كهربائي ومغناطيسي', 14)
    b += L(530, yc + 2, 545, yc + 30, MUTED, 1.2) + T(545, yc + 50, 'حزمة أيونات موجبة', 14, color=ION)
    C('c5l1-o04-tube.svg', 680, 310, b)

# ───────── O05 مسائل أنبوب أشعة المهبط
def o05():
    # بروتون في مجال خارج من الورقة (•): عند القمة يتحرك يمينًا فتكون القوة إلى أسفل والمركز تحته
    b = grid(40, 40, 400, 240, 'out', 45, 50, clear=[(330, 25, 420, 55), (160, 60, 280, 80), (270, 160, 350, 195)])
    cx, cy, R = 220, 250, 160
    b += arc(cx, cy, R, -150, -30, INK, 2, '6 5')
    b += L(cx, cy, cx + R * math.cos(math.radians(-60)), cy + R * math.sin(math.radians(-60)), INK, 2)
    b += T(cx + 60, cy - 70, 'r = 15 cm', 15, 'start', italic=False)
    b += T(cx, cy - R - 12, 'مسار البروتون', 14)
    b += T(415, 40, 'B = 0.25 T', 15, 'end', color=C_FIELD)
    C('c5l1-o05-proton.svg', 440, 270, b)
    # منطقة الاتزان ثم منطقة المجال المغناطيسي وحده: بروتون (يمينًا، B داخل الورقة) ينحرف إلى أعلى
    yc = 200; b = plate(60, yc - 48, 200, 8, '+') + plate(60, yc + 40, 200, 8, '−')
    b += grid(78, yc - 26, 250, yc + 28, 'into', 34, 27, clear=[(60, yc - 9, 270, yc + 9)])
    b += grid(320, 50, 560, 330, 'into', 40, 40, clear=[(300, yc - 9, 330, yc + 9)])
    b += L(300, 30, 300, 350, MUTED, 1.2, '4 4')
    b += L(20, yc, 300, yc, ION, 3) + proton(32, yc - 22, 8)
    R = 120; b += arc(300, yc - R, R, 90, 0, ION, 2.8, sweep=0)
    b += L(300, yc - R, 300 + R * math.cos(math.radians(30)), yc - R + R * math.sin(math.radians(30)), INK, 1.8, '5 4')
    b += RECT(354, yc - 118, 52, 26, '#fff', '#fff', 0) + T(360, yc - 100, 'r = ?', 15, 'start', italic=False)
    b += T(160, yc - 66, 'E = 6.0×10^3 N/C', 14, italic=False) + T(160, yc + 80, 'B = 0.20 T', 14, color=C_FIELD)
    b += T(560, 30, 'B = 0.20 T', 14, 'end', color=C_FIELD)
    C('c5l1-o05-selector.svg', 600, 360, b)
    # مقالي 1: إلكترون في مجال داخل الورقة (×) كالمثال 1: عند القمة يتحرك يمينًا والقوة نحو المركز أسفله
    b = grid(40, 50, 400, 290, 'into', 45, 48, clear=[(180, 80, 300, 115), (185, 115, 245, 185), (375, 25, 420, 60), (165, 220, 200, 250)])
    cx, cy, R = 200, 300, 200
    b += arc(cx, cy, R, -135, -45, INK, 2, '6 5')
    px, py = cx, cy - R
    b += electron(px, py, 8) + ARROW(px + 10, py, px + 70, py, C_VEL, 2.6, 11) + lab_v(px + 78, py - 6, anchor='start')
    b += ARROW(px, py + 10, px, py + 80, C_FORCE, 2.6, 11) + lab_FB(px + 12, py + 66, anchor='start')
    b += L(px, py + 80, cx, cy, INK, 1.5, '4 4') + lab_r(cx - 12, cy - 60)
    b += lab_B(410, 46, anchor='end')
    C('c5l1-o05-e1.svg', 440, 320, b)

# ───────── O06 النظائر
def o06():
    # الشاشة وعليها بقعتان متوهجتان لأيونات النيون
    b = f'<ellipse cx="200" cy="150" rx="110" ry="120" fill="#cfe9c9" stroke="#6a9f62" stroke-width="2.5"/>'
    for y in (95, 128):
        b += f'<circle cx="200" cy="{y}" r="11" fill="#f4f9c8" stroke="#a5b833" stroke-width="1.5"/>' + DOT(200, y, 4.5, '#e2c200')
    b += T(200, 295, 'شاشة الأنبوب', 15)
    C('c5l1-o06-spots.svg', 400, 310, b)
    # مساران لأيونات نيون موجبة تدخل من الأسفل إلى أعلى في مجال خارج من الورقة (•) فتنحني يمينًا (مع عقارب الساعة)
    b = grid(40, 40, 520, 240, 'out', 40, 40, clear=[(20, 230, 520, 290), (170, 120, 210, 150), (250, 40, 290, 80), (500, 20, 540, 50)])
    sx, sy = 90, 250
    b += RECT(sx - 14, sy + 6, 28, 30, MUTED, '#f6d5d0', 1.2) + L(sx - 18, sy + 2, sx - 4, sy + 2, INK, 3) + L(sx + 4, sy + 2, sx + 18, sy + 2, INK, 3)
    b += RECT(240, sy - 4, 290, 10, INK, '#6b7280', 1)
    for R, n in ((100, '(1)'), (180, '(2)')):
        b += arc(sx + R, sy, R, 180, 360, ION, 2.8)
        b += T(sx + R, sy - R - 10, n, 15, weight='bold')
    b += T(400, sy + 34, 'فيلم', 14) + lab_B(530, 36, anchor='end')
    C('c5l1-o06-paths.svg', 560, 300, b)

if __name__ == '__main__':
    o01(); o02(); o03(); o04(); o05(); o06()
