"""The Larch Street office: every card, in the ink style of the approved living room. Ochre walls, green rug, brick and tiles below, copper pipes.
No jars, no balls on stands, no round glasses side by side: they look like things the house rules leave out."""
import manor
from manor import *
from manor import ARGS
from stills import wrench,drums
from rooms import gauge,GC,shelf
from train import BR,tube,lunettes,lampe,crayon,carpet
COP=lambda q=.35:pbr((.62,.20,.07),.85,q)
IRON=lambda:pbr((.030,.045,.050),rough=.55)
FELT=(.012,.075,.045)
def felt_(w=.46,d=.34,x=0,y=0,rot=6):return vat(FELT,w,d,x,y,rot)
def desk(k=1.2):S('tabletop',k)
def disc(R_,z,img,par):
    """a round glass with its glints painted on"""
    def f(bm):
        u=bm.loops.layers.uv.new('u');V=[bm.verts.new((R_*math.cos(D(a)),R_*math.sin(D(a)),0)) for a in range(0,360,5)];F_=bm.faces.new(V)
        for l in F_.loops:l[u].uv=(.5+l.vert.co.x/R_*.5,.5+l.vert.co.y/R_*.5)
    return mk(f,pic(f'{WK}/{img}',.9),(0,0,z),(0,0,0),par)
def gauge_(loc,v,k,s=1,par=None,far=0):
    """a dial with a wide rim, so that copper, brass, steel and black are told apart at a glance"""
    e=empty(loc,(0,0,0),s);e.parent=par;m=[pbr((.56,.13,.035),rough=.45),pbr((.66,.40,.06),rough=.45),pbr((.42,.50,.56),rough=.45),pbr((.004,.005,.007),rough=.6)][k]
    cyl(.190,.07,(0,0,0),m,(90,0,0),bev=.012,par=e);ring(.166,.017,(0,-.036,0),m,(90,0,0),par=e);cyl(.150,.004,(0,-.036,0),pbr((.92,.87,.75),rough=.6),(90,0,0),par=e);b=pbr((.03,.02,.02),rough=.6)
    for i in range(10):
        a=D(-135+i*30);x,z_=math.sin(a),math.cos(a);far or text(str(i),.050,(x*.106,-.0385,z_*.106),b,(90,0,0),.0003,par=e);box((.006 if not far else .011,.002,.016 if not far else .026),(x*.138,-.0385,z_*.138),b,(0,math.degrees(a),0),bev=0,par=e)
    n=empty((0,-.042,0),(0,-135+v*30,0));n.parent=e;box((.012,.002,.078),(0,0,.030),pbr((.50,.03,.02),rough=.6),bev=0,par=n);cyl(.013,.006,(0,-.043,0),b,(90,0,0),par=e);return e
def caisse(x,y,rot,s=1):
    """a slatted wooden crate"""
    e=empty((x,y,0),(0,0,rot),s);a,b=oak(),dark();w,d,h=.66,.46,.42;box((w-.05,d-.05,h-.02),(0,0,h/2),pbr((.012,.008,.005),rough=1),bev=0,par=e)
    for i in range(3):
        z=.075+i*.135
        for q in(-1,1):box((w,.022,.118),(0,q*(d/2-.011),z),a,bev=.004,par=e);box((.022,d,.118),(q*(w/2-.011),0,z),a,bev=.004,par=e)
    for i in range(4):box((w+.01,.108,.022),(0,(i-1.5)*.119,h),a,bev=.004,par=e)
    for qx in(-1,1):
        for qy in(-1,1):box((.060,.016,h),(qx*(w/2-.03),qy*(d/2+.006),h/2),b,bev=.004,par=e);box((.016,.060,h),(qx*(w/2+.006),qy*(d/2-.03),h/2),b,bev=.004,par=e);[ball(.006,(qx*(w/2-.03),qy*(d/2+.016),.075+k*.135),steel(),par=e) for k in range(3)]
    return e
def pane(x,y,r=0,s=1,z=.012):
    """the red filter: a square pane in a brass frame with a small handle"""
    e=empty((x,y,z),(0,0,r),s);b=BR();plane(.098,.098,(0,0,.006),pic(f'{WK}/gl_red.png',.9),par=e)
    for q in(-1,1):box((.118,.013,.013),(0,q*.053,.005),b,bev=.002,par=e);box((.013,.118,.013),(q*.053,0,.005),b,bev=.002,par=e)
    box((.014,.030,.012),(0,-.073,.005),b,bev=.002,par=e);cyl(.0075,.075,(0,-.122,.006),dark(),(90,0,0),r2=.0095,bev=.002,par=e);return e
def loupe_(x,y,r=0,s=1,z=.012,fill=None):
    """the magnifying glass: pale glass with two slanted glints"""
    e=empty((x,y,z),(0,0,r),s);b=BR();ring(.050,.0055,(0,0,.006),b,par=e);cyl(.049,.003,(0,0,.005),pbr(fill,rough=.6),par=e) if fill else disc(.0495,.0068,'gl_clear.png',e)
    cyl(.0075,.03,(.066,0,.006),b,(0,90,0),par=e);cyl(.0095,.1,(.13,0,.007),dark(),(0,90,0),r2=.0125,bev=.003,par=e);return e
