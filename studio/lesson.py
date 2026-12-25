"""the practice case: an attic, an old detective's trunk"""
from rooms import *
import stills
from stills import S,C as CC,velvet,mag,candle,drums,bag
def attic():
    reset(800,1000,64,hs=.05);fr=tex('planks',1.4,rough=.6)
    room(3.8,3.8,3.0,fr,tex('wpB',.7,rough=.8,tint=(.8,.7,1)),wal(),wh=1.0)
    plane(2.7,2.0,(0,.1,.006),pic(f'{R}/rugM.png',.95));window(-.55,1.88,1.95,.95,1.45,frame=wal(),strength=1)
    load('vintage_suitcase',(.62,.55,0),(0,0,-14),1.35,only=['02_']);tag('8',(.60,.28,.42))
    shelf(1.35,1.62,1.0,2.4,6,33)
    load('ArmChair_01',(-1.05,.55,0),(0,0,36),.9,mat=pbr((.62,.30,.12),rough=.85))
    load('side_table_tall_01',(-.18,1.15,0),s=.9);load('Lantern_01',(-.18,1.15,.69),s=1.1);flame((-.18,1.15,.81),1.2,4);trunk_((-1.2,-.55,0),(.52,.36,.30),(.14,.22,.42),14);trunk_((-1.18,-.52,.30),(.42,.30,.18),(.42,.13,.16),4)
    key((.30,-.42,.03),(0,0,24),1.5,brass(.18));tag('3',(.62,-.52,.02))
    light((0,-.3,2.7),(0,.6,.5),.6,60,(1,.76,.5));light((-1.5,-1.0,2.1),(-.6,1.2,.8),.8,26,(1,.7,.42));light((1.5,-1.2,2.2),(.8,.8,.5),.8,34,(1,.72,.45));light((-.5,1.6,2.2),(0,0,.4),.7,20,(.45,.6,1))
    cam((.80,-2.75,1.45),(-.02,.8,.92),37);out('p10')
def p1():
    S('tabletop',1.7);load('vintage_suitcase',(-.02,.30,0),(0,0,10),.62,only=['02_']);load('Lantern_01',(.23,.05,0),s=1.25);flame((.23,.05,.135),1.3,2.5);mag((-.16,-.06,.0),(0,0,-24),1.6);key((.03,-.17,.015),(0,0,20),1.5,brass(.2));CC((-.18,-.80,.56),(0,.06,.14),43);out('p1')
def p3():S('clothblue',.36);key((0,0,.03),(0,0,-18),1.9,brass(.18));CC((0,-.36,.40),(0,.0,.0),50);out('p3')
def p8():
    S('planks',1.0);load('vintage_suitcase',(0,.25,0),(0,0,0),1.0,only=['02_']);b=brass(.2);box((.10,.012,.09),(0,.115,.30),b,bev=.004);cyl(.014,.02,(0,.106,.312),pbr((.02,.015,.02)),(90,0,0));box((.012,.02,.034),(0,.106,.292),pbr((.02,.015,.02)),bev=0)
    CC((-.34,-.92,.58),(0,.2,.27),42);out('p8')
def chest(l,s,z=0):
    load('treasure_chest',l,(0,0,12),s)
def p11():bag('p11',(.62,.30,.08),[lambda:mag((-.15,.13,.0),(0,0,-28),1.4),lambda:paper(.24,.30,(.13,.12,.004),(0,0,-9),lines=8),lambda:load('treasure_chest',(-.10,-.17,0),(0,0,14),.27),lambda:(tag('15',(.13,.12,.01)),tag('20',(-.10,-.22,.10)))],((.52,-.95,.95),(0,.06,.05),44))
def pbag():bag('pbag',(.62,.30,.08),[lambda:mag((-.10,.02,.0),(0,0,-28),1.9),lambda:tag('lens',(-.13,.05,.01))])
def p20():
    S('clothred',.40);load('treasure_chest',(0,.05,0),(0,0,-12),.42);e=empty((.002,-.092,.125),(0,0,-12));drums(e,4,.042,.021);CC((.24,-.58,.34),(0,.02,.11),45);out('p20')
def p30():
    S('planks',.9);load('vintage_suitcase',(.05,.32,0),(0,0,-8),.8,only=['02_']);steel_=steel(.2);k=empty((-.05,-.05,.012),(0,0,24));cyl(.006,.12,(0,0,.006),brass(.2),(0,90,0),par=k)
    key((-.10,-.06,.015),(0,0,20),1.6,steel_);ring(.03,.004,(.14,-.10,.006),steel_);box((.014,.006,.05),(.09,-.03,.006),steel_,(90,0,50),bev=.001);CC((-.16,-.62,.52),(0,.06,.08),44);out('p30')
def p70():
    """a plain shield-shaped badge"""
    S('tabletop',1.5);velvet((.10,.05,.30),.30,.26,rot=8);b=brass(.16);e=empty((0,-.005,.020),(0,0,6),1.12)
    def sh(k,t,m,z):
        P=[(-.075,.085),(-.04,.078),(0,.095),(.04,.078),(.075,.085),(.080,.02),(.070,-.035),(.042,-.075),(0,-.102),(-.042,-.075),(-.070,-.035),(-.080,.02)]
        def f(bm):
            lo=[bm.verts.new((x*k,y*k,-t)) for x,y in P];hi=[bm.verts.new((x*k,y*k,t)) for x,y in P];bm.faces.new(hi);bm.faces.new(lo[::-1])
            for i in range(len(P)):q=(i+1)%len(P);bm.faces.new((lo[i],lo[q],hi[q],hi[i]))
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        o=mk(f,m,(0,0,z),(0,0,0),e);v=o.modifiers.new('b','BEVEL');v.width=.004;v.segments=3
    sh(1.12,.006,b,0);sh(.94,.003,pbr((.12,.07,.32),rough=.5),.006);cr=pbr((.95,.86,.62),rough=.6)
    box((.142,.036,.003),(0,.012,.011),cr,bev=.001,par=e);text('DETECTIVE',.0225,(0,.012,.0128),pbr((.10,.05,.25),rough=.6),(0,0,0),.0003,par=e);mag((-.028,-.038,.008),(0,0,-35),.42).parent=e
    mag((-.21,.15,0),(0,0,-60),1.1);CC((0,-.36,.44),(0,.02,.0),47);out('p70')
if __name__=='__main__':
    import sys
    globals()[sys.argv[1]]()
