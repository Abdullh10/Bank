import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 9-3 (الجزء a: الأهداف O01–O09): المسارع الخطي (الشكل 9-10b)، السنكروترون (الشكل 9-11b)،
# طرائق الكشف الثلاث (الشكل 9-12)، الفناء (الشكل 9-15)، جدول النموذج المعياري (الجدول 9-3)، نموذج الكوارك لاضمحلال بيتا (الشكل 9-18).
# رموز الجسيمات قائمة كما يطبعها الكتاب (u، d، e، W، Z، g)، والنويدات بأعداد سفلية/علوية يسارية كما ص 272، 275.
import math

BEAM = '#c0392b'; TUBE_A = '#e8826f'; TUBE_B = '#6f8fd6'; MAG = '#9aa3ad'; FIELD = '#1e8449'
Q_FILL = '#f7d9b8'; Q_EDGE = '#c46a10'; L_FILL = '#cfe8d3'; L_EDGE = '#1f7a4d'; B_FILL = '#d5dcf2'; B_EDGE = '#2a4fa0'
PHOTON = '#c0392b'

def wavy(x1, y1, x2, y2, color=PHOTON, amp=6, waves=3.5, w=2.2, head=True):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; nx, ny = -uy, ux
    L_ = d - (10 if head else 0); pts = []
    for k in range(81):
        s = k / 80 * L_; a = amp * math.sin(2 * math.pi * waves * k / 80)
        pts.append((x1 + s * ux + a * nx, y1 + s * uy + a * ny))
    b = '<polyline points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}"/>'
    if head:
        bx, by = x2 - 11 * ux, y2 - 11 * uy
        b += f'<polygon points="{x2:.1f},{y2:.1f} {bx + 5 * nx:.1f},{by + 5 * ny:.1f} {bx - 5 * nx:.1f},{by - 5 * ny:.1f}" fill="{color}"/>'
    return b

def nuc(x, y, sym, A, Z, size=17, color=INK):
    """نويدة كما يطبعها الكتاب: العدد العلوي والسفلي على يسار الرمز القائم."""
    s = int(size * 0.62)
    return (T(x - 2, y - size * 0.45, A, s, 'end', color) + T(x - 2, y + size * 0.3, Z, s, 'end', color) +
            T(x, y, sym, size, 'start', color))

def bar_sym(x, y, sym, size=17, color=INK, italic=False, sup=None):
    """رمز ضديد بخط أفقي فوقه (ν̄، ū، d̄)."""
    w = size * 0.55
    b = T(x, y, sym, size, 'middle', color, italic=italic)
    b += L(x - w / 2, y - size * 0.82, x + w / 2, y - size * 0.82, color, 1.4)
    if sup: b += T(x + w / 2 + 2, y - size * 0.4, sup, int(size * 0.65), 'start', color)
    return b

def tag(x, y, n, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, n, 14, weight='bold')

# ---------- O01: المسارع الخطي ----------
def linac():
    w, h = 640, 270; b = ''
    y = 160
    # مصدر الأيونات
    b += RECT(20, y - 22, 54, 44, '#8a3b62', '#f3c6dc') + T(47, y + 42, 'مصدر أيونات', 12)
    tubes = [(110, 70), (200, 90), (310, 112), (444, 136)]
    b += L(74, y, 600, y, BEAM, 2.4)
    for k, (x0, ln) in enumerate(tubes):
        fill = TUBE_A if k % 2 == 0 else TUBE_B
        b += f'<rect x="{x0}" y="{y - 17}" width="{ln}" height="34" rx="8" fill="{fill}" fill-opacity="0.55" stroke="{INK}" stroke-width="1.8"/>'
        b += T(x0 + ln / 2, y + 36, f'الأنبوب {k + 1}', 12, color=MUTED)
    b += L(74, y, 600, y, BEAM, 2.4)
    b += ARROW(80, y, 104, y, BEAM, 2.4, 9)
    # الهدف
    b += RECT(600, y - 26, 18, 52, INK, '#b9bec6') + T(609, y + 46, 'الهدف', 12)
    # مصدر الجهد المتناوب وقضيبا التوصيل
    sx, sy = 330, 38
    b += f'<circle cx="{sx}" cy="{sy}" r="15" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M {sx - 9} {sy} q 4.5 -9 9 0 t 9 0" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += T(sx + 22, sy + 5, 'جهد متناوب عالي التردد', 12, 'start')
    ya, yb = 70, 92
    b += L(sx - 15, sy, 130, sy, INK, 1.8) + L(130, sy, 130, ya, INK, 1.8) + L(130, ya, 520, ya, INK, 1.8)
    b += L(sx, sy + 15, sx, yb - 0, INK, 1.8) + L(225, yb, 560, yb, INK, 1.8)
    for k, (x0, ln) in enumerate(tubes):
        cx = x0 + ln / 2; yy = ya if k % 2 == 0 else yb
        b += L(cx, yy, cx, y - 17, INK, 1.8) + DOT(cx, yy, 3, INK)
    # علامات
    b += tag(145, y + 66, 1) + L(145, y + 55, 145, y + 18, MUTED, 1.2, '3,3')
    gx = (180 + 200) / 2
    b += tag(gx, y + 66, 2) + L(gx, y + 55, gx, y + 4, MUTED, 1.2, '3,3')
    return svg(w, h + 0, b)

