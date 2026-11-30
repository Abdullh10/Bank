import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 7-1 (الجزء a: الأهداف O01–O09): تجربة راذرفورد (الشكلان 1-7 و2-7 ص192–193)، شاشة كبريتات الزنك،
# المطياف (الشكل 5-7 ص194)، الطيف المستمر والخطي، تحليل خليط غازات، طيف الامتصاص (الشكل 7-7 ص195)،
# خطوط فرنهوفر والغلاف الغازي للشمس (الشكل 6-7 ص195)، ومقارنة طيف الشمس/نجم بأطياف انبعاث العناصر.
# اصطلاح الكتاب: جسيمات ألفا خطوط حمراء (الشكل 2-7)، الطيف المستمر ألوان من البنفسجي (400 nm) إلى الأحمر (750 nm)،
# طيف الانبعاث خطوط ملونة على خلفية سوداء، وطيف الامتصاص خطوط معتمة على طيف مستمر.
import math

ALPHA = '#d0312d'     # مسارات جسيمات ألفا (أحمر كالشكل 2-7)
GOLD = '#e8a92c'; GOLDF = '#fbe3a6'
LEAD = '#7b8494'
SCREEN = '#cfe8c4'

def C(name, w, h, body): save(name, svg(w, h, body))

def wl_rgb(nm):
    """لون تقريبي للطول الموجي المرئي (nm)."""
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

LO, HI = 400, 750

def strip(x, y, w, h, kind, lines=(), thick=None, nums=False, numsize=12, faint=(), shift=None):
    """شريط طيف بين 400 و750 nm. kind: 'cont' مستمر، 'emis' خطوط ملونة على أسود، 'abs' مستمر بخطوط معتمة."""
    X = lambda nm: x + (nm - LO) / (HI - LO) * w
    b = ''
    if kind in ('cont', 'abs'):
        gid = f'g{abs(hash((x, y, w, h))) % 100000}'
        stops = ''.join(f'<stop offset="{(nm - LO) / (HI - LO):.3f}" stop-color="{wl_rgb(nm)}"/>' for nm in range(LO, HI + 1, 10))
        b += f'<defs><linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>'
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})" stroke="{INK}" stroke-width="1.2"/>'
        for nm in lines:
            b += f'<rect x="{X(nm) - 1.6:.1f}" y="{y}" width="3.2" height="{h}" fill="#111"/>'
    else:
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0b0b0f" stroke="{INK}" stroke-width="1.2"/>'
        for nm in lines:
            tw = (thick or {}).get(nm, 3.0)
            op = 0.75 if nm in faint else 1
            b += f'<rect x="{X(nm) - tw / 2:.1f}" y="{y + 2}" width="{tw}" height="{h - 4}" fill="{wl_rgb(nm)}" opacity="{op}"/>'
    if nums:
        for nm in lines:
            b += T(X(nm) + (shift or {}).get(nm, 0), y + h + 15, f'{nm}', numsize, color=INK)
    return b

def scale_labels(x, y, w, size=13):
    return T(x, y, f'{LO} nm', size, 'start', MUTED) + T(x + w, y, f'{HI} nm', size, 'end', MUTED)

def tag(x, y, s, size=15):
    return f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, s, size, weight='bold')

def leader(x1, y1, x2, y2): return L(x1, y1, x2, y2, MUTED, 1.2)

