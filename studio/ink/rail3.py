"""The night train, third hand: every place has its own angle, its own light, and something close to the eye.
Nothing stands alone on an empty carpet any more; the drawing fills the part of the card that the text leaves free."""
import rail,rail2,props as P
from rail2 import *
from lib import dial
import lib;lib.BARS='train'
CR=(.88,.82,.66)
def wclock(x,y,z,r,h,m,rot=0,par=None):
    """a railway clock: turned oak ring, brass bezel, enamel dial"""
    e=empty((x,y,z),(0,0,rot));e.parent=par;q=empty((0,0,0),(90,0,0));q.parent=e;k=wood('dark')
    lathe([(0,0),(r*1.36,0),(r*1.40,r*.05),(r*1.34,r*.16),(r*1.22,r*.20),(r*1.18,r*.27),(r*1.06,r*.27),(r*1.04,r*.20),(0,r*.20)],k,par=q,n=72)
    ring(r*1.035,r*.055,(0,0,r*.27),brass(.25),par=q)
    d=empty((0,0,r*.21));d.parent=q;face_(d,r,h,m)
    P._box((r*.56,r*.18,r*.34),(0,-r*.10,-r*1.46),k,bev=r*.03,par=e);P._box((r*.62,r*.22,r*.06),(0,-r*.11,-r*1.65),k,bev=r*.02,par=e);knob((0,-r*.19,-r*1.46),(90,0,0),e);return e
def face_(e,r,h,m):
    """plain railway figures, bold minute marks, one short hand and one long"""
    k=pbr((.02,.015,.02),rough=.5);P._cyl(r,.004,(0,0,0),pbr((.95,.90,.74),rough=.5),v=96,par=e);z=.0035
    for i in range(1,13):a=D(90-i*30);text(str(i),r*.24,(math.cos(a)*r*.72,math.sin(a)*r*.72,z),k,(0,0,0),.0006,par=e)
    for i in range(60):
        a=D(i*6);big=i%5==0;P._box((r*(.085 if big else .045),r*(.030 if big else .012),.0012),(math.cos(a)*r*.925,math.sin(a)*r*.925,z),k,(0,0,i*6),bev=0,par=e)
    for L,w,ang,q in((.50,.075,(h%12+m/60)*30,.004),(.86,.042,m*6,.007)):
        p=empty((0,0,z+q),(0,0,-ang));p.parent=e;P._box((r*w,r*L*1.18,.002),(0,r*L*.41,0),k,bev=0,par=p)
    P._cyl(r*.055,.006,(0,0,z+.010),k,par=e)
def breadrolls(x,y,z,s=1,par=None):
    """bread rolls in a folded napkin, on a plate (there is no dish cover any more: it could be taken for a bell)"""
    e=empty((x,y,z),(0,0,0),s);e.parent=par;plate_((0,0,0),(0,0,0),.17,e);c=pbr((.80,.48,.17),rough=.9);w=pbr((.42,.20,.06),rough=.95);n=cloth((.93,.90,.82))
    for q in(0,90):o=P._box((.23,.115,.008),(0,0,.022+q*.0001),n,(0,0,28+q),bev=.003,par=e)
    for i,(u,v,h,a) in enumerate(((-.062,-.030,.055,20),(.058,-.040,.055,-28),(.004,.058,.055,6),(.0,.0,.105,-52))):
        g=empty((u,v,h),(0,0,a));g.parent=e;o=lathe([(0,-.036),(.034,-.034),(.056,-.018),(.060,.0),(.050,.022),(.030,.036),(0,.041)],c,par=g,n=40);o.scale=(1.28,.86,1)
        for q in(-.013,.013):tube([(X,q+X*.10,.0425-.0085*(abs(X)/.05)**2-.002) for X in(-.042,-.028,-.014,0,.014,.028,.042)],.0020,w,g)   # two cuts of the baker's knife, along the crust
    return e
def pile(x,y,z,n,r=.11,par=None):[plate_((x+math.sin(i*2.1)*.002,y+math.cos(i*1.7)*.002,z+i*.012),(0,0,i*17),r,par) for i in range(n)]
def pot(x,y,z,r=0,s=1):return hero(load('tea_set_01',(x,y,z),(0,0,r),s,only=['pot']))
def cup(x,y,z,r=0,s=1.0):return hero(load('tea_set_01',(x,y,z),(0,0,r),s,only=['cup_small_01']))
def buffet(x,y,w,d,h,n=2,par=None):
    """a service cupboard: panelled doors, brass knobs, a rail round the top"""
    k=wood('dark');b=brass(.25);P_=[]
    box((w,d,h-.04),(x,y,(h-.04)/2),wood('oak'),bev=.004);box((w+.05,d+.05,.04),(x,y,h-.02),k,bev=.010);box((w+.03,d+.03,.08),(x,y,.04),k,bev=.008)
    for i in range(n):
        u=x-w/2+(i+.5)*w/n;panel(w/n-.10,h-.30,(u,y-d/2-.004,h/2+.0));knob((u+(w/n/2-.09)*(1 if i%2==0 else -1),y-d/2-.02,h*.55),(90,0,0))
    [P._cyl(.006,.06,(x-w/2+.02+i*(w-.04)/6,y+d/2-.02,h+.03),b) for i in range(7)];P._cyl(.007,w,(x,y+d/2-.02,h+.062),b,(0,90,0))
def napkin(x,y,z,r=0,c=CR,s=1):
    """a napkin folded as a fan of pleats"""
    m=cloth(c);e=empty((x,y,z),(0,0,r),s)
    sheetm(lambda u,v:((u-.5)*(.05+.20*v),.012*math.sin(u*math.pi*12)*(1-.3*v),.01+v*.15-.10*(u-.5)**2*v*4),96,12,m,par=e,th=.002);P._box((.055,.034,.022),(0,0,.018),brass(.3),bev=.006,par=e)
