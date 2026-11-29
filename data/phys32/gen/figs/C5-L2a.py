import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 5-2 (الجزء a: الأهداف O01–O07): خصائص الموجة الكهرومغناطيسية، حسابات λ = c/f، الانتشار والهوائي،
# طرق التوليد (دائرة الملف والمكثف، المحول والمضخم)، الكهرباء الإجهادية وبلورة الكوارتز.
# اصطلاح الكتاب (الشكلان 5-5 و7-5 ص145 و148): المجال الكهربائي بنفسجي، والمجال المغناطيسي أخضر، والسرعة سهم أحمر؛
# الرموز E وB وv في الشكل 7-5 مائلة (غير عريضة)، فتُرسم هنا كذلك؛ أما الشكل 5-5 فيطبع E وB قائمين عريضين. القوة سهم أزرق رمزه F مائل.
import math

C_E = '#6b3fa0'; C_B = '#1e8449'; QUARTZ = '#d9e6f2'; METAL = '#9aa5b4'

def C(name, w, h, body): save(name, svg(w, h, body))
def lab(x, y, s, color, size=18, anchor='middle'): return T(x, y, s, size, anchor, color, italic=True)
def poly(pts, color, w=2.2, fill='none', dash=''):
    d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{da}/>'
def note(x, y, s, size=14, anchor='middle', color=MUTED): return T(x, y, s, size, anchor, color)

# ───────────── O01: الموجة الكهرومغناطيسية (المجالان متعامدان وعموديان على اتجاه الانتشار)
def o01_wave():
    w, h = 600, 330; x0, x1, y0 = 70, 520, 175; b = ''
    zx, zy = -0.55, 0.40   # إسقاط المحور العمودي على الصفحة (منظور مائل)
    lam = (x1 - x0) / 1.5; A, Bm = 95, 105
    b += L(x0 - 30, y0, x1 + 50, y0, MUTED, 1.4, '6 4')
    b += L(x0 - Bm * zx * 0.9, y0 - Bm * zy * 0.9, x0 + Bm * zx * 0.9, y0 + Bm * zy * 0.9, MUTED, 1.2, '5 4')
    Ep, Bp = [], []
    for k in range(0, 151):
        x = x0 + (x1 - x0) * k / 150; s = math.sin(2 * math.pi * (x - x0) / lam)
        Ep.append((x, y0 - A * s)); Bp.append((x + Bm * s * zx, y0 + Bm * s * zy))
    b += poly(Bp, C_B, 2.2)
    for k in range(1, 18):
        x = x0 + (x1 - x0) * k / 18; s = math.sin(2 * math.pi * (x - x0) / lam)
        if abs(s) > 0.22: b += ARROW(x, y0, x + Bm * s * zx, y0 + Bm * s * zy, C_B, 1.6, 8)
    b += poly(Ep, C_E, 2.4)
    for k in range(1, 18):
        x = x0 + (x1 - x0) * k / 18; s = math.sin(2 * math.pi * (x - x0) / lam)
        if abs(s) > 0.22: b += ARROW(x, y0, x, y0 - A * s, C_E, 1.8, 8)
    b += L(x0, y0 - 130, x0, y0 + 40, INK, 1.4)
    b += ARROW(x1 + 5, y0, x1 + 75, y0, C_VEL, 3)
    b += lab(x1 + 62, y0 - 12, 'v', C_VEL)
    b += lab(x0 + lam / 4 + 14, y0 - A - 8, 'E', C_E) + lab(x0 + lam * 0.75 + 16, y0 + A + 22, 'E', C_E)
    xb = x0 + lam / 4; b += lab(xb + Bm * zx - 12, y0 + Bm * zy + 18, 'B', C_B)
    xb = x0 + lam * 0.75; b += lab(xb - Bm * zx + 14, y0 - Bm * zy - 4, 'B', C_B)
    b += note(x0 + 6, y0 - 138, 'هوائي الإرسال', 13, 'start', INK)
    C('c5l2-o01-wave.svg', w, h, b)

