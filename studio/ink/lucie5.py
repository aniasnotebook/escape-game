"""The manor, fifth hand: what the players of round 13 found wrong in the pictures."""
import lucie4,backs as BK
from lucie4 import *
from lucie3 import hearth
import guests as G,props as P,bpy
from manor import umbrellas
def sash(x,y,z,w,h,lit=1):
    """a window that slides up: one bar across the middle, never a cross"""
    f=BK.paint((.80,.74,.60));BK.box((w+.07,.06,h+.07),(x,y,z),f,bev=.008);BK.box((w,.02,h),(x,y-.030,z),pbr((1,.62,.16) if lit else (.06,.10,.20),rough=.4,emit=.75 if lit else 0,ecol=(1,.50,.09)),bev=0);BK.box((w,.03,.026),(x,y-.036,z+.02),f,bev=0);BK.box((w+.14,.09,.05),(x,y-.03,z-h/2-.05),BK.snow(),bev=.018)
    if lit:BK.glow(x,y-.28,z,4.5)
def house(at,s):
    """the very house of the card backs, set down somewhere else"""
    was=set(bpy.data.objects);y=0;box=BK.box;cyl=BK.cyl;pane=sash;br=BK.rows((.46,.15,.10),(.33,.10,.085),(.62,.52,.44));st=BK.paint((.62,.60,.62))
    box((3.0,1.3,1.7),(0,y,.95),br,bev=.01);BK.roof(3.0,1.3,.85,(0,y,1.80),BK.snow());box((3.16,1.46,.07),(0,y,1.80),st,bev=.01);box((1.0,1.6,2.05),(0,y-.12,1.12),br,bev=.01)
    def gable(b):
        v=[b.verts.new(p) for p in((-.62,-1,0),(.62,-1,0),(0,-1,.72),(-.62,.8,0),(.62,.8,0),(0,.8,.72))]
        for q in((0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2),(1,0,3,4)):b.faces.new([v[i] for i in q])
    BK.mk(gable,BK.snow(),(0,y,2.15),(0,0,0),None,False);BK.mk(gable,br,(0,y-.06,2.12),(0,0,0),None,False).scale=(.86,.97,.86)
    for x in(-1.05,1.05):box((.26,.26,.75),(x,y+.1,2.55),br,bev=.01);box((.34,.34,.07),(x,y+.1,2.93),st,bev=.01);box((.30,.30,.05),(x,y+.1,2.99),BK.snow(),bev=.02)
    for x in(-1.20,-.78,.78,1.20):[pane(x,y-.66,z,.24,.40,l) for z,l in((1.36,x!=1.20),(.62,x!=-.78))]
    [pane(x,y-.93,1.52,.24,.40,1) for x in(-.22,.22)];box((.46,.08,.80),(0,y-.94,.56),BK.paint((.50,.04,.05)),bev=.02);cyl(.012,.10,(.15,y-1.0,.56),brass());box((.62,.10,.95),(0,y-.92,.60),st,bev=.02);[box((.9,.22,.09),(0,y-1.05-.2*i,.16-.08*i),st,bev=.01) for i in range(3)]
    for x in(-.55,.55):cyl(.018,.8,(x,-1.95,.45),BK.paint((.05,.05,.07)));box((.11,.11,.15),(x,-1.95,.92),pbr((1,.8,.4),emit=1.4,ecol=(1,.7,.3)),bev=.01);box((.15,.15,.03),(x,-1.95,1.01),BK.paint((.05,.05,.07)),bev=.005)
    for x,yy,f in((-2.25,.2,1.2),(2.3,.3,1.3)):BK.fir(x,yy,f)
    e=empty(at);new=[o for o in bpy.data.objects if o not in was and o!=e]
    for o in new:
        if o.parent is None:o.parent=e
    e.scale=(s,s,s);return e
