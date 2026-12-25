from real import *
def rug(p='rug.png',W=900,H=1560):
    from PIL import Image,ImageDraw
    import numpy as np,cv2
    S=2;I=Image.new('RGB',(W*S,H*S),(74,20,34));d=ImageDraw.Draw(I);c1,c2,c3,c4,c5=(74,20,34),(176,66,78),(214,130,118),(50,14,30),(196,86,96)
    R=lambda k,f:d.rectangle((k*S,k*S,(W-k)*S-1,(H-k)*S-1),fill=f)
    R(34,c4);R(40,c2);R(58,c4);R(62,c1)
    def poly(cx,cy,r,f,k=.42):
        d.polygon([(S*(cx+x*r),S*(cy+y*r)) for x,y in((-k,-1),(k,-1),(k,-k),(1,-k),(1,k),(k,k),(k,1),(-k,1),(-k,k),(-1,k),(-1,-k),(-k,-k))],fill=f)
    def hexa(cx,cy,r,f):d.polygon([(S*(cx+x*r),S*(cy+y*r)) for x,y in((-.5,-.9),(.5,-.9),(1,0),(.5,.9),(-.5,.9),(-1,0))],fill=f)
    def diam(cx,cy,r,f):d.polygon([(S*cx,S*(cy-r)),(S*(cx+r),S*cy),(S*cx,S*(cy+r)),(S*(cx-r),S*cy)],fill=f)
    def side(k,step,fn):
        n=round((W-2*k)/step);[fn(k+(i)*(W-2*k)/n,y) for i in range(n+1) for y in(k,H-k)];n=round((H-2*k)/step);[fn(x,k+i*(H-2*k)/n) for i in range(1,n) for x in(k,W-k)]
    side(49,18,lambda x,y:d.rectangle(((x-5)*S,(y-5)*S,(x+5)*S,(y+5)*S),fill=c1))
    side(104,78,lambda x,y:(hexa(x,y,32,c3),hexa(x,y,27,c1),hexa(x,y,20,c5),hexa(x,y,11,c4),hexa(x,y,5,c3)))
    n=round((W-208)/78);[diam(104+(i+.5)*(W-208)/n,y,8,c2) for i in range(n) for y in(104,H-104)];n=round((H-208)/78);[diam(x,104+(i+.5)*(H-208)/n,8,c2) for i in range(n) for x in(104,W-104)]
    R(146,c4);R(150,c3);R(156,c4);R(159,c2);side(170,22,lambda x,y:diam(x,y,8,c4));R(182,c4);R(186,c3);R(190,c4);R(194,(186,92,104))
    # field: fine lattice of small lozenges, corner blocks
    for j,y in enumerate(range(236,H-220,44)):
        for i,x in enumerate(range(238 if j%2 else 262,W-220,48)):
            if 230<x<W-230:diam(x,y,8,(140,44,62));diam(x,y,3,c3)
    for sx in(0,1):
        for sy in(0,1):
            f=lambda x,y:((W-x if sx else x)*S,(H-y if sy else y)*S)
            for k in range(7):
                q=112-k*16;d.polygon([f(196,196),f(196+q,196),f(196+q,196+16),f(196+q-16,212),f(212,196+q-16),f(212,196+q),f(196,196+q)],fill=(c4,c3,c1,c5)[k%4]) if q>16 else None
    a=np.array(I.resize((W,H),1)).astype('f4');r=np.random.default_rng(2);yy,xx=np.mgrid[0:H,0:W]
    ox=cv2.GaussianBlur(r.standard_normal((H,W)).astype('f4'),(0,0),5)*9;oy=cv2.GaussianBlur(r.standard_normal((H,W)).astype('f4'),(0,0),5)*9;a=cv2.remap(a,(xx+ox).astype('f4'),(yy+oy).astype('f4'),1,borderMode=1)
    z=lambda s:(lambda g:g/g.std())(cv2.GaussianBlur(r.standard_normal((H,W)).astype('f4'),(0,0),s))
    a*=(1+.10*z(.8)+.06*z(3)+.09*z(60)+.05*np.sin(yy*2.1))[...,None];g=a.mean(2,keepdims=True);w=np.clip(z(40)*.12+.10,0,.4)[...,None];a=a*(1-w)+(g*.6+70)*w;Image.fromarray(a.clip(0,255).astype('u1')).save(p)
PZ=-.006
def parquet(w,d,m,L=.60,B=.12):
    c=s=math.cos(D(45))
    for a in range(-60,61):
        for b in range(-9,10):
            for r,cx,cy in((0,L/2,B/2),(90,2*L-B/2,L/2)):
                X=a*B+b*L+cx;Y=a*B-b*L+cy;x,y=X*c-Y*s,X*s+Y*c
                if abs(x)<w/2 and abs(y)<d/2:box((L*.994,B*.975,.012),(x,y,PZ+random.uniform(-.0006,.0006)),m,(0,0,45+r),bev=.0014)
