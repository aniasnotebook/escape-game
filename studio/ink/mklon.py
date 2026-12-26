"""London's own cloths and papers: ochre striped wall paper, green office rug, the lamp's plans (a street lamp seen from the side), the newspaper, the fog.
House rules: no circles with stars or spokes, no ball on a stand, nothing that could pass for a sign or an eye."""
import cv2,numpy as np,glob;from PIL import Image,ImageDraw,ImageFont,ImageFilter
r=np.random.default_rng(5);S=1024
F=glob.glob('/home/user/enquetes/**/[Pp]layfair*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*Serif-Bold.ttf',recursive=True);ft=lambda s:ImageFont.truetype(F[0],s)
def noise(I,k=.03,s=2):
    I=np.asarray(I).astype('f4');g=cv2.GaussianBlur(r.standard_normal(I.shape[:2]).astype('f4'),(0,0),s);return Image.fromarray((I*(1+g/g.std()*k)[...,None]).clip(0,255).astype('u1'))
import os;os.makedirs('t/wpO',exist_ok=True)
x=np.arange(S)%256;I=np.ones((S,S,3))*np.array((104,64,10));I[:,x>=128]=(88,51,8)
for q in(122,250):I[:,(x>=q)&(x<q+9)]=(26,58,36)
noise(I.transpose(1,0,2),.02).save('t/wpO/diff.jpg',quality=95)
def rug(f,w,d,px=520):
    W,H=int(w*px),int(d*px);P=Image.new('RGB',(W,H),(10,58,40));D=ImageDraw.Draw(P);c=.13*px;b=.26*px;g=(150,104,40);cr=(120,98,60)
    nx=int((W-2*b)/c);ny=int((H-2*b)/c)
    for i in range(nx):
        for j in range(ny):
            X,Y=b+(i+.5)*(W-2*b)/nx,b+(j+.5)*(H-2*b)/ny
            if (i+j)%2:D.rectangle((X-c/2,Y-c/2,X+c/2,Y+c/2),fill=(8,48,33))
            else:D.rectangle((X-5,Y-5,X+5,Y+5),fill=cr)
    for o,t,fl in((0,.24*px,(64,12,8)),(.030*px,5,g),(.205*px,5,g),(.235*px,8,(4,18,14))):D.rectangle((o,o,W-o,o+t),fill=fl);D.rectangle((o,H-o-t,W-o,H-o),fill=fl);D.rectangle((o,o,o+t,H-o),fill=fl);D.rectangle((W-o-t,o,W-o,H-o),fill=fl)
    m=.118*px;h=.030*px;L_=.052*px
    for n,L in((int((W-2*m)/(.15*px)),W),(int((H-2*m)/(.15*px)),H)):
        for i in range(1,n):
            p=m+i*(L-2*m)/n
            for q in(m,(H if L==W else W)-m):
                a,e=(L_,h) if L==W else (h,L_);X,Y=(p,q) if L==W else (q,p);D.rectangle((X-a,Y-e,X+a,Y+e),fill=cr);D.rectangle((X-a*.6,Y-e*.45,X+a*.6,Y+e*.45),fill=(64,12,8))
    for X in(m,W-m):
        for Y in(m,H-m):D.rectangle((X-h,Y-h,X+h,Y+h),fill=cr)
    noise(P,.035,3).save(f)