# ---------- O01: السنكروترون ----------
def synchrotron():
    w, h = 520, 400; b = ''
    cx, cy, R = 240, 210, 130
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BEAM}" stroke-width="2.4"/>'
    # مناطق الثني المغناطيسي (أقواس رمادية سميكة) بينها مناطق تسارع قصيرة
    gaps = [45, 135, 225, 315]
    for g in gaps:
        a1, a2 = math.radians(g + 9), math.radians(g + 81)
        p1 = (cx + R * math.cos(a1), cy - R * math.sin(a1)); p2 = (cx + R * math.cos(a2), cy - R * math.sin(a2))
        b += f'<path d="M {p1[0]:.1f} {p1[1]:.1f} A {R} {R} 0 0 0 {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{MAG}" stroke-width="22" stroke-opacity="0.75"/>'
    for g in gaps:
        a = math.radians(g); px, py = cx + R * math.cos(a), cy - R * math.sin(a)
        b += f'<rect x="{px - 10}" y="{py - 10}" width="20" height="20" fill="#f4d06f" stroke="{INK}" stroke-width="1.6" transform="rotate({-g} {px:.1f} {py:.1f})"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BEAM}" stroke-width="2.4"/>'
    # المحقن: خط مماسي يدخل من الأعلى يمينًا
    a = math.radians(90); tx, ty = cx, cy - R
    b += L(tx + 200, ty - 60, tx + 8, ty - 2, BEAM, 2.4) + ARROW(tx + 200, ty - 60, tx + 120, ty - 36, BEAM, 2.4, 9)
    b += f'<rect x="{tx + 150}" y="{ty - 66}" width="50" height="22" rx="4" fill="#dfe3ea" stroke="{INK}" stroke-width="1.5" transform="rotate(16.7 {tx + 175} {ty - 55})"/>'
    # الخروج إلى الهدف (أسفل يمين)
    a = math.radians(-60); ex, ey = cx + R * math.cos(a), cy - R * math.sin(a)
    b += ARROW(ex, ey, ex + 120, ey + 55, BEAM, 2.4, 10) + T(ex + 128, ey + 74, 'إلى الهدف', 12, 'end')
    # علامات
    a = math.radians(180); mx, my = cx + R * math.cos(a), cy - R * math.sin(a)
    b += tag(mx - 48, my, 1) + L(mx - 37, my, mx - 12, my, MUTED, 1.2, '3,3')
    a = math.radians(135); gx, gy = cx + R * math.cos(a), cy - R * math.sin(a)
    b += tag(gx - 40, gy - 30, 2) + L(gx - 31, gy - 23, gx - 9, gy - 7, MUTED, 1.2, '3,3')
    b += tag(tx + 175, ty - 92, 3) + L(tx + 175, ty - 81, tx + 175, ty - 68, MUTED, 1.2, '3,3')
    b += T(cx, cy + 5, 'مسار الجسيمات', 13, color=BEAM)
    return svg(w, h, b)

