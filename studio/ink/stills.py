import sys
from rooms import *
from lib import *
import lib
def S(surf='dark_wood',lay=.6,s=1,hs=.12,tint=None,back=None):
    back=back or {'m':(.05,.17,.21),'t':(.05,.10,.24),'l':(.07,.18,.13),'p':(.14,.09,.24)}.get(sys._getframe(1).f_code.co_name[0],(.08,.10,.14))
    reset(800,1000,72,hs=hs);still(surf,lay,back,tint)
def C(loc,at,lens=50,fs=0):cam(loc,at,lens,fs)
def velvet(col,w=.5,d=.4,z=.008,rot=6,cloth='velour_velvet',trim=None):
    """a real cloth: soft creases that the pen can follow, a stitched border, a hem that is not ruler-straight"""
    from mathutils import noise
    e=empty((0,0,0),(0,0,rot));m=tex(cloth,.25,tint=col,rough=.9,sheen=.7) if cloth!='plain' else pbr(col,rough=.95);U,V=150,120;q=(w*13.7+d*7.1)%9
    F=[(-.42*w,-.30*d,.9,.0052),(.40*w,-.34*d,2.25,.0056),(.44*w,.22*d,.55,.0046),(-.40*w,.36*d,2.6,.0048)]
    def hgt(x,y):
        h=0
        for a,b,t,k in F:
            u=(x-a)*math.cos(t)+(y-b)*math.sin(t);v=-(x-a)*math.sin(t)+(y-b)*math.cos(t);v+=.010*math.sin(u*22+t);g=math.exp(-(u/.085)**2)
            for o,f in((0,1),(.024,.6)):h+=k*f*g*math.exp(-((v-o-abs(u)*.12)/.0052)**2)
        r=min(1,math.hypot(x,y)/(.30*min(w,d)));return .005+h*r**3+.0012*r*noise.noise(Vector((x*9,y*9,q)))
    def edge(x,y):return x+.0045*math.sin(y*31+q)*(abs(x)/(w/2))**6,y+.0045*math.sin(x*27+q)*(abs(y)/(d/2))**6
    def f(bm):
        g=[]
        for b in range(V+1):
            r=[]
            for a in range(U+1):x=(a/U-.5)*w;y=(b/V-.5)*d;h=hgt(x,y);x,y=edge(x,y);r.append(bm.verts.new((x,y,h+z-.006)))
            g.append(r)
        for a,b in zip(g,g[1:]):
            for i in range(U):bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    o=mk(f,m,(0,0,0),(0,0,0),e);k=o.modifiers.new('s','SOLIDIFY');k.thickness=.004;k.offset=-1
    t=pbr(trim or tuple(min(1,c*1.5+.10) for c in (.62,.42,.12)),rough=.7)
    for i0,wd in((.018,.0045),(.027,.0015)):
        def b_(bm):
            for ax in(0,1):
                for sg in(-1,1):
                    L=(d if ax==0 else w)/2-i0;c=((w if ax==0 else d)/2-i0)*sg;P=[]
                    for n in range(91):
                        s_=(n/90*2-1)*L;row=[]
                        for q_ in(-wd/2,wd/2):x,y=(c+q_,s_) if ax==0 else (s_,c+q_);h=hgt(x,y);x,y=edge(x,y);row.append(bm.verts.new((x,y,h+z-.0052)))
                        P.append(row)
                    for a,b in zip(P,P[1:]):bm.faces.new((a[0],a[1],b[1],b[0]))
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        mk(b_,t,(0,0,0),(0,0,0),e)
    return e
def bowler(loc,s=1,band=(.36,.012,.02)):
    e=empty(loc,(0,0,0),s);m=pbr((.016,.015,.024),rough=.55);cyl(.150,.012,(0,0,.010),m,bev=.005,par=e);o=ball(.094,(0,0,.030),m,(1,1.08,1.06),e);cyl(.0965,.026,(0,0,.028),pbr(band,rough=.6),par=e).scale=(1,1.08,1);return e
def candle(loc,s=1,h=.16,lit=2,rot=(0,0,0)):
    e=empty(loc,rot,s);b=brass(.25);cyl(.062,.008,(0,0,.006),b,r2=.07,bev=.002,par=e);cyl(.02,.03,(0,0,.022),b,r2=.024,bev=.002,par=e);ring(.022,.005,(.082,0,.016),b,(90,0,0),par=e);cyl(.014,h,(0,0,.03+h/2),pbr((.92,.84,.66),rough=.5),bev=.003,par=e);cyl(.0015,.014,(0,0,.036+h),pbr((.02,.02,.02)),par=e)
    for a,l in((0,.05),(2.2,.03),(4,.04)):cyl(.004,l,(.0125*math.cos(a),.0125*math.sin(a),.03+h-l/2),pbr((.92,.84,.66),rough=.5),par=e)
    if lit:flame((loc[0],loc[1],loc[2]+(.064+h)*s),1.5*s,lit)
    return e
@star
def drums(e,n,dx,r_,z=0,y=0,start=0):
    # code wheels: brass drums lying on their side behind a plate, one figure showing
    c=pbr((.93,.85,.66),rough=.5);k=pbr((.05,.03,.02));b=brass(.2);w=dx*.74;box((n*dx+.35*dx,r_*.5,r_*2.5),(0,y+r_*.25,z),b,bev=.004,par=e)
    for i in range(n):
        x=(i-(n-1)/2)*dx;cyl(r_,w,(x,y,z),c,(0,90,0),bev=.002,par=e)
        for q in(-1,1):cyl(r_*1.04,w*.10,(x+q*w*.5,y,z),b,(0,90,0),par=e)
        for t,a in((start,0),((start+1)%10,36),((start+9)%10,-36)):A=math.radians(a);text(str(t),r_*.95,(x,y-(r_+.0004)*math.cos(A),z+(r_+.0004)*math.sin(A)),k,(90-a,0,0),.0003,par=e)
def mag(loc,rot,s=1,col=(.93,.97,1)):
    e=empty(loc,rot,s);b=brass();ring(.05,.005,(0,0,.006),b,par=e);cyl(.049,.003,(0,0,.006),thin(col) if col[1]>.5 else pbr((.70,.02,.03),rough=.12),par=e);cyl(.007,.03,(.066,0,.006),b,(0,90,0),par=e);cyl(.009,.1,(.13,0,.009),wal(),(0,90,0),r2=.012,bev=.003,par=e);return e
def ball_glass(r,loc):return ball(r,loc,pbr((1,1,1),0,0,1,1.5))
def cog(r,loc,n):
    e=empty(loc,(90,0,0));b=brass(.2);ring(r*.84,r*.1,(0,0,0),b,par=e);cyl(r*.2,.012,(0,0,0),b,par=e)
    for i in range(n):a=i*2*math.pi/n;box((r*.16,r*.11,.007),(math.cos(a)*r*.98,math.sin(a)*r*.98,0),b,(0,0,math.degrees(a)),bev=0,par=e)
    for i in range(5):a=i*2*math.pi/5;box((r*.75,r*.1,.005),(math.cos(a)*r*.45,math.sin(a)*r*.45,0),b,(0,0,math.degrees(a)),bev=0,par=e)