# ───────────── O01: جهاز تجربة راذرفورد مرقّم الأجزاء (كالشكل 1-7)
def o01_setup():
    w, h = 620, 360; b = ''
    cx, cy = 360, 190
    # الشاشة الدائرية (حلقة) حول الصفيحة — منظر علوي مائل
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="200" ry="120" fill="{SCREEN}" stroke="{INK}" stroke-width="2"/>'
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="178" ry="104" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    # الصفيحة الرقيقة
    b += RECT(cx - 3, cy - 46, 6, 92, INK, GOLD, 1.4)
    # المصدر داخل قالب رصاص (خارج الحلقة يسارًا مع فتحة)
    b += RECT(40, cy - 34, 74, 68, INK, LEAD, 2) + f'<rect x="100" y="{cy - 6}" width="14" height="12" fill="#fff"/>'
    b += f'<circle cx="74" cy="{cy}" r="11" fill="{ALPHA}" stroke="{INK}" stroke-width="1.2"/>'
    # الحزمة (تعبر فتحة في الشاشة)
    b += f'<rect x="114" y="{cy - 5}" width="{cx - 117}" height="10" fill="{ALPHA}" opacity="0.85"/>'
    # مسارات بعد الصفيحة: معظمها مستقيم، وبعضها منحرف، وأحدها مرتد
    b += ARROW(cx + 3, cy, cx + 176, cy, ALPHA, 2.4, 10)
    b += ARROW(cx + 3, cy - 2, cx + 160, cy - 52, ALPHA, 2, 9)
    b += ARROW(cx + 3, cy + 2, cx + 150, cy + 60, ALPHA, 2, 9)
    b += ARROW(cx - 3, cy - 4, cx - 120, cy - 76, ALPHA, 2, 9)
    # ومضات على الشاشة
    for (fx, fy) in ((cx + 186, cy), (cx + 172, cy - 58), (cx + 162, cy + 66), (cx - 128, cy - 82)):
        b += f'<circle cx="{fx}" cy="{fy}" r="6" fill="#fff59a" stroke="{ORANGE}" stroke-width="1.4"/>'
    # الترقيم
    b += leader(74, cy - 34, 74, 112) + tag(74, 98, '1')
    b += leader(240, cy + 5, 240, 290) + tag(240, 304, '2')
    b += leader(cx, cy + 46, cx + 30, 300) + tag(cx + 30, 314, '3')
    b += leader(cx + 150, cy - 100, cx + 180, 40) + tag(cx + 180, 28, '4')
    C('c7l1-o01-setup.svg', w, h, b)

# ───────────── O01: توقع نموذج تومسون (شحنة موجبة موزعة بانتظام وإلكترونات كحبات الزبيب)
def o01_thomson():
    w, h = 600, 300; b = ''
    xs = (250, 350); ys = (70, 150, 230); R = 40
    for x0 in xs:
        for y0 in ys:
            b += f'<circle cx="{x0}" cy="{y0}" r="{R}" fill="#fde4d6" stroke="{INK}" stroke-width="1.5"/>'
            for (dx, dy) in ((-18, -16), (14, -20), (-22, 10), (18, 14), (0, 0), (-4, 24), (24, -2)):
                b += T(x0 + dx, y0 + dy + 4, '+', 12, color=RED, weight='bold')
            for (dx, dy) in ((-8, -26), (26, 6), (-26, -2), (8, 22), (6, -8)):
                b += f'<circle cx="{x0 + dx}" cy="{y0 + dy}" r="5" fill="#fff" stroke="#1f5fa8" stroke-width="1.3"/>' + L(x0 + dx - 2.5, y0 + dy, x0 + dx + 2.5, y0 + dy, '#1f5fa8', 1.4)
    # مسارات ألفا: انحرافات ضئيلة جدًا
    for (yy, dev) in ((40, -3), (110, 2), (150, 0), (190, -2), (262, 3)):
        b += f'<polyline points="30,{yy} 300,{yy} 560,{yy + dev}" fill="none" stroke="{ALPHA}" stroke-width="2.2"/>'
        b += ARROW(540, yy + dev * 0.92, 572, yy + dev * 1.04, ALPHA, 2.2, 10)
    b += T(30, 22, 'α', 18, 'start', ALPHA, 'bold', True)
    C('c7l1-o01-thomson.svg', w, h, b)

