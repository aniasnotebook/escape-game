"""The Croft lamps: London, drawn with the fixed set (props.py). Ochre paper and green rug upstairs, brick and green-and-orange tiles below, fog outside."""
import lucie
from lucie import *
import london as LO,guests as G,props as P
P.adopt(LO.__dict__)
from props import *
import lib;lib.BARS='sash'   # London: two panes that slide one over the other
GR=(.012,.085,.050);OCHRE=(.62,.40,.10);BX=P._box;CY=P._cyl
GLS=lambda:pbr((.42,.62,.64),rough=.9,emit=.12,ecol=(.5,.75,.78))
GLOW=lambda:pbr((1,.66,.20),rough=.9,emit=.75,ecol=(1,.62,.18))
def felt__(w=.62,d=.46,x=0,y=0,r=5):return vat(GR,w,d,x,y,r)
def screw(loc,rot=(90,0,0),par=None,r=.007,a=20,m=None):
    e=empty(loc,rot);e.parent=par;lathe([(0,0),(r,0),(r*1.05,r*.35),(r*.6,r*.75),(0,r*.8)],m or steel(.3),par=e,n=24);BX((r*1.7,r*.32,r*.2),(0,0,r*.8),ink_(),(0,0,a),bev=0,par=e)
def plate_no(t,loc,par,s=1,rot=(0,0,0)):
    e=empty(loc,rot,s);e.parent=par;BX((.060,.006,.036),(0,0,0),brass(.25),bev=.002,par=e);BX((.052,.006,.028),(0,-.002,0),enamel((.93,.88,.74)),bev=.001,par=e);text(t,.023,(0,-.0055,0),INK_(),(90,0,0),.0004,par=e)
def bar_(par,ang,R=.104,z0=.092,z1=.352,tw=0,w=.013,mis=0):
    """one brass bar of the cage: bowed round the glass, one screw at the foot, a knuckle on top"""
    b=brass(.22);f=lambda u,v:(lambda a,r:(r*math.sin(a),-r*math.cos(a),z0+(z1-z0)*v))(D(ang+tw*(v-.5))+(u-.5)*w/R,(lambda q:.100*(1-q)**2+2*q*(1-q)*(.150)+.060*q*q)(v)*R/.104+.004*math.cos((u-.5)*3))
    sheetm(f,5,40,b,par=par,th=.006)
    for v,k in((.03,1),(.97,0)):
        x,y,z=f(.5,v);a=ang+tw*(v-.5);n=(x*1.035,y*1.035,z)
        if k:screw(n,(90,0,a),par,.0085,30)
        else:lathe([(0,0),(.007,0),(.008,.003),(.005,.008),(0,.009)],b,n,(90,0,a),par,n=20)
def croft(x,y,z,s=1,no=38,bars=5,rot=0,lit=0,open_=0,first=0,tw=0):
    """a Croft lamp: stepped foot, tap, fat glass belly, five brass bars like a cage, vented cap"""
    e=empty((x,y,z),(0,0,rot),s);b=brass(.25);dk=pbr((.030,.085,.085),rough=.5) if not first else pbr((.42,.05,.03),rough=.5)
    lathe([(0,0),(.105,0),(.108,.006),(.104,.018),(.092,.024),(.090,.034),(.088,.060),(.072,.078),(.050,.086),(0,.086)],dk,par=e,n=96);[lathe([(R-.002,h),(R+.004,h+.002),(R+.004,h+.008),(R-.002,h+.010)],b,par=e,n=96) for R,h in((.104,.004),(.090,.026),(.070,.076))]
    lathe([(0,.084),(.056,.084),(.062,.090),(.062,.104),(.054,.110),(0,.110)],b,par=e,n=64) if not open_ else None
    if open_:   # the foot without its glass: a threaded collar, wide open, with the wick tube standing in the middle
        lathe([(.052,.084),(.060,.088),(.060,.124),(.056,.130),(.048,.130),(.046,.124),(.046,.090),(0,.090)],b,par=e,n=64);[ring(.0605,.0016,(0,0,.096+i*.008),b,par=e) for i in range(4)]
        CY(.044,.002,(0,0,.092),INK_(),par=e);lathe([(.0,.090),(.015,.090),(.015,.182),(.012,.186),(0,.186)],b,par=e,n=32);BX((.018,.004,.030),(0,0,.198),pbr((.95,.90,.74),rough=.9),bev=.001,par=e);CY(.004,.05,(.030,0,.150),b,(0,90,0),par=e);CY(.012,.004,(.056,0,.150),b,(0,90,0),par=e)
    CY(.007,.050,(.080,0,.098),b,(0,90,0),par=e);BX((.009,.012,.040),(.106,0,.098),b,bev=.003,par=e)
    if not open_:
        lathe([(.050,.108),(.066,.122),(.082,.155),(.087,.200),(.084,.245),(.070,.290),(.052,.322),(.046,.336)],GLOW() if lit else GLS(),par=e,n=96)
        if not lit:BX((.030,.006,.030),(0,-.082,.150),b,bev=.003,par=e);lathe([(0,.158),(.011,.158),(.0125,.170),(.008,.190),(0,.196)],pbr((.95,.90,.74),rough=.9),(0,-.082,0),par=e,n=24)
        if not lit:[sheetm(lambda u,v,a0=a0,wd=wd,h0=h0,h1=h1:(lambda a,R_:(R_*math.sin(a),-R_*math.cos(a),.140+h0+(h1-h0)*v))(D(a0+wd*(u-.5)*2-3*v),.0905-.012*(h0+(h1-h0)*v+.14-.2)**2*60),4,16,pbr((.95,.98,.97),rough=.9),par=e,th=0) for a0,wd,h0,h1 in((-32,2.2,.02,.115),(-24,1.0,.045,.095))]
        lathe([(0,.392),(.018,.392),(.030,.386),(.034,.376),(.050,.366),(.058,.350),(.054,.340),(.038,.336)],b,par=e,n=64);lathe([(0,.424),(.010,.422),(.014,.412),(.010,.402),(.016,.394),(.018,.390)],b,par=e,n=32)
        for i in range(10):a=math.radians(i*36);BX((.006,.004,.010),(.047*math.sin(a),-.047*math.cos(a),.361),INK_(),(24,0,math.degrees(a)),bev=0,par=e)
    if not open_:tube([(-.050*math.cos(D(q)),0,.366+.100*math.sin(D(q))) for q in range(0,181,12)],.0045,b,e);lathe([(.0075,-.022),(.0085,-.020),(.0085,.020),(.0075,.022)],wood('dark'),(0,0,.466),(0,90,0),e,n=24)
    [bar_(e,-68+i*(360/max(1,bars))+8+(16 if bars==5 else 0),tw=(0 if not tw else ((-1)**i)*tw)) for i in range(bars)]
    plate_no(str(no),(0,-.0945,.046),e,1.15);return e
def brickw(w=3.2,h=2.8,y=.62,z=1.3):plane(w,h,(0,y,z),LO.brick(),(90,0,0))
def paperw(w=3.2,h=2.8,y=.62,z=1.3):plane(w,h,(0,y,z),aged('wpO',.7,(1,1,1),0,0,.6,.85,shift=False),(90,0,0));wainscot(w,y)
def wainscot(w,y,z=.0,h=.92):
    o=wood('oak');k=wood('dark');BX((w,.03,h),(0,y-.015,z+h/2),o,bev=0);BX((w,.055,.05),(0,y-.03,z+h),k,bev=.008)
    BX((w,.040,.03),(0,y-.03,z+h-.10),k,bev=.005)
def desk0(wall='brick',felt=1,z=.74,y=.10):
    """a workbench seen from close, with its wall behind: every object card of this game stands here or on the shop's counter"""
    reset(800,1000,64,hs=.10);(brickw if wall=='brick' else paperw)();tablet(1.9,.86,y,z-.0225,'oak');LO.tiles(.004,3.4,3.0)
    if felt:v=felt__();v.location.z+=z if hasattr(v,'location') else 0
def L3(p=26,at=(0,.05,.85)):light((-.7,-1.0,1.9),at,.3,p,(1,.88,.68));light((.9,-.6,1.5),at,.45,p*.42,(.62,.80,.78));light((0,-.2,2.0),(0,.62,1.3),.4,p*.5,(1,.90,.70))
def tools(x,y,z,r=0):
    e=E3(x,y,z,r);st=steel(.3);w=wood('oak')
    CY(.012,.16,(0,0,.014),w,(0,90,0),par=e);BX((.040,.110,.036),(.085,0,.018),iron(),bev=.005,par=e);return e
