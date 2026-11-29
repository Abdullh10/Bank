import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 5-1 تفاعلات المجالات الكهربائية والمغناطيسية والمادة — الجزء b (الأهداف O07–O12):
# مطياف الكتلة (المكونات والمسارات والعلامات على الفيلم)، واتجاهات المجالين لانحراف الحزمة أو مرورها دون انحراف،
# وتحليل العلامات على الفيلم (النظائر ونسب وفرتها).
# اصطلاحات الفصل 5 كالكتاب: المجال المغناطيسي أخضر (× داخل الورقة و• خارجها) ورمزه B قائم، السرعة سهم أحمر ورمزها v مائل،
# المجال الكهربائي E قائم وأسهمه داكنة بين صفيحتين، فرق الجهد V قائم. مسارات الأيونات خط متقطع داكن كأمثلة الكتاب.
# تحقق الاتجاهات: F = qv×B للشحنة الموجبة ويعكس للسالبة؛ القوة الكهربائية في اتجاه E للموجبة (نحو اللوح السالب).
import math

C_B = '#1f8a4c'
FILM = '#5b6270'
PLATE = '#9aa3b0'
PLUS = '#c0392b'

def cross(x, y, s=6, c=C_B): return L(x - s, y - s, x + s, y + s, c, 2.2) + L(x - s, y + s, x + s, y - s, c, 2.2)
def dot_out(x, y, c=C_B): return DOT(x, y, 4.2, c)
def field(x0, y0, nx_, ny_, step, kind, skip=(), arcs=()):
    """شبكة رموز المجال؛ skip مستطيلات تُترك فارغة، arcs دوائر (cx, cy, r) تُبعد عنها الرموز 11 px حتى لا تغطي المسار."""
    out = ''
    for i in range(nx_):
        for j in range(ny_):
            x, y = x0 + i * step, y0 + j * step
            if any(a <= x <= b and c <= y <= d for a, b, c, d in skip): continue
            if any(abs(math.hypot(x - cx, y - cy) - r) < 11 for cx, cy, r in arcs): continue
            out += (cross if kind == 'in' else dot_out)(x, y)
    return out
def ion(x, y, sign, r=10):
    fill = '#f6d5d0' if sign == '+' else '#d5e3f6'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>' + T(x, y + 5.5, '+' if sign == '+' else '−', 16, weight='bold')
def vel(x1, y1, x2, y2, lx, ly): return ARROW(x1, y1, x2, y2, C_VEL, 3) + T(lx, ly, 'v', 18, color=C_VEL, italic=True)
def arc(cx, cy, r, a0, a1, color=INK, w=2.2, dash='7 5'):
    """قوس بالدرجات (0 = يمين، 90 = أعلى، اتجاه عكس عقارب الساعة موجب)."""
    pts = []
    n = 60
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n); pts.append(f'{cx + r * math.cos(a):.1f},{cy - r * math.sin(a):.1f}')
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{w}"{da}/>'
def plate(x, y, w, h=10, sign=None):
    b = RECT(x, y, w, h, INK, PLATE, 1.5)
    if sign: b += T(x - 14, y + h / 2 + 6, sign, 20, color=PLUS if sign == '+' else INK, weight='bold')
    return b
def efield(x0, x1, ytop, ybot, up, n=5):
    b = ''
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        b += ARROW(x, ybot - 4, x, ytop + 4, MUTED, 1.8, 9) if up else ARROW(x, ytop + 4, x, ybot - 4, MUTED, 1.8, 9)
    return b
def film_bar(x0, x1, y): return RECT(x0, y, x1 - x0, 9, INK, FILM, 1.2)
def mark(x, y, w=6, color='#d23a2a'): return RECT(x - w / 2, y - 4, w, 17, color, color, 1)
def dim(x1, x2, y, text):
    """خط قياس أفقي بسهمين ونص فوقه."""
    return (ARROW((x1 + x2) / 2, y, x1, y, INK, 1.4, 8) + ARROW((x1 + x2) / 2, y, x2, y, INK, 1.4, 8) + L(x1, y - 7, x1, y + 7, INK, 1.2) + L(x2, y - 7, x2, y + 7, INK, 1.2)
            + T((x1 + x2) / 2, y - 8, text, 15))