def v1():
    """the manor at the end of its drive, seen through the open gates: the house of the card backs"""
    reset(800,1000,64,hs=.10);s=SNOW();sheetm(lambda u,v:(lambda x,y:(x,y,.0+.05*nz(x*1.2,y*1.2)+min(.5,max(0,abs(x)-1.3)*.16)))((u-.5)*50,-6+v*46),180,180,s,th=0);k=IR();b=brass(.25);B=P._box;rk=P._aged('plastered_wall_02',.6,(.70,.66,.58),.2,.3,.6,.9)
    house((0,17,.05),3.1)
    for q in(-1,1):
        gate(q*1.75);g=empty((q*1.50,0,0),(0,0,q*-62))
        for i in range(9):P._cyl(.017,2.0+.25*math.sin(i/8*math.pi/2),(-q*(.10+i*.145),0,1.12+.125*math.sin(i/8*math.pi/2)),k,par=g);lathe([(0,0),(.030,.01),(.020,.04),(0,.13)],b,(-q*(.10+i*.145),0,2.10+.25*math.sin(i/8*math.pi/2)),par=g,n=12)
        for z in(.22,1.05,1.85):B((1.34,.03,.05),(-q*.68,0,z),k,bev=.006,par=g)
        load('Lantern_01',(q*1.75,-.05,2.70),(0,0,20),1.6,mat=pbr((.62,.34,.07),.55,.38));flame((q*1.75,-.05,2.87),1.5,20);[B((.50,.36,.30),(q*(2.28+i*.52),.02,.15+j*.31),rk,bev=.03) for i in range(7) for j in range(5)];sheetm(lambda u,v:(q*(2.0+u*3.8),-.22+v*.5,1.60+.06*math.sin(u*30)*.4+.05*math.sin(math.pi*v)),40,4,s,th=.06)
    for q in(-1,1):tube([(q*.36-.0,-6,.03),(q*.36,2,.045),(q*.38,8,.05),(q*.38,13,.05)],.055,pbr((.40,.52,.78),rough=1))
    light((-9,4,16),(0,16,3),4,6500,(.60,.74,1));light((3,-5,5),(0,0,1.2),1,170,(.80,.86,1));light((0,8,3.0),(0,15,2.6),1.5,150,(1,.86,.62));cam((.0,-5.2,1.75),(0,10,3.55),35);back_('night.png',80,zoom=1.05,dy=.05);out('v1',low=60)
def menu_sheet():
    """thick cream paper that has just landed: one corner and one side still in the air, a drawn double border"""
    e=E3(-.06,-.42,.016,-4);w,h=.80,.70;lift=lambda u,v:.44*max(0,u+v-1.45)**1.6+.9*max(0,.30-u-v)**1.6
    sheetm(lambda u,v:((u-.5)*w,(v-.5)*h,lift(u,v)),60,50,pbr((.74,.62,.40),rough=1),par=e,th=.004);i=pbr((.10,.20,.48),rough=.9)
    for q,l_ in((.034,.0036),):
        for A,B in(((q,q),(1-q,q)),((1-q,q),(1-q,1-q)),((1-q,1-q),(q,1-q)),((q,1-q),(q,q))):tube([((A[0]+(B[0]-A[0])*k/14-.5)*w,(A[1]+(B[1]-A[1])*k/14-.5)*h,lift(A[0]+(B[0]-A[0])*k/14,A[1]+(B[1]-A[1])*k/14)+.004) for k in range(15)],l_*.6,i,e)
def v4():
    """the menu where it fell: on the carpet, by a chair leg and the hem of the cloth"""
    room_(3.6,3.0,(.10,-.25,2.9,1.9));box((1.6,.8,.04),(-.75,1.10,.72),wood('oak'));tablecloth(-.75,1.10,.745,1.7,.95,.34);chair(.66,.86,-34)
    menu_sheet();cutlery((-.60,-.02,.016),(0,0,-30),'fork',None,1.7);shards(.60,-.10,.012,1.0,5);warm(30,-.7,-1.4,2.2,(0,.1,.2));light((-.5,-.9,1.3),(0,-.2,0),.2,2.5,(1,.95,.88));cam((.04,-1.62,1.50),(.04,.02,.20),36);out('v4',low=90)