def screwdr(x,y,z,r=0,s=1):
    """boxwood handle, brass collar, flat blade"""
    e=E3(x,y,z,r,s);f=empty((0,0,.017),(0,90,0));f.parent=e;lathe([(0,-.155),(.010,-.155),(.016,-.146),(.0165,-.125),(.012,-.110),(.016,-.090),(.017,-.060),(.013,-.035),(.009,-.028)],P._aged('dark_wood',.3,(2.9,2.1,1.0),.03,.1,.3,.4,(.9,.7,.4)),par=f,n=48);lathe([(.0095,-.030),(.0105,-.028),(.0105,-.012),(.007,-.008)],brass(.25),par=f,n=48)
    lathe([(.0045,-.012),(.0045,.115),(.0035,.120)],steel(.25),par=f,n=24);BX((.003,.016,.040),(0,0,.138),steel(.25),bev=.0012,par=f);return e
def pencil_(x,y,z,r=0,s=1):
    e=E3(x,y,z,r,s);f=empty((0,0,.008),(0,90,0));f.parent=e;lathe([(0,-.12),(.008,-.12),(.008,.070)],pbr((.030,.030,.040),rough=.5),par=f,n=6);lathe([(.0082,-.120),(.0088,-.118),(.0088,-.104),(.0082,-.102)],brass(.25),par=f,n=24);lathe([(.008,.070),(.0025,.100)],pbr((.85,.62,.34),rough=.9),par=f,n=24);lathe([(.0028,.099),(0,.112)],INK_(),par=f,n=16);return e
def glass(x,y,z,c,r=0,s=1,tilt=0):
    """a square pane of coloured glass in a brass frame"""
    e=empty((x,y,z),(tilt,0,r),s);b=brass(.25);BX((.096,.096,.004),(0,0,.006),pbr(c,rough=.25,emit=.10,ecol=c),bev=0,par=e);[(BX((.116,.012,.012),(0,q*.052,.006),b,bev=.002,par=e),BX((.012,.116,.012),(q*.052,0,.006),b,bev=.002,par=e)) for q in(-1,1)];[screw((x_*.052,y_*.052,.012),(0,0,0),e,.0042,35) for x_ in(-1,1) for y_ in(-1,1)]
    [sheetm(lambda u,v,x=x,w_=w_,h_=h_:(x+u*w_+v*.020,-.034+v*h_,.0088),2,2,pbr((.95,.96,.96),rough=.9),par=e,th=0) for x,w_,h_ in((-.038,.006,.044),(-.026,.0025,.034))];lathe([(.0050,0),(.0062,.006),(.0085,.050),(.0070,.070),(0,.073)],wood('dark'),(0,-.058,.006),(90,0,0),e,n=32);return e
def valve(x,y,z,s=1,rot=(0,0,0),m=None,notch=9,rings=3,hole='sq',big=1):
    """the valve: a notched head with a square hole, a stem with rings, a tapered foot. The same everywhere."""
    e=empty((x,y,z),rot,s);b=m or brass(.22);pts=[]
    for i in range(notch*8):
        a=2*math.pi*i/(notch*8);t=(i%8)/8;pts.append((a,.050 if t<.62 else .042))
    def head(bm):
        lo=[bm.verts.new((r*math.cos(a),r*math.sin(a),0)) for a,r in pts];hi=[bm.verts.new((r*math.cos(a),r*math.sin(a),.020)) for a,r in pts];n=len(pts);bm.faces.new(lo[::-1]);bm.faces.new(hi);[bm.faces.new((lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i])) for i in range(n)]
    mk(head,b,(0,0,0),(0,0,0),e,False);lathe([(.026,.0205),(.030,.0205),(.030,.0235),(.026,.0235)],b,par=e,n=48);(BX((.021,.021,.003),(0,0,.0245),INK_(),bev=0,par=e) if hole=='sq' else BX((.036,.009,.003),(0,0,.0245),INK_(),bev=0,par=e) if hole=='sl' else lathe([(0,0),(.013 if hole=='ro' else .017,0),(.013 if hole=='ro' else .017,.003),(0,.003)],INK_(),(0,0,.023),par=e,n=40 if hole=='ro' else 6))
    big and lathe([(0,-.018),(.043,-.018),(.043,-.030),(0,-.030)],b,par=e,n=64);lathe([(0,0),(.018,0),(.018,-.030)]+[q for i in range(rings) for q in((.018,-.034-i*.016),(.026,-.036-i*.016),(.026,-.044-i*.016),(.018,-.046-i*.016))]+[(.018,-.034-rings*.016-.004),(.020,-.036-rings*.016-.004),(.012,-.066-rings*.016-.004),(0,-.066-rings*.016-.004)],b,par=e,n=48);return e
def gear(x,y,z,R,m,rot=(90,0,0),n=None,par=None,a=0,axle=1):
    n=n or round(R*115);e=empty((x,y,z),rot);e.parent=par;q=[]
    for i in range(n):
        for d,r in((.0,R*.90),(.16,R*1.06),(.44,R*1.06),(.60,R*.90)):t=2*math.pi*(i+d)/n+a;q.append((r*math.cos(t),r*math.sin(t)))
    def f(bm):
        lo=[bm.verts.new((*p,0)) for p in q];hi=[bm.verts.new((*p,.022)) for p in q];N=len(q);bm.faces.new(lo[::-1]);bm.faces.new(hi);[bm.faces.new((lo[i],lo[(i+1)%N],hi[(i+1)%N],hi[i])) for i in range(N)]
    mk(f,m,(0,0,0),(0,0,0),e,False);lathe([(R*.70,.0224),(R*.74,.026),(R*.80,.026),(R*.83,.0210)],m,par=e,n=64)
    for i in range(5):t=2*math.pi*i/5+a;CY(R*.13,.002,(R*.46*math.cos(t),R*.46*math.sin(t),.0228),INK_(),par=e)
    lathe([(0,.022),(R*.2,.022),(R*.2,.034),(0,.034)],m,par=e,n=32);screw((0,0,.034),(0,0,0),e,.012,a*57);return e
def news_(x,y,z,r=0,s=1,t='THE LANTERN'):news((x,y,z),r,None,t)
# ------------------------------------------------------------------ rooms
def parlour(w=3.7,d=3.6,rg=1):
    reset(800,1000,64,hs=.07);wd,dk=wood('oak'),wood('dark');rooms.wal=lambda:dk;room(w,d,3.0,pbr((.01,.006,.004)),aged('wpO',.7,(1,1,1),0,0,.6,.85,shift=False),wd,wh=1.0,trim=dk,ceil=(.55,.50,.42));LO.parquet(w,d,wood('oak'),L=.42,B=.084)
    if rg:BX((2.5,2.0,.010),(0,-.02,.005),pbr((.05,.01,.008),rough=1),bev=.003);LO.carpet('rugLon.png',2.496,1.996,0,-.02,.0107)
def fogwin(x,y,z=1.7,w=1.0,h=1.3,c=GR,cols=3):
    window(x,y,z,w,h,frame=wood('dark'),img='fog2',strength=1.15,cols=cols)
    if c:
        m=cloth(c)
        for q in(-1,1):X=x+q*(w/2+.16);sheetm(lambda u,t,X=X:(X+(u-.5)*.34,y-.10+.030*math.sin(u*24),.06+t*(z+h/2+.10)),70,6,m,th=.01)
        CY(.016,w+.9,(x,y-.10,z+h/2+.17),brass(.25),(0,90,0));[lathe([(0,0),(.028,.010),(.034,.030),(.022,.055),(0,.062)],brass(.25),(x+q*(w/2+.45),y-.10,z+h/2+.17),(0,90*q,0)) for q in(-1,1)]
def k10():
    parlour();fogwin(.55,1.79);BX((1.3,.30,.045),(.55,1.60,.86),wood('oak'),bev=.008);[BX((.05,.24,.16),(.55+q*.5,1.62,.77),wood('dark'),bev=.008) for q in(-1,1)];croft(.62,1.58,.885,.92,1,5,14,first=1);tag('34',(.62,1.44,1.05))
    LO.drawers(-1.18,1.50,0,.92,wood('oak'),wood('dark'));tomes(-1.55,-1.20,1.50,.72,8,.22);G.hatbox(E3(-.92,1.46,.72,8,.55)) if 0 else hatbox(-.92,1.48,.72,.13,.13,(.40,.05,.06))
    lathe([(0,.70),(.46,.70),(.47,.715),(.46,.735),(0,.735)],wood('oak'),(-.18,.42,0),n=96);lathe([(.07,0),(.05,.10),(.045,.55),(.10,.70),(0,.70)],wood('dark'),(-.18,.42,0),n=48)
    for a in(30,150,270):BX((.40,.06,.05),(-.18+.17*math.cos(D(a)),.42+.17*math.sin(D(a)),.05),wood('dark'),(0,0,a),bev=.014)
    croft(-.28,.44,.735,1.08,38,5,-8);tag('21',(-.28,.28,.94));news((.02,.26,.742),-14,None,'THE GAZETTE',1) if 0 else flatcard(.06,.24,.738,-14,.20,.28);tag('13',(.07,.22,.75));fold(.16,.24,.012,(.86,.78,.56),(-.02,.62,.737),30,None,1);tag('14',(-.02,.60,.76))
    chair(.98,.35,-62);fold(.34,.40,.05,(.42,.05,.06),(.98,.34,.50),24,None,3,(.80,.52,.14));pencil_(.42,-.62,.014,24,1.5);tag('6',(.42,-.62,.03));screwdr(-.92,-.34,.014,-40,1.25);tag('5',(-.92,-.34,.03))
    warm(62,-.9,-1.4,2.3);light((-.6,-.4,2.6),(-1.0,1.6,1.6),.6,44,(1,.90,.68));light((.5,1.3,2.3),(0,.4,.6),.7,18,(.84,.92,.78));light((.9,-1.2,2.2),(.3,1,.8),.6,18,(1,.88,.68));cam((.30,-2.45,1.74),(-.04,.62,.86),32);out('k10')
