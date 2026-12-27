"""The manor, fourth hand: fifteen cards used to share one table; now each thing lies where its owner would leave it."""
import inspect,random
import lucie,lucie2,lucie3,rail2
from lucie3 import *
from lucie import *
from lucie2 import *
from lucie3 import hearth,v5,v40
import guests as G,props as P,bpy
MED=((.42,.03,.03),(.85,.80,.66),(.03,.10,.32))
def L4(at,p=28,x=-.7,y=-1.0,z=2.1):light((x,y,z),at,.3,p,(1,.86,.64));light((-x*1.3,y*.8,z*.75),at,.45,p*.42,(.58,.70,1));light((0,.1,2.6),(0,at[1]+.8,1.2),.4,p*.6,(1,.88,.68))
def green():return aged('wpM2',.7,(1.0,1.04,.80),0,0,.6,.85,shift=False)
def stairs(n=9):
    """the big staircase, as on card 89"""
    reset(800,1000,64,hs=.08);w,d=wood('oak'),wood('dark');wp=green();plane(5,6,(0,3.2,2.5),wp,(90,0,0));plane(8,6,(-1.05,0,2.5),wp,(90,0,90));floorb(4,4.6,1.2);b=brass(.25);red=cloth((.52,.06,.08))
    for i in range(n):
        y=.35+i*.26;z=.18+i*.18;box((1.35,.30,.045),(-.36,y,z),w,bev=.012);box((1.32,.03,.17),(-.36,y-.13,z-.09),d,bev=.004);P._box((.70,.27,.010),(-.36,y,z+.027),red,bev=.002);P._box((.70,.012,.165),(-.36,y-.150,z-.070),red,bev=.002);P._cyl(.008,.76,(-.36,y+.125,z+.040),b,(0,90,0));box((.05,.32,.30),(.335,y,z-.14),w,bev=0)
        lathe([(.020,0),(.026,.03),(.014,.07),(.018,.20),(.026,.32),(.014,.46),(.012,.62),(.022,.66),(.022,.74)],d,(.26,y,z+.02),n=20)
    L_=math.hypot(n*.26,n*.18);a=math.degrees(math.atan2(.18,.26));e=empty((.26,.22+n*.13,.92+n*.09),(a,0,0));box((.080,L_+.10,.06),(0,0,0),w,bev=.02,par=e);box((.13,.13,1.12),(.26,.12,.56),d,bev=.015);box((.17,.17,.04),(.26,.12,1.13),w,bev=.012)
def v40():
    """the Major's cap on the post at the foot of the stairs, his medal and his cup on a step"""
    stairs();k=E3(.255,.10,1.235,-24,1.5);k.rotation_euler=(D(-12),0,D(-24));G.kepi(k);m=E3(-.30,.35,.222,16,1.7);G.medal(m,MED);P._cyl(.115,.012,(-.66,.33,.218),enamel((.90,.86,.74)),bev=.004);G.mug(E3(-.66,.33,.224,150,1.05));fold(.50,.24,.09,(.16,.20,.34),(-.40,.87,.565),4,None,3,(.80,.52,.14))
    L4((0,.3,.8),40,-.8,-1.3,2.2);cam((-.02,-1.50,1.52),(-.08,.35,.80),33);out('v40')
def v45():
    """the case and the medal, side by side on the stairs"""
    stairs(5);jcase(-.26,.545,.402,-14,1.15);G.medal(E3(-.52,.34,.222,24,1.8),MED);L4((-.3,.5,.4),30,-.8,-.9,1.8);cam((-.10,-.62,1.36),(-.32,.50,.42),36);out('v45')
