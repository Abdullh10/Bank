import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 5-2 (الأهداف O08–O14): المستقبِل، الطبق اللاقط، أنبوب الأشعة السينية، العوازل، الهوائي والاستقطاب،
# الطيف الكهرومغناطيسي، شبكة باب فرن الميكروويف. ألوان الشكل 7-5 في الكتاب: E بنفسجي، B أخضر، v أحمر (رموز مائلة).
import math

C_E = '#6b3fa0'; C_B = '#1f7a4d'; WAVE = '#c0392b'; GLASS = '#e7f1f8'; METAL = '#8e99a6'


def num(x, y, n):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, str(n), 14, weight='bold')


def leader(x1, y1, x2, y2): return L(x1, y1, x2, y2, MUTED, 1.2)


def wavy(x1, y1, x2, y2, color=WAVE, amp=5, n=5, w=2.2, head=True):
    """سهم متموج (إشعاع) من (x1,y1) إلى (x2,y2)."""
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; px, py = -uy, ux
    pts = []
    m = 60
    for k in range(m + 1):
        t = k / m; s = amp * math.sin(2 * math.pi * n * t) if t < 0.85 else 0
        pts.append((x1 + dx * t * 0.92 + px * s, y1 + dy * t * 0.92 + py * s))
    b = f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{color}" stroke-width="{w}"/>'
    if head: b += ARROW(pts[-1][0], pts[-1][1], x2, y2, color, w, 10)
    return b


# ───────── O08 المستقبِل والطبق اللاقط
def o08():
    b = ''
    # هوائي رأسي
    b += L(80, 40, 80, 230, INK, 3) + L(80, 230, 80, 250, INK, 2.2)
    b += L(60, 250, 100, 250, INK, 2.2) + L(67, 257, 93, 257, INK, 2) + L(74, 264, 86, 264, INK, 2)  # أرضي
    b += num(40, 70, 1) + leader(52, 72, 78, 80)
    # دائرة ملف ومكثف على التوازي
    x1, x2, yt, yb = 150, 260, 110, 210
    b += L(80, 160, x1, 160, INK, 2.2)
    b += L(x1, yt, x1, yb, INK, 2.2) + L(x2, yt, x2, yb, INK, 2.2) + L(x1, yt, x2, yt, INK, 2.2) + L(x1, yb, x2, yb, INK, 2.2)
    # مكثف (عمود أيسر داخل الإطار)
    xc = 180
    b += L(x1, 150, xc - 6, 150, INK, 0)
    b += f'<rect x="{xc - 14}" y="{yt + 1}" width="28" height="{yb - yt - 2}" fill="#fff" stroke="none"/>'
    b += L(xc, yt, xc, 152, INK, 2.2) + L(xc - 14, 152, xc + 14, 152, INK, 3) + L(xc - 14, 162, xc + 14, 162, INK, 3) + L(xc, 162, xc, yb, INK, 2.2)
    # ملف
    xl = 230
    b += L(xl, yt, xl, 130, INK, 2.2) + L(xl, 190, xl, yb, INK, 2.2)
    path = f'M {xl} 130 ' + ' '.join(f'a 9 7.5 0 0 1 0 15' for _ in range(4))
    b += f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="2.2"/>'
    b += f'<rect x="{x1 - 14}" y="{yt - 14}" width="{x2 - x1 + 28}" height="{yb - yt + 28}" fill="none" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="6 4" rx="8"/>'
    b += num(205, 80, 2)
    # مضخم
    b += L(x2, 160, 300, 160, INK, 2.2)
    b += f'<polygon points="300,130 300,190 352,160" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
    b += num(326, 222, 3) + leader(326, 210, 326, 180)
    # مكبر صوت
    b += L(352, 160, 395, 160, INK, 2.2)
    b += f'<rect x="395" y="148" width="14" height="24" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
    b += f'<polygon points="409,148 432,130 432,190 409,172" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
    b += num(445, 100, 4) + leader(441, 111, 425, 132)
    # موجات قادمة
    for k in range(3):
        b += f'<path d="M {20 + 0} {150 + k * 0} " />'
    b += T(150, 280, 'إشارات المحطة تصل إلى الهوائي', 13, color=MUTED)
    b += wavy(20, 300 - 30, 70, 210, C_E, 4, 4, 1.8)
    save('c5l2-o08-receiver.svg', svg(480, 310, b))

    # الطبق اللاقط: مقطع قطع مكافئ رأسي يفتح نحو اليمين، وأشعة متوازية قادمة من اليمين
    b = ''
    f = 95  # البعد البؤري
    vx, vy = 110, 170
    pts = []
    for k in range(-40, 41):
        yy = k * 3.2; xx = yy * yy / (4 * f)
        pts.append((vx + xx, vy + yy))
    b += f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{METAL}" stroke-width="7" stroke-linecap="round"/>'
    fx = vx + f
    # قوائم اللاقط الثلاث
    for yy in (-118, 118):
        xx = yy * yy / (4 * f)
        b += L(vx + xx, vy + yy, fx + 4, vy, MUTED, 2)
    b += L(vx + 1, vy, fx, vy, MUTED, 2)
    b += f'<rect x="{fx - 6}" y="{vy - 13}" width="24" height="26" rx="4" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
    # كابل
    b += f'<path d="M {vx} {vy + 6} C {vx - 40} {vy + 40}, {vx - 50} {vy + 120}, {vx - 70} {vy + 150}" fill="none" stroke="{INK}" stroke-width="2.2"/>'
    # أشعة قادمة متوازية
    for yy in (-100, -60, -20, 30, 70, 105):
        xx = yy * yy / (4 * f)
        b += ARROW(470, vy + yy, max(vx + xx, fx + 40) + 8, vy + yy, WAVE, 1.8, 9)
    b += T(400, vy - 125, 'موجات قصيرة جدًّا قادمة', 13, color=MUTED)
    b += num(60, 60, 1) + leader(70, 68, 98, 80)
    b += num(fx + 12, vy - 50, 2) + leader(fx + 10, vy - 38, fx + 6, vy - 14)
    b += num(30, 300, 3) + leader(42, 300, vx - 62, vy + 140)
    save('c5l2-o08-dish.svg', svg(500, 340, b))