def v5():
    """the empty case on the sideboard, where it was found"""
    room_(3.4,2.4);z=.906;box((1.9,.54,.05),(0,.92,.88),wood('oak'),bev=.010);box((1.8,.44,.80),(0,.95,.45),wood('oak'),bev=.006)
    for i in range(3):panel(.52,.36,(-.58+i*.58,.73,.33),m=wood('oak'),t=wood('dark'));box((.52,.016,.17),(-.58+i*.58,.725,.68),wood('oak'),bev=.006);lathe([(0,0),(.018,.004),(.012,.02),(.022,.03),(0,.045)],brass(.25),(-.58+i*.58,.715,.68),(90,0,0))
    lampe(.50,1.0,z,12);[plate_((-.52,.98,z+k*.013),(0,0,k*7),.125) for k in range(6)]
    jcase(.0,.86,z,-10,1.75);L4((0,.8,1.0),32,-.7,-.5,2.1);cam((.10,-.56,1.56),(.0,.86,1.00),38);out('v5')
def v24():
    """the menu held upside down, on the doctor's side of the big table: his glass, his napkin, no case"""
    plinth();box((1.9,1.0,.04),(0,.45,.70),wood('oak'));tablecloth(0,.45,.725,2.0,1.10,.22);e=flatcard(-.12,.20,.735,172,.26,.35);b=brass(.25);[lucie.hand(e,0,.125-i*.030,(.10,.15,.12,.17,.13,.16,.11,.15,.12)[i],.0072,pbr((.03,.06,.20),rough=1),i+3,.0010) for i in range(9)]
    m=empty((.20,.10,.756),(0,0,34),1.5);ring(.055,.006,(0,0,0),b,par=m);P._cyl(.053,.004,(0,0,0),pbr((.80,.92,1),rough=.1,coat=.6),par=m);tube([(0,-.058,0),(0,-.085,0)],.006,b,m);lathe([(0,0),(.010,.002),(.012,.05),(.008,.09),(0,.092)],wood('dark'),(0,-.080,0),(90,0,0),m)
    setting(.24,.62,0,nap=0);tag('5',(.24,.54,.76));fold(.18,.13,.010,(.95,.90,.76),(-.38,.52,.735),16,None,2);tag('19',(-.38,.49,.75));warm(26);cm((.06,-.66,1.46),(-.02,.36,.80),40);out('v24',low=90)
def v40():
    """the Major's cap on the post at the foot of the stairs, his medal and his cup on a step"""
    stairs();lathe([(.05,0),(.055,.02),(.030,.035),(.062,.075),(.058,.12),(.0,.15)],wood('oak'),(.255,.12,1.15),n=40);k=E3(.255,.11,1.215,-24,.70);k.rotation_euler=(D(-5),D(3),D(-24));G.kepi(k);m=E3(-.30,.35,.222,16,1.7);G.medal(m,MED);P._cyl(.115,.012,(-.66,.33,.218),enamel((.90,.86,.74)),bev=.004);G.mug(E3(-.66,.33,.224,150,1.05));fold(.50,.24,.09,(.16,.20,.34),(-.40,.87,.565),4,None,3,(.80,.52,.14))
    L4((0,.3,.8),40,-.8,-1.3,2.2);cam((-.02,-1.50,1.52),(-.08,.35,.80),33);out('v40')