def rolls(x,y,z,rot=0,s=1):
    """two rolled bandages and a pair of pads: the doctor's things"""
    e=empty((x,y,z),(0,0,rot),s);w=cloth((.96,.94,.88));d=cloth((.80,.76,.66))
    for a,b,h,rr in((-.045,.0,.085,.030),(.035,.03,.065,.026)):
        P._cyl(rr,h,(a,b,h/2),w,bev=.004,par=e);P._cyl(rr*.70,.002,(a,b,h+.0005),d,bev=0,par=e);P._cyl(rr*.58,.002,(a,b,h+.0015),w,bev=0,par=e);P._cyl(rr*.34,.002,(a,b,h+.0025),d,bev=0,par=e);P._cyl(rr*.22,.002,(a,b,h+.0035),w,bev=0,par=e)
    P._box((.10,.07,.010),(.005,-.055,.005),w,(0,0,8),bev=.003,par=e);P._box((.098,.012,.0112),(.005,-.055,.0055),cloth((.16,.36,.66)),(0,0,8),bev=0,par=e)
def v20():
    """the doctor's bag on a hall chair; his glass of water within reach"""
    room_(3.6,2.8,(.0,.0,2.6,1.7));chair(-.24,.36,14,1.02);b=E3(-.22,.30,.515,10,1.30);G.bag(b);load('side_table_tall_01',(.46,.26,0),(0,0,12),1.0);rolls(.51,.18,.765,-24,1.0);lathe([(0,0),(.030,0),(.032,.006),(.038,.100),(.035,.100),(.033,.080),(0,.080)],pbr((.70,.88,1),rough=.5),(.40,.32,.765));door((1.10,1.38,0),0,.80,2.06);frame(-.62,1.37,1.72,.62,.46)
    L4((0,.3,.7),32,-.8,-1.2,2.2);cam((.16,-1.24,1.36),(.03,.34,.68),34);out('v20')
def v25():
    """the case handed to a man who feels it with his fingertips"""
    room_(3.4,2.4,(.0,.0,2.4,1.5));chair(.02,.30,6,1.10);jcase(.02,.24,.545,-10,1.10);rolls(-.42,-.30,.016,30,1.5);L4((0,.2,.5),28);cam((.08,-.98,1.30),(-.02,.12,.54),35);out('v25')
def easel_(x,y,r):return easel(x,y,r)
def v30():
    """by the window of the salon, seen over the back of her chair"""
    room_(3.6,2.8,(.1,.1,2.6,1.8));window(.72,1.37,1.70,1.0,1.5,0,wood('dark'),strength=1.2,cols=2);v=cloth((.52,.05,.07));[sheetm(lambda u,t,x0=x0:(x0+u*.30,1.28+.035*math.sin(u*22),.03+t*2.75),60,8,v,th=.01) for x0 in(-.12,1.28)];P._cyl(.018,1.9,(.72,1.28,2.80),brass(.25),(0,90,0));easel(-.24,.50,-10)
    load('side_table_tall_01',(.56,.30,0),(0,0,12),.92);G.palette(E3(.56,.30,.698,14,.72));[G.brush(E3(.44+i*.05,.18,.71+.012*i,60+i*14,.8),c) for i,c in enumerate(((.55,.05,.05),(.05,.22,.45)))];chair(.66,-.58,-158,1.0)
    L4((0,.4,1.0),36,-.8,-1.3,2.3);cam((.10,-1.86,1.62),(.0,.45,1.02),31);out('v30')
def v35():
    """a drawing of the case, on the rug beside her pencils"""
    room_(3.4,2.4,(.0,.1,2.6,1.9));paper(.48,.36,(-.06,-.08,.016),(0,0,10),col=(.96,.91,.78));e=E3(-.06,-.08,.0175,0,1.6);n=len(bpy.data.objects);a=set(bpy.data.objects);jc2(0,0,0,10)
    for o in set(bpy.data.objects)-a:
        if o.parent is None:o.parent=e
    G.pencil(E3(.30,-.20,.02,-34,1.7),(.62,.10,.06));G.palette(E3(-.52,.26,.016,30,.95));jcase(.34,.36,.016,-16,1.35);G.brush(E3(.02,.36,.02,12,1.1),(.05,.22,.45));L4((0,.1,.1),26);cam((.04,-.98,1.24),(.0,.08,.06),36);out('v35')