def k71():
    """the last picture: lamp number 1 alight by the window, two chairs, two cups"""
    parlour();window(.0,1.79,1.75,1.15,1.35,frame=wood('dark'),img='evening',strength=.9,cols=3);m=cloth(GR)
    for q in(-1,1):X=q*.76;sheetm(lambda u,t,X=X:(X+(u-.5)*.38,1.69+.030*math.sin(u*24),.06+t*2.55),70,6,m,th=.01)
    CY(.016,2.1,(0,1.69,2.60),brass(.25),(0,90,0));BX((1.5,.30,.045),(0,1.60,.90),wood('oak'),bev=.008);[BX((.05,.24,.16),(q*.55,1.62,.81),wood('dark'),bev=.008) for q in(-1,1)]
    croft(-.04,1.56,.925,1.35,1,5,-6,first=1,lit=1)
    lathe([(0,.62),(.36,.62),(.37,.635),(.36,.655),(0,.655)],wood('oak'),(0,.50,0),n=96);lathe([(.07,0),(.05,.10),(.045,.50),(.10,.62),(0,.62)],wood('dark'),(0,.50,0),n=48);[BX((.34,.06,.05),(.15*math.cos(D(a)),.50+.15*math.sin(D(a)),.05),wood('dark'),(0,0,a),bev=.014) for a in(30,150,270)]
    for x,y,r in((-.17,.46,150),(.17,.42,-20)):load('tea_set_01',(x,y,.657),(0,0,r),1.35,only=['cup_small_01']);lathe([(0,0),(.05,.0),(.078,.010),(.080,.013),(.05,.006),(0,.005)],enamel((.80,.78,.70)),(x,y,.656),n=60)
    fold(.24,.30,.008,(.86,.82,.70),(.03,.64,.66),-12,None,1);valve(-.02,.36,.690,.62,(66,0,-20));chair(-.86,.42,62);chair(.86,.38,-62);light((-.04,1.40,1.35),(0,.2,.6),.06,30,(1,.72,.30))
    warm(54,-.9,-1.4,2.3);light((.9,-1.0,2.3),(.6,1.2,1.0),.6,30,(1,.88,.68));cam((.06,-2.45,1.70),(.0,.7,1.0),32);out('k71')
def shelves(X,Y,w,n=5,z0=.30,dz=.44,seed=1,lamps=1,skip=()):
    k=wood('dark');o=wood('oak');random.seed(seed);[BX((.05,.34,z0+n*dz-.10),(X+q*w/2,Y,(z0+n*dz-.10)/2),k,bev=.006) for q in(-1,1)]
    for i in range(n):
        z=z0+i*dz-.02;BX((w,.32,.032),(X,Y,z),o,bev=.005);x=X-w/2+.15
        while x<X+w/2-.12:
            c=random.random()
            if (i,round((x-X+w/2)/.24)) in skip:pass
            elif c<.62 and lamps:oldlamp(x,Y-.01,z+.016,random.choice((0,1,2)),random.uniform(.72,.86))
            elif c<.80:P._box((.17,.17,.13),(x,Y-.02,z+.081),wood('oak'),bev=.005)
            else:jar_=lathe([(0,0),(.055,0),(.058,.01),(.058,.13),(.050,.14),(.052,.15),(0,.155)],enamel(random.choice(((.03,.14,.13),(.50,.24,.05),(.42,.05,.04)))),(x,Y-.02,z+.016),n=48)
            x+=.225
def oldlamp(x,y,z,k,s=1):
    """three other lamps, plain ones: square lantern, tall chimney, shaded lamp"""
    e=E3(x,y,z,k*9-6,s);b=brass(.25);d=iron()
    if k==0:
        BX((.15,.15,.02),(0,0,.01),d,bev=.004,par=e);BX((.115,.115,.17),(0,0,.105),GLS(),bev=0,par=e);[BX((.012,.012,.18),(u*.062,v*.062,.11),b,bev=.002,par=e) for u in(-1,1) for v in(-1,1)];BX((.15,.15,.016),(0,0,.20),b,bev=.004,par=e);lathe([(.075,.206),(.030,.250),(.030,.262),(0,.262)],d,par=e,n=4);ring(.026,.005,(0,0,.282),b,(90,0,0),par=e)
    elif k==1:
        lathe([(0,0),(.060,0),(.062,.010),(.030,.030),(.022,.060),(.040,.085),(.040,.10),(0,.10)],b,par=e,n=48);lathe([(.026,.10),(.036,.13),(.026,.18),(.022,.30)],GLS(),par=e,n=48);ring(.0235,.004,(0,0,.30),b,par=e)
    else:
        lathe([(0,0),(.055,0),(.055,.012),(.014,.030),(.012,.14),(0,.14)],b,par=e,n=48);lathe([(.075,.135),(.070,.142),(.034,.235),(.030,.235)],enamel((.03,.20,.13)),par=e,n=64)
def k31():
    reset(800,1000,64,hs=.07);wd,dk=wood('oak'),wood('dark');rooms.wal=lambda:dk;room(3.6,3.4,2.9,pbr((.05,.05,.05)),LO.brick(),None,ceil=(.50,.46,.40));LO.tiles(.004,3.6,3.4)
    shelves(-1.28,1.50,.95,5,.30,.46,3,skip=((2,1),(2,2)));hooks(-.60,1.69,1.80,1,.1);cr=crank(-.60,1.66,1.60,0,1.35);cr.rotation_euler=(D(90),D(80),0);tag('9',(-.60,1.60,1.66));shelves(1.28,1.50,.95,5,.30,.46,7);shelves(.0,1.52,.02,1) if 0 else None
    signl(0,1.42,.02,.92);tag('28',(.0,1.10,1.0))
    BX((2.5,.62,.05),(-.35,.22,.94),wd,bev=.010);BX((2.4,.50,.86),(-.35,.26,.46),wd,bev=.006);[panel(.66,.62,(-1.1+i*.78,.0,.48),m=wd,t=dk) for i in range(3)]
    fold(.24,.32,.010,(.90,.84,.66),(-.10,.12,.968),8,None,1);tag('35',(-.10,.12,.99));till(-.98,.26,.965);oldlamp(.44,.30,.965,2,1.1)
    [CY(.004,.36,(x,.5,2.60),iron()) for x in(-.75,.75)];[oldlamp(x,.5,2.16,0,1.1) for x in(-.75,.75)]
    warm(46,-.9,-1.4,2.3);light((0,.6,2.6),(0,1.6,1.2),.5,26,(1,.86,.62));light((1.1,-.9,2.2),(1.2,1.5,1.2),.5,18,(1,.88,.68));cam((.42,-2.62,1.66),(-.02,.7,1.10),30);out('k31')
def till(x,y,z):
    e=E3(x,y,z,10);b=brass(.25);BX((.34,.30,.14),(0,0,.07),wood('dark'),bev=.008,par=e);BX((.30,.02,.09),(0,-.155,.065),wood('oak'),bev=.005,par=e);knob((0,-.166,.065),(90,0,0),e,.7);BX((.30,.20,.17),(0,.04,.225),b,bev=.018,par=e);BX((.24,.012,.06),(0,-.066,.262),enamel((.93,.88,.74)),bev=.002,par=e)
    for i in range(5):
        for j in range(2):CY(.013,.012,(-.10+i*.05,-.075-j*.030,.165+(1-j)*.018),enamel((.93,.88,.74)),(60,0,0),par=e)
def crank(x,y,z,r=0,s=1):
    e=E3(x,y,z,r,s);i=iron();BX((.030,.030,.075),(-.10,0,.0),steel(.3),(0,90,0),bev=.003,par=e);tube([(-.07,0,0),(0,0,0),(.010,.010,0),(.010,.10,0),(.020,.112,0),(.05,.112,0)],.0095,i,e);f=empty((.05,.112,0),(0,90,0));f.parent=e;lathe([(.010,0),(.017,.008),(.019,.045),(.015,.082),(0,.088)],wood('oak'),par=f,n=48);lathe([(.011,-.004),(.015,-.002),(.015,.008),(.011,.010)],brass(.25),par=f,n=32);return e