# ───────────── O02: مسارات جسيمات ألفا قرب الأنوية (كالشكل 2-7) مرقمة 1، 2، 3
def o02_paths():
    w, h = 640, 320; b = ''
    nx = 330
    nuclei = [(nx, 70), (nx, 160), (nx, 250), (nx + 50, 115), (nx + 50, 205)]
    for (x0, y0) in nuclei:
        b += f'<circle cx="{x0}" cy="{y0}" r="34" fill="{GOLDF}" opacity="0.55"/>'
        b += f'<circle cx="{x0}" cy="{y0}" r="5" fill="{ORANGE}"/>'
    # 1: مستقيم دون انحراف
    b += L(40, 34, 560, 34, ALPHA, 2.4) + ARROW(540, 34, 590, 34, ALPHA, 2.4, 11)
    b += L(40, 290, 560, 290, ALPHA, 2.4) + ARROW(540, 290, 590, 290, ALPHA, 2.4, 11)
    # 2: انحراف قليل
    b += f'<polyline points="40,138 300,138 340,134 590,110" fill="none" stroke="{ALPHA}" stroke-width="2.4"/>' + ARROW(570, 112, 592, 110, ALPHA, 2.4, 11)
    # 3: ارتداد بزاوية كبيرة (> 90°)
    b += L(40, 160, 318, 160, ALPHA, 2.4) + ARROW(318, 160, 90, 220, ALPHA, 2.4, 11)
    b += tag(612, 34, '1') + tag(612, 290, '1')
    b += tag(612, 110, '2') + tag(72, 244, '3')
    b += T(48, 24, 'α', 18, 'start', ALPHA, 'bold', True)
    C('c7l1-o02-paths.svg', w, h, b)

# ───────────── O03: جسيم ألفا يصطدم بالشاشة المطلية فتنبعث ومضة، ومراقب بالمجهر
def o03_screen():
    w, h = 590, 300; b = ''
    b += RECT(300, 40, 22, 220, INK, SCREEN, 2)
    b += T(311, 284, 'شاشة مطلية', 14)
    b += L(40, 150, 296, 150, ALPHA, 2.4) + ARROW(240, 150, 298, 150, ALPHA, 2.4, 11)
    b += T(70, 138, 'α', 18, 'start', ALPHA, 'bold', True)
    # ومضة
    fx, fy = 322, 150
    for k in range(10):
        a = 2 * math.pi * k / 10 - math.pi / 2
        b += L(fx + 10 * math.cos(a), fy + 10 * math.sin(a), fx + 24 * math.cos(a), fy + 24 * math.sin(a), ORANGE, 2)
    b += f'<circle cx="{fx}" cy="{fy}" r="8" fill="#fff59a" stroke="{ORANGE}" stroke-width="1.5"/>'
    # مجهر
    b += f'<g transform="translate(470 150) rotate(90)">' \
         f'<rect x="-14" y="-90" width="28" height="70" fill="#dfe3ea" stroke="{INK}" stroke-width="1.8"/>' \
         f'<rect x="-9" y="-20" width="18" height="40" fill="#c9ced8" stroke="{INK}" stroke-width="1.6"/>' \
         f'<rect x="-18" y="20" width="36" height="12" fill="#9aa5b4" stroke="{INK}" stroke-width="1.6"/></g>'
    b += T(470, 120, 'مجهر', 14)
    b += leader(fx + 8, fy + 20, 360, 230) + T(370, 246, 'ومضة', 14, 'start')
    C('c7l1-o03-screen.svg', w, h, b)

# ───────────── O04: المطياف مرقم الأجزاء (كالشكل 5a-7)
def o04_spectroscope():
    w, h = 640, 300; b = ''
    # أنبوب تفريغ الغاز ومصدر الجهد
    b += f'<rect x="70" y="60" width="26" height="180" rx="12" fill="#ffe9a8" stroke="{INK}" stroke-width="1.8"/>'
    b += RECT(74, 52, 18, 10, INK, LEAD, 1.4) + RECT(74, 238, 18, 10, INK, LEAD, 1.4)
    b += f'<polyline points="83,52 83,30 30,30 30,270 83,270 83,248" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += T(22, 155, 'فرق جهد عالٍ', 13, rotate=-90)
    # حزمة
    b += f'<polygon points="96,135 220,140 220,160 96,165" fill="#fff2b3" opacity="0.9"/>'
    # الشق
    b += RECT(222, 70, 10, 66, INK, '#8a93a3', 1.4) + RECT(222, 164, 10, 66, INK, '#8a93a3', 1.4)
    b += f'<polygon points="232,145 330,138 330,162 232,155" fill="#fff2b3" opacity="0.9"/>'
    # المنشور
    b += f'<polygon points="330,210 400,90 470,210" fill="#cfe6f7" stroke="{INK}" stroke-width="1.8" opacity="0.95"/>'
    # الأشعة المتشتتة إلى الكاشف
    for nm, yy in ((656, 120), (486, 175), (434, 196), (410, 208)):
        b += L(440, 165, 560, yy, wl_rgb(nm), 2.2)
    # الكاشف
    b += RECT(560, 70, 30, 170, INK, '#2b2f38', 1.8)
    for nm, yy in ((656, 120), (486, 175), (434, 196), (410, 208)):
        b += L(562, yy, 588, yy, wl_rgb(nm), 3)
    b += leader(83, 240, 83, 262) + tag(110, 270, '1')
    b += leader(227, 230, 227, 262) + tag(227, 276, '2')
    b += leader(400, 210, 400, 262) + tag(400, 276, '3')
    b += leader(575, 240, 575, 262) + tag(575, 276, '4')
    C('c7l1-o04-spectroscope.svg', w, h, b)