# ───────── O09 أنبوب الأشعة السينية
def o09():
    b = ''
    cx = 200
    b += f'<ellipse cx="{cx}" cy="190" rx="120" ry="105" fill="{GLASS}" stroke="#7fa7c4" stroke-width="2"/>'
    b += f'<rect x="{cx - 22}" y="30" width="44" height="80" rx="6" fill="{GLASS}" stroke="#7fa7c4" stroke-width="2"/>'
    b += f'<rect x="{cx - 22}" y="270" width="44" height="70" rx="6" fill="{GLASS}" stroke="#7fa7c4" stroke-width="2"/>'
    # المهبط
    b += f'<rect x="{cx - 9}" y="20" width="18" height="110" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<path d="M {cx - 26} 128 Q {cx} 150 {cx + 26} 128 L {cx + 26} 140 Q {cx} 162 {cx - 26} 140 Z" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>'
    b += T(cx + 22, 22, '−', 22, weight='bold')
    # الهدف (المصعد) مائل
    b += f'<rect x="{cx - 9}" y="245" width="18" height="105" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<polygon points="{cx - 32},226 {cx + 32},206 {cx + 32},226 {cx - 32},248" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>'
    b += T(cx - 24, 340, '+', 22, color='#c0392b', weight='bold')
    # حزمة الإلكترونات
    for dx in (-10, 0, 10):
        b += ARROW(cx + dx * 0.5, 160, cx + dx, 210 - dx * 0.3, C_FORCE, 1.8, 8)
    # أشعة خارجة نحو اليسار
    b += wavy(cx - 25, 222, cx - 165, 175, WAVE, 5, 6, 2) + wavy(cx - 25, 230, cx - 165, 235, WAVE, 5, 6, 2)
    # مصدر فرق جهد كبير
    b += L(cx + 9, 26, 360, 26, INK, 2) + L(360, 26, 360, 160, INK, 2) + L(360, 220, 360, 345, INK, 2) + L(360, 345, cx + 9, 345, INK, 2)
    b += f'<rect x="335" y="160" width="50" height="60" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += T(410, 186, 'فرق جهد', 12, 'start') + T(410, 202, 'كبير', 12, 'start')
    b += num(255, 70, 1) + leader(243, 74, cx + 10, 80)
    b += num(270, 175, 2) + leader(258, 178, cx + 8, 185)
    b += num(290, 255, 3) + leader(278, 252, cx + 30, 222)
    b += num(45, 140, 4) + leader(52, 151, 62, 175)
    save('c5l2-o09-tube.svg', svg(470, 370, b))