# ---------- O03: اتجاه المجال في الحلقة ----------
def ring():
    w, h = 460, 380; b = ''
    cx, cy, R = 220, 200, 130
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BEAM}" stroke-width="2.4"/>'
    # أسهم اتجاه الدوران عكس عقارب الساعة على المسار
    for g in (30, 150, 270):
        a = math.radians(g); a2 = math.radians(g + 10)
        p1 = (cx + R * math.cos(a), cy - R * math.sin(a)); p2 = (cx + R * math.cos(a2), cy - R * math.sin(a2))
        b += ARROW(p1[0], p1[1], p2[0], p2[1], BEAM, 2.4, 11)
    # البروتون عند قمة المسار وسرعته
    px, py = cx, cy - R
    b += DOT(px, py, 10, '#8b1d12', '#e74c3c') + T(px, py + 5, '+', 15, color='#fff', weight='bold')
    b += ARROW(px - 12, py, px - 95, py, C_VEL, 3, 12) + T(px - 104, py - 10, 'v', 18, 'middle', C_VEL, 'bold', True)
    b += T(px + 18, py - 14, 'بروتون', 13, 'start')
    b += T(cx, cy - 8, 'منظر علوي للحلقة', 13, color=MUTED) + T(cx, cy + 16, 'B = ?', 16, color=FIELD)
    b += T(cx, h - 14, 'الجسيمات تدور عكس اتجاه حركة عقارب الساعة', 13)
    return svg(w, h, b)

# ---------- O04: طرائق الكشف الثلاث ----------
def detect():
    w, h = 560, 320; b = ''
    sx, sy = 90, 160
    b += f'<circle cx="{sx}" cy="{sy}" r="26" fill="#c9b3e6" stroke="#6b3fa0" stroke-width="1.8"/>' + T(sx, sy + 46, 'مصدر جسيمات', 13)
    # 1: فيلم
    b += L(sx + 24, sy - 10, 330, 70, INK, 1.8)
    b += f'<rect x="330" y="40" width="16" height="90" fill="#7e858f" stroke="{INK}" stroke-width="1.5" transform="rotate(-28 338 85)"/>'
    for k in range(18):
        x = 372 + (k * 37) % 70; yy = 50 + (k * 23) % 60
        b += f'<circle cx="{x}" cy="{yy}" r="{2 + k % 3}" fill="#b8bec7" fill-opacity="0.8"/>'
    b += tag(500, 85, 1)
    # 2: تأين
    b += L(sx + 26, sy, 352, sy, INK, 1.8)
    b += f'<circle cx="370" cy="{sy}" r="16" fill="#f4d06f" stroke="{ORANGE}" stroke-width="1.6"/>' + T(370, sy + 5, '+', 16, weight='bold')
    b += DOT(420, sy - 4, 5, '#1f3f8f', '#6f8fd6') + T(420, sy - 14, '−', 14) + ARROW(397, sy - 2, 412, sy - 4, '#1f3f8f', 1.6, 7)
    b += tag(500, sy, 2)
    # 3: انبعاث فوتون
    b += L(sx + 24, sy + 10, 352, 250, INK, 1.8)
    b += f'<circle cx="370" cy="256" r="16" fill="#e59ac7" stroke="#a33b7a" stroke-width="1.6"/>'
    b += wavy(390, 256, 470, 256, PHOTON, 6, 3)
    b += tag(500, 256, 3)
    return svg(w, h, b)

# ---------- O05: الفناء ----------
def annih():
    w, h = 460, 300; b = ''
    mx, my = 210, 150
    b += ARROW(60, 40, mx - 6, my - 4, INK, 2.4, 12) + ARROW(60, 260, mx - 6, my + 4, INK, 2.4, 12)
    b += nuc(66, 34, 'e', '0', '−1', 18) + nuc(66, 290, 'e', '0', '+1', 18)
    b += wavy(mx + 10, my - 10, 400, 50, PHOTON, 7, 4) + wavy(mx + 12, my + 8, 410, 240, PHOTON, 7, 4)
    b += DOT(mx, my, 4, INK)
    b += T(420, 150, 'X', 22, 'middle', PHOTON, 'bold', False)
    b += L(404, 64, 418, 132, MUTED, 1.2, '3,3') + L(412, 226, 420, 160, MUTED, 1.2, '3,3')
    return svg(w, h, b)

# ---------- O08: جدول النموذج المعياري ----------
def cell(x, y, sym, name, charge, fill, edge, bar=False, w=92, h=62):
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{edge}" stroke-width="1.6"/>'
    b += T(x + w / 2, y + 17, name, 12)
    sy = y + 42
    if sym.startswith('nu_'):
        b += T(x + w / 2 - 3, sy, 'ν', 20, italic=True) + T(x + w / 2 + 6, sy + 5, sym[3:], 12)
    else:
        b += T(x + w / 2, sy, sym, 20)
    b += T(x + w - 6, y + h - 6, charge, 11, 'end', MUTED)
    return b