# ───────────── O05: شريطان: طيف مستمر (1) وطيف خطي (2)
def o05_strips():
    w, h = 600, 220; x, sw = 70, 500; b = ''
    b += tag(36, 55, '1') + strip(x, 30, sw, 50, 'cont')
    b += tag(36, 145, '2') + strip(x, 120, sw, 50, 'emis', (405, 436, 546, 579))
    b += scale_labels(x, 200, sw)
    C('c7l1-o05-strips.svg', w, h, b)

# ───────────── O06: أطياف انبعاث مرجعية وطيف عينة مجهولة (خليط)
O6_REF = {'الهيدروجين': (410, 434, 486, 656), 'الصوديوم': (589,), 'الزئبق': (405, 436, 546, 579)}
O6_SAMPLE = (405, 436, 546, 579, 589)   # زئبق (خطوط باهتة) + صوديوم (خط كثيف ساطع)

def o06_mixture():
    w, h = 660, 380; x, sw = 150, 470; b = ''
    y = 30
    for name, lines in O6_REF.items():
        b += T(x - 14, y + 26, name, 15, 'end') + strip(x, y, sw, 36, 'emis', lines, nums=True, shift={405: -4, 436: 4})
        y += 82
    b += T(x - 14, y + 26, 'العينة المجهولة', 15, 'end', weight='bold')
    b += strip(x, y, sw, 36, 'emis', O6_SAMPLE, thick={589: 7, 405: 2.2, 436: 2.2, 546: 2.2, 579: 2.2}, nums=True, faint=(405, 436, 546, 579), shift={579: -9, 589: 10})
    b += scale_labels(x, y + 72, sw)
    C('c7l1-o06-mixture.svg', w, h, b)

# ───────────── O07: ثلاثة أطياف للصوديوم: مستمر، انبعاث، امتصاص (كالشكل 7-7)
def o07_three():
    w, h = 600, 300; x, sw = 70, 500; b = ''
    b += tag(36, 55, '1') + strip(x, 30, sw, 50, 'emis', (589,), thick={589: 4})
    b += tag(36, 145, '2') + strip(x, 120, sw, 50, 'cont')
    b += tag(36, 235, '3') + strip(x, 210, sw, 50, 'abs', (589,))
    b += scale_labels(x, 290, sw)
    C('c7l1-o07-three.svg', w, h, b)

# ───────────── O07: جهاز إنتاج طيف الامتصاص بأجزاء مرقمة
def o07_setup():
    w, h = 640, 280; b = ''
    b += RECT(30, 115, 70, 46, INK, '#9aa5b4', 2) + RECT(100, 125, 12, 26, INK, '#cfd5de', 1.5)
    b += f'<polygon points="112,128 250,132 250,148 112,152" fill="#fffbe6" stroke="#e0d49a" stroke-width="1"/>'
    b += f'<rect x="200" y="95" width="90" height="90" fill="#ffd98a" opacity="0.75" stroke="{ORANGE}" stroke-width="1.5"/>'
    b += f'<polygon points="290,132 360,134 360,146 290,148" fill="#fffbe6" stroke="#e0d49a" stroke-width="1"/>'
    b += f'<polygon points="360,195 420,90 480,195" fill="#cfe6f7" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<polygon points="455,150 560,70 600,210 455,160" fill="#f2f2f2" opacity="0.6"/>'
    # الشاشة: طيف مستمر رأسي بخط معتم
    gid = 'o7v'
    stops = ''.join(f'<stop offset="{(nm - LO) / (HI - LO):.3f}" stop-color="{wl_rgb(nm)}"/>' for nm in range(LO, HI + 1, 10))
    b += f'<defs><linearGradient id="{gid}" x1="0" x2="0" y1="1" y2="0">{stops}</linearGradient></defs>'
    b += f'<rect x="580" y="60" width="26" height="160" fill="url(#{gid})" stroke="{INK}" stroke-width="1.4"/>'
    yd = 220 - (589 - LO) / (HI - LO) * 160
    b += f'<rect x="580" y="{yd - 1.6:.1f}" width="26" height="3.2" fill="#111"/>'
    b += leader(65, 161, 65, 236) + tag(65, 250, '1')
    b += leader(245, 185, 245, 236) + tag(245, 250, '2')
    b += leader(420, 195, 420, 236) + tag(420, 250, '3')
    b += leader(593, 220, 593, 236) + tag(593, 250, '4')
    C('c7l1-o07-setup.svg', w, h, b)