def sapph(r,loc,rot=(12,8,0)):return gem(r,loc,rot,pbr((.16,.38,1),0,0,.88,2.2,coat=1))
def oakfloor(z):
    """the living room's herringbone floor, one plank at a time"""
    def parquet(w,d,m,L,B):
        c=math.cos(D(45))
        for a in range(-80,81):
            for b in range(-14,15):
                for r,cx,cy in((0,L/2,B/2),(90,2*L-B/2,L/2)):
                    X=a*B+b*L+cx;Y=a*B-b*L+cy;x,y=X*c-Y*c,X*c+Y*c
                    if abs(x)<w/2 and abs(y)<d/2:box((L*.994,B*.975,.012),(x,y,random.uniform(-.0006,.0006)),m,(0,0,45+r),bev=.0014)
    old=set(bpy.data.objects);parquet(5.2,6.4,aged('dark_wood',.62,(2.3,1.85,1.3),.40,.3,.8,.34,(.8,.55,.3),coat=.18,sat=.62,rot=90),L=.42,B=.084)
    for o in set(bpy.data.objects)-old:
        if o.parent is None:o.location.z+=z
def redcarpet(z):
    m=pic('/home/user/enquetes/work/carpC.png',.95);m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.1;plane(2.3,2.8,(0,.1,z),m);plane(8,8,(0,0,z-.004),pbr((.05,.008,.012)))
def boards(z):
    """the attic floor: long boards, staggered joints"""
    m=aged('dark_wood',.62,(2.0,1.5,1.0),.22,.3,.8,.34,(.8,.55,.3),coat=.18,sat=.75);B=.19
    plane(6,7,(0,0,z-.02),pbr((.01,.006,.004)))
    for i in range(-14,15):
        for k in range(-3,4):box((B*.965,1.29,.02),(i*B+.05,k*1.3+(i*37%11)*.118,z-.01+random.uniform(-.0008,.0008)),m,bev=.003)
def bag(name,lin,items,c=None):
    reset(800,1000,72,hs=.16);l=tex('brown_leather',.35,tint=(.55,.32,.2));v=pbr(lin,rough=.95);plane(4,4,(0,0,-.13),tex({'m':'dark_wood','t':'deco','l':'tilesL','p':'planks'}[name[0]],.9)) if name[0] not in 'mpt' else redcarpet(-.13) if name[0]=='t' else oakfloor(-.13) if name[0]=='m' else boards(-.13)
    if name=='p11':l=aged('brown_leather',.35,(.62,1.15,.50),.05,.25,.5,.6,(.6,.7,.4),sat=.8)   # the olive trunk of cards 8 and 10
    w,d=.60,.74;box((w,d,.012),(0,0,-.006),v,bev=.003)
    for x,y,a,b in((0,d/2,w+.06,.03),(0,-d/2,w+.06,.03),(-w/2,0,.03,d),(w/2,0,.03,d)):box((a,b,.13),(x,y,0),l,bev=.012);box((a*.97 if a>.1 else .006,b*.97 if b>.1 else .006,.004),(x,y,.0665),brass(),bev=.001)
    box((w+.06,.05,.56),(0,d/2+.12,.3),l,(-14,0,0),bev=.014);box((w-.02,.02,.5),(0,d/2+.093,.3),v,(-14,0,0),bev=.01)
    for x in(-.17,.17):box((.03,.006,.44),(x,d/2+.078,.3),l,(-14,0,0),bev=.002);box((.05,.03,.035),(x,-d/2-.02,.02),brass(),bev=.004)
    if name=='p11':
        lt=aged('brown_leather',.3,(.75,.55,.40),.05,.3,.6,.55,(.7,.5,.3))
        for q in(-1,1):box((.085,.012,.115),(q*(w/2-.026),-d/2-.0135,-.004),lt,bev=.005);box((.012,.085,.115),(q*(w/2+.0135),-d/2+.028,-.004),lt,bev=.005);[ball(.0045,(q*(w/2-.026)+u*.026,-d/2-.0205,v*.036),brass(.3)) for u in(-1,1) for v in(-1,1)]
    dk=pbr(tuple(c*.55 for c in lin),rough=.9);n=6
    for k_ in range(-n,n+1):
        for sg in(-1,1):
            # diagonal seams, cut to the floor of the case
            c_=k_*.13;P=[]
            for t_ in [i/60-.5 for i in range(61)]:
                x=t_*1.4;y=sg*x+c_
                if abs(x)<w/2-.022 and abs(y)<d/2-.022:P.append((x,y))
            if len(P)>2:x0,y0=P[0];x1,y1=P[-1];box((math.hypot(x1-x0,y1-y0),.0028,.0012),((x0+x1)/2,(y0+y1)/2,.0002),dk,(0,0,math.degrees(math.atan2(y1-y0,x1-x0))),bev=0)
    for q_ in(-1,1):box((w-.03,.0035,.002),(0,q_*(d/2-.022),.0006),brass(.4),bev=0);box((.0035,d-.04,.002),(q_*(w/2-.022),0,.0006),brass(.4),bev=0)
    for f in items:f()
    light((-.7,-.4,1.1),(0,0,0),.4,26,(1,.74,.45));light((.8,.4,.8),(0,0,0),.5,13,(.45,.6,1));light((0,-.2,1.3),(0,.1,0),.3,9,(1,.9,.75));C(*(c or ((0,-.62,1.13),(0,.02,.0),47)));out(name)
def T_(k,x,y,z=.05):return lambda:tag(k,(x,y,z))
def mbag():
    bag('mbag',(.30,.04,.06),[lambda:mag((-.17,.2,.02),(0,0,-28),1.35),T_('9',-.1,.19),lambda:candle((.16,.17,.0),1.2,.12,0),T_('24',.17,.17),lambda:specs((0,-.10,.012),(0,0,8),(.95,.50,.04)),T_('lens',0,-.13)])
@star
def specs(loc,rot,col):
    e=empty(loc,rot,1.5);b=brass();g=pbr((1.0,.36,.02),rough=.25)
    for x in(-.036,.036):ring(.028,.0025,(x,0,.03),b,(62,0,0),par=e);cyl(.027,.002,(x,0,.03),g,(62,0,0),par=e);cyl(.0018,.11,(x*1.8,.055,.022),b,(83,0,0),par=e)
    cyl(.002,.02,(0,.004,.036),b,(0,90,0),par=e)
def sqkey(x,y):return lambda:key((x,y,.016),(0,0,25),1.7,steel(.25),'square')
def driver(x,y):return lambda:load('flathead_screwdriver',(x,y,.02),(90,0,60),.8,ground=False)
def tb(n,its):bag(n,(.13,.30,.56),[lambda:blamp((-.15,.18,0),1.35),T_('lens',-.15,.06,.1)]+its)
def blamp(loc,s=1):
    load('Lantern_01',loc,(0,0,15),s,skip=('glass',));ball(.03*s,(loc[0],loc[1],loc[2]+.095*s),pbr((.1,.3,1),emit=2.2,ecol=(.08,.3,1)));light((loc[0],loc[1],loc[2]+.1*s),None,.03,1.6*s,(.12,.35,1),'POINT')