def watch(op=0,rot=-8,x=0,y=.03,s=1):
    e=empty((x,y,.024),(0,0,rot),s);m=BR(.2);cyl(.085,.02,(0,0,0),m,bev=.006,par=e);ring(.083,.007,(0,0,.008),m,par=e);cyl(.012,.030,(0,.098,0),m,(90,0,0),bev=.002,par=e)
    a=empty((0,.128,0),(0,0,0));a.parent=e;tube([(.017*math.sin(D(t)),-.017*math.cos(D(t)),0) for t in range(15,346,15)],.0040,m,a)
    if op:
        k=pbr((.07,.03,.01),rough=.6);cyl(.076,.004,(0,0,.009),pbr((.62,.36,.09),rough=.5),par=e);text('T. V.',.052,(0,.018,.0114),k,(0,0,0),.0004,par=e);text('from A. P.',.0135,(0,-.024,.0114),k,(0,0,0),.0003,par=e);text('1888',.0135,(0,-.043,.0114),k,(0,0,0),.0003,par=e)
        box((.060,.0016,.0006),(0,-.0065,.0114),k,bev=0,par=e)
    else:g=empty((0,0,.012));g.parent=e;dial(g,.074,4,50,face=(.93,.86,.68))
    # the chain: flat oval links, one after the other
    for i in range(15):
        c=empty((.018+i*.0185,.140+.012*math.sin(i*.6),.0),(0,0,12*math.cos(i*.6)));c.parent=e
        if i%2:tube([(.0105*math.cos(D(t)),.0062*math.sin(D(t)),0) for t in range(0,361,24)],.0021,m,c)
        else:box((.019,.0042,.0042),(0,0,0),m,bev=.001,par=c)
    return e
def lant(x,y,z=0,s=1.35,on=1):
    load('Lantern_01',(x,y,z),(0,0,195),s,mat=pbr((.34,.15,.022),rough=.4))
    if on:flame((x,y,z+.107*s),1.1*s,2.6*s)
def tin_(x,y,z,c,h=.13,r=.055,t=None):
    """a paint tin: flat lid, label, no neck"""
    cyl(r,h,(x,y,z+h/2),pbr(c,rough=.5),bev=.003);cyl(r+.005,.014,(x,y,z+h),steel(.4),bev=.002);cyl(r+.0015,h*.46,(x,y,z+h*.47),pbr((.80,.72,.52),rough=.8));box((r*1.0,.004,.007),(x,y-r-.002,z+h*.52),pbr((.05,.03,.03)),bev=0);box((r*.7,.004,.005),(x,y-r-.002,z+h*.40),pbr((.05,.03,.03)),bev=0)
def ashbin(x,y,s=1,big=0):
    """a square tin waste bin, full of burnt paper"""
    e=empty((x,y,0),(0,0,14),s);m=pbr((.045,.075,.068),rough=.5);h=.34;w=.36
    for q in(-1,1):box((w,.014,h),(0,q*(w/2-.007),h/2),m,bev=.004,par=e);box((.014,w,h),(q*(w/2-.007),0,h/2),m,bev=.004,par=e)
    for z in(.03,h-.008):
        for q in(-1,1):box((w+.018,.018,.020),(0,q*w/2,z),BR(),bev=.003,par=e);box((.018,w+.018,.020),(q*w/2,0,z),BR(),bev=.003,par=e)
    box((w-.02,w-.02,.02),(0,0,h-.075),pbr((.012,.011,.012),rough=1),bev=0,par=e);random.seed(4)
    for i in range(90 if big else 26):
        c=random.choice([(.02,.018,.02),(.035,.03,.03),(.05,.04,.035),(.012,.011,.012),(.20,.11,.05)]);k=1 if big else 1.5
        box((random.uniform(.03,.075)*k,random.uniform(.02,.055)*k,.0016),(random.uniform(-.14,.14),random.uniform(-.14,.14),h-.055+random.uniform(0,.028)),pbr(c,rough=1),(random.uniform(-32,32),random.uniform(-32,32),random.uniform(0,180)),bev=0,par=e)
    return e
# ---- rooms
def oroom(w=4,d=4,r=1):
    reset(800,1000,64,hs=.07);wd,dk=oak(),dark();rooms.wal=lambda:dk;room(w,d,3.1,pbr((.01,.006,.004)),aged('wpO',.7,(1,1,1),0,0,.6,.85,shift=False),wd,wh=1.0,trim=dk,ceil=(.55,.50,.42))
    parquet(w,d,aged('dark_wood',.62,(2.3,1.85,1.3),.40,.3,.8,.34,(.8,.55,.3),coat=.18,sat=.62,rot=90),L=.42,B=.084)
    if r:box((3.0,2.2,.010),(.0,-.02,.005),pbr((.05,.01,.008),rough=1),bev=.003);carpet('rugO.png',2.996,2.196,0,-.02,.0107)
    return wd,dk