def v60():
    """a writing desk with pigeonholes: nothing is a hair out of line"""
    room_(3.6,2.6);w,k=wood('oak'),wood('dark');b=brass(.25);box((1.70,.80,.05),(0,.62,.735),w,bev=.010);[box((.46,.70,.70),(q*.60,.64,.36),w,bev=.008) for q in(-1,1)];[(box((.38,.03,.19),(q*.60,.28,.60-i*.22),k,bev=.006),knob((q*.60,.262,.60-i*.22),(90,0,0))) for q in(-1,1) for i in range(3)]
    Y=.90;box((1.60,.24,.03),(0,Y,1.42),w,bev=.006);box((1.60,.02,.66),(0,Y+.11,1.09),k,bev=0);[box((.022,.24,.66),(-.79+i*.2257,Y,1.09),w,bev=.003) for i in range(8)];[box((1.58,.24,.018),(0,Y,z),w,bev=.003) for z in(.765,.98,1.20)]
    random.seed(5)
    for i in range(7):
        for j,z in enumerate((.775,.99,1.21)):
            x=-.677+i*.2257;c=((.94,.88,.70),(.78,.86,.80),(.82,.88,.92))[(i+j)%3]
            if (i*2+j)%5==0:continue
            if (i+j)%3==0:[P._cyl(.026,.19,(x-.052+q*.052,Y-.02,z+.028),pbr(c,rough=.9),(90,0,0)) for q in range(3)]
            else:[P._box((.150,.20,.012),(x,Y-.02,z+.008+q*.0145),pbr(c,rough=.9),bev=.001) for q in range(3+(i*3+j)%6)]
    G.briefcase(E3(-.46,.46,.765,0,1.15));P._box((.62,.40,.004),(.16,.45,.762),leather((.05,.20,.12)),bev=.001);paper(.25,.34,(.10,.44,.767),(0,0,0),lines=9,col=(.96,.88,.70));G.pen(E3(.34,.44,.768,90,1.15));G.inkwell(E3(.58,.58,.762,0,.95));lampe(.70,.42,.762,9)
    L4((0,.6,.9),34,-.7,-.9,2.1);cam((.10,-.92,1.50),(.0,.60,.92),36);out('v60')
def v64():
    """his plate, his napkin, his menu: from above, everything straight"""
    room_(3.4,2.4,(.0,-.2,2.6,1.6));box((1.9,1.1,.04),(0,.50,.70),wood('oak'));tablecloth(0,.50,.725,2.0,1.20,.24);plate_((.10,.26,.730),(0,0,0),.19);plate_((.10,.26,.740),(0,0,0),.14);cutlery((-.14,.24,.735),(0,0,0),'fork',None,1.5);cutlery((.34,.24,.735),(0,0,0),'knife',None,1.5)
    flatcard(-.36,.34,.735,0,.24,.34);[P._box((q,.0034,.0006),(-.36,.43-i*.058,.7375),INK_(),bev=0) for i,q in enumerate((.130,.105,.140,.090))];fold(.16,.13,.03,(.95,.92,.84),(.10,.26,.750),0,None,3);lathe([(0,0),(.030,0),(.032,.006),(.038,.100),(.035,.100),(.033,.080),(0,.080)],pbr((.70,.88,1),rough=.5),(.34,.56,.73))
    L4((0,.3,.7),26);cam((.0,-.50,1.72),(-.02,.30,.72),36);out('v64')
def v74():
    """the cap on its hook in the hall: not a hair of it moves"""
    room_(3.4,2.4,(.0,-.1,2.4,1.5));X=-.0;hooks(X,1.17,1.60,4,.34);k=E3(-.17,1.00,1.60,0,1.55);k.rotation_euler=(D(4),0,D(-14));G.kepi(k);umbrellas(.62,.98);chair(-.86,.82,28)
    m=wood('dark');box((1.5,.03,.05),(0,1.17,1.70),m,bev=.008);frame(.52,1.17,1.62,.40,.52) if 0 else 0
    L4((0,1.0,1.4),30,-.7,-.4,2.2);cam((.10,-.95,1.58),(.02,1.0,1.28),36);out('v74')