def tbag():
    tb('tbag0',[]);tb('tbag1',[sqkey(.17,.12),T_('23',.17,.08)]);tb('tbag2',[sqkey(.17,.12),T_('23',.17,.08),driver(.12,-.06),T_('8',.12,-.09)])
def wrench(x,y,r=30,z=.02,s=1):
    """an open-ended spanner: one outline, a jaw at one end and a ring at the other"""
    e=empty((x,y,z),(0,0,r),s);m=steel(.3);a0=.52;P=[]
    for i in range(41):a=a0+(2*math.pi-2*a0)*i/40;P.append((.125+.036*math.cos(a),.033*math.sin(a)))
    P=P+[(.114,-.0165),(.106,-.008),(.106,.008),(.114,.0165)];hd=P
    def slab(pts,t):
        def f(bm):
            lo=[bm.verts.new((p,q,-t)) for p,q in pts];hi=[bm.verts.new((p,q,t)) for p,q in pts];bm.faces.new(hi);bm.faces.new(lo[::-1])
            for i in range(len(pts)):j=(i+1)%len(pts);bm.faces.new((lo[i],lo[j],hi[j],hi[i]))
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        o=mk(f,m,(0,0,0),(0,0,0),e);b=o.modifiers.new('b','BEVEL');b.width=.0025;b.segments=3;b.limit_method='ANGLE';return o
    slab(hd,.0075);box((.19,.022,.011),(0,0,0),m,bev=.004,par=e);box((.13,.009,.0125),(0,0,0),pbr((.25,.25,.28),1,.5),bev=.003,par=e);ring(.022,.009,(-.112,0,0),m,par=e)
def rglass(x,y):
    e=empty((x,y,.012),(0,0,-30),1.4);b=brass();ring(.05,.005,(0,0,.006),b,par=e);cyl(.049,.003,(0,0,.006),thin((1,.06,.06)),par=e);ring(.009,.003,(.063,0,.006),b,par=e)
def lb(n,its):bag(n,(.17,.44,.29),[lambda:rglass(-.15,.19),T_('lens',-.15,.14),lambda:mag((.08,.2,.02),(0,0,-20),1.25),T_('9',.13,.17)]+its)
def lbag():lb('lbag0',[]);lb('lbag1',[lambda:wrench(0,-.03,18),T_('19',0,-.06)])
# ---------- the manor
def m1():
    S('tabletop',1.7);bowler((-.03,.12,.0),1.25);paper(.20,.12,(.08,-.15,.003),(0,0,-10),lines=0,col=(1,.96,.86));text("Minuit",.052,(.08,-.15,.0045),pbr((.03,.02,.05)),(0,0,-10),.0002)
    load('Lantern_01',(-.27,.14,0),s=1.35);flame((-.27,.14,.145),1.4,2.5);window(.05,1.2,.62,.95,1.2,frame=wal());C((0,-.95,.52),(0,.12,.17),42);out('m1')
def m7():S('tabletop',1.7);velvet((.30,.03,.06));key((0,0,.03),(0,0,28),1.9,brass(.18));C((0,-.36,.40),(0,.0,.0),50);out('m7')
def m5():S('pale',1.2);key((.0,-.0,.02),(0,0,-24),1.9,steel(.2));C((0,-.36,.40),(0,.0,.0),50);out('m5')
def m11():S('tabletop',1.3);paper(.24,.15,(0,-.02,.002),(0,0,-7),col=(1,.96,.86));C((0,-.3,.46),(0,.0,0),50);candle((-.16,.17,0),.95,.05,1.2);out('m11')
def m15(op=0):
    reset(800,1000,64,hs=.06);room(4,2,3.2,tex('herringbone_parquet',1.6),tex('wpM',.7,rough=.75),wal(),wh=1.05);e=load('GothicCommode_01',(0,.6,0),s=1);load('Lantern_01',(-.33,.6,1.212),(0,0,15),1.05);load('brass_vase_03',(.3,.6,1.212),s=.9)
    if op:
        bpy.context.view_layer.update();o=[bpy.data.objects[n] for n in e['parts'] if 'door01' in n][0];o.matrix_world=Matrix.Translation((0,-.30,0))@o.matrix_world
        box((.82,.32,.02),(0,.14,1.02),tex('velour_velvet',.25,tint=(.35,.04,.07),rough=.9),bev=.005);mag((-.22,.10,1.05),(0,0,-20),1.2);specs((.26,.08,1.04),(0,0,10),(.95,.55,.05));light((0,-.3,1.7),(0,.1,1),.2,6,(1,.85,.6))
    else:cyl(.014,.005,(0,.303,1.03),brass(),(90,0,0));box((.005,.006,.014),(0,.3,1.027),pbr((.01,.01,.01)),bev=0)
    light((-.9,-.9,2.1),(0,.5,.9),.4,34,(1,.7,.42));light((1.3,-.6,1.9),(0,.6,1),.5,18,(.4,.55,1));C((0,-1.35 if not op else -.72,1.75 if not op else 2.25),(0,.4 if not op else .3,.98 if not op else 1.02),36);out('m22' if op else 'm15')
def m22():
    bag('m22',(.62,.07,.10),[lambda:mag((-.13,.14,.02),(0,0,-28),1.35),lambda:candle((.17,.16,.0),1.15,.12,0),lambda:specs((-.02,-.16,.012),(0,0,8),(.95,.50,.04))],((.62,-.98,.86),(0,.08,.06),44))
def m20():
    reset(800,1000,72,hs=.06);room(4,3,3.2,tex('herringbone_parquet',1.6),tex('wpM',.7,rough=.75),wal(),wh=1.05);load('side_table_tall_01',(0,0,0),s=1.3);z=.99
    box((.21,.21,.035),(0,0,z+.018),tex('velour_velvet',.2,tint=(.012,.022,.15),rough=.9,sheen=.6),bev=.017);gem(.055,(0,0,z+.09),(24,8,0),dia((.93,.97,1),2.2));light((-.06,-.1,z+.17),(0,0,z+.09),.03,.5,(.9,.95,1));vitrine(0,0,z,.30,.29)
    light((.1,-.2,1.95),(0,0,1.05),.08,6,(1,.95,.85));light((-1.0,-.9,2.1),(0,.5,1.2),.5,26,(1,.7,.42));light((1.2,-.3,1.7),(0,0,1),.4,14,(.4,.55,1));C((.42,-1.04,1.42),(0,0,1.07),45);out('m20')