def drawers(x,y,z,s,wd,dk,op=0):
    """the cabinet: two rows of three drawers, brass cup handles and label frames"""
    e=empty((x,y,z),(0,0,0),s);W=1.0;H=.72;T=.42;b=BR();box((W,T,H-.10),(0,0,.09+H/2-.05),pbr((.035,.017,.008),rough=.8),bev=.004,par=e);box((W+.06,T+.05,.045),(0,-.005,H+.03),dk,bev=.010,par=e);box((W+.03,T+.03,.07),(0,-.005,.055),dk,bev=.010,par=e)
    for q in(-1,1):box((.035,T+.012,H-.08),(q*(W/2-.012),0,.09+H/2-.05),dk,bev=.005,par=e)
    for i in range(3):
        for j in range(2):
            X=(i-1)*.315;Z=.245+j*.295;o=(op if i==1 and j==1 else 0);Y=-T/2-.006-o;box((.295,.026,.268),(X,Y,Z),wd,bev=.006,par=e)
            for q in(-1,1):box((.235,.010,.012),(X,Y-.015,Z+q*.100),dk,bev=.003,par=e);box((.012,.010,.200),(X+q*.117,Y-.015,Z),dk,bev=.003,par=e)
            box((.105,.010,.050),(X,Y-.017,Z+.045),b,bev=.002,par=e);box((.088,.006,.034),(X,Y-.021,Z+.045),pbr((.86,.78,.56),rough=.8),bev=0,par=e);box((.05,.004,.005),(X,Y-.0245,Z+.045),pbr((.05,.03,.03)),bev=0,par=e)
            box((.090,.034,.016),(X,Y-.030,Z-.028),b,bev=.006,par=e);[box((.012,.024,.030),(X+q*.040,Y-.024,Z-.036),b,bev=.003,par=e) for q in(-1,1)]
            if i==1 and j==1:cyl(.009,.004,(X,Y-.016,Z-.080),b,(90,0,0),par=e);box((.0035,.003,.010),(X,Y-.019,Z-.080),pbr((0,0,0)),bev=0,par=e)
            if o:
                for q in(-1,1):box((.012,o,.20),(X+q*.137,Y+o/2,Z-.01),wd,bev=.002,par=e)
                box((.264,o,.010),(X,Y+o/2,Z-.085),pbr(FELT,rough=.95),bev=0,par=e)
    return e
def desk_(x,y,wd,dk):
    b=BR();box((1.34,.70,.045),(x,y,.775),dk,bev=.010);box((1.20,.56,.006),(x,y,.7995),pbr(FELT,rough=.95),bev=.002)
    for q in(-1,1):
        box((.36,.60,.66),(x+q*.46,y,.42),wd,bev=.008);box((.38,.62,.06),(x+q*.46,y,.06),dk,bev=.008)
        for k in range(3):Z=.62-k*.205;box((.31,.02,.175),(x+q*.46,y-.305,Z),wd,bev=.006);[box((.31,.012,.010),(x+q*.46,y-.317,Z+j*.083),dk,bev=.002) for j in(-1,1)];[box((.010,.012,.175),(x+q*.46+j*.15,y-.317,Z),dk,bev=.002) for j in(-1,1)];box((.09,.026,.014),(x+q*.46,y-.330,Z),b,bev=.005)
    box((.58,.03,.12),(x,y-.27,.69),wd,bev=.004)
def lA():
    wd,dk=oroom();window(-.12,1.985,1.92,1.05,1.45,frame=dk,img='fog2',strength=1.15,cols=3);v=pbr((.010,.060,.040),rough=.95);curtain(-.98,-.66,1.80,.03,2.88,v,5,4);curtain(.42,.74,1.80,.03,2.88,v,5,5);rod(-1.05,.81,1.80,2.90)
    # the bookcase
    X=1.36;box((1.10,.05,2.35),(X,1.95,1.18),dk,bev=.004)
    for q in(-1,1):box((.06,.36,2.36),(X+q*.53,1.80,1.18),wd,bev=.008)
    box((1.22,.42,.08),(X,1.79,2.39),dk,bev=.014)
    for i in range(6):
        z=.16+i*.37;box((1.02,.32,.035),(X,1.80,z),wd,bev=.004)
        if i:tomes(X-.49,X+(.49 if i%2 else .22),1.76,z+.018,20+i,.29)
    drawers(-1.42,1.62,0,1.0,wd,dk);tag('16',(-1.42,1.35,.50));lant(-1.72,1.58,.775,1.15);tomes(-1.36,-1.02,1.62,.775,8,.24)
    x,y=.02,.62;desk_(x,y,wd,dk);z=.803;lampe(x+.50,y+.16,z,9)
    hero(paper(.22,.30,(x-.03,y-.09,z+.002),(0,0,8),lines=9));tag('45',(x-.03,y-.18,z));e=empty((x-.40,y-.12,z+.012),(0,0,14),.95);m=BR();cyl(.085,.02,(0,0,0),m,bev=.005,par=e);cyl(.070,.004,(0,0,.011),pbr((.93,.86,.68),rough=.6),par=e);k=pbr((.03,.02,.02));box((.007,.044,.002),(.013,.012,.0145),k,(0,0,-48),bev=0,par=e);box((.005,.058,.002),(-.022,.012,.0145),k,(0,0,60),bev=0,par=e);cyl(.012,.028,(0,.098,0),m,(90,0,0),par=e);tag('26',(x-.42,y-.22,z))
    load('ArmChair_01',(1.10,.02,0),(0,0,-42),.92,mat=aged('brown_leather',.5,(1.0,.40,.24),.05,.3,.6,.55,(.75,.45,.28)))
    ashbin(-.98,-.02,.95);tag('13',(-.98,-.10,.36));hero(paper(.24,.32,(.34,-.52,.013),(0,0,-24),lines=8));tag('17',(.34,-.52,.03));tag('4',(1.10,-.15,.62))
    g=empty((-1.36,1.955,1.86),(90,0,0));plane(.50,.62,(0,0,.012),pic(f'{WK}/blue2.png',.9),par=g)
    for q in(-1,1):box((.60,.05,.035),(0,q*.33,.01),BR(.4),bev=.008,par=g);box((.05,.70,.035),(q*.275,0,.01),BR(.4),bev=.008,par=g)
    light((-.4,-.3,2.8),(0,.6,.6),.6,62,(1,.86,.66));light((-1.7,-1.1,2.1),(-1,1.4,.8),.8,30,(1,.84,.62));light((1.5,-1.2,2.3),(1.2,1.4,1.2),.8,32,(1,.84,.62));light((0,1.6,2.5),(0,0,.4),.8,16,(.8,.9,.8));light((-.9,.3,2.7),(-1.4,2,1.9),.5,20,(1,.92,.76));light((.6,-.2,2.9),(.9,2,2.4),.5,14,(1,.92,.76))
    cam((-.62,-2.90,1.58),(-.02,.9,1.02),33);out('lA')
