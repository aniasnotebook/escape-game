"""London, after round 13: pictures that now agree with their machine, their room and their text."""
from lampes5 import *
import lampes,lampes3,lampes5,inspect
def again(mod,name,*subs):
    t=inspect.getsource(getattr(mod,name))
    for a,b in subs:assert a in t,(name,a);t=t.replace(a,b)
    exec(t,globals())
# the room behind the wall has a wooden floor, on every card
_f=lampes.flags
def _boards(*a,**k):floorb(3.6,3.4)
def k64(on=0,n='k64'):
    lampes.flags=_boards
    try:lampes3.k64(on,n)
    finally:lampes.flags=_f
def k45():
    lampes.flags=lampes3.flags=_boards
    try:lampes3.k45()
    finally:lampes.flags=lampes3.flags=_f
def k64b():k64(1,'k64b')
# the last evening: lamp number 1 has its own red foot
again(lampes,'k71',("croft(-.04,1.56,.925,1.35,1,5,-6,first=1,lit=1)","croft(-.04,1.56,.925,1.35,1,5,-6,first=1)"),("light((-.04,1.40,1.35),(0,.2,.6),.06,30","light((-.04,1.18,1.55),(0,.2,.6),.06,24"))
def k61():
    """the tray on the workbench, by the vice, seen from close above"""
    reset(800,1000,64,hs=.07);flags();brickw(3,2.6,1.05,1.3);z=bench2(0,.35,1.9,.86,.74);tray8(.0,.16,z,1.75,-7);vice(-.62,.52,z,14);oldlamp(.56,.58,z,1,1.2)
    BX((.9,.05,.16),(0,1.02,1.52),wood('dark'),bev=.008);[CY(.012,.16,(-.34+i*.17,.98,1.42),steel(.3),(0,0,0)) for i in range(5)]
    L3(34,(0,.2,.8));light((.1,-.6,1.9),(0,.2,.8),.25,10,(1,.92,.76));cm((.05,-.72,1.52),(.0,.22,.74),42);out('k61')
def k11():
    """the first valve, lying on its side on a folded cloth: its three rings and its foot are seen, not only its head as on the new one"""
    parlour();fogwin(0,1.62,1.9,1.1,1.2,GR,3);BX((1.7,.60,.05),(0,1.33,1.0),wood('oak'),bev=.010);[BX((.06,.34,.20),(q*.7,1.44,.88),wood('dark'),bev=.010) for q in(-1,1)]
    croft(-.24,1.50,1.025,1.1,1,0,12,open_=1,first=1);v=vat((.42,.05,.04),.52,.30,.03,1.24,-6);v.location.z+=1.027
    valve(-.055,1.19,1.142,2.15,(90,0,-52))
    light((-.7,.0,2.0),(0,1.4,1.1),.3,28,(1,.88,.68));light((.9,.2,1.8),(0,1.4,1.1),.4,12,(.62,.80,.78));light((0,.9,2.6),(0,1.6,1.2),.4,14,(1,.9,.7));cm((.02,.66,1.62),(.0,1.28,1.09),42);out('k11')
def k12():
    """the new valve, on the parlour table, on its green cloth"""
    desk0('paper');valve(.0,.06,.848,2.1,(62,0,-14));screwdr(-.30,-.10,.760,64,1.2);[screw((.26+i*.07,-.12+.03*(i%2),.756),(0,0,0),None,.013,i*40) for i in range(3)]
    for i in range(3):e=E3(-.28+i*.08,.30+.02*i,.762,70+i*7);sheetm(lambda u,v:((u-.5)*.34,(v-.5)*.030,.004+.026*math.sin(math.pi*u)),36,4,brass(.22),par=e,th=.006);[screw((q*.158,0,.012),(0,0,0),e,.0085,30+q*20) for q in(-1,1)]
    L3(30,(0,.05,.9));cm((.06,-.62,1.40),(.0,.16,.86),46);out('k12')
