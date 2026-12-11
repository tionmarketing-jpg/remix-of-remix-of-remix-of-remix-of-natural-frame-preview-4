"""GGS Beauty x GGS Cowok weekend promo poster, 2160x2880: all treatment 50% off, 12-13 Desember 2026.
Uses the shared collab frame from build_libur_collab.py (everything above its "# --- content" marker)."""
import os, sys
from PIL import Image, ImageFilter
PHOTO_TOP, VEIL = 1000, [0, .6, .635, .66, 1]          # more room for the offer: photos start lower
SRC = '/tmp/ggsrepo/src/assets/'

def place(name, k, x0, oy, out):
    """Own photos for the cover (not the Libur ones): scale by k, crop 1240 wide from x0, push down by oy so the
    heads land in the clear band between the offer and the date plaque; the hidden top is a blur of the photo's top."""
    ph = Image.open(SRC + name).convert('RGB'); ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
    ph = ph.crop((x0, 0, x0 + 1240, ph.height))
    cv = ph.crop((0, 0, 1240, 60)).resize((1240, 1880)).filter(ImageFilter.GaussianBlur(40))
    cv.paste(ph, (0, oy)); cv.save(out); return out
PH_B = place('ggs-we-are-open-pink.jpg', 1.14, 0, 425, '/tmp/gen/promo_half_b.png')
PH_C = place('ggs-men-perm-chair-v3.jpg', 1.0, 0, 490, '/tmp/gen/promo_half_c.png')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_libur_collab.py')).read().split('# --- content')[0])

def tracked(t): return ' '.join(t.replace(' ', '  '))
kf = F('dm-sans-700-normal', 46); kt = tracked('SPESIAL WEEKEND'); kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=INK)
d.text((CX, 646), kt, font=kf, fill=BLUSH, anchor='mm')
d.text((CX, 826), 'Sabtu & Minggu', font=F('playfair-display-500-italic', 160), fill=WINE, anchor='mm')
df = F('dm-sans-700-normal', 78); dt = tracked('DISKON'); dw = d.textlength(dt, font=df)
d.text((CX, 992), dt, font=df, fill=INK, anchor='mm')
d.line((CX - dw / 2 - 330, 992, CX - dw / 2 - 50, 992), fill=ROSE, width=6); d.line((CX + dw / 2 + 50, 992, CX + dw / 2 + 330, 992), fill=GOLD, width=6)
lf = F('playfair-display-700-normal', 450); lw = d.textlength('50%', font=lf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 1236), '50%', font=lf, fill=255, anchor='mm')
shadow(img, tl, (8, 12), 10, .18)
img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], CX - lw / 2, CX + lw / 2), (0, 0), tl)
d = ImageDraw.Draw(img)
af = F('dm-sans-700-normal', 70); at = tracked('ALL TREATMENT'); aw = d.textlength(at, font=af)
d.rounded_rectangle((CX - aw / 2 - 80, 1500, CX + aw / 2 + 80, 1632), radius=70, fill=INK)
d.text((CX, 1566), at, font=af, fill=GL, anchor='mm')
d.text((CX, 1716), 'dari harga normal', font=F('playfair-display-500-italic', 76), fill=WINE, anchor='mm')

# date plaque with the "book before it's full" tag riding its top edge
px0, py0, px1, py1 = 380, 2236, 1780, 2452
pl = Image.new('L', (W, H), 0); ImageDraw.Draw(pl).rounded_rectangle((px0, py0, px1, py1), radius=70, fill=255)
shadow(img, pl, (0, 22), 38, .45)
ring = Image.new('L', (W, H), 0); ImageDraw.Draw(ring).rounded_rectangle((px0, py0, px1, py1), radius=70, outline=255, width=7)
d = ImageDraw.Draw(img); d.rounded_rectangle((px0, py0, px1, py1), radius=70, fill=(255, 250, 246))
img.paste(hgrad([(226, 110, 160), (214, 168, 74)], [0, 1], px0, px1), (0, 0), ring)
d = ImageDraw.Draw(img)
d.text((CX, py0 + 128), '12 – 13 Desember 2026', font=F('playfair-display-600-normal', 104), fill=INK, anchor='mm')
tf = F('dm-sans-700-normal', 44); tt = tracked('BOOKING SEBELUM PENUH'); tw = d.textlength(tt, font=tf)
tm = Image.new('L', (W, H), 0); ImageDraw.Draw(tm).rounded_rectangle((CX - tw / 2 - 60, py0 - 52, CX + tw / 2 + 60, py0 + 44), radius=48, fill=255)
shadow(img, tm, (0, 8), 12, .3)
img.paste(Image.new('RGB', (W, H), ROSE), (0, 0), tm)
d = ImageDraw.Draw(img); d.text((CX, py0 - 4), tt, font=tf, fill=(255, 255, 255), anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'promo.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'promop.png')