def pinkchair(x,y,r,s=1.0):return teal(load('ArmChair_01',(x,y,0),(0,0,r),s),(.75,.10,.16))
def v85():
    """on the seat of the Baroness's armchair, under her fan"""
    room_(3.4,2.4,(.0,.0,2.6,1.6));hearth(-.86,1.0,0);pinkchair(.14,.44,-14,1.25);jcase(.20,.34,.575,-22,1.05);f_=E3(-.04,.10,.655,30,.80);f_.rotation_euler=(D(8),0,D(30));G.fan(f_);L4((.1,.3,.6),30);light((-.8,.5,.5),(.1,.3,.6),.2,6,(1,.55,.22));cam((.0,-.98,1.38),(.08,.30,.62),36);out('v85')
def v82():
    """the spoon among her pearls, on the little table by the fire"""
    room_(3.4,2.4,(.0,.0,2.6,1.6));hearth(.62,1.0,0);P._cyl(.42,.035,(-.06,.24,.72),wood('oak'),bev=.008);lathe([(0,0),(.20,0),(.20,.03),(.05,.07),(.035,.30),(.055,.52),(.04,.68),(.09,.70)],wood('dark'),(-.06,.24,0));sp(.04,.14,.752,58,1.5);G.pearls(E3(-.12,.36,.742,8,.92));standf(.20,.44,.738)
    L4((0,.3,.7),30);light((.6,.55,.5),(-.1,.2,.7),.2,6,(1,.55,.22));cam((.06,-.74,1.42),(-.04,.32,.76),37);out('v82')
def v87():
    """fallen on the rug, in front of a door that has just shut"""
    room_(3.4,2.8,(.0,-.2,2.4,1.7));door((.10,1.38,0),0,.84,2.06);env(.04,-.18,.016,-14,2.2);G.fan(E3(-.38,.16,.018,24,1.15));L4((0,.2,.3),32);cam((.06,-1.45,1.40),(.02,.16,.26),33);out('v87')
def v5():
    """the empty case on the window seat, with the snow behind it"""
    room_(3.4,2.4);window(0,1.17,1.62,1.3,1.2,0,wood('dark'),strength=1.2,cols=3);v=cloth((.52,.05,.07));[sheetm(lambda u,t,x0=x0:(x0+u*.34,1.06+.035*math.sin(u*22),.03+t*2.75),60,8,v,th=.01) for x0 in(-1.10,.76)]
    box((1.7,.54,.05),(0,.92,.88),wood('oak'),bev=.010);box((1.6,.44,.80),(0,.95,.45),wood('oak'),bev=.006);[panel(.46,.56,(-.52+i*.52,.73,.46),m=wood('oak'),t=wood('dark')) for i in range(3)];G.pillow_=0;pillow((.52,.94,.99),(10,0,-12),.46,.34,.16,(.52,.05,.07),trim=(.86,.60,.20));jcase(-.14,.84,.906,-12,1.65)
    L4((0,.8,1.0),30,-.7,-.5,2.1);cam((.10,-.52,1.52),(.02,.86,.98),38);out('v5')
def range_(x,y,s=1):
    """the kitchen range: black iron, brass rail, two oven doors, a fire behind its bars"""
    e=E3(x,y,0,0,s);i=P.iron();b=brass(.25);st=pbr((.10,.11,.14),rough=.45);P._box((1.50,.62,.78),(0,0,.43),st,bev=.014,par=e);P._box((1.58,.68,.05),(0,0,.84),i,bev=.010,par=e);P._box((1.50,.56,.05),(0,.03,.03),i,bev=.004,par=e)
    for X in(-.44,.46):P._box((.46,.03,.40),(X,-.315,.36),i,bev=.012,par=e);P._box((.36,.02,.30),(X,-.328,.36),st,bev=.010,par=e);tube([(X-.13,-.335,.60),(X-.13,-.37,.60),(X+.13,-.37,.60),(X+.13,-.335,.60)],.010,b,e);[P._cyl(.014,.06,(X-.22,-.325,.26+q*.20),b,par=e) for q in(0,1)]
    P._box((.26,.03,.24),(.01,-.315,.54),pbr((1,.46,.06),rough=1,emit=.5,ecol=(1,.46,.06)),bev=0,par=e);[P._cyl(.009,.24,(-.09+q*.04,-.332,.54),i,par=e) for q in range(6)];[P._box((.30,.03,.03),(.01,-.33,z),i,bev=.005,par=e) for z in(.41,.67)]
    P._cyl(.013,1.40,(0,-.42,.80),b,(0,90,0),par=e);[P._cyl(.010,.09,(q*.68,-.38,.80),b,(90,0,0),par=e) for q in(-1,0,1)];[(P._cyl(.13,.012,(X,.02,.872),i,bev=.002,par=e),ring(.10,.004,(X,.02,.880),st,par=e)) for X in(-.42,.0,.42)];return e