import lib
def fire(x,y,z,s=1):
    """a fire drawn with a brush: tongues that bend like an S and split at the tip, red behind, orange, then yellow in front"""
    import bmesh
    e=E3(x,y,z,0,s)
    def lick(X,w,h,lean,sway,Y,c):
        L_,R_=[],[]
        for k in range(25):
            t=k/24;cx=X+lean*t**1.6+sway*math.sin(t*5.2)*(.25+t);hw=w*.5*(1-t)**.72*(.62+.62*math.sin(math.pi*min(1,t*1.55+.12)));L_.append((cx-hw,h*t));R_.append((cx+hw,h*t))
        me=bpy.data.meshes.new('fl');bm=bmesh.new();V_=[bm.verts.new((p[0],Y,p[1])) for p in L_]+[bm.verts.new((p[0],Y,p[1])) for p in reversed(R_[:-1])];bm.faces.new(V_);bm.to_mesh(me);bm.free();o=bpy.data.objects.new('fl',me);lib.sc.collection.objects.link(o);o.parent=e;o.data.materials.append(pbr(c,rough=1,emit=.10,ecol=c))
    r_,o_,y_=(.52,.035,.004),(.86,.17,.008),(1,.52,.05)
    for a in((-.24,.11,.20,-.07,.020,.04,r_),(-.13,.17,.36,.04,-.030,.05,r_),(.03,.20,.50,-.05,.034,.06,r_),(.16,.16,.38,.05,-.026,.05,r_),(.26,.10,.22,.07,.018,.04,r_),(-.17,.12,.21,-.03,.022,.0,o_),(-.05,.15,.33,.04,-.026,.01,o_),(.09,.14,.30,-.02,.026,.0,o_),(.20,.11,.19,.04,-.018,.01,o_),(-.10,.08,.13,.02,-.012,-.04,y_),(.02,.10,.20,-.02,.016,-.04,y_),(.13,.08,.12,.02,.010,-.04,y_)):lick(*a)
def v65():
    """the case shut, on the mantelpiece, above the fire"""
    room_(3.6,2.4);hearth(0,1.04,0,0);fire(.0,.86,.27);b=brass(.25);jcase(-.06,.98,1.31,8,1.45,0,0);standf(-.50,1.02,1.31);q=.46
    lathe([(0,0),(.075,0),(.078,.012),(.022,.03),(.020,.10),(.030,.115),(0,.12)],b,(q,1.02,1.31));P._cyl(.070,.045,(q,1.02,1.475),b,(90,0,0),bev=.006);P._cyl(.058,.050,(q,1.02,1.475),pbr((.95,.92,.84),rough=.6),(90,0,0),bev=.002);[P._box((.007,.004,l),(q+dx,.992,1.475+dz),INK_(),(0,a,0),bev=0) for l,a,dx,dz in((.036,-50,-.013,.010),(.044,20,.007,.019))]
    warm(34,-.7,-1.0,2.3,(0,1,1.2));light((.1,-.2,2.0),(0,1,1.3),.2,8,(1,.95,.88));light((0,.55,.55),(0,1,.4),.2,5,(1,.55,.22));cam((.16,-1.02,1.72),(.0,1.0,1.18),36);out('v65')
def v70():
    """the hall before dawn: Lucie's coat, her suitcase, and two lanterns coming up the drive"""
    hall();b=brass(.25);hooks(-1.32,1.67,1.70,2,.22);coat(-1.32,1.64,1.68);suitcase((-.84,.10,.0),(.46,.17,.33),HAV,14,1,1);load('ClassicConsole_01',(1.32,1.30,0),(0,0,0),.72);lampe(1.32,1.36,.70,12);umbrellas(-1.34,1.34)
    gl=pbr((1,.60,.10),rough=.9,emit=.45,ecol=(1,.60,.10));ir=pbr((.02,.02,.04),rough=.6)
    for x,z,s in((.33,1.31,1),(.53,1.275,.85)):
        P._box((.050*s,.012,.070*s),(x,1.60,z),gl,bev=.002);[P._box((.066*s,.016,.012*s),(x,1.597,z+q*.040*s),ir,bev=.002) for q in(-1,1)];[P._box((.008*s,.016,.080*s),(x+q*.029*s,1.597,z),ir,bev=0) for q in(-1,1)];tube([(x-.024*s,1.597,z+.046*s),(x-.014*s,1.597,z+.078*s),(x+.014*s,1.597,z+.078*s),(x+.024*s,1.597,z+.046*s)],.0045*s,ir)
    lustre(0,.2,2.45,.75);light((0,.2,2.5),None,.1,40,(1,.82,.56),'POINT');warm(50,-.8,-1.4,2.3);cam((.14,-2.35,1.52),(-.04,.8,1.16),29);out('v70')
