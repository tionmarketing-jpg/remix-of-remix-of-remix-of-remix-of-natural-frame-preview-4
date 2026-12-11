"""GGS Beauty weekend-promo price slides, 2160x2880, one per category tab: normal price struck through, 50% price beside it.
Data and the discount rule live in harga_promo.py. Frame = GGS Beauty identity (round logo, wordmark, scalloped rose footer);
logo and "Book Now!" lettering are lifted from a finished GGS Beauty poster (BASE)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harga_promo import SLIDES, harga_promo

BASE = '/tmp/cur/ggs-beauty-libur-kepang-bawah.png'
FONTS, G = '/tmp/ggsrepo/public/fonts/', '/tmp/gen/'
W, H, CX = 2160, 2880, 1080
K = W / 1050
WINE, ROSE, SOFT, PAPER, BLUSH = (84, 16, 46), (194, 24, 91), (166, 110, 132), (253, 240, 243), (255, 214, 226)

def F(pat, s):
    fs = sorted(glob.glob(FONTS + pat + '*.woff2'), key=os.path.getsize)
    return ImageFont.truetype(fs[-1], s)
rf = lambda s: ImageFont.truetype(G + 'righteous.ttf', s)

def shadow(img, mask, pos, blur, strength, color=(90, 20, 50)):
    sh = Image.new('L', img.size, 0); sh.paste(mask, pos)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * strength)
    img.paste(Image.new('RGB', img.size, color), (0, 0), sh)

base = Image.open(BASE).convert('RGB')

def frame():
    ys = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    bg = np.array(PAPER, np.float32) * (1 - ys) + np.array((250, 214, 226), np.float32) * ys
    img = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8))
    # scalloped rose footer
    t = np.abs(np.arange(W, dtype=np.float32) - CX) / CX
    stops = np.array([(255, 232, 239), (247, 170, 198), (214, 72, 128)], np.float32)
    row = np.stack([np.interp(t, [0, .55, 1], stops[:, c]) for c in range(3)], 1)
    grad = Image.fromarray(np.repeat(row[None], H, 0).astype(np.uint8))
    S = 2; Y0, R = round(1253.5 * K) + 20, 54
    pm = Image.new('L', (W * S, H * S), 0); pd = ImageDraw.Draw(pm)
    pd.rectangle((0, Y0 * S, W * S, H * S), fill=255)
    for x in range(-R, W + 2 * R, 2 * R):
        pd.ellipse(((x - R) * S, (Y0 - R) * S, (x + R) * S, (Y0 + R) * S), fill=255)
    pm = pm.resize((W, H), Image.LANCZOS)
    shadow(img, pm, (0, -10), 30, .3)
    img.paste(grad, (0, 0), pm)
    d = ImageDraw.Draw(img)
    def pill(x0, x1, text, tw):
        y0, y1 = round(1296 * K), round(1357 * K)
        d.rounded_rectangle((round(x0 * K), y0, round(x1 * K), y1), radius=(y1 - y0) // 2, fill=WINE)
        s = 40
        while d.textlength(text, font=rf(s + 1)) <= tw * K: s += 1
        d.text(((x0 + x1) / 2 * K, (y0 + y1) / 2), text, font=rf(s), fill=BLUSH, anchor='mm')
    pill(150, 430, '@ggsbeauty.hair.co', 222); pill(651, 911, '0823-4277-7723', 207)
    box = (975, 2633, 1243, 2823); img.paste(base.crop(box), box[:2])
    # header: round logo left, wordmark right
    lc, lr = (311, 318), 150
    lm = Image.new('L', (W * 2, H * 2), 0)
    ImageDraw.Draw(lm).ellipse(((lc[0] - lr) * 2, (lc[1] - lr) * 2, (lc[0] + lr) * 2, (lc[1] + lr) * 2), fill=255)
    lm = lm.resize((W, H), Image.LANCZOS)
    shadow(img, lm, (0, 14), 22, .3); img.paste(base, (0, 0), lm)
    d = ImageDraw.Draw(img); wcx = round((826 + 974) / 2 * K); bs = 60
    while d.textlength('Beauty', font=F('yellowtail-400-normal', bs + 2)) <= (974 - 826) * K: bs += 2
    wl = Image.new('L', (W, H), 0); ImageDraw.Draw(wl).text((wcx, 292), 'Beauty', font=F('yellowtail-400-normal', bs), fill=255, anchor='mm')
    shadow(img, wl, (5, 9), 12, .25); img.paste(Image.new('RGB', (W, H), ROSE), (0, 0), wl)
    ImageDraw.Draw(img).text((wcx, 378), 'S A L O N   &   S P A', font=F('dm-sans-700-normal', 22), fill=WINE, anchor='mm')
    return img

FRAME = frame()
TABS = [t for t, _ in SLIDES]

def slide(i):
    img = FRAME.copy(); d = ImageDraw.Draw(img)
    tab, sections = SLIDES[i]
    # title block between logo and wordmark
    d.text((CX, 236), 'Harga Promo', font=F('playfair-display-500-italic', 124), fill=WINE, anchor='mm')
    kf = F('dm-sans-700-normal', 40); kt = 'S A B T U   &   M I N G G U   ·   1 2 – 1 3   D E S   2 0 2 6'
    d.text((CX, 356), kt, font=kf, fill=ROSE, anchor='mm')
    bf = F('dm-sans-700-normal', 42); bt = 'A L L   T R E A T M E N T   D I S K O N   5 0 %'; bw = d.textlength(bt, font=bf)
    d.rounded_rectangle((CX - bw / 2 - 56, 420, CX + bw / 2 + 56, 508), radius=44, fill=WINE)
    d.text((CX, 464), bt, font=bf, fill=BLUSH, anchor='mm')
    # tabs
    tf = F('dm-sans-700-normal', 46); pad, gap = 36, 16
    ws = [d.textlength(t, font=tf) + 2 * pad for t in TABS]
    x = CX - (sum(ws) + gap * (len(ws) - 1)) / 2; ty0, ty1 = 590, 682
    for j, (t, w) in enumerate(zip(TABS, ws)):
        on = j == i
        d.rounded_rectangle((x, ty0, x + w, ty1), radius=46, fill=ROSE if on else (255, 250, 252), outline=ROSE if on else (240, 178, 202), width=4)
        d.text((x + w / 2, (ty0 + ty1) / 2), t, font=tf, fill=(255, 255, 255) if on else SOFT, anchor='mm')
        if on: d.polygon([(x + w / 2 - 22, ty1 - 1), (x + w / 2 + 22, ty1 - 1), (x + w / 2, ty1 + 24)], fill=ROSE)
        x += w + gap
    # price card
    nrows = sum(len(r) for _, r in sections); nsec = len(sections)
    cx0, cx1, cy0, avail = 110, 2050, 750, 1680
    HH, COLH, PADV = 118, 0, 44
    rh = min(112, (avail - 2 * PADV - nsec * HH) / nrows)
    ch = round(2 * PADV + nsec * HH + nrows * rh)
    cy0 += (avail - ch) // 2 if ch < avail - 200 else 0          # short lists sit centred in the free area
    cy0 = min(cy0, 900)
    cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle((cx0, cy0, cx1, cy0 + ch), radius=64, fill=255)
    shadow(img, cm, (0, 18), 34, .22)
    d = ImageDraw.Draw(img); d.rounded_rectangle((cx0, cy0, cx1, cy0 + ch), radius=64, fill=(255, 252, 253), outline=(246, 196, 214), width=4)
    xl, xn, xp = cx0 + 76, 1520, cx1 - 76
    ns = round(min(56, rh * .62)); nf = F('dm-sans-600-normal', ns)
    of_ = F('dm-sans-500-normal', round(ns * .78)); pf = F('dm-sans-700-normal', round(ns * 1.04))
    y = cy0 + PADV
    for title, rows in sections:
        d.text((xl, y + HH * .56), title, font=F('playfair-display-700-normal', 62), fill=ROSE, anchor='lm')
        d.text((xn, y + HH * .6), 'NORMAL', font=F('dm-sans-700-normal', 30), fill=SOFT, anchor='rm')
        d.text((xp, y + HH * .6), 'PROMO 50%', font=F('dm-sans-700-normal', 30), fill=ROSE, anchor='rm')
        y += HH
        d.line((xl, y - 10, xp, y - 10), fill=(246, 196, 214), width=4)
        for k, (name, normal) in enumerate(rows):
            my = y + rh / 2
            if k: d.line((xl, y, xp, y), fill=(250, 226, 234), width=3)
            promo = harga_promo(normal)
            ow, pw = d.textlength(normal, font=of_), d.textlength(promo, font=pf)
            xo = min(xn, xp - pw - 60)                             # wide price ranges push the normal price left
            main, _, sub = name.partition(' · ')
            f2 = nf; room = xo - ow - 50 - xl
            while d.textlength(name.replace(' · ', '   '), font=f2) > room: f2 = F('dm-sans-600-normal', f2.size - 2)
            d.text((xl, my), main, font=f2, fill=WINE, anchor='lm')
            if sub: d.text((xl + d.textlength(main + '  ', font=f2), my + 2), sub, font=F('dm-sans-500-normal', round(f2.size * .78)), fill=SOFT, anchor='lm')
            d.text((xo, my), normal, font=of_, fill=SOFT, anchor='rm')
            d.line((xo - ow - 8, my + 2, xo + 8, my + 2), fill=(214, 72, 128), width=max(3, ns // 14))
            d.text((xp, my), promo, font=pf, fill=ROSE, anchor='rm')
            y += rh
    # closing line under the card
    fy = (cy0 + ch + 2545) / 2
    d.text((CX, fy), 'Booking sebelum penuh', font=F('playfair-display-500-italic', 64), fill=WINE, anchor='mm')
    d.text((W - 120, 2500), f'{i + 1} / {len(SLIDES)}', font=F('dm-sans-700-normal', 34), fill=SOFT, anchor='rm')
    return img

out = sys.argv[1] if len(sys.argv) > 1 else G + 'harga/'
os.makedirs(out, exist_ok=True)
for i, (tab, _) in enumerate(SLIDES):
    im = slide(i); im.save(f'{out}{i + 1}.png', optimize=True)
    im.resize((900, 1200), Image.LANCZOS).save(f'{out}p{i + 1}.jpg', quality=85)