# ───────── O10 الضوء يعبر ثلاثة عوازل
def o10():
    b = ''
    x0, x1 = 60, 380
    b += f'<rect x="{x0}" y="30" width="{x1 - x0}" height="80" fill="#fbfdff" stroke="{GRID}"/>'
    b += f'<rect x="{x0}" y="110" width="{x1 - x0}" height="40" fill="#d6e6ef" stroke="#7fa7c4" stroke-width="1.5"/>'
    b += f'<rect x="{x0}" y="150" width="{x1 - x0}" height="100" fill="#cfe4fa" stroke="#7fa7c4" stroke-width="1.5"/>'
    b += ARROW(130, 22, 130, 105, '#d4a017', 3.5, 13) + ARROW(130, 112, 130, 147, '#d4a017', 3.5, 11) + ARROW(130, 152, 130, 245, '#d4a017', 3.5, 13)
    b += T(350, 75, 'الهواء', 15, 'end') + T(350, 136, 'الزجاج', 15, 'end') + T(350, 205, 'الماء', 15, 'end')
    b += T(230, 75, 'K = 1.00054', 15) + T(230, 136, 'K = 2.25', 15) + T(230, 205, 'K = 1.77', 15)
    b += T(130, 272, 'شعاع ضوئي', 13, color=MUTED)
    save('c5l2-o10-layers.svg', svg(440, 285, b))


# ───────── O11 موجة مستقطبة رأسيًّا وهوائي التلفاز
def o11():
    b = ''
    ox, oy = 70, 120
    ux, uy = 1.0, 0.30          # اتجاه الانتشار (منظور)
    zx, zy = -0.55, 0.42        # المحور الأفقي العمودي على الانتشار (منظور)
    lam = 300; A = 85; Bm = 62
    b += L(ox - 30, oy - 30 * uy, ox + 1.15 * lam * ux, oy + 1.15 * lam * uy, MUTED, 1.3, '6 4')
    ptsE, ptsB = [], []
    for k in range(0, 121):
        s = k / 120 * lam; ph = math.sin(2 * math.pi * s / lam)
        bx, by = ox + s * ux, oy + s * uy
        ptsE.append((bx, by - A * ph)); ptsB.append((bx + zx * Bm * ph, by + zy * Bm * ph))
        if k % 6 == 3 and abs(ph) > 0.2:
            b += ARROW(bx, by, bx, by - A * ph, C_E, 1.5, 6)
            b += ARROW(bx, by, bx + zx * Bm * ph, by + zy * Bm * ph, C_B, 1.3, 6)
    b += f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in ptsE)}" fill="none" stroke="{C_E}" stroke-width="2.4"/>'
    b += f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in ptsB)}" fill="none" stroke="{C_B}" stroke-width="2.4"/>'
    ex, ey = ox + 1.15 * lam * ux, oy + 1.15 * lam * uy
    b += ARROW(ex, ey, ex + 55 * ux, ey + 55 * uy, C_VEL, 2.6, 11) + T(ex + 50 * ux, ey + 55 * uy + 22, 'v', 18, 'middle', C_VEL, italic=True)
    b += T(ox + 75 * ux - 4, oy - A - 4 + 75 * uy, 'E', 18, 'middle', C_E, italic=True)
    b += T(ox + 75 * ux + zx * Bm - 14, oy + 75 * uy + zy * Bm + 12, 'B', 18, 'middle', C_B, italic=True)
    b += f'<rect x="20" y="300" width="460" height="14" fill="#e8dcc6"/>' + L(20, 300, 480, 300, '#8a7350', 2) + T(250, 334, 'سطح الأرض (أفقي)', 13, color=MUTED)
    save('c5l2-o11-wave.svg', svg(500, 345, b))

    # هوائي تلفاز على سطح منزل: قضبان فلزية أفقية على صاري رأسي
    b = ''
    b += f'<polygon points="60,250 200,170 340,250" fill="#f3e3d3" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="80" y="250" width="240" height="60" fill="#faf3ea" stroke="{INK}" stroke-width="2"/>'
    b += L(200, 170, 200, 40, METAL, 5)
    b += L(110, 70, 330, 70, METAL, 4)  # ذراع حامل أفقي (منظر جانبي)
    for k, x in enumerate([125, 165, 205, 245, 285, 320]):
        h = 60 - k * 6
        b += f'<line x1="{x - h * 0.55:.1f}" y1="{70 + h * 0.3:.1f}" x2="{x + h * 0.55:.1f}" y2="{70 - h * 0.3:.1f}" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>'
    b += T(200, 335, 'قضبان الهوائي كلها أفقية (موازية لسطح الأرض)', 13, color=MUTED)
    save('c5l2-o11-tvant.svg', svg(400, 350, b))