def o01_axes():
    w, h = 380, 300; ox, oy = 170, 165; b = ''
    zx, zy = -0.62, 0.48
    b += ARROW(ox - 120, oy, ox + 150, oy, INK, 1.6, 10) + T(ox + 158, oy + 6, 'x', 17, 'start', italic=True)
    b += ARROW(ox, oy + 105, ox, oy - 130, INK, 1.6, 10) + T(ox + 8, oy - 128, 'y', 17, 'start', italic=True)
    b += ARROW(ox - 140 * zx, oy - 140 * zy, ox + 150 * zx, oy + 150 * zy, INK, 1.6, 10) + T(ox + 150 * zx - 10, oy + 150 * zy + 4, 'z', 17, 'end', italic=True)
    b += ARROW(ox, oy, ox, oy - 95, C_E, 3.2) + lab(ox - 16, oy - 78, 'E', C_E)
    b += ARROW(ox, oy, ox + 100 * zx, oy + 100 * zy, C_B, 3.2) + lab(ox + 100 * zx + 6, oy + 100 * zy + 26, 'B', C_B)
    b += DOT(ox, oy, 3.5)
    C('c5l2-o01-axes.svg', w, h, b)

# ───────────── O02: منحنى المجال الكهربائي مع الموقع (حساب الطول الموجي ثم التردد)
def o02_graph():
    w, h = 560, 300; X0, X1, Y0 = 80, 520, 150; sx = (X1 - X0) / 6.0; A = 85; b = ''
    for k in range(0, 7):
        x = X0 + k * sx; b += L(x, Y0 - A - 10, x, Y0 + A + 10, GRID, 1)
        b += L(x, Y0 - 5, x, Y0 + 5, INK, 1.5) + T(x, Y0 + A + 32, str(k), 14)
    b += ARROW(X0, Y0, X1 + 25, Y0, INK, 1.6, 10) + ARROW(X0, Y0 + A + 15, X0, Y0 - A - 25, INK, 1.6, 10)
    pts = [(X0 + sx * 6 * k / 300, Y0 - A * math.sin(2 * math.pi * (6 * k / 300) / 3.0)) for k in range(301)]
    b += poly(pts, C_E, 2.6)
    b += T((X0 + X1) / 2, h - 12, 'الموقع (m)', 15)
    b += T(X0 + 10, Y0 - A - 16, 'المجال الكهربائي', 14, 'start', color=INK)
    C('c5l2-o02-graph.svg', w, h, b)

# ───────────── O03: المجال الكهربائي الحثي حلقات مغلقة حول مجال مغناطيسي متغير (الشكل 5-5a)
def o03_loops():
    w, h = 460, 330; b = ''
    ang = math.radians(-40); ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    cx, cy = 225, 170
    for k in range(-3, 4):
        ox, oy = cx + px * k * 16, cy + py * k * 16
        b += ARROW(ox - ux * 170, oy - uy * 170, ox + ux * 170, oy + uy * 170, C_B, 1.8, 9)
    for t in (-60, 0, 60):
        ex, ey = cx + ux * t, cy + uy * t
        rot = math.degrees(ang) + 90
        b += f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="78" ry="40" fill="none" stroke="{C_E}" stroke-width="2.2" transform="rotate({rot:.1f} {ex:.1f} {ey:.1f})"/>'
        # سهم على الحلقة
        a = math.radians(rot); qx, qy = ex + 78 * math.cos(a), ey + 78 * math.sin(a)
        tx, ty = math.cos(a + math.pi / 2), math.sin(a + math.pi / 2)
        b += ARROW(qx - 9 * tx, qy - 9 * ty, qx + 9 * tx, qy + 9 * ty, C_E, 2, 9)
    # الشكل 5-5 ص145 يطبع الرمزين E وB قائمين عريضين (بخلاف الشكل 7-5 ص148 المائل)
    b += T(cx + ux * 185 + 12, cy + uy * 185 + 4, 'B', 18, 'middle', C_B, 'bold')
    b += T(cx + ux * 60 - 70, cy + uy * 60 - 52, 'E', 18, 'middle', C_E, 'bold')
    C('c5l2-o03-loops.svg', w, h, b)

def ac_src(x, y, r=17):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>' + \
        f'<path d="M {x - 10} {y} q 5 -10 10 0 t 10 0" fill="none" stroke="{INK}" stroke-width="2"/>'