def m29():
    """the false stone, and a magnifying glass that shows the far door number upside down, as every lens does at arm's length"""
    reset(800,1000,72,hs=.10);box((2.4,.9,.05),(0,-.22,-.025),tex('tabletop',1.0),bev=.01);plane(5,4,(0,1.0,.5),tex('wpM',.55,rough=.75),(90,0,0))
    box((.62,.05,2.6),(.10,.80,0),pbr((.20,.075,.045),rough=.5),bev=.01);b=brass(.2)
    velvet((.05,.06,.25),.20,.17,.008,8);gem(.040,(-.055,-.115,.050),(26,14,0),dia((.93,.97,1),2.2));gem(.012,(.035,-.150,.026),(40,10,0),dia((.93,.97,1),2.2))
    e=empty((.035,.10,.245),(82,0,0),2.0);ring(.05,.005,(0,0,0),b,par=e);cyl(.0485,.002,(0,0,-.001),pbr((.12,.045,.03),rough=.6),par=e);cyl(.031,.002,(0,0,.0004),b,par=e);cyl(.027,.002,(0,0,.0012),pbr((.02,.09,.10),rough=.5),par=e);text('19',.034,(0,0,.0026),pbr((1,.95,.8),emit=.5),(0,0,180),.0002,par=e);cyl(.007,.03,(0,-.066,0),b,(90,0,0),par=e);cyl(.010,.075,(0,-.112,0),pbr((.24,.09,.04),rough=.5),(90,0,0),r2=.012,bev=.003,par=e)
    light((-.6,-.35,.75),(0,0,.1),.3,9,(1,.72,.42));light((.7,-.2,.6),(0,0,.1),.4,6,(.45,.62,1));light((-.5,.2,.8),(.1,.8,.3),.2,8,(1,.8,.5));C((.06,-.66,.36),(0,0,.145),44);out('m29')
def m32():
    S('clothblue',.38);load('treasure_chest',(0,.05,0),(0,0,12),.42);e=empty((-.002,-.092,.125),(0,0,12));drums(e,4,.042,.021);C((-.22,-.58,.34),(0,.02,.11),45);out('m32')
def m35():
    S('tabletop',1.3);candle((.12,.12,.0),.9,.045,1.8);paper(.24,.15,(-.02,-.03,.002),(0,0,-7),col=(1,.9,.7));C((0,-.3,.46),(0,.0,0),50);out('m35')
def m92(op=0):
    reset(800,1000,72,hs=.05);room(3,1.4,3.2,tex('herringbone_parquet',1.6),tex('wpM',.7,rough=.75),wal(),wh=1.05);clock((0,.45,0),1.08)
    if op:
        z=1.17;y=.262;w=wal();dk=pbr((.045,.035,.075),rough=.9);box((.26,.012,.80),(0,y,z),dk,bev=0)
        for q in(-1,1):box((.022,.034,.84),(q*.134,y-.014,z),w,bev=.004);box((.006,.03,.80),(q*.120,y-.012,z),brass(.3),bev=.001)
        for q in(-1,1):box((.29,.034,.024),(0,y-.014,z+q*.41),w,bev=.004)
        [cog(r,(x,y-.018,zz),n) for r,x,zz,n in((.056,-.048,1.475,26),(.036,.044,1.455,16),(.024,.082,1.50,12),(.022,.012,1.525,12))]
        cyl(.004,.44,(0,y-.034,1.24),brass(.2));cyl(.052,.012,(0,y-.036,1.00),brass(.15),(90,0,0),bev=.004);ring(.052,.005,(0,y-.044,1.00),brass(.1),(90,0,0));ring(.030,.002,(0,y-.045,1.00),brass(.4),(90,0,0))
        for x,h in((-.078,1.12),(.078,1.18)):cyl(.0022,1.42-h,(x,y-.022,(1.42+h)/2),brass(.3));cyl(.017,.12,(x,y-.028,h-.06),brass(.2),bev=.004)
        box((.25,.085,.014),(0,y-.05,.865),w,bev=.004);box((.10,.06,.012),(0,y-.055,.878),tex('velour_velvet',.2,tint=(.45,.04,.08),rough=.9),bev=.005);gem(.043,(0,y-.055,.925),(20,10,0),dia());light((0,-.12,1.12),(0,.2,.92),.05,2.6,(1,.95,.85))
        d=empty((.146,y-.03,z),(0,0,-104));box((.262,.022,.83),(.131,0,0),w,bev=.005,par=d);box((.19,.008,.70),(.131,.012,0),tex('lacquered_cherry_wood',.4),bev=.003,par=d);ball(.010,(.245,.020,0),brass(),par=d);C((-.17,-.72,1.42),(.02,.25,1.17),41)
    else:C((0,-.62,1.84),(0,.3,1.77),42)
    light((-.7,-.3,2.3),(0,.4,1.7),.4,15,(1,.7,.42));light((.8,-.2,1.7),(0,.4,1.6),.4,8,(.4,.55,1));out('m97' if op else 'm92')
def m97():m92(1)
def m46():
    reset(800,1000,72,hs=.05);room(4,1.2,3.2,tex('dark_wood',1.4),tex('wpB',.7),wal(),wh=1.05);m=wal();box((2,.03,2.6),(0,.5,1.3),m)
    for i in range(5):box((2,.36,.035),(0,.33,.45+i*.42),m,bev=.004)
    books(-.9,.95,.26,1.31,44,.33);books(-.9,.3,.26,.89,45,.33);books(-.9,.9,.26,1.73,46,.33);books(-.9,.9,.26,.47,47,.33);light((-.6,-.7,1.9),(0,.3,1.3),.3,16,(1,.7,.4));light((.8,-.5,1.2),(0,.3,1.2),.4,8,(.4,.6,1));C((.26,-.72,1.45),(.0,.3,1.36),38);out('m46')
def m54():
    reset(800,1000,72,hs=.03);room(1.5,1.6,2.6,tex('old_wood_floor',1,tint=(.6,.5,.45)),tex('plastered_wall_02',1,tint=(.42,.40,.5)),wh=1);load('wooden_crate_01',(0,.2,0),(0,0,5),1.3);z=.46;load('wooden_lantern_01',(-.24,.3,z),s=.7);light((-.24,.05,.8),None,.05,7,(1,.6,.25),'POINT');bowler((.17,.33,z),1);[cyl(.045+.02*(k%2),1.15,(.27+k*.05,.70-(k%2)*.035,1.32),tex('velour_velvet',.3,tint=(.10,.04,.16),rough=.9,sheen=.5),(0,(k-3)*1.6,0),r2=.02+.012*(k%2)) for k in range(7)];ring(.05,.02,(.42,.68,1.9),tex('velour_velvet',.3,tint=(.10,.04,.16)));cyl(.012,.09,(.42,.74,1.97),brass(),(90,0,0))
    for x,r in((-.09,12),(.09,-16)):box((.12,.16,.004),(x,.02,z+.006),pbr((.75,.88,.95),0,.05,.8,1.4),(0,0,r),bev=.001);[box((a,b,.006),(x+dx*math.cos(D(r))-dy*math.sin(D(r)),.02+dx*math.sin(D(r))+dy*math.cos(D(r)),z+.007),brass(),(0,0,r),bev=.001) for a,b,dx,dy in((.13,.008,0,.08),(.13,.008,0,-.08),(.008,.16,.062,0),(.008,.16,-.062,0))]
    tag('54',(0,-.08,z));light((.6,-.6,1.8),(0,.3,.6),.4,9,(.4,.5,1));C((.36,-.95,1.15),(0,.25,.66),36);out('m54')
# ---------- the train
def t1():
    S('planks',.62);load('vintage_suitcase',(.0,.32,0),(0,0,8),1.0,only=['02_']);e=empty((-.12,.02,.0),(0,0,12),1.4);case(e,True);load('Lantern_01',(.27,-.02,0),s=1.3);flame((.27,-.02,.14),1.4,2.5);window(0,1.2,.75,1.1,1.0,frame=brass(.3));light((-.12,-.1,.6),(-.12,0,.1),.06,2,(.8,.9,1));C((0,-1.25,.55),(0,.15,.24),42);out('t1')