def cruet(x,y,z,s=1):
    e=empty((x,y,z),(0,0,20),s);m=ST(.25);g=pbr((.62,.80,.86),rough=.15);lathe([(0,0),(.062,0),(.064,.006),(.055,.012),(0,.012)],m,par=e)
    P._cyl(.004,.15,(0,0,.085),m,par=e);ring(.016,.004,(0,0,.172),m,(90,0,0),par=e)
    for q in(-1,1):lathe([(0,.012),(.020,.012),(.023,.02),(.023,.060),(.012,.074),(.012,.084)],g,(q*.032,0,0),par=e,n=28);lathe([(.014,.084),(.015,.10),(.006,.110),(0,.111)],m,(q*.032,0,0),par=e,n=28)
# the dining car is not the sleeping car: pale walls and a blue carpet, on every card that happens there
DINING='n12 n25 n36 n84 n93 n91 n28 n95'.split()
if ARGS and ARGS[0] in DINING:
    import train as _t
    _t.wall_=lambda:_t.aged('wpTr',.7,(1,1,1),0,0,.6,.85,shift=False);_c=_t.carpet;_t.carpet=lambda img,*a,**k:_c('carpF.png' if img=='carpC.png' else img,*a,**k)
def n36():
    """the end of the dining car: the platform door in the side wall, the galley at the end, and between them the clock"""
    troom(2.7,3.4,2.5,.92,'carpC.png');k=wood('dark');b=brass(.25);Y=1.66
    door((-1.32,.62,0),90,.78,2.02,glass=1);window(-1.31,.62,1.50,.54,.84,90,frame=k,strength=1,cols=1);sign((-1.24,.62,1.50),(0,0,90),.50,.13,'VALSERRE',.080,(.75,.68,.50),(.05,.03,.03))
    door((.76,Y,0),0,.80,2.02,-1);e=empty((.76,Y-.05,1.50));P._box((.36,.02,.40),(0,0,0),b,bev=.006,par=e);P._box((.33,.02,.37),(0,-.005,0),enamel(WH),bev=.004,par=e)
    [P.cutlery((q*.055,-.018,-.01),(90,0,0),k_,e,1.35) for q,k_ in((-1,'fork'),(1,'knife'))]
    wclock(-.36,Y-.03,1.76,.31,9,47);buffet(-.33,Y-.26,.98,.42,.92);pile(-.66,Y-.30,.925,9,.105);cup(-.42,Y-.36,.925,20,1.1);cup(-.30,Y-.26,.925,-40,1.1);breadrolls(-.02,Y-.28,.922,.92)
    x,y=.74,-.42;ttable(x,y,None,0);breadrolls(x-.02,y+.02,.765,1.0);cruet(x-.22,y+.24,.762,1.1);napkin(x+.20,y+.20,.765,-20)
    chaise(-.82,-.28,60);tag('33',(-1.20,.60,1.02));tag('24',(.76,Y-.13,.98));ceil_lamp(0,.5,2.5,1.1)
    light((0,-.8,2.3),(-.1,1.5,1.4),.5,54,(1,.86,.64));light((.6,-1.3,1.7),(.6,-.3,.8),.3,14,(1,.88,.70));light((-.4,.7,2.3),(-1.3,.6,1.2),.4,12,(1,.88,.7));light((0,.3,1.2),(0,.6,2.5),.8,20,(1,.90,.74));cam((.46,-1.62,1.60),(-.24,.95,1.06),32);out('n36',low=60)
def aisle(L=5.0,xs=(0,1,2),img='night'):
    troom(2.7,L,2.5,.92,'carpC.png');k=wood('dark')
    for i in xs:
        y=L/2-.95-i*1.5
        for q in(-1,1):window(q*1.345,y,1.52,.95,.80,-90*q,k,strength=1,img=img)
        ceil_lamp(0,y,2.5,1.1)
def galleyend(Y,h,m,bread=1):
    """the galley end of the dining car, always the same: sideboard and clock on the left, galley door with its plate on the right"""
    k=wood('dark');b=brass(.25);door((.76,Y,0),0,.80,2.02,-1);e=empty((.76,Y-.05,1.50));P._box((.36,.02,.40),(0,0,0),b,bev=.006,par=e);P._box((.33,.02,.37),(0,-.005,0),enamel(WH),bev=.004,par=e)
    [P.cutlery((q*.055,-.018,-.01),(90,0,0),k_,e,1.35) for q,k_ in((-1,'fork'),(1,'knife'))]
    wclock(-.36,Y-.03,1.76,.31,h,m);buffet(-.33,Y-.26,.98,.42,.92);pile(-.66,Y-.30,.925,9,.105);cup(-.42,Y-.36,.925,20,1.1);cup(-.30,Y-.26,.925,-40,1.1);breadrolls(-.02,Y-.28,.922,.92)
def n25():
    """the whole dining car, seen from the lounge: the same end wall, far away"""
    troom(2.7,8.4,2.5,.92,'carpC.png');k=wood('dark')
    for i in range(4):
        y=-1.7+i*1.55
        for q in(-1,1):window(q*1.345,y,1.52,.95,.80,-90*q,k,strength=1,img='night' if q>0 else 'night2');ttable(q*.98,y);chaise(q*.98,y-.60,180);chaise(q*.98,y+.60,0)
        ceil_lamp(0,y,2.5,1.15);light((0,y,2.25),None,.1,20,(1,.82,.58),'POINT')
    galleyend(4.10,9,38)
    light((0,3,2.0),(0,4.1,1.3),.3,20,(1,.88,.70));light((0,-3.2,1.7),(0,-1,.6),.6,24,(1,.88,.70));cam((.34,-3.55,1.72),(-.16,1.2,1.10),33);out('n25')
def dome(x,y,z,r=0,s=1):
    """the Inspector's round hat, brim down"""
    e=empty((x,y,z),(0,0,r),s);c=pbr((.10,.10,.13),rough=.95);o=lathe([(0,.012),(.086,.012),(.128,.006),(.140,.012),(.143,.020),(.134,.021),(.100,.016),(.094,.022),(.095,.060),(.086,.100),(.060,.128),(.028,.138),(0,.140)],c,par=e,n=72);o.scale=(1,1.16,1);q=lathe([(.0955,.020),(.0975,.021),(.0975,.046),(.0955,.047)],pbr((.42,.08,.06),rough=.7),par=e,n=72);q.scale=(1,1.16,1);return e