# ───────── O12 مخطط الطيف بمناطق مرقمة
def o12():
    b = ''
    names = ['موجات راديو', '1', 'تحت الحمراء', '2', '3', 'الأشعة السينية', 'أشعة جاما']
    x0, w, y = 20, 82, 70
    for k, n in enumerate(names):
        x = x0 + k * w
        fill = '#fff7e0' if n in '123' else '#eef2f8'
        b += f'<rect x="{x}" y="{y}" width="{w}" height="56" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
        if n in '123': b += num(x + w / 2, y + 28, int(n))
        elif ' ' in n:
            a, c = n.split(' ', 1); b += T(x + w / 2, y + 24, a, 13) + T(x + w / 2, y + 42, c, 13)
        else: b += T(x + w / 2, y + 33, n, 13)
    xe = x0 + 7 * w
    b += ARROW(x0, 160, xe, 160, INK, 2.2) + T((x0 + xe) / 2, 185, 'يزداد التردد', 14)
    # موجة يتناقص طولها
    pts = []
    for k in range(0, 561):
        x = x0 + k * (xe - x0) / 560; t = (x - x0) / (xe - x0)
        ph = 2 * math.pi * (1.2 * t + 9 * t ** 3)
        pts.append((x, 38 + 14 * math.sin(ph)))
    b += f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{MUTED}" stroke-width="1.6"/>'
    save('c5l2-o12-spectrum.svg', svg(xe + 20, 200, b))


# ───────── O14 شبكة باب فرن الميكروويف
def o14():
    b = ''
    x0, y0, n, s = 60, 40, 9, 22
    b += f'<rect x="{x0 - 20}" y="{y0 - 20}" width="{n * s + 40}" height="{n * s + 40}" rx="10" fill="#2b2f36"/>'
    b += f'<rect x="{x0}" y="{y0}" width="{n * s}" height="{n * s}" fill="#d9e6f2"/>'
    for k in range(n + 1):
        b += L(x0 + k * s, y0, x0 + k * s, y0 + n * s, '#4a4f57', 4) + L(x0, y0 + k * s, x0 + n * s, y0 + k * s, '#4a4f57', 4)
    # تكبير ثقب واحد
    hx, hy = x0 + 4 * s, y0 + 4 * s
    b += f'<rect x="{hx}" y="{hy}" width="{s}" height="{s}" fill="none" stroke="{WAVE}" stroke-width="2"/>'
    b += leader(hx + s, hy, 330, 80)
    b += f'<rect x="330" y="50" width="70" height="70" fill="#d9e6f2" stroke="#4a4f57" stroke-width="6"/>'
    b += ARROW(345, 140, 333, 140, INK, 1.5, 7) + ARROW(385, 140, 397, 140, INK, 1.5, 7) + L(333, 140, 397, 140, INK, 1.2)
    b += T(365, 162, '2 mm', 14)
    b += T(365, 200, 'عرض الثقب الواحد', 13, color=MUTED)
    b += T(150, 290, 'شبكة فلزية في باب فرن ميكروويف', 13, color=MUTED) + T(328, 245, 'f', 15, 'start', italic=True) + T(338, 245, ' = 2.4 GHz', 14, 'start')
    b += T(365, 228, 'تردد موجات الفرن', 12, color=MUTED)
    save('c5l2-o14-door.svg', svg(440, 305, b))


if __name__ == '__main__':
    o08(); o09(); o10(); o11(); o12(); o14()