def kettle(x,y,z,s=1,r=0):
    e=E3(x,y,z,r,s);c=pbr((.62,.24,.09),.8,.35);b=brass(.25);lathe([(0,0),(.115,0),(.125,.012),(.130,.05),(.118,.10),(.080,.135),(.050,.142),(0,.142)],c,par=e,n=72);lathe([(.052,.140),(.050,.150),(.012,.160),(.010,.170),(.016,.178),(.012,.190),(0,.192)],b,par=e,n=32);tube([(.112,0,.045),(.165,0,.075),(.185,0,.125),(.205,0,.140)],.014,c,e);tube([(-.085*math.cos(D(q))*1.0,0,.130+.120*math.sin(D(q))) for q in range(0,181,12)],.007,b,e);return e
def tiles_(y,w=3.4,z0=0,z1=2.8):
    """white glazed bricks"""
    m=pbr((.86,.84,.74),rough=.5);plane(w,z1,(0,y+.012,z1/2),pbr((.40,.42,.40),rough=1),(90,0,0));u,h=.30,.14
    for j in range(int(z1/h)):
        for i in range(int(w/u)+1):P._box((u-.012,.016,h-.012),(-w/2+i*u+(j%2)*u/2,y,h/2+j*h),m,bev=.004)
def v50():
    """the kitchen range, the kettle, and the keys on their nail"""
    reset(800,1000,64,hs=.10);tiles_(1.0,2.8,0,2.6);floorb(3.2,2.6,-.1);range_(-.04,.62);kettle(-.42,.64,.88,1.35,-18);b=brass(.25);load('tea_set_01',(.40,.60,.88),(0,0,-30),1.25,only=['teapot'])
    box((1.9,.05,.05),(0,.96,1.72),wood('dark'),bev=.008);box((1.9,.24,.035),(0,.90,1.76),wood('oak'),bev=.006);[sjar(-.72+i*.29,.88,1.778,((.05,.12,.32),(.86,.78,.56),(.50,.08,.07))[i%3],i%3) for i in range(6)]
    lathe([(0,0),(.012,0),(.012,.004),(.005,.007),(.005,.055),(0,.055)],b,(.06,.985,1.58),(90,0,0));[key((.06+(i-1.5)*.105,.925-.003*i,1.475),(0,90+(i-1.5)*8,90),1.9,m_) for i,m_ in enumerate((brass(.25),P.iron(),pbr((.60,.30,.10),1,.3),steel(.3)))];[hook_ for hook_ in ()];hooks(.06,.975,1.60,4,.105);[P._box((.26,.008,.36),(-.42+q*.035,.93-.01*q,1.42),cloth((.93,.90,.82) if q else (.30,.46,.62)),(0,0,0),bev=.004) for q in(0,1)] if 0 else 0
    fold(.30,.10,.012,(.93,.90,.82),(.36,.25,.802),0,None,1);L4((0,.6,1.0),36,-.7,-1.1,2.2);light((0,.10,.55),(0,-.6,.1),.1,4,(1,.55,.20));cam((.08,-1.30,1.52),(.0,.66,1.10),33);out('v50')