import lucie2 as L2,inspect
_t=inspect.getsource(L2.v81)
assert 'workbox(.42,.18,.015,-16,1.35);hooks(1.05,1.42,1.62,3,.16)' in _t
exec(_t.replace('workbox(.42,.18,.015,-16,1.35);hooks(1.05,1.42,1.62,3,.16)',"load('ClassicNightstand_01',(9,9,0),(0,0,0),1) if 0 else None;[box((.045,.045,.42),(.44+q*.17,.62+r*.13,.21),wood('dark'),bev=.006) for q in(-1,1) for r in(-1,1)];box((.44,.34,.04),(.44,.62,.44),wood('oak'),bev=.010);workbox(.44,.60,.462,-14,.86)"))
import inspect as _i
exec(_i.getsource(lucie2.v80).replace("hearth(.75,1.18,0)","hearth(.75,1.18,0,0);fire(.75,1.00,.27,.9)"),globals())
def v89():
    """the back stairs: plain narrow wood between two pale walls, a rail on the wall, a small window; the Major's medal dropped on a step"""
    reset(800,1000,64,hs=.08);w,d=wood('oak'),wood('dark');pl=P._aged('plastered_wall_02',1.4,(1.02,.97,.84),.02,.10,.4,.9,(.92,.84,.66));gr=pbr((.16,.26,.24),rough=.85);b=brass(.25);n=11
    [box((.10,9,7),(q*.67,.6,3),pl,bev=0) for q in(-1,1)];box((1.24,.10,7),(0,3.40,3),pl,bev=0);floorb(1.24,3.4,-.6)
    for i in range(n):
        y=.20+i*.25;z=.19+i*.19;box((1.24,.29,.040),(0,y,z),w,bev=.010);box((1.24,.026,.17),(0,y-.115,z-.100),w,bev=.003)
    box((1.24,.60,.04),(0,.20+n*.25+.16,.19*n+.19),w,bev=.006);box((1.24,.026,.17),(0,.20+n*.25-.115,.19*n+.09),w,bev=.003)
    a=math.degrees(math.atan2(.19,.25));L_=n*math.hypot(.25,.19)
    for q in(-1,1):e=empty((q*.605,.20+n*.125,.19+n*.095+.10),(a,0,0));P._box((.028,L_+.3,.22),(0,0,0),d,bev=.004,par=e)
    e=empty((.545,.20+n*.125,1.00+n*.095),(a,0,0));P._box((.050,L_+.2,.060),(0,0,0),d,bev=.018,par=e);[P._box((.07,.030,.030),(.04,q,-.03),b,bev=.004,par=e) for q in(-1.45,-.72,0,.72,1.45)]
    window(0,3.32,3.10,.52,.66,frame=d,strength=1.3,cols=2);lampe_=None
    m=E3(-.10,.42,.405,16,1.75);G.medal(m,MED);warm(48,-.2,-1.5,2.6,(0,1,1.2));light((0,2.4,3.6),(0,2.2,1.5),.4,22,(1,.90,.74));light((0,2.2,3.7),(0,3.4,2.9),.5,16,(1,.93,.80));cam((.0,-1.95,1.80),(-.0,1.0,1.18),30);out('v89')
if __name__=='__main__':globals()[ARGS[0]]()
