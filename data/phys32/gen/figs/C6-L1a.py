import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 6-1 (الجزء a: الأهداف O01–O07): طيف الانبعاث لجسم متوهج (الشكل 1-6 ص166)، مستويات طاقة الذرة المهتزة (E = nhf)،
# الخلية الكهروضوئية (الشكل 2-6 ص168) وجهاز قياس جهد الإيقاف (الشكل 3-6 ص170)، طاقات الفوتونات مقارنة بـ hf0،
# فاتح باب المرآب، ولوحا المهبط والمصعد (أشكال المثالين 1 و2).
# اصطلاح الكتاب في الفصل 6: الرموز مائلة (E، h، f، n، KE، λ)، أما V0 وq وW والوحدات فقائمة؛ الإشعاع الساقط خطوط حمراء متموجة،
# والإلكترونات دوائر صغيرة بإشارة −.
import math

W = 2.2
FILLC = '#e4e2f3'
LIGHT = '#d0312d'      # الإشعاع الساقط (أحمر متموج كالكتاب)
ELEC = '#1f5fa8'
METAL = '#b9c0ca'

def C(name, w, h, body): save(name, svg(w, h, body))

# ───────────── رموز الدوائر (منسوخة من C1-L1a.py، الشكل ص19)
def _sym(kind):
    b = ''
    if kind == 'R':
        pts = [(-26, 0), (-21, 0)] + [(-17.5 + 7 * k, -8 if k % 2 == 0 else 8) for k in range(6)] + [(21, 0), (26, 0)]
        b += '<polyline points="' + ' '.join(f'{x},{y}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>'
    elif kind == 'B':  # بطارية: الخط الأطول (الموجب) أولًا
        b += L(-26, 0, -9, 0, INK, W) + L(9, 0, 26, 0, INK, W)
        for x, ln, w in ((-9, 15, 2.2), (-3, 8, 4), (3, 15, 2.2), (9, 8, 4)):
            b += L(x, -ln, x, ln, INK, w)
    elif kind in ('A', 'V'):
        b += L(-26, 0, -14, 0, INK, W) + L(14, 0, 26, 0, INK, W) + f'<circle cx="0" cy="0" r="14" fill="{FILLC}" stroke="{INK}" stroke-width="1.8"/>'
    return b

def comp(kind, cx, cy, vertical=False, flip=False):
    tr = f'translate({cx:.1f} {cy:.1f})' + (' rotate(90)' if vertical else '') + (' scale(-1 1)' if flip else '')
    g = f'<g transform="{tr}">{_sym(kind)}</g>'
    if kind in ('A', 'V'): g += T(cx, cy + 5.5, kind, 15, color=INK)
    return g

def wire(*pts): return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>'

def wavy(x1, y1, x2, y2, color=LIGHT, amp=7, waves=4.5, w=2.4, arrow=True):
    """شعاع متموج من (x1,y1) إلى (x2,y2)."""
    dx, dy = x2 - x1, y2 - y1; Ln = math.hypot(dx, dy); ux, uy = dx / Ln, dy / Ln; px, py = -uy, ux
    pts = []
    for k in range(121):
        t = k / 120; s = amp * math.sin(2 * math.pi * waves * t) * (1 if t < 0.93 else (1 - t) / 0.07)
        pts.append((x1 + dx * t + px * s, y1 + dy * t + py * s))
    b = '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'
    if arrow:
        a = math.atan2(dy, dx); hd = 11
        b += f'<polygon points="{x2:.1f},{y2:.1f} {x2 - hd * math.cos(a - 0.4):.1f},{y2 - hd * math.sin(a - 0.4):.1f} {x2 - hd * math.cos(a + 0.4):.1f},{y2 - hd * math.sin(a + 0.4):.1f}" fill="{color}"/>'
    return b

def electron(x, y, r=7):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{ELEC}" stroke-width="1.6"/>' + L(x - 3.5, y, x + 3.5, y, ELEC, 1.8)

def lamp(x, y, rot=35):
    """مصدر ضوء (عاكس مخروطي ومصباح) متجه نحو الأسفل يمينًا."""
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<path d="M -16 -12 L 16 -12 L 26 14 L -26 14 Z" fill="#cfd5de" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="-6" y="-24" width="12" height="12" fill="#9aa5b4" stroke="{INK}" stroke-width="1.5"/>'
            f'<ellipse cx="0" cy="14" rx="26" ry="5" fill="#fff6c8" stroke="{INK}" stroke-width="1.5"/></g>')