def t5():S('pale',1.2);e=empty((-.05,0,.0),(0,0,22),5);screw(e);C((0,-.36,.36),(0,0,0),50);out('t5')
def t12(full=0):
    S('rosewood_veneer1',.8,tint=(1,.8,.7));e=empty((0,0,0),(0,0,10),1.5);case(e,True)
    if full:sapph(.034,(-.004,-.015,.112),(18,6,0));light((.05,-.2,.45),(0,0,.10),.04,1.1,(.85,.92,1))
    C((0,-.45,.42),(0,.04,.07),46);out('tZ' if full else 't12')
def tZ():t12(1)
def t16():S('rosewood_veneer1',.8,tint=(1,.8,.7));paper(.3,.2,(0,-.02,.003),(0,0,-6),col=(.9,.75,.5));load('vintage_pocket_watch',(.17,.18,.02),(-90,0,-20),1.5,ground=False);box((.012,.20,.012),(-.17,.17,.008),pbr((.55,.10,.08),rough=.4),(0,0,-50),bev=.004);C((0,-.3,.52),(0,0,0),50);out('t16')
def door(n=None,flip=0,scr=(1,1),bolt=0):
    reset(800,1000,72,hs=.06);t=pbr((.20,.075,.045),rough=.35);v=tex('rosewood_veneer1',.7,tint=(1,.8,.7));w=pbr((.025,.075,.16),rough=.8);b=brass(.25)
    plane(6,4,(0,.05,1.6),w,(90,0,0));box((6,.05,.95),(0,.03,.47),v,bev=0);box((6,.08,.05),(0,.02,.97),b,bev=.01)
    for i in range(-6,7):
        if abs(i)>1:box((.012,.01,1.5),(i*.24,.045,1.75),b,bev=0)
    for x in(-.44,.44):box((.09,.12,2.6),(x,.0,1.3),t,bev=.012)
    box((.97,.14,.12),(0,.0,2.34),t,bev=.015);box((.80,.05,2.3),(0,.02,1.15),v,bev=0)
    for z,h in((1.70,.98),(.62,.80)):
        box((.62,.02,h),(0,-.005,z),t,bev=.006);box((.56,.022,h-.06),(0,-.007,z),v,bev=.004);[box((.004,.004,h-.16),(x,-.02,z),b,bev=0) for x in(-.24,.24)];[box((.48,.004,.004),(0,-.02,z+q*(h/2-.08)),b,bev=0) for q in(-1,1)]
    L=(-.74,-.10,1.88);cyl(.045,.02,(L[0],.03,L[2]-.10),b,(90,0,0));cyl(.008,.14,(L[0],-.04,L[2]-.10),b,(90,0,0));cyl(.085,.13,L,pbr((1,.72,.42),rough=.8,emit=3.2,ecol=(1,.62,.3)),r2=.055);light((L[0],L[1]-.05,L[2]-.12),None,.05,6,(1,.66,.34),'POINT')
    light((-.7,-.8,2.2),(0,0,1.6),.3,15,(1,.70,.42));light((.9,-.6,1.4),(0,0,1.5),.4,7,(.4,.58,1));light((.2,-.9,1.9),(0,0,1.6),.15,4,(1,.9,.75))
def t9(flip=180,name='t9'):
    door();e=empty((0,-.02,1.62),(0,0,0),2.0);plate(e,'9',flip,(0,1) if flip else (1,1));box((.085,.014,.20),(.20,-.025,1.36),brass(.3),bev=.005);ball(.026,(.20,-.065,1.41),brass(.2));box((.026,.004,.026),(.20,-.0335,1.30),pbr((.005,.005,.005)),bev=0)
    if flip:cyl(.007,.004,(0,-.007,1.756),pbr((.01,.01,.01)),(90,0,0))
    C((.46,-1.22,1.60),(-.07,0,1.50),44);out(name)
def t14():t9(0,'t14')
def t21():t44(0)
def t44(k=1):
    door();b=brass(.22)
    if k:
        e=empty((0,-.02,1.86),(0,0,0),1.35);plate(e,'7');box((.13,.016,.20),(0,-.026,1.52),b,bev=.006);[cyl(.007,.006,(x,-.036,z),steel(),(90,0,0)) for x in(-.048,.048) for z in(1.44,1.60)];box((.040,.004,.040),(0,-.0355,1.52),pbr((.005,.005,.005)),bev=0);key((0,-.115,1.52),(0,0,90),1.75,steel(.2),'square');C((.40,-.86,1.72),(-.02,0,1.58),44)
    else:
        box((.17,.02,.34),(0,-.026,1.60),b,bev=.008);[cyl(.009,.006,(x,-.038,z),steel(),(90,0,0)) for x in(-.062,.062) for z in(1.46,1.74)]
        for x in(-.055,.055):box((.03,.05,.085),(x,-.05,1.62),b,bev=.006)
        box((.40,.030,.046),(-.06,-.052,1.62),steel(.25),bev=.008);cyl(.013,.05,(-.17,-.085,1.62),b,(90,0,0),bev=.003);ball(.02,(-.17,-.115,1.62),b);box((.07,.06,.12),(-.265,-.05,1.62),b,bev=.008);C((.36,-.98,1.68),(-.10,0,1.56),44)
    out('t44' if k else 't21')
def t48():
    door();box((.52,.12,.46),(0,-.06,1.62),wal(),bev=.014);box((.44,.02,.38),(0,-.125,1.62),tex('lacquered_cherry_wood',.4),bev=.008)
    drums(empty((0,-.13,1.60)),4,.092,.050)
    box((.26,.006,.055),(0,-.137,1.755),pbr((.9,.82,.62),rough=.7),bev=.002);text('CODE',.036,(0,-.1415,1.755),pbr((.3,.03,.02)),(90,0,0),.0004);load('fishermans_hat' if 0 else 'vintage_oil_lamp',(0,0,0)) if 0 else None;C((.46,-1.2,1.66),(-.06,0,1.52),44);out('t48')
