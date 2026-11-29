import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..')); from figures import *
# رسوم الدرس 6-1 (الأهداف O08–O14): جهاز اختبار النظرية الكهروضوئية (الشكل 3-6)، تجربة كومبتون وشدة الأشعة المشتتة (الشكل 6-6)،
# تصادم الفوتون بالإلكترون (الشكل 7-6)، موجتان لمقارنة طاقة الفوتون، ومنحنيات الطاقة الحركية العظمى مقابل التردد (الشكل 5-6).
# الضوء الساقط خطوط متموجة حمراء، والإلكترونات دوائر صغيرة بإشارة −، كما في الكتاب. رموز الفصل 6 مائلة (h، f، λ).
import math

WAVE = '#c0392b'; METAL = '#9aa3ad'; GLASS = '#eef4f9'; E_BLUE = '#2f6fc4'
H_EV = 6.63e-34 / 1.60e-19 * 1e14   # ميل KE (eV) مقابل f (×10^14 Hz) = 0.4144


def wavy(x1, y1, x2, y2, color=WAVE, amp=5, n=5, w=2.4, head=True):
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; px, py = -uy, ux
    pts = []
    for k in range(81):
        t = k / 80; s = amp * math.sin(2 * math.pi * n * t) if t < 0.9 else 0
        pts.append((x1 + dx * t * 0.95 + px * s, y1 + dy * t * 0.95 + py * s))
    b = f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="none" stroke="{color}" stroke-width="{w}"/>'
    if head: b += ARROW(pts[-1][0], pts[-1][1], x2, y2, color, w, 10)
    return b


def num(x, y, n):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(x, y + 5, str(n), 14, weight='bold')


def leader(x1, y1, x2, y2): return L(x1, y1, x2, y2, MUTED, 1.2)


def electron(x, y, r=7):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.3"/>' + L(x - 3.5, y, x + 3.5, y, INK, 1.5)


def zigzag(x1, x2, y, n=8, a=8):
    pts = [(x1, y)]; step = (x2 - x1) / n
    for k in range(n): pts.append((x1 + step * (k + 0.5), y + (a if k % 2 else -a)))
    pts.append((x2, y))
    return f'<polyline points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in pts)}" fill="none" stroke="{INK}" stroke-width="2.2"/>'


def battery(x, y):
    # خلية: الخط الطويل (+) يمين والقصير (−) يسار كالشكل 3-6؛ فيتصل المهبط بالقطب الموجب ويكون المصعد (عبر المنزلق) سالبًا بالنسبة إليه
    return (f'<rect x="{x - 12}" y="{y - 16}" width="24" height="32" fill="#fff" stroke="none"/>' + L(x + 5, y - 15, x + 5, y + 15, INK, 2.4)
            + L(x - 5, y - 8, x - 5, y + 8, INK, 4) + T(x + 16, y - 18, '+', 14, color=MUTED) + T(x - 16, y - 18, '−', 14, color=MUTED))


