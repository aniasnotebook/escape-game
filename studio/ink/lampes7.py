"""London, the last lamp: the piece passed through the gap, the teacher's table, and the three houses where nothing is wrong"""
from lampes6 import *
import lampes6
from lampes6 import _soft
def _books(x,y,z,n,cols,seed=1,w=.17,d=.22):
    R=random.Random(seed)
    for i in range(n):
        e=E3(x+R.uniform(-.008,.008),y+R.uniform(-.008,.008),z+i*.0125,R.uniform(-7,7));c=pbr(cols[i%len(cols)],rough=.8)
        BX((w-.006,d-.006,.008),(.002,0,.006),pbr((.94,.88,.72),rough=.95),bev=0,par=e);[BX((w,d,.0022),(0,0,h),c,bev=.0008,par=e) for h in(.0012,.0112)];BX((.003,d,.012),(-w/2,0,.006),c,bev=.001,par=e)
    BX((.075,.045,.0008),(x+.01,y+.04,z+n*.0125+.0002),pbr((.95,.90,.74),rough=.9),(0,0,3),bev=0)
def _specs(x,y,z,r=0,s=1):
    e=E3(x,y,z,r,s);b=steel(.25);[(ring(.024,.0022,(q*.031,0,.026),b,(78,0,0),par=e),tube([(q*.055,.002,.030),(q*.060,.030,.028),(q*.052,.085,.012),(q*.040,.105,.004)],.0017,b,e)) for q in(-1,1)];tube([(-.0075,0,.030),(0,-.002,.036),(.0075,0,.030)],.0019,b,e)
def k16():
    """at the foot of the last door: a cloth, a valve just filed, and the light under the door"""
    reset(800,1000,64,hs=.07);flags();brickw(3.4,2.6,.62,1.3);irondoor(.05,.56,0,.96,2.05);BX((.90,.02,.012),(.05,.500,.012),GLOW(),bev=0)
    v=vat((.62,.34,.08),.60,.56,-.02,.02,16);v.location.z+=.002
    valve(-.05,.04,.125,1.9,(66,0,-44));f=E3(.27,-.30,.016,58,1.25);BX((.020,.20,.006),(0,.02,.006),steel(.3),bev=.001,par=f);[BX((.019,.0012,.0004),(0,-.07+i*.0085,.0094),INK_(),(0,0,24),bev=0,par=f) for i in range(22)];lathe([(0,0),(.009,0),(.014,.02),(.013,.07),(.008,.085),(0,.09)],wood('oak'),(0,-.082,.012),(90,0,0),f,n=32)
    R=random.Random(4);[BX((.010,.0016,.0016),(R.uniform(-.18,.20),R.uniform(-.30,-.14),.006),brass(.22),(0,0,R.uniform(0,180)),bev=0) for i in range(14)]
    light((.05,.40,.05),(.0,-.5,0),.4,3,(1,.74,.34));light((-.25,-1.0,.75),(0,.02,.12),.4,16,(1,.92,.76));L3(26,(0,.1,.1));_soft();cm((.04,-.92,1.02),(.0,.05,.10),40);out('k16')
def _lick(x,y,z,s,pts,c):
    """a flame drawn with a brush, seen through the glass"""
    import bmesh
    me=bpy.data.meshes.new('fl');bm=bmesh.new();L_=[];N=24
    for k in range(N+1):
        q=k/N;w,l=pts(q);L_.append((l-w,l+w,q))
    V=[bm.verts.new((x+a*s,y,z+q*s)) for a,b,q in L_]+[bm.verts.new((x+b*s,y,z+q*s)) for a,b,q in reversed(L_[:-1])];bm.faces.new(V);bm.to_mesh(me);bm.free();o=bpy.data.objects.new('fl',me);lib.sc.collection.objects.link(o);o.data.materials.append(pbr(c,rough=1,emit=.35,ecol=c))
def _flame(x,y,z,s,wild=0):
    W=lambda q,k:k*(max(0,math.sin(math.pi*min(1,q*.92+.10)))**.9)*(1-q)**.42
    if wild:
        _lick(x,y,z,s,lambda q:(W(q,.21),.10*math.sin(q*6)*q),(.90,.20,.01));_lick(x-.02,y-.006,z,s*.72,lambda q:(W(q,.19),-.10*math.sin(q*6)*q),(1,.50,.04));_lick(x+.004,y-.012,z,s*.40,lambda q:(W(q,.19),.04*q),(1,.85,.35))
    else:_lick(x,y,z,s,lambda q:(W(q,.30),.06*math.sin(q*5)*q),(1,.50,.04))