def v57():
    """her apron on its hook, and what was in the pocket"""
    reset(800,1000,64,hs=.10);plane(4,3.4,(0,1.0,1.6),P._aged('plastered_wall_02',1.2,(1.0,.93,.80),.03,.15,.5,.9,(.85,.75,.6)),(90,0,0));o,k=wood('oak'),wood('dark');[box((.155,.03,1.05),(-1.3+i*.158,.985,.52),o,bev=.005) for i in range(18)];box((3,.05,.06),(0,.97,1.07),k,bev=.008);floorb(3.2,2.6,-.1);hooks(0,.985,1.86,3,.34)
    m=cloth((.94,.91,.83));kn=lambda u:.030*math.sin(u*31)*1
    sheetm(lambda u,t:((u-.5)*(.40+.12*t),.905-.02*t+kn(u)*(.3+.7*t),1.78-t*1.02),90,60,m,th=.006)
    [sheetm(lambda u,t,z=z:((u-.5)*.525,.880+kn(u),z+t*.012),90,2,cloth((.10,.24,.52)),th=.003) for z in(.79,.82)]
    sheetm(lambda u,t:((u-.5)*.415,.893-.02*t+kn(u)*.3,1.785-t*.055),90,4,cloth((.10,.24,.52)),th=.010)
    [tube([(q*.20,.90,1.77),(q*.13,.912,1.80),(q*.05,.915,1.85),(0,.905,1.872)],.007,cloth((.10,.24,.52))) for q in(-1,1)]
    tw=cloth((.90,.62,.30));sheetm(lambda u,t:(.34+(u-.5)*(.05+.17*min(1,t*3)),.90+.012*math.sin(u*22)*(.4+.6*t),1.855-t*.50),50,40,tw,th=.006);[sheetm(lambda u,t,z=z:(.34+(u-.5)*.222,.880+.012*math.sin(u*22),z+t*.014),50,2,cloth((.96,.93,.84)),th=.003) for z in(1.38,1.42,1.46)]
    for i in range(3):
        e=empty((.02+i*.035,.852-i*.004,1.365+i*.018),(84,0,-8+i*11),1.1);P._box((.20,.15,.003),(0,0,0),pbr((.62,.76,.86),rough=.9),bev=0,par=e);P._box((.18,.022,.001),(0,.052,.002),pbr((.10,.18,.42),rough=.9),bev=0,par=e);[P._box((.15,.004,.0008),(0,.022-j*.018,.002),INK_(),bev=0,par=e) for j in range(4)]
    sheetm(lambda u,t:((u-.5)*.30+.03,.835+.006*math.sin(u*9),1.345-t*.20),30,12,m,th=.006);P._box((.30,.006,.016),(.03,.829,1.338),cloth((.10,.24,.52)),bev=.002);tag('8',(.06,.82,1.44))
    e=load('wooden_stool_01',(.62,.62,0),(0,0,12),1);H=e['dim'][2];fold(.34,.30,.05,(.93,.90,.82),(.62,.62,H+.005),10,None,3);env(.62,.60,H+.058,14,1.1) if 0 else 0;put('wooden_broom',-.72,.80,.02,1.45,14)
    L4((0,.9,1.3),30,-.7,-.7,2.1);cam((.08,-1.0,1.50),(.02,.88,1.20),34);out('v57')