# ───────── O08 جهاز اختبار النظرية الكهروضوئية (كالشكل 3-6) بأجزاء مرقمة
def o08():
    W, H = 540, 400; b = ''
    cx, cy, r = 270, 150, 58
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GLASS}" stroke="{INK}" stroke-width="2"/>'
    # المهبط: لوح منحنٍ على اليمين
    b += f'<path d="M {cx + 28} {cy - 38} Q {cx + 46} {cy} {cx + 28} {cy + 38}" fill="none" stroke="{METAL}" stroke-width="9" stroke-linecap="round"/>'
    # المصعد: سلك رفيع على اليسار
    b += L(cx - 34, cy - 14, cx - 34, cy + 14, INK, 3)
    # الأسلاك
    b += L(cx + 46, cy, 470, cy, INK, 2.2) + L(cx - 34, cy, 80, cy, INK, 2.2)
    b += L(80, cy, 80, 245, INK, 2.2) + L(80, 245, 300, 245, INK, 2.2) + ARROW(300, 245, 300, 274, INK, 2.2, 10)
    b += zigzag(190, 410, 286) + L(140, 286, 190, 286, INK, 2.2) + L(410, 286, 470, 286, INK, 2.2) + L(470, cy, 470, 360, INK, 2.2)
    b += L(140, 286, 140, 360, INK, 2.2) + L(140, 360, 470, 360, INK, 2.2) + battery(300, 360)
    # الأميتر
    b += f'<circle cx="80" cy="200" r="17" fill="#fff" stroke="{INK}" stroke-width="2.2"/>' + T(80, 206, 'A', 16)
    # مصدر الضوء
    b += f'<path d="M 112 30 L 150 30 L 160 50 L 102 50 Z" fill="#e8e8e8" stroke="{INK}" stroke-width="1.6" transform="rotate(35 131 40)"/>'
    b += T(180, 22, 'مصدر ضوء أو أشعة فوق بنفسجية', 13, 'start')
    b += wavy(150, 62, cx + 26, cy - 14, WAVE, 5, 6) + wavy(140, 74, cx + 30, cy + 14, WAVE, 5, 6)
    # إلكترونات متجهة نحو المصعد
    for ex, ey in ((cx - 2, cy - 18), (cx + 8, cy + 6), (cx - 14, cy + 22)):
        b += electron(ex, ey)
    b += ARROW(cx - 8, cy - 18, cx - 26, cy - 14, INK, 1.4, 7)
    # الترقيم
    b += num(395, 95, 1) + leader(385, 102, cx + 40, cy - 22)
    b += num(170, 105, 2) + leader(180, 112, cx - 34, cy - 10)
    b += num(30, 200, 3) + leader(42, 200, 63, 200)
    b += num(225, 330, 4) + leader(234, 321, 252, 296)
    b += T(cx, cy + r + 22, 'خلية كهروضوئية', 13, color=MUTED)
    save('c6l1-o08-apparatus.svg', svg(W, H, b))


# ───────── O09 تجربة كومبتون، وشدة الأشعة المشتتة، والتصادم
def o09():
    W, H = 560, 380; b = ''
    tx, ty = 160, 200
    # مصدر أشعة X أسفل
    b += f'<rect x="{tx - 30}" y="330" width="60" height="26" rx="5" fill="#f6e7b8" stroke="{INK}" stroke-width="1.6"/>' + T(tx, 374, 'مصدر أشعة X', 13)
    b += f'<rect x="{tx - 52}" y="272" width="36" height="9" fill="{METAL}"/>' + f'<rect x="{tx + 16}" y="272" width="36" height="9" fill="{METAL}"/>'
    b += wavy(tx, 328, tx, ty + 24, WAVE, 5, 6)
    # الهدف
    b += f'<rect x="{tx - 22}" y="{ty - 22}" width="44" height="44" rx="8" fill="#8f949a" stroke="{INK}" stroke-width="1.4"/>'
    b += T(tx - 40, ty - 34, 'هدف من الجرافيت', 13, 'end')
    # غير مشتتة: تستمر لأعلى
    b += wavy(tx, ty - 24, tx, 30, WAVE, 5, 6) + T(tx + 18, 60, 'λ', 17, 'start', italic=True) + T(tx + 18, 30, 'أشعة X غير مشتتة', 13, 'start')
    # مشتتة بزاوية 90° نحو المطياف
    b += wavy(tx + 24, ty, 430, ty, WAVE, 5, 7)
    b += f'<rect x="318" y="120" width="10" height="66" fill="{METAL}"/>' + f'<rect x="318" y="214" width="10" height="66" fill="{METAL}"/>'
    b += f'<rect x="440" y="176" width="100" height="48" fill="#7cc3ea" stroke="{INK}" stroke-width="1.4"/>' + T(490, 244, 'مطياف أشعة X', 13)
    b += T(250, ty - 16, 'λ′', 17, italic=True) + T(250, ty + 40, 'أشعة X مشتتة', 13)
    b += f'<path d="M {tx} {ty - 50} A 50 50 0 0 1 {tx + 50} {ty}" fill="none" stroke="{INK}" stroke-width="1.4"/>' + T(tx + 46, ty - 46, 'θ = 90°', 14, 'start')
    save('c6l1-o09-setup.svg', svg(W, H, b))

    # الشدة مقابل الطول الموجي عند θ = 90°: قمتان λ و λ′
    W, H = 460, 300; b = ''
    x0, y0, x1, yt = 70, 250, 430, 30
    b += ARROW(x0, y0, x1, y0, INK, 2) + ARROW(x0, y0, x0, yt, INK, 2)
    g = lambda x, m, s, a: a * math.exp(-((x - m) / s) ** 2)
    f = lambda x: g(x, 180, 32, 120) + g(x, 300, 38, 170)
    pts = [(x, y0 - f(x)) for x in range(95, 410, 3)]
    b += f'<polyline points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in pts)}" fill="none" stroke="{WAVE}" stroke-width="3"/>'
    b += L(180, y0, 180, y0 - f(180), MUTED, 1.4) + L(300, y0, 300, y0 - f(300) - 12, MUTED, 1.4, '5 4')
    b += T(180, y0 + 20, 'λ', 17, italic=True) + T(300, y0 + 20, 'λ′', 17, italic=True)
    b += T(250, y0 + 42, 'الطول الموجي', 14) + T(36, 140, 'الشدة', 14, rotate=-90)
    b += T(400, 50, 'θ = 90°', 15, 'end') + T(400, 72, 'أشعة X مشتتة', 13, 'end')
    save('c6l1-o09-peaks.svg', svg(W, H, b))

    collision('c6l1-o09-collision.svg', ('hf', 'h/λ'), ('hf′', 'h/λ′'))