# ───────────── O08: ضوء الشمس يعبر غلافها الغازي ثم المطياف فيظهر طيف بخطوط معتمة
SUN_LINES = (410, 434, 486, 589, 656)

def o08_sun():
    w, h = 660, 300; b = ''
    cx, cy = 120, 140
    b += f'<circle cx="{cx}" cy="{cy}" r="100" fill="#fde7c8" opacity="0.8" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="5 4"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="68" fill="#ffb627" stroke="{ORANGE}" stroke-width="2"/>'
    b += leader(cx + 60, cy - 80, 290, 30) + T(298, 34, 'الغلاف الغازي', 14, 'start')
    b += T(cx, cy + 5, 'الشمس', 15, weight='bold')
    b += f'<polygon points="{cx + 66},{cy - 14} 360,{cy - 6} 360,{cy + 6} {cx + 66},{cy + 14}" fill="#fff3c4" stroke="#e0c86a" stroke-width="1"/>'
    b += f'<polygon points="360,{cy + 50} 400,{cy - 60} 440,{cy + 50}" fill="#cfe6f7" stroke="{INK}" stroke-width="1.8"/>'
    b += T(400, cy + 74, 'مطياف', 14)
    b += strip(470, cy - 25, 170, 50, 'abs', SUN_LINES)
    b += T(470, cy + 48, '400 nm', 12, 'start', MUTED) + T(640, cy + 48, '750 nm', 12, 'end', MUTED)
    C('c7l1-o08-sun.svg', w, h, b)

# ───────────── O09: طيف الشمس (امتصاص) وأطياف انبعاث عناصر معلومة
def o09_compare():
    w, h = 660, 400; x, sw = 150, 470; b = ''
    y = 30
    b += T(x - 14, y + 26, 'ضوء الشمس', 15, 'end', weight='bold') + strip(x, y, sw, 36, 'abs', SUN_LINES, nums=True)
    y += 82
    for name, lines in O6_REF.items():
        b += T(x - 14, y + 26, name, 15, 'end') + strip(x, y, sw, 36, 'emis', lines, nums=True)
        y += 82
    b += scale_labels(x, y - 4, sw)
    C('c7l1-o09-compare.svg', w, h, b)

# ───────────── O09: طيف نجم وأطياف انبعاث ثلاثة عناصر X وY وZ
STAR_LINES = (450, 520, 600, 640)
STAR_REF = {'X': (450, 600), 'Y': (520, 640), 'Z': (480, 560, 700)}

def o09_star():
    w, h = 660, 400; x, sw = 150, 470; b = ''
    y = 30
    b += T(x - 14, y + 26, 'ضوء النجم', 15, 'end', weight='bold') + strip(x, y, sw, 36, 'abs', STAR_LINES, nums=True)
    y += 82
    for name, lines in STAR_REF.items():
        b += T(x - 30, y + 26, 'العنصر', 15, 'end') + T(x - 14, y + 26, name, 17, 'end', italic=False, weight='bold') + strip(x, y, sw, 36, 'emis', lines, nums=True)
        y += 82
    b += scale_labels(x, y - 4, sw)
    C('c7l1-o09-star.svg', w, h, b)

if __name__ == '__main__':
    o01_setup(); o01_thomson(); o02_paths(); o03_screen(); o04_spectroscope(); o05_strips()
    o06_mixture(); o07_three(); o07_setup(); o08_sun(); o09_compare(); o09_star()