def signl(x,y,z,s=1):
    """the turning sign: a big flat wooden lamp on a post, gilt edges, a square hole in its foot"""
    e=E3(x,y,z,0,s);b=brass(.25);w=wood('dark');o=enamel((.03,.20,.13));BX((.56,.40,.16),(0,0,.08),w,bev=.012,par=e);BX((.50,.36,.03),(0,0,.175),wood('oak'),bev=.006,par=e);BX((.075,.012,.075),(.0,-.203,.085),b,bev=.003,par=e);BX((.040,.012,.040),(0,-.206,.085),INK_(),bev=0,par=e)
    CY(.030,.30,(0,0,.33),b,par=e)
    def slab(P_,m,y0,t):
        def f(bm):
            A=[bm.verts.new((px,y0,pz)) for px,pz in P_];B=[bm.verts.new((px,y0+t,pz)) for px,pz in P_];n=len(P_);bm.faces.new(A);bm.faces.new(B[::-1]);[bm.faces.new((A[i],B[i],B[(i+1)%n],A[(i+1)%n])) for i in range(n)]
        mk(f,m,(0,0,0),(0,0,0),e,False)
    belly=[(.31*math.cos(D(a))*(1 if abs(math.cos(D(a)))<.99 else 1),.95+.34*math.sin(D(a))) for a in range(-60,61,10)];belly=belly+[(-a,c) for a,c in belly[::-1]]
    slab([(-.26,.46),(.26,.46),(.26,.54),(.17,.655),(-.17,.655),(-.26,.54)],b,-.05,.10);slab(belly,b,-.045,.09);slab([(a*.90,.95+(c-.95)*.93) for a,c in belly],pbr((.98,.74,.30),rough=.8),-.052,.02);slab([(-.17,1.245),(.17,1.245),(.24,1.32),(.10,1.40),(.10,1.46),(-.10,1.46),(-.10,1.40),(-.24,1.32)],b,-.05,.10)
    for q in(-1,0,1):BX((.022,.014,.62),(q*.13,-.060,.95),o,(0,q*4,0),bev=.004,par=e)
    text('OLD LAMPS',.066,(0,-.058,.505),INK_(),(90,0,0),.001,par=e);return e
def vice(x,y,z,r=0):
    e=E3(x,y,z,r);m=iron();s=steel(.3);BX((.16,.20,.05),(0,0,.025),m,bev=.008,par=e);BX((.07,.09,.10),(0,.05,.10),m,bev=.008,par=e);BX((.20,.035,.075),(0,.03,.17),m,bev=.006,par=e);BX((.20,.035,.075),(0,-.06,.17),m,bev=.006,par=e);CY(.013,.16,(0,-.12,.10),s,(90,0,0),par=e);CY(.008,.17,(0,-.19,.10),s,(0,90,0),par=e);[BX((.17,.006,.020),(0,q,.195),s,bev=.001,par=e) for q in(.011,-.041)]
def bench2(x,y,w=2.2,d=.72,h=.86):
    wd,dk=wood('oak'),wood('dark');BX((w,d,.075),(x,y,h),wd,bev=.010);BX((w-.08,.03,.14),(x,y-d/2+.02,h-.10),dk,bev=.008);[BX((.10,.10,h-.04),(x+q*(w/2-.10),y+r*(d/2-.08),h/2-.02),dk,bev=.010) for q in(-1,1) for r in(-1,1)];BX((w-.24,d-.2,.035),(x,y,.24),wd,bev=.006);return h+.0375
def stove(x,y,s=1):
    e=E3(x,y,0,-14,s);i=iron();b=brass(.25);lathe([(0,.14),(.20,.14),(.22,.17),(.20,.20),(.19,.62),(.22,.65),(.22,.70),(0,.70)],i,par=e,n=64);[CY(.018,.15,(q*.13,r*.13,.07),i,par=e) for q in(-1,1) for r in(-1,1)];BX((.17,.03,.19),(0,-.192,.42),i,bev=.010,par=e);BX((.11,.03,.035),(0,-.205,.44),GLOW(),bev=.003,par=e);knob((.06,-.21,.36),(90,0,0),e,.6);CY(.055,2.3,(0,.05,1.83),i,par=e);[lathe([(.055,z),(.066,z+.005),(.066,z+.025),(.055,z+.03)],b,(0,.05,0),par=e,n=48) for z in(.74,1.5)]
def k45():
    reset(800,1000,64,hs=.07);wd,dk=wood('oak'),wood('dark');rooms.wal=lambda:dk;room(3.4,3.2,2.9,pbr((.05,.05,.05)),LO.brick(),None,ceil=(.50,.46,.40));floorb(3.4,3.2)
    # the skylight, open on the fog, and its ladder
    BX((1.0,.9,.05),(.10,.75,2.86),dk,bev=.01);plane(.86,.76,(.10,.75,2.83),pbr((.50,.56,.36),rough=1,emit=.6,ecol=(.62,.68,.42)),(180,0,0));[(BX((.045,.045,2.95),(q*.21+.10,1.02,1.42),wd,(9,0,0),bev=.006)) for q in(-1,1)];[CY(.016,.42,(.10,1.22-.158*(.25+i*.29),.25+i*.29),wd,(0,90,0)) for i in range(9)]
    # camp bed with its blanket, bench with letter, map, red pane
    e=E3(-1.05,.42,0,0);[CY(.018,1.86,(q*.34,0,.40),dk,(90,0,0),par=e) for q in(-1,1)];BX((.66,1.80,.03),(0,0,.41),cloth((.50,.44,.30)),bev=.01,par=e)
    for y in(-.72,0,.72):[BX((.035,.035,.60),(q*.0,y,.21),dk,(0,q*50,0),bev=.004,par=e) for q in(-1,1)]
    fold(.62,.86,.045,GR,(-1.05,.06,.43),0,None,3,(.80,.52,.14));pillow((-1.05,1.05,.47),(6,0,0),.50,.32,.11,(.90,.86,.74))
    z=bench2(.98,1.06,1.15,.62,.80);fold(.30,.20,.006,(.93,.86,.66),(.72,.92,z+.002),12,None,1);tag('19',(.72,.90,z+.02));mapsheet(1.12,1.12,z+.003,-10,.42);tag('48',(1.14,1.05,z+.02));glass(1.42,.86,z,(.75,.045,.035),16,1.0);tag('3',(1.42,.84,z+.02));oldlamp(.60,1.22,z,1,1.0);mugz=G.mug(E3(.92,.84,z,0,.8)) if 0 else None
    stove(-.42,1.30,.92);BX((.9,.24,.03),(1.0,1.48,1.72),wd,bev=.006);[oldlamp(.68+i*.30,1.46,1.735,(1,0,2)[i],.8) for i in range(3)]
    warm(44,-.8,-1.4,2.2);light((.1,.7,2.6),(0,.3,.4),.6,34,(.90,.95,.76));light((.9,-.6,2.2),(1.0,1.1,.9),.4,16,(1,.88,.68));BX((.42,.32,.28),(.02,.10,.14),wd,(0,0,14),bev=.008);oldlamp(.02,.10,.28,0,1.1);BX((.22,.30,.10),(-.52,-.30,.05),leather((.30,.14,.05)),(0,0,-20),bev=.02);hooks(-.62,1.57,1.72,2,.2);cam((.30,-2.15,1.86),(.06,.62,.86),30);out('k45')
def mapsheet(x,y,z,r,w=.42):
    e=E3(x,y,z,r);BX((w,w*.78,.003),(0,0,0),pbr((.90,.82,.60),rough=.95),bev=0,par=e);k=pbr((.45,.34,.20),rough=1);[BX((.0022,w*.74,.0006),(-w*.42+i*w*.14,0,.0022),k,(0,0,4*(i%3-1)),bev=0,par=e) for i in range(7)];[BX((w*.94,.0022,.0006),(0,-w*.30+i*w*.13,.0022),k,(0,0,3*(i%3-1)),bev=0,par=e) for i in range(5)];sheetm(lambda u,v:((u-.5)*w*.96,w*.28+.018*math.sin(u*7)+(v-.5)*.035,.0030),30,2,pbr((.42,.66,.70),rough=.9),par=e,th=0);random.seed(4)
    for i in range(8):X,Y=random.uniform(-.42,.42)*w,random.uniform(-.33,.18)*w;lathe([(0,0),(.0035,0),(.005,.010),(.0035,.016),(0,.017)],enamel((.66,.05,.04)),(X,Y,.002),par=e,n=16)