def eq(xr, y, ar, wa, m, size=14):
    """سطر «كلمة عربية = رمز» يُرسم قطعتين (العربي يمينًا والرمز المائل يساره) لتفادي إعادة الترتيب ثنائي الاتجاه."""
    return T(xr, y, ar + ' =', size, 'end') + T(xr - wa - 6, y, m, size + 2, 'end', italic=True)


def lam_line(xr, y, sym, val):
    return T(xr, y, '= ' + val, 14, 'end') + T(xr - 7 * len(val) - 20, y, sym, 16, 'end', italic=True)


def collision(name, inc, sca, lam=None, lam2=None):
    """قبل التصادم وبعده (كالشكل 7-6). inc/sca = (طاقة، زخم) رموز للفوتون الساقط والمشتت؛ lam/lam2 قيم الطول الموجي اختيارية."""
    W, H = 640, 330; b = ''
    b += T(150, 26, 'قبل التصادم', 15, weight='bold') + T(480, 26, 'بعد التصادم', 15, weight='bold') + L(300, 40, 300, 310, GRID, 2, '6 5')
    # قبل
    b += wavy(30, 140, 205, 140, WAVE, 6, 5) + f'<circle cx="235" cy="140" r="12" fill="{E_BLUE}" stroke="{INK}" stroke-width="1.2"/>'
    b += T(100, 110, 'فوتون ساقط', 13) + T(235, 115, 'إلكترون ساكن', 13)
    b += eq(150, 182, 'الطاقة', 48, inc[0]) + eq(150, 208, 'الزخم', 42, inc[1])
    if lam: b += lam_line(170, 236, 'λ', lam)
    # بعد
    ex, ey = 350, 160
    b += f'<circle cx="{ex}" cy="{ey}" r="12" fill="none" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 3"/>' + L(ex + 14, ey, 630, ey, MUTED, 1.2, '6 5')
    b += L(ex + 10, ey - 8, 470, 82, '#d4a017', 2.2, '6 5') + f'<circle cx="480" cy="76" r="12" fill="{E_BLUE}" stroke="{INK}" stroke-width="1.2"/>' + T(500, 81, 'إلكترون مرتد', 13, 'start')
    b += wavy(ex + 10, ey + 8, 470, 290, WAVE, 6, 5) + T(400, 312, 'فوتون مشتت', 13)
    b += eq(630, 218, 'الطاقة', 48, sca[0]) + eq(630, 244, 'الزخم', 42, sca[1])
    if lam2: b += lam_line(630, 272, 'λ′', lam2)
    save(name, svg(W, H, b))


