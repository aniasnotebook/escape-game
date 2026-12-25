"""rugs in the manor's colours, and the small landscape that hangs over the commode"""
import sys,builtins;builtins.sys=sys;sys.argv=['x','noop']
s=open('study.py').read();i=s.rindex("globals()[sys.argv[1]]()");i=s.rindex('\n',0,i);g={'__name__':'study'};exec(compile(s[:i],'study.py','exec'),g);g['rug']('salonrug.png',1560,1180)
import cv2,numpy as np
I=cv2.imread('salonrug.png').astype('f4')/255;L=I@np.array([.114,.587,.299],'f4');B=cv2.GaussianBlur(L,(0,0),45);L=np.where((np.indices(L.shape)[1]>170)&(np.indices(L.shape)[1]<1390)&(np.indices(L.shape)[0]>170)&(np.indices(L.shape)[0]<1010),L-(B-.42)*.9,L)
K=np.array([[0,.03,.07,.05],[.18,.045,.13,.09],[.42,.06,.19,.13],[.52,.10,.24,.16],[.64,.20,.33,.20],[1,.34,.44,.26]],'f4')
Y,X=np.indices(L.shape);F=(X>205)&(X<L.shape[1]-205)&(Y>205)&(Y<L.shape[0]-205);A=np.stack([np.interp(L,K[:,0],K[:,c]) for c in(3,2,1)],-1)
L0=cv2.GaussianBlur(I@np.array([.114,.587,.299],'f4'),(0,0),1.0);K2=np.array([[0,.02,.06,.045],[.14,.03,.10,.07],[.24,.05,.16,.11],[.33,.36,.29,.12],[.55,.50,.40,.17],[1,.58,.47,.24]],'f4');B2=np.stack([np.interp(L0,K2[:,0],K2[:,c]) for c in(3,2,1)],-1)
cv2.imwrite('rugG.png',(np.where(F[...,None],A,B2)*255).clip(0,255).astype('u1'))
from PIL import Image,ImageDraw
import math
W,H=1350,960;P=Image.new('RGB',(W,H));d=ImageDraw.Draw(P);R=np.random.RandomState(5);K_=(44,36,34)
for y in range(H):t=min(1,y/470);d.line((0,y,W,y),fill=(int(104+126*t),int(146+42*t),int(176-52*t)))
for cx,cy,n in((250,150,5),(720,95,6),(1090,205,5)):   # long evening clouds
    for q in range(n):x=cx+(q-n/2)*62;h=26+14*math.sin(q*2.1);d.ellipse((x-80,cy-h,x+80,cy+h*.7),fill=(238,214,178))
    d.rectangle((cx-n*31-90,cy+12,cx+n*31+60,cy+40),fill=P.getpixel((5,int(cy+26))));d.line((cx-n*31-60,cy+12,cx+n*31+30,cy+12),fill=K_,width=4)
def hill(b,a,f,p,c,hat=None):
    Y=lambda x:b+a*math.sin(x/f+p)+a*.4*math.sin(x/f*2.3+p);d.polygon([(0,H)]+[(x,Y(x)) for x in range(0,W+9,9)]+[(W,H)],fill=c);d.line([(x,Y(x)) for x in range(0,W+9,9)],fill=K_,width=6)
    if hat:
        for x in range(0,W,hat):l=R.randint(24,70);d.line((x,Y(x)+8,x-l*.7,Y(x)+8+l),fill=tuple(int(v*.55) for v in c),width=4)
    return Y
hill(400,54,210,.4,(118,140,150),26);hill(470,34,170,2,(96,128,96),34);Y=hill(560,30,260,1,(112,140,70))
for k_ in range(-7,16):d.line((k_*95+330,585,k_*190-160,H),fill=(74,100,46),width=5)      # ploughed field
d.polygon([(560,H),(660,770),(610,690),(700,600),(742,598),(690,690),(790,775),(930,H)],fill=(206,176,120));d.line([(560,H),(660,770),(610,690),(700,600)],fill=K_,width=6);d.line([(930,H),(790,775),(690,690),(742,598)],fill=K_,width=6)
def house(x,y,w,h,roof,win):                                                    # the manor, seen from afar
    d.rectangle((x,y,x+w,y+h),fill=(224,200,160),outline=K_,width=5);d.polygon([(x-14,y),(x+w+14,y),(x+w-22,y-roof),(x+22,y-roof)],fill=(74,72,100),outline=K_);d.line([(x-14,y),(x+w+14,y),(x+w-22,y-roof),(x+22,y-roof),(x-14,y)],fill=K_,width=5)
    for q in range(1,4):d.line((x+4,y-roof*q/4,x+w-4,y-roof*q/4),fill=K_,width=2)
    for r_ in range(2):
        for q in range(win):a=x+w*(q+.5)/win;b=y+h*(.16+.46*r_);d.rectangle((a-9,b,a+9,b+h*.27),fill=(58,56,74),outline=K_,width=2)
house(850,440,250,140,62,6);house(800,490,74,92,46,2);house(1076,490,74,92,46,2)
for x in(905,1040):d.rectangle((x,346,x+24,394),fill=(170,84,60),outline=K_,width=4)
d.rectangle((962,520,990,580),fill=(104,54,34),outline=K_,width=3)
for x in range(30,560,64):b=760+18*math.sin(x/90);d.rectangle((x,b,x+18,b+92),fill=(214,192,150),outline=K_,width=4)   # white fence
for q in(18,52):d.line([(x,760+q+18*math.sin(x/90)) for x in range(20,560,9)],fill=K_,width=18);d.line([(x,760+q+18*math.sin(x/90)) for x in range(20,560,9)],fill=(214,192,150),width=11)
for x in range(960,W,56):                                                        # low stone wall
    for q in range(2):a=x+q*28;b=790+q*30+10*math.sin(x/120);d.rounded_rectangle((a,b,a+52,b+28),8,fill=((150,140,128),(168,156,138),(136,128,120))[(x//56+q)%3],outline=K_,width=4)
P.save('land.png')