def o03_antenna():
    w, h = 500, 330; ax, top, bot, mid = 170, 70, 270, 170; b = ''
    b += L(ax, top, ax, mid - 8, INK, 4) + L(ax, mid + 8, ax, bot, INK, 4)
    b += L(ax, mid - 8, ax - 60, mid - 8, INK, 1.8) + L(ax, mid + 8, ax - 60, mid + 8, INK, 1.8)
    b += L(ax - 60, mid - 8, ax - 60, mid - 17, INK, 1.8) + L(ax - 60, mid + 8, ax - 60, mid + 17, INK, 1.8)
    b += ac_src(ax - 60, mid, 17)
    b += T(ax - 12, top + 10, '+', 18, 'end', RED, 'bold') + T(ax - 12, bot + 2, '−', 18, 'end', INK, 'bold')
    for d, bx in ((30, 70), (60, 135), (90, 205)):
        y1, y2 = mid - d, mid + d
        b += f'<path d="M {ax + 3} {y1} C {ax + bx * 1.33:.1f} {y1 - d * 0.9:.1f} {ax + bx * 1.33:.1f} {y2 + d * 0.9:.1f} {ax + 3} {y2}" fill="none" stroke="{C_E}" stroke-width="2"/>'
        b += ARROW(ax + bx, mid - 8, ax + bx, mid + 6, C_E, 2, 9)
    b += note(ax - 6, top - 14, 'الهوائي', 14, 'middle', INK)
    b += note(ax - 60, mid + 46, 'مصدر', 13, 'middle', INK) + note(ax - 60, mid + 63, 'متناوب', 13, 'middle', INK)
    b += note(395, 305, 'خطوط المجال الكهربائي', 13, 'middle', C_E)
    C('c5l2-o03-antenna.svg', w, h, b)

# ───────────── رموز الدوائر: ملف وأسلاك ومكثف
def coil_v(x, y1, y2, n=6, r=10, color=INK):
    """ملف رأسي (حلقات نصف دائرية للخارج نحو اليسار)."""
    p = (y2 - y1) / n; d = f'M {x} {y1}'
    for k in range(n): d += f' a {r} {p / 2} 0 0 0 0 {p}'
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2"/>'
def cap_v(x, y, w=34, gap=10):
    return L(x - w / 2, y - gap / 2, x + w / 2, y - gap / 2, INK, 3) + L(x - w / 2, y + gap / 2, x + w / 2, y + gap / 2, INK, 3)
def cap_h(x, y, h=34, gap=10):
    return L(x - gap / 2, y - h / 2, x - gap / 2, y + h / 2, INK, 3) + L(x + gap / 2, y - h / 2, x + gap / 2, y + h / 2, INK, 3)

def lc_loop(ox, oy, state, wbox=150, hbox=120):
    """دائرة ملف (يسار) ومكثف (يمين). state: 'top+','bot+','cw','ccw'."""
    b = ''; xl, xr, yt, yb = ox, ox + wbox, oy, oy + hbox; ym = (yt + yb) / 2
    b += L(xl, yt, xr, yt, INK, 2) + L(xl, yb, xr, yb, INK, 2)
    b += L(xl, yt, xl, ym - 30, INK, 2) + coil_v(xl, ym - 30, ym + 30, 6, 11) + L(xl, ym + 30, xl, yb, INK, 2)
    b += L(xr, yt, xr, ym - 6, INK, 2) + L(xr, ym + 6, xr, yb, INK, 2) + cap_v(xr, ym, 44, 12)
    if state in ('top+', 'bot+'):
        s1, s2 = ('+', '−') if state == 'top+' else ('−', '+')
        c1, c2 = (RED, C_FORCE) if state == 'top+' else (C_FORCE, RED)
        for dx in (-14, 0, 14):
            b += T(xr + dx, ym - 12, s1, 14, color=c1, weight='bold') + T(xr + dx, ym + 22, s2, 14, color=c2, weight='bold')
    else:
        # تيار في الأسلاك وخطوط مجال حول الملف
        if state == 'cw': b += ARROW(xl + 50, yt, xl + 100, yt, INK, 1.8, 9)
        else: b += ARROW(xl + 100, yt, xl + 50, yt, INK, 1.8, 9)
        b += T(xl + 75, yt - 10, 'I', 16)
        for r in (20, 32):
            b += f'<ellipse cx="{xl - 5}" cy="{ym}" rx="{r}" ry="{r + 18}" fill="none" stroke="{C_B}" stroke-width="1.5"/>'
    return b