# ───────── O10 موجتان لمقارنة طاقة الفوتون
def o10():
    W, H = 560, 300; b = ''
    x0, x1 = 60, 530; X = lambda nm: x0 + nm / 1600 * (x1 - x0)
    for nm in range(0, 1601, 200):
        b += L(X(nm), 30, X(nm), 240, GRID, 1) + L(X(nm), 240, X(nm), 246, INK, 1.4) + T(X(nm), 262, str(nm), 12, color=MUTED)
    b += ARROW(x0, 240, x1 + 16, 240, INK, 1.8) + T((x0 + x1) / 2, 288, 'الموقع (nm)', 14)
    for yc, lam, lab in ((85, 800, 'A'), (185, 400, 'B')):
        pts = [(X(nm), yc - 32 * math.sin(2 * math.pi * nm / lam)) for nm in range(0, 1601, 8)]
        b += L(x0, yc, x1, yc, MUTED, 1, '4 4')
        b += f'<polyline points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in pts)}" fill="none" stroke="{WAVE}" stroke-width="2.6"/>'
        b += T(30, yc + 6, lab, 18, weight='bold')
    save('c6l1-o10-waves.svg', svg(W, H, b))


# ───────── O13 منحنيات الطاقة الحركية العظمى مقابل التردد (كالشكل 5-6)
XL = ''; YL = 'الطاقة الحركية العظمى (eV)'


def xlab(w=560, h=380):
    c = (78 + w - 26) / 2
    return T(c + 6, h - 12, 'التردد', 14, 'start') + T(c, h - 12, '(×10¹⁴ Hz)', 14, 'end')


def ke(f, f0): return H_EV * (f - f0)


def o13():
    f0 = 4.0; pts = [5.5, 7.0, 8.5, 10.0]
    graph('c6l1-o13-graph.svg', [{'pts': [(f0, 0), (f0 + 3 / H_EV, 3)], 'color': WAVE, 'w': 2.6}], (3, 12), (0, 3), XL, YL, 1, 0.5,
          w=560, h=380, extra=xlab(), marks=[(f, ke(f, f0), '') for f in pts])
    # فلزان A وB: خطان متوازيان
    fa, fb = 4.4, 6.0; fa_end = fa + 3 / H_EV
    graph('c6l1-o13-twometals.svg', [{'pts': [(fa, 0), (fa_end, 3)], 'color': BLUE, 'w': 2.6, 'label': 'A', 'at': (fa_end - 0.6, 3 - 0.6 * H_EV), 'dx': -26, 'dy': 0},
                                      {'pts': [(fb, 0), (12, ke(12, fb))], 'color': WAVE, 'w': 2.6, 'label': 'B', 'at': (11.2, ke(11.2, fb)), 'dx': 10, 'dy': 16}],
          (3, 12), (0, 3), XL, YL, 1, 0.5, w=560, h=380, extra=xlab())
    f0 = 7.0; pts = [8.0, 9.5, 11.0]
    graph('c6l1-o13-metalx.svg', [{'pts': [(f0, 0), (12, ke(12, f0))], 'color': WAVE, 'w': 2.6}], (3, 12), (0, 3), XL, YL, 1, 0.5,
          w=560, h=380, extra=xlab(), marks=[(f, ke(f, f0), '') for f in pts])


# ───────── O14 تصادم كومبتون بأطوال موجية معلومة
def o14():
    collision('c6l1-o14-compton.svg', ('hf', 'h/λ'), ('hf′', 'h/λ′'), '0.0700 nm', '0.0724 nm')


if __name__ == '__main__':
    o08(); o09(); o10(); o13(); o14()
    for f in (5.5, 7.0, 8.5, 10.0): print('G1', f, round(ke(f, 4.0), 3))
    print('G1 end', 4.0 + 3 / H_EV)
    for f in (8.0, 9.5, 11.0): print('G3', f, round(ke(f, 7.0), 3))
    print('A end', 4.4 + 3 / H_EV, 'B at 12', ke(12, 6.0))