def sm_table():
    w, h = 660, 330; b = ''
    x0, y0, cw, ch, g = 60, 40, 92, 62, 8
    quarks = [('u', 'العلوي', '+2/3'), ('c', 'الجاذب', '+2/3'), ('t', 'الفوقي', '+2/3'),
              ('d', 'السفلي', '−1/3'), ('s', 'الغريب', '−1/3'), ('b', 'التحتي', '−1/3')]
    leptons = [('e', 'إلكترون', '−1'), ('μ', 'ميون', '−1'), ('τ', 'تاو', '−1'),
               ('nu_e', 'نيوترينو إلكترون', '0'), ('nu_μ', 'نيوترينو ميون', '0'), ('nu_τ', 'نيوترينو تاو', '0')]
    for k, (s, n, c) in enumerate(quarks):
        b += cell(x0 + (k % 3) * (cw + g), y0 + (k // 3) * (ch + g), s, n, c, Q_FILL, Q_EDGE)
    for k, (s, n, c) in enumerate(leptons):
        b += cell(x0 + (k % 3) * (cw + g), y0 + 150 + (k // 3) * (ch + g), s, n, c, L_FILL, L_EDGE)
    bx = x0 + 3 * (cw + g) + 30
    carriers = [('g', 'الجلونات', '0'), ('γ', 'الفوتونات', '0'), ('Z', 'بوزونات ضعيفة', '0'), ('W', 'بوزونات ضعيفة', '±1')]
    for k, (s, n, c) in enumerate(carriers):
        yy = y0 + k * (ch + g) + (10 if k >= 2 else 0)
        b += cell(bx, yy, s, n, c, B_FILL, B_EDGE, w=100)
    b += tag(32, y0 + ch + 4, 1) + tag(32, y0 + 150 + ch + 4, 2) + tag(bx + 50, 22, 3)
    b += T(w / 2 + 10, h - 6, 'الرقم في الزاوية السفلية لكل خانة: الشحنة بوحدة e', 12, color=MUTED)
    return svg(w, h, b)

# ---------- O09: نموذج الكوارك لاضمحلال بيتا ----------
def qball(x, y, q, fill, edge, r=15):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="1.5"/>' + T(x, y + 5, q, 15)

def beta_w():
    w, h = 640, 250; b = ''
    U = ('#f6d36b', '#c49a12'); D = ('#7fca8e', '#2e8a49')
    def trio(cx, cy, qs):
        pos = [(cx - 13, cy + 9), (cx + 13, cy + 9), (cx, cy - 13)]
        return ''.join(qball(px, py, q, *(U if q == 'u' else D)) for (px, py), q in zip(pos, qs))
    b += trio(70, 125, ['u', 'd', 'd']) + T(70, 182, 'نيوترون', 13)
    b += f'<polygon points="118,118 146,118 146,110 162,125 146,140 146,132 118,132" fill="#b9bec6"/>'
    b += trio(210, 125, ['u', 'u', 'd']) + T(210, 182, 'بروتون', 13)
    b += T(262, 130, '+', 22)
    b += f'<circle cx="305" cy="125" r="17" fill="#d58ac0" stroke="#8e2d72" stroke-width="1.6"/>' + T(305, 131, 'X', 16, weight='bold')
    b += T(380, 131, 'ثم', 15)
    b += f'<circle cx="450" cy="125" r="17" fill="#d58ac0" stroke="#8e2d72" stroke-width="1.6"/>' + T(450, 131, 'X', 16, weight='bold')
    b += ARROW(470, 115, 590, 45, INK, 2.2, 11) + ARROW(470, 135, 590, 205, INK, 2.2, 11)
    b += T(604, 40, 'e^-', 18, 'start')
    b += bar_sym(608, 222, 'ν', 18, INK, italic=True)
    return svg(w, h, b)

if __name__ == '__main__':
    save('c9l3-o01-linac.svg', linac())
    save('c9l3-o01-synch.svg', synchrotron())
    save('c9l3-o03-ring.svg', ring())
    save('c9l3-o04-detect.svg', detect())
    save('c9l3-o05-annih.svg', annih())
    save('c9l3-o08-table.svg', sm_table())
    save('c9l3-o09-beta.svg', beta_w())