def photocell(cx, cy, r=62, electrons=True, labels=True):
    """الخلية الكهروضوئية: أنبوب زجاجي دائري، المهبط سطح منحنٍ كبير (يمين)، والمصعد سلك رفيع (يسار)."""
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4f8fc" stroke="{INK}" stroke-width="2"/>'
    # المهبط: قوس سميك داخل الأنبوب جهة اليمين
    a0, a1 = math.radians(-55), math.radians(55); rr = r - 14
    p1 = (cx + rr * math.cos(a0), cy + rr * math.sin(a0)); p2 = (cx + rr * math.cos(a1), cy + rr * math.sin(a1))
    q1 = (cx + (rr - 9) * math.cos(a1), cy + (rr - 9) * math.sin(a1)); q2 = (cx + (rr - 9) * math.cos(a0), cy + (rr - 9) * math.sin(a0))
    b += (f'<path d="M {p1[0]:.1f} {p1[1]:.1f} A {rr} {rr} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} L {q1[0]:.1f} {q1[1]:.1f} '
          f'A {rr - 9} {rr - 9} 0 0 0 {q2[0]:.1f} {q2[1]:.1f} Z" fill="{METAL}" stroke="{INK}" stroke-width="1.6"/>')
    b += L(cx + rr, cy, cx + r, cy, INK, W)
    # المصعد: سلك رفيع رأسي قصير
    ax = cx - r + 16
    b += L(ax, cy - 14, ax, cy + 14, INK, 2.4) + L(cx - r, cy, ax, cy, INK, W)
    if electrons:
        for (ex, ey) in ((cx + 18, cy - 14), (cx - 6, cy + 16), (cx - 22, cy - 4)):
            b += electron(ex, ey, 6.5)
            b += ARROW(ex - 9, ey, ex - 24, ey, ELEC, 1.6, 7)
    return b

# ───────────── O01: طيف الانبعاث لجسم متوهج (الشكل 1-6)
KB = 1.380649e-23; HP = 6.62607015e-34
def planck(x, T):  # x بوحدة 10^14 Hz
    nu = x * 1e14; z = HP * nu / (KB * T)
    return 0 if z > 700 or x <= 0 else nu ** 3 / math.expm1(z)
_peak8000 = max(planck(k / 100, 8000) for k in range(1, 1201))
def intensity(x, T): return 9.1 * planck(x, T) / _peak8000

