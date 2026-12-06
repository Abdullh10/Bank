# رسم الأشكال (PNG) لأسئلة «نسمو»: تسميات لاتينية/أرقام فقط (PIL لا يشكّل العربية)، والوصف العربي في alt.
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def curve_png(path, series, xr, yr, xstep, ystep, xlabel, ylabel, title='', W=1400, H=950):
    """series: [(label, [(x, y), ...], color)] — منحنى مع نقاط وشبكة."""
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    f, fs, fb = ImageFont.truetype(F, 30), ImageFont.truetype(F, 26), ImageFont.truetype(FB, 32)
    L, R, T, B = 170, W - 60, 90 if title else 50, H - 130
    X = lambda x: L + (x - xr[0]) / (xr[1] - xr[0]) * (R - L)
    Y = lambda y: B - (y - yr[0]) / (yr[1] - yr[0]) * (B - T)
    v = xr[0]
    while v <= xr[1] + 1e-9:
        d.line([(X(v), T), (X(v), B)], fill='#e3e3e3', width=2); d.text((X(v), B + 14), f'{v:g}', font=fs, fill='black', anchor='mt'); v += xstep
    v = yr[0]
    while v <= yr[1] + 1e-9:
        d.line([(L, Y(v)), (R, Y(v))], fill='#e3e3e3', width=2); d.text((L - 14, Y(v)), f'{v:g}', font=fs, fill='black', anchor='rm'); v += ystep
    d.rectangle([L, T, R, B], outline='black', width=3)
    for item in series:
        label, pts, col = item[:3]; ann = len(item) > 3 and item[3]
        # منحنى سلس بالاستيفاء الخطي بين نقاط كثيفة (Catmull-Rom)
        P = pts; dense = []
        for i in range(len(P) - 1):
            p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
            for k in range(20):
                t = k / 20
                dense.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
        dense.append(P[-1])
        d.line([(X(x), Y(y)) for x, y in dense], fill=col, width=5, joint='curve')
        for x, y in P:
            d.ellipse([X(x) - 8, Y(y) - 8, X(x) + 8, Y(y) + 8], fill=col)
            if ann and x < xr[1]:
                bb = d.textbbox((X(x) + 16, Y(y) + 10), f'{y:g}', font=fs, anchor='lt')
                d.rectangle([bb[0] - 4, bb[1] - 3, bb[2] + 4, bb[3] + 3], fill='white', outline=col, width=2)
                d.text((X(x) + 16, Y(y) + 10), f'{y:g}', font=fs, fill=col, anchor='lt')
        lx, ly = P[-1]; d.text((X(lx) - 12, Y(ly) - 14), label, font=fb, fill=col, anchor='rb')
    d.text(((L + R) / 2, H - 50), xlabel, font=f, fill='black', anchor='mm')
    lab = Image.new('RGBA', (B - T, 50), (255, 255, 255, 0)); ImageDraw.Draw(lab).text(((B - T) / 2, 25), ylabel, font=f, fill='black', anchor='mm')
    lab = lab.rotate(90, expand=True); im.paste(lab, (40, T), lab)
    if title: d.text(((L + R) / 2, 40), title, font=fb, fill='black', anchor='mm')
    im.save(path, optimize=True)