# ───────────── O05: دورة اهتزازية لدائرة الملف والمكثف
def o05_cycle():
    w, h = 640, 400; b = ''
    pos = [(60, 40, 'top+', '(1)'), (380, 40, 'ccw', '(2)'), (380, 230, 'bot+', '(3)'), (60, 230, 'cw', '(4)')]
    for ox, oy, st, n in pos:
        b += lc_loop(ox + 40, oy + 20, st, 150, 120)
        b += T(ox + 230, oy + 85, n, 16, weight='bold')
    b += ARROW(300, 100, 350, 100, MUTED, 2) + ARROW(470, 175, 470, 222, MUTED, 2) + ARROW(350, 290, 300, 290, MUTED, 2) + ARROW(150, 222, 150, 175, MUTED, 2)
    b += note(w / 2, h - 8, 'المجال المغناطيسي حول الملف (أخضر)', 13)
    C('c5l2-o05-cycle.svg', w, h, b)

def o05_switch():
    w, h = 520, 280; b = ''
    yt, yb = 60, 220; ym = (yt + yb) / 2
    xb, xs, xc, xl = 70, 200, 330, 450
    # بطارية على اليسار
    b += L(xb, yt, xb, ym - 12, INK, 2) + L(xb - 18, ym - 6, xb + 18, ym - 6, INK, 3) + L(xb - 9, ym + 6, xb + 9, ym + 6, INK, 3) + L(xb, ym + 6, xb, yb, INK, 2)
    b += T(xb + 26, ym - 6, '+', 15, color=RED, weight='bold') + note(xb - 26, ym + 4, 'بطارية', 13, 'end', INK)
    # مفتاح ثنائي عند الأعلى: نقطة a متصلة بالبطارية، ونقطة b متصلة بالملف، والذراع متصلة بالمكثف
    b += L(xb, yt, xs - 30, yt, INK, 2) + DOT(xs - 30, yt, 4) + T(xs - 30, yt - 12, 'a', 15, italic=True)
    b += DOT(xs + 30, yt, 4) + T(xs + 30, yt - 12, 'b', 15, italic=True) + L(xs + 30, yt, xl, yt, INK, 2)
    b += DOT(xs, yt + 45, 4) + L(xs, yt + 45, xs - 28, yt + 4, INK, 2.4) + L(xs, yt + 45, xs, ym + 20, INK, 2)
    b += L(xs, ym + 20, xc, ym + 20, INK, 2) + L(xc, ym + 20, xc, ym + 34, INK, 2) + cap_v(xc, ym + 40, 44, 12) + L(xc, ym + 46, xc, yb, INK, 2)
    b += note(xc + 34, ym + 46, 'مكثف', 13, 'start', INK)
    b += L(xl, yt, xl, ym - 30, INK, 2) + coil_v(xl, ym - 30, ym + 30, 6, 11) + L(xl, ym + 30, xl, yb, INK, 2)
    b += note(xl + 12, ym + 4, 'ملف', 13, 'start', INK)
    b += L(xb, yb, xl, yb, INK, 2)
    C('c5l2-o05-switch.svg', w, h, b)

# ───────────── O04: المحول والمضخم يحافظان على اهتزازات دائرة الملف والمكثف (الشكل 10-5)
def o04_osc():
    w, h = 520, 300; b = ''
    yt, yb = 60, 140; ym = (yt + yb) / 2
    # دائرة المكثف والملف الابتدائي (يمين)
    xp, xc = 300, 420
    b += L(xp, yt, xc, yt, INK, 2) + L(xp, yb, xc, yb, INK, 2)
    b += L(xc, yt, xc, ym - 6, INK, 2) + L(xc, ym + 6, xc, yb, INK, 2) + cap_v(xc, ym, 40, 12)
    b += L(xp, yt, xp, ym - 30, INK, 2) + coil_v(xp, ym - 30, ym + 30, 6, 10) + L(xp, ym + 30, xp, yb, INK, 2)
    # الملف الثانوي (يسار) ملاصق
    xs = 262
    b += f'<g transform="translate({2 * xs} 0) scale(-1 1)">' + coil_v(xs, ym - 30, ym + 30, 6, 10) + '</g>'
    for r in (34, 46):
        b += f'<ellipse cx="{(xs + xp) / 2:.1f}" cy="{ym}" rx="{r - 10}" ry="{r}" fill="none" stroke="{C_B}" stroke-width="1.4"/>'
    # سلكا الملف الثانوي إلى مدخلي المضخم دون تقاطع
    b += L(xs, ym - 30, xs, yt - 20, INK, 2) + L(xs, yt - 20, 80, yt - 20, INK, 2) + L(80, yt - 20, 80, 250, INK, 2) + L(80, 250, 230, 250, INK, 2)
    b += L(xs, ym + 30, xs, 195, INK, 2) + L(xs, 195, 200, 195, INK, 2) + L(200, 195, 200, 230, INK, 2) + L(200, 230, 230, 230, INK, 2)
    # المضخم في الأسفل يعيد الإشارة إلى دائرة الملف والمكثف
    b += f'<polygon points="230,220 230,260 266,240" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += L(266, 240, 470, 240, INK, 2) + L(470, 240, 470, yb, INK, 2) + L(470, yb, xc, yb, INK, 2)
    b += note(248, 282, 'مضخم', 13, 'middle', INK) + note(xc + 26, ym + 4, 'مكثف', 13, 'start', INK)
    b += note(xp + 18, yt - 10, 'ملف ابتدائي', 13, 'middle', INK) + note(xs - 30, ym + 4, 'ملف ثانوي', 13, 'end', INK)
    C('c5l2-o04-osc.svg', w, h, b)