def t52():S('rosewood_veneer1',.8,tint=(1,.8,.7));load('vintage_binocular',(0,0,0),(0,0,28),1.4);tag('glow',(.05,-.06,.08));C((0,-.42,.36),(0,.0,.03),48);out('t52')
def t60():S('rosewood_veneer1',.8,tint=(1,.8,.7));load('vintage_binocular',(-.06,.10,0),(0,0,62),1.35);box((.16,.11,.004),(.05,-.075,.002),tex('velour_velvet',.2,tint=(.75,.70,.60),rough=.9),(0,0,-12),bev=.002);sapph(.030,(.05,-.075,.030),(24,8,0));light((.05,-.16,.3),(.05,-.075,.02),.04,.9,(.85,.92,1));C((0,-.42,.32),(0,.015,.02),50);out('t60')
def t57():
    S('planks',.62);load('vintage_suitcase',(0,.25,0),(0,0,0),1.0,only=['02_']);y=.118;ink=pbr((.05,.03,.03))
    for w,h,x,z,r,c,t,s,tc in((.15,.095,-.21,.36,-7,(.10,.30,.42),'HOTEL\nROYAL',.030,(.95,.85,.6)),(.13,.13,-.20,.18,5,(.75,.28,.10),'CAIRO',.032,(.98,.9,.7)),(.16,.085,.20,.17,-4,(.80,.70,.48),'LISBOA',.032,(.45,.06,.08)),(.11,.13,.23,.35,6,(.42,.06,.10),'WIEN',.032,(.95,.8,.45)),(.13,.08,-.02,.09,3,(.12,.25,.18),'ATHENS',.026,(.95,.85,.6))):
        e=empty((x,y-.004,z),(90,0,0));e.rotation_euler=(D(90),0,0);g=empty((0,0,0),(0,0,r));g.parent=e;box((w,h,.002),(0,0,0),pbr(c,rough=.8),bev=0,par=g);box((w*.92,h*.88,.0008),(0,0,.0014),pbr(tc,rough=.8),bev=0,par=g);box((w*.89,h*.83,.0008),(0,0,.0019),pbr(c,rough=.8),bev=0,par=g);text(t,s,(0,0,.0026),pbr(tc,rough=.8),(0,0,0),.0003,par=g)
    b=brass(.2);box((.20,.022,.20),(.01,y-.008,.285),b,bev=.006)
    for i,t in enumerate(('PARIS','DOMODOSSOLA','VENICE')):z=.345-i*.06;cyl(.026,.165,(.01,y-.016,z),pbr((.93,.85,.66),rough=.5),(0,90,0),bev=.002);[cyl(.029,.010,(.01+q*.086,y-.016,z),b,(0,90,0),bev=.002) for q in(-1,1)];text(t,.030 if len(t)<8 else .0195,(.01,y-.0425,z),ink,(90,0,0),.0003)
    C((-.20,-.86,.56),(0,.16,.25),44);out('t57')
def t28():S('rosewood_veneer1',.8,tint=(1,.8,.7));C((0,-.3,.52),(0,0,0),50);out('t33')
# ---------- the office
def l1():
    S('baize',1.5);load('round_spectacles',(.15,-.03,0),(0,0,20),1.2);mag((-.16,-.06,.02),(0,0,-35),1.3);plane(.3,.38,(0,.05,.005),pic(f'{R}/blue.png'),(0,0,84));load('vintage_pocket_watch',(.13,.14,.02),(-90,0,20),1.4,ground=False);load('vintage_oil_lamp' if 0 else 'Lantern_01',(-.24,.22,0),s=1.5);flame((-.24,.22,.16),1.4,2.6);window(.05,1.2,.72,1.0,1.1,frame=wal(),img='fog',strength=1.4);C((0,-.85,.60),(0,.14,.17),42);out('l1')
def l4():S('pale',1.2);key((.015,0,.02),(0,0,20),1.9,steel(.3));C((0,-.36,.40),(0,.0,.0),50);out('l4')
def l13():
    S('planks',.9);cyl(.17,.12,(0,0,.06),pbr((.12,.09,.08),.8,.4),r2=.2,v=64);ring(.2,.007,(0,0,.12),brass());cyl(.19,.01,(0,0,.112),pbr((.03,.03,.03),rough=1));random.seed(3)
    for i in range(44):box((random.uniform(.03,.09),random.uniform(.02,.06),.0015),(random.uniform(-.11,.11),random.uniform(-.11,.11),.125+random.uniform(0,.025)),tex('rough_linen',.1,tint=random.choice([(.04,.035,.035),(.10,.07,.05),(.32,.2,.1)])),(random.uniform(-35,35),random.uniform(-35,35),random.uniform(0,180)),bev=0)
    [box((random.uniform(.012,.035),.003,.0025),(random.uniform(-.13,.13),random.uniform(-.13,.13),.128+random.uniform(0,.022)),pbr((.6,.06,.01),emit=1.1,ecol=(1,.10,.01)),(random.uniform(-20,20),0,random.uniform(0,180)),bev=0) for i in range(26)];light((0,0,.22),None,.05,.5,(1,.3,.08),'POINT');[ball(random.uniform(.006,.018),(random.uniform(-.14,.14),random.uniform(-.14,.14),.12),pbr((.10,.095,.09),rough=1),(1.4,1,.5)) for i in range(70)];
    e=paper(.13,.09,(.02,-.02,.158),(14,-8,20),img=f'{R}/news.png');C((0,-.5,.56),(0,0,.09),46);out('l13')
def l16(op=0):
    reset(800,1000,64,hs=.06);room(4,2.4,3.1,tex('planks',1.4),tex('wpL',.6,rough=.85),wal(),wh=1);e=load('vintage_wooden_drawer_01',(0,.5,0),s=1.0)
    if op:
        bpy.context.view_layer.update();o=[bpy.data.objects[n] for n in e['parts'] if 'drawer02' in n][0];o.matrix_world=Matrix.Translation((0,-.38,0))@o.matrix_world
        box((.42,.5,.02),(0,.08,.80),tex('velour_velvet',.25,tint=(.05,.22,.14),rough=.9),bev=.005);b_=empty((0,0,.82));q=set(bpy.data.objects);rglass(-.09,0);mag((.07,.02,.02),(0,0,-50),.9);[setattr(o,'parent',b_) for o in list(bpy.data.objects) if o not in q and o.parent is None];light((0,-.5,1.7),(0,-.1,.9),.2,8,(1,.85,.6))
    load('Lantern_01',(-.5,.45,1.09),s=1.3);flame((-.5,.45,1.24),1.4,8);load('book_encyclopedia_set_01',(.4,.5,1.09),s=.9)
    light((-.9,-.9,2.1),(0,.4,.8),.4,30,(1,.7,.42));light((1.3,-.6,1.9),(0,.4,.8),.5,16,(.4,.6,.9));C(*(((0,-1.0,1.95),(0,.12,.86),38) if op else ((0,-1.5,1.65),(0,.3,.86),34)));out('l20' if op else 'l16')
def l20():l16(1)
def l22():
    S('baize',1.2);paper(.26,.2,(0,0,.003),(0,0,8),img=f'{R}/news.png');e=empty((-.02,-.01,.03),(0,0,-38),1.6);b=brass();ring(.05,.005,(0,0,.006),b,par=e);cyl(.049,.003,(0,0,.006),pbr((.95,.90,.76),rough=.9),par=e);cyl(.007,.03,(.066,0,.006),b,(0,90,0),par=e);cyl(.009,.1,(.13,0,.009),pbr((.24,.09,.04),rough=.5),(0,90,0),r2=.012,bev=.003,par=e);C((0,-.32,.46),(0,.0,0),50);out('l22')
def l26(op=0):
    S('baize',1.2);e=empty((0,.03,.012),(0,0,-8),1)
    m=brass(.18);cyl(.085,.02,(0,0,0),m,bev=.006,par=e);ring(.083,.007,(0,0,.008),m,par=e);ring(.02,.0045,(0,.118,0),m,par=e);cyl(.012,.03,(0,.098,0),m,(90,0,0),par=e)
    g=empty((0,0,.012));g.parent=e
    if op:text('T. V.',.05,(0,.016,.0105),pbr((.12,.06,.02),1,.4),(0,0,0),.0004,par=e);text('from A. P.',.0115,(0,-.022,.0105),pbr((.12,.06,.02),1,.4),(0,0,0),.0003,par=e);text('1888',.0115,(0,-.038,.0105),pbr((.12,.06,.02),1,.4),(0,0,0),.0003,par=e);ring(.062,.0014,(0,0,.0105),pbr((.2,.1,.03),1,.4),par=e);mag((.115,-.12,.02),(0,0,-60),1.1)
    else:dial(g,.074,4,50)
    for i in range(22):ring(.009,.0022,(-.02+i*.012,.15+.02*math.sin(i*.7)+.0*i,.006),m,(0 if i%2 else 70,0,30),par=e)
    C((0,-.30,.44),(0,.02,0),50);out('l35' if op else 'l26')