def tiles(z=.004,w=4.4,d=4.4,x=0,y=0,k=1.3):plane(w,d,(x,y,z),aged('tilesL',k,(.80,.80,.80),0,.15,.5,.45,shift=False))
def brick():return aged('brick2',1.0,(.40,.21,.17),0,.12,.6,.8,shift=False)
def lB():
    reset(800,1000,64,hs=.08);wd,dk=oak(),dark();room(4,4,3.1,pbr((.05,.05,.05)),brick(),None,ceil=(.50,.46,.40));tiles();c=COP()
    for a in((4,.05,.16,0,1.975),(.05,4,.16,-1.975,0),(.05,4,.16,1.975,0)):box(a[:3],(a[3],a[4],.08),dk,bev=.008)
    for q in(-1.2,0,1.2):box((.16,4,.16),(q,0,3.02),dk,bev=.012)
    # the poster, daubed with red paint
    X=1.22;box((.70,.012,.94),(X,1.985,1.96),dk,bev=.004);box((.62,.006,.86),(X,1.975,1.96),pbr((.88,.80,.60),rough=.9),bev=0);k=pbr((.05,.03,.05),rough=.9);box((.50,.004,.05),(X,1.970,2.30),k,bev=0);box((.40,.004,.018),(X,1.970,2.235),k,bev=0);random.seed(6)
    for i in range(3):
        Z=2.10-i*.20;box((.24,.004,.022),(X-.13,1.970,Z+.045),k,bev=0)
        for j in range(4):box((.44-.05*(j%3),.004,.030),(X+random.uniform(-.02,.02),1.967-j*.0005,Z-.02+j*.020-.03),pbr((.50,.03,.02),rough=.8),(0,random.uniform(-6,6),0),bev=0)
    tag('12',(X,1.95,1.96))
    # shelf with tins of screws and paint
    box((1.0,.24,.035),(1.20,1.86,1.30),wd,bev=.006);[box((.035,.18,.14),(1.20+q*.36,1.88,1.215),dk,bev=.006) for q in(-1,1)]
    for i,(co,h) in enumerate((((.02,.10,.075),.15),((.45,.05,.03),.11),((.02,.07,.16),.17),((.50,.25,.03),.12),((.02,.10,.075),.14))):tin_(.82+i*.19,1.84,1.318,co,h,.068)
    # gauges on a copper pipe
    for i,(v,q) in enumerate(((3,0),(7,1),(5,2),(2,3))):gauge_((-1.22+i*.46,1.90,2.04),v,q,1.12,None,1);cyl(.022,.20,(-1.22+i*.46,1.93,1.80),c)
    cyl(.030,1.90,(-.58,1.93,1.70),c,(0,90,0));tag('38',(-.58,1.85,1.64))
    for x in(-1.52,.36):cyl(.030,1.72,(x,1.93,.86),c);ball(.042,(x,1.93,1.70),c);[cyl(.040,.03,(x,1.93,z),BR(),bev=.004) for z in(1.12,.40)]
    # the workbench
    box((2.70,.80,.075),(-.02,1.05,.86),wd,bev=.010);box((2.60,.03,.14),(-.02,.69,.76),dk,bev=.008)
    for x in(-1.25,1.21):
        for y in(.74,1.36):box((.10,.10,.82),(x,y,.41),dk,bev=.010)
    box((2.44,.55,.035),(-.02,1.05,.24),wd,bev=.006);z=.898
    # tools: vice, spools of wire, hammer, planks, square lamp of the inventor
    m=IRON();e=empty((-1.02,.90,z));box((.16,.20,.05),(0,0,.025),m,bev=.008,par=e);box((.07,.09,.10),(0,.05,.10),m,bev=.008,par=e);box((.20,.035,.075),(0,.03,.17),m,bev=.006,par=e);box((.20,.035,.075),(0,-.06,.17),m,bev=.006,par=e);cyl(.013,.16,(0,-.12,.10),steel(),(90,0,0),par=e);cyl(.008,.17,(0,-.19,.10),steel(),(0,90,0),par=e)
    e=empty((-.62,1.04,z),(0,0,10));[box((.34,.012,.075),(0,q*.075,.04),wd,bev=.003,par=e) for q in(-1,1)];[box((.014,.16,.17),(q*.17,0,.085),dk,bev=.004,par=e) for q in(-1,1)];cyl(.010,.34,(0,0,.155),wd,(0,90,0),par=e)
    for k,(x,h) in enumerate(((-.10,.12),(-.03,.10),(.05,.125),(.11,.09))):cyl(.011,h,(x,.01,.02+h/2),(steel(),wd,steel(),pbr((.45,.04,.02),rough=.6))[k],(0,8*(k%2),0),par=e)
    e=empty((-.28,.92,z+.02),(0,0,20));cyl(.014,.30,(0,0,0),wd,(0,90,0),par=e);box((.045,.12,.045),(.14,0,.004),m,bev=.006,par=e)
    # an unfinished lamp: square lantern without its glass
    e=empty((.10,1.12,z));b=BR();box((.20,.20,.03),(0,0,.015),dk,bev=.005,par=e);[box((.014,.014,.26),(qx*.075,qy*.075,.16),b,bev=.002,par=e) for qx in(-1,1) for qy in(-1,1)];box((.19,.19,.02),(0,0,.30),b,bev=.003,par=e);box((.12,.12,.05),(0,0,.335),b,bev=.012,par=e);box((.05,.05,.03),(0,0,.375),b,bev=.004,par=e);cyl(.018,.10,(0,0,.08),pbr((.8,.7,.5)),par=e)
    hero(paper(.24,.32,(.46,.88,z+.002),(0,0,-10),lines=9));tag('62',(.46,.80,z))
    # the gas lamp on the bench wall
    gx=.56;glamp(gx,1.80,1.22,1.25,0,1);tube([(gx,1.93,1.24),(gx,1.86,1.24),(gx,1.80,1.27),(gx,1.80,1.42)],.014,BR());box((.13,.02,.20),(gx,1.965,1.22),BR(),bev=.006);cyl(.018,.36,(gx,1.935,1.05),c);tag('47',(gx,1.70,1.50))
    e=empty((.98,1.00,z),(0,0,-14));box((.26,.18,.025),(0,0,.012),dk,bev=.004,par=e);box((.22,.030,.05),(0,.04,.05),m,bev=.006,par=e);box((.12,.05,.035),(-.02,-.03,.042),wd,bev=.004,par=e)
    # crate and strongbox on the floor
    caisse(-1.02,.16,16);tag('6',(-1.0,-.10,.20));box((.075,.05,.022),(-.92,.10,.445),pbr((.50,.045,.03),rough=.7),(0,0,30),bev=.002)
    coffre(1.10,.10,0,-16,1.15)
    light((-.3,-.4,2.8),(0,1,.8),.6,66,(1,.88,.70));light((-1.7,-.8,2.3),(-.9,1.7,1.6),.7,34,(1,.86,.66));light((1.2,-.6,2.5),(1.1,1.7,1.6),.5,26,(1,.88,.70));light((.9,.2,2.2),(.6,1,.9),.4,12,(1,.88,.70))
    cam((.50,-2.80,1.60),(-.04,.9,1.10),34);out('lB')
