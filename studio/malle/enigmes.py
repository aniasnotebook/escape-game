# the riddles of the trunk, put together from the drawn cards only: books, shelf, rivet
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np,cv2
R='img/'  # run from the root of the project
i=Image.open(R+'p25.jpg').convert('RGB')
sh=lambda x:x.filter(ImageFilter.UnsharpMask(2.2,110,2))
# name: x0,x1,y0,y1 and the plain part of the spine that may grow
B=[(133,187,334,592,420,530),(443,490,347,592,428,535),(286,329,344,592,425,560),(488,545,320,592,400,515),(917,964,336,592,410,535),(233,288,315,592,385,545),(798,862,318,592,405,530),(329,380,365,592,450,540)]
H=900;CW=150;S=Image.new('RGB',(CW*8,H))
for n,(x0,x1,y0,y1,a,b) in enumerate(B):
    z=CW/(x1-x0);t=round((a-y0)*z*.8);u=round((y1-b)*z*.8);g=lambda p,q,h:i.crop((x0,p,x1,q)).resize((CW,h),Image.LANCZOS)
    S.paste(g(y0+2,a,t),(n*CW,0));S.paste(g(a,b,H-t-u),(n*CW,t));S.paste(g(b,y1,u),(n*CW,H-u))
sh(S).save(R+'livres.jpg',quality=84);print('livres',S.size)
# the shelf: cornice, sides, board; the middle is the dark back of the same shelf
x0,x1=78,1027;w=x1-x0;top=i.crop((x0,165,x1,312));bot=i.crop((135,594,965,636)).resize((w-82,42),Image.LANCZOS)
row=i.crop((x0,296,x1,312)).resize((w,1),Image.BOX);soft=row.resize((w,9)).filter(ImageFilter.GaussianBlur(14));soft=soft.crop((0,4,w,5)).resize((w,462))
F=Image.new('RGB',(w,147+462));F.paste(soft,(0,147));m=Image.new('L',(w,147),255);d=ImageDraw.Draw(m)
for y in range(118,147):d.line((42,y,w-42,y),fill=round(255*(147-y)/29))
F.paste(soft.crop((0,0,w,147)),(0,0));F.paste(top,(0,0),m)
e=Image.new('L',(w,462),0);d=ImageDraw.Draw(e);d.line((54,0,54,462),fill=170,width=2);d.line((w-55,0,w-55,462),fill=170,width=2);F.paste((20,12,8),(0,147),e)
F.paste(bot,(41,567))
up=i.crop((x0,420,120,560)).resize((42,462),Image.LANCZOS);F.paste(up,(0,147));up=i.crop((985,420,x1,560)).resize((42,462),Image.LANCZOS);F.paste(up,(w-42,147))
sh(F.resize((1424,914),Image.LANCZOS)).save(R+'rayon.jpg',quality=86)
# a brass nail: one rivet of the small chest
j=Image.open(R+'p20.jpg').convert('RGB').crop((325,698,351,724)).resize((96,96),Image.LANCZOS);m=Image.new('L',(384,384),0);ImageDraw.Draw(m).ellipse((14,14,370,370),fill=255);j.putalpha(m.resize((96,96),Image.LANCZOS));j.save(R+'clou.png')
# the wheels of the chest and of the drawer, without their painted signs: the game writes its own on the drawn wheels
def wheels(src,crop,at,rx,ry,out,ink=150,paper=165,p=2.4,gr=24):
    im=Image.open(R+src+'.jpg').convert('RGB');a=np.asarray(im).astype(float).copy();g=a.mean(2);H,W=g.shape;yy,xx=np.mgrid[:H,:W];rng=np.random.default_rng(3)
    bl=lambda q,k:cv2.GaussianBlur(q.astype('float64'),(0,0),k)
    for cx,cy in at:
        E=abs((xx-cx)/rx)**p+abs((yy-cy)/ry)**p<=1;box=(abs(xx-cx)<rx+9)&(abs(yy-cy)<ry+8)
        dark=cv2.dilate((g<ink).astype('uint8'),np.ones((5,5)))>0
        ok=(box&~E&~dark&(g>paper)).astype(float);den=bl(ok,7)+1e-4;m=np.clip(bl(E.astype(float),2.4),0,1);grain=bl(rng.normal(0,gr,(H,W)),.8)
        for c in range(3):
            fill=bl(a[...,c]*ok,7)/den;fill=np.where(den>2e-3,fill,a[...,c]);a[...,c]=a[...,c]*(1-m)+(fill+grain)*m
    c=Image.fromarray(a.clip(0,255).astype('uint8')).crop(crop).resize((1200,1200),Image.LANCZOS);sh(c).save(R+out+'.jpg',quality=86)
wheels('p20',(430,690,1070,1330),[(585,1088),(674,1063),(758,1039),(843,1015)],19,29,'coffre')
wheels('p26',(270,690,830,1250),[(403,1022),(475,1022),(549,1022),(622,1022),(696,1022)],18,27,'tiroir',118,128,5,11)