def l35():l26(1)
def l38():
    reset(800,1000,72,hs=.06);plane(4,4,(0,0,1.5),tex('brick2',.9),(90,0,0));p=pbr((.72,.32,.16),1,.35)
    for (x,z),v,k in zip(((-.21,1.72),(.21,1.72),(-.21,1.28),(.21,1.28)),(3,7,5,2),GC):gauge((x,-.08,z),v,k,1.12)
    for z in(1.72,1.28):cyl(.028,2,(0,-.045,z),p,(0,90,0))
    for x in(-.21,.21):cyl(.028,2,(x,-.045,1.5),p)
    light((-.8,-1,2.2),(0,0,1.5),.4,20,(1,.72,.42));light((.9,-.8,1.4),(0,0,1.5),.5,9,(.4,.62,.85));C((.34,-1.32,1.5),(.02,0,1.47),44);out('l38')
def l47(on=0):
    reset(800,1000,72,hs=.06);plane(4,4,(0,0,1.5),tex('brick2',.9),(90,0,0));p=pbr((.72,.32,.16),1,.35);cyl(.022,1.4,(0,-.05,.95),p);cyl(.03,.05,(0,-.05,1.5),brass());ring(.05,.009,(0,-.11,1.42),brass(),(90,0,0));cyl(.008,.1,(0,-.08,1.42),brass(),(90,0,0));cyl(.012,.16,(0,-.12,1.6),brass(),(70,0,0));cyl(.03,.03,(0,-.19,1.66),brass(),r2=.05);cyl(.065,.2,(0,-.19,1.78),pbr((1,.8,.4),emit=7,ecol=(1,.72,.32)) if on else pbr((1,1,1),0,.05,.95,1.1),r2=.05);cyl(.006,.05,(0,-.19,1.69),steel())
    if on:
        light((0,-.34,1.80),None,.05,9,(1,.72,.34),'POINT');q=.25;box((.36,.03,.20),(q,-.02,1.30),pbr((.05,.14,.13),rough=.5),bev=.006);box((.335,.004,.175),(q,-.036,1.30),brass(.3),bev=.002);box((.32,.004,.16),(q,-.038,1.30),pbr((.03,.10,.10),rough=.5),bev=.002);text('LARCH\nSTREET',.062,(q,-.042,1.30),pbr((.97,.90,.70),rough=.6),(90,0,0),.0006)
        light((-.8,-1,2.2),(0,0,1.6),.4,4,(1,.72,.42));light((.9,-.8,1.4),(0,0,1.6),.5,7,(.4,.62,.85));C((.10,-1.45,1.50),(.10,0,1.50),44);return out('lZ')
    light((-.8,-1,2.2),(0,0,1.6),.4,16,(1,.72,.42));light((.9,-.8,1.4),(0,0,1.6),.5,10,(.4,.62,.85));C((0,-1.15,1.62),(0,0,1.60),44);out('l47')
def lZ():l47(1)
def l6():S('pale',1.2);box((.12,.08,.025),(-.03,.01,.0125),pbr((.80,.13,.08),rough=.7),(0,0,14),bev=.003);box((.09,.05,.001),(-.03,.01,.0256),pbr((.85,.7,.4)),(0,0,14),bev=0);[(cyl(.0022,.075,(x,-.07+i*.013,.004),pbr((.75,.55,.32),rough=.8),(0,90,20+i*17)),) for i,x in enumerate((.04,.07,.0))];[ball(.0055,(x+s*.0375*math.cos(D(20+i*17)),-.07+i*.013+s*.0375*math.sin(D(20+i*17)),.0055),pbr((.85,.07,.04),rough=.7),(1.3,1,1)) for i,(x,s) in enumerate(((.04,1),(.07,1),(.0,-1)))];text('SAFETY\nMATCHES',.017,(-.03,.01,.0264),pbr((.25,.03,.02)),(0,0,14),.0001);C((0,-.33,.36),(0,-.01,0),50);out('l6')
def l53a():l53((.34,.10,-.12),'l53a')
def l53(off=None,name='l53'):
    # a real shadow: rods scattered in depth between lamp and wall, lined up only from the lamp
    reset(800,1000,128,hs=.012);plane(5,4,(0,1,1.6),tex('plastered_wall_02',1.2,tint=(.85,.72,.52)),(90,0,0));plane(5,4,(0,0,.8),tex('tilesL',1.1));P=Vector((-.12,-.75,1.12));random.seed(9);m=[pbr((.5,.3,.12),1,.35),steel(.35),tex('walnut_veneer',.2)]
    seg=[((-.36,1.92),(-.52,1.42)),((-.54,1.42),(-.08,1.42)),((-.20,1.70),(-.20,1.17)),((.12,1.80),(.24,1.92)),((.24,1.92),(.46,1.92)),((.46,1.92),(.56,1.78)),((.56,1.78),(.12,1.18)),((.12,1.18),(.60,1.18))]
    for i,(a,b) in enumerate(seg):
        A,B=[Vector((x,1,z)) for x,z in(a,b)];ta=.42+.28*((i*3)%7)/7+random.uniform(-.05,.05);tb=ta+random.choice((-.16,.16));p,q=P+(A-P)*ta,P+(B-P)*tb;d=q-p;L=d.length;o=cyl(.021*ta,L,(p+q)/2,m[i%3],r2=.021*tb,v=20);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y')
        lo=p if p.z<q.z else q;cyl(.0016,lo.z-.8,(lo.x,lo.y,(lo.z+.8)/2),steel(),v=8);cyl(.022,.008,(lo.x,lo.y,.804),brass())
    if off:P=P+Vector(off)
    light(P,None,.006,34,(1,.66,.34),'POINT');light((1.4,-1,2.4),(0,.3,1),.8,3,(.35,.55,.9));C((1.7,-1.05,1.75),(.02,.85,1.44),38);out(name)
def l42():
    S('tilesL',.55);g=pbr((.13,.20,.20),rough=.5);b=brass(.25);e=empty((0,.06,0),(0,0,-14),1);box((.34,.22,.20),(0,0,.11),g,bev=.012,par=e);box((.36,.24,.05),(0,0,.225),g,bev=.012,par=e)
    for x in(-.10,.10):box((.03,.232,.262),(x,0,.126),pbr((.45,.17,.07),.6,.45),bev=.004,par=e);box((.045,.012,.05),(x,-.122,.20),b,bev=.003,par=e)
    for x in(-1,1):
        for z in(.03,.19):[ball(.007,(x*(.155),-.111,z),b,par=e)]
        cyl(.016,.02,(x*.14,-.08,.0),b,par=e);cyl(.016,.02,(x*.14,.08,.0),b,par=e)
    limb_=ring(.05,.007,(0,-.0,.255),b,(90,0,0),par=e);drums(e,4,.040,.021,.105,-.108);C((.24,-.62,.42),(0,.03,.12),46);out('l42')