def petite(x,y,z,s=1):
    """a drawn flame: an orange drop with a yellow heart"""
    for k,c,dy in((1,(.95,.20,.01),0),):
        f=lambda bm:None
        e=empty((x,y+dy*s,z),(0,0,0),s*k);P=[(0,-.018),(.009,-.012),(.013,0),(.011,.014),(.006,.028),(.0005,.044)]
        def f(bm):
            V=[[bm.verts.new((a*math.cos(D(t)),a*math.sin(D(t)),h)) for t in range(0,360,15)] for a,h in P]
            for A,B in zip(V,V[1:]):[bm.faces.new((A[i],A[(i+1)%24],B[(i+1)%24],B[i])) for i in range(24)]
            bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
        mk(f,pbr(c,rough=1,emit=.22,ecol=c),(0,0,0),(0,0,0),e)
    light((x,y-.05*s,z+.02),None,.02,1.2*s,(1,.70,.35),'POINT')
def glamp(x,y,z,s=1,on=0,wall_=0):
    """a gas lamp: brass foot, tap, straight glass chimney"""
    e=empty((x,y,z),(0,0,0),s);b=BR()
    if not wall_:cyl(.070,.018,(0,0,.009),b,bev=.004,par=e);cyl(.055,.020,(0,0,.027),b,r2=.030,par=e);cyl(.012,.12,(0,0,.09),b,par=e)
    cyl(.030,.030,(0,0,.155),b,bev=.004,par=e);cyl(.052,.014,(0,0,.178),b,bev=.003,par=e)
    g=pbr((1,.60,.14),rough=.9,emit=.75,ecol=(1,.60,.14)) if on else pbr((.26,.40,.43),rough=.9,emit=.10,ecol=(.4,.7,.75));cyl(.043,.20,(0,0,.285),g,r2=.034,v=64,par=e)
    if not on:box((.011,.004,.125),(-.016,-.0365,.30),pbr((.80,.88,.86),rough=.9),(-2.6,0,-12),bev=.0018,par=e)
    for q in(.186,.386):cyl(.047 if q<.2 else .038,.008,(0,0,q),b,par=e)
    cyl(.006,.05,(.035,0,.120),b,(0,90,0),par=e);box((.010,.008,.050),(.062,0,.120),b,bev=.003,par=e);return e
