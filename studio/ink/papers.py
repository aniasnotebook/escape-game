"""The paper cards: each document is its own thing, seen from straight above so that the words, set by the game in either language, lie flat on it.
All places are given in hundredths of the card's width, x to the right, y down (the card is 100 wide, 167.5 high).
House rules: no round postmarks or rings, no folds that cross, no figures."""
import numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
import london
from london import *
from london import ARGS
K=.0024;X=lambda x:(x-50)*K;Y=lambda y:(83.75-y)*K;Q=16;os.makedirs(f'{WK}/pt',exist_ok=True)
FT=lambda s:ImageFont.truetype(f'{lib.R}/f/playfair.ttf',int(s*Q))
INK=(34,22,24)
class Pr:
    """a sheet to print on, in card places"""
    def __init__(s,x0,y0,x1,y1,col=(240,219,176),seed=1):
        s.b=(x0,y0,x1,y1);W,H=int((x1-x0)*Q),int((y1-y0)*Q);r=np.random.default_rng(seed)
        g=cv2.resize(cv2.GaussianBlur(r.standard_normal((H//8,W//8)).astype('f4'),(0,0),9),(W,H));g/=g.std();f=cv2.GaussianBlur(r.standard_normal((H,W)).astype('f4'),(0,0),1.2);f/=f.std()
        I=np.ones((H,W,3))*np.array(col)*(1+g*.020+f*.012)[...,None];s.i=Image.fromarray(I.clip(0,255).astype('u1'));s.d=ImageDraw.Draw(s.i)
    def p(s,x,y):return((x-s.b[0])*Q,(y-s.b[1])*Q)
    def rect(s,x0,y0,x1,y1,fill=None,line=None,w=.5):s.d.rectangle((*s.p(x0,y0),*s.p(x1,y1)),fill=fill,outline=line,width=int(w*Q))
    def ln(s,pts,c=INK,w=.4):s.d.line([s.p(*q) for q in pts],fill=c,width=max(1,int(w*Q)),joint='curve')
    def poly(s,pts,c):s.d.polygon([s.p(*q) for q in pts],fill=c)
    def splash(s,x,y,r,c):
        q=np.random.default_rng(int(x*9+y));s.poly([(x+math.cos(a)*r*k*1.25,y+math.sin(a)*r*k*.85) for a,k in zip(np.linspace(0,6.28,13)[:-1],q.uniform(.45,1.5,12))],c)
    def dot(s,x,y,r,c):a,b=s.p(x,y);s.d.ellipse((a-r*Q,b-r*Q,a+r*Q,b+r*Q),fill=c)
    def save(s,n):f=f'{WK}/pt/{n}.png';s.i.save(f);return f
def sheet_(pr,n,z=.002,ear=None,edge=.10,zig=0,rot=0,torn=()):
    """the sheet itself: cut by hand, one corner turned down if asked, real thickness"""
    f_=pr.save(n);x0,y0,x1,y1=pr.b;random.seed(len(n)*7+int(x1*3));P=[]
    def side(a,b,n_):
        for i in range(n_):
            t=i/n_;j=random.uniform(-edge,edge);x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t;P.append((x+(j if a[0]==b[0] else 0),y+(j if a[1]==b[1] else 0)))
    e=9 if ear else 0;tr=torn
    side((x0,y0),(x1,y0),18)
    if ear=='tr':P[:]=[q for q in P if q[0]<x1-e]+[(x1-e,y0)];side((x1,y0+e),(x1,y1),30)
    else:side((x1,y0),(x1,y1),30)
    if zig:
        n_=int((x1-x0)/3.0);w=(x1-x0)/n_
        for i in range(n_):P+=[(x1-i*w,y1),(x1-(i+.5)*w,y1-1.7)]
    elif ear=='br':P[:]=[q for q in P if q[1]<y1-e]+[(x1,y1-e)];side((x1-e,y1),(x0,y1),18)
    else:side((x1,y1),(x0,y1),18)
    side((x0,y1),(x0,y0),30)
    for cx,cy,k in tr:
        sx=1 if cx>50 else -1;sy=1 if cy>80 else -1;P[:]=[((q[0]-sx*max(0,k-(abs(q[0]-cx)+abs(q[1]-cy))*.9)*random.uniform(.5,.9)),(q[1]-sy*max(0,k-(abs(q[0]-cx)+abs(q[1]-cy))*.9)*random.uniform(.5,.9))) for q in P]
    def msh(pts,zz,flip=0):
        def f(bm):
            u=bm.loops.layers.uv.new('u');F=bm.faces.new([bm.verts.new((X(a),Y(b),0)) for a,b in pts]);F.normal_update()
            if F.normal.z<0:F.normal_flip()
            for l in F.loops:a,b=l.vert.co.x/K+50,83.75-l.vert.co.y/K;l[u].uv=((a-x0)/(x1-x0),1-(b-y0)/(y1-y0))
        o=mk(f,pic(f_,.95) if not flip else pbr((.50,.38,.21),rough=.95),(0,0,zz),(0,0,0),None,False);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.0011;m.offset=-1;return o
    msh(P,z)
    if ear=='tr':msh([(x1-e,y0),(x1,y0+e),(x1-e+.4,y0+e-.4)],z+.0024,1)
    if ear=='br':msh([(x1,y1-e),(x1-e,y1),(x1-e+.4,y1-e+.4)],z+.0024,1)
def B(x0,y0,x1,y1,h,m,z=0,bev=.0012,rot=0):return box(((x1-x0)*K,(y1-y0)*K,h),(X((x0+x1)/2),Y((y0+y1)/2),z+h/2),m,(0,0,rot),bev=bev)
def grp(x,y,z=0,rot=0,s=1):return empty((X(x),Y(y),z),(0,0,rot),s)
def shot(n):
    light((-.30,.34,.75),(0,0,0),.30,5.5,(1,.93,.82));light((.25,-.1,1.0),(0,-.05,0),.6,4.0,(1,.97,.92));cam((0,0,1.2),(0,0,0),144);out(n,low=0)
def base(surf='planks',k=1.4,felt=None):
    S(surf,k)
    if felt:vat(felt,.215,.385,0,0,0) if isinstance(felt,tuple) else 0
GREEN=(.012,.075,.045);RED=(.13,.012,.018);NAVY=(.012,.028,.090)
leather=lambda c:pbr(c,rough=.55)
def pencil(x0,y0,x1,y1,c,z=.006):
    a,b=Vector((X(x0),Y(y0),z)),Vector((X(x1),Y(y1),z));L=(b-a).length;e=empty((a+b)/2,(0,0,math.degrees(math.atan2(b.y-a.y,b.x-a.x))))
    r=.0042;cyl(r,L*.78,(-L*.06,0,0),pbr(c,rough=.5),(0,90,0),bev=.0003,v=6,par=e);cyl(r,L*.13,(L*.395,0,0),pbr((.72,.48,.22),rough=.8),(0,90,0),r2=.0016,bev=0,v=12,par=e);cyl(.0016,L*.04,(L*.48,0,0),pbr(c,rough=.7),(0,90,0),r2=.0002,bev=0,v=12,par=e);cyl(r*1.04,L*.045,(-L*.472,0,0),BR(),(0,90,0),bev=.0003,par=e)
def pen(x0,y0,x1,y1,z=.007):
    a,b=Vector((X(x0),Y(y0),z)),Vector((X(x1),Y(y1),z));L=(b-a).length;e=empty((a+b)/2,(0,0,math.degrees(math.atan2(b.y-a.y,b.x-a.x))))
    cyl(.0032,L*.76,(-L*.12,0,0),dark(),(0,90,0),r2=.0052,bev=.0005,par=e);cyl(.0056,L*.07,(L*.285,0,0),BR(),(0,90,0),bev=.0005,par=e)
    def f(bm):
        v=[bm.verts.new((x*L,y,0)) for x,y in((.31,-.0044),(.37,-.0056),(.43,-.0036),(.50,-.0003),(.50,.0003),(.43,.0036),(.37,.0056),(.31,.0044))];bm.faces.new(v)
    o=mk(f,steel(.3),(0,0,0),(0,0,0),e,False);o.modifiers.new('s','SOLIDIFY').thickness=.0012;box((L*.075,.0006,.0004),(L*.455,0,.0008),pbr((.01,.01,.01)),bev=0,par=e)
def envelope(x0,y0,x1,y1,col=(150,166,168),rot=0,z=.0005,stamp=1):
    p=Pr(x0,y0,x1,y1,col,5);m=((x0+x1)/2,y0+(y1-y0)*.55);dk=tuple(int(c*.45) for c in col);p.ln([(x0,y0),m,(x1,y0)],dk,.5)
    if stamp:p.rect(x1-15,y0+3,x1-4,y0+16,(226,214,180));p.rect(x1-14,y0+4,x1-5,y0+15,(150,44,34));p.rect(x1-12,y0+6,x1-7,y0+13,(226,214,180))
    e=grp((x0+x1)/2,(y0+y1)/2,z,rot);box(((x1-x0)*K,(y1-y0)*K,.0014),(0,0,0),pbr(tuple((c/255)**2.2 for c in col),rough=.95),bev=0,par=e);plane((x1-x0)*K,(y1-y0)*K,(0,0,.0009),pic(p.save(f'env{int(x0)}{int(y0)}'),.95),par=e)
def clipp(x,y,rot=0,z=.004):
    e=grp(x,y,z,rot);tube([(-.004,.010,0),(-.004,-.012,0),(-.002,-.015,0),(.002,-.015,0),(.004,-.012,0),(.004,.016,0),(.002,.019,0),(-.004,.019,0),(-.0065,.016,0),(-.0065,-.006,0)],.0007,steel(.3),e)
# ------------------------------------------------ the documents
def dp15():
    base();p=Pr(6,13,94,112)
    sheet_(p,'p15',ear='tr');pen(22,150,84,128)
    e=grp(38,132,.0,-14);w=oak();box((.072,.032,.010),(0,0,.012),w,bev=.003,par=e);cyl(.006,.012,(0,0,.022),dark(),bev=.001,par=e);box((.030,.013,.010),(0,0,.030),dark(),bev=.004,par=e);box((.084,.029,.003),(0,0,.004),pbr((.60,.20,.17),rough=.95),bev=.0005,par=e)
    shot('dp15')
def book(n,cov,rule=1,mar=0,ribbon=(.16,.005,.006),extra=None):
    base();B(1.5,8.5,98.5,166.3,.010,leather(cov),bev=.002);b=BR()
    for x in(1.2,90.8):
        for y in(8.2,158.6):B(x,y,x+8,y+8,.0112,b,bev=.0015)
    pg=pbr((.62,.50,.31),rough=.95)
    for i in range(4):B(4.2-i*.0,12.4,96.6-i*.5,164.2-i*.45,.0012,pg,.010+i*.0013,bev=0)
    p=Pr(4.5,12.6,94.8,162.6)
    if mar:p.ln([(5.9,12.6),(5.9,162.6)],(170,70,54),.25);p.ln([(93.6,12.6),(93.6,162.6)],(170,70,54),.25)
    p.ln([(6,20.5),(93.5,20.5)],(120,84,46),.35)
    if extra:extra(p)
    sheet_(p,n,z=.0166,edge=.05);B(88,157.5,91.2,167.4,.0008,pbr(ribbon,rough=.8),.0185,bev=0,rot=3)
def dm38():book('m38',(.115,.012,.020));pencil(26,6.2,88,4.6,(.50,.30,.03),.0045);shot('dm38')
def dl25():book('l25',(.012,.055,.036),1,1);pen(34,4.0,92,5.2,.006);shot('dl25')
def dt36():book('t36',(.012,.026,.075),0,0);pencil(28,5.4,90,4.2,(.02,.07,.22),.0045);shot('dt36')
def dm58():
    base('tabletop',1.4,);vat((.11,.012,.016),.232,.396,0,0,0);envelope(40,2.0,95,40,(150,164,160),-3,.017);p=Pr(4,13,96,164);R=(74,14,13)
    p.rect(6,19,94,36,R);p.rect(6,19,94,161,None,R,.55);p.ln([(6,46.5),(94,46.5)],R,.35)
    # an office stamp: a plain square one
    I=Image.new('RGBA',(26*Q,10*Q),(0,0,0,0));d=ImageDraw.Draw(I);c=(44,58,112,190);d.rectangle((4,4,26*Q-5,10*Q-5),outline=c,width=9);d.text((13*Q,4.6*Q),'ROUEN',font=FT(5),fill=c,anchor='mm');I=I.rotate(5,expand=True,resample=3);p.i.paste(I,tuple(int(v) for v in p.p(60.0,149.4)),I)
    sheet_(p,'m58',z=.022);shot('dm58')
def cutlery(x,y,rot,knife=0,z=.004):
    e=grp(x,y,z,rot,.68);s=steel(.25)
    box((.075,.0075,.003),(-.030,0,0),s,bev=.0014,par=e);box((.012,.012,.003),(-.066,0,0),s,bev=.0014,par=e)
    if knife:
        def f(bm):bm.faces.new([bm.verts.new(q) for q in((.006,-.006,0),(.068,-.006,0),(.076,.002,0),(.070,.0058,0),(.006,.0058,0))])
        o=mk(f,s,(0,0,.001),(0,0,0),e,False);o.modifiers.new('s','SOLIDIFY').thickness=.0018
    else:
        box((.022,.005,.003),(.018,0,0),s,bev=.0014,par=e);box((.016,.018,.003),(.034,0,0),s,bev=.0014,par=e);[box((.034,.0027,.0026),(.056,(i-1.5)*.0050,0),s,bev=.0008,par=e) for i in range(4)]
def dm63():
    base('tabletop',1.4);vat((.13,.013,.018),.236,.40,0,0,0);cutlery(56,5.2,1,0,.018);cutlery(56,12.4,1,1,.018);p=Pr(4,17.5,96,117.5);p.rect(6.5,20,93.5,115,None,(120,84,46),.3);sheet_(p,'m63',z=.022,ear='br');shot('dm63')
def train_(p,y,c,cream):
    """an old engraving of the night train: carriages, then the engine, seen from the side"""
    def wheel(x,r):p.dot(x,y-r,r,c)
    p.ln([(8,y+.4),(92,y+.4)],c,.7);[p.rect(x,y+.8,x+2.2,y+1.7,c) for x in np.arange(9,91,4)]
    for x in(9,31.5):
        p.rect(x,y-13,x+21,y-3,c);p.poly([(x-.4,y-13),(x+1.4,y-14.8),(x+19.6,y-14.8),(x+21.4,y-13)],c)
        for i in range(5):p.rect(x+1.6+i*3.9,y-11.4,x+4.2+i*3.9,y-7.6,cream)
        p.ln([(x+1,y-6),(x+20,y-6)],cream,.25);[wheel(x+q,1.7) for q in(3.4,7.4,13.6,17.6)]
    p.ln([(29,y-3.6),(33,y-3.6)],c,.7);p.ln([(52,y-3.6),(56,y-3.6)],c,.7)
    p.rect(54,y-11,62.5,y-3,c);[wheel(q,1.6) for q in(56.4,60.2)];p.ln([(62,y-3.6),(65,y-3.6)],c,.8)
    p.rect(64,y-14.6,71,y-3,c);p.rect(63.2,y-15.6,72,y-14.4,c);p.rect(65.8,y-13,69.4,y-9.2,cream);p.rect(70,y-11.2,87,y-4.6,c);p.rect(83.2,y-15.4,85.4,y-11,c);p.rect(82.4,y-16.4,86.2,y-15.2,c);p.rect(75.4,y-12.8,78.2,y-11,c)
    for q in(74,78.8):p.ln([(q+2.2,y-11.2),(q+2.2,y-4.6)],cream,.25)
    [wheel(q,2.5) for q in(68,74,80)];wheel(86,1.6);p.ln([(68,y-2.5),(80,y-2.5)],cream,.45);p.poly([(87,y-4.4),(91,y-.2),(86.6,y-.2)],c)
    p.poly([(84,y-17.4),(80,y-18),(74,y-17.8),(67,y-19),(60,y-19.6),(63,y-21),(66,y-21.6),(70,y-22.6),(74,y-21.8),(77,y-22.2),(80,y-20.8),(83,y-20.4),(85.6,y-18.6)],(198,180,142))
def dt17():
    base('rosewood_veneer1',1.4);b=BR();p=Pr(5,14,95,163);N=(8,26,46);p.rect(7.5,19,92.5,36,N);p.rect(7.5,16.5,92.5,160.5,None,N,.5);p.ln([(7.5,132),(92.5,132)],N,.5);train_(p,157.5,N,(240,219,176));sheet_(p,'t17',z=.004,edge=0)
    for a in((2,11.5,98,15.0),(2,162,98,165.5),(2,11.5,5.6,165.5),(94.4,11.5,98,165.5)):B(*a,.010,oak(),bev=.002)
    for x in(3.8,96.2):
        for y in(13.2,163.8):B(x-1.8,y-1.7,x+1.8,y+1.7,.0108,b,bev=.0008);cyl(.0042,.003,(X(x),Y(y),.0115),steel(.3),bev=.0006);box((.0066,.0009,.0006),(X(x),Y(y),.0132),pbr((.01,.01,.01)),(0,0,35+x),bev=0)
    shot('dt17')
def dt28():
    base('rosewood_veneer1',1.4);B(2,8,98,166,.006,oak(),bev=.002);p=Pr(4.6,13.5,95.4,163.5);p.ln([(7,30.6),(93,30.6)],(8,26,46),.5);sheet_(p,'t28',z=.0085)
    b=BR();B(36,5.0,66,14.5,.0040,b,.0085,bev=.0015);B(39,9.6,63,12.6,.0050,b,.010,bev=.002);B(43,2.6,59,7.4,.0040,b,.009,bev=.0018)
    for x in(40.5,61.5):cyl(.0024,.0016,(X(x),Y(7.4),.0135),steel(.3),bev=.0004)
    shot('dt28')
def dt31():
    """the loader's book: a pencil, and a luggage label with its string"""
    base('tabletop',1.4);vat((.014,.034,.10),.236,.40,0,0,0);
    e=grp(77,9.5,.017,-7);cd=pbr((.80,.56,.24),rough=.95);box((.070,.036,.0022),(0,0,0),cd,bev=.001,par=e);box((.060,.026,.0004),(.002,0,.0013),pbr((.93,.86,.66),rough=.95),bev=0,par=e);cyl(.0052,.0030,(-.028,0,.0004),pbr((.42,.05,.03),rough=.9),par=e);cyl(.0022,.0034,(-.028,0,.0006),pbr((.02,.02,.04),rough=1),par=e);[box((.034-.010*k,.0016,.0003),(.010-.004*k,.006-.007*k,.0017),pbr((.02,.02,.04),rough=1),bev=0,par=e) for k in range(3)]
    tube([(-.028,0,.003),(-.040,.006,.006),(-.056,.002,.004),(-.066,-.008,.003),(-.054,-.012,.003),(-.040,-.006,.005),(-.028,0,.003)],.0011,pbr((.88,.80,.60),rough=.9),e)
    pencil(20,6.6,50,8.6,(.60,.05,.03),.022)
    p=Pr(5,16,95,164.5);N=(8,26,46);p.rect(7.5,19,92.5,36,N);p.rect(7.5,19,92.5,161,None,N,.5);sheet_(p,'t31',z=.024,zig=1);shot('dt31')
def dl12():
    reset(800,1000,72,hs=.12);plane(4,4,(0,0,0),aged('brick2',.55,(.40,.21,.17),0,.12,.6,.8,shift=False));p=Pr(5,13,95,163,(226,208,166),3);p.rect(7.5,16,92.5,160,None,INK,.7);p.rect(9,17.5,91,158.5,None,INK,.25)
    sheet_(p,'l12',z=.0026,edge=.22,torn=((95,163,9),(5,163,5),(95,13,5)));[(cyl(.0042,.0034,(X(x),Y(y),.0045),IRON(),r2=.0026,bev=.0004)) for x,y in((28,15.0),(88,21),(9.5,153),(82,160.2))];shot('dl12')
def dl17():
    base();vat(GREEN,.236,.40,0,0,0);p=Pr(5,13,95,163.5);R=(104,40,28);p.rect(7.5,20,92.5,160.5,None,R,.5);p.rect(9.2,21.7,90.8,158.8,None,R,.25);sheet_(p,'l17',z=.022,ear='tr')
    x,y=76,135;r=pbr((.13,.004,.006),rough=.6)
    for q in(-1,1):
        def f(bm):bm.faces.new([bm.verts.new((a*K,-c*K,0)) for a,c in((-3,0),(3,0),(3,24),(0,21),(-3,24))])
        o=mk(f,r,(X(x+q*3),Y(y),.0235+q*.0008),(0,0,q*13),None,False);o.modifiers.new('s','SOLIDIFY').thickness=.0008
    random.seed(3);w=pbr((.17,.004,.006),rough=.42)
    def g(bm):
        A=[(D(t),10.9+.55*math.sin(D(t)*2+1)+.55*math.sin(D(t)*7)+.30*math.sin(D(t)*11+2)) for t in range(0,360,6)];F=bm.faces.new([bm.verts.new((r_*K*math.cos(a),r_*K*math.sin(a),0)) for a,r_ in A]);e=bmesh.ops.extrude_face_region(bm,geom=[F])['geom'];bmesh.ops.translate(bm,vec=(0,0,.005),verts=[v for v in e if isinstance(v,bmesh.types.BMVert)]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    o=mk(g,w,(X(x),Y(y),.0245),(0,0,0),None);m=o.modifiers.new('b','BEVEL');m.width=.0022;m.segments=3;m.limit_method='ANGLE'
    cyl(7.4*K,.0010,(X(x),Y(y),.0298),pbr((.11,.003,.005),rough=.5),bev=.0004);text('P',.021,(X(x),Y(y),.0306),pbr((.42,.03,.03),rough=.5),(0,0,0),.0006);shot('dl17')
def dl45():
    base('planks');B(2,7,98,150,.004,pbr((.012,.060,.040),rough=.9),bev=.001);lt=leather((.10,.030,.014))
    for x0,y0,x1,y1 in((0.8,5.8,99.2,12.2),):B(x0,y0,x1,y1,.0062,lt,bev=.0012);[box((.0006*4,.0006,.0004),(X(q),Y(10.9),.0064),pbr((.62,.40,.16)),bev=0) for q in np.arange(3,98,2.2)]
    p=Pr(6,14.5,94,117,(226,206,162),4);sheet_(p,'l45',z=.0056,ear='br');pencil(80,96,24,108,(.20,.005,.007),.0105);shot('dl45')
def dl62():
    base('planks');envelope(20,86,92,132,(168,150,110),5,.001,1);clipp(12,96,28);pen(12,17,80,21,.006);shot('dl62')
if __name__=='__main__':globals()[ARGS[0]]()