def l57():
    S('dark_wood',.7);plane(.36,.46,(-.01,.05,.005),pic(f'{R}/blue.png'),(0,0,5));cyl(.022,.42,(-.03,.285,.026),pic(f'{R}/blue.png'),(0,90,5))
    g=empty((.13,-.10,.018),(-90,0,0));gauge((0,0,0),3,GC[0],.36,par=g);wrench(-.10,-.12,28,.018,1.15);paper(.16,.10,(-.13,.02,.010),(0,0,-14),col=(1,.95,.82),seed=5) if 0 else None;C((0,-.45,.60),(0,.045,0),46);out('l57')
# ---------- the traps
def m61():
    door();[box((.9,.3,.03),(0,.0,z),wal()) for z in ()];reset(800,1000,72,hs=.05);room(1.1,1.5,2.6,tex('planks',1.2),tex('plastered_wall_02',1,tint=(.5,.42,.35)),wh=1)
    e=empty((.05,.0,.17),(78,0,35));m=steel(.35);cyl(.15,.32,(0,0,0),m,r2=.185,par=e);cyl(.172,.004,(0,0,.158),pbr((.02,.02,.025),rough=.6),par=e);ring(.185,.008,(0,0,.16),m,par=e);ring(.17,.005,(0,.03,.17),m,(60,0,0),par=e)
    ball(1,(-.12,-.22,.003),pbr((.35,.5,.6),.0,.03,.6,1.33),(.30,.16,.006))
    for x,r in((-.36,8),(-.22,3)):
        g=empty((x,.55,0),(-9,r,0));cyl(.012,1.45,(0,0,.85),wal(),par=g);[cyl(.006,.26,(.03*k-.105,0,.13),pbr((.7,.5,.22),rough=.9),(0,(3.5-k)*4,0),par=g) for k in range(8)];cyl(.07,.03,(0,0,.27),pbr((.5,.05,.04)),(0,0,0),par=g)
    load('wooden_crate_01',(.34,.5,0),(0,0,-12),.8);light((.3,-.7,2.2),(0,.1,.2),.3,30,(1,.7,.4));light((-.5,-.5,1.2),(0,.3,.5),.4,6,(.4,.55,1));C((.0,-1.15,1.35),(0,.2,.30),33);out('m61')
def m27():
    S('tabletop',1.4);velvet((.30,.04,.08),.32,.32);box((.17,.17,.02),(0,.02,.028),tex('velour_velvet',.2,tint=(.012,.022,.15),rough=.9),bev=.009);gem(.045,(0,.02,.078),(24,8,0),dia());vitrine(0,.02,.016,.21,.20);
    key((.15,-.15,.024),(0,0,120),1.5,brass(.18));C((.12,-.48,.34),(.02,-.01,.09),46);out('m27')
def m44():
    S('tabletop',1.2);velvet((.30,.32,.36),.20,.20);gem(.055,(.05,.02,.075),(12,8,0),dia());candle((-.125,-.06,.0),1.0,.07,0,(0,0,200));C((0,-.48,.26),(-.02,0,.085),46);out('m44')
def t6():
    door();e=empty((0,-.02,1.70),(0,0,0),1.7);plate(e,'6',0,(1,1));ball(.035,(.17,-.06,1.42),brass());ring(.03,.004,(.17,-.09,1.385),pbr((.6,.04,.05)),(90,0,0));cyl(.012,.055,(.17,-.09,1.33),brass(.15),r2=.035);cyl(.036,.05,(.17,-.09,1.28),brass(.15),r2=.018,bev=.004);ball(.009,(.17,-.09,1.25),brass())
    box((.26,.006,.12),(-.05,-.045,1.34),pbr((.9,.84,.68),rough=.8),(0,3,0),bev=.002);text('SILENCE',.036,(-.05,-.05,1.34),pbr((.5,.03,.03)),(90,3,0),.0005);C((0,-1.0,1.62),(.02,0,1.50),46);out('t6')
def t26():
    S('metal_plate',.5);box((.2,.2,.01),(0,.01,.005),brass(.25),bev=.004);box((.045,.045,.004),(0,.01,.0095),pbr((.005,.005,.005)),bev=0);e=empty((-.012,.012,.068),(0,64,25),4);screw(e);[cyl(.007,.004,(x,y+.01,.011),steel()) for x in(-.08,.08) for y in(-.08,.08)];C((0,-.32,.30),(0,0,.01),52);out('t26')
def t75():
    S('rosewood_veneer1',.8,tint=(1,.8,.7));load('vintage_binocular',(-.02,.05,0),(0,0,28),1.3);key((.05,-.12,.015),(0,0,60),2.3,steel(.25));random.seed(3)
    for i in range(16):gem(random.uniform(.004,.011),(random.uniform(-.12,.12),random.uniform(-.16,-.04),.006),(random.uniform(0,90),random.uniform(0,90),0),thin((.9,.97,1)))
    C((0,-.44,.38),(0,-.01,.02),48);out('t75')
def l30():
    l26_=out;import builtins
    globals()['out']=lambda *a:None;l26(0);globals()['out']=l26_;random.seed(8);b=brass(.2)
    for k,(x,y) in enumerate(((.06,-.12),(-.07,-.13),(.11,-.04))):
        n=26
        for i in range(n):a=i*.75;r=.004+i*.0011;cyl(.0014,.0075,(x+r*math.cos(a),y+r*math.sin(a),.004+k*.001),steel(.2),(90,0,math.degrees(a)),v=8)
    for i in range(6):
        e=empty((random.uniform(-.12,.12),random.uniform(-.15,-.09),.004),(0,0,20*i),1);cog(random.uniform(.008,.017),(0,0,0),12)if 0 else ring(.011+.002*i,.0022,(0,0,0),b,par=e)
    key((-.02,-.17,.01),(0,0,75),1.1,steel(.3));C((0,-.36,.45),(0,-.03,0),48);out('l30')
def l44():
    g=globals()['out'];globals()['out']=lambda *a:None;l47();globals()['out']=g
    e=empty((-.16,-.24,1.56),(0,38,0),1);cyl(.006,.2,(0,0,0),pbr((.75,.55,.32),rough=.8),par=e);ball(.012,(0,0,.105),pbr((.05,.02,.02)),(1,1,1.3),e);flame((-.095,-.24,1.655),1.6,4);C((0,-1.0,1.66),(-.03,0,1.63),46);out('l44')
def l56():
    S('baize',1.5);load('Lantern_01',(.0,.12,0),s=1.35);flame((.0,.12,.145),2.6,16);ball(.05,(0,.12,.16),pbr((1,.95,.7),emit=26,ecol=(1,.9,.55)));mag((-.02,-.06,.155),(80,0,-62),1.5);C((0,-.56,.27),(0,.05,.14),46);out('l56')
if __name__=='__main__':
    for n in sys.argv[1:]:
        try:globals()[n]()
        except Exception as x:
            import traceback;traceback.print_exc();print('BAD',n)
