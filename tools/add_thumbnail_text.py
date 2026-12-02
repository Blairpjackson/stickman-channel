import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
bg, out, tag, w1, w2 = sys.argv[1:6]   # tagline, white word, yellow word
F='/usr/share/fonts/truetype/google-fonts/Anton-Regular.ttf'
# Anton: local file first (curl -sSfL -o Anton-Regular.ttf https://github.com/google/fonts/raw/main/ofl/anton/Anton-Regular.ttf),
# then system Anton, then Montserrat ExtraBold, then any bold font. (Fixed 2026-11-30: the old fallback crashed.)
import glob; F=(glob.glob('Anton*.ttf')+glob.glob('/usr/share/fonts/**/Anton*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/Montserrat-ExtraBold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True))[0]
W,H=1080,1920
src=Image.open(bg).convert('RGB').resize((W,H),Image.LANCZOS)
SHIFT=170
im=Image.new('RGB',(W,H),(0,0,0)); im.paste(src.crop((0,0,W,H-SHIFT)),(0,SHIFT))
top=src.crop((0,0,W,40)).resize((W,SHIFT+40)); im.paste(top.filter(ImageFilter.GaussianBlur(20)).crop((0,0,W,SHIFT)),(0,0))
# dark gradient at top for readability
grad=Image.new('L',(1,H))
for y in range(H): grad.putpixel((0,y), int(max(0,min(1,(0.5*H-y)/(0.5*H)))**1.1*225))
dark=Image.new('RGB',(W,H),(0,0,0)); im=Image.composite(dark,im,grad.resize((W,H)))
d=ImageDraw.Draw(im)
YEL=(255,214,0); WHT=(255,255,255)
def fit(text,maxw,start):
    s=start
    while True:
        f=ImageFont.truetype(F,s)
        if d.textlength(text,font=f)<=maxw or s<40: return f
        s-=4
def draw(text,font,y,fill,stroke=10):
    # shadow
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    x=(W-d.textlength(text,font=font))/2
    sd.text((x+6,y+10),text,font=font,fill=(0,0,0,190))
    sh=sh.filter(ImageFilter.GaussianBlur(8)); im.paste(sh,(0,0),sh)
    d.text((x,y),text,font=font,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
    b=d.textbbox((x,y),text,font=font,stroke_width=stroke); return b[3]
ft=fit(tag,W-140,84)
y=draw(tag,ft,95,YEL,stroke=7)+14
f1=fit(w1,W-120,250); y=draw(w1,f1,y,WHT,stroke=11)-14
f2=fit(w2,W-120,250); draw(w2,f2,y,YEL,stroke=12)
im.save(out,quality=95)

print('text bottom', d.textbbox((0,y),w2,font=f2,stroke_width=12)[3], 'of', H)