def n84():
    """close to the last table: the lantern, the cap; across the aisle, the Inspector's place, his hat, two dessert plates already empty, his notebook"""
    aisle(img='night2');Y=2.46;galleyend(Y,10,58)
    ttable(-.90,1.30,None,0);lan(-.86,1.42,.765,3.0,120,15);hero(cap_((-.72,1.12,.792),(-13,0,46),1.75));cup(-1.10,1.06,.764,30,1.4);chaise(-.96,.55,180)
    ttable(.42,.40,None,0);dome(.20,.66,.765,24,1.05);[(plate_((.58-q*.05,.50-q*.30,.766),(0,0,q*40),.095),P._box((.014,.006,.004),(.59-q*.05,.52-q*.30,.779),pbr((.80,.48,.17),rough=.9),(0,0,30),bev=.001),P.cutlery((.62-q*.05,.50-q*.30,.778),(0,0,64),'fork',None,1.0)) for q in(0,1)];note(.17,.12,(.22,.24,.768),(0,0,30),lines=5,col=(.98,.86,.62));tag('90',(-.9,1.2,.80))
    light((.2,.9,2.3),(-.9,1.6,1.2),.3,34,(1,.86,.64));light((.9,-.8,2.2),(.4,.4,.8),.3,20,(1,.88,.68));light((0,.6,1.2),(0,1.2,2.5),.8,18,(1,.90,.74));light((-.4,.9,1.3),(-.9,1.4,.8),.3,8,(1,.72,.34));cam((1.02,-.62,1.86),(-.52,1.36,1.02),29);out('n84',low=60)
def n93():
    """two old friends: a cap, two cups, bread broken in two, the lantern between them. Seen from the bench, very near"""
    lib.NIGHT='night2';troom(3,2.8,2.5,.92,'carpC.png');k=wood('dark');window(.10,1.39,1.52,1.25,.95,frame=k,strength=1,cols=3);drape(-.90,-.62,1.29,.90,2.16,1);drape(.78,1.04,1.29,.90,2.16,2)
    box((1.5,.86,.03),(0,.80,.735),wood('oak'));tablecloth(0,.80,.757,1.52,.88,.30);lan(.02,.98,.762,2.7,195,16);hero(cap_((-.34,.80,.768),(0,0,24),1.55))
    cup(.24,.60,.764,-30,1.5);cup(.44,.86,.764,40,1.5);random.seed(3)
    c=pbr((.74,.42,.14),rough=.9);w=pbr((.95,.86,.66),rough=.95)
    pot(-.02,.52,.764,150,1.35)
    note(.24,.17,(-.32,.53,.7655),(0,0,12),lines=6,col=(.98,.86,.62));tag('26',(-.32,.53,.77));tag('29',(.22,.76,.77))
    light((-.7,-.4,1.9),(0,.8,.85),.30,24,(1,.86,.64));light((.9,-.3,1.5),(0,.9,.9),.4,11,(.58,.70,1));light((0,-.1,2.3),(0,1.35,1.5),.4,12,(1,.88,.7));cm((.02,-.46,1.52),(-.05,.84,.84),35);out('n93',low=60)
def mine(name,L,extra=0):
    """your own compartment, from the door: the luggage is the subject, so we stand close to it"""
    cab();bed(-.70);lampe(.50,1.24,.88);door((1.115,.62,0),-90,.74,2.0);lugg(L);note(.24,.17,(.02,1.08,.8825),(0,0,-10),lines=5,col=(.95,.72,.42));tag('14',(.02,1.05,.89));tag('20',(1.05,.55,1.12))
    if extra:note(.17,.115,(.50,.08,.012),(0,0,28),col=(.98,.86,.62));tag('3',(.50,.08,.02))
    fold(.50,.34,.075,OC,(-.72,-.36,.70),4,None,3,RD);lived();lum();light((.7,-1.0,1.6),(.2,.4,.4),.3,14,(1,.88,.70));cam((.36,-1.74,1.70),(-.10,.62,.62),30);out(name,low=60)
def nA():mine('nA',[('trunk','b1',.62,.92,0,-14),('teal','b4',.00,.30,0,20),('big','b6',.00,.30,.24,14),('red','b3',.01,.30,.44,26),('hat','b2',-.74,.30,.70,0)],1)
def nA2():lib.NIGHT='night2';mine('nA2',[('trunk','b1',.05,.98,0,8),('teal','b4',-.72,.02,.700,86),('big','b6',.52,.26,0,-24),('red','b3',.05,.98,.52,-5),('hat','b2',.52,.26,.20,0)])
def nyw(on=1):
    """the front of the little station"""
    reset(800,1000,64,hs=.10);s=SNOW();k=wood('dark');g=enamel((.02,.13,.19));b=brass(.25);st=P._aged('plastered_wall_02',.8,(.62,.62,.64),.16,.3,.6,.8,(.7,.65,.55))
    [box((.155,.04,3.0),(-1.9+i*.160,1.0,1.5),wood('blue'),bev=.005) for i in range(25)];box((4,.10,.30),(0,.96,.15),st,bev=.02);box((4,.10,.08),(0,.95,2.42),k,bev=.01)
    sheetm(lambda u,v:((u-.5)*5,-2.2+v*3.2,.03+.04*nz(u*9,v*9)+.02*nz(u*40,v*30)+.10*max(0,v-.88)/.12),120,90,s,th=0);return s,k,g,b