rug('rugO.png',3.0,2.2)
# the plans: a lamp post with its square lantern, front and side, with measures
def plans(f):
    W,H=1200,1500;P=Image.new('RGB',(W,H),(7,24,62));D=ImageDraw.Draw(P);w=(200,212,220);l=(16,44,92)
    for k in range(0,W,60):D.line((k,0,k,H),fill=l,width=2)
    for k in range(0,H,60):D.line((0,k,W,k),fill=l,width=2)
    D.rectangle((45,45,W-45,H-45),outline=w,width=7)
    L=lambda *p,t=8:D.line(p,fill=w,width=t,joint='curve')
    def post(x,s,arm=1):
        g=lambda a,b:(x+a*s,b);y=1330
        D.rectangle((x-110*s,y-40,x+110*s,y),outline=w,width=8);D.rectangle((x-70*s,y-130,x+70*s,y-40),outline=w,width=8)
        for q in(-1,1):L(x+q*34*s,y-130,x+q*22*s,640)
        for yy in(1080,760):D.rectangle((x-40*s,yy,x+40*s,yy+26),outline=w,width=7)
        if arm:L(x-130*s,700,x+130*s,700,t=9);[L(x+q*130*s,680,x+q*130*s,720) for q in(-1,1)]
        L(x-62*s,640,x+62*s,640,x+125*s,360,x-125*s,360,x-62*s,640);L(x-145*s,360,x+145*s,360,x+60*s,250,x-60*s,250,x-145*s,360);D.rectangle((x-36*s,205,x+36*s,250),outline=w,width=8)
        for q in(-1,1):L(x+q*21*s,640,x+q*42*s,360,t=5)
        L(x-16*s,640,x-16*s,560,x+16*s,560,x+16*s,640,t=7);L(x-14*s,560,x-14*s,470,x+14*s,470,x+14*s,560,t=6)
    post(420,1.25,0);post(830,.72,0)
    for a,b,c,d in((1050,250,1050,640),(1050,640,1050,1330)):
        L(a,b,c,d,t=5)
        for yy in(b,d):L(a-26,yy,a+26,yy,t=5)
    for yy in(250,640):
        for xx in range(910,1024,34):L(xx,yy,xx+18,yy,t=4)
    L(420-181,1400,420+181,1400,t=5);[L(xx,1378,xx,1422,t=5) for xx in(239,601)]
    D.text((90,85),'LAMP No. 1',font=ft(74),fill=w);D.text((660,1372),'A. PIKE, 1895',font=ft(50),fill=w)
    noise(P,.03,2).save(f)
plans('blue2.png')
def news(f):
    W,H=1100,1500;P=Image.new('RGB',(W,H),(196,172,122));D=ImageDraw.Draw(P);k=(34,22,20)
    t='The Evening Lamp';s=130
    while D.textlength(t,font=ft(s))>W-110:s-=2
    D.text((W/2,60),t,font=ft(s),fill=k,anchor='ma');D.line((60,225,W-60,225),fill=k,width=7);D.text((W/2,240),'LONDON     LATE EDITION     ONE PENNY',font=ft(34),fill=k,anchor='ma');D.line((60,300,W-60,300),fill=k,width=7)
    D.rectangle((60,330,700,620),outline=k,width=7)
    # a drawing of the street in the fog
    for i,(a,b,c) in enumerate(((60,470,130),(190,430,110),(300,500,140),(440,450,120),(560,480,140))):D.rectangle((a,b,a+c,617),outline=k,width=5);D.polygon([(a,b),(a+c/2,b-40),(a+c,b)],outline=k);[D.rectangle((a+22+q*46,b+30,a+44+q*46,b+66),fill=k) for q in range(2)]
    for c in range(3):
        x0=60+c*335;y=(660 if c<2 else 335);D.text((x0,y),('FOG AGAIN','NEW LAMPS','THE PORT')[c],font=ft(44),fill=k);y+=64
        while y<H-60:D.rectangle((x0,y,x0+int(r.uniform(270,312)),y+7),fill=(70,54,44));y+=21
    noise(P,.03,6).save(f)
news('news2.png')
# the fog outside: roofs one behind the other, pale and yellow
def fog(f,W=900,H=1300):
    a=np.linspace(0,1,H)[:,None,None];P=Image.fromarray(((np.array((150,140,96))*(1-a)+np.array((196,182,128))*a)*np.ones((H,W,1))).astype('u1'));D=ImageDraw.Draw(P)
    for lay,(c,base) in enumerate((((160,150,106),620),((134,130,96),790),((100,104,82),980))):
        x=-60
        while x<W:
            w=int(r.uniform(130,230));y=base+int(r.uniform(-70,70));D.rectangle((x,y,x+w,H),fill=c);D.polygon([(x-10,y),(x+w/2,y-w*.32),(x+w+10,y)],fill=c)
            q=x+int(w*.7);D.rectangle((q,y-w*.36,q+26,y),fill=c);[D.rectangle((q+3+8*0,y-w*.36-16,q+22,y-w*.36),fill=c)]
            if lay:
                for i in range(int(w/62)):
                    for j in range(3):
                        X,Y=x+24+i*60,y+34+j*96;D.rectangle((X,Y,X+26,Y+44),fill=(232,196,96) if r.random()<.45 else tuple(int(v*.82) for v in c))
            x+=w+int(r.uniform(-4,18))
    P.save(f)
fog('fog2.png')

def glass(f,a,b):
    P=Image.new('RGB',(512,512),a);D=ImageDraw.Draw(P)
    for k,w in((150,56),(250,26)):D.polygon([(k-120+0,470),(k-120+w,470),(k+230+w,40),(k+230,40)],fill=b)
    P.save(f)
glass('gl_clear.png',(120,140,142),(190,204,200));glass('gl_red.png',(120,8,14),(176,60,56))