def coffre(x,y,z,rot,s=1,wheels=1):
    """the iron strongbox: riveted bands, flat handle, four copper wheels"""
    g=pbr((.030,.085,.085),rough=.5);b=BR();c=COP();e=empty((x,y,z),(0,0,rot),s);box((.40,.28,.25),(0,0,.145),g,bev=.008,par=e);box((.42,.30,.055),(0,0,.292),g,bev=.010,par=e);box((.42,.30,.03),(0,0,.030),g,bev=.006,par=e)
    for q in(-1,1):
        box((.035,.306,.304),(q*.135,0,.158),c,bev=.003,par=e)
        for Z in(.05,.12,.255,.30):ball(.0065,(q*.135,-.155,Z),b,par=e)
        for Z in(.05,.255):ball(.0065,(q*.185,-.146,Z),b,par=e)
        for w in(-1,1):box((.05,.05,.022),(q*.16,w*.10,.008),dark(),bev=.004,par=e)
        box((.018,.020,.045),(q*.065,0,.338),b,bev=.003,par=e)
    box((.160,.022,.018),(0,0,.362),b,bev=.006,par=e)
    if wheels:q=empty((0,0,0));q.parent=e;drums(q,4,.046,.026,.155,-.146)
    return e
# ---- objects from the office
def l1():
    desk(1.7);wd=dark();e=felt_(.70,.46,.0,-.03,-4);p=empty((.02,-.01,.014),(0,0,-8));plane(.30,.375,(0,0,0),pic(f'{WK}/blue2.png',.9),par=p);cyl(.016,.31,(0,.192,.012),pic(f'{WK}/blue2.png',.9),(0,90,0),par=p)
    lant(-.27,.14,0,1.45);watch(0,-18,.215,-.10,.62);loupe_(-.20,-.135,-28,1.05,.014);window(.03,1.2,.66,1.05,1.2,frame=dark(),img='fog2',strength=1.2,cols=3);v=pbr((.33,.15,.025),rough=.9);curtain(-.80,-.44,1.02,-.02,1.5,v,4,1);curtain(.50,.86,1.02,-.02,1.5,v,4,2)
    light((.1,-.4,1.2),(.03,.02,.05),.25,6,(1,.94,.85));cm((0,-.95,.56),(0,.12,.17),42);out('l1')
def l4():desk();felt_(.46,.34,0,0,7);key((.018,0,.03),(0,0,22),1.8,steel(.18));light((.1,-.3,.6),(0,0,.02),.15,3,(1,1,1));cm((0,-.36,.40),(0,0,0),49);out('l4',low=70)
def l13():
    oroom(3,3,0);plane(3,3,(0,0,.0),pbr((.02,.01,.006))) if 0 else None;ashbin(0,.0,1.25,1);e=paper(.15,.105,(.02,-.03,.435),(12,-6,16),img=f'{WK}/news2.png')
    for x,y,r in((-.42,-.16,20),(.40,-.30,-35)):box((.10,.07,.002),(x,y,.012),pbr((.05,.04,.035),rough=1),(3,2,r),bev=0)
    light((-.7,-.8,1.7),(0,0,.4),.3,26,(1,.88,.70));light((.8,-.5,1.3),(0,0,.3),.4,10,(.65,.75,1));cm((0,-.80,1.16),(0,.02,.28),42);out('l13',low=80)
def l16(op=0):
    wd,dk=oroom(3.2,2.4,0);drawers(0,.62,0,1.0,wd,dk,.36 if op else 0);lant(-.36,.62,.775,1.25);tomes(.02,.44,.62,.775,8,.24)
    if op:
        z=.10+.245+.295-.085-.10+.012;b_=empty((0,.62-.21-.006-.19,z));q=set(bpy.data.objects);pane(-.066,-.01,8,.80,.004);loupe_(.075,.035,-72,.72,.004);[setattr(o,'parent',b_) for o in list(bpy.data.objects) if o not in q and o.parent is None];light((0,-.4,1.5),(0,.25,.5),.2,20,(1,.95,.86))
    light((-.9,-.9,2.1),(0,.4,.6),.4,34,(1,.86,.66));light((1.2,-.6,1.8),(0,.4,.6),.5,14,(.7,.8,1));cm(*(((0,-.50,1.90),(0,.17,.60),48) if op else ((0,-1.28,1.10),(0,.45,.50),38)));out('l20' if op else 'l16')