# ───────────── O06: الكهرباء الإجهادية (تشويه البلورة يولد فرق جهد)
def o06_crystal():
    w, h = 480, 300; b = ''
    cx, cy = 240, 150
    b += RECT(cx - 90, cy - 50, 180, 12, INK, METAL, 1.5) + RECT(cx - 90, cy + 38, 180, 12, INK, METAL, 1.5)
    b += f'<path d="M {cx - 80} {cy - 38} Q {cx} {cy - 22} {cx + 80} {cy - 38} L {cx + 80} {cy + 38} Q {cx} {cy + 22} {cx - 80} {cy + 38} Z" fill="{QUARTZ}" stroke="{INK}" stroke-width="1.6"/>'
    b += note(cx, cy + 5, 'بلورة كوارتز', 14, 'middle', INK)
    b += ARROW(cx, cy - 120, cx, cy - 56, C_FORCE, 3) + lab(cx + 16, cy - 96, 'F', C_FORCE)
    b += ARROW(cx, cy + 120, cx, cy + 56, C_FORCE, 3) + lab(cx + 16, cy + 104, 'F', C_FORCE)
    # فولتمتر
    vx, vy = 410, cy
    b += L(cx + 90, cy - 44, vx, cy - 44, INK, 2) + L(vx, cy - 44, vx, vy - 20, INK, 2)
    b += L(cx + 90, cy + 44, vx, cy + 44, INK, 2) + L(vx, cy + 44, vx, vy + 20, INK, 2)
    b += f'<circle cx="{vx}" cy="{vy}" r="20" fill="#fff" stroke="{INK}" stroke-width="2"/>' + T(vx, vy + 6, 'V', 17)
    b += note(vx, vy + 70, 'تتحرك الإبرة', 13, 'middle', INK)
    C('c5l2-o06-crystal.svg', w, h, b)

# ───────────── O07: مذبذب الكوارتز في الساعة (البلورة والمضخم والتغذية الراجعة)
def o07_loop():
    w, h = 540, 280; b = ''
    cx, cy = 140, 120
    b += RECT(cx - 40, cy - 46, 80, 8, INK, METAL, 1.5) + RECT(cx - 40, cy + 38, 80, 8, INK, METAL, 1.5)
    b += RECT(cx - 34, cy - 38, 68, 76, INK, QUARTZ, 1.6)
    b += note(cx - 54, cy + 5, 'بلورة كوارتز', 13, 'end', INK)
    b += L(cx, cy - 46, cx, 40, INK, 2) + L(cx, 40, 300, 40, INK, 2) + L(300, 40, 300, 100, INK, 2)
    b += f'<polygon points="282,100 318,100 300,136" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += L(300, 136, 300, 210, INK, 2) + L(300, 210, cx, 210, INK, 2) + L(cx, 210, cx, cy + 46, INK, 2)
    b += note(326, 124, 'مضخم', 13, 'start', INK)
    b += DOT(300, 180, 4) + L(300, 180, 440, 180, INK, 2)
    b += RECT(440, 155, 80, 50, INK, '#f4f6fa', 1.6) + note(480, 177, 'دائرة العدّ', 12, 'middle', INK) + note(480, 194, 'في الساعة', 12, 'middle', INK)
    C('c5l2-o07-loop.svg', w, h, b)

if __name__ == '__main__':
    o01_wave(); o01_axes(); o02_graph(); o03_loops(); o03_antenna(); o04_osc(); o05_cycle(); o05_switch(); o06_crystal(); o07_loop()