def _table(z=.74):
    reset(800,1000,64,hs=.07);wd,dk=wood('oak'),wood('dark');plane(3.4,3.0,(0,.98,1.5),pbr((.30,.44,.52),rough=.95),(90,0,0));wainscot(3.4,.98);LO.parquet(3.4,3.2,wd,L=.42,B=.084);tbl(.62,z,0,.20);v=vat((.52,.10,.06),.42,.42,0,.20,0);v.location.z+=z
    BX((.74,.030,.50),(-.34,.955,1.52),dk,bev=.008);BX((.66,.010,.42),(-.34,.936,1.52),pbr((.045,.060,.060),rough=.95),bev=0);ch=pbr((.92,.92,.86),rough=1);[text(s,.095,(-.34+dx,.929,zz),ch,(90,0,0),.0004,font='caveat') for s,dx,zz in(('A a   B b   C c',-.02,1.62),('D d   E e   F f',.0,1.49))];BX((.40,.05,.020),(-.34,.93,1.255),wd,bev=.004);BX((.05,.012,.012),(-.26,.92,1.271),ch,bev=.002)
    BX((.70,.17,.030),(.60,.90,1.36),wd,bev=.006);rooms.books(.30,.92,.90,1.376,4,.22)
def k63():
    """the teacher's table, late: the exercise books, her glasses, and a flame that climbs"""
    _table();croft(.06,.26,.742,1.32,63,5,-6,lit=1);_flame(.06,.26-.126,.742+.150,.36,1)
    _books(-.33,.16,.742,7,((.14,.30,.26),(.62,.40,.12),(.50,.10,.06)),2);e=E3(.36,.00,.744,-16);BX((.30,.21,.003),(0,0,.0015),pbr((.95,.90,.76),rough=.95),bev=0,par=e);BX((.002,.21,.0004),(0,0,.0033),INK_(),bev=0,par=e);[BX((.105,.0016,.0004),(q*.072,-.075+i*.020,.0033),pbr((.10,.16,.34),rough=1),bev=0,par=e) for q in(-1,1) for i in range(8)];_specs(-.08,-.14,.744,12,1.3);pencil_(.30,-.20,.744,18,.8)
    warm(30,-.9,-1.2,2.2);light((.06,.0,1.55),(0,.9,1.2),.1,16,(1,.72,.32));light((.9,-.9,2.0),(0,.4,.8),.5,18,(1,.88,.68));_soft();cm((.10,-1.12,1.60),(.0,.36,1.02),36);out('k63')
def k79():
    """the same table from her chair: the flame lies down; in a saucer, what is left of the old piece"""
    _table();croft(.14,.34,.742,1.32,63,5,16,lit=1);_flame(.14-.0,.34-.126,.742+.175,.115);z=pbr((.30,.31,.33),.5,.55);v=vat((.86,.80,.64),.34,.26,-.22,-.01,-12);v.location.z+=.742
    valve(-.25,.02,.768,1.05,(12,0,20),m=z,big=0,rings=0);e=E3(-.13,.03,.760,40);lathe([(0,-.032),(.017,-.030),(.017,-.018),(.026,-.016),(.026,-.006),(.017,-.004),(.017,.008),(.026,.010),(.026,.020),(.017,.022),(.015,.034),(0,.030)],z,(0,0,.018),(90,0,0),e,n=40);e=E3(-.17,-.075,.757,-30);lathe([(0,-.030),(.018,-.027),(.012,.030),(0,.033)],z,(0,0,.014),(90,0,0),e,n=36)
    R=random.Random(9);[P._box((.007,.006,.004),(-.20+R.uniform(-.10,.10),-.01+R.uniform(-.09,.08),.750),z,(0,0,R.uniform(0,90)),bev=.001) for i in range(16)]
    fold(.22,.20,.010,(.62,.34,.08),(.40,.02,.742),24,None,2);screwdr(-.02,-.17,.744,12,.95);_books(-.40,.40,.742,7,((.14,.30,.26),(.62,.40,.12),(.50,.10,.06)),2)
    warm(34,-.9,-1.2,2.2);light((.14,.12,1.25),(0,.9,1.2),.1,9,(1,.78,.42));light((.9,-.9,2.0),(0,.4,.8),.5,18,(1,.88,.68));_soft();cm((-.16,-.80,1.66),(.0,.24,.90),38);out('k79')
