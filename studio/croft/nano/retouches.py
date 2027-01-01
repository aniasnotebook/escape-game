"""The small corrections made by hand on received pictures (asked by their author on 1 January, to spare the image credits): nothing is redrawn, only what contradicted the story.
python3 retouches.py : reads recus/*.webp, writes recus/retouches/*.webp (same size, same places)"""
import os,random,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))+'/recus/';O=H+'retouches/';os.makedirs(O,exist_ok=True)
K=4;L=Image.LANCZOS;INK=(34,24,18)
def up(f):im=Image.open(H+f).convert('RGB');return im.resize((im.width*K,im.height*K),L)
def save(im,f):im.resize((im.width//K,im.height//K),L).save(O+f,quality=96,method=6)
P=lambda pts:[(x*K,y*K) for x,y in pts]
def mask(size,pts,blur=0):m=Image.new('L',size);ImageDraw.Draw(m).polygon(P(pts),fill=255);return m.filter(ImageFilter.GaussianBlur(blur)) if blur else m
def clone(im,box,dx,dy,mode=cv2.NORMAL_CLONE,pts=None):
    """covers box with the same picture taken dx, dy away, its light matched"""
    a=np.array(im)[:,:,::-1].copy();x0,y0,x1,y1=[int(v*K) for v in box];dx,dy=round(dx*K),round(dy*K);src=a[y0+dy:y1+dy,x0+dx:x1+dx].copy();m=np.full(src.shape[:2],255,np.uint8)
    if pts:m[:]=0;cv2.fillPoly(m,[np.array([(x*K-x0,y*K-y0) for x,y in pts],np.int32)],255)
    ys,xs=np.where(m>0);c=(x0+(xs.min()+xs.max()+1)//2,y0+(ys.min()+ys.max()+1)//2);r=cv2.seamlessClone(src,a,m,c,mode);return Image.fromarray(r[:,:,::-1])
def line(d,pts,w,c=INK):d.line(P(pts),fill=c,width=round(w*K),joint='curve');[d.ellipse((x*K-w*K/2,y*K-w*K/2,x*K+w*K/2,y*K+w*K/2),fill=c) for x,y in(pts[0],pts[-1])]
def soft(im,draw):   # paint a little softer than the pixels, like the rest
    l=Image.new('RGBA',im.size);draw(ImageDraw.Draw(l));l=l.filter(ImageFilter.GaussianBlur(1.6));im.paste(l,(0,0),l);return im
def objet(f,box,it=8):
    im=Image.open(H+f).convert('RGB').crop(box);im=im.resize((im.width*K,im.height*K),L);a=np.array(im)[:,:,::-1].copy();h,w=a.shape[:2];M=np.zeros((h,w),np.uint8);cv2.grabCut(a,M,(2*K,2*K,w-4*K,h-4*K),np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_RECT)
    b=np.where((M==1)|(M==3),255,0).astype(np.uint8);b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8));n,lab,st,_=cv2.connectedComponentsWithStats(b);b[:]=0;b[lab==1+np.argmax(st[1:,4])]=255
    c,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(b,c,-1,255,-1);im=im.convert('RGBA');im.putalpha(Image.fromarray(b).filter(ImageFilter.GaussianBlur(1.5)));return im
def copeau(d,x,y,z,t):
    import math;pt=[]
    for i in range(26):
        q=i/25;r=(1.2+2.6*q)*z;a=t+q*8.2;pt.append((x+math.cos(a)*r+q*2.2*z,y+math.sin(a)*r*.75))
    line(d,pt,1.9*z);line(d,pt,1.15*z,(250,205,90))
def eteindre(im,pts,halo,wick):
    """a lit glass becomes the clear pale blue glass of the unlit lamps; the lines stay"""
    a=np.array(im).astype(np.float32);g=a@np.array([.3,.59,.11]);m=np.array(mask(im.size,pts,5)).astype(np.float32)/255
    l=np.clip((g-40)/170,0,1);l=l**.55*(.9);tgt=np.stack([40+150*l,48+166*l,48+164*l],-1);ink=np.clip((95-g)/45,0,1)[...,None];tgt=tgt*(1-ink)+a*ink
    if halo:
        x,y,rx,ry=halo;Y,X=np.mgrid[0:im.height,0:im.width];r=((X/K-x)/rx)**2+((Y/K-y)/ry)**2;h=np.exp(-r*1.6)*(1-m);a=a*(1-h[...,None]*np.array([.46,.40,.16]))
    return Image.fromarray(np.clip(a*(1-m[...,None])+tgt*m[...,None],0,255).astype(np.uint8))
def salon():
    im=up('01-A2-v1.webp')
    # the smaller sheet, behind, goes: the wood of the table comes back
    c=lambda x,y:np.median(np.array(im.crop((int((x-3)*K),int((y-3)*K),int((x+3)*K),int((y+3)*K)))).reshape(-1,3),0)
    g,r=c(345,538),c(432,545);X=np.linspace(0,1,100*K)[None,:,None];w=g*(1-X)+r*X+np.random.RandomState(1).normal(0,5,(40*K,100*K,1));w=Image.fromarray(np.clip(np.repeat(w,1,0),0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2));t=im.copy();t.paste(w,(340*K,516*K));im.paste(t,(0,0),mask(im.size,[(347.5,527.5),(377.5,519.4),(421,541.5),(414,543.2),(390,549.5),(380.5,552.5)],3))
    R=random.Random(2)
    def grain(d):
        for _ in range(15):x=R.uniform(360,408);y=R.uniform(526,540);l=R.uniform(.5,1);line(d,[(x,y),(x-3.2*l,y+7*l)],.5,(104,64,40))
    im=soft(im,grain)
    im=eteindre(im,[(287,450),(310,450),(326,468),(333,492),(329,510),(316,519),(288,519),(276,508),(273,488),(277,466)],(302,486,44,60),0)
    im=eteindre(im,[(503,376),(528,376),(537,392),(538,410),(531,423),(501,423),(493,410),(495,390)],(516,402,70,74),0)
    def meches(d):
        for x,y,z in((297,508,1),(512,417,.72)):d.polygon(P([(x-4*z,y+9*z),(x-4*z,y),(x-2.5*z,y-5*z),(x,y-7*z),(x+2.5*z,y-5*z),(x+4*z,y),(x+4*z,y+9*z)]),fill=(238,230,210));line(d,[(x-4*z,y+9*z),(x-4*z,y),(x-2.5*z,y-5*z),(x,y-7*z),(x+2.5*z,y-5*z),(x+4*z,y),(x+4*z,y+9*z)],1.1*z)
        for x,y,h in((284,480,16),(289,474,10),(499,396,11)):line(d,[(x,y),(x+2,y+h)],1.5,(238,248,246))
    save(soft(im,meches),'01-A2.webp')
def piece():
    im=up('04-B6.webp');c=13.33*8
    im=clone(im,(328,262,522,364),0,-c)
    l=objet('10-D5-E3-F3.webp',(350,390,406,500));w=46;l=l.resize((w*K,round(l.height*w*K/l.width)),L);x,y=402,283
    sh=Image.new('RGBA',l.size,(40,14,8,0));sh.putalpha(l.getchannel('A').point(lambda v:int(v*.4)));sh=sh.filter(ImageFilter.GaussianBlur(9));im.paste(sh,((x+4)*K,(y+4)*K),sh)
    def crochet(d):
        line(d,[(425,271),(425,279)],4.6);line(d,[(425,272),(425,278)],2.2,(150,150,146));line(d,[(425,279),(430,284),(426,289),(420.5,286)],3.4);line(d,[(425,279),(430,284),(426,289),(420.5,286)],1.4,(150,150,146))
        t=[(425+5.4*np.cos(q/3),293.5+6.6*np.sin(q/3)) for q in range(20)];line(d,t,2.8);line(d,t,1.1,(120,120,118))
    im.paste(l,(x*K,y*K),l);h=l.height/K;im=soft(im,crochet)
    def cire(d):   # wax run down the glass
        for a,b,n in((.36,.45,.15),(.5,.44,.27),(.66,.45,.2)):
            for c,z in((INK,3.4),((250,244,226),2.3)):line(d,[(x+w*a,y+h*b),(x+w*a+.3,y+h*(b+n))],z,c)
        b=[(x+w*.43,y+h*.72),(x+w*.6,y+h*.72),(x+w*.6,y+h*.85),(x+w*.43,y+h*.85)];d.polygon(P(b),fill=(250,244,226));line(d,b+[b[0]],.9);line(d,[(x+w*.515,y+h*.72),(x+w*.515,y+h*.68)],.9)
    im=soft(im,cire)
    def or_(d):   # brass caught under the soles, and fallen from them
        for a in((592,969,.95,1),(608,974,1.05,3),(626,967,.9,5),(689,961,.95,2),(704,973,1.05,0),(723,978,.95,4),(640,986,1.45,2),(658,976,1.25,5),(672,988,1.5,0.5),(649,997,1.2,4)):copeau(d,*a)
    save(soft(im,or_),'04-B6.webp')
def lampe():
    im=up('08-A6-A7-A11.webp')
    im=clone(im,(1232.5,277,1262,312),0,36)
    def breche(d):   # the chip in the blade, cut out of the middle of its straight end
        w=im.getpixel((353*K,314*K));d.polygon(P([(340.6,316.2),(338.2,323.2),(346.2,320.4)]),fill=w);line(d,[(340.4,316.9),(338.2,323.2),(345.4,320.9)],.95)
    save(soft(im,breche),'08-A6-A7-A11.webp')
def manivelle():
    im=up('11-B1-B3-B4.webp');a=np.array(im)[:,:,::-1].copy()
    pts=[(1236,416),(1244,402),(1262,398),(1308,420),(1311,436),(1304,463),(1290,471),(1262,463),(1240,443)]
    im=clone(im,(1230,392,1318,474),-196,2,pts=pts) if 0 else im
    m=np.array(mask(im.size,pts));x0,y0,x1,y1=[v*K for v in(1222,384,1330,484)];a[y0:y1,x0:x1]=cv2.inpaint(a[y0:y1,x0:x1],cv2.dilate(m[y0:y1,x0:x1],np.ones((9,9))),7,cv2.INPAINT_TELEA);im=Image.fromarray(a[:,:,::-1])
    R=random.Random(5);import math
    u=(.9,.436);v=(-.436,.9);S0=(1239,418);q=lambda s,t:(S0[0]+u[0]*s+v[0]*t,S0[1]+u[1]*s+v[1]*t)
    def dessin(d):
        for _ in range(26):x=R.uniform(1246,1306);y=R.uniform(402,466);line(d,[(x,y),(x+R.uniform(4,12),y+R.uniform(-.5,.9))],.5,(128,84,52))
        for i in range(20):s=6+i*2.9;line(d,[q(s,13+(i%3)),q(s+4,19+(i%4)*.8)],.7,(92,58,38))
        A0,B0,C0=q(0,-10),q(-2,0),q(0,11);A,B,C,D=q(58,-10),q(55,0),q(58,11),q(68,1)
        d.polygon(P([A0,A,B,B0]),fill=(188,193,192));d.polygon(P([B0,B,C,C0]),fill=(112,119,121));d.polygon(P([A,D,C,B]),fill=(156,163,164))
        for i in range(13):s=3+i*4;line(d,[q(s,8.6),q(s+3,4.6)],.55,(60,64,66))
        line(d,[q(6,-6.6),q(48,-6.6)],1.3,(228,231,229));line(d,[q(12,-3.6),q(40,-3.6)],.5,(122,128,130))
        for z in([A0,A,B,B0],[B0,B,C,C0],[A,D,C,B]):line(d,z+[z[0]],1.35)
        c=[q(-5,-7.5),q(1,-12),q(1,13),q(-5,8.5)];d.polygon(P(c),fill=(140,147,148));line(d,c+[c[0]],1.35)
    save(soft(im,dessin),'11-B1-B3-B4.webp')
if __name__=='__main__':
    for f in(salon,piece,lampe,manivelle):f()