def n42():
    """the stationmaster's corner of the platform: his window, his two flags, his lamp, his orders in a frame"""
    s,k,g,b=nyw();lit(-.62,.95,1.52,.74,.92,k,WARM(.8),cols=1,rows=2,snow=s);wclock(.42,.95,1.98,.20,9,49)
    e=empty((.42,.94,1.38));P._box((.44,.03,.52),(0,0,0),k,bev=.008,par=e);P._box((.37,.03,.45),(0,-.004,0),pbr((.90,.84,.66),rough=.9),bev=.002,par=e);P._box((.37,.004,.09),(0,-.021,.17),pbr((.05,.12,.30),rough=.9),bev=0,par=e)
    [P._box(((.28,.22,.30,.18)[i],.003,.012),((-.0,-.03,.01,-.05)[i],-.0205,.075-i*.062),INK_(),bev=0,par=e) for i in range(4)]
    bx=empty((-.10,.52,0),(0,0,-8));[box((1.35,.10,.035),(0,-.17+i*.115,.46),wood('oak'),bev=.008,par=bx) for i in range(4)];[tube([(q*.55,-.20,.06),(q*.55,-.18,.40),(q*.55,.18,.42),(q*.55,.24,.90)],.020,IR(),bx) for q in(-1,1)];[box((1.35,.03,.10),(0,.24+i*.01,.64+i*.13),wood('oak'),bev=.008,par=bx) for i in range(3)]
    for q,c in((0,(.62,.05,.05)),(1,(.04,.32,.16))):
        f=empty((-.02+q*.16,.36,.49),(0,78,24+q*9));f.parent=None;P._cyl(.011,.74,(0,0,.20),wood('oak'),par=f);lathe([(0,-.10),(.018,-.10),(.040,.02),(.046,.22),(.030,.40),(.013,.46)],cloth(c),par=f,n=40,wave=lambda t,j:.13*math.sin(6.2832*(t*6+j*.13)));ring(.047,.004,(0,0,.20),cloth(WH),par=f)
    lan(-.50,.40,.485,2.0,195,12);
    light((-1.6,-2.0,2.6),(0,.8,1.3),.7,70,(.66,.78,1));light((.8,-1.2,2.6),(.2,.9,1.3),.4,34,(1,.88,.66));light((-.5,-.2,1.2),(-.4,.8,.8),.2,8,(1,.84,.55));flakes(60,-1.2,1.2,-.8,.6,.3,2.4,.010);cam((.34,-1.75,1.66),(-.04,.7,1.18),36);out('n42',low=60)
def n82():
    """two doors of the sleeping car, close to: a breakfast order on one knob, shoes put out before the other"""
    troom(3.2,2.6,2.5,.95,'carpC.png');k=wood('dark');b=brass(.25);Y=1.26
    for x,n in((-.60,'64'),(.62,'65')):door((x,Y,0),0,.80,2.02,-1 if x<0 else 1);sign((x,Y-.05,1.52),(0,0,0),.21,.18,n,.130)
    for q in(-1,1):e=boot((-.70+q*.12,.86,.005),(0,0,14+q*7),.95,(.22,.10,.05))
    t=empty((.52,.78,.015),(0,0,-10));lathe([(0,0),(.24,0),(.262,.022),(.255,.026),(.236,.010),(0,.010)],ST(.25),par=t,n=72);[hero(o) for o in[]];pot(.46,.84,.027,120,1.35);cup(.64,.70,.027,-30,1.45);plate_((.40,.66,.027),(0,0,0),.085)
    e=empty((0,Y-.02,1.62));P._box((.10,.05,.22),(0,0,0),b,bev=.01,par=e);tube([(0,-.03,-.05),(0,-.12,-.07),(0,-.14,.0)],.010,b,e);lathe([(.03,0),(.045,.02),(.075,.13),(.070,.135),(.03,.02)],pbr((1,.86,.60),emit=.8,ecol=(1,.76,.45)),(0,-.14,.0),par=e,n=48)
    light((0,.9,1.75),None,.05,9,(1,.80,.5),'POINT');light((-.5,-1.1,2.1),(-.2,1.0,.7),.35,34,(1,.86,.64));light((.9,-.8,1.3),(.4,.9,.5),.4,12,(.60,.72,1));cam((-.34,-1.45,1.36),(.06,1.0,.80),33);out('n82',low=40)
def n91():
    """the Inspector's table from right above: his plate, his fork, and a cap where no cap should be"""
    troom(3,2.8,2.5,.92,'carpC.png');box((1.24,.98,.03),(0,0,.735),wood('oak'));tablecloth(0,0,.757,1.26,1.0,.28);w=pbr((.93,.80,.46),rough=.8)
    plate_((-.08,-.10,.764),(0,0,0),.20);e=empty((-.08,-.10,.775),(0,0,28))
    def wedge(bm):
        P0=[(0,0),(.150,-.045),(.150,.045)];A=[bm.verts.new((x-.07,y,0)) for x,y in P0];B=[bm.verts.new((x-.07,y,.055)) for x,y in P0];bm.faces.new(A[::-1]);bm.faces.new(B);[bm.faces.new((A[i],A[(i+1)%3],B[(i+1)%3],B[i])) for i in range(3)]
    mk(wedge,w,(0,0,0),(0,0,0),e,False);P.cutlery((.02,-.34,.768),(0,0,62),'fork',None,1.75);P.cutlery((.21,-.12,.766),(0,0,4),'knife',None,1.75);napkin(-.42,.14,.765,24,s=1.15);cruet(.02,.30,.762,1.3)
    hero(cap_((.31,.20,.768),(0,0,-34),1.35));cup(-.40,-.26,.764,30,1.4);[ball(.004+.003*(i%3),(.02+.05*math.sin(i*2.4),-.02+.05*math.cos(i*1.7),.790),w) for i in range(0)]
    chaise(.10,.98,8);chaise(-1.02,.05,86);light((-.6,-.5,2.1),(0,0,.76),.3,30,(1,.86,.64));light((.9,.4,1.6),(0,0,.76),.4,10,(.60,.72,1));cam((.02,-.62,1.98),(.0,.045,.76),36);out('n91',low=60)
def n95():
    """from the doorway: chairs pushed round, everyone's place turned towards us"""
    troom(2.7,4.4,2.5,.92,'carpC.png');k=wood('dark')
    for y in(1.45,.10):
        for q in(-1,1):window(q*1.345,y,1.52,.95,.80,-90*q,k,strength=1)
        ceil_lamp(0,y,2.5,1.1)
    window(0,2.19,1.58,1.0,.86,frame=k,strength=1,cols=3);wclock(.86,2.17,1.86,.20,10,24)
    for x,y,s in((-.80,1.40,1),(.82,1.25,1),(-.86,-.05,0),(.88,-.10,1)):ttable(x,y,None,s)
    for x,y,r in((-.26,1.30,8),(.30,1.05,-10),(-.34,-.02,14),(.34,.16,-18)):chaise(x,y,r)
    napkin(-.76,-.16,.765,20,s=1.2);cruet(-.96,.16,.762,1.2);light((0,-1.8,2.0),(0,.4,.8),.4,34,(1,.88,.68));light((0,1.0,2.3),(0,1.6,1),.4,26,(1,.86,.64));cam((.0,-2.0,1.34),(.0,.8,.84),34);out('n95',low=60)