def C(name, w, h, body): save(name, svg(w, h, body))

# ───────── O07: مخطط مطياف الكتلة بأحرف للأجزاء
def o07():
    W, H = 600, 470; sx, sy = 230, 250   # الشق
    b = RECT(40, 40, 520, 210, C_B, '#eef7f1', 1.5)
    b += field(70, 66, 11, 4, 44, 'out', arcs=[(sx + 120, sy, 120)], skip=[(80, 120, 120, 160)])
    b += T(545, 62, 'B', 18, color=C_B)
    # الجدار والفيلم
    b += L(40, sy, sx - 8, sy, INK, 3) + film_bar(sx + 8, 560, sy - 4)
    r = 120
    b += arc(sx + r, sy, r, 180, 0) + mark(sx + 2 * r, sy)
    b += ARROW(sx, sy - 2, sx, sy - 40, C_VEL, 3)
    # مصفاة التسريع: صفيحتان بشقين وبطارية V
    b += RECT(sx - 70, 300, 62, 8, INK, PLATE, 1.5) + RECT(sx + 8, 300, 62, 8, INK, PLATE, 1.5)
    b += RECT(sx - 70, 345, 62, 8, INK, PLATE, 1.5) + RECT(sx + 8, 345, 62, 8, INK, PLATE, 1.5)
    b += L(sx, 395, sx, sy + 2, INK, 1.6, '4 4')
    # البطارية V موصولة بالصفيحتين
    bx = sx + 140
    b += L(sx + 70, 304, bx, 304, INK, 1.8) + L(sx + 70, 349, bx, 349, INK, 1.8)
    b += L(bx, 304, bx, 318, INK, 1.8) + L(bx, 335, bx, 349, INK, 1.8)
    b += L(bx - 14, 318, bx + 14, 318, INK, 2.4) + L(bx - 8, 326, bx + 8, 326, INK, 3.2) + L(bx - 14, 330, bx + 14, 330, INK, 2.4) + L(bx - 8, 335, bx + 8, 335, INK, 3.2)
    b += T(bx + 26, 332, 'V', 18)
    # مصدر الأيون
    b += RECT(sx - 45, 380, 90, 50, INK, '#fde7d6', 1.8) + T(sx, 412, 'غاز', 15)
    b += ARROW(sx - 140, 405, sx - 48, 405, MUTED, 2.4) + T(sx - 140, 395, 'حزمة إلكترونات', 13, 'start', MUTED)
    # الأحرف
    lab = lambda x, y, t: f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 6, t, 16, weight='bold')
    b += lab(sx + 95, 405, 'أ') + L(sx + 81, 405, sx + 47, 405, MUTED, 1.2)
    b += lab(sx - 105, 326, 'ب') + L(sx - 91, 326, sx - 72, 326, MUTED, 1.2)
    b += lab(100, 140, 'ج')
    b += lab(520, 290, 'د') + L(520, 276, 505, 256, MUTED, 1.2)
    C('c5l1-o07-spectrometer.svg', W, H, b)

    # مساران لأيونين لهما الشحنة نفسها، والعلامتان X وY
    W, H = 560, 300; sx, sy = 120, 240
    b = RECT(30, 30, 500, 210, C_B, '#eef7f1', 1.5) + field(55, 52, 11, 4, 42, 'out', arcs=[(sx + 130, sy, 130), (sx + 170, sy, 170)])
    b += T(515, 50, 'B', 18, color=C_B)
    b += L(30, sy, sx - 8, sy, INK, 3) + film_bar(sx + 8, 530, sy - 4)
    for r in (130, 170):
        b += arc(sx + r, sy, r, 180, 0) + mark(sx + 2 * r, sy)
    b += ARROW(sx, sy + 40, sx, sy + 4, C_VEL, 3) + T(sx - 14, sy + 30, 'v', 18, color=C_VEL, italic=True)
    b += T(sx + 260, sy + 40, 'X', 18, weight='bold') + T(sx + 340, sy + 40, 'Y', 18, weight='bold')
    b += T(sx, sy + 58, 'الشق', 14)
    C('c5l1-o07-two-marks.svg', W, H + 20, b)

