from real import *
def crate(W=.5):
    G=aged('old_wood_floor',.55,(1.5,1.32,1.12),.30,.55,.8,.8,(.62,.52,.40),chips=.55,bump=2,rot=90,cs=55,ct=.655);T=aged('dark_wood',.5,(1.55,1.5,1.5),.22,.6,.8,.8,(.62,.5,.38),chips=.5,sat=.22,rot=90,cs=55,ct=.66)
    box((W*.94,)*3,(0,0,W/2),pbr((.02,.015,.01),rough=1));n=9;random.seed(3);ink=worn_paint((.035,.025,.025))
    def face(par,brace,word=None,wsz=.1,wrot=0):
        w=W/n
        for i in range(n):board=box((W*.98,w*.955,.014),(-W/2+w*(i+.5),0,-.012+random.uniform(-.0015,.0015)),random.choice((G,T)),(0,0,90),bev=.0025,par=par)
        f=.062
        for y in(-1,1):box((W*1.0,f,.022),(0,y*(W-f)/2,.004),G,bev=.003,par=par)
        for x in(-1,1):box((W-2*f-.002,f*.9,.020),(x*(W-f*.9)/2,0,.004),T,(0,0,90),bev=.003,par=par)
        q=W-2*f
        if brace:box((q*1.30,.036,.012),(0,0,.001),T,(0,0,45*brace),bev=.003,par=par)
        for x in(-1,1):
            for y in(-1,1):
                for k in(.25,.75):cyl(.0042,.003,(x*(W/2-f*k),y*(W/2-f*.5),.0158),pbr((.10,.075,.06),.7,.5),par=par,v=12)
        if word:text(word,wsz,(0,-.005,.0078),ink,(0,0,wrot),.0002,font=FONT,par=par)
    face(empty((0,-W/2,W/2),(90,0,0)),1,'FRAGILE',.088);face(empty((W/2,0,W/2),(90,0,90)),-1);face(empty((0,0,W),(0,0,0)),1,'FRAGILE',.088)
    # shipping label
    e=empty((W/2+.0095,0,W*.47),(90,0,90));box((.20,.24,.001),(0,0,0),aged('linen2',.4,(.72,.09,.07),0,0,.3,.8,chips=.9,chipcol=(.35,.3,.25)),(0,0,-6),bev=0,par=e);c=pbr((.92,.86,.72),rough=.8);[text(t,z,(x,y,.0012),c,(0,0,-6),.0002,font=FONT,par=e) for t,z,x,y in(('HARBOUR',.042,.002,.055),('No 7',.07,-.004,-.002),('NEW YORK',.032,-.008,-.062))]
import os
FONT=next(f for f in('oswald','archivo','bitter','playfair') if os.path.exists(f'{R}/f/{f}.ttf'))
def s22():
    reset(hs=.8);crate();light((-.6,-1.2,2.0),(0,0,.25),.8,46,(1,.95,.88));light((1.8,-.6,.9),(0,0,.25),.9,16,(.92,.94,1));cam((1.22,-1.55,1.42),(0,0,.17),59);shot('s22',alpha=True)
def fluted(x,z0,z1,y,w,m):
    box((z1-z0,w,.05),(x,y,(z0+z1)/2),m,(90,90,0),bev=.003)
    for i in range(4):cyl(w*.085,z1-z0-.10,(x+(i-1.5)*w*.21,y-.026,(z0+z1)/2),m,v=16)