def n28():
    """one foot in the air: the boot, enormous, seen from the carpet, and the tables above it"""
    troom(2.7,5,2.5,.92,'carpC.png');k=wood('dark')
    for y in(1.5,.1):
        for q in(-1,1):window(q*1.345,y,1.52,.95,.80,-90*q,k,strength=1);ttable(q*.92,y,None,q>0);chaise(q*.92,y+.62,0)
        ceil_lamp(0,y,2.5,1.1)
    door((0,2.46,0),0,.78,2.02,glass=1);P._box((.53,.02,.84),(0,2.455,1.42),WARM(.6),bev=.004);boot((.0,-1.10,.14),(0,16,-112),1.45,(.36,.15,.06))
    light((-.7,-2.2,1.8),(0,-1.1,.4),.3,22,(1,.88,.68));light((.8,-1.9,1.0),(0,-1.1,.4),.3,9,(.60,.72,1));light((0,.8,2.3),(0,1.2,1),.4,40,(1,.86,.64));cam((.30,-2.36,.92),(.02,-.4,.62),30);out('n28',low=60)
def trunk_(e):
    """the Inspector's trunk, standing at e"""
    b=brass(.25);t=leather((.55,.27,.13));th=pbr((.86,.72,.44),rough=.9);B=P._box;l=P._aged('metal_plate',.8,(.10,.22,.52),.05,.2,.4,.6,(.45,.50,.60));w,d,h=1.02,.62,.62
    B((w,d,h),(0,0,h/2+.02),l,bev=.018,par=e);sheetm(lambda u,v:((u-.5)*w,-d/2*math.cos(v*math.pi),h+.03+.16*math.sin(v*math.pi)**.75),10,30,l,par=e,th=.01);[mk(lambda bm,q=q:bm.faces.new([bm.verts.new((q*w/2,-d/2*math.cos(i/16*math.pi),h+.03+.16*math.sin(i/16*math.pi)**.75)) for i in range(17)]),l,(0,0,0),(0,0,0),e,False) for q in(-1,1)]
    F=-d/2-.012
    for z in(.05,h-.02,h+.06):B((w+.03,d+.03,.055),(0,0,z),t,bev=.006,par=e);rivets([(-w/2+.04+i*(w-.08)/12,F-.004,z) for i in range(13)],b,par=e,r=.007)
    for x in(-.34,.34):
        o,k=wood('oak'),0;B((.070,d+.04,h-.05),(x,0,h/2+.02),t,bev=.006,par=e);[stitches([(x+q*.027,F-.0095,.09),(x+q*.027,F-.0095,h-.06)],th,e,L=.012,w=.0016) for q in(-1,1)];sheetm(lambda u,v,x=x:(x+(u-.5)*.07,-(d/2+.012)*math.cos(v*math.pi),h+.045+.165*math.sin(v*math.pi)**.75),2,30,t,par=e,th=.01);tube([(x-.045,F-.016,h-.14),(x+.045,F-.016,h-.14),(x+.045,F-.016,h-.07),(x-.045,F-.016,h-.07)],.006,b,e,True);tube([(x,F-.016,h-.07),(x,F-.022,h-.11),(x,F-.016,h-.14)],.0045,b,e)
    for x in(-1,1):
        for z in(.05,h-.02,h+.06):B((.075,.012,.075),(x*(w/2-.022),F-.006,z),b,bev=.006,par=e);rivets([(x*(w/2-.022)+u*.022,F-.012,z+v*.022) for u in(-1,1) for v in(-1,1)],b,par=e,r=.005)
        tube([(x*(w/2+.015),-.10,.40),(x*(w/2+.045),-.09,.34),(x*(w/2+.045),.09,.34),(x*(w/2+.015),.10,.40)],.012,t,e)
    B((.15,.012,.17),(0,F-.006,h+.01),b,bev=.008,par=e);rivets([(u*.060,F-.012,h+.01+v*.070) for u in(-1,1) for v in(-1,1)],b,par=e,r=.006);keyhole((0,F-.013,h-.02),par=e,s=1.3);B((.055,.018,.060),(0,F-.014,h+.055),b,bev=.006,par=e);label((0,F-.006,.26),'BRUNET',.060,.32,.12,par=e)
def n32():
    """the Inspector's trunk, on a porter's trolley in the corridor"""
    troom(1.9,4.2,2.4,.95,'carpH.png');k=wood('dark')
    for y,n in((.10,'63'),(1.25,'62')):door((.935,y,0),-90,.72,2.0);sign((.895,y,1.55),(0,0,-90),.17,.15,n,.110)
    for y in(.2,1.5):window(-.945,y,1.5,.85,.9,90,k,strength=1);ceil_lamp(0,y,2.40,.95)
    door((0,2.06,0),0,.78,2.0,glass=1);P._box((.53,.02,.84),(0,2.055,1.42),WARM(.6),bev=.004)
    t=empty((0,-.45,0),(0,0,-16));[box((1.02,.125,.045),(0,-.26+i*.13,.21),wood('oak'),bev=.008,par=t) for i in range(5)];g=IR()
    for q in(-1,1):
        for y in(-.20,.20):lathe([(0,0),(.085,0),(.092,.012),(.092,.030),(.085,.040),(.065,.040),(.060,.022),(.024,.022),(.022,.05),(0,.052)],g,(q*.36,y*1.36,.092),(90 if y<0 else -90,0,0),t,n=40)
    e=empty((0,0,.235),(0,0,0),.92);e.parent=t;trunk_(e);hero(cap_((.20,-.02,1.00),(0,0,16),1.45)).parent=t
    tube([(-.52,-.22,.21),(-.70,-.24,.60),(-.80,-.24,1.02),(-.80,.24,1.02),(-.70,.24,.60),(-.52,.22,.21)],.018,g,t)
    light((-.4,-1.9,2.1),(0,-.4,.6),.35,32,(1,.88,.68));light((.6,-1.6,1.3),(0,-.5,.5),.3,9,(.60,.72,1));light((0,.8,2.2),(0,1.2,1),.3,20,(1,.86,.64));cam((.30,-2.02,1.52),(.0,-.1,.72),32);out('n32',low=60)