def k37():
    """behind the sign: the very axles and the very wheels of the machine"""
    reset(800,1000,64,hs=.10);brickw(3,3,.10,1.2);k=wood('dark');BX((1.30,.10,1.30),(0,.06,1.42),pbr((.28,.44,.40),rough=.7),bev=.004);[BX((.10,.16,1.46),(q*.68,.03,1.42),k,bev=.012) for q in(-1,1)];[BX((1.46,.16,.10),(0,.03,1.42+q*.68),k,bev=.012) for q in(-1,1)];b=brass(.25);y=.005
    s=.0041;at=lambda x,p:((x-150)*s,1.42-(p-132)*s)
    X,Z=at(45,196);gear(X,y,Z,.115,steel(.3),a=.1);tube([(X,y-.05,Z),(X-.075,y-.06,Z-.15)],.012,steel(.3));CY(.016,.09,(X-.075,y-.10,Z-.15),k,(90,0,0));X,Z=at(267,67);gear(X,y,Z,.095,enamel((.66,.05,.04)),a=.2)
    for x,p in((97.3,187.1),(152.1,150.2),(214.8,103.8),(154.2,72.3),(220.8,69),(243.7,126.3)):X,Z=at(x,p);lathe([(0,0),(.022,0),(.022,.010),(.010,.014),(.010,.050),(0,.052)],steel(.3),(X,y,Z),(90,0,0),n=32)
    [screw((sx*.58,y,1.42+sz*.58),(90,0,0),None,.018,sx*30+sz*12) for sx in(-1,1) for sz in(-1,1)]
    BX((1.40,.24,.04),(0,-.07,.50),wood('oak'),bev=.006);[BX((.05,.18,.12),(q*.55,-.04,.42),k,bev=.006) for q in(-1,1)];[gear(x,-.10,.52+r*1.05,r,b,(78,0,0),a=i*.3) for i,(x,r) in enumerate(((-.50,.056),(-.33,.076),(-.12,.094),(.13,.114),(.42,.132)))]
    L3(34,(0,.1,1.2));light((0,-1.4,1.3),(0,.1,1.3),.5,14,(1,.9,.74));cm((.05,-1.95,1.42),(.0,.05,1.16),44);out('k37')
def k67b():
    """the same door, a hand's breadth open: the hollow is empty again, a chain holds"""
    reset(800,1000,64,hs=.10);w,h=.96,2.05;dk=wood('dark');X=.10;BX((2.4,.02,5),(X+.4,1.3,.6),GLOW(),bev=0);plane(1.2,4,(X+.11+.6,.31,1.0),LO.brick(),(90,0,0));plane(3,1.0,(0,.8,-.10),pbr((.62,.56,.44),rough=1))
    BX((.11,.16,h+.10),(X+.055,.30,h/2-.10),dk,bev=.012)
    p=empty((X-w,.30,-.10),(0,0,19));d=irondoor(w/2,0,0,w,h,par=p,lit=0)
    for c in list(d.children):
        if abs(c.location.x)>w/2+.02 or c.location.z>h+.05:c.hide_render=True
    A=D(19);a=(X-w+(w-.06)*math.cos(A)+.045*math.sin(A),.30+(w-.06)*math.sin(A)-.045*math.cos(A),1.05);m=(X-.030,.190,.985);z=(X+.050,.196,1.045);BX((.045,.010,.07),(w-.06-w/2,-.034,1.15),brass(.25),bev=.003,par=d)
    L=[]
    for p0,p1,n in((a,m,9),(m,z,5)):L+=[tuple(p0[k]+(p1[k]-p0[k])*i/n-(.018*math.sin(math.pi*i/n) if k==2 else 0) for k in range(3)) for i in range(n)]
    [ring(.016,.0048,q,steel(.3),(90 if i%2 else 10,25,30)) for i,q in enumerate(L+[z])];BX((.05,.012,.07),(X+.050,.214,1.05),brass(.25),bev=.003)
    light((-.6,-.9,1.5),(0,.3,1.0),.25,18,(1,.88,.68));light((.7,-.6,1.2),(0,.3,1.0),.35,8,(.62,.80,.78));_soft();light((.10,1.0,1.5),(.0,.2,.8),.1,8,(1,.74,.34));cm((-.10,-.72,1.12),(-.05,.35,.95),46);out('k67b')
def _soft():
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.data.specular_factor=0
again(lampes,'k67',("[setattr(o.data,'specular_factor',0) for o in bpy.data.objects if o.type=='LIGHT' and o.location.x>.5]","_soft()"))
if __name__=='__main__':globals()[ARGS[0]]()