def s58():
    reset(hs=.05);W=aged('wood_table_worn',.55,(2.0,1.45,1.0),.08,.35,.8,.5,(.72,.50,.30),coat=.12);Dk=aged('dark_wood',.5,(1.0,.85,.68),.08,.35,.8,.5,(.72,.50,.30),coat=.12,sat=.85);g=aged('metal_plate',.2,(1.6,1.05,.42),.05,.3,.8,.32,(1,.84,.5));g.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.9
    box((5,.1,3.4),(0,.32,1.5),aged('dark_paneled_wood',1.6,(.8,.55,.4),0,0,.4));box((2.1,.03,2.6),(0,.30,1.2),pbr((.012,.008,.005),rough=1))
    BK=[aged('brown_leather',.3,t,.25,.7,.8,.6,(.7,.55,.35)) for t in((1.5,1.3,1.0),(2.2,1.9,1.5),(.55,.8,.6),(1.2,.6,.45))]
    H=2.20;X=(-.80,0,.80)
    for x in X:
        fluted(x,.66,1.86,-.05,.14,W);box((.17,.09,.05),(x,-.04,.64),W,bev=.008);box((.17,.08,.62),(x,-.03,.30),Dk,bev=.006);box((.10,.012,.46),(x,-.075,.31),W,bev=.005)
        box((.17,.10,.03),(x,-.045,1.87),W,bev=.008);box((.15,.10,.15),(x,-.045,1.955),Dk,bev=.012);[cyl(.011,.13-.012*abs(k),(x+k*.021,-.10,1.955+.005*abs(k)),W,(-7,0,0),r2=.014,bev=.002) for k in range(-3,4)];box((.19,.13,.03),(x,-.05,2.045),W,bev=.008)
    for d,z,y in((.10,2.085,-.02),(.14,2.10,-.03),(.02,2.12,0)):pass
    for w_,d_,h_,z_ in((1.80,.14,.05,2.085),(1.84,.18,.022,2.12),(1.86,.24,.03,2.19),(1.92,.30,.028,2.222),(1.96,.34,.018,2.247)):box((w_,d_,h_),(0,-.02,z_),W,bev=.007)
    for i in range(46):box((.021,.05,.036),(-.90+i*.04,-.115,2.155),W,bev=.002)
    box((1.8,.09,.05),(0,-.02,2.15),Dk);box((1.86,.16,.09),(0,-.02,-.01),Dk,bev=.012);box((1.84,.13,.03),(0,-.02,.05),W,bev=.008);box((1.80,.11,.035),(0,-.03,.615),W,bev=.008)
    for s in(-1,1):
        cx=s*.40;w=.66;z0,z1=.66,2.05;zc=(z0+z1)/2;h=z1-z0
        for q in(-1,1):box((h,.085,.04),(cx+q*(w/2-.0425),-.02,zc),W,(90,90,0),bev=.006)
        for z in(z0+.045,z1-.045):box((w-.17,.09,.04),(cx,-.02,z),W,bev=.006)
        iw,ih=w-.17,h-.18
        for q in(-1,1):box((.010,.014,ih),(cx+q*iw/2,-.043,zc),g,bev=.003);box((iw,.014,.010),(cx,-.043,zc+q*ih/2),g,bev=.003)
        bw=g;st=.036
        for d in(-1,1):
            k=-iw-ih
            while k<iw+ih:
                # line x' = t, z' = d*t + k clipped to the opening
                a=[t for t in(-iw/2,iw/2)];p=sorted([max(-iw/2,min(iw/2,(z-k)/d)) for z in(-ih/2,ih/2)]);A,B=max(a[0],p[0]),min(a[1],p[1])
                if B-A>.004:cyl(.0014,(B-A)*2**.5,(cx+(A+B)/2,-.018,zc+d*(A+B)/2+k),bw,(0,45*d,0) if d>0 else (0,-45,0),v=6)
                k+=st
        random.seed(5+s)
        for i in range(4):
            z=z0+.095+i*(ih/4);box((iw+.06,.20,.016),(cx,.11,z),W,bev=.003);x=cx-iw/2+(.0 if random.random()<.6 else .12);x1=cx+iw/2-random.choice((0,.0,.10,.16))
            while x<x1-.02:
                t=random.uniform(.020,.034);hh=.225*random.uniform(.80,1);col=random.choice(BK);box((t*.96,.13,hh),(x+t/2,.12,z+.008+hh/2),col,(0,random.choice((0,0,0,0,2)),0),bev=.005);[box((t*.97,.132,.0035),(x+t/2,.1195,z+hh*u),g,bev=0) for u in(.18,.26,.78,.86)];x+=t
        for a in(-1,1):
            for c in(-1,1):
                ox,oz=cx+a*iw/2,zc+c*ih/2
                for r_,dx,dz in((.022,.030,.0),(.022,0,.030),(.013,.060,.004),(.013,.004,.060),(.012,.022,.022)):ring(r_,.0034,(ox-a*dx,-.052,oz-c*dz),g,(90,0,0))
                ball(.009,(ox,-.054,oz),g)
        ex=cx-s*(w/2-.0425);box((.022,.006,.075),(ex,-.044,1.33),g,bev=.003);[ring(.013,.004,(ex,-.047,1.33+u),g,(90,0,0)) for u in(-.045,.045)];cyl(.0045,.004,(ex,-.049,1.335),pbr((.01,.01,.01)),(90,0,0));box((.004,.004,.014),(ex,-.049,1.325),pbr((.01,.01,.01)),bev=0)
        # drawer
        box((w-.02,.06,.44),(cx,-.02,.33),Dk,bev=.005)
        for k,(ww,hh,y,m) in enumerate(((.56,.36,-.052,W),(.50,.30,-.047,Dk),(.44,.24,-.056,W))):
            if k==0:
                for q in(-1,1):box((ww,.018,.022),(cx,y,.33+q*hh/2),m,bev=.006);box((.022,.018,hh),(cx+q*ww/2,y,.33),m,bev=.006)
            else:box((ww,.016,hh),(cx,y,.33),m,bev=.007)
        c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=.0045;c.bevel_resolution=5;sp=c.splines.new('BEZIER');P=((-.05,0,.02),(-.036,-.03,-.012),(0,-.034,-.024),(.036,-.03,-.012),(.05,0,.02));sp.bezier_points.add(4)
        for q,p in zip(sp.bezier_points,P):q.co=p;q.handle_left_type=q.handle_right_type='AUTO'
        o=bpy.data.objects.new('l',c);lib.sc.collection.objects.link(o);put(o,(cx,-.068,.335),(0,0,0),g);[(cyl(.013,.008,(cx+q*.05,-.068,.355),g,(90,0,0),bev=.002),ball(.006,(cx+q*.05,-.074,.355),g)) for q in(-1,1)]
    light((-.35,-3.2,2.7),(0,0,1.45),.9,150,(1,.84,.62));light((.9,-2.2,1.0),(0,0,.9),1.2,30,(1,.80,.58));[light((q*.4,.03,1.98),(q*.4,.10,1.2),.3,1.6,(1,.86,.6)) for q in(-1,1)];cam((0,-6,1.22),(0,0,1.20),70);shot('s58')