def n43():
    """on the bed, by the window: the open box, the hat, the lid thrown on the pillow"""
    cab();bed(.0) if 0 else bed(-.30);hatbox(-.18,-.02,.700,.24,.22,(.05,.34,.36),lid=0);random.seed(2);[pillow((-.18+math.cos(a)*.15,-.02+math.sin(a)*.15,.80),(20*math.sin(a),-20*math.cos(a),math.degrees(a)),.15,.13,.07,WH) for a in[i*1.04 for i in range(6)]]
    import guests as G;g=empty((-.18,-.02,.90),(8,0,-16),1.02);G.felt(g,(.055,.055,.065),(.42,.05,.05),dent=0);l=empty((-.36,.52,.78),(66,0,16));P._box((.47,.47,.055),(0,0,0),cloth((.036,.245,.26)),bev=.014,par=l);P._box((.062,.476,.060),(0,0,0),cloth((.86,.60,.16)),bev=.001,par=l)
    lampe(.52,1.24,.88);lum();light((.3,-.9,1.7),(-.2,0,.8),.25,13,(1,.90,.72));cam((.34,-.98,1.62),(-.16,.20,.84),34);out('n43',low=60)
def n41():
    """your own trunk, seen from right above"""
    troom(3,2.6,2.5,.92,'carpC.png');e=opencase((0,.0,.03),(0,0,-6),.90,.52,.30,(.42,.25,.12),(.30,.42,.66),112);C=((.55,.06,.06),(.06,.14,.36),(.84,.58,.14),(.10,.32,.24))
    for i in range(3):
        for k in range(3):fold(.25,.36,.070,C[(i+k*2)%4] if not(i==1 and k==2) else C[0],(-.27+i*.27,.0,.10+k*.070),random.uniform(-2,2),e,3,stripe=C[(i+k*2+1)%4])
    boot((.66,-.10,.005),(0,0,160),.9,(.22,.10,.05));boot((.60,.16,.005),(0,0,186),.9,(.22,.10,.05));suitcase((-.72,.30,.005),(.42,.17,.26),RED_,20)
    light((-.7,-.8,2.1),(0,0,.3),.3,30,(1,.86,.64));light((.9,.2,1.6),(0,0,.2),.4,10,(.60,.72,1));cam((.10,-1.02,1.86),(.0,.10,.20),34);out('n41',low=60)
def n51():
    """the yellow case on the chair by the window, a map half open over the arm"""
    cab();lugg([('big','q',.10,.24,0,6),('teal','q2',.07,.24,.24,2)]);e=opencase((.08,.42,.485),(0,0,6),.76,.50,.20,(.56,.38,.10),(.62,.16,.14),100)
    for i in range(5):
        g=empty((-.25+i*.078,-.01,.066),(90,0,random.uniform(-3,3)));g.parent=e;lathe([(.012,-.155),(.034,-.155),(.036,-.15),(.036,.15),(.034,.155),(.012,.155)],pbr((.93,.88,.72),rough=.9),par=g,n=28);[lathe([(.0368,q),(.0380,q+.002),(.0380,q+.010),(.0368,q+.012)],cloth((.10,.24,.55)),par=g,n=28) for q in(-.09,.08)]
    fold(.20,.30,.08,(.93,.90,.82),(.20,.0,.05),-5,e,3,stripe=(.20,.34,.66));bed(-.98);lampe(.50,1.24,.88)
    lum();light((.5,-.9,1.6),(.1,.3,.7),.25,14,(1,.90,.72));cam((.30,-.94,1.56),(.04,.46,.74),35);out('n51',low=60)
def n63():
    """the boots in front of our nose, the bunk behind"""
    cab();bed(-.42);boot((.20,-.42,.008),(0,0,-150),1.25,(.36,.16,.07));boot((.50,-.36,.008),(0,0,-128),1.25,(.36,.16,.07));[sheetm(lambda u,v,k=k:(-.42+(u-.5)*(.62-.06*k),.10-k*.10+(v-.5)*.62,.74+k*.050+.055*math.sin(math.pi*u)**.6*math.sin(math.pi*v)**.6+.010*nz(u*5,v*5,k)),50,50,cloth(c_),th=.02) for k,c_ in((0,OC),(1,(.52,.09,.08)))]
    lampe(.50,1.24,.88);tomes(-.10,.12,1.20,.8815,5,.20);lum();light((.6,-1.5,1.2),(.3,-.4,.3),.3,14,(1,.88,.68));cam((.62,-1.50,1.42),(.02,.16,.50),32);out('n63',low=60)
def n83():
    """the lounge: a sofa end, a low table with cold tea, an armchair still warm"""
    troom(3.2,3.0,2.5,.92,'carpC.png');k=wood('dark');floorb(3.2,3.0);carpet_('carpC.png',2.3,2.3);window(-.55,1.49,1.58,.92,.86,frame=k,strength=1,cols=2);window(.75,1.49,1.58,.92,.86,frame=k,strength=1,cols=2,img='night2')
    teal(load('ArmChair_01',(-.60,.66,0),(0,0,34),1.05),(.10,.36,.34));teal(load('ArmChair_01',(.86,.78,0),(0,0,-34),1.05),(.42,.08,.08));P._cyl(.40,.030,(.10,.10,.50),wood('oak'),v=72,bev=.008);ring(.400,.014,(.10,.10,.50),k);lathe([(0,0),(.20,0),(.21,.014),(.10,.05),(.045,.10),(.035,.20),(.055,.30),(.040,.40),(.07,.485),(0,.485)],k,(.10,.10,0));z=.517
    pot(.20,.20,z,150,1.5);cup(.00,.02,z,20,1.55);news((-.62,.56,.56),20,None,'L’EXPRESS') if 0 else None;note(.34,.24,(-.06,.26,z),(0,0,-14),lines=9,col=(.90,.88,.82));lampe(.10,1.30,.80);box((.44,.30,.04),(.10,1.30,.78),wood('oak'));box((.36,.24,.74),(.10,1.32,.39),k)
    ceil_lamp(0,.6,2.5,1.1);light((-.6,-1.0,2.1),(0,.4,.5),.35,34,(1,.86,.64));light((.9,-.8,1.4),(0,.4,.5),.4,12,(.58,.70,1));light((0,.6,2.3),(0,1.2,1),.4,18,(1,.86,.64));cam((.24,-1.45,1.44),(.06,.62,.72),31);out('n83',low=60)
