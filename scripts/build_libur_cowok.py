"""GGS Cowok "Hari Ini Libur" poster, 2160x2880, in the real GGS Cowok frame:
logo top-left, "Barber Shop" wordmark top-right, gold footer ribbon with IG / Book Now / WA.
Frame geometry is measured from an Instagram screenshot of a finished GGS Cowok post (ref),
the logo is the owner's own logo file."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, glob, os, sys

UP = '/mnt/user-uploads/projects/39302b1a-c16c-4bde-ade7-3fe8615226fc/'
REF, LOGO = UP + 'IMG_6053.png', UP + '743B49BD-A609-415A-AF2E-C0CCC8CBB0CA.png'
FONTS, G = '/tmp/ggsrepo/public/fonts/', '/tmp/gen/'
W, H, CX = 2160, 2880, 1080
K = W / 1050                                   # ref poster is 1050x1400 inside the screenshot
INK, GOLD, PAPER, GREY = (22, 23, 22), (160, 121, 40), (240, 240, 236), (98, 100, 96)

def F(pat, s):
    fs = sorted(glob.glob(FONTS + pat + '*.woff2'), key=os.path.getsize)
    return ImageFont.truetype(fs[-1], s)

def crisp(mask, size):
    """Upscale a soft alpha mask and re-sharpen its edge so lettering stays clean."""
    m = mask.resize((size[0] * 2, size[1] * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(m, dtype=np.float32) / 255
    a = 1 / (1 + np.exp(-(a - .5) * 14))
    return Image.fromarray((a * 255).astype(np.uint8)).resize(size, Image.LANCZOS)

ref = Image.open(REF).convert('RGB').crop((295, 281, 1345, 1681))
ra = np.asarray(ref, dtype=np.float32)
img = Image.new('RGB', (W, H), PAPER)

# --- gold footer ribbon -------------------------------------------------------
row = ra[1393].copy()                          # clean row under the pills
row[978:] = row[978]                         # past the ribbon edge the row is paper: hold the gold
row[:525] = row[525:1050][::-1]                # left side is hidden by Instagram UI: mirror the right
strip = Image.fromarray(row[None].astype(np.uint8)).resize((W, 1), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
grad = strip.resize((W, H), Image.BILINEAR)
S = 2
pm = Image.new('L', (W * S, (H + 400) * S), 0)
tr, br = (947.5 * K, 1253.5 * K), (990 * K + 400 * .29, H + 400)
pts = [(W - tr[0], tr[1]), tr, br, (W - br[0], br[1])]
ImageDraw.Draw(pm).polygon([(x * S, y * S) for x, y in pts], fill=255)
pm = pm.filter(ImageFilter.GaussianBlur(34 * S)).point(lambda v: 255 if v > 127 else 0)  # rounds the top corners
pm = pm.resize((W, H + 400), Image.LANCZOS).crop((0, 0, W, H))
img.paste(grad, (0, 0), pm)

d = ImageDraw.Draw(img)
rf = lambda s: ImageFont.truetype(G + 'righteous.ttf', s)
def pill(x0, x1, text, tw):
    y0, y1 = round(1296 * K), round(1357 * K)
    d.rounded_rectangle((round(x0 * K), y0, round(x1 * K), y1), radius=(y1 - y0) // 2, fill=(10, 10, 10))
    s = 40
    while d.textlength(text, font=rf(s + 1)) <= tw * K: s += 1
    d.text(((x0 + x1) / 2 * K, (y0 + y1) / 2), text, font=rf(s), fill=(232, 176, 70), anchor='mm')
pill(150, 430, '@hairstudio.ggs.grt', 229)
pill(651, 911, '0813-3335-9200', 207)

# "Book Now!" lettering, lifted from the ref
bx = (474, 1280, 604, 1372)
c = ra[bx[1]:bx[3], bx[0]:bx[2]].mean(2)
bg = np.percentile(c, 97)
bm = Image.fromarray((np.clip((bg - c) / (bg - 25), 0, 1) * 255).astype(np.uint8))
size = (round((bx[2] - bx[0]) * K), round((bx[3] - bx[1]) * K))
img.paste(Image.new('RGB', size, (14, 14, 14)), (round(bx[0] * K), round(bx[1] * K)), crisp(bm, size))

# --- header: logo left, "Barber Shop" wordmark right ---------------------------
lg = Image.open(LOGO).convert('L').point(lambda v: max(0, min(255, round((215 - v) * 255 / 175))))  # drop JPEG haze
lg = lg.crop(lg.point(lambda v: 255 if v > 60 else 0).getbbox())
lh = round((262 - 47 + 1) * K); lw = round(lg.width * lh / lg.height)
lcx = (74 + 228) / 2 * K
img.paste(Image.new('RGB', (lw, lh), (8, 8, 8)), (round(lcx - lw / 2), round(47 * K)), lg.resize((lw, lh), Image.LANCZOS))

wx = (826, 106, 974, 198)
c = ra[wx[1]:wx[3], wx[0]:wx[2]].mean(2)
wm = Image.fromarray((np.clip((236 - c) / 200, 0, 1) * 255).astype(np.uint8))
size = (round((wx[2] - wx[0]) * K), round((wx[3] - wx[1]) * K))
wmc = crisp(wm, size); pos = (round(wx[0] * K), round(wx[1] * K))
sh = Image.new('L', (W, H), 0); sh.paste(wmc, (pos[0] + 6, pos[1] + 10)); sh = sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * .28)
img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), sh)
img.paste(Image.new('RGB', size, (8, 8, 8)), pos, wmc)

# --- content ------------------------------------------------------------------
d = ImageDraw.Draw(img)
d.text((CX, 716), 'Hari Ini', font=F('poppins-700-normal', 150), fill=INK, anchor='mm')
d.text((CX, 900), 'Libur', font=F('poppins-800-normal', 210), fill=GOLD, anchor='mm')

cw, ch, pad, lab = 1040, 1290, 34, 210
cx0, cy0 = CX - cw // 2, 1050
shd = Image.new('L', (W, H), 0)
ImageDraw.Draw(shd).rounded_rectangle((cx0, cy0 + 26, cx0 + cw, cy0 + ch + 26), radius=46, fill=110)
img.paste(Image.new('RGB', (W, H), (60, 60, 55)), (0, 0), shd.filter(ImageFilter.GaussianBlur(36)))
d = ImageDraw.Draw(img)
d.rounded_rectangle((cx0, cy0, cx0 + cw, cy0 + ch), radius=46, fill=(255, 255, 255))
ph = Image.open(G + 'ggs-men-contact-barber.jpg').convert('RGB')
pw, phh = cw - 2 * pad, ch - pad - lab
k = max(pw / ph.width, phh / ph.height)
ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
ox, oy = (ph.width - pw) // 2, round((ph.height - phh) * .35)
ph = ph.crop((ox, oy, ox + pw, oy + phh))
m = Image.new('L', (pw, phh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, phh - 1), radius=26, fill=255)
img.paste(ph, (cx0 + pad, cy0 + pad), m)
ly = cy0 + pad + phh
d.text((CX, ly + 66), 'B E S O K   B U K A   K E M B A L I', font=F('dm-sans-700-normal', 38), fill=GOLD, anchor='mm')
d.text((CX, ly + 138), 'Sabtu, 12 Desember 2026', font=F('poppins-700-normal', 66), fill=INK, anchor='mm')
d.text((CX, 2452), 'Mohon maaf, sampai jumpa besok ya.', font=F('dm-sans-500-normal', 62), fill=GREY, anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'men81.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'men81p.png')
img.crop((0, 0, W, 620)).resize((1080, 310), Image.LANCZOS).save(G + 'z1.png')
img.crop((0, 2520, W, H)).resize((1080, 180), Image.LANCZOS).save(G + 'z2.png')
