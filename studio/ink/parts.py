"""The working parts of the machines, drawn by the same hand as the cards: straight views, one object per cell, cut out afterwards (cut.py)."""
from lampes6 import *
import lampes,json
import guests as G,props as P,bpy
K=.003
def ortho(w,h,px=1200,z=1.7,tilt=0):
    """looking straight down on w x h metres; tilt raises the near edge to show the sides"""
    reset(px,round(px*h/w),64,hs=.12);c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(w,h);c.clip_start=.01;o=bpy.data.objects.new('c',c);sc().collection.objects.link(o);sc().camera=o
    o.location=(0,-z*math.sin(D(tilt)),z*math.cos(D(tilt)));o.rotation_euler=(D(tilt),0,0)
def sc():return bpy.context.scene
def ground(c=(.62,.60,.54),z=-.06):
    o=P._box((9,9,.004),(0,0,z),pbr(c,rough=1),bev=0);return o
def suns(p=9,s=.5):light((-.55,.65,1.5),(0,0,0),s,p,(1,.95,.86));light((.7,-.5,1.3),(0,0,0),.9,p*.35,(.9,.95,1))
def grid(name,W,H,cells):
    json.dump({n:[(x-w/2+W/2)/W,(H/2-y-h/2)/W,w/W,h/W] for n,x,y,w,h in cells},open(f'{lampes.lib.R if hasattr(lampes,"lib") else "."}/r/{name}_cut.json','w'))
def pgear():
    """seven wheels: five of brass, the steel one of the crank, the red one of the sign"""
    ortho(.96,.72);ground();b=brass(.22);C=[]
    for i,(r,n,m) in enumerate(((18,7,b),(24,9,b),(30,12,b),(36,14,b),(42,16,b),(26,10,steel(.3)),(22,8,enamel((.66,.05,.04))))):
        x,y=[(-.36,.24),(-.16,.24),(.08,.24),(.34,.22),(-.32,-.10),(-.02,-.08),(.24,-.10)][i];w=(r+4)*2*K;gear(x,y,0,r*K,m,(0,0,0),n);C.append((f'g{(r if i<5 else ("c","o")[i-5])}',x,y,w,w))
    suns();grid('pgear',.96,.72,C);out('pgear')
def pbar():
    """five brass bars, the plain screw and the one with a notch"""
    BR_=[[78,62,186,138],[60,86,176,240]] if 0 else json.load(open('r/bars.json'));H=.9;ortho(.9,H);ground();b=brass(.22);C=[]
    for i,(x1,y1,x2,y2) in enumerate(BR_):
        l=math.hypot(x2-x1,y2-y1)*K;y=.36-i*.12;x0=-l/2-.03;P._box((l,.050,.012),(x0+l/2,y,.006),b,bev=.004)
        for q in(0,l):P._cyl(.0255 if q else .036,.0126,(x0+q,y,.0064),b,bev=.003)
        P._box((l*.70,.010,.004),(x0+l*.53,y,.0135),b,bev=.002);lathe([(0,0),(.014,0),(.013,.006),(.006,.010),(0,.011)],b,(x0+l,y,.0132),n=32);C.append((f'b{i}',x0+l/2,y,l+.1,.1))
    for i,x in enumerate((.32,.40)):
        y=-.36
        lathe([(0,0),(.026,0),(.027,.006),(.024,.012),(0,.013)],steel(.3),(x if i else .22,y,0),n=48);X=x if i else .22;P._box((.036,.007,.004),(X,y,.013),INK_(),bev=0)
        if i:
            for q in(-1,1):P._box((.011,.011,.016),(X+q*.023,y,.007),INK_(),(0,0,45),bev=0)
        C.append((f's{i}',X,y,.075,.075))
    suns();grid('pbar',.9,H,C);out('pbar')
SEEN=(48,0,0)
def key(x,y,m,k=9,r=3,h='sq',s=1,S=1):
    """the valve seen from three quarters above: head, hole, shoulder, rings, foot, all of them in one look"""
    v=valve(x,y,0,S,(-SEEN[0],0,0),m,k,r,h,0);lathe([(0,-.018),(.043 if s else .029,-.018),(.043 if s else .029,-.030),(0,-.030)],m,par=v,n=64);return v