def n85():
    """between the crates: ropes, stencils, a lantern hanging from its hook"""
    troom(3,2.8,2.5,0,'carpC.png');floorb(3,2.8);vanwall(1.35,-1.35,18);w=wood('oak');k=wood('dark')
    def cr(x,y,z,s_,r,mk_=None):
        e=empty((x,y,z),(0,0,r))
        for q in(-1,1):[box((s_,.025,s_/4-.01),(0,q*s_/2,(j+.5)*s_/4),w,bev=.005,par=e) for j in range(4)];[box((.025,s_,s_/4-.01),(q*s_/2,0,(j+.5)*s_/4),w,bev=.005,par=e) for j in range(4)]
        [box((s_+.03,(s_+.03)/4-.004,.03),(0,-s_/2+(j+.5)*s_/4,s_),w,bev=.005,par=e) for j in range(4)];[box((.06,.03,s_),(q*(s_/2-.03),-s_/2-.02,s_/2),k,bev=.005,par=e) for q in(-1,1)];[box((s_,.03,.06),(0,-s_/2-.02,q),k,bev=.005,par=e) for q in(.03,s_-.03)];rivets([(q*(s_/2-.03),-s_/2-.036,z_) for q in(-1,1) for z_ in(.03,s_-.03)],IR(),par=e,r=.007)
        if mk_:text(mk_,s_*.22,(0,-s_/2-.0135,s_*.44),INK_(),(90,0,0),.0006,par=e)
    cr(-.52,.62,0,.72,6,'12');cr(.36,.86,0,.62,-8,'7');cr(-.44,.70,.735,.50,-9,'31');cr(.50,.92,.635,.40,14);cr(.74,.10,0,.46,20,'4')
    lan(.10,.36,.015,2.6,195,18);rope_([(.12+.17*math.cos(i*.5)*(1-.012*i),-.12+.13*math.sin(i*.5)*(1-.012*i),.03+.004*i) for i in range(38)],.016);hero(cap_((-.46,.62,1.245),(0,0,-20),1.35))
    light((-.7,-1.0,2.1),(0,.7,.5),.35,28,(1,.86,.64));light((.9,-.6,1.5),(0,.8,.5),.4,12,(.58,.70,1));light((0,-.2,2.3),(0,1.3,1.3),.4,34,(1,.88,.7));cam((.16,-1.50,1.44),(.0,.62,.74),32);out('n85',low=60)
def candles():
    def f(e):
        for j in range(2):
            for i in range(13):cand((-.35+i*.054+(j%2)*.02,-.17,.045+j*.042),(-90,0,random.uniform(-2,2)),e)
        [P._box((.70,.030,.090),(0,y,.066),cloth((.16,.30,.62)),bev=.003,par=e) for y in(-.02,)]
    return f