def spectrum(name, curves, band=True, w=600, h=410):
    """curves = [(T, label, color, (lx, ly))] ؛ المحور الأفقي 0–12 (×10^14 Hz) والرأسي 0–10 (W/m²)."""
    L0, R0, T0, B0 = 82, w - 30, 46, h - 64
    X = lambda x: L0 + x / 12 * (R0 - L0); Y = lambda y: B0 - y / 10 * (B0 - T0)
    b = ''
    if band:  # منطقة الضوء المرئي (4.5–7.5) ×10^14 Hz كالشكل 1-6 بتدرج ألوان الطيف
        b += ('<defs><linearGradient id="vis" x1="0" x2="1" y1="0" y2="0">'
              '<stop offset="0" stop-color="#e53935"/><stop offset="0.2" stop-color="#fb8c00"/><stop offset="0.38" stop-color="#fdd835"/>'
              '<stop offset="0.58" stop-color="#43a047"/><stop offset="0.8" stop-color="#1e88e5"/><stop offset="1" stop-color="#6a1b9a"/></linearGradient></defs>')
        b += f'<rect x="{X(4.5):.1f}" y="{T0}" width="{X(7.5) - X(4.5):.1f}" height="{B0 - T0}" fill="#eef0f4"/>'
        b += f'<rect x="{X(4.5):.1f}" y="{Y(2.5):.1f}" width="{X(7.5) - X(4.5):.1f}" height="{B0 - Y(2.5):.1f}" fill="url(#vis)" opacity="0.55"/>'
    for k in range(13): b += L(X(k), T0, X(k), B0, GRID, 1)
    for k in range(11): b += L(L0, Y(k), R0, Y(k), GRID, 1)
    if band:
        b += L(X(4.5), T0 - 14, X(4.5), B0, MUTED, 1.4, '6 4') + L(X(7.5), T0 - 14, X(7.5), B0, MUTED, 1.4, '6 4')
        b += T((X(0) + X(4.5)) / 2, T0 - 18, 'تحت حمراء', 14, color=INK) + T((X(4.5) + X(7.5)) / 2, T0 - 18, 'مرئي', 14, color=INK)
        b += T((X(7.5) + X(12)) / 2, T0 - 18, 'فوق بنفسجية', 14, color=INK)
    b += L(L0, B0, R0, B0, INK, 2) + L(L0, B0, L0, T0, INK, 2)
    for k in range(13): b += L(X(k), B0, X(k), B0 + 5, INK, 1.5) + T(X(k), B0 + 20, str(k), 13, color=MUTED)
    for k in range(11): b += L(L0 - 5, Y(k), L0, Y(k), INK, 1.5) + T(L0 - 9, Y(k) + 4.5, str(k), 13, 'end', MUTED)
    b += T((L0 + R0) / 2 - 30, h - 16, 'التردد', 15, 'end') + T((L0 + R0) / 2 - 26, h - 16, '(×10^{14} Hz)', 15, 'start')
    b += T(24, (T0 + B0) / 2 + 30, 'الشدة', 15, rotate=-90) + T(24, (T0 + B0) / 2 - 16, '(W/m^2)', 15, rotate=-90)
    for Tk, lab, col, (lx, ly) in curves:
        pts = [(X(k / 50), Y(intensity(k / 50, Tk))) for k in range(0, 601)]
        b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="3"/>'
        b += T(X(lx), Y(ly), lab, 15, 'middle', col, 'bold')
    C(name, w, h, b)

def o01():
    spectrum('c6l1-o01-spectrum.svg', [(4000, '4000 K', BLUE, (2.4, 1.6)), (5800, '5800 K', BLUE, (3.5, 4.0)), (8000, '8000 K', BLUE, (8.9, 6.2))])
    spectrum('c6l1-o01-abc.svg', [(8000, 'A', RED, (5.4, 9.5)), (4000, 'B', BLUE, (2.4, 1.6)), (5800, 'C', GREEN, (3.5, 4.0))], band=False)

# ───────────── O02: طاقات الذرة المهتزة المسموحة E = nhf
def o02_levels():
    w, h = 460, 360; x1, x2 = 150, 330; y0, dy = 320, 70; b = ''
    for n in range(5):
        y = y0 - n * dy
        b += L(x1, y, x2, y, INK, 2.6)
        b += T(x1 - 14, y + 5, f'n = {n}', 16, 'end', italic=True)
        b += T(x2 + 14, y + 5, 'E = 0' if n == 0 else ('E = hf' if n == 1 else f'E = {n}hf'), 16, 'start', italic=True)
    ya, yb = y0 - 4 * dy, y0 - 1 * dy
    b += ARROW(205, ya + 3, 205, yb - 3, C_VEL, 3, 12)
    b += wavy(215, ya + 30, 300, ya + 26, LIGHT, 5, 3, 2.2)
    b += T(258, ya + 58, 'طاقة منبعثة', 14, 'middle', LIGHT)
    C('c6l1-o02-levels.svg', w, h, b)

