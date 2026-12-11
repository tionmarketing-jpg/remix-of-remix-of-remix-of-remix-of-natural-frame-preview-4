from PIL import Image,ImageDraw,ImageFont
import glob,os
def F(pat,s,w=None):
    fs=sorted(glob.glob('/tmp/gr/public/fonts/'+pat+'*'),key=os.path.getsize);f=ImageFont.truetype(fs[-1],s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
W,H,CX=2160,2880,1080
INK,GOLD,GL,PAPER=(22,23,22),(148,113,38),(228,189,97),(240,241,237)
ph=Image.open('/tmp/gen/ggs-men-contact-barber.jpg').convert('RGB')
k=W/ph.width;ph=ph.resize((W,round(ph.height*k)),Image.LANCZOS)
img=Image.new('RGB',(W,H),PAPER);img.paste(ph,(0,H-ph.height))
# top fade to paper for text
fade=Image.new('L',(W,H),0);d=ImageDraw.Draw(fade)
for y in range(H):
    a=235 if y<1100 else max(0,int(235*(1-(y-1100)/500)))
    d.line((0,y,W,y),fill=a)
img=Image.composite(Image.new('RGB',(W,H),PAPER),img,fade)
d=ImageDraw.Draw(img)
# header bar
d.rectangle((0,0,W,190),fill=INK)
d.text((CX,95),'GGS BARBER HAIRSTUDIO',font=F('dm-sans-700',72,800),fill=GL,anchor='mm')
d.line((0,190,W,190),fill=GOLD,width=8)
# kicker pill
kf=F('dm-sans-700',50,800);t='PENGUMUMAN';tw=d.textlength(t,font=kf)+40*len(t)*0.3
d.rounded_rectangle((CX-260,340,CX+260,440),radius=50,fill=INK)
d.text((CX,390),'P E N G U M U M A N',font=kf,fill=GL,anchor='mm')
d.text((CX,600),'Hari Ini',font=F('playfair-display-700',210),fill=INK,anchor='mm')
d.text((CX,830),'LIBUR',font=ImageFont.truetype('/tmp/gr/public/fonts/anton-400-normal-a6f395c1.woff2',300),fill=GOLD,anchor='mm')
d.line((CX-330,1030,CX-50,1010),fill=GOLD,width=5);d.line((CX+50,1030,CX+330,1010),fill=GOLD,width=5)
d.regular_polygon((CX,1030,18),4,fill=GOLD)
d.text((CX,1110),'Mohon maaf, sampai jumpa besok ya',font=F('dm-sans-500',62,600),fill=(83,87,79),anchor='mm')
# bottom plaque
d.rounded_rectangle((300,2330,1860,2640),radius=60,fill=INK,outline=GOLD,width=8)
d.text((CX,2420),'BESOK BUKA KEMBALI',font=F('dm-sans-700',58,800),fill=GL,anchor='mm')
d.text((CX,2540),'Sabtu, 12 Desember 2026',font=F('playfair-display-700',104),fill=(255,255,255),anchor='mm')
# footer
d.rectangle((0,2730,W,H),fill=INK);d.line((0,2730,W,2730),fill=GOLD,width=8)
d.text((CX,2808),'WA 0813-3335-9200   •   IG @hairstudio.ggs.grt',font=F('dm-sans-600',56,700),fill=(255,255,255),anchor='mm')
img.save('/tmp/gen/men81.png',optimize=True);img.resize((600,800)).save('/tmp/gen/men81p.png')