def roofs(y0,n=7,seed=2,z=-1.0,col=None,lit=.4):
    """a row of houses across the way, no two alike: brick, painted plaster, stone bands, rain pipes; sash windows of two panes, one above the other, with curtains and blinds"""
    random.seed(seed);R=random.Random(seed+40);x=-4.6;br=LO.brick();cr=pbr((.95,.90,.74),rough=.8);st=pbr((.80,.74,.58),rough=.8);sl=pbr((.10,.13,.15),rough=.9);dk=pbr((.05,.09,.13),rough=.6);ir=pbr((.05,.07,.08),rough=.6)
    PL=[None,(.62,.50,.30),None,(.36,.44,.40),None,(.66,.56,.42),None];CU=[(.52,.12,.07),(.70,.50,.16),(.13,.32,.30),(.72,.66,.50)]
    for i in range(n):
        w=random.uniform(1.15,1.5);h=random.uniform(2.3,3.1);X_=x+w/2;pl=PL[(i+seed)%7];wall=pbr(pl,rough=.95) if pl else br;f=y0-.30
        BX((w,.6,h),(X_,y0,z+h/2),wall,bev=0);BX((w+.06,.68,.08),(X_,y0,z+h),cr if pl else wood('dark'),bev=.01)
        for k in range(3):BX((w,.03,.05),(X_,f-.012,z+h-.87-k*.78),st if not pl else cr,bev=.004)
        if i%2:tube([(x+.05,f-.05,z),(x+.05,f-.05,z+h-.10),(x+.05,f-.02,z+h-.02)],.022,ir);[BX((.07,.03,.03),(x+.05,f-.03,z+h-.5-k*.78),ir,bev=0) for k in range(3)]
        sheetm(lambda u,v,x=x,w=w,h=h:(x+u*w,y0-.34+v*.55,z+h+.04+v*.42),2,2,sl,th=.02);cx=x+w*random.choice((.22,.78));BX((.26,.26,.62),(cx,y0+.05,z+h+.42),br,bev=.01);BX((.31,.31,.05),(cx,y0+.05,z+h+.71),st,bev=.006)
        for q in((-1,1) if i%3 else (-1,0,1)):lathe([(.040,0),(.046,.02),(.034,.10+.05*R.random()),(.040,.18+.04*(i%2))],pbr((.50,.20,.10),rough=.9),(cx+q*(.065 if i%3 else .085),y0+.05,z+h+.73),n=24)
        for a in(-.27,.27):
            for b in range(3):
                Z=z+h-.48-b*.78
                if Z<z+.1:continue
                on=random.random()<lit;W=X_+a*w;BX((.36,.05,.52),(W,y0-.31,Z),cr,bev=.004);BX((.29,.05,.45),(W,y0-.32,Z),GLOW() if on else dk,bev=0);BX((.29,.055,.026),(W,y0-.325,Z),cr,bev=0)
                BX((.42,.10,.035),(W,y0-.34,Z-.28),st,bev=.004);BX((.42,.06,.05),(W,y0-.33,Z+.285),st if not pl else cr,bev=.004)
                g=R.random();c=pbr(CU[R.randrange(4)],rough=.9)
                if on:continue
                if g<.42:[sheetm(lambda u,v,q=q,W=W,Z=Z:(W+q*(.145-u*(.052+.040*v**3)),y0-.3465-.004*math.sin(u*19),Z-.222+v*.444),10,8,c,th=0) for q in(-1,1)]
                elif g<.72:H_=(.12,.20,.30)[R.randrange(3)];BX((.288,.004,H_),(W,y0-.347,Z+.222-H_/2),pbr((.86,.74,.48),rough=.9),bev=0);BX((.30,.008,.014),(W,y0-.348,Z+.222-H_),wood('dark'),bev=0)
        x+=w+.02
def fogback():back_('fog2.png',60,zoom=1.0,dy=.0)
def k47():
    reset(800,1000,64,hs=.12);floorb(6,3.4,.2);roofs(6.4,7,5,-1.9,lit=.25);k=wood('dark');br=LO.brick();b=brass(.25)
    BX((6,.30,.55),(0,1.75,.27),br,bev=0);BX((6,.40,.07),(0,1.75,.585),pbr((.70,.64,.50),rough=.9),bev=.012)
    # the iron chair, the lamp with its shutter, the ladder through the hatch, a chimney
    e=E3(-.62,.42,0,150,1.0);i=iron();lathe([(0,.44),(.20,.44),(.21,.455),(.20,.47),(0,.47)],i,par=e,n=64);[tube([(q*.16,r*.15,.45),(q*.20,r*.20,0)],.013,i,e) for q in(-1,1) for r in(-1,1)];tube([(-.17,.17,.46),(-.19,.21,.80),(-.10,.23,.95),(.10,.23,.95),(.19,.21,.80),(.17,.17,.46)],.013,i,e);[tube([(q*.07,.17,.47),(q*.075,.225,.95)],.008,i,e) for q in(-1,0,1)]
    BX((.44,.34,.30),(.52,1.02,.15),wood('oak'),bev=.008);[BX((.46,.012,.030),(.52,.845,z),k,bev=.003) for z in(.03,.27)];shutl(.52,1.02,.30,1.35);tag('52',(-.10,1.6,1.40))
    BX((.95,.62,1.55),(-1.72,1.05,.78),br,bev=0);BX((1.05,.72,.10),(-1.72,1.05,1.58),pbr((.70,.64,.50),rough=.9),bev=.012);[lathe([(.085,0),(.10,.03),(.075,.30),(.088,.33)],pbr((.50,.20,.10),rough=.9),(-1.72+q*.22,1.05,1.63),n=32) for q in(-1,1)]
    BX((.80,.10,.10),(1.05,.30,.05),k,bev=.01);[BX((.055,.055,1.5),(1.05+q*.22,.50,.55),wood('oak'),(14,0,0),bev=.006) for q in(-1,1)];[CY(.016,.44,(1.05,.42+.066*j,.35+j*.27),wood('oak'),(0,90,0)) for j in range(4)]
    light((-1.4,-1.8,3.0),(0,.8,.4),.7,120,(1,.88,.66));light((2,3,5),(0,6.4,1),1.5,420,(.90,.94,.72));light((1.4,-.6,2.6),(.2,1,.2),.8,130,(1,.90,.70));light((-.2,.2,3.2),(0,1.2,0),.8,90,(1,.90,.70));cam((.10,-2.35,1.95),(.0,1.5,.98),30);fogback();out('k47',low=60)
def shutl(x,y,z,s=1,lit=1):
    """a signalling lamp: square body, round front with slats, handle on the side"""
    e=E3(x,y,z,-10,s);d=enamel((.03,.20,.13));b=brass(.25);BX((.17,.15,.19),(0,0,.105),d,bev=.008,par=e);BX((.19,.17,.018),(0,0,.009),wood('dark'),bev=.004,par=e);lathe([(.055,.20),(.050,.23),(.030,.24),(.030,.262),(.050,.27),(0,.285)],d,par=e,n=48);BX((.132,.014,.132),(0,.080,.108),b,bev=.004,par=e);BX((.112,.014,.112),(0,.083,.108),GLOW(),bev=0,par=e);[BX((.112,.010,.012),(0,.092,.066+i*.021),b,(35,0,0),bev=.002,par=e) for i in range(5)];BX((.012,.10,.012),(.096,.0,.15),b,bev=.003,par=e);lathe([(0,0),(.011,.004),(.011,.03),(0,.034)],wood('dark'),(.098,-.05,.15),(90,0,0),e,n=24);ring(.045,.006,(0,0,.32),b,(90,0,0),par=e);return e
def flags(w=3.6,d=4.6,y=-.2):
    """big flagstones: the floor of everything that lies under the street"""
    random.seed(3);st=pbr((.62,.56,.44),rough=1);n=int(w/.62)+2;[BX((.60,.44,.03),(-w/2+i*.62+(j%2)*.30,y+d/2-j*.46,-.011),st,(random.uniform(-.4,.4),0,0),bev=.012) for i in range(n) for j in range(int(d/.46)+1)]
def cellar():
    reset(800,1000,64,hs=.07);dk=wood('dark');rooms.wal=lambda:dk;room(3.4,3.2,2.7,pbr((.05,.05,.05)),LO.brick(),None,ceil=(.50,.46,.40));flags();st=pbr((.62,.58,.48),rough=.95)
    [BX((.80,.30,.20*(i+1)),(-1.28,-.10+i*.30,.10*(i+1)),st,bev=.012) for i in range(6)];BX((.06,1.9,.06),(-.86,.65,1.45),dk,(33,0,0),bev=.01);[BX((.05,.05,.95),(-.86,-.10+i*.75,.55+i*.50),dk,bev=.006) for i in range(3)]
def rods(e,on=0):
    b=brass(.22)
    for k in range(8):
        x=-.35+k*.10;a=(-22,14,-9,24,-17,8,-26,12)[k];h=(.30,.38,.26,.34,.40,.28,.32,.24)[k];t=math.sin(D(a));tube([(x,.02*(k%2),0),(x,.02*(k%2),h*.42),(x+t*h*.62,.02*(k%2),h)],.0060,b,e);lathe([(0,0),(.014,0),(.015,.005),(.009,.013),(0,.014)],b,(x,.02*(k%2),0),par=e,n=24)
    BX((.80,.20,.02),(0,0,-.010),wood('dark'),bev=.004,par=e)