# ───────────── O03: الخلية الكهروضوئية (الشكل 2-6)
def cell_circuit(name, numbered=False):
    w, h = 560, 400; cx, cy, r = 300, 165, 62; b = ''
    b += lamp(118, 52, -35 + 0)
    b += photocell(cx, cy, r)
    b += wavy(140, 72, cx + 36, cy - 30, LIGHT, 6, 5) + wavy(128, 92, cx + 34, cy + 2, LIGHT, 6, 5)
    xl, xr, yb = 140, 470, 340
    b += wire((cx - r, cy), (xl, cy), (xl, yb), (205, yb)) + comp('A', 231, yb) + wire((257, yb), (325, yb))
    b += comp('B', 351, yb) + wire((377, yb), (xr, yb), (xr, cy), (cx + r, cy))
    b += T(338, yb - 22, '+', 16, color=RED, weight='bold') + T(366, yb - 22, '−', 16, weight='bold')
    if numbered:
        b += num(cx - r + 16, cy + 42, 1) + L(cx - r + 16, cy + 31, cx - r + 16, cy + 16, MUTED, 1.2)
        b += num(cx + r + 36, cy - 50, 2) + L(cx + r + 28, cy - 42, cx + r - 18, cy - 28, MUTED, 1.2)
        b += num(231, yb + 36, 3) + num(351, yb + 36, 4)
        b += T(118, 18, 'مصدر ضوء', 13, color=MUTED)
    else:
        b += T(118, 18, 'مصدر ضوء أو أشعة فوق بنفسجية', 13, color=INK)
        b += T(cx - r - 14, cy + 52, 'مصعد', 14, 'end') + L(cx - r - 12, cy + 44, cx - r + 14, cy + 16, MUTED, 1.2)
        b += T(cx + r + 30, cy - 58, 'مهبط', 14, 'start') + L(cx + r + 28, cy - 54, cx + r - 18, cy - 28, MUTED, 1.2)
        b += T(cx, cy + r + 22, 'خلية كهروضوئية', 14) + T(cx + 10, cy + r + 42, 'إلكترونات', 13, 'start', ELEC)
        b += T(231, yb + 36, 'أميتر', 14)
    C(name, w, h, b)

def num(x, y, n): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#fff" stroke="{MUTED}" stroke-width="1.3"/>' + T(x, y + 5, str(n), 14, color=INK, weight='bold')

# ───────────── O05: طاقات فوتونات ألوان مختلفة مقارنة بـ hf0 لفلز
def o05_bars():
    w, h = 540, 360; L0, R0, T0, B0 = 80, 510, 30, 290
    Y = lambda e: B0 - e / 5 * (B0 - T0); b = ''
    for k in range(6): b += L(L0, Y(k), R0, Y(k), GRID, 1) + T(L0 - 10, Y(k) + 5, str(k), 13, 'end', MUTED)
    b += L(L0, B0, R0, B0, INK, 2) + L(L0, B0, L0, T0, INK, 2)
    bars = [('أحمر', 1.8, '#d84315'), ('أخضر', 2.3, '#2e7d32'), ('أزرق', 2.8, '#1565c0'), ('فوق بنفسجي', 3.9, '#6a1b9a')]
    for k, (lab, e, col) in enumerate(bars):
        x = L0 + 30 + k * 105
        b += RECT(x, Y(e), 62, B0 - Y(e), col, col, 1.5) + T(x + 31, B0 - 16, f'{e} eV', 14, color='#fff', weight='bold')
        b += T(x + 31, B0 + 22, lab, 14)
    b += L(L0, Y(2.5), R0, Y(2.5), INK, 2.2, '8 5') + T(L0 + 8, Y(2.5) - 9, 'hf_0', 16, 'start', INK, italic=True) + T(L0 + 34, Y(2.5) - 9, '= 2.5 eV', 15, 'start', INK)
    b += T(24, (T0 + B0) / 2, 'طاقة الفوتون (eV)', 15, rotate=-90)
    b += T((L0 + R0) / 2, h - 12, 'لون الإشعاع الساقط', 14)
    C('c6l1-o05-bars.svg', w, h, b)

# ───────────── O06: فاتح باب المرآب (حزمة أشعة تحت حمراء وخلية كهروضوئية)
def o06_door():
    w, h = 560, 345; b = ''
    b += L(30, 285, 530, 285, INK, 2.5)
    b += RECT(110, 30, 340, 110, INK, '#eef2f8', 2) + T(280, 92, 'باب المرآب (يُغلق نزولًا)', 15)
    for k in range(1, 4): b += L(110, 30 + k * 27.5, 450, 30 + k * 27.5, '#c3cad6', 1.2)
    b += ARROW(280, 146, 280, 176, MUTED, 2, 9)
    b += RECT(70, 150, 24, 135, INK, '#d5dbe4', 1.8) + RECT(466, 150, 24, 135, INK, '#d5dbe4', 1.8)
    b += RECT(92, 222, 28, 22, INK, '#ffd9cc', 1.6) + RECT(440, 222, 28, 22, INK, '#cfe3ff', 1.6)
    b += L(122, 233, 438, 233, '#8e1b1b', 2.4, '9 6')
    b += T(100, 306, 'مرسل أشعة', 13) + T(100, 326, 'تحت حمراء', 13)
    b += T(460, 306, 'خلية', 13) + T(460, 326, 'كهروضوئية', 13)
    b += T(280, 222, 'حزمة أشعة تحت حمراء', 13, color='#8e1b1b')
    C('c6l1-o06-door.svg', w, h, b)