# ───────── O09: بعد العلامة عن الشق
def o09():
    W, H = 560, 320; sx, sy = 110, 230
    b = RECT(30, 30, 500, 200, C_B, '#eef7f1', 1.5) + field(55, 52, 11, 4, 42, 'out', arcs=[(sx + 160, sy, 160)])
    b += T(515, 50, 'B', 18, color=C_B)
    b += L(30, sy, sx - 8, sy, INK, 3) + film_bar(sx + 8, 530, sy - 4)
    r = 160
    b += arc(sx + r, sy, r, 180, 0) + mark(sx + 2 * r, sy)
    b += ARROW(sx, sy + 40, sx, sy + 4, C_VEL, 3) + T(sx - 14, sy + 30, 'v', 18, color=C_VEL, italic=True)
    b += dim(sx, sx + 2 * r, sy + 50, '20.2 cm')
    b += T(sx, sy + 76, 'الشق', 14) + T(sx + 2 * r, sy + 76, 'العلامة', 14)
    C('c5l1-o09-mark-distance.svg', W, H, b)

# ───────── O11: اتجاهات المجالين
def tube(upper_lab, lower_lab, name, signs=None):
    W, H = 560, 260
    b = f'<path d="M 40 110 L 150 110 L 190 95 L 400 95 Q 470 60 520 40 L 520 220 Q 470 200 400 165 L 190 165 L 150 150 L 40 150 Z" fill="#e8f3f6" stroke="{MUTED}" stroke-width="1.6"/>'
    b += RECT(46, 118, 18, 24, INK, '#c9ced6', 1.2) + T(55, 178, 'المهبط', 13, color=MUTED)
    b += plate(250, 102, 120, 9, signs[0] if signs else None) + plate(250, 149, 120, 9, signs[1] if signs else None)
    b += L(64, 130, 505, 130, '#2a7fb8', 2)
    b += ARROW(110, 130, 175, 130, C_VEL, 3) + T(142, 122, 'v', 18, color=C_VEL, italic=True)
    b += T(310, 86, upper_lab, 14) + T(310, 190, lower_lab, 14)
    b += T(455, 122, 'حزمة إلكترونات', 13, color=MUTED)
    C(name, W, H, b)