def v79():
    """the laundry: sheets on the line, a tub, a wooden washboard"""
    reset(800,1000,64,hs=.08);tiles_(1.5,3.6,0,3.0);random.seed(3);st=P._aged('plastered_wall_02',.8,(.62,.62,.60),.18,.3,.6,.9);[P._box((.60,.60,.06),(-1.8+i*.62,-1.4+j*.62,-.03),st,bev=.02) for i in range(7) for j in range(5)];m=cloth((.94,.92,.86));w=wood('oak')
    for y,z,L in((.95,2.02,((-.95,.80),(.02,.86),(.98,.70))),):
        rope_([(-1.9+i*.10,y,z-.05*math.sin(i*math.pi/38)) for i in range(39)],.010)
        for x,W in L:
            sheetm(lambda u,t,x=x,W=W:(x+(u-.5)*W,y-.012+.030*math.sin(u*17+x*4)*(.25+t),z-.045*math.sin((x+(u-.5)*W+1.9)/3.8*math.pi)-t*1.18-.02*math.sin(u*3.1)),70,20,m,th=.006)
            [P._box((.018,.030,.085),(x+q*(W/2-.07),y-.018,z-.055),w,bev=.004) for q in(-1,1)]
    def tub(x,y,r,h):
        for i in range(22):a=i/22*2*math.pi;P._box((2*math.pi*r/22*.97,.022,h),(x+r*math.cos(a),y+r*math.sin(a),h/2+.02),w,(0,0,math.degrees(a)+90),bev=.004)
        [lathe([(r+.012,z),(r+.018,z),(r+.018,z+.03),(r+.012,z+.03)],P.iron(),(x,y,0),n=96) for z in(.08,h-.08)];P._cyl(r-.01,.01,(x,y,h-.04),pbr((.62,.82,.90),rough=.3),v=64)
    tub(-.34,.30,.33,.34);random.seed(6);[sheetm(lambda u,v:(-.34+math.cos(u*6.2832)*v*(.27+.030*abs(math.sin(u*6.2832*4.5))),.30+math.sin(u*6.2832)*v*(.27+.030*abs(math.sin(u*6.2832*4.5))),.292+.17*(1-v*v)**.5*(1+.10*abs(math.sin(u*6.2832*3))*min(1,max(0,(v-.45)*4)))),160,50,pbr((.97,.97,.95),rough=.9),th=0)]
    e=empty((-.14,.44,.36),(-20,0,-16));P._box((.26,.030,.56),(0,0,0),w,bev=.006,par=e);[P._cyl(.008,.21,(0,-.017,-.16+i*.028),w,(0,90,0),par=e) for i in range(12)]
    g=load('wooden_stool_01',(.56,.28,0),(0,0,12),1);H=g['dim'][2];[fold(.36,.28,.045,c,(.56,.28,H+.004+i*.055),4-i*3,None,3) for i,c in enumerate(((.94,.92,.86),(.94,.92,.86),(.62,.74,.86),(.94,.92,.86)))]
    light((-.7,-1.4,2.2),(0,.5,.8),.4,50,(1,.90,.72));light((.9,-1.0,1.8),(.2,.6,.7),.4,18,(.58,.70,1));light((0,.3,2.8),(0,1.2,1.2),.4,20,(1,.92,.78));cam((.10,-1.75,1.40),(.02,.55,.94),31);out('v79')
def v47():
    """four keys, four labels, one board"""
    room_(3,1.2);y=.55;[box((.155,.03,1.6),(-.62+i*.158,y,1.3),wood('oak'),bev=.005) for i in range(9)];hooks(0,y-.02,1.62,4,.168);b=brass(.25)
    for i,(k,m) in enumerate((('3',brass(.25)),('9',P.iron()),('7',pbr((.62,.24,.09),.8,.35)),('6',steel(.3)))):
        x=(i-1.5)*.168;key((x,y-.075,1.487),(0,90,90),1.75,m);e=empty((x,y-.085,1.285));P._cyl(.040,.006,(0,0,0),b,(90,0,0),bev=.002,par=e);ring(.034,.0014,(0,-.004,0),INK_(),(90,0,0),par=e);text(k,.048,(0,-.0040,.002),INK_(),(90,0,0),.0006,par=e);(P._box((.022,.001,.0028),(0,-.0044,-.025),INK_(),bev=0,par=e) if k in '69' else 0);tube([(x,y-.082,1.326),(x,y-.080,1.36),(x,y-.078,1.392)],.0022,cloth((.62,.10,.09)))
        l=empty((x,y-.040,1.120),(0,(-3,2,-1,3)[i],0));P._box((.156,.004,.150),(0,0,0),pbr((.95,.89,.72),rough=.9),bev=.001,par=l);lathe([(.004,0),(.0075,0),(.0075,.002)],b,(0,-.003,.064),(90,0,0),l,n=16)
    warm(16,-.5,-.8,2.0,(0,.5,1.3));light((.1,-.6,1.5),(0,.5,1.3),.2,3,(1,.95,.88));cm((.0,-.52,1.40),(0,.5,1.315),39);out('v47',low=90)
if __name__=='__main__':globals()[ARGS[0]]()