def l20():l16(1)
def l22():
    desk();felt_(.50,.40,0,.0,5);paper(.27,.36,(.0,-.04,.013),(0,0,8),img=f'{WK}/news2.png');loupe_(-.02,.03,-38,1.6,.020,(.93,.86,.66));cm((0,-.32,.46),(0,0,0),50);out('l22')
def l26():desk();felt_(.48,.40,0,.02,6);watch();cm((0,-.30,.44),(0,.02,0),50);out('l26')
def l35():desk();felt_(.48,.40,0,.02,6);watch(1);loupe_(.125,-.125,-62,1.0,.022);cm((0,-.30,.44),(0,.02,0),50);out('l35')
def l30():
    desk();felt_(.48,.42,0,.0,6);watch(0,-8,0,.055,.92);random.seed(8);b=BR();s=steel(.25)
    # one spring, sprung: a stretched coil lying on the cloth; three small cog wheels
    P=[(-.135+i*.0011,-.062+.004*math.sin(i*.05)+.0085*math.cos(i*.62),.024+.0085*math.sin(i*.62)) for i in range(150)];tube(P,.0017,s)
    for x,y,r in((.085,-.075,.016),(.135,-.020,.011),(.120,-.115,.012)):
        cyl(r,.005,(x,y,.017),b);cyl(r*.35,.007,(x,y,.018),s);[box((r*.34,r*.30,.005),(x+math.cos(a)*r*1.08,y+math.sin(a)*r*1.08,.017),b,(0,0,math.degrees(a)),bev=0) for a in [i*math.pi/5 for i in range(10)]]
    key((-.02,-.155,.024),(0,0,14),1.15,steel(.2));cm((0,-.34,.46),(0,-.025,0),48);out('l30',low=60)
# ---- below the stairs
def wallb():
    reset(800,1000,72,hs=.08);plane(4,4,(0,0,1.5),brick(),(90,0,0));return COP()
def wl():light((-.8,-1,2.2),(0,0,1.5),.4,24,(1,.88,.70));light((.9,-.8,1.4),(0,0,1.5),.5,9,(.65,.75,.95))
def l38():
    p=wallb()
    for (x,z),v,k in zip(((-.215,1.72),(.215,1.72),(-.215,1.28),(.215,1.28)),(3,7,5,2),range(4)):gauge_((x,-.08,z),v,k,1.06)
    for z in(1.72,1.28):cyl(.028,2,(0,-.045,z),p,(0,90,0));[cyl(.037,.03,(q*.44,-.045,z),BR(),(0,90,0),bev=.004) for q in(-1,1)]
    for x in(-.21,.21):cyl(.028,4,(x,-.045,1.5),p);cyl(.037,.03,(x,-.045,1.02),BR(),bev=.004)
    wl();cm((.26,-1.62,1.48),(.02,0,1.42),44);out('l38')
def l56():l47(1,0,'l56',1)
def l47(on=0,match=0,name='l47',lens=0):
    p=wallb();b=BR();cyl(.022,1.4,(0,-.05,.80),p);cyl(.034,.05,(0,-.05,1.50),b,bev=.005);box((.13,.02,.20),(0,-.010,1.47),b,bev=.006);[ball(.007,(qx*.050,-.024,1.47+qz*.080),steel()) for qx in(-1,1) for qz in(-1,1)]
    tube([(0,-.05,1.50),(0,-.13,1.50),(0,-.19,1.515),(0,-.22,1.55),(0,-.22,1.69)],.014,b);glamp(0,-.22,1.62-.155*1.25+.03,1.25,on,1);[cyl(.029,.02,(0,-.05,z),b,bev=.003) for z in(1.10,.80)]
    if match:e=empty((-.17,-.30,1.60),(0,38,0));cyl(.006,.2,(0,0,0),pbr((.62,.40,.18),rough=.8),par=e);cyl(.0075,.022,(0,0,.105),pbr((.04,.02,.02)),bev=.003,par=e);petite(-.098,-.30,1.692,1.7)
    if on:
        light((0,-.40,1.84),None,.05,7,(1,.80,.46),'POINT')
    if lens:
        g=loupe_(0,0,0,1.5,0,(1,.80,.36));g.location=(-.19,-.36,1.74);g.rotation_euler=(D(84),D(118),D(6))
    elif on:
        q=.25;box((.36,.03,.20),(q,-.02,1.22),dark(),bev=.006);box((.335,.004,.175),(q,-.036,1.22),b,bev=.002);box((.32,.004,.16),(q,-.038,1.22),pbr((.012,.075,.050),rough=.5),bev=.002);text('LARCH\nSTREET',.062,(q,-.042,1.22),pbr((.97,.90,.70),rough=.6),(90,0,0),.0006)
    wl();cm(*(((-.05,-1.24,1.64),(-.09,0,1.60),46) if lens else ((.10,-1.45,1.50),(.10,0,1.50),44) if on else ((0,-1.10,1.66),(-.03 if match else 0,0,1.62),46)));out(name)