def limb_leaf(x,z,m,s):
    for i in range(3):ball(.013,(x+s*i*.008,-.098,z-.006+i*.011),m,(.7,.6,1.5))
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
    side(104,78,lambda x,y:diam(x,y,25,c5))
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
def s11():
    rug('/home/user/enquetes/work/rug.png');reset(hs=.05);M=aged('dark_wood',.62,(2.6,2.1,1.5),.45,.3,.8,.42,(.8,.55,.3),coat=.1,sat=.62,rot=90);plane(8,8,(0,0,-.0145),pbr((.01,.006,.004)));parquet(3.4,4.2,M)
    w,h=1.16,2.0;m=pic('/home/user/enquetes/work/rug.png',.95);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Sheen Weight'].default_value=.15;b.inputs['Specular IOR Level'].default_value=.1;box((w,h,.012),(0,0,.006),pbr((.10,.02,.04),rough=1),bev=.004);plane(w-.004,h-.004,(0,0,.0127),m)
    fr=pbr((.62,.50,.34),rough=1);random.seed(1);c=bpy.data.curves.new('f','CURVE');c.dimensions='3D';c.bevel_depth=.0016;c.bevel_resolution=1
    for s in(-1,1):
        for i in range(210):
            x=-w/2+i*w/209;sp=c.splines.new('POLY');sp.points.add(2);y=s*h/2;l=random.uniform(.045,.065);dx=random.uniform(-.012,.012)
            for q,p in zip(sp.points,((x,y-s*.004,.008),(x+dx*.4,y+s*l*.5,.007),(x+dx,y+s*l,.002))):q.co=(*p,1)
    o=bpy.data.objects.new('f',c);lib.sc.collection.objects.link(o);o.data.materials.append(fr)
    l=light((.15,-.5,2.6),(.0,-.1,0),.35,210,(1,.86,.68),'SPOT');l.data.spot_size=D(78);l.data.spot_blend=.9;light((-2,1.5,1.4),(0,0,0),1,8,(.7,.75,1));cam((0,-1.7,3.3),(0,.05,0),50);shot('s11')
globals()[sys.argv[1]]()
