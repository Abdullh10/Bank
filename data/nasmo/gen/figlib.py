# رسم الأشكال (PNG) لأسئلة «نسمو»: تسميات لاتينية/أرقام فقط (PIL لا يشكّل العربية)، والوصف العربي في alt.
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def curve_png(path, series, xr, yr, xstep, ystep, xlabel, ylabel, title='', W=1400, H=950, smooth=True):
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
        if not smooth: dense = list(P)  # خطوط مستقيمة بين النقاط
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


def flow_png(path, boxes, arrows, W=1600, H=520, title=''):
    """مخطط خطوات أفقي: boxes قائمة أسطر نصية لكل صندوق، arrows تسميات الأسهم بينها (len(boxes) - 1)."""
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    f, fb, fs = ImageFont.truetype(F, 28), ImageFont.truetype(FB, 30), ImageFont.truetype(F, 24)
    n = len(boxes); gap = 150; bw = (W - 80 - gap*(n - 1))/n; top = 150 if title else 110; bh = H - top - 70
    if title: d.text((W/2, 40), title, font=fb, fill='black', anchor='mt')
    for i, lines in enumerate(boxes):
        x0 = 40 + i*(bw + gap)
        d.rounded_rectangle([x0, top, x0 + bw, top + bh], radius=22, outline='#1f6fb2', width=4, fill='#f3f8fd')
        y = top + bh/2 - (len(lines) - 1)*22
        for k, t in enumerate(lines):
            d.text((x0 + bw/2, y + k*44), t, font=fb if k == 0 else f, fill='black', anchor='mm')
        if i < n - 1:
            ax0, ax1, ay = x0 + bw + 10, x0 + bw + gap - 10, top + bh/2
            d.line([(ax0, ay), (ax1 - 18, ay)], fill='#c0392b', width=5)
            d.polygon([(ax1, ay), (ax1 - 24, ay - 13), (ax1 - 24, ay + 13)], fill='#c0392b')
            for k, t in enumerate(arrows[i].split('\n')):
                d.text(((ax0 + ax1)/2, ay - 30 - (len(arrows[i].split('\n')) - 1 - k)*30), t, font=fs, fill='#c0392b', anchor='mb')
    im.save(path)


def levels_png(path, levels, arrows, yr, W=1400, H=1000, ylabel='E (kJ/mol)'):
    """مخطط مستويات الطاقة: levels = [(عمود، طاقة، تسمية)]، arrows = [(من، إلى، تسمية)] بأرقام الفهارس."""
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    f, fb = ImageFont.truetype(F, 28), ImageFont.truetype(FB, 28)
    L, R, T, B = 150, W - 40, 50, H - 50
    ncol = max(c for c, _, _ in levels) + 1; cw = (R - L)/ncol
    Y = lambda e: B - (e - yr[0])/(yr[1] - yr[0])*(B - T)
    d.line([(L - 30, B), (L - 30, T)], fill='black', width=3); d.polygon([(L - 30, T - 10), (L - 40, T + 12), (L - 20, T + 12)], fill='black')
    lab = Image.new('RGBA', (300, 50), (255, 255, 255, 0)); ImageDraw.Draw(lab).text((150, 25), ylabel, font=f, fill='black', anchor='mm')
    lab = lab.rotate(90, expand=True); im.paste(lab, (40, int((T + B)/2 - 150)), lab)
    pos = []
    for c, e, t in levels:
        x0, x1 = L + c*cw + 25, L + (c + 1)*cw - 25; y = Y(e)
        d.line([(x0, y), (x1, y)], fill='#1f3b70', width=6)
        d.text(((x0 + x1)/2, y - 10), t, font=fb, fill='#1f3b70', anchor='mb')
        pos.append(((x0 + x1)/2, y, x0, x1))
    for i, j, t in arrows:
        xa = (pos[i][3] + pos[j][2])/2 if pos[i][0] != pos[j][0] else pos[i][0] + 60
        ya, yb = pos[i][1], pos[j][1]
        d.line([(pos[i][3], ya), (xa, ya)], fill='#999999', width=2)
        d.line([(xa, yb), (pos[j][2], yb)], fill='#999999', width=2)
        d.line([(xa, ya), (xa, yb + (14 if yb < ya else -14))], fill='#c0392b', width=5)
        s = -1 if yb < ya else 1
        d.polygon([(xa, yb), (xa - 12, yb - 24*s), (xa + 12, yb - 24*s)], fill='#c0392b')
        d.text((xa + 14, (ya + yb)/2), t, font=f, fill='#c0392b', anchor='lm')
    im.save(path, optimize=True)