# ───────────── O07: جهاز قياس جهد الإيقاف (الشكل 3-6) مع فولتمتر عبر الخلية
def o07_apparatus():
    w, h = 600, 470; cx, cy, r = 300, 120, 58; b = ''
    b += lamp(130, 30, -35)
    b += photocell(cx, cy, r)
    b += wavy(150, 50, cx + 34, cy - 28, LIGHT, 6, 5) + wavy(140, 68, cx + 32, cy + 2, LIGHT, 6, 5)
    xl, xr = 120, 500
    # فرع الأميتر والمصعد
    b += wire((cx - r, cy), (xl, cy), (xl, 160)) + comp('A', xl, 186, vertical=True) + wire((xl, 212), (xl, 300), (300, 300), (300, 336))
    b += f'<polygon points="300,346 295,334 305,334" fill="{INK}"/>'
    # الفولتمتر بين طرفي الخلية
    b += wire((xl, 255), (274, 255)) + comp('V', 300, 255) + wire((326, 255), (xr, 255))
    b += DOT(xl, 255, 4) + DOT(xr, 255, 4)
    # المهبط إلى الطرف الأيمن لمجزئ الجهد
    b += wire((cx + r, cy), (xr, cy), (xr, 360), (349.4, 360))
    b += f'<g transform="translate(300 360) scale(1.9 1)">{_sym("R")}</g>'.replace('stroke-width="2.2"', 'stroke-width="1.4"')
    b += wire((250.6, 360), (200, 360))
    b += wire((200, 360), (200, 430), (325, 430)) + comp('B', 351, 430, flip=True) + wire((377, 430), (xr, 430), (xr, 360))
    b += DOT(xr, 360, 4)
    b += T(366, 412, '+', 16, color=RED, weight='bold') + T(336, 412, '−', 16, weight='bold')
    b += T(xl - 24, 191, 'أميتر', 14, 'end') + T(xl + 26, 192, '0', 15, 'start', weight='bold')
    b += T(332, 246, '2.6 V', 15, 'start', INK, 'bold') + T(300, 284, 'فولتمتر', 14)
    b += T(262, 380, 'مجزّئ جهد', 13, 'end')
    b += T(cx - r - 12, cy + 50, 'مصعد', 14, 'end') + L(cx - r - 10, cy + 42, cx - r + 14, cy + 14, MUTED, 1.2) + T(cx + r + 34, cy - 50, 'مهبط', 14, 'start') + L(cx + r + 32, cy - 46, cx + r - 18, cy - 26, MUTED, 1.2)
    C('c6l1-o07-apparatus.svg', w, h, b)

def o07_plates():
    w, h = 440, 330; b = ''
    b += RECT(90, 40, 26, 240, INK, METAL, 1.8) + RECT(320, 40, 26, 240, INK, METAL, 1.8)
    b += T(103, 28, 'مهبط', 14) + T(333, 28, 'مصعد', 14)
    b += wavy(150, 260, 118, 168, LIGHT, 6, 3.2) + T(152, 290, 'λ', 17, 'start', INK, italic=True) + T(166, 290, '= 200 nm', 16, 'start', INK)
    for (ex, ey) in ((150, 150), (215, 150), (275, 150)):
        b += electron(ex, ey, 6.5) + ARROW(ex + 9, ey, ex + 40, ey, LIGHT, 2.2, 8)
    C('c6l1-o07-plates.svg', w, h, b)

if __name__ == '__main__':
    o01(); o02_levels(); cell_circuit('c6l1-o03-cell.svg'); cell_circuit('c6l1-o03-cell-num.svg', True)
    o05_bars(); o06_door(); o07_apparatus(); o07_plates()