def lZ():l47(1,0,'lZ')
def l44():l47(0,1,'l44')
def planche():reset(800,1000,72,hs=.10);bpy.context.view_layer.update()
def l6():
    S('planks',1.1);e=empty((-.03,.02,0),(0,0,14),1.15);box((.12,.08,.025),(0,0,.0125),pbr((.46,.035,.022),rough=.7),bev=.003,par=e);box((.1205,.0805,.010),(0,0,.0125),pbr((.10,.05,.03),rough=.9),bev=.001,par=e);box((.094,.056,.001),(0,0,.0256),pbr((.86,.74,.46)),bev=0,par=e);box((.088,.050,.0012),(0,0,.0258),pbr((.46,.035,.022)),bev=0,par=e);box((.084,.046,.0014),(0,0,.0260),pbr((.86,.74,.46)),bev=0,par=e);text('SAFETY\nMATCHES',.0165,(0,0,.0270),pbr((.10,.02,.02)),(0,0,0),.0002,par=e)
    for x,y,r in((.055,-.085,30),(.060,-.128,12),(-.050,-.100,-6)):
        g=empty((x,y,.005),(0,0,r),1.15);box((.078,.0046,.0046),(0,0,0),pbr((.66,.42,.18),rough=.8),bev=.0005,par=g);cyl(.0044,.012,(.042,0,0),pbr((.46,.035,.022),rough=.7),(0,90,0),bev=.002,par=g)
    cm((0,-.33,.38),(0,-.01,0),50);out('l6',low=70)
def l53a():l53((.34,.10,-.12),'l53a')
def l53(off=None,name='l53'):
    """a real shadow: rods scattered in depth between lamp and wall, lined up only from the lamp"""
    reset(800,1000,128,hs=.05);plane(5,4,(0,1,1.6),pbr((.40,.32,.19),rough=.95),(90,0,0));plane(5,4,(0,-.98,.8),aged('tilesL',1.1,(.80,.80,.80),0,.15,.5,.45,shift=False));box((5,.05,.16),(0,.975,.88),dark(),bev=.01);P=Vector((-.12,-.75,1.12));random.seed(9);m=[COP(),steel(.35),oak()]
    seg=[((-.36,1.92),(-.52,1.42)),((-.54,1.42),(-.08,1.42)),((-.20,1.70),(-.20,1.17)),((.12,1.80),(.24,1.92)),((.24,1.92),(.46,1.92)),((.46,1.92),(.56,1.78)),((.56,1.78),(.12,1.18)),((.12,1.18),(.60,1.18))]
    for i,(a,b) in enumerate(seg):
        A,B=[Vector((x,1,z)) for x,z in(a,b)];ta=.42+.28*((i*3)%7)/7+random.uniform(-.05,.05);tb=ta+random.choice((-.16,.16));p,q=P+(A-P)*ta,P+(B-P)*tb;d=q-p;L=d.length;o=cyl(.021*ta,L,(p+q)/2,m[i%3],r2=.021*tb,v=20);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y')
        lo=p if p.z<q.z else q;cyl(.0022,lo.z-.8,(lo.x,lo.y,(lo.z+.8)/2),steel(),v=8);cyl(.022,.008,(lo.x,lo.y,.804),BR())
    if off:P=P+Vector(off)
    light(P,None,.006,40,(1,.84,.56),'POINT');light((1.4,-1,2.4),(0,.3,1),.8,7,(.7,.8,1));cm((1.7,-1.05,1.75),(-.13,.85,1.40),34);out(name)
def l42():
    reset(800,1000,72,hs=.09);plane(5,5,(0,0,0),aged('tilesL',.62,(.80,.80,.80),0,.15,.5,.45,shift=False));plane(5,3,(0,1.1,1.5),brick(),(90,0,0));box((5,.05,.14),(0,1.075,.07),dark(),bev=.008);coffre(0,.05,0,-16,1.0);light((-.7,-.8,1.4),(0,0,.1),.35,22,(1,.88,.70));light((.8,-.5,1.0),(0,0,.15),.4,9,(.65,.75,1));cm((.10,-.78,.58),(0,.04,.13),44);out('l42',low=80)
def l57():
    S('planks',1.4);p=empty((-.01,.04,.004),(0,0,5));plane(.36,.45,(0,0,0),pic(f'{WK}/blue2.png',.9),par=p);cyl(.020,.40,(0,.232,.018),pic(f'{WK}/blue2.png',.9),(0,90,0),par=p)
    g=empty((.135,-.115,.020),(-90,0,0));gauge_((0,0,0),3,0,.33,par=g);wrench(-.065,-.135,24,.018,.95);cm((0,-.45,.60),(0,.035,0),46);out('l57')
# ---- the detective's bag
def lb_(n,its):bag(n,(.045,.17,.11),[lambda:pane(-.15,.19,-14,1.30),T_('lens',-.15,.12),lambda:loupe_(.09,.20,-40,1.25),T_('9',.14,.15)]+its)
def lbag0():lb_('lbag0',[])
def lbag1():lb_('lbag1',[lambda:wrench(-.01,-.07,18),T_('19',0,-.10)])
if __name__=='__main__':globals()[ARGS[0]]()