def pipes(on=0):
    b=brass(.25);c=pbr((.62,.24,.09),.8,.35);Y=1.52
    for P_ in([(.62,Y,2.35),(1.30,Y,2.35)],[(.62,Y,2.35),(.62,Y,1.62)],[(.62,Y,1.62),(1.05,Y,1.62)],[(1.05,Y,1.62),(1.05,Y,1.05)],[(1.30,Y,2.35),(1.30,Y,.0)],[(1.05,Y,1.05),(1.30,Y,1.05)]):
        x0,_,z0=P_[0];x1,_,z1=P_[1];CY(.028,abs(x1-x0)+abs(z1-z0),((x0+x1)/2,Y,(z0+z1)/2),c,(0,90 if x1!=x0 else 0,0))
    for x,z in((.62,2.35),(1.30,2.35),(.62,1.62),(1.05,1.62),(1.05,1.05),(1.30,1.05)):BX((.085,.085,.085),(x,Y,z),b,bev=.018);[CY(.040,.022,(x+q*.055,Y,z),b,(0,90,0)) for q in(-1,1)]
    e=empty((.84,1.44,1.62),(90,0,0));gear(0,0,0,.075,enamel((.66,.05,.04)),(0,0,0),12,e);
def k64(on=0,n='k64'):
    cellar();pipes(on);z=bench2(.42,.86,1.55,.62,.80);e=E3(.30,.86,z+.021,-4,1.0);rods(e,on);LO.glamp(1.02,.92,z,1.15,on);vice(-.18,.72,z,14) if 0 else None;BX((.36,.26,.24),(.10,.86,.38),wood('oak'),bev=.008);[lathe([(0,0),(.06,0),(.06,.13),(.052,.14),(.052,.15),(0,.155)],enamel(c_),(.66+i*.16,.86,.258),n=48) for i,c_ in enumerate(((.03,.14,.13),(.50,.24,.05),(.42,.05,.04)))]
    if on:light((.98,.60,z+.42),(-.6,1.5,1.4),.02,34,(1,.78,.42));light((-.5,-1.3,2.1),(0,.6,.6),.4,16,(1,.88,.68))
    else:warm(44,-.4,-1.4,2.2);light((1.0,-.8,2.0),(.6,1.2,1.1),.4,18,(.66,.82,.78))
    light((0,.3,2.5),(0,.9,.8),.5,18,(1,.88,.68));cam((.36,-2.35,1.66),(.06,.7,.98),32);out(n)
def k64b():k64(1,'k64b')
def k72():
    reset(800,1000,64,hs=.07);wd,dk=wood('oak'),wood('dark');rooms.wal=lambda:dk;room(3.8,3.6,2.7,pbr((.05,.05,.05)),LO.brick(),None,ceil=(.50,.46,.40));LO.tiles(.004,3.8,3.6);b=brass(.25);[BX((.16,3.6,.16),(q,0,2.62),dk,bev=.012) for q in(-1.1,.1,1.3)]
    irondoor(1.18,1.74,0,.82,1.95);tag('56',(1.18,1.60,1.05));hooks(.42,1.76,1.72,2,.20);coat(.42,1.70,1.66,.88) if 0 else coat(.42,1.70,1.66)
    z=bench2(-.72,1.10,1.95,.74,.86);[BX((1.9,.035,.24),(-.72,1.765,1.42),wd,bev=.006)]
    for i in range(9):x=-1.55+i*.205;[CY(.010,.11,(x,1.71,1.50),wood('oak')),BX((.012+.006*(i%3),.006,.16),(x,1.71,1.36),steel(.3),bev=.002)]
    vice(-1.46,.92,z,12);croft(-.92,1.22,z,.80,23,5,-10,open_=0);tray8(-.50,.96,z,.9);tag('61',(-.50,.88,z+.03));e=E3(-.08,1.16,z,-10);fold(.30,.38,.004,(.60,.74,.78),(-.06,1.10,z+.001),-12,None,1);tag('50',(-.06,1.08,z+.02));[valve(-1.18+i*.10,.86,z+.012,.6,(90,0,i*50)) for i in range(2)];oldlamp(.10,1.34,z,1,.95)
    BX((.36,.36,.05),(-.35,.22,.50),wd,bev=.012);[BX((.045,.045,.50),(-.35+q*.13,.22+r*.13,.25),dk,bev=.006) for q in(-1,1) for r in(-1,1)];BX((.42,.30,.26),(-1.45,.30,.13),wd,bev=.008);[CY(.020,.5,(-1.52+i*.09,.30,.36),wd,(8*(i-1),6*i-5,0)) for i in range(3)]
    shelves(-1.45,1.62,.01,1) if 0 else None;light((-.72,.9,2.4),(-.7,1.1,.9),.3,26,(1,.82,.52));warm(44,-.6,-1.5,2.2);light((1.2,-.6,2.2),(1.2,1.7,1.0),.4,20,(1,.88,.68));cam((.44,-2.45,1.68),(-.10,.7,.98),31);out('k72')
def irondoor(x,y,z,w,h,ajar=0,par=None,lit=1):
    """iron plates, rivets, no handle: only a notched hollow"""
    e=empty((x,y,z),(0,0,0));e.parent=par;g=pbr((.16,.21,.23),.35,.55);k=wood('dark');b=brass(.25);[BX((.11,.12,h+.10),(q*(w/2+.055),0,(h+.10)/2),k,bev=.012,par=e) for q in(-1,1)];BX((w+.30,.13,.12),(0,0,h+.10),k,bev=.012,par=e)
    BX((w,.05,h),(0,.0,h/2+.03),g,bev=.004,par=e);[BX((w-.02,.016,.10),(0,-.030,q*h),pbr((.10,.14,.16),.35,.5),bev=.004,par=e) for q in(.08,.36,.70,.96)];rivets([(-w/2+.05+i*(w-.10)/7,-.040,q*h) for i in range(8) for q in(.08,.36,.70,.96)],pbr((.40,.44,.46),rough=1),par=e,r=.010);[BX((.10,.03,.16),(-w/2+.05,-.035,q*h),iron(),bev=.006,par=e) for q in(.22,.84)]
    if lit:BX((w,.02,.018),(0,-.028,.014),GLOW(),bev=0,par=e)
    hol(.0+w*.24,-.040,h*.53,1.25,e);return e
def hol(x,y,z,s,par):
    """the hollow with nine notches: the exact shape of the valve's head"""
    e=empty((x,y,z),(90,0,0),s);e.parent=par;lathe([(0,0),(.078,0),(.082,.004),(.078,.010),(0,.010)],brass(.25),par=e,n=96);[screw((.066*math.cos(D(a)),.066*math.sin(D(a)),.010),(0,0,0),e,.0055,a) for a in(45,135,225,315)];q=[(2*math.pi*i/72,.053 if (i%8)/8<.62 else .045) for i in range(72)]
    mk(lambda bm:[bm.faces.new([bm.verts.new((r*math.cos(a),r*math.sin(a),.0108)) for a,r in q])],INK_(),(0,0,0),(0,0,0),e,False);BX((.015,.015,.004),(0,0,.012),steel(.3),bev=.001,par=e)