def k41():
    """the bakehouse at four in the morning: the oven, the peel, the loaves, and a lamp that has always behaved"""
    reset(800,1000,64,hs=.07);br=LO.brick();dk,wd,i=wood('dark'),wood('oak'),iron();LO.tiles(.004,3.6,3.4);plane(3.6,3.0,(0,.90,1.5),pbr((.80,.72,.54),rough=.95),(90,0,0));BX((1.70,.44,1.10),(-.30,.72,.55),br,bev=.006);BX((1.70,.44,1.10),(-.30,.72,1.65),br,bev=.006)
    ox,oz=-.34,1.02;BX((.76,.06,.44),(ox,.500,oz),pbr((.10,.05,.03),rough=1),bev=0);BX((.66,.05,.14),(ox,.480,oz-.13),pbr((1,.40,.05),rough=1,emit=.5,ecol=(1,.40,.05)),bev=0)
    [BX((.115,.09,.20),(ox+.46*math.cos(D(a)),.480,oz-.06+.40*math.sin(D(a))),pbr((.62,.24,.12),rough=.95),(0,90-a,0),bev=.008) for a in range(0,181,15)];BX((1.10,.16,.06),(ox,.44,oz-.26),pbr((.78,.70,.54),rough=.9),bev=.010)
    lo=pbr((.72,.36,.10),rough=.85);cu=pbr((.94,.76,.44),rough=.9)
    def loaf(x,y,z,r=0,s=1):
        e=E3(x,y,z,r,s);b=lathe([(0,-.19),(.022,-.186),(.044,-.160),(.062,-.10),(.070,-.03),(.070,.03),(.062,.10),(.044,.160),(.022,.186),(0,.19)],lo,(0,0,.056),(0,90,0),e,n=48);b.scale=(.80,1.12,1)
        for k in(-1.5,-.5,.5,1.5):h=.112-.012*abs(k)**1.4;tube([(k*.075-.030,-.055,h-.022),(k*.075-.010,-.022,h-.002),(k*.075+.012,.022,h-.002),(k*.075+.030,.050,h-.020)],.0085,cu,e)
    BX((1.9,.60,.05),(.10,-.14,.80),wd,bev=.010);[BX((.08,.08,.78),(.10+q*.82,-.14+r*.22,.39),dk,bev=.008) for q in(-1,1) for r in(-1,1)];[loaf(-.44+.05*j,.06-.17*j,.826,-6+j*5,1.0) for j in range(3)];loaf(.02,-.02,.826,24,.95)
    croft(.50,-.02,.826,1.15,41,5,-10,lit=1);0
    BX((.34,.30,.42),(-1.02,.10,.21),pbr((.80,.72,.54),rough=.95),(0,0,8),bev=.05)
    warm(50,-.9,-1.6,2.3);light((ox,.2,1.05),(0,-.6,.8),.2,14,(1,.55,.20));light((1.0,-.8,2.2),(.4,.6,1.2),.6,26,(1,.88,.68));_soft();cm((.12,-1.80,1.62),(.0,.20,1.04),36);out('k41')
def k33():
    """a shop window in the street: umbrellas, and one lamp polished for show"""
    reset(800,1000,64,hs=.10);gn=pbr((.30,.06,.09),rough=.55);cr=pbr((.92,.84,.62),rough=.8);b=brass(.25);brickw(4,4,.62,1.9);BX((2.2,.16,1.0),(0,.54,.40),gn,bev=.010);[panel(.58,.46,(q*.62,.445,.42),m=gn,t=gn) for q in(-1,0,1)];BX((2.3,.30,.06),(0,.48,.92),gn,bev=.012);BX((2.3,.20,.26),(0,.50,2.46),gn,bev=.012);text('33',.15,(0,.392,2.46),cr,(90,0,0),.002);[BX((.10,.18,1.50),(q*1.05,.50,1.64),gn,bev=.010) for q in(-1,1)]
    plane(2.0,1.4,(0,.60,1.64),pbr((.10,.24,.24),rough=.9),(90,0,0));BX((2.0,.24,.03),(0,.50,.955),wood('oak'),bev=0)
    lathe([(0,0),(.16,0),(.165,.02),(.13,.04),(.125,.14),(.14,.16),(0,.16)],cr,(.05,.50,.97),n=64);croft(.05,.50,1.13,1.55,33,5,-6);BX((.17,.006,.11),(.36,.40,1.03),cr,(-14,0,8),bev=.002);[BX((.10-.03*k,.003,.008),(.36,.394,1.05-k*.025),INK_(),(-14,0,8),bev=0) for k in range(3)]
    for x,c,t in((-.80,(.05,.12,.30),5),(-.50,(.55,.30,.05),-4),(.72,(.05,.25,.18),-6)):
        e=empty((x,.50,.97),(0,t,0),1.3);m=pbr(c,rough=.8);lathe([(.004,0),(.006,.05),(.030,.14),(.046,.46),(.040,.62),(.016,.66),(0,.66)],m,par=e,n=9);ring(.044,.006,(0,0,.44),b,par=e);tube([(0,0,.64),(0,0,.84),(.012,0,.885),(.040,0,.905),(.068,0,.885),(.076,0,.85)],.010,wood('dark'),e)
    for a in range(-9,10):
        for j in range(5):BX((.25,.17,.05),(a*.26+(j%2)*.13,.12-j*.18,-.03),pbr((.42+.05*((a*7+j*3)%4),.42+.04*((a+j)%3),.38),rough=.95),bev=.018)
    L3(56,(0,.4,1.4));light((.0,-.3,2.5),(.05,.5,1.3),.4,22,(1,.90,.66));_soft();cm((.14,-1.95,1.62),(.0,.5,1.34),34);out('k33')