def pvalve():
    ortho(.84,.63);ground(z=-.2);zn=brass(.24);C=[]
    for i,o in enumerate(json.load(open('r/valves.json'))):
        x,y=-.315+(i%4)*.21,.235-(i//4)*.21;key(x,y,zn if i<8 else brass(.2),o['k'],o['r'],o['h'],o['s'],1.12);C.append((f'v{i}',x,y-.030,.16,.20))
    suns(10);grid('pvalve',.84,.63,C);out('pvalve')
def lampf(name,bars,w=780,h=900):
    """lamp 38 from the front, on its green cloth. The bars lie one over the other exactly where the machine has them"""
    k=.00172;reset(w,h,64,hs=.10);paperw();tablet(1.9,.86,.10,.7175,'oak');v=vat(GR,.62,.46,0,.02,5);v.location.z+=.74;croft(0,.08,.752,1.06,38,0,-4)
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.clip_start=.01;c.sensor_fit='HORIZONTAL';c.ortho_scale=260*k;o=bpy.data.objects.new('c',c);sc().collection.objects.link(o);sc().camera=o;zc=.955;ev=D(9);o.location=(0,-2*math.cos(ev),zc+2*math.sin(ev));o.rotation_euler=(D(81),0,0)
    if h/w>1.4:c.shift_y=-.18
    b=brass(.22)
    for i,(x1,y1,x2,y2) in reversed(list(enumerate(bars))):
        l=math.hypot(x2-x1,y2-y1)*k;a=math.atan2(-(y2-y1),x2-x1);e=empty(((x1-130)*k,-.16-.012*(5-i),zc-(y1-150)*k),(90,0,0));f=empty((0,0,0),(0,0,math.degrees(a)));f.parent=e;K_=k/.003
        P._box((l,.050*K_,.007),(l/2,0,0),b,bev=.002,par=f)
        for q in(0,l):P._cyl((.0255 if q else .036)*K_,.0074,(q,0,.0003),b,bev=.0015,par=f)
        P._box((l*.70,.010*K_,.002),(l*.53,0,.0038),b,bev=.001,par=f);lathe([(0,0),(.014*K_,0),(.013*K_,.004),(0,.006)],b,(l,0,.0038),par=f,n=32);screw((0,0,.004),(0,0,0),f,.0255*K_,0)
        if i==2:[P._box((.011*K_,.011*K_,.006),(0,q*.023*K_,.006),INK_(),(0,0,45),bev=0,par=f) for q in(-1,1)]
    light((-.5,-1.2,1.7),(0,0,.95),.4,16,(1,.93,.80));light((.8,-1,1.2),(0,0,.95),.6,5,(.9,.95,1));out(name)
def plamp():lampf('plamp',[])
def k26():lampf('k26',json.load(open('r/bars.json')),800,1340)
def pdrum():
    """the collar of the first lamp, plain: the machine draws the groove on it"""
    ortho(300*K,304*K,900);P._box((2,2,.004),(0,0,-.5),pbr((.24,.40,.36),rough=.9),bev=0);b=brass(.24);y_=pbr((.80,.50,.13),.15,.65);r=.336;Y=lambda y:(152-y)*K
    hero(P._cyl(r,.74,(0,Y(151),0),y_,(90,0,0),v=128,bev=0))
    for y in(24,280):q=empty((0,Y(y),0),(90,0,0));lathe([(0,-.032),(.352,-.032),(.366,-.020),(.366,.020),(.352,.032),(0,.032)],b,par=q,n=128)
    light((-.35,.3,2.0),(0,0,0),1.0,16,(1,.95,.86));out('pdrum')
def plock():
    """the lock of the last door: iron plate, four screws, a hollow with nine notches"""
    ortho(.60,.60,900);P._box((.62,.62,.02),(0,0,-.03),pbr((.30,.36,.38),.5,.6),bev=0);P._cyl(.284,.024,(0,0,-.012),brass(.25),bev=.008,v=128);lathe([(0,.0005),(.176,.0005),(.176,.002)],INK_(),n=96);ring(.178,.010,(0,0,.002),steel(.3));[screw((q*.163,r*.163,0),(0,0,0),None,.018,30+q*20+r*9) for q in(-1,1) for r in(-1,1)]
    suns(6);out('plock')
def pdisc():
    ortho(.40,.40,700);ground();valve(0,0,0,2.70,(0,0,0));P._box((.024,.044,.006),(0,.105,.056),enamel((.70,.05,.04)),bev=.002);suns(5);grid('pdisc',.40,.40,[('disc',0,0,.32,.32)]);out('pdisc')
def pplate():
    """what the wheels turn on: green iron, brass frame, six axles"""
    ortho(300*K,264*K,1000);hero(P._box((.92,.82,.02),(0,0,-.02),pbr((.28,.44,.40),rough=.8),bev=0));b=brass(.25);at=lambda p:((p[0]-150)*K,(132-p[1])*K)
    for q in(-1,1):P._box((.92,.030,.03),(0,q*.383,0),b,bev=.006);P._box((.030,.80,.03),(q*.437,0,0),b,bev=.006)
    [screw((q*.437,r*.383,.015),(0,0,0),None,.011,q*30+r*14) for q in(-1,1) for r in(-1,1)]
    for p in([97.3,187.1],[152.1,150.2],[214.8,103.8],[154.2,72.3],[220.8,69],[243.7,126.3]):X,Y=at(p);lathe([(0,-.01),(.022,-.01),(.022,.004),(.013,.008),(.013,.03),(0,.032)],steel(.3),(X,Y,0),n=40)
    suns(8);out('pplate')
# ---------------------------------------------------------------- the night train
import rail2,rail3,night
U=.12
def cook(e):
    w=pbr((.93,.91,.86),rough=.95);lathe([(.120,0),(.124,.004),(.124,.075),(.118,.080)],w,par=e,n=72)
    for i in range(9):a=2*math.pi*i/9;ball(.062,(.095*math.cos(a),.095*math.sin(a),.120),w,(1,1,.9),e)
    ball(.110,(0,0,.135),w,(1,1,.55),e)
def felt(e):
    r=pbr((.50,.045,.07),rough=.95);lathe([(.0,.010),(.120,.010),(.205,.004),(.215,.010),(.205,.016),(.125,.024),(.118,.060),(.104,.105),(.075,.128),(0,.132)],r,par=e,n=96);lathe([(.1215,.022),(.1235,.026),(.1185,.054),(.1165,.056)],pbr((.03,.03,.06),rough=.7),par=e,n=96);b=empty((.085,-.092,.040),(0,0,-42));b.parent=e;[P._box((.045,.010,.030),(q*.024,0,0),pbr((.03,.03,.06),rough=.7),(0,q*14,0),bev=.003,par=b) for q in(-1,1)]
def lant_(e,c):
    b=brass(.25);k=pbr(c,rough=.5);lathe([(0,0),(.075,0),(.078,.008),(.070,.022),(.050,.028),(0,.028)],k,par=e,n=64);lathe([(.046,.028),(.066,.060),(.070,.095),(.060,.135),(.046,.150)],pbr((1,.80,.36),emit=1.1,ecol=(1,.74,.30)),par=e,n=64)
    [tube([(.062*math.cos(a),.062*math.sin(a),.022),(.082*math.cos(a),.082*math.sin(a),.090),(.056*math.cos(a),.056*math.sin(a),.158)],.0055,b,e) for a in(.785,2.356,3.927,5.498)]
    lathe([(.062,.148),(.066,.156),(.052,.172),(.030,.196),(.030,.206),(0,.208)],k,par=e,n=64);ring(.036,.0055,(0,0,.236),b,(90,0,0),par=e)
def ptok():
    """everything that walks, or can be picked up, on the plans of the train; seen from above and a little in front"""
    ortho(1.6,1.2,1200,2.4,42);ground(z=-.02);C=[];A=[]
    f=1/math.cos(D(42))
    def cell(n,i,j,o,s=1,w=.34,up=.05):
        x=-.6+i*.4;y=(.36-j*.40);e=empty((x,y*f,0),(0,0,0),s);o(e);C.append((n,x,y+up,w,w))
    cell('hat0',0,0,felt,.72);cell('hata',1,0,G.cap,.66,up=.0);cell('hatb',2,0,cook,.86,up=.07);cell('box',3,0,lambda e:None,1)
    e=empty((.60,.36*f,0),(0,0,14));t=enamel((.03,.24,.22));P._box((.22,.13,.12),(0,0,.06),t,bev=.012,par=e);b=brass(.25);[P._box((.228,.136,.010),(0,0,z),b,bev=.003,par=e) for z in(.080,)];P._box((.030,.012,.030),(0,-.068,.072),b,bev=.003,par=e);tube([(-.04,0,.120),(-.03,0,.150),(.03,0,.150),(.04,0,.120)],.007,b,e)
    for i,(n,c) in enumerate((('la',(.05,.16,.55)),('lb',(.88,.84,.72)),('l0',(.80,.42,.05)))):cell(n,i,1,lambda e:lant_(e,c),1.05,up=.09)
    suns(16);grid('ptok',1.6,1.2,C);out('ptok')
def plan_(n):
    """one floor of the train from above: carpet where one can walk, seats, tables and stoves where one cannot"""
    M=json.load(open('r/levels.json'))[str(n)];H,W=len(M),len(M[0]);w,h=W*U,H*U;ortho(w,h,1100,2.2);X=lambda x:(x+.5)*U-w/2;Yv=lambda y:h/2-(y+.5)*U
    wd,dk=wood('oak'),wood('dark');red=pbr((.40,.022,.045),rough=.95);dm=pbr((.90,.62,.16),rough=.9);cu=pbr((.05,.11,.30),rough=.95);wh=pbr((.93,.91,.85),rough=.9);b=brass(.25)
    til=pbr((.80,.74,.58),rough=.9);o=P._box((w,h,.01),(0,0,-.005),til if n==2 else red,bev=0);o['flat']=1
    wall=lambda x,y:not(0<=y<H and 0<=x<W) or M[y][x]=='#'
    for y in range(H):
        for x in range(W):
            c=M[y][x];cx,cy=X(x),Yv(y)
            if c!='#':
                q=P._box((.020,.020,.002),(cx,cy,.001),dm if n!=2 else pbr((.12,.30,.36),rough=.9),(0,0,45),bev=0);q['flat']=1;q.scale=(.82,.82,1);continue
            edge=x in(0,W-1) or y in(0,H-1);P._box((U*.985,U*.985,.050),(cx,cy,.025),wd if edge else dk,bev=.004)
            if edge:
                if (x in(0,W-1))!=(y in(0,H-1)):P._box((.030,.086,.004) if x in(0,W-1) else (.086,.030,.004),(cx,cy,.052),pbr((.12,.26,.52),rough=.5),bev=.002);P._box((.040,.096,.003) if x in(0,W-1) else (.096,.040,.003),(cx,cy,.0505),dk,bev=.002)
            elif n==1:
                P._box((.090,.066,.026),(cx,cy-.012,.060),cu,bev=.012);P._box((.096,.022,.044),(cx,cy+.036,.068),pbr((.03,.07,.20),rough=.95),bev=.008);[P._box((.010,.074,.032),(cx+q*.044,cy-.006,.066),wd,bev=.003) for q in(-1,1)]
            elif (x*7+y*5)%3==0:
                P._box((.100,.100,.012),(cx,cy,.056),iron(),bev=.003);[P._box((.008,.084,.006),(cx+i*.018,cy,.064),steel(.3),bev=.002) for i in(-2,-1,0,1,2)]
            elif (x*7+y*5)%3==1:
                P._box((.100,.100,.010),(cx,cy,.056),wh,bev=.004);[P._box((.066,.044,.006),(cx-.004+i*.004,cy-.004+i*.005,.064+i*.006),(wh,cu,wh)[i],(0,0,(8,-6,14)[i]),bev=.002) for i in range(3)]
            else:
                P._box((.096,.096,.012),(cx,cy,.056),wd,bev=.004);P._box((.060,.060,.030),(cx,cy,.076),b,(0,0,20),bev=.006);P._box((.046,.046,.004),(cx,cy,.092),dk,(0,0,20),bev=.002);P._box((.050,.010,.008),(cx+.040,cy+.015,.086),b,(0,0,20),bev=.002)
    light((-.5,.6,1.9),(0,0,0),.9,24,(1,.95,.86));light((.6,-.5,1.6),(0,0,0),1.2,10,(.9,.95,1));out(f'pt{n}')
def pt1():plan_(1)
def pt2():plan_(2)
def pt3():plan_(3)
def side(w,h,px=1200):
    """looking level, from the front, on w x h metres"""
    reset(px,round(px*h/w),64,hs=.14);c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(w,h);c.clip_start=.01;o=bpy.data.objects.new('c',c);sc().collection.objects.link(o);sc().camera=o;o.location=(0,-2.0,0);o.rotation_euler=(D(90),0,0)
def wheels(e,xs,r=.036):
    for x in xs:
        q=empty((x,-.085,r-.012),(90,0,0));q.parent=e;lathe([(0,0),(r,0),(r,.010),(r*.80,.012),(r*.74,.004),(r*.30,.004),(r*.28,.016),(0,.016)],steel(.35),par=q,n=48);[P._box((r*1.5,.007,.004),(0,0,.006),steel(.35),(0,0,a),bev=0,par=q) for a in(0,45,90,135)]
def pwag():
    """the four carriages and the engine, from the side"""
    side(1.6,1.26);P._box((9,.01,9),(0,.6,0),pbr((.62,.60,.54),rough=1),bev=0);b=brass(.25);C=[];cr=pbr((.90,.84,.68),rough=.8);W=.64;k=.01
    for i,(n,c) in enumerate((('V',(.34,.17,.055)),('D',(.42,.025,.045)),('S',(.035,.12,.36)),('L',(.035,.20,.13)))):
        x=-.40+(i%2)*.80;z=.39-(i//2)*.42;e=empty((x,0,z-.10));m=enamel(c);P._box((W-.02,.16,.030),(0,0,.050),iron(),bev=.004,par=e);wheels(e,(-.22,-.13,.13,.22));P._box((W-.02,.16,.200),(0,0,.165),m,bev=.008,par=e)
        P._box((W-.02,.166,.009),(0,0,.100),b,bev=.002,par=e);P._box((W-.02,.166,.009),(0,0,.250),b,bev=.002,par=e);lathe([(0,-W/2),(.095,-W/2),(.095,W/2),(0,W/2)],cr,(0,0,.246),(0,90,0),par=e,n=64).scale=(.45,1,1)
        if n=='V':[P._box((.12,.008,.150),(q*.14,-.082,.165),wood('oak'),bev=.004,par=e) for q in(-1,1)]
        if n=='V' and 0:pass
        C.append((f'w{n}',x,z+.04,.70,.38))
    e=empty((-.38,0,-.58));d=pbr((.055,.075,.10),.3,.45);P._box((.60,.15,.034),(0,0,.050),iron(),bev=.004,par=e);wheels(e,(-.21,-.09),.034);wheels(e,(.07,.20),.050)
    lathe([(0,-.30),(.082,-.30),(.088,-.29),(.088,.08),(0,.08)],d,(-.0,0,.155),(0,90,0),par=e,n=72);[lathe([(.0885,q),(.0905,q+.002),(.0905,q+.012),(.0885,q+.014)],b,(0,0,.155),(0,90,0),par=e,n=72) for q in(-.27,-.14,-.01)]
    P._box((.21,.17,.215),(.185,0,.175),d,bev=.006,par=e);P._box((.25,.20,.016),(.185,0,.290),iron(),bev=.005,par=e);P._box((.085,.176,.075),(.185,0,.220),pbr((1,.80,.36),emit=.8,ecol=(1,.74,.30)),bev=.003,par=e);lathe([(0,0),(.030,0),(.024,.03),(.026,.085),(.040,.105),(.040,.115),(0,.115)],d,(-.22,0,.235),par=e,n=48);lathe([(0,0),(.028,0),(.028,.030),(.014,.050),(0,.054)],b,(-.07,0,.238),par=e,n=48);P._box((.03,.14,.05),(-.315,0,.060),enamel((.42,.03,.04)),bev=.004,par=e)
    C.append(('wE',-.38,-.40,.70,.42));light((-.5,-1.5,1.2),(0,0,.0),.6,30,(1,.95,.86));light((.8,-1.4,-.2),(0,0,0),.8,8,(.9,.95,1));json.dump({n:[(x-w/2+.8)/1.6,(.63-z-h/2)/1.6,w/1.6,h/1.6] for n,x,z,w,h in C},open('r/pwag_cut.json','w'));out('pwag')
def pyard():
    """the panel of the signal box: dark green enamel in a brass frame"""
    ortho(352*K,252*K,1000);hero(P._box((1.06,.76,.02),(0,0,-.02),pbr((.045,.13,.13),rough=.6),bev=0));b=brass(.25)
    for q in(-1,1):P._box((1.06,.028,.03),(0,q*.365,0),b,bev=.006);P._box((.028,.76,.03),(q*.515,0,0),b,bev=.006)
    [screw((q*.515,r*.365,.015),(0,0,0),None,.010,q*30+r*14) for q in(-1,1) for r in(-1,1)];light((0,0,2.2),(0,0,0),1.6,16,(1,.97,.9));out('pyard')
def pseat():
    """the dining table from above: six chairs, six places"""
    k=.008;ortho(300*k,290*k,1000,4);pt=lambda x,y,z=0:((x-150)*k,(145-y)*k,z)
    pass
    try:_p()
    except Exception as ex:print('floor',ex);P._box((3,3,.01),(0,0,-.01),wood('oak'),bev=0)
    P._box((1.98,1.62,.006),(0,.03,.004),pbr((.36,.022,.045),rough=.95),bev=0);[P._box((a,c,.007),(0,.03,.004),m,bev=0) for a,c,m in()]
    for q in(-1,1):P._box((1.98,.10,.008),(0,.03+q*.76,.004),pbr((.03,.17,.11),rough=.95),bev=0);P._box((.10,1.42,.008),(q*.94,.03,.004),pbr((.03,.17,.11),rough=.95),bev=0)
    for i in range(6):
        a=i*math.pi/3;x,y=150+88*1.12*math.sin(a),140-88*math.cos(a);load('GreenChair_01',pt(x,y),(0,0,-math.degrees(math.atan2(math.sin(a)*(1 if i%3 else 0),math.cos(a) if i%3==0 else 0))),.80)
    P._box((128*k,92*k,.04),pt(150,140,.72),wood('oak'),bev=.02);P._box((122*k,86*k,.01),pt(150,140,.745),pbr((.90,.86,.76),rough=.95),bev=.004);P._box((30*k,86*k,.004),pt(150,140,.752),pbr((.42,.03,.05),rough=.95),bev=0) if 0 else None
    w=enamel((.93,.91,.86));b=steel(.3)
    for i in range(6):
        a=i*math.pi/3;x,y=150+88*1.12*math.sin(a),140-88*math.cos(a);u,v=max(111,min(189,x)),max(117,min(163,y));p=pt(u,v,.752);lathe([(0,0),(.045,0),(.070,.010),(.066,.008),(.044,.004),(0,.004)],w,p,n=64)
        r=empty(p,(0,0,-math.degrees(a) if i%3==0 else (-90 if i<3 else 90)));[P._box((.008,.10,.004),(q*.092,0,.002),b,bev=0,par=r) for q in(-1,1)]
    e=empty(pt(152,140,.752),(0,0,-80),.72);P._box((.19,.25,.012),(0,0,.006),pbr((.90,.62,.16),rough=.8),bev=.002,par=e);P._box((.004,.25,.013),(-.035,0,.0065),pbr((.55,.34,.08),rough=.8),bev=0,par=e)
    light((-1.2,1.4,3.4),(0,0,.4),1.2,80,(1,.94,.82));light((1.2,-1.2,3),(0,0,.4),1.6,30,(.95,.97,1));out('pseat')
def _p(w=2.7,d=2.6,L=.60,B=.12):
    m=wood('floor');c=s=math.cos(D(45))
    for a in range(-40,41):
        for b in range(-7,8):
            for r,cx,cy in((0,L/2,B/2),(90,2*L-B/2,L/2)):
                X=a*B+b*L+cx;Y=a*B-b*L+cy;x,y=X*c-Y*s,X*s+Y*c
                if abs(x)<w/2 and abs(y)<d/2:P._box((L*.994,B*.975,.012),(x,y,-.008),m,(0,0,45+r),bev=.0014)
def prod():
    """the four pieces of the lamp, to wind the strip round"""
    ortho(.96,1.0,1100);ground(z=-.12);b=brass(.24);C=[]
    for i,n in enumerate((7,4,6,5)):
        R=17*n/math.pi*1.02*K*.86;y=(.36,.13,-.09,-.33)[i];l=.426;e=empty((0,y,0),(0,90,0));m=pbr((.80,.50,.13),.35,.5)
        P_=[(0,-l),(R*.96,-l),(R,-l+.006),(R,l-.006),(R*.96,l),(0,l)]
        lathe([(0,-l),(R,-l+.004),(R,l-.004),(0,l)],pbr((.20,.085,.040),rough=.8) if i==2 else m,par=e,n=96)
        for q in((-l+.02,l-.02) if i!=3 else (-l+.02,-l+.045,l-.045,l-.02)):lathe([(R-.002,q-.010),(R*1.10,q-.008),(R*1.10,q+.008),(R-.002,q+.010)],b,par=e,n=96)
        C.append((f'rod{i}',0,y,.90,R*2.36))
    light((-.3,.7,1.6),(0,0,0),.7,14,(1,.95,.86));light((.3,-.5,1.8),(0,0,0),1.0,8,(.95,.97,1));grid('prod',.96,1.0,C);out('prod')
def pglim():
    """the small lamp that throws the shadow"""
    side(.40,.40,500);P._box((9,.01,9),(0,.6,0),pbr((.62,.60,.54),rough=1),bev=0);e=empty((0,0,-.15),(0,0,0),1.15);b=brass(.25);lathe([(0,0),(.075,0),(.078,.010),(.060,.020),(.064,.060),(.050,.085),(.026,.095),(0,.095)],b,par=e,n=72);ring(.026,.006,(.090,0,.050),b,(90,0,0),par=e);lathe([(.024,.095),(.030,.105),(.046,.150),(.040,.190),(.024,.225),(.022,.255)],pbr((1,.85,.45),emit=1.0,ecol=(1,.78,.34)),par=e,n=72)
    light((-.5,-1.5,1.0),(0,0,.0),.6,10,(1,.95,.86));json.dump({'glim':[.1,.02,.8,.96]},open('r/pglim_cut.json','w'));out('pglim')
def pmap():
    """what one can see from far away, on Miss Croft's map: water tower, chimney, bridge, station clock, gasholder"""
    ortho(1.8,1.2,1300,2.4,50);ground(z=-.02);C=[];f=1/math.cos(D(50));wd,dk=wood('oak'),wood('dark');ir=iron();br=pbr((.50,.15,.08),rough=.8);st=pbr((.80,.72,.56),rough=.8);gr=pbr((.10,.32,.27),rough=.6);wh=pbr((.93,.90,.80),rough=.6);bk=pbr((.03,.02,.03),rough=.6);wa=pbr((.18,.42,.55),rough=.4)
    def cell(n,x,y,o,up=.10,w=.40):
        e=empty((x,y*f,0),(0,0,-14 if n!='mbridge' else 0),1);o(e);C.append((n,x,y+up,w,w))
    def tower(e):
        for i in(-1,1):
            for j in(-1,1):tube([(i*.075,j*.075,0),(i*.055,j*.055,.17)],.009,dk,e)
        for i in(-1,1):tube([(i*.072,-.072,.02),(-i*.058,-.058,.15)],.005,dk,e)
        lathe([(0,.165),(.095,.165),(.095,.18),(.082,.18),(.082,.285),(.090,.288),(.012,.345),(0,.345)],gr,par=e,n=40)
        for z in(.205,.26):lathe([(.083,z-.006),(.087,z-.006),(.087,z+.006),(.083,z+.006)],ir,par=e,n=40)
    def chimney(e):
        P._box((.17,.13,.07),(-.05,0,.035),br,bev=.003,par=e);P._box((.19,.15,.012),(-.05,0,.075),dk,bev=.003,par=e)
        lathe([(0,0),(.048,0),(.030,.34),(.038,.345),(.038,.37),(.020,.37),(.020,.34),(0,.34)],br,(.07,-.01,0),par=e,n=36)
        lathe([(.0335,.30),(.036,.30),(.036,.312),(.0335,.312)],wh,(.07,-.01,0),par=e,n=36)
        for x in(-.10,-.05,0):P._box((.026,.004,.030),(x,-.066,.035),pbr((.95,.75,.25),rough=.4),bev=.002,par=e)
    def bridge(e):
        P._box((.34,.05,.004),(0,-.055,0),wa,bev=0,par=e);P._box((.34,.10,.022),(0,0,.115),st,bev=.004,par=e)
        for s in(-1,1):P._box((.34,.010,.026),(0,s*.048,.136),st,bev=.003,par=e)
        for x in(-.15,0,.15):P._box((.040,.10,.11),(x,0,.052),st,bev=.004,par=e)
        for x in(-.075,.075):
            for k in range(24):
                u=-.055+.110*(k+.5)/24;h=.055+.050*math.sqrt(max(0,1-(u/.053)**2));q=P._box((.0050,.08,.106-h),(x+u,0,(h+.106)/2),st,bev=0,par=e) if h<.105 else None
            for k in range(7):
                a=math.pi*k/6;P._box((.022,.012,.016),(x+.048*math.cos(a),-.050,.055+.045*math.sin(a)),wh,(0,-math.degrees(a)+90,0),bev=.002,par=e)
    def clock(e):
        P._box((.11,.11,.24),(0,0,.12),st,bev=.004,par=e);P._box((.13,.13,.016),(0,0,.245),br,bev=.004,par=e);P._box((.12,.12,.09),(0,0,.296),st,bev=.004,par=e);P._box((.14,.14,.014),(0,0,.348),br,bev=.004,par=e)
        P._cyl(.044,.006,(0,-.061,.296),wh,(90,0,0),bev=.001,par=e);ring(.045,.004,(0,-.064,.296),ir,(90,0,0),e)
        P._box((.005,.004,.032),(0,-.066,.310),bk,bev=.001,par=e);P._box((.024,.004,.005),(.010,-.066,.296),bk,bev=.001,par=e)
        P._box((.030,.006,.060),(0,-.056,.030),dk,bev=.002,par=e);P._box((.020,.006,.030),(0,-.056,.16),bk,bev=.002,par=e)
    def gas(e):
        lathe([(0,0),(.115,0),(.115,.10),(.105,.105),(.105,.18),(.090,.195),(0,.21)],gr,par=e,n=48);lathe([(.116,.092),(.120,.092),(.120,.106),(.116,.106)],ir,par=e,n=48)
        for k in range(8):
            a=D(k*45+10);tube([(.140*math.cos(a),.140*math.sin(a),0),(.140*math.cos(a),.140*math.sin(a),.26)],.006,ir,e)
        for z in(.13,.26):ring(.140,.005,(0,0,z),ir,(0,0,0),e)
    cell('mtower',-.62,.16,tower);cell('mclock',0,.16,clock,up=.13);cell('mchimney',.60,.16,chimney,up=.13);cell('mgas',-.40,-.42,gas,up=.08);cell('mbridge',.35,-.42,bridge,up=.04)
    suns(20);grid('pmap',1.8,1.2,C);out('pmap')
def phouse():
    """the numbered houses of the same map: a red brick house for a lamp, a plain block for the others; both carry a pale plate for the number"""
    ortho(1.0,.5,1100,2.4,50);ground(z=-.02);C=[];f=1/math.cos(D(50));br=pbr((.50,.15,.08),rough=.8);st=pbr((.80,.72,.56),rough=.8);sl=pbr((.16,.20,.24),rough=.6);wh=pbr((.95,.91,.78),rough=.6);oc=pbr((.72,.52,.24),rough=.8);tc=pbr((.72,.32,.14),rough=.8);wn=pbr((.95,.75,.25),rough=.4)
    def gable(e,w,d,h,r,m,rm):
        P._box((w,d,h),(0,0,h/2),m,bev=.003,par=e)
        for s in(-1,1):
            L=math.hypot(d/2+.02,r);P._box((w+.03,L,.014),(0,s*(d/4+.004),h+r/2),rm,(-s*math.degrees(math.atan2(r,d/2+.02)),0,0),bev=.003,par=e)
    pl=pbr((.96,.90,.72),emit=.55,ecol=(1,.93,.74));dk=wood('dark')
    def plate(e,y,z):P._box((.255,.008,.160),(0,y-.004,z),dk,bev=.002,par=e);P._box((.238,.008,.144),(0,y-.007,z),pl,bev=.001,par=e)
    def house(e):
        gable(e,.29,.17,.235,.055,br,sl);plate(e,-.088,.139);P._box((.040,.006,.052),(-.095,-.088,.026),dk,bev=.002,par=e);[P._box((.034,.006,.030),(x,-.088,.026),wn,bev=.002,par=e) for x in(-.02,.045,.10)]
        P._box((.045,.045,.09),(.085,.02,.305),br,bev=.002,par=e);P._box((.056,.056,.012),(.085,.02,.353),st,bev=.002,par=e);[P._cyl(.010,.026,(.085+q*.013,.02,.371),tc,bev=.001,par=e) for q in(-1,1)]
        for y in(-.035,.035):P._box((.006,.030,.045),(.147,y,.13),wn,bev=.002,par=e)
    def block(e):
        P._box((.29,.17,.235),(0,0,.1175),oc,bev=.003,par=e);P._box((.31,.19,.016),(0,0,.242),st,bev=.003,par=e);P._box((.265,.145,.006),(0,.0,.253),sl,bev=.001,par=e);plate(e,-.086,.142);[P._box((.030,.006,.036),(x,-.088,.030),wn,bev=.002,par=e) for x in(-.09,-.03,.03,.09)]
        P._box((.05,.045,.055),(-.07,.03,.276),br,bev=.002,par=e);P._box((.06,.055,.010),(-.07,.03,.306),st,bev=.002,par=e)
        for y in(-.035,.035):P._box((.006,.030,.045),(.147,y,.14),wn,bev=.002,par=e)
    for n,x,o in(('mhouse',-.25,house),('mblock',.25,block)):e=empty((x,-.10*f,0),(0,0,-15),1);o(e);C.append((n,x,.02,.42,.42))
    suns(20);grid('phouse',1.0,.5,C);out('phouse')
if __name__=='__main__':[globals()[a]() for a in ARGS[:1]]