def van(y=1.05):troom(3,2.6,2.5,0,'carpC.png');floorb(3,2.6);vanwall(y,-1.35,18)
def lvan(a=(0,.35,.7),p=27):light((-.7,-.8,1.9),a,.25,p,(1,.86,.64));light((.9,-.5,1.5),a,.4,12,(.58,.70,1));light((0,-.3,2.1),(0,.9,1.3),.4,16,(1,.88,.7))
def wools(e):
    """twenty-six balls of wool: eleven below, fifteen on top, each wound with its own thread"""
    C=((.62,.08,.06),(.84,.62,.14),(.10,.36,.24),(.86,.80,.66),(.06,.16,.42));L=[(-.29+i*.145,-.13+j*.13,.150,.074) for j in range(3) for i in range(5)]+[(-.28+i*.112,-.10+k*.2,.080,.050) for k in(0,1) for i in range(5)]+[(0,0,.08,.05)]
    for n,(x,y,z,r) in enumerate(L):
        c=C[(n*2+n//5)%5];m=cloth(c);q=empty((x,y,z),(random.uniform(-40,40),random.uniform(-40,40),random.uniform(0,180)));q.parent=e
        ball(r*.965,(0,0,0),m,par=q)
        if n<15:
            for a,b in((0,0),(62,20),(-58,70)):
                w=empty((0,0,0),(a,b,0));w.parent=q
                for h in(-.62,-.31,0,.31,.62):ring(r*math.cos(math.asin(h)),r*.045,(0,0,r*h),m,par=w)
def n71():
    """on the floor of the van, lantern beside it"""
    van();e=opencase((.04,.18,.03),(0,0,14),.84,.50,.16,HAV,(.62,.16,.14),104);random.seed(4);wools(e);lan(.66,.02,.015,2.2,195,12);suitcase((-.72,.62,.015),(.50,.20,.40),HAV,24);suitcase((-.30,.80,.015),(.54,.20,.42),HAV,-6,1,1)
    lvan((0,.2,.3),30);cam((-.14,-.95,1.42),(.10,.22,.24),37);out('n71',low=60)
def n73():
    """jam on top of two crates, seen from the side"""
    van();w=wood('oak');k=wood('dark')
    for z in(0,):
        s_=.80;[box((s_,.60,.105),(0,.40,z+.06+j*.115),w,bev=.006) for j in range(5)];[box((.07,.64,.60),(q*.36,.40,z+.31),k,bev=.006) for q in(-1,1)]
    e=opencase((0,.40,.625),(0,0,-26),.84,.50,.16,HAV,(.86,.76,.52),104);random.seed(4)
    for i in range(5):
        for j in range(3):
            x,y=-.30+i*.150,-.15+j*.145;c=((.60,.04,.06),(.86,.40,.04),(.34,.05,.24))[(i+j)%3];lathe([(0,.0),(.050,0),(.056,.010),(.056,.105),(.046,.118),(.046,.128),(0,.128)],enamel(c),(x,y,.03),par=e,n=32);lathe([(.066,.118),(.054,.132),(.049,.148),(.0,.150)],cloth((.92,.86,.72) if (i+j)%2 else (.62,.72,.90)),(x,y,.03),par=e,n=48,wave=lambda t,j:.05*math.sin(t*6.2832*12) if j==0 else 0);ring(.050,.003,(x,y,.158),cloth((.52,.09,.08)),par=e)
    suitcase((.95,.55,.015),(.52,.20,.40),HAV,-30);lvan((0,.4,.8));cam((.30,-.92,1.44),(.0,.42,.72),35);out('n73',low=60)
def n75():
    """a history in eighteen volumes, from right above"""
    van();e=opencase((0,.0,.03),(0,0,-8),.84,.50,.16,HAV,(.20,.32,.22),112)
    for j in range(2):
        x=-.36
        for i in range(9):
            t_=.076;c=((.36,.05,.05),(.04,.12,.30),(.05,.22,.14))[0 if j else 1];g=empty((x+t_/2,-.115+j*.235,.03));g.parent=e;P._box((t_-.006,.20,.13),(0,0,.065),leather(c),bev=.010,par=g);[P._box((t_-.004,.205,.004),(0,0,.129+q*0),brass(.3),bev=0,par=g).__setattr__('location',(0,u,.1312)) for u in(-.07,.07) for q in(0,)] if 0 else [P._box((t_-.005,.006,.004),(0,u,.1312),brass(.3),bev=0,par=g) for u in(-.075,-.055,.055,.075)];text(str(i+1+j*9),.040,(0,-.012,.1315),brass(.3),(0,0,0),.0004,par=g);x+=t_+.004
    note(.19,.27,(.66,-.02,.018),(0,0,-16),lines=9);rope_([(-.70+.15*math.cos(i*.5)*(1-.010*i),-.10+.13*math.sin(i*.5)*(1-.010*i),.034+.004*i) for i in range(40)],.015)
    lvan((0,0,.3),30);cam((.06,-.62,1.50),(.02,.05,.10),35);out('n75',low=60)
def n76():
    """dinner for eight, on the luggage trolley by the open door of the van"""
    van(1.25);window(.62,1.22,1.55,.70,.92,frame=wood('dark'),strength=1,cols=2,img='night2');t=empty((0,.34,0),(0,0,10));[box((1.16,.125,.045),(0,-.26+i*.13,.52),wood('oak'),bev=.008,par=t) for i in range(5)];g=IR();[P._box((.05,.05,.50),(q*.52,u*.26,.25),wood('dark'),bev=.005,par=t) for q in(-1,1) for u in(-1,1)];box((1.10,.03,.07),(0,-.28,.46),wood('dark'),bev=.006,par=t)
    e=opencase((0,0,.545),(0,0,-4),.84,.50,.16,HAV,(.62,.70,.84),104);e.parent=t;[plate_((-.20,-.02,.04+i*.017),(0,0,i*9),.165,e) for i in range(8)];[plate_((.17,.05,.04+i*.016),(0,0,i*9),.120,e) for i in range(9)];[cutlery((.30+i*.045,-.04,.12),(0,0,8),('fork','knife')[i],e,1.4) for i in range(2)]
    lan(-.95,.95,.015,2.3,195,10);lvan((0,.35,.7));cam((-.36,-.92,1.50),(.04,.38,.76),34);out('n76',low=60)
def n72():
    """scarves, spilling over the edge of the shelf"""
    van(.95);tablet(1.9,.62,.46,.86);tablet(1.9,.62,.46,1.86);[box((.07,.07,2.3),(q*.86,.18,1.1),wood('dark'),bev=.008) for q in(-1,1)];suitcase((-.04,.50,.02),(.62,.24,.48),HAV,6);e=opencase((0,.40,.884),(0,0,6),.84,.50,.16,HAV,(.16,.30,.40),98);random.seed(2);C=(RD,NB,OC,WH,TL)
    for i in range(3):
        for k in range(3):fold(.225,.33,.052,C[(i*2+k)%5],(-.245+i*.245,.0,.045+k*.052),random.uniform(-2,2),e,2,stripe=C[(i*2+k+3)%5],fringe=1,kn=1)
    for j in range(10):sheetm(lambda u,v,j=j:(.02+j*.024+(u)*.0238,.12-.012*math.sin(v*2),1.02-v*.62),2,20,cloth((RD if j%4<2 else WH)),th=.012)
    [tube([(.02+j*.0125,.108,.40),(.018+j*.0126,.106,.34)],.0035,cloth(WH)) for j in range(20)]
    lvan((0,.35,1.0),30);cam((-.10,-.92,1.56),(.02,.42,.98),34);out('n72',low=60)
def trunkin(n,coat):
    """the bag: your trunk of outfits. The cap and the waiter's jacket from the start, the controller's coat once it is won"""
    troom(3,2.8,2.5,.92,'carpC.png');e=opencase((0,.36,.0),(0,0,0),1.16,.72,.24,HAV,NVY,106)
    c=empty((.27,.38,.060),(8,0,-5),1.02);coat_(c,(.86,.84,.78),(.07,.13,.32));tag('9',(.29,.14,.24));hero(cap_((-.29,.22 if coat else .30,.13),(-24,0,14),1.50));tag('7',(-.29,.04 if coat else .12,.24))
    if coat:d=empty((-.02,.52,.20),(14,0,4),1.0);coat_(d,(.020,.035,.150),(.86,.56,.10));tag('11',(-.03,.42,.36))
    light((-.7,-1.0,2.0),(0,.3,.2),.3,35,(1,.86,.64));light((.9,-.6,1.5),(0,.3,.2),.4,13,(.58,.70,1));light((0,-.2,2.3),(0,1.2,1),.5,16,(1,.88,.7));cam((0,-1.02,1.62),(0,.36,.22),38);out(n,low=230)
def nbag0():trunkin('nbag0',0)
def nbag1():trunkin('nbag1',1)
def carpet_(img,w,d,x=0,y=0):
    import train;train.carpet(img,w,d,x,y,.024)
rail2.n36=n36;P.adopt(globals())
hatbox=rail.hatbox=HB
if __name__=='__main__':globals()[ARGS[0]]()