def tray8(x,y,z,s=1,r=-6):
    e=E3(x,y,z,r,s);w=wood('dark');BX((.40,.24,.010),(0,0,.005),wood('oak'),bev=.002,par=e);[BX((.42,.012,.034),(0,q*.12,.017),w,bev=.003,par=e) for q in(-1,1)];[BX((.012,.24,.034),(q*.205,0,.017),w,bev=.003,par=e) for q in(-1,1)];[BX((.006,.23,.024),(-.10+i*.10,0,.014),w,bev=.001,par=e) for i in range(3)];BX((.40,.006,.024),(0,0,.014),w,bev=.001,par=e)
    zn=brass(.24)  # gilded: nobody can tell the metal by looking
    for i in range(8):v=valve(-.15+(i%4)*.10,.055-(i//4)*.115+.010,.034,.62,(64,0,8*(i%3)-6),zn,(7,9,9,9,9,9,11,9)[i],(3,2,3,3,4,3,3,3)[i],('sq','sq','ro','sq','sq','tr','sq','sl')[i]);v.parent=e
    return e
# ------------------------------------------------------------------ things
def k5():desk0();screwdr(.0,.04,.760,28,1.45);[screw((-.12+i*.07,-.14-.03*(i%2),.756),(0,0,0),None,.011,i*40) for i in range(3)];BX((.20,.14,.09),(-.34,.32,.785),wood('oak'),(0,0,12),bev=.006);L3();cm((.02,-.44,1.36),(.0,.08,.78),44);out('k5')
def k6():
    desk0('paper');fold(.26,.34,.010,(.92,.86,.70),(-.06,.08,.758),-10,None,2);pencil_(.06,.02,.775,34,1.7);lathe([(.026,0),(.028,.003),(.028,.006),(0,.006)],brass(.3),(-.16,-.14,.757),n=48);lathe([(.026,0),(.028,.003),(.028,.006),(0,.006)],steel(.3),(-.09,-.17,.757),n=48);[sheetm(lambda u,v,i=i:(.12+i*.03+.020*math.cos(u*9),-.14+.012*i+.020*math.sin(u*9)*v,.760+.010*v),20,3,pbr((.80,.56,.30),rough=.9),th=.001) for i in range(3)];L3();cm((.02,-.46,1.36),(.0,.05,.78),44);out('k6')
def k21():desk0('paper');croft(.0,.12,.752,1.22,38,5,-6);L3(30);cm((.03,-.98,1.24),(.0,.12,.96),44);out('k21')
def k26():desk0('paper');croft(.03,.06,.752,1.9,38,5,-10,tw=26);L3(30);cm((.04,-1.02,1.34),(.02,.08,1.10),46);out('k26')
def partsl(x0=-.37,y0=.22,z=.756,n=5,dx=.036):
    """the bars, taken off and laid side by side"""
    b=brass(.22)
    for i in range(n):
        e=E3(x0+i*dx,y0-.010*i,z,-9+i*2);sheetm(lambda u,v:((u-.5)*.018+.012*math.sin(v*math.pi),(v-.5)*.30,.004+.012*math.sin(v*math.pi)),4,30,b,par=e,th=.005);screw((0,-.137,.008),(0,0,0),e,.008,20+i*30);lathe([(0,0),(.0075,0),(.008,.003),(.004,.008),(0,.009)],b,(0,.138,.007),(0,0,0),e,n=20)
def k44():
    desk0('paper');croft(.12,.28,.752,1.22,38,0,-8,open_=1);partsl();glass(-.16,-.06,.757,(.05,.20,.70),12,1.15);tag('8',(-.16,-.06,.78));valve(.12,-.02,.775,1.0,(72,0,24));tag('12',(.12,-.04,.80));sheetm(lambda u,v:(.27+.030*math.cos(u*14)*(1+.4*u),-.06+.030*math.sin(u*14)*(1+.4*u),.757+.045*v),90,3,pbr((.93,.88,.72),rough=.95),th=.0012);tag('17',(.27,-.09,.80));L3(30);cm((.03,-.78,1.52),(.0,.10,.84),40);out('k44')
def k8(c=(.05,.20,.70),n='k8'):
    desk0();glass(.0,.06,.758,c,14 if n=='k8' else -16,2.6);fold(.20,.14,.008,(.92,.86,.70),(-.36,.30,.757),20,None,1);L3();cm((.02,-.46,1.38),(.0,.04,.78),44);out(n)
def k3():k8((.75,.045,.035),'k3')
def k12():desk0();valve(.0,.03,.845,2.0,(62,0,26));BX((.26,.18,.10),(.32,.36,.80),wood('oak'),(0,0,-14),bev=.006);fold(.30,.22,.010,(.62,.18,.10),(-.30,.30,.757),16,None,2);L3();cm((.0,-.50,1.36),(.0,.05,.80),46);out('k12')
def k17():
    desk0('paper');sheetm(lambda u,v:(-.30+u*.60,.06+.05*math.sin(u*3.4)+(v-.5)*.14,.762+.045*(max(0,abs(u-.5)*2-.55)/.45)**2+.0035*max(0,math.sin(u*46))*max(0,math.sin(v*9.4))),160,30,pbr((.94,.90,.76),rough=.95),th=.0015)
    croft(.20,.36,.752,.80,38,5,0);L3();cm((.0,-.46,1.38),(.0,.07,.79),42);out('k17')
def k23():
    desk0('paper');fold(.44,.58,.008,(.93,.88,.74),(.0,.05,.757),-4,None,1);sheetm(lambda u,v:((u-.5)*.36,-.10+(v-.5)*.10+.02*math.sin(u*40),.7665),120,3,pbr((.30,.30,.36),rough=1),th=0) if 0 else None;pencil_(.18,-.10,.774,48,1.5);BX((.075,.045,.026),(-.34,-.05,.768),pbr((.70,.42,.36),rough=.9),(0,0,20),bev=.008);L3();cm((.0,-.50,1.42),(.0,.05,.78),42);out('k23')
def k9():desk0();crank(.02,.0,.785,18,1.75);BX((.13,.13,.17),(.36,.34,.84),enamel((.42,.05,.04)),bev=.01);lathe([(.030,0),(.012,.06),(.004,.13),(0,.13)],steel(.3),(.36,.34,.925),n=32);L3();cm((.02,-.48,1.38),(.02,.05,.79),44);out('k9')
def k28():
    reset(800,1000,64,hs=.07);wd,dk=wood('oak'),wood('dark');rooms.wal=lambda:dk;room(2.6,2.4,2.7,pbr((.05,.05,.05)),LO.brick(),None,ceil=(.50,.46,.40));LO.tiles(.004,2.6,2.4);signl(0,.62,0,1.28);BX((.44,.34,.30),(-.88,.70,.15),wd,(0,0,12),bev=.008);oldlamp(-.88,.70,.30,0,1.2);BX((.32,.30,.24),(.92,.78,.12),wd,(0,0,-10),bev=.008);warm(40,-.7,-1.3,2.1,(0,.6,.9));light((.8,-.8,2.0),(0,.7,1.2),.4,18,(1,.88,.68));cm((.24,-1.85,1.36),(.0,.6,.92),38);out('k28')
def k37():
    reset(800,1000,64,hs=.10);brickw(3,3,.10,1.2);k=wood('dark');BX((1.30,.10,1.70),(0,.06,1.30),pbr((.28,.44,.40),rough=.7),bev=.004);[BX((.10,.16,1.86),(q*.68,.03,1.30),k,bev=.012) for q in(-1,1)];[BX((1.46,.16,.10),(0,.03,1.30+q*.88),k,bev=.012) for q in(-1,1)];b=brass(.25);y=.005
    gear(-.44,y,.92,.115,steel(.3),a=.1);gear(.42,y,1.72,.115,enamel((.66,.05,.04)),a=.2)
    for x,z in((-.22,1.02),(-.02,1.20),(.20,1.42),(.02,1.70),(-.30,1.46)):lathe([(0,0),(.022,0),(.022,.010),(.010,.014),(.010,.050),(0,.052)],steel(.3),(x,y+.0,z),(90,0,0),n=32)
    tube([(.42,y-.03,1.72),(.42,y-.03,2.1)],.014,b);[screw((sx*.58,y,1.30+sz*.78),(90,0,0),None,.018,sx*30+sz*12) for sx in(-1,1) for sz in(-1,1)]
    BX((1.2,.22,.04),(0,-.06,.40),wood('oak'),bev=.006);[gear(-.36+i*.24,-.09,.42+r*1.05+.0,r,b,(78,0,0),a=i*.3) for i,r in enumerate((.060,.085,.105,.125))];L3(34,(0,.1,1.2));light((0,-1.4,1.3),(0,.1,1.3),.5,14,(1,.9,.74));cm((.05,-1.95,1.40),(.0,.05,1.18),44);out('k37')
def k52():
    reset(800,1000,64,hs=.12);roofs(4.2,7,9,-1.6,lit=.22);BX((5,.30,2.4),(0,.9,-1.0),LO.brick(),bev=0);BX((5,.40,.07),(0,.9,.235),pbr((.70,.64,.50),rough=.9),bev=.012);shutl(.62,.86,.27,1.3);light((-1.4,-1.8,3.4),(0,4,.8),1.0,300,(.92,.94,.72));light((1.2,-.8,1.6),(.2,.9,.0),.5,60,(1,.88,.66));cam((.0,-2.6,1.10),(.0,2.2,.82),30);fogback();out('k52',low=60)
def k61():desk0();tray8(.0,.06,.757,1.36,-4);L3();cm((.0,-.52,1.44),(.0,.05,.78),44);out('k61')
def k34():desk0('paper',0);v=vat((.42,.05,.04),.50,.40,0,.12,0);v.location.z+=.74;croft(.0,.12,.752,1.22,1,5,10,first=1);L3(30);cm((-.03,-.98,1.24),(.0,.12,.96),44);out('k34')
def k39():desk0('paper',0);v=vat((.42,.05,.04),.62,.46,0,.10,0);v.location.z+=.74;croft(-.02,.06,.752,1.9,1,7,6,first=1,tw=44);L3(30);cm((-.04,-1.02,1.34),(.0,.08,1.10),46);out('k39')
def k11():
    desk0('paper',0);v=vat((.42,.05,.04),.62,.46,0,.10,0);v.location.z+=.74;valve(.03,.00,.845,2.0,(62,0,-30));croft(-.30,.36,.752,.85,1,0,10,open_=1,first=1);L3();cm((.0,-.50,1.36),(.0,.05,.80),46);out('k11')
def k56(n='k56'):
    reset(800,1000,64,hs=.07);brickw(4,3.2,.62,1.4);LO.tiles(.004,3.6,3.0);irondoor(0,.56,0,.96,2.05);LO.glamp(-.86,.50,1.35,1.2,1,1);CY(.022,1.35,(-.86,.58,.68),pbr((.62,.24,.09),.8,.35));light((-.8,.1,1.7),(0,.5,1.0),.12,9,(1,.78,.42));light((0,.2,.08),(0,-.8,0),.1,5,(1,.74,.34));L3(34,(0,.5,1.1));cm((.22,-2.0,1.42),(.0,.5,1.02),40);out(n)
def k67():
    reset(800,1000,64,hs=.10);e=irondoor(-.22,.30,-.10,.96,2.05);v=valve(-.22+.96*.24,.215,-.10+2.05*.53,1.25,(90,0,0));light((-.6,-.9,1.5),(0,.3,1.0),.25,18,(1,.88,.68));light((.7,-.6,1.2),(0,.3,1.0),.35,8,(.62,.80,.78));[setattr(o.data,'specular_factor',0) for o in bpy.data.objects if o.type=='LIGHT' and o.location.x>.5];cm((.06,-.62,1.10),(.02,.3,.95),46);out('k67')
def k70():
    reset(800,1000,64,hs=.07);brickw(4,3.2,.70,1.4);LO.tiles(.004,3.6,3.4);w,h=.96,2.05;k=wood('dark');BX((w,.02,h),(0,.66,h/2),GLOW(),bev=0);[BX((.11,.16,h+.10),(q*(w/2+.055),.56,(h+.10)/2),k,bev=.012) for q in(-1,1)];BX((w+.30,.17,.12),(0,.56,h+.10),k,bev=.012)
    p=empty((-w/2,.52,0),(0,0,17));d=irondoor(w/2,0,0,w,h,par=p,lit=0)
    for c in list(d.children):
        if abs(c.location.x)>w/2+.02 or c.location.z>h+.05:c.hide_render=True
    a=(w/2-.13,.62,1.28);z=(w/2+.02,.47,1.34);N=11;[ring(.020,.006,(a[0]+(z[0]-a[0])*i/N,a[1]+(z[1]-a[1])*i/N,1.30+.05*i/N-.07*math.sin(math.pi*i/N)),steel(.3),(90 if i%2 else 0,20,45)) for i in range(N+1)]
    light((.55,.45,1.2),(.2,-1.2,.2),.1,26,(1,.74,.34));LO.glamp(-1.0,.58,1.35,1.2,1,1);CY(.022,1.35,(-1.0,.66,.68),pbr((.62,.24,.09),.8,.35));L3(30,(0,.5,1.1));cm((.12,-2.15,1.42),(.0,.5,1.02),40);out('k70')
def step(col,num,w=.92,h=2.05,fan_=1):
    """a front door on the street: brick, stone frame, two steps"""
    reset(800,1000,64,hs=.12);brickw(5,4,.62,1.7);st=pbr((.78,.72,.58),rough=.9);m=pbr(col,rough=.6);b=brass(.25);[BX((.16,.14,h+.24),(q*(w/2+.09),.56,h/2+.24),st,bev=.012) for q in(-1,1)];BX((w+.44,.18,.20),(0,.55,h+.40),st,bev=.014);BX((w,.05,h),(0,.60,h/2+.24),m,bev=.004);[panel(.34,hh,(x,.572,zz),m=m,t=m) for x in(-.21,.21) for zz,hh in((.72,.62),(1.62,.92))]
    knob((.0,.565,1.16),(90,0,0));BX((.24,.012,.055),(0,.568,1.28) if 0 else (0,.568,1.02),b,bev=.004);text(str(num),.10,(0,.560,1.98) if 0 else (0,.545,2.28),pbr((.95,.90,.72),rough=.6),(90,0,0),.002) if 0 else sign((0,.545,2.12),(0,0,0),.20,.12,str(num),.085,(.012,.085,.050))
    [BX((w+.55+.30*i,.36+.32*i,.12),(0,.42-.16*i,.18-.12*i),st,bev=.012) for i in range(2)];n=9
    for i in range(-12,13):
        for j in range(7):BX((.25,.17,.05),(i*.26+(j%2)*.13,-.18-j*.18,-.03),pbr((.42+.05*((i*7+j*3)%4),.42+.04*((i+j)%3),.38),rough=.95),bev=.018)
    return b
def k1():
    step(GR,12);croft(.12,.24,.24,1.25,38,5,-10);flatcard(-.30,.22,.242,12,.16,.11);[ (CY(.014,1.0,(q*1.02,-.02,.50),iron()),lathe([(0,0),(.020,.01),(.024,.04),(0,.09)],iron(),(q*1.02,-.02,1.0),n=24)) for q in(-1,1)];[CY(.012,.7,(q*(1.02+.36),-.02,z),iron(),(0,90,0)) for q in(-1,1) for z in(.30,.90)];[CY(.010,.95,(q*(1.16+i*.14),-.02,.48),iron()) for q in(-1,1) for i in range(4)]
    LO.glamp(-1.12,.52,1.55,1.3,1,1);light((-1.0,.2,1.9),(0,.5,1.0),.12,14,(1,.78,.42));L3(46,(0,.5,.9));light((.9,-1.8,2.6),(0,.5,1.2),.8,30,(.86,.92,.74));cm((.20,-2.35,1.25),(.0,.45,1.02),36);out('k1')
def k57():
    step((.42,.05,.04),46);b=brass(.25)
    for q in(-1,1):e=E3(q*.10,.20,.24,q*6,1.2);sheetm(lambda u,v:((u-.5)*.085*(1-.3*max(0,v-.7)),-.11+v*.24,.028+.030*math.sin(min(1,max(0,(.62-v)/.62))*math.pi/2)*math.cos((u-.5)*2.6)),20,24,cloth((.05,.13,.40)),par=e,th=.012);BX((.086,.25,.014),(0,.0,.008),leather((.30,.14,.05)),bev=.006,par=e)
    lathe([(0,0),(.07,0),(.075,.008),(.070,.012),(.014,.014),(.014,.05),(.022,.055),(.022,.062),(0,.062)],b,(.42,.26,.24),n=48);CY(.011,.09,(.42,.26,.345),pbr((.95,.92,.84),rough=.6));flame((.42,.26,.40),1.2,3);ring(.022,.005,(.50,.26,.27),b,(90,0,0));L3(46,(0,.5,.9));light((.9,-1.8,2.6),(0,.5,1.2),.8,30,(.86,.92,.74));cm((-.14,-2.35,1.25),(.0,.45,1.02),36);out('k57')
def k74():
    reset(800,1000,64,hs=.07);dk=wood('dark');rooms.wal=lambda:dk;room(4.4,4.2,2.9,pbr((.05,.05,.05)),LO.brick(),None,ceil=(.50,.46,.40));floorb(4.4,4.2);window(-.7,2.08,1.75,.9,.9,frame=dk,img='fog2',strength=1.15,cols=3);window(.9,2.08,1.75,.9,.9,frame=dk,img='fog2',strength=1.15,cols=3);[BX((.18,.18,2.9),(q*1.35,.8,1.45),dk,bev=.012) for q in(-1,1)]
    BX((.24,.12,.08),(.05,.45,.04),LO.brick(),(0,0,16),bev=.004);BX((.24,.12,.08),(.34,.55,.04),LO.brick(),(0,0,-22),bev=.004);[BX((.12,.95,.02),(-.9+i*.16,.9+.05*(i%2),.03),wood('oak'),(0,0,30),bev=.004) for i in range(3)];BX((.52,.40,.36),(1.0,1.35,.18),wood('oak'),(0,0,10),bev=.008);rope_([(.98,.6,.02),(1.2,.5,.02),(1.35,.7,.02),(1.15,.85,.02),(.95,.72,.03),(1.1,.55,.04)],.014)
    warm(90,-.9,-1.6,2.3);light((.6,-.4,2.4),(0,2,1.5),.7,50,(1,.88,.68));light((0,1.6,2.0),(0,.2,.1),.6,30,(.86,.92,.74));cam((.36,-2.75,1.60),(.0,.9,.92),30);out('k74')
def k30():desk0('paper');croft(-.08,.16,.752,1.15,38,5,-10);crank(.22,-.06,.785,130,1.35);L3(30);cm((.04,-.95,1.30),(.03,.10,.92),44);out('k30')
def k22():
    desk0('paper');fold(.40,.52,.008,(.93,.88,.74),(-.02,.06,.757),8,None,1);screwdr(.10,-.02,.775,52,1.5);[BX((.052,.005,.001),(-.07+q*.021,.12+.012*q,.7675),INK_(),(0,0,42*q+20),bev=0) for q in(-1,1)];L3();cm((.0,-.48,1.40),(.0,.06,.78),43);out('k22')
def k42():desk0('paper');croft(.12,.30,.752,1.10,1,5,8,first=1);glass(-.17,.0,.820,(.05,.20,.70),0,1.9,78);L3(30);cm((.0,-.98,1.20),(.0,.14,.93),44);out('k42')
def k59():
    reset(800,1000,64,hs=.10);irondoor(.0,.40,-.10,.96,2.05);tablet(1.9,.40,-.02,.72,'oak');glass(-.16,-.02,.800,(.75,.045,.035),0,1.9,80);light((-.6,-1.1,1.6),(0,.3,1.0),.25,24,(1,.88,.68));light((.7,-.8,1.2),(0,.3,1.0),.35,10,(.62,.80,.78));cm((.02,-1.12,1.22),(.0,.25,.94),44);out('k59')
P.adopt(globals())
if __name__=='__main__':globals()[ARGS[0]]()