def k58():
    """Orchard Street today: a dentist's door"""
    b=step((.05,.16,.34),58);BX((.34,.014,.17),(.76,.605,1.30),b,bev=.006);text('DENTIST',.062,(.76,.594,1.30),pbr((.05,.05,.06),rough=.6),(90,0,0),.0008);[screw((.76+q*.145,.596,1.30),(90,0,0),None,.010,30) for q in(-1,1)]
    tube([(.76,.60,1.02),(.76,.54,1.02)],.010,b);lathe([(0,0),(.030,0),(.034,.012),(.024,.030),(0,.034)],b,(.76,.545,1.02),(90,0,0),n=40)
    LO.glamp(-.80,.50,1.72,1.3,1,1);0
    e=E3(.42,.24,.20,-20,1.0);BX((.30,.22,.004),(0,0,.004),pbr((.93,.86,.66),rough=.95),bev=0,par=e);[BX((.24,.008,.0006),(0,-.07+i*.030,.0064),INK_(),bev=0,par=e) for i in range(5)]
    L3(50,(0,.5,1.2));light((-.80,.10,1.9),(0,.6,1.3),.12,9,(1,.78,.42));_soft();cm((.40,-2.05,1.56),(.24,.5,1.16),36);out('k58')
def _orderbook(x,y,z,r=0,s=1):
    """the lamp maker's order book, lying open: two fat halves of ruled pages in a green cloth cover, a ribbon in the fold"""
    e=E3(x,y,z,r,s);c=cloth((.045,.16,.13));p=pbr((.95,.90,.74),rough=.95);k=INK_();rd=cloth((.50,.06,.05))
    BX((.300,.215,.004),(0,0,.002),c,bev=.001,par=e)
    for q in(-1,1):
        sheetm(lambda u,v,q=q:(q*(.002+u*.140),(v-.5)*.200,.006+.015*math.sin(min(1,u*3.2)*math.pi/2)*(1-.40*u)),24,4,p,par=e,th=0)
        [BX((.0012,.200,.010-.002*j),(q*(.1425-.0006*j),0,.0085-.001*j),p,bev=0,par=e) for j in range(3)]
        for i in range(9):
            w=.100-.022*((i*5+q)%3);BX((w,.0026,.0006),(q*.072-(.100-w)/2,.074-i*.0185,.0180),k,(0,q*4.5,0),bev=0,par=e)
    sheetm(lambda u,v:((u-.5)*.008+.004*math.sin(v*5),.10-v*.27,.0125+.006*math.sin(min(1,v*1.4)*math.pi)-.02*max(0,v-.8)),4,30,rd,par=e,th=.0006)
def k72():
    t=inspect.getsource(lampes3.k72).replace('def k72','def _k72')
    for a,b in(("oldlamp(-1.20,.02,.30,0,1.3)","oldlamp(-1.20,.02,.30,0,1.3);_orderbook(-.14,.10,.526,24,1.22);tag('75',(-.14,.02,.53))"),):assert a in t;t=t.replace(a,b)
    exec(t,globals());_k72()
P.adopt(globals())
if __name__=='__main__':globals()[ARGS[0]]()