def o11():
    tube('اللوح العلوي', 'اللوح السفلي', 'c5l1-o11-tube-plates.svg')

    # M2: حزمة إلكترونات إلى اليمين يراد حرفها لأسفل
    W, H = 520, 240
    b = RECT(200, 30, 260, 180, C_B, '#f4f8f5', 1.5, ) + T(400, 90, '؟', 30, color=C_B)
    b += ion(60, 90, '-') + vel(75, 90, 150, 90, 112, 80)
    b += L(150, 90, 200, 90, '#2a7fb8', 2) + arc(200, 90 + 220, 220, 90, 55, '#2a7fb8', 2, '7 5')
    b += T(330, 228, 'منطقة المجال المغناطيسي', 13, color=MUTED)
    C('c5l1-o11-beam-down.svg', W, H, b)

    # M3: أيونات موجبة تتجه لأعلى وتنحرف في اتجاه عقارب الساعة نحو فيلم على اليمين
    W, H = 520, 320; sx, sy = 140, 230
    b = RECT(30, 30, 460, 200, C_B, '#f4f8f5', 1.5) + T(80, 70, '؟', 30, color=C_B)
    b += L(30, sy, sx - 8, sy, INK, 3) + film_bar(sx + 8, 490, sy - 4)
    r = 130; b += arc(sx + r, sy, r, 180, 0) + mark(sx + 2 * r, sy)
    b += ARROW(sx + r * math.cos(math.radians(120)) + r, sy - r * math.sin(math.radians(120)), sx + r + r * math.cos(math.radians(105)), sy - r * math.sin(math.radians(105)), INK, 2.2, 10)
    b += ion(sx, sy + 70, '+') + ARROW(sx, sy + 56, sx, sy + 8, C_VEL, 3) + T(sx - 16, sy + 38, 'v', 18, color=C_VEL, italic=True)
    b += T(sx + 260, sy + 40, 'فيلم', 14) + T(250, 22, 'الحجرة المفرغة', 13, color=MUTED)
    C('c5l1-o11-clockwise.svg', W, H, b)

    # M5: مرشح السرعة: أيونات موجبة إلى اليمين، المجال × داخل الورقة، اللوحان دون إشارة
    W, H = 520, 250
    b = plate(160, 50, 260, 10) + plate(160, 190, 260, 10)
    b += ''.join(cross(185 + 42 * i, y) for i in range(6) for y in (82, 106, 154, 178)) + T(445, 100, 'B', 18, color=C_B)
    b += ion(60, 130, '+') + vel(75, 130, 140, 130, 106, 120)
    b += L(140, 130, 470, 130, INK, 1.6, '7 5')
    b += T(290, 36, 'اللوح العلوي', 14) + T(290, 226, 'اللوح السفلي', 14)
    C('c5l1-o11-selector.svg', W, H, b)

    # M6: إلكترون إلى اليمين، المجال الكهربائي لأعلى (اللوح السفلي موجب)
    W, H = 520, 250
    b = plate(160, 50, 260, 10, '−') + plate(160, 190, 260, 10, '+')
    b += efield(160, 420, 60, 190, True, 6) + T(445, 130, 'E', 18)
    b += ion(60, 130, '-') + vel(75, 130, 140, 130, 106, 120)
    C('c5l1-o11-electron-e-up.svg', W, H, b)

    # M7: جسيم يدخل مجالًا داخل الورقة متحركًا إلى اليمين وينحرف لأعلى
    W, H = 520, 300
    b = RECT(170, 20, 320, 240, C_B, '#f4f8f5', 1.5) + field(195, 45, 8, 6, 40, 'in', arcs=[(170, 50, 150)], skip=[(170, 180, 190, 210)])
    b += T(478, 284, 'B', 18, color=C_B)
    b += f'<circle cx="60" cy="200" r="10" fill="#eee" stroke="{INK}" stroke-width="1.8"/>' + T(60, 205, '؟', 14, weight='bold')
    b += vel(75, 200, 140, 200, 106, 190) + L(140, 200, 170, 200, INK, 2.2, '7 5')
    b += arc(170, 200 - 150, 150, -90, -10)
    C('c5l1-o11-curve-up.svg', W, H, b)

    # E1: بروتونات إلى اليمين، اللوح العلوي سالب والسفلي موجب
    W, H = 520, 250
    b = plate(160, 50, 260, 10, '−') + plate(160, 190, 260, 10, '+')
    b += ion(60, 130, '+') + vel(75, 130, 140, 130, 106, 120) + L(140, 130, 470, 130, INK, 1.6, '7 5')
    b += T(290, 36, 'اللوح العلوي', 14) + T(290, 226, 'اللوح السفلي', 14)
    C('c5l1-o11-protons.svg', W, H, b)

    # E2: أيونات موجبة لأعلى والفيلم على يسار الشق
    W, H = 520, 320; sx, sy = 380, 230
    b = RECT(30, 30, 460, 200, C_B, '#f4f8f5', 1.5) + T(440, 70, '؟', 30, color=C_B)
    b += L(sx + 8, sy, 490, sy, INK, 3) + film_bar(30, sx - 8, sy - 4)
    b += ion(sx, sy + 70, '+') + ARROW(sx, sy + 56, sx, sy + 8, C_VEL, 3) + T(sx + 16, sy + 38, 'v', 18, color=C_VEL, italic=True)
    b += T(150, sy + 40, 'فيلم', 14) + T(sx, sy + 105, 'الشق', 13, color=MUTED)
    C('c5l1-o11-film-left.svg', W, H + 20, b)

    # E3: أيونات موجبة تتحرك إلى اليسار، اللوح العلوي موجب
    W, H = 520, 250
    b = plate(100, 50, 260, 10, '+') + plate(100, 190, 260, 10, '−')
    b += ion(460, 130, '+') + vel(445, 130, 380, 130, 412, 120) + L(380, 130, 50, 130, INK, 1.6, '7 5')
    b += T(230, 36, 'اللوح العلوي', 14) + T(230, 226, 'اللوح السفلي', 14)
    C('c5l1-o11-ions-left.svg', W, H, b)

