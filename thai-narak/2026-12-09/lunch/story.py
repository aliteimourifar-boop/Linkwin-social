import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
import numpy as np
SRC='/cursor/stores/store-71c2a87a-216e-4174-bacc-f3ef6c2eaf39/thai-narak/assets/owner-photos/shopfront-entrance-03.jpg'
OUT=sys.argv[1] if len(sys.argv)>1 else 'story-2026-12-09-lunch-v1.jpg'
BOX=(2880,0,5130,4000)
F='/workspace/thai-narak-out/fonts/'
W,H=1080,1920
im=Image.open(SRC).convert('RGB').crop(BOX).resize((W,H),Image.LANCZOS)
a=np.asarray(im).astype(np.float32)/255
# lift shadows gently, warm
a=a+0.06*(1-a)**2.2
a[...,0]*=1.025; a[...,2]*=0.965
a=np.clip(a,0,1)
# gentle vignette (edges, right edge slightly more)
yy,xx=np.mgrid[0:H,0:W]
d=np.sqrt(((xx-W*0.52)/(W*0.75))**2+((yy-H*0.5)/(H*0.72))**2)
v=1-0.22*np.clip(d-0.55,0,1)**1.5
# local soft shade behind headline (upper-left) and info (lower-left)
def blob(cx,cy,rx,ry,s):
    return s*np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2)**1.2)
shade=1-blob(240,610,470,170,0.40)-blob(200,1450,380,170,0.42)
a=a*(v*shade)[...,None]
im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
im=ImageEnhance.Contrast(im).enhance(1.02)
d=ImageDraw.Draw(im)
CREAM=(248,239,224); WARM=(244,196,140)
gb=ImageFont.truetype(F+'familjengrotesk/FamiljenGrotesk.ttf',118); gb.set_variation_by_axes([700])
mono=ImageFont.truetype(F+'dmmono/DMMono-Medium.ttf',26)
monos=ImageFont.truetype(F+'dmmono/DMMono-Regular.ttf',26)
cjkb=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',50,index=2)
cjk=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',26,index=2)
inks=[]
def T(xy,s,f,fill,**k):
    d.text(xy,s,font=f,fill=fill,**k); inks.append(d.textbbox(xy,s,font=f,**k))
X=64
T((X,500),'Lunch,',gb,CREAM)
T((X,615),'this way.',gb,CREAM)
T((X,1335),'午市 11:00–15:00',cjkb,CREAM)
T((X,1418),'Metro Line 1 · Ximenkou',mono,WARM)
T((X,1462),'地铁1号线 西门口站',cjk,CREAM)
T((X,1506),'中山七路48号 西门口广场',cjk,(232,222,206))
print('ink y-range',min(b[1] for b in inks),max(b[3] for b in inks),'x-max',max(b[2] for b in inks))
im.save(OUT,quality=90,optimize=True,progressive=True)