# ───────── O12: الفيلم والنظائر
def o12():
    # فيلم الكروم: مقياس الكتلة 50–55 وعلامات عرضها يتناسب مع الوفرة
    W, H = 300, 420; x0, y0, step = 110, 50, 62
    b = RECT(150, 30, 90, 360, INK, '#22252b', 1.2)
    for k, m in enumerate(range(50, 56)):
        y = y0 + k * step
        b += L(140, y, 156, y, INK, 2) + T(126, y + 5, str(m), 15, 'end')
    for m, p in [(50, 4.345), (52, 83.789), (53, 9.501), (54, 2.365)]:
        y = y0 + (m - 50) * step; hgt = 2 + 0.45 * p
        b += RECT(162, y - hgt / 2, 66, hgt, '#e0392b', '#e0392b', 0.5)
    b += T(60, 20, 'مقياس الكتلة', 13, color=MUTED) + T(195, 410, 'العلامات على الفيلم', 13, color=MUTED)
    C('c5l1-o12-chromium-film.svg', W, H + 10, b)

    # علامتان على بعدين من الشق
    W, H = 600, 360; sx, sy = 60, 270; k = 22   # px لكل cm
    b = RECT(20, 20, 560, 250, C_B, '#eef7f1', 1.5) + field(40, 40, 13, 6, 42, 'out', arcs=[(sx + 220, sy, 220), (sx + 229.0, sy, 229.0)])
    b += L(20, sy, sx - 6, sy, INK, 3) + film_bar(sx + 6, 585, sy - 4)
    d1, d2 = 20.00 * k, 20.82 * k
    b += arc(sx + d1 / 2, sy, d1 / 2, 180, 0) + arc(sx + d2 / 2, sy, d2 / 2, 180, 0)
    b += mark(sx + d1, sy) + mark(sx + d2, sy)
    b += dim(sx, sx + d1, sy + 40, '20.00 cm') + dim(sx, sx + d2, sy + 80, '20.82 cm')
    b += T(sx, sy + 102, 'الشق', 13)
    C('c5l1-o12-two-distances.svg', W, H + 20, b)

    # فيلم الأكسجين: ثلاث علامات (16 و17 و18) على أبعاد من الشق، عرضها يدل على الوفرة ترتيبًا لا تناسبًا
    # (O-16 الأعرض بكثير، O-17 الأرفع، O-18 أعرض منها). المسافة شق→العلامة 1 مختصرة بعلامة قطع، والرسم ليس بمقياس رسم.
    W, H = 600, 230
    b = film_bar(30, 570, 80)
    b += f'<rect x="30" y="76" width="18" height="18" fill="#fff" stroke="{INK}"/>' + T(39, 120, 'الشق', 13)
    # علامة القطع (خطان مائلان) بين الشق والعلامة 1
    b += RECT(132, 74, 16, 22, '#fff', '#fff', 0) + L(128, 98, 138, 72, INK, 1.6) + L(142, 98, 152, 72, INK, 1.6)
    def X(d): return 240 + (d - 18.00) * 240
    for d, wpx in [(18.00, 30), (18.55, 2.5), (19.09, 6.5)]:
        b += RECT(X(d) - wpx / 2, 72, wpx, 26, '#e0392b', '#e0392b', 0.5)
    for i, (d, t) in enumerate([(18.00, '18.00 cm'), (18.55, '18.55 cm'), (19.09, '19.09 cm')]):
        b += L(X(d), 102, X(d), 128 + 22 * i, MUTED, 1, '3 3') + T(X(d) + 6, 140 + 22 * i, t, 14, 'start')
        b += T(X(d), 60, ['1', '2', '3'][i], 16, weight='bold')
    b += T(300, 215, 'الأبعاد مقيسة من الشق إلى منتصف كل علامة (الرسم ليس بمقياس رسم)', 13, color=MUTED)
    C('c5l1-o12-oxygen-film.svg', W, H, b)

if __name__ == '__main__':
    o07(); o09(); o11(); o12()
