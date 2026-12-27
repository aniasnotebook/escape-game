"""Everyone against Lucie: the manor, drawn with the fixed set (props.py) and the approved belongings (guests.py)"""
import fresh,rail
from rail import *
from fresh import ARGS
import guests as G
import props as P
from props import *
G.aged=P._aged          # painted things get their own colour, never the shared wood's
WB=(.05,.13,.36)
from lib import star
import lib;lib.BARS='leaf'   # the manor: two tall leaves side by side
@star
def key(loc,rot,s=1,mat=None,kind='old',tag_=None):
    """a plain house key: one oval ring, two collars, stem and bit"""
    m=mat or brass(.3);e=empty(loc,rot,s);r=ring(.020,.0040,(-.047,0,0),m,par=e);r.scale=(1.0,1.18,1) if r else None
    P._cyl(.0045,.090,(.014,0,0),m,(0,90,0),par=e);[ring(.0062,.0026,(x,0,0),m,(0,90,0),par=e) for x in(-.024,-.016,.034)]
    P._box((.013,.022,.0045),(.047,-.013,0),m,bev=.001,par=e);P._box((.005,.013,.0045),(.0365,-.008,0),m,bev=.001,par=e);P._box((.004,.007,.0045),(.050,-.0255,0),m,bev=.0008,par=e);return e
G.key=key
E3=lambda x,y,z,r=0,s=1:empty((x,y,z),(0,0,r),s)
# every guest is questioned in a room of their own colours: the paper on the wall and the rug say whose card it is
ROOMS={'wpRose rugrose':'v80 v85 v87','wpCream rugcream':'v30 v35','wpWine rugwine':'v60 v68 v7'}
def room_(w=4.2,d=3.0,rg=None):
    for k,v in ROOMS.items():
        if ARGS and ARGS[0] in v.split():a,b=k.split();return mroom(w,d,rg,wall=a,tint=(1,1,1),img=b+'.png')
    return mroom(w,d,rg,img='manorrug.png')
def warm(p=26,x=-.7,y=-1.0,z=2.1,at=(0,.3,.8)):light((x,y,z),at,.35,p,(1,.86,.64));light((-x*1.3,y*.8,z*.7),at,.45,p*.42,(.58,.70,1))
def top(w=1.5,d=.9,y=.35,z=.72,m='oak'):tablet(w,d,y,z-.0225,m)
def jcase(x,y,z,rot=0,s=1,star=0,op=1):
    """the jewel case: blue leather, brass edges, velvet with a hollow"""
    e=E3(x,y,z,rot,s);l=pbr((.004,.005,.009),rough=.95);b=brass(.25);v=cloth((.10,.20,.62));w,d,h=.26,.19,.075;B=P._box
    B((w,d,h),(0,0,h/2),l,bev=.010,par=e);[B((w+.004,d+.004,.007),(0,0,q),b,bev=.002,par=e) for q in(.010,h-.004)];[B((.020,.020,h+.004),(q*(w/2-.007),r*(d/2-.007),h/2),b,bev=.004,par=e) for q in(-1,1) for r in(-1,1)]
    B((.040,.010,.034),(0,-d/2-.003,h-.022),b,bev=.003,par=e);lathe([(0,0),(.007,0),(.008,.004),(.005,.010),(0,.011)],b,(0,-d/2-.008,h-.024),(90,0,0),e)
    if op:
        def cu(u,t):
            X,Y=(u-.5)*(w-.030),(t-.5)*(d-.030);r=math.hypot(X,Y);ed=min(1,(1-abs(u*2-1))*7)*min(1,(1-abs(t*2-1))*6);return(X,Y,h+.002+.020*ed**.5-.011*math.exp(-(r/.040)**2))
        sheetm(cu,40,32,v,par=e,th=0);f=empty((0,d/2,h),(-16,0,0));f.parent=e;B((w,.052,d),(0,.028,d/2),l,bev=.010,par=f);[B((w+.004,.007,d+.004),(0,q,d/2),b,bev=.002,par=f) for q in(.004,)];g=cloth((.62,.72,.95))
        sheetm(lambda u,t:((u-.5)*(w-.034),-.004-.012*(min(1,(1-abs(u*2-1))*8)*min(1,(1-abs(t*2-1))*7))**.5,.017+t*(d-.034)),24,20,g,par=f,th=0);text('VARENNE',.030,(0,-.0175,d*.52),INK_(),(90,0,0),.0004,par=f)
        for q in(-1,1):P._cyl(.0035,.05,(q*(w/2-.010),d/2-.002,h+.010),b,(0,90,0),par=e)
        if star:
            o=gem(.036,(0,0,0),(18,8,10),dia());o.parent=e;o.location=(0,-.002,h+.022);hero(o)
    else:
        B((w,d,.050),(0,0,h+.026),l,bev=.012,par=e);B((w+.004,d+.004,.007),(0,0,h+.004),b,bev=.002,par=e);text('VARENNE',.030,(0,0,h+.0515),pbr((.95,.70,.25),rough=.5),(0,0,0),.0004,par=e)
    return e
def shards(x,y,z=.012,s=1,seed=2):
    """a broken plate: the same plate as everywhere, in seven clean pieces"""
    w=pbr((.93,.89,.78),rough=.3);n_=pbr((.10,.18,.42),rough=.4)
    # one big piece that stayed where it fell, and six others thrown to one side: never a ring
    for a0,a1,R0,dx,dy,rz in((.5,3.3,.0,-.075,.030,0),(3.3,4.1,.030,-.045,-.105,38),(4.1,4.75,.050,.085,-.150,-70),(4.75,5.5,.018,.120,-.010,24),(5.5,6.05,.060,.235,.055,115),(6.05,6.35,.075,.180,-.205,-150),(6.35,6.783,.055,.060,.150,60)):
        am=(a0+a1)/2;cx,cy=.075*math.cos(am),.075*math.sin(am);e0=empty((x+dx*s+cx*s*(a1-a0<2),y+dy*s+cy*s*(a1-a0<2),z+.004),(0,0,rz),s);e=empty((-cx*(a1-a0<2),-cy*(a1-a0<2),0),(0,0,0));e.parent=e0
        f=lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.004+.018*max(0,(r-.085)/.045)**1.3))(a0+(a1-a0)*u,R0+(.13-R0)*v);sheetm(f,24,14,w,par=e,th=.006)
        for r0,r1 in((.098,.102),(.118,.125)):sheetm(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.0062+.018*max(0,(r-.085)/.045)**1.3))(a0+(a1-a0)*u,r0+(r1-r0)*v),24,2,n_,par=e,th=0)
def pcard(x,y,z,rot,s=1,t=''):
    e=empty((x,y,z),(0,0,rot),s);c=pbr((.95,.90,.76),rough=.9);P._box((.13,.004,.075),(0,-.020,.036),c,(-28,0,0),bev=.001,par=e);P._box((.13,.004,.075),(0,.020,.036),c,(28,0,0),bev=.001,par=e)
    if t:text(t,.024,(0,-.0232,.036),INK_(),(62,0,0),.0003,par=e)
    return e
def flatcard(x,y,z,rot,w=.13,h=.075):
    e=E3(x,y,z,rot);P._box((w,h,.002),(0,0,.001),pbr((.95,.90,.76),rough=.9),bev=0,par=e);g=pbr((.72,.48,.14),rough=.6)
    for q in(-1,1):P._box((w-.012,.0014,.0006),(0,q*(h/2-.006),.0022),g,bev=0,par=e);P._box((.0014,h-.012,.0006),(q*(w/2-.006),0,.0022),g,bev=0,par=e)
    return e
def commode(x,y,rot=0,w=1.9,d=.50,h=.92,n=3):
    """the sideboard: same wood, panelled doors, brass knobs"""
    e=E3(x,y,0,rot);o,k=wood('oak'),wood('dark');b=brass(.25);[box((w+.10,.150,.045),(0,-d/2+.06+i*.152,h),o,bev=.008,par=e) for i in range(4)];P._box((w,d-.06,h-.12),(0,.02,h/2+.02),pbr((.10,.04,.02),rough=1),bev=0,par=e);box((w+.04,d,.08),(0,0,.05),k,bev=.01,par=e)
    for i in range(n+1):box((.07,.05,h-.10),(-w/2+.02+i*(w-.04)/n,-d/2+.04,h/2+.02),k,bev=.008,par=e)
    for i in range(n):
        x_=-w/2+.02+(i+.5)*(w-.04)/n;W=(w-.04)/n-.075;box((W,.03,.16),(x_,-d/2+.045,h-.13),o,bev=.006,par=e);lathe([(.018,0),(.018,.003),(.008,.006),(.015,.022),(0,.030)],b,(x_,-d/2+.030,h-.13),(90,0,0),e)
        box((W,.024,h-.38),(x_,-d/2+.050,h/2-.09),o,bev=.004,par=e)
        for q in(-1,1):box((W*.72,.02,.022),(x_,-d/2+.036,h/2-.09+q*(h-.50)/2),k,bev=.006,par=e);box((.022,.02,h-.48),(x_+q*W*.36,-d/2+.036,h/2-.09),k,bev=.006,par=e)
        lathe([(.018,0),(.018,.003),(.008,.006),(.015,.022),(0,.030)],b,(x_+W*.42,-d/2+.038,h/2-.02),(90,0,0),e)
    return e
def hearth(x,y,rot=0,on=1):
    e=E3(x,y,0,rot);st=P._aged('plastered_wall_02',.7,(.86,.82,.74),.05,.3,.6,.9);k=IR();B=P._box
    for q in(-1,1):B((.24,.30,1.05),(q*.56,0,.525),st,bev=.012,par=e);B((.30,.34,.10),(q*.56,0,.05),st,bev=.012,par=e);B((.30,.34,.07),(q*.56,0,1.03),st,bev=.014,par=e);B((.12,.02,.66),(q*.56,-.155,.54),st,bev=.008,par=e)
    B((1.36,.32,.20),(0,0,1.15),st,bev=.012,par=e);B((1.60,.44,.06),(0,-.02,1.28),st,bev=.016,par=e);B((.88,.08,1.02),(0,.115,.52),k,bev=0,par=e);B((1.5,.55,.04),(0,-.30,.02),st,bev=.01,par=e)
    for i in range(4):P._cyl(.045,.60-.06*(i%2),(0,-.02+.05*(i%2),.16+i*.065),wood('dark'),(0,90,8-i*6),bev=.01,par=e)
    for q in(-1,1):B((.03,.26,.03),(q*.24,-.02,.10),k,bev=.005,par=e);lathe([(0,0),(.022,0),(.014,.02),(.012,.16),(.026,.19),(.022,.22),(0,.235)],brass(.25),(q*.24,-.16,.02),par=e)
    if on:
        for i,(X,s) in enumerate(((-.15,.8),(-.05,1.25),(.06,1.05),(.16,.7))):lathe([(0,0),(.045*s,.03),(.055*s,.09),(.030*s,.19),(.010*s,.27),(0,.32)],pbr((1,.30,.04) if i%2 else (1,.52,.08),rough=1,emit=.22,ecol=(1,.40,.06)),(X,-.02,.30),par=e,n=20)
    return e
def chair(x,y,r,s=1):return load('GreenChair_01',(x,y,0),(0,0,r),.98*s)
def lustre(x,y,z,s=1,star=0,n=16):
    """crystal chandelier: brass rings, chains of cut drops, lit glass shades"""
    e=E3(x,y,z,0,s);b=brass(.25);g=[pbr(c,rough=.2,emit=.10,ecol=c) for c in((.86,.93,1),(.62,.78,.95))];lathe([(0,.50),(.05,.49),(.055,.46),(.02,.42),(.018,.30),(.045,.25),(.05,.20),(.02,.14),(.018,.0),(.05,-.05),(.055,-.10),(.02,-.15),(0,-.17)],b,par=e);[ring(.018,.005,(0,0,.52+i*.030),b,(90,0,90*(i%2)),par=e) for i in range(9)]
    ring(.40,.012,(0,0,.06),b,par=e);ring(.24,.010,(0,0,-.08),b,par=e);ring(.17,.009,(0,0,.32),b,par=e)
    def drop(p,k,h=1):
        o=lathe([(0,0),(.006,-.004),(.018*h,-.045*h),(.021*h,-.060*h),(.012*h,-.080*h),(0,-.090*h)],g[k%2],p,par=e,n=6);ring(.006,.0018,(p[0],p[1],p[2]+.004),b,(90,0,0),par=e);return o
    for i in range(6):
        a=i*math.pi/3+.26;c,q=math.cos(a),math.sin(a);tube([(0,0,.10),(c*.15,q*.15,.02),(c*.30,q*.30,-.02),(c*.40,q*.40,.06),(c*.46,q*.46,.13)],.009,b,e);lathe([(0,0),(.034,.004),(.040,.018),(.014,.022),(.013,.05),(0,.05)],b,(c*.46,q*.46,.13),par=e);lathe([(.030,.05),(.052,.08),(.060,.12),(.048,.17),(.056,.185)],WARM(.75),(c*.46,q*.46,.13),par=e)
    for R1,z1,m_ in((.40,.05,n*2),(.24,-.09,n)):[drop((R1*math.cos(i*2*math.pi/m_),R1*math.sin(i*2*math.pi/m_),z1-.01),i,1) for i in range(m_)]
    for j in range(8):
        a=j*math.pi/4;[lathe([(0,.012),(.011,.006),(.011,-.006),(0,-.012)],g[k%2],((.17+.23*t-.05*math.sin(math.pi*t))*math.cos(a),(.17+.23*t-.05*math.sin(math.pi*t))*math.sin(a),.32-.25*t-.05*math.sin(math.pi*t)),par=e,n=6) for k in range(9) for t in[(k+.5)/9]]
    drop((0,0,-.17),0,1.7);return e
def setting(x,y,rot,z=.757,nap=1,used=1):
    e=E3(x,y,z,rot);plate_((0,0,0),(0,0,0),.125,e);cutlery((-.175,0,0),(0,0,0),'fork',e,1.05);cutlery((.175,0,0),(0,0,0),'knife',e,1.05);w=pbr((.70,.86,.95),rough=.12,coat=.5);lathe([(0,0),(.034,0),(.036,.006),(.041,.10),(.038,.10),(.034,.010),(0,.009)],w,(.12,.17,0),par=e)
    if nap:fold(.10,.15,.022,(.93,.89,.80),(0,0,.014),0,e,2,stripe=None)
def dining(star=0,cards=1,lum_=1,camk=None):
    room_(4.4,5.6,(.0,.5,2.7,4.3));Y=2.60;commode(0,Y,0);jcase(-.10,Y-.05,.945,6,1.45,star);b=brass(.25)
    for q in(-1,1):lathe([(0,0),(.055,0),(.058,.008),(.016,.02),(.013,.13),(.030,.15),(.030,.165),(.012,.17),(0,.17)],b,(q*.72,Y,.945));lathe([(.012,.165),(.012,.34),(0,.345)],pbr((.95,.92,.84),rough=.6),(q*.72,Y,.945));flame((q*.72,Y,1.31),.8,2)
    frame(0,2.77,1.95,1.10,.66);v=cloth((.52,.05,.07))
    window(2.17,1.55,1.75,1.0,1.7,-90,wood('dark'),strength=1.2,cols=2);[sheetm(lambda u,t,y0=y0:(2.03+.035*math.sin(u*22),y0+u*.30,.03+t*2.85),60,8,v,th=.01) for y0 in(.72,2.08)];P._cyl(.018,1.9,(2.03,1.55,2.92),b,(90,0,0));hearth(2.05,-.35,-90)
    door((-2.10,1.75,0),90,.84,2.1);frame_=0
    box((1.10,2.7,.04),(0,.55,.72),wood('oak'));tablecloth(0,.55,.745,1.24,2.84,.30)
    for x,y,r in((0,2.18,0),(.92,1.15,-90),(.92,-.05,-90),(-.92,-.05,90),(-.92,1.15,90)):chair(x,y,r+random.uniform(-9,9))
    for x,y,r in((.40,1.15,90),(.40,-.05,90),(-.40,-.05,-90),(-.40,1.15,-90),(0,1.78,180)):setting(x,y,r,nap=0)
    lustre(0,.75,2.02,1.05,1 if star else 0);[light((.42*math.cos(a),.75+.42*math.sin(a),2.35),None,.05,20,(1,.80,.55),'POINT') for a in(0,2.1,4.2)]
    warm(70,-.9,-2.2,2.3,(0,1,.8));light((0,1.2,2.6),(0,2.6,1.2),.4,30,(1,.90,.72))
def v10():
    dining();[pcard(-.42+i*.21,-.72+.05*math.sin(i*2.2),.757,(-14,9,-5,12,-9)[i],1.25) for i in range(5)];[tag(k,(-.42+i*.21,-.78+.05*math.sin(i*2.2),.80)) for i,k in enumerate(('20','30','80','40','60'))]
    shards(-1.02,-.98,.012,1.25);e=flatcard(.92,-1.02,.012,24,.20,.28);tag("4",(.92,-1.04,.03));fold(.22,.30,.03,(.72,.50,.18),(.16,.15,.757),14,None,2);tag('14',(.16,.12,.80));tag('16',(0,1.62,.78));tag('77',(.12,.33,1.86));out_=cam((.05,-3.05,1.72),(.0,.6,1.10),27);out('v10')
def vsk():
    """what the painter saw from her chair: the plate is broken, the Star is there"""
    dining(1);shards(-1.02,-.98,.012,1.45);o=gem(.115,(-.10,2.50,1.155),(70,8,10),dia());hero(o);cam((-1.42,-2.30,1.85),(-.56,.62,.56),38);out('vsk',low=0)
def plinth(w=1.2,d=.86,rg=None):room_(3.4,2.4,rg)
def v80():
    room_(3.6,2.8,(.0,.0,2.6,1.7));hearth(.75,1.18,0);teal(load('ArmChair_01',(-.52,.30,0),(0,0,28),1.0),(.75,.10,.16));f=E3(-.50,.20,.50,24,.80);G.fan(f);k=E3(0,0,0);G.cane(k);k.rotation_euler=(0,D(-78),D(20));k.location=(.02,.10,.42);k.scale=(1.35,)*3
    load('side_table_tall_01',(.30,.02,0),(0,0,12),.86);p=E3(.30,.02,.652,10,.52);G.pearls(p);standf(1.02,1.10,1.31);warm(30,-.8,-1.3,2.2);light((.75,.7,.5),(-.4,.2,.5),.2,8,(1,.55,.22));cam((.28,-2.05,1.42),(.04,.40,.72),31);out('v80')
def standf(x,y,z):
    e=E3(x,y,z,-14);b=brass(.25);P._box((.20,.016,.26),(0,0,.13),b,(-10,0,0),bev=.006,par=e);P._box((.155,.012,.215),(0,-.008,.130),pbr((.85,.78,.62),rough=.9),(-10,0,0),bev=.001,par=e)
    for q in(0,1,2):P._box((.09-.015*q,.004,.030),(0,-.016,.10+q*.030),pbr((.40,.30,.20),rough=1),(-10,0,0),bev=0,par=e)
def v20():
    plinth();top(1.9,.9,.45,.74);b=E3(-.18,.52,.745,14,1.25);G.bag(b);s=E3(.32,.30,.745,10,.95);G.stetho(s);w=pbr((.62,.82,.95),rough=.12,coat=.5);lathe([(0,0),(.036,0),(.038,.006),(.044,.115),(.041,.115),(.0395,.092),(0,.092)],pbr((.70,.88,1),rough=.5),(.02,.12,.745));lampe(-.62,.62,.745,9);warm(26);cm((.14,-.78,1.42),(.02,.42,.86),40);out('v20',low=90)
def easel(x,y,rot=0,img='land.png'):
    e=E3(x,y,0,rot);k=wood('oak');[box((.045,.03,1.9),(q*.28,.06,.94),k,(0,q*-7,0),bev=.006,par=e) for q in(-1,1)];box((.045,.03,1.8),(0,.42,.86),k,(-22,0,0),bev=.006,par=e);box((.90,.09,.035),(0,-.01,.78),k,bev=.006,par=e);box((.05,.04,.10),(0,.02,1.60),k,bev=.006,par=e)
    g=empty((0,-.045,1.20),(84,0,0));g.parent=e;P._box((1.02,.76,.03),(0,0,-.018),pbr((.80,.72,.55),rough=1),bev=.004,par=g);plane(1.0,.74,(0,0,-.001),pic(f'{WK}/{img}',.9),par=g);return e
def v30():
    room_(3.6,2.8,(.1,.1,2.4,1.7));easel(-.10,.62,-8);load('side_table_tall_01',(.62,.02,0),(0,0,12),.92);p=E3(.62,.02,.698,14,.62);G.palette(p);chair(-.80,-.05,150);[G.brush(E3(.50+i*.05,-.10,.71+.012*i,60+i*14,.8),c) for i,c in enumerate(((.55,.05,.05),(.05,.22,.45)))]
    curtain(-1.6,-1.1,1.30,.02,2.95,vel_(),5,1);warm(34,-.8,-1.3,2.3);cam((.26,-2.05,1.50),(.06,.45,.98),31);out('v30')
def v40():
    plinth();top(1.9,.9,.45,.74);k=E3(-.08,.52,.86,-20,1.35);k.rotation_euler=(D(-14),0,D(-20));G.kepi(k);G.medal(E3(.34,.20,.745,-12,1.15),((.42,.03,.03),(.85,.80,.66),(.03,.10,.32)));g=load('garden_gloves_01',(-.26,.14,.745),(0,0,24),1.0);lt=leather((.86,.56,.26))
    for n in g['parts']:
        o=bpy.data.objects[n]
        for q in range(len(o.data.materials)):o.data.materials[q]=lt
        o.modifiers.new('s','SMOOTH').iterations=2
    warm(28);light((-.1,-.3,1.7),(-.2,.2,.75),.25,6,(1,.95,.85));cm((.10,-.78,1.46),(.02,.40,.86),40);out('v40',low=90)
def v60():
    plinth();top(1.9,.9,.45,.74);G.briefcase(E3(-.18,.58,.745,-10,1.25));G.inkwell(E3(.30,.44,.745,-14,1.15));G.pen(E3(.16,.16,.747,-24,1.25));flatp=paper(.26,.36,(-.10,.14,.747),(0,0,10),lines=9,col=(.96,.88,.70));G.books(E3(.38,.24,.747,-12,.72),((.40,.05,.05),(.05,.22,.20)));lampe(.64,.66,.745,9);warm(26);cm((.10,-.78,1.44),(.03,.40,.86),40);out('v60',low=90)
def hooks(x,y,z,n,dx):
    box((n*dx+.14,.03,.12),(x,y,z),wood('dark'),bev=.008);b=brass(.25);[(lathe([(0,0),(.020,0),(.021,.004),(.008,.008),(.008,.040),(0,.042)],b,(x+(i-(n-1)/2)*dx,y-.015,z),(90,0,0)),tube([(x+(i-(n-1)/2)*dx,y-.055,z),(x+(i-(n-1)/2)*dx,y-.060,z-.02),(x+(i-(n-1)/2)*dx,y-.080,z-.02),(x+(i-(n-1)/2)*dx,y-.085,z+.005)],.005,b)) for i in range(n)]
def sjar(x,y,z,c,k):
    """a pantry jar whose label is a drawing, not a word"""
    jar(x,y,z,c,1.35,0);e=empty((x,y-.079,z+.085));P._box((.075,.004,.062),(0,0,0),pbr((.95,.90,.76),rough=.9),bev=.001,par=e);i=INK_()
    if k==0:tube([(-.018,-.004,.012),(-.014,-.004,-.012),(.010,-.004,-.012),(.014,-.004,.012),(-.018,-.004,.012)],.0018,i,e);tube([(.013,-.004,.006),(.022,-.004,.004),(.020,-.004,-.006),(.012,-.004,-.006)],.0016,i,e)
    if k==1:tube([(0,-.004,-.022),(0,-.004,.004)],.0022,i,e);P._cyl(.009,.003,(0,-.003,.012),i,(90,0,0),par=e)
    if k==2:tube([(-.018,-.004,-.010),(-.018,-.004,.010),(.018,-.004,.010),(.018,-.004,-.010),(-.018,-.004,-.010)],.0018,i,e);tube([(-.018,-.004,0),(.018,-.004,0)],.0014,i,e)
def pantry():
    room_(3.0,3.2);tl=P._aged('tilesL',.9,(.80,.90,1.0),0,0,.5,.5,shift=False)
def v36():
    pantry();b=brass(.25);commode(-.62,1.36,0,1.5,.44,.90,3)
    for z in(1.42,1.80):box((1.55,.26,.035),(-.62,1.45,z),wood('oak'),bev=.006);[sjar(-1.20+i*.29,1.42,z+.018,((.05,.12,.32),(.86,.78,.56),(.50,.08,.07))[(i+int(z*10))%3],(i+int(z*10))%3) for i in range(5)]
    [plate_((-.95,1.30,.925+i*.012),(0,0,i*7),.125) for i in range(9)];[plate_((-.62,1.30,.925+i*.012),(0,0,0),.10) for i in range(5)];load('tea_set_01',(-.20,1.30,.925),(0,0,-20),1.1,only=['teapot','cup_small_01'])
    door((.95,1.49,0),0,.78,2.05);hooks(.32,1.47,1.62,3,.11);[key((.32+(i-1)*.11,1.385,1.50),(0,90,90),1.25,brass(.25)) for i in range(3)];tag('47',(.32,1.38,1.50))
    e=load('wooden_stool_01',(-.05,.30,0),(0,0,12),1);H=e['dim'][2];fold(.34,.30,.05,(.93,.90,.82),(-.05,.30,H+.005),10,None,3);tube([(-.18,.14,H+.03),(-.24,.05,H-.12),(-.20,.02,H-.26)],.012,cloth((.93,.90,.82)));put('wooden_broom',.78,1.18,.02,1.45,20);shards(.62,.42,.014,1.2);apr=E3(-1.28,.55,0)
    k=E3(-.38,1.18,.935,0,.62);G.keys(k);tag('50',(-.36,1.12,.95));ceil_lamp(0,.3,3.2,1.2);light((0,.2,2.7),None,.1,40,(1,.84,.6),'POINT');warm(44,-.8,-1.3,2.3);cam((.10,-1.95,1.55),(-.06,.8,1.00),28);out('v36')
def v50():
    pantry();top(2.2,.8,.45,.74);[box((2.2,.26,.035),(0,1.42,z),wood('oak'),bev=.006) for z in(1.12,1.52)];[sjar(-.82+i*.28,1.38,z+.018,((.05,.12,.32),(.86,.78,.56),(.50,.08,.07))[(i+int(z*10))%3],(i+int(z*10))%3) for z in(1.12,1.52) for i in range(7)]
    k=E3(-.06,.30,.745,6,1.15);G.keys(k);load('tea_set_01',(.38,.52,.745),(0,0,-30),1.25,only=['teapot','sugar']);fold(.26,.22,.05,(.93,.90,.82),(-.42,.48,.745),-10,None,3);warm(30);light((0,-.2,2.3),(0,1.3,1.3),.4,22,(1,.88,.68));cm((.08,-.80,1.42),(.0,.48,.90),36);out('v50',low=90)
def v47():
    room_(3,1.2);x0=.0;y=.55;[box((.155,.03,1.6),(-.62+i*.158,y,1.3),wood('oak'),bev=.005) for i in range(9)];hooks(0,y-.02,1.62,3,.215);b=brass(.25)
    for i,(k,m) in enumerate((('3',brass(.25)),('6',steel(.3)),('9',P.iron()))):
        x=(i-1)*.215;key((x,y-.075,1.487),(0,90,90),1.9,m);e=empty((x,y-.085,1.275));P._cyl(.042,.006,(0,0,0),b,(90,0,0),bev=.002,par=e);ring(.036,.0014,(0,-.004,0),INK_(),(90,0,0),par=e);text(k,.050,(0,-.0040,.002),INK_(),(90,0,0),.0006,par=e);P._box((.022,.001,.0028),(0,-.0044,-.025),INK_(),bev=0,par=e);tube([(x,y-.082,1.318),(x,y-.080,1.36),(x,y-.078,1.385)],.0022,cloth((.62,.10,.09)))
        l=empty((x,y-.040,1.135),(0,(-4,3,-2)[i],0));P._box((.178,.004,.115),(0,0,0),pbr((.95,.89,.72),rough=.9),bev=.001,par=l);lathe([(.004,0),(.0075,0),(.0075,.002)],b,(0,-.003,.047),(90,0,0),l,n=16)
    warm(16,-.5,-.8,2.0,(0,.5,1.3));light((.1,-.6,1.5),(0,.5,1.3),.2,3,(1,.95,.88));cm((.0,-.52,1.40),(0,.5,1.315),41);out('v47',low=90)
def bench_(l=1.9):top(l,.9,.45,.74)
def v81():
    reset(800,1000,64,hs=.10);w=wood('oak');plane(4,4,(0,1.45,1.5),wall_() if 0 else P._aged('plastered_wall_02',1.2,(1.0,.93,.80),.03,.15,.5,.9,(.85,.75,.6)),(90,0,0));floorb(4,3.4,.2)
    [box((.155,3.2,.03),(-1.9+.0+i*.158*math.cos(D(38))-0,0.1,.95+i*.158*math.sin(D(38))+.0),wood('blue') if 0 else wood('oak'),(0,-38,0),bev=.005) for i in range(14)];[box((.10,3.2,.14),(x,.1,.90+(x+1.9)*math.tan(D(38))),wood('dark'),(0,-38,0),bev=.01) for x in(-1.2,-.2)]
    window(.50,1.43,1.95,.62,.72,frame=wood('dark'),strength=1.3,cols=2);k=IR();b=brass(.25);X=-.62
    for y in(1.28,-.55):
        h=1.12 if y>0 else .82;[tube([(X-.42,y,.0),(X-.42,y,h-.12),(X-.36,y,h),(X,y,h+.05),(X+.36,y,h),(X+.42,y,h-.12),(X+.42,y,0)],.016,k)];[P._cyl(.008,h-.40,(X-.28+i*.14,y,.40+(h-.40)/2),k) for i in range(5)];P._cyl(.012,.84,(X,y,.40),k,(0,90,0));[lathe([(0,0),(.026,.008),(.030,.026),(.020,.044),(0,.052)],b,(X+q*.42,y,h-.13)) for q in(-1,1)]
    box((.80,1.80,.05),(X,.37,.42),wood('dark'));P._box((.80,1.80,.13),(X,.37,.51),cloth((.93,.89,.80)),bev=.05);quilt(X,.05,.585,.86,1.22,(.52,.12,.10),drop=.18,side=1);pillow((X,1.05,.66),(14,0,4),.58,.34,.13,(.95,.92,.84));fold(.18,.16,.016,(.95,.93,.88),(X+.12,.72,.655),-14,None,1);sp(X+.12,.72,.690,30,.95);tag('2',(X+.14,.70,.70))
    c=load('wooden_stool_01',(.42,1.10,0),(0,0,0),1);H=c['dim'][2];cd=0
    workbox(.42,.18,.015,-16,1.35);hooks(1.05,1.42,1.62,3,.16);P._box((.02,.02,.02),(9,9,9),k);warm(40,-.4,-1.4,2.2,(0,.4,.6));light((.5,1.0,2.2),(.3,.2,.2),.4,12,(.60,.74,1));cam((.40,-2.15,1.62),(-.06,.55,.78),28);out('v81')
def sp(x,y,z,rot,s=1,mt=None):
    """the christening spoon: bowl, drawn stem, a shield on the handle"""
    e=E3(x,y,z,rot,s);m=steel(.22);sheetm(lambda u,v:(lambda a,r:(r*.024*math.cos(a),-.085+r*.036*math.sin(a),.006+.010*r*r-.008))(u*6.2832,v),36,8,m,par=e,th=.0022);tube([(0,-.050,.008),(0,-.03,.011),(0,.02,.012),(0,.070,.008)],.0040,m,e);[lathe([(0,0),(.0065,.001),(.0065,.004),(0,.005)],m,(0,q,.0085),par=e,n=16) for q in(-.044,.052)]
    P._box((.026,.030,.004),(0,.086,.008),m,bev=.0015,par=e);P._box((.017,.020,.0012),(0,.086,.0104),enamel((.05,.13,.42)),bev=.0004,par=e);[P._box((.017,.0028,.0006),(0,.086+q*.006,.0112),brass(.25),bev=0,par=e) for q in(-1,1)];hero(e) if 0 else 0;return e
def workbox(x,y,z,rot=0,s=1,op=1):
    e=E3(x,y,z,rot,s);o,k=wood('oak'),wood('dark');b=brass(.25);w,d,h=.40,.28,.16;t=.016
    for q in(-1,1):box((w,t,h),(0,q*(d/2-t/2),h/2),o,bev=.004,par=e);box((t,d-2*t,h),(q*(w/2-t/2),0,h/2),o,bev=.004,par=e);box((w+.012,.010,.020),(0,q*(d/2+.002),.012),k,bev=.003,par=e)
    P._box((w-.03,d-.03,.006),(0,0,.012),cloth((.60,.14,.12)),bev=0,par=e);P._box((w-.03,.006,.05),(0,.02,.04),o,bev=.001,par=e);[P._box((.022,.022,h*.5),(q*(w/2-.006),-(d/2-.006),h*.5),b,bev=.003,par=e) for q in(-1,1)]
    f=empty((0,d/2,h),(-14,0,0));f.parent=e;box((w,.020,d),(0,.012,d/2),o,bev=.005,par=f);sheetm(lambda u,v:((u-.5)*(w-.05),-.002-.008*(min(1,(1-abs(u*2-1))*8)*min(1,(1-abs(v*2-1))*7))**.5,.025+v*(d-.05)),16,12,cloth((.60,.14,.12)),par=f,th=0)
    P._box((.040,.008,.040),(0,-d/2-.004,h-.030),b,bev=.003,par=e);keyhole((0,-d/2-.009,h-.030),par=e,s=.7)
    for i,(X,c) in enumerate(((-.12,(.05,.13,.42)),(-.03,(.86,.60,.14)),(.07,(.10,.36,.22)))):
        g=empty((X,-.07,.034),(0,90,20*i));g.parent=e;lathe([(0,-.024),(.018,-.024),(.018,-.019),(.010,-.017),(.010,.017),(.018,.019),(.018,.024),(0,.024)],wood('oak'),par=g,n=24);lathe([(.010,-.016),(.0155,-.014),(.0155,.014),(.010,.016)],cloth(c),par=g,n=24)
    return e
def v2():
    plinth();bench_();fold(.40,.34,.016,(.95,.93,.88),(0,.30,.742),-8,None,1);sp(0,.34,.770,-38,2.0);flatcard(0,.02,.744,3,.30,.115);warm(24);light((-.2,-.1,1.4),(0,.3,.76),.12,3,(1,1,1));cm((.03,-.42,1.36),(0,.26,.78),42);out('v2',low=90)
def v4():
    plinth(rg=(.0,.0,2.6,1.7));plate_((.16,.24,.742),(0,0,0),.15) if 0 else 0;bench_();flatcard(0,.20,.744,-4,.30,.40);shards(.36,.48,.748,.9,5);cutlery((-.27,.18,.748),(0,0,-16),'fork',None,1.5);warm(24);cm((.02,-.38,1.42),(0,.24,.76),42);out('v4',low=90)
def v5():plinth();bench_();vat(RED,.70,.50,0,.34,-6).location.z=.742;jcase(0,.34,.758,-12,1.55);warm(24);light((-.1,-.1,1.6),(0,.3,.85),.15,4,(1,.96,.9));cm((.10,-.56,1.44),(0,.36,.86),42);out('v5',low=90)
def v24():
    plinth();bench_();e=flatcard(-.10,.22,.744,172,.24,.32);b=brass(.25);m=empty((.20,.14,.765),(0,0,34),1.5);ring(.055,.006,(0,0,0),b,par=m);P._cyl(.053,.004,(0,0,0),pbr((.80,.92,1),rough=.1,coat=.6),par=m);tube([(0,-.058,0),(0,-.085,0)],.006,b,m);lathe([(0,0),(.010,.002),(.012,.05),(.008,.09),(0,.092)],wood('dark'),(0,-.080,0),(90,0,0),m);jcase(.26,.58,.742,-18,1.15);tag('5',(.24,.50,.84));fold(.18,.13,.010,(.95,.90,.76),(-.36,.50,.742),16,None,2);tag('19',(-.36,.47,.76))
    for i in range(12):P._box((.10-.03*(i%3),.0022,.0006),(-.10,.12+i*.018,.7465),INK_(),(0,0,-8),bev=0)
    warm(26);cm((.06,-.62,1.46),(-.02,.36,.80),40);out('v24',low=90)
def v42():
    plinth();bench_();sp(-.20,.26,.750,40,1.45);p=paper(.22,.30,(.10,.24,.747),(0,0,-8),lines=9,col=(.96,.90,.74));tag('13',(.10,.20,.76));e=E3(.34,.50,.75,14);c=pbr((.62,.44,.20),rough=.9);[P._box((.030,.20,.004),(-.085+i*.0425 if i<5 else 0,0,0),c,bev=0,par=e) for i in range(5)];[P._box((.20,.030,.004),(0,-.085+i*.0425,.0002),c,bev=0,par=e) for i in range(5)]
    k=E3(-.22,.62,.85,-24,1.05);k.rotation_euler=(D(-14),0,D(-24));G.kepi(k);warm(26);cm((.06,-.62,1.46),(.02,.36,.82),40);out('v42',low=90)
def hand(e,x,y,w,h,m,seed=1,th=.0009):
    """a line of joined handwriting that says nothing in any language: words of loops, with tall and hanging letters"""
    R_=random.Random(seed);X=x-w/2
    while X<x+w/2-h:
        n=R_.randint(3,8);st=h*.62;pts=[]
        if X+n*st>x+w/2+h*.6:n=max(2,int((x+w/2-X)/st))
        for k in range(n):
            up=2.1 if R_.random()<.22 else 1;dn=-1.0 if up==1 and R_.random()<.12 else 0;a=h*R_.uniform(.85,1.1)
            for q in range(7):
                t=q/7;Y_=a*(up*max(0,math.sin(math.pi*t))**.8+dn*max(0,-math.sin(2*math.pi*t)));pts.append((X+st*(k+t)+.30*st*math.sin(2*math.pi*t)+.25*Y_,y+Y_,.0024))
        tube(pts,th,m,e);X+=n*st+h*R_.uniform(.9,1.3)
def env(x,y,z,rot,s=1,flip=0,name=1):
    e=E3(x,y,z,rot,s);c=pbr((.94,.87,.70),rough=.9);P._box((.23,.145,.004),(0,0,.002),c,bev=.001,par=e);i=pbr((.05,.08,.24),rough=.9)
    P._box((.030,.038,.001),(.092,.048,.0046),pbr((.58,.12,.10),rough=.8),bev=0,par=e);P._box((.021,.028,.0006),(.092,.048,.0053),pbr((.90,.72,.60),rough=.8),bev=0,par=e);ring(.020,.0010,(.066,.042,.0046),INK_(),par=e)
    if name:
        for t_,z_,p_ in(('Manoir de Varenne',.047,(-.012,-.004,.0046)),('Normandie',.044,(.022,-.046,.0046))):q=text(t_,z_,p_,i,(0,0,2),.0002,font='belleaurore',par=e);q.data.shear=.30;q.data.offset=.0005
        if 0:tube([(-.05,-.050,.0046),(0,-.053,.0046),(.07,-.048,.0046)],.0009,i,e)
    return e
def v7():plinth();bench_();env(0,.28,.744,-9,2.0);G.pen(E3(.10,.02,.747,-14,1.0)) if 0 else 0;G.inkwell(E3(-.30,.58,.745,20,1.0));warm(24);cm((.03,-.42,1.40),(0,.27,.77),42);out('v7',low=90)
def v57():
    pantry();top(2.2,.8,.45,.74);[box((2.2,.26,.035),(0,1.42,z),wood('oak'),bev=.006) for z in(1.20,)];[sjar(-.70+i*.28,1.38,1.218,((.05,.12,.32),(.86,.78,.56),(.50,.08,.07))[i%3],i%3) for i in range(6)]
    fold(.52,.40,.045,(.93,.90,.82),(-.02,.42,.742),-6,None,2);env(-.20,.28,.80,186,1.25)
    for i in range(3):
        e=E3(.20+i*.03,.34+i*.035,.795+i*.004,-10-i*12,1.25);P._box((.20,.13,.003),(0,0,0),pbr((.62,.76,.86),rough=.9),bev=0,par=e);P._box((.18,.022,.001),(0,.046,.002),pbr((.10,.18,.42),rough=.9),bev=0,par=e);[P._box((.15,.004,.0008),(0,.018-j*.018,.002),INK_(),bev=0,par=e) for j in range(4)]
    tag('8',(.24,.32,.81));warm(30);light((0,-.2,2.3),(0,1.3,1.1),.4,18,(1,.88,.68));cm((.06,-.74,1.46),(.0,.46,.86),37);out('v57',low=90)
def bundle(x,y,z,rot,n,par=None,s=1):
    e=E3(x,y,z,rot,s);e.parent=par;random.seed(n)
    for i in range(n):
        q=empty((random.uniform(-.004,.004),random.uniform(-.004,.004),i*.0085),(0,0,random.uniform(-3,3)));q.parent=e;P._box((.23,.145,.007),(0,0,.004),pbr((.94-.05*(i%2),.87-.05*(i%2),.70),rough=.9),bev=.001,par=q)
    f=env(0,0,n*.0085,1,1);f.parent=e;r=cloth((.62,.10,.09));P._box((.012,.150,n*.0085+.010),(-.055,0,n*.0085/2+.002),r,bev=.001,par=e);tube([(-.055,0,n*.0085+.008),(-.085,.022,n*.0085+.018),(-.10,.004,n*.0085+.010),(-.055,0,n*.0085+.008),(-.030,.024,n*.0085+.018),(-.018,.004,n*.0085+.010),(-.055,0,n*.0085+.008)],.0035,r,e);return e
def v68():
    room_(3.4,2.6,(.0,.0,2.6,1.9));G.briefcase(E3(-.30,.42,.075,16,1.65));o=lib.sc.objects;bundle(.16,.12,.013,-14,8,None,1.35);bundle(.42,.42,.013,22,7,None,1.35);[env(x,y,.014+i*.002,r,1.2) for i,(x,y,r) in enumerate(((-.22,-.06,28),(-.46,.10,-16)))]
    for i,(x,y,r) in enumerate(((.02,-.26,8),(.24,-.20,-18))):
        paper(.24,.17,(x,y,.014+i*.002),(0,0,r),lines=5,col=(.80,.90,.80))
    chair(.10,1.05,0) if 0 else chair(-.86,.92,20);warm(34,-.7,-1.2,2.2,(0,.2,.1));cam((.14,-1.42,1.36),(.0,.20,.16),33);out('v68')
def v65():
    plinth();bench_();jcase(-.04,.40,.742,10,1.55,0,0);flatcard(.30,.16,.745,14,.16,.11);G.pen(E3(-.28,.12,.747,-18,1.1));lampe(-.52,.66,.742,9);standf(.52,.66,.745) if 0 else 0;warm(25);cm((.12,-.60,1.42),(0,.36,.84),40);out('v65',low=90)
def v98():
    reset(800,1000,72,hs=.10);plane(5,4,(0,.10,1.6),P._aged('plastered_wall_02',1.2,(1.0,.93,.80),.03,.15,.5,.9,(.85,.75,.6)),(90,0,0));floorb(3,2.4,-1.0);door((.42,.06,0),0,.82,2.05,-1);n=enamel((.02,.08,.26));P._box((.15,.012,.11),(.42,-.012,1.66),n,bev=.003);text('72',.085,(.42,-.020,1.66),pbr((.95,.88,.68),rough=.6),(90,0,0),.0008)
    t=load('vintage_telephone_wall_clock',(-.52,.02,1.42),(0,0,0),1.15,ground=False);v=cloth((.06,.16,.62));tube([(.105,-.055,1.02),(.10,-.075,1.00),(.112,-.080,.965),(.095,-.078,.93),(.108,-.082,.89),(.090,-.080,.86),(.10,-.083,.82)],.0055,v);[tube([(.10,-.083,.82),(.10+q*.008,-.085,.80),(.10+q*.016,-.085,.775)],.0022,v) for q in(-1,0,1)]
    box((3,.03,.16),(-.9,.08,.08),wood('dark'),bev=.01);b=brass(.25);P._cyl(.062,.012,(-.52,-.112,1.527),b,(90,0,0),bev=.003);[P._box((.074-.016*abs(i),.002,.005),(-.52,-.1185,1.527+i*.016),INK_(),bev=0) for i in range(-2,3)];light((-.7,-1.0,2.3),(0,0,1.3),.3,22,(1,.84,.62));light((.9,-.8,1.4),(0,0,1.3),.4,9,(.55,.68,1));cm((.10,-1.75,1.50),(-.06,0,1.22),36);out('v98')
def v93():
    plinth();bench_();W=wood('dark');e=E3(0,.34,.742,-6,1.0);P._box((.70,.50,.018),(0,0,.009),cloth((.08,.22,.24)),bev=.006,par=e)
    for q in(-1,1):sheetm(lambda u,v,q=q:(q*(.006+u*.325),(v-.5)*.47,.034+.014*math.sin(math.pi*u)**.8*(1-.3*u)-.012*u),20,10,pbr((.95,.91,.80),rough=.95),par=e,th=.006)
    m=pic(f'{WK}/sketch.png',1);bm_=mk(lambda bm:[bm.faces.new([bm.verts.new((.018+.295*(i+a)/12,(j_-.5)*.43,.0385+.014*math.sin(math.pi*(.018+.295*(i+a)/12)/.325)**.8*(1-.3*(i+a)/12)-.012*(i+a)/12)) for a,j_ in((0,0),(1,0),(1,1),(0,1))]) for i in range(12)],m,(0,0,0),(0,0,0),e,False)
    me=bm_.data;uv=me.uv_layers.new()
    for f in me.polygons:
        for li in f.loop_indices:c=me.vertices[me.loops[li].vertex_index].co;uv.data[li].uv=((c.x-.018)/.295,c.y/.43+.5)
    q=pbr((.45,.38,.34),rough=1);[tube([(-.27+.02*i,.12-.05*i,.050),(-.20+.02*i,.15-.05*i,.052),(-.10,.13-.05*i,.050)],.0012,q,e) for i in range(3)];[lathe([(.012,j*.028),(.012,j*.028+.001)],steel(.3),(0,-.21,.045),par=e,n=8) for j in()]
    G.pencil(E3(-.20,.04,.80,24,1.15),(.62,.10,.06));warm(24);light((.1,0,1.6),(.12,.34,.8),.2,5,(1,.97,.92));cm((.10,-.44,1.50),(.05,.32,.77),42);out('v93',low=90)
def v89():
    reset(800,1000,64,hs=.08);w,d=wood('oak'),wood('dark');wp=aged('wpM2',.7,(1.0,1.04,.80),0,0,.6,.85,shift=False);plane(5,6,(0,2.6,2.5),wp,(90,0,0));plane(6,6,(-1.05,0,2.5),wp,(90,0,90));floorb(4,2.4,-.8);b=brass(.25)
    for i in range(12):box((1.35,.30,.045),(-.36,.35+i*.26,.18+i*.18),w,bev=.012);box((1.32,.03,.17),(-.36,.36+i*.26-.13,.09+i*.18),d,bev=.004);P._box((.70,.31,.012),(-.36,.345+i*.26,.21+i*.18),cloth((.52,.06,.08)),bev=.003);P._cyl(.008,.74,(-.36,.35+i*.26+.125,.225+i*.18),b,(0,90,0))
    for i in range(14):lathe([(.020,0),(.026,.03),(.014,.07),(.018,.20),(.026,.32),(.014,.46),(.012,.62),(.022,.66),(.022,.70)],d,(.36,.30+i*.23,.16+i*.159),n=20)
    e=empty((.36,1.80,2.05),(34.6,0,0));box((.075,3.9,.06),(0,0,0),w,bev=.02,par=e);box((.13,.13,1.25),(.36,.10,.62),d,bev=.015);lathe([(0,0),(.05,0),(.055,.02),(.03,.04),(.07,.10),(.06,.16),(0,.18)],b,(.36,.10,1.25));g=load('garden_gloves_01',(.36,.42,1.17),(-34,0,80),.95);lt=leather((.86,.56,.26))
    for n in g['parts']:
        o=bpy.data.objects[n]
        for q in range(len(o.data.materials)):o.data.materials[q]=lt
        o.modifiers.new('s','SMOOTH').iterations=2
    frame(-1.03+.0,1.2,2.2,.6,.45,r=90) if 0 else 0;window(-.36,2.58,3.1,.8,.9,frame=d,strength=1.3,cols=2);warm(60,-.4,-1.4,2.4,(-.1,1,1.2));cam((.30,-2.35,1.55),(-.10,1.0,1.30),29);out('v89')
def v77():
    room_(4.4,4.6);lathe([(0,0),(.30,0),(.32,-.02),(.24,-.03),(.22,-.05),(.10,-.06),(0,-.06)],pbr((.86,.80,.68),rough=.9),(0,0,3.19));e=lustre(0,0,2.30,1.0);[ring(.018,.005,(0,0,2.79+i*.030),brass(.25),(90,0,90*(i%2))) for i in range(12)]
    o=gem(.050,(.10,-.40,2.255),(100,8,10),dia());hero(o);[light((.46*math.cos(a),.46*math.sin(a),2.62),None,.05,9,(1,.80,.55),'POINT') for a in(0,1.6,3.2,4.7)];light((.2,-1.4,1.6),(0,0,2.3),.3,26,(1,.92,.80));light((-1.4,-.8,1.8),(0,0,2.3),.4,14,(.58,.70,1));cam((.22,-1.55,1.72),(.03,0,2.36),42);out('v77',low=120)
def hall(day=0):
    room_(3.6,3.4,(.0,-.1,1.3,2.6));k=wood('dark');Y=1.68
    for q in(-1,1):door((q*.43,Y-.02,0),0,.80,2.25,-q,glass=1,frame=0);window(q*.43,Y-.03,1.62,.54,.92,frame=k,strength=1.3,cols=1,img='dawn')
    [box((.12,.12,2.4),(q*.93,Y-.02,1.2),k,bev=.012) for q in(-1,1)];box((2.0,.12,.14),(0,Y-.02,2.38),k,bev=.012)
def v70():
    hall();b=brass(.25);hooks(-1.32,1.67,1.70,2,.22);coat(-1.32,1.64,1.68);suitcase((-1.05,.86,.0),(.46,.17,.33),HAV,14,1,1);load('ClassicConsole_01',(1.32,1.30,0),(0,0,0),.72);lampe(1.32,1.36,.70,12)
    for x,z in((.32,1.30),(.52,1.265)):
        P._box((.052,.01,.066),(x,1.60,z),pbr((1,.60,.10),rough=.9,emit=.45,ecol=(1,.60,.10)),bev=0);[P._box((.062,.014,.010),(x,1.598,z+q*.036),wood('dark'),bev=0) for q in(-1,1)];[P._box((.007,.014,.07),(x+q*.028,1.598,z),wood('dark'),bev=0) for q in(-1,1)]
    lustre(0,.2,2.45,.75);light((0,.2,2.5),None,.1,40,(1,.82,.56),'POINT');warm(50,-.8,-1.4,2.3);cam((.14,-2.35,1.52),(-.04,.8,1.16),29);out('v70')
def v71():
    dining();[setting(x,y,r,nap=0) for x,y,r in((0,-.62,0),)];jcase(.02,.85,.757,0,1.1,1);bundle(-.02,.20,.757,8,9,None,1.1);chair(0,-1.25,180);cam((.35,-3.05,1.85),(.0,.6,1.02),29);out('v71')
def gate(x):
    st=P._aged('plastered_wall_02',.7,(.80,.76,.68),.12,.3,.6,.9,(.8,.7,.6));[P._box((.50,.50,.30),(x,0,.15+i*.31),st,bev=.03) for i in range(8)];P._box((.66,.66,.12),(x,0,2.52),st,bev=.03);sheetm(lambda u,v:(x+(u-.5)*.70,(v-.5)*.70,2.60+.14*math.sin(math.pi*u)*math.sin(math.pi*v)),12,12,SNOW(),th=.05)
def v1():
    """the manor at the end of its drive, seen through the open gates"""
    reset(800,1000,64,hs=.10);s=SNOW();sheetm(lambda u,v:(lambda x,y:(x,y,.0+.05*nz(x*1.2,y*1.2)+min(.5,max(0,abs(x)-1.3)*.16)))((u-.5)*50,-6+v*46),180,180,s,th=0);k=IR();b=brass(.25);st=P._aged('plastered_wall_02',1.2,(.92,.84,.70),.04,.2,.6,.9,(.8,.7,.6));sl=pbr((.07,.11,.20),rough=.8);W=WARM(1.0);B=P._box;rk=P._aged('plastered_wall_02',.6,(.70,.66,.58),.2,.3,.6,.9);dn=pbr((.03,.06,.13),rough=.4);Y=20
    def body(x,w,d,h,n,rh,f=0):
        B((w,d,h),(x,Y+f,h/2+.3),st,bev=.02);B((w+.3,d+.3,.18),(x,Y+f,h+.35),rk,bev=.03);B((w+.1,d+.1,.4),(x,Y+f,.3),rk,bev=.03)
        def roof(bm):
            a=[bm.verts.new((x+q*(w/2+.12),Y+f+r*(d/2+.12),h+.42)) for q,r in((-1,-1),(1,-1),(1,1),(-1,1))];c=[bm.verts.new((x+q*(w/2-rh*.42),Y+f+r*(d/2-rh*.42),h+.42+rh)) for q,r in((-1,-1),(1,-1),(1,1),(-1,1))];[bm.faces.new((a[i],a[(i+1)%4],c[(i+1)%4],c[i])) for i in range(4)];bm.faces.new(c)
        mk(roof,sl,(0,0,0),(0,0,0),None,False);B((w-rh*.7,d-rh*.7,.16),(x,Y+f,h+.48+rh),s,bev=.06)
        for fl in range(int(h//2)):
            for i in range(n):
                X=x-w/2+(i+.5)*w/n;Z=1.45+fl*2.1;L_=(i*3+fl*5+int(x*2))%4!=1;fy=Y+f-d/2
                if fl==0 and x==0 and i==n//2:continue
                B((.74,.05,1.25),(X,fy-.02,Z),W if L_ else dn,bev=0);[B((.09,.10,1.40),(X+q*.40,fy-.04,Z),rk,bev=.01) for q in(-1,1)];B((1.0,.14,.12),(X,fy-.05,Z-.70),rk,bev=.02);B((1.0,.12,.14),(X,fy-.05,Z+.72),rk,bev=.02);[B((.045,.08,1.25),(X,fy-.05,Z),k,bev=0),B((.74,.08,.045),(X,fy-.05,Z+.12),k,bev=0)];sheetm(lambda u,v:(X+(u-.5)*1.0,fy-.14+v*.16,Z-.63+.06*math.sin(math.pi*u)),10,3,s,th=.03)
        for i in range(max(1,n-1)):
            X=x-w/2+(i+1)*w/n;B((.70,.5,.95),(X,Y+f-d/2+.35,h+.95),st,bev=.02);B((.46,.05,.62),(X,Y+f-d/2+.08,h+.95),W if i%2==0 else dn,bev=0);B((.04,.07,.62),(X,Y+f-d/2+.07,h+.95),k,bev=0);B((.86,.62,.12),(X,Y+f-d/2+.32,h+1.46),s,bev=.05)
    body(-5.2,3.4,4.4,4.4,2,1.9,-.6);body(5.2,3.4,4.4,4.4,2,1.9,-.6);body(0,7.2,4,4.6,5,1.7)
    for x in(-2.4,2.4):B((.8,.7,1.9),(x,Y+.4,7.0),rk,bev=.03);B((.95,.85,.14),(x,Y+.4,7.95),rk,bev=.03);B((.9,.8,.10),(x,Y+.4,8.05),s,bev=.04)
    fy=Y-2.0;[box((.16,.06,2.1),(-.40+i*.16,fy-.05,1.45),wood('oak'),bev=.01) for i in range(6)];[B((.16,.20,2.4),(q*.62,fy-.06,1.5),rk,bev=.02) for q in(-1,1)];B((1.6,.35,.22),(0,fy-.1,2.75),rk,bev=.03);[B((2.0+j*.5,.5,.16),(0,fy-.35-j*.35,.38-j*.14),rk,bev=.03) for j in range(3)]
    for q in(-1,1):
        gate(q*1.75);g=empty((q*1.50,0,0),(0,0,q*-62));
        for i in range(9):P._cyl(.017,2.0+.25*math.sin(i/8*math.pi/2),(-q*(.10+i*.145),0,1.12+.125*math.sin(i/8*math.pi/2)),k,par=g);lathe([(0,0),(.030,.01),(.020,.04),(0,.13)],b,(-q*(.10+i*.145),0,2.10+.25*math.sin(i/8*math.pi/2)),par=g,n=12)
        for z in(.22,1.05,1.85):B((1.34,.03,.05),(-q*.68,0,z),k,bev=.006,par=g)
        load('Lantern_01',(q*1.75,-.05,2.70),(0,0,20),1.6,mat=pbr((.62,.34,.07),.55,.38));flame((q*1.75,-.05,2.87),1.5,20);[B((.22,.42,1.5-.0*i),(q*(2.25+i*.52),.02,.75),rk,bev=.03) for i in range(0)];[B((.50,.36,.30),(q*(2.28+i*.52),.02,.15+j*.31),rk,bev=.03) for i in range(7) for j in range(5)];sheetm(lambda u,v:(q*(2.0+u*3.8),-.22+v*.5,1.60+.06*math.sin(u*30)*.4+.05*math.sin(math.pi*v)),40,4,s,th=.06)
    for q in(-1,1):tube([(q*.36-.0,-6,.03),(q*.36,2,.045),(q*.40,10,.05),(q*.40,17,.05)],.055,pbr((.40,.52,.78),rough=1))
    light((-9,6,16),(0,18,3),4,7000,(.60,.74,1));light((3,-5,5),(0,0,1.2),1,170,(.80,.86,1));light((0,12,2.2),(0,18,2.4),1.5,420,(1,.80,.50));cam((.0,-5.2,1.75),(0,10,3.55),35);back_('night.png',80,zoom=1.05,dy=.05);out('v1',low=60)
# ---- wrong turns
def still_(n,f,c=((.10,-.60,1.42),(0,.36,.84),40)):plinth();bench_();f();warm(25);cm(*c);out(n,low=90)
def v25():still_('v25',lambda:(jcase(.12,.30,.742,-14,1.2),G.stetho(E3(-.24,.34,.745,40,1.0))))
def v35():still_('v35',lambda:(jcase(.18,.48,.742,-14,1.1),paper(.30,.22,(-.16,.22,.747),(0,0,10),col=(.96,.91,.78)),jc2(-.16,.22,.750,10),G.pencil(E3(.12,.10,.75,-24,1.1),(.62,.10,.06))))
def jc2(x,y,z,r):
    e=E3(x,y,z,r);k=INK_();[tube([(a*.09,b*.03-.035,0) for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],.0016,k,e),tube([(-.09,-.005,0),(-.075,.075,0),(.075,.075,0),(.09,-.005,0)],.0016,k,e)];tube([(-.03,-.035,0),(-.03,-.022,0),(.03,-.022,0),(.03,-.035,0)],.0012,k,e)
def v45():still_('v45',lambda:(jcase(.16,.30,.742,16,1.2),G.medal(E3(-.24,.30,.745,20,1.3),((.42,.03,.03),(.85,.80,.66),(.03,.10,.32)))))
def v85():still_('v85',lambda:(jcase(.20,.48,.742,16,1.1),G.fan(E3(-.12,.12,.745,8,.85))))
def v82():still_('v82',lambda:(sp(.10,.10,.752,64,1.6),G.pearls(E3(-.02,.50,.745,8,.95))))
def v87():still_('v87',lambda:(env(.08,.18,.744,-14,1.5),G.fan(E3(-.16,.42,.745,24,.75))))
def v64():still_('v64',lambda:(flatcard(-.10,.22,.744,8,.24,.32),[P._box((.10-.03*(i%3),.0022,.0006),(-.10,.32-i*.018,.7465),INK_(),(0,0,8),bev=0) for i in range(12)],plate_((.22,.56,.742),(0,0,0),.15),cutlery((.44,.50,.745),(0,0,-10),'fork',None,1.3)))
def v74():still_('v74',lambda:(G.kepi(kp()),))
def kp():k=E3(0,.36,.86,20,1.5);k.rotation_euler=(D(-14),0,D(20));return k
def v75():
    reset(800,1000,64,hs=.06);st=P._aged('plastered_wall_02',.8,(.62,.62,.60),.18,.3,.6,.9);random.seed(4);[P._box((.52,.20,.27),(-1.9+i*.55+(j%2)*.27,1.5,.14+j*.29),st,bev=.03) for i in range(8) for j in range(9)];[P._box((.60,.60,.06),(-1.8+i*.62,-1.4+j*.62,-.03),st,bev=.02) for i in range(7) for j in range(5)]
    for i in range(7):P._box((1.0,.32,.20),(-.95,1.2-i*.28,1.35-i*.20),st,bev=.02)
    c=pbr((.035,.045,.065),rough=.5);[P._box((random.uniform(.10,.18),)*3,(.85+random.gauss(0,.24),.95+random.gauss(0,.16),.08+max(0,.42-abs(random.gauss(0,.24)))*random.random()),c,[random.uniform(0,90) for _ in range(3)],bev=.03) for _ in range(90)]
    put('wooden_crate_01',.10,1.05,0,.62,8);put('wooden_bucket_01',.28,.40,0,.32);lan(.10,1.0,.36,1.5);light((-.5,-1.4,2.2),(0,.6,.6),.4,50,(1,.84,.60));light((.8,-1,1.6),(.3,.8,.4),.4,14,(.58,.70,1));cam((.20,-2.15,1.52),(.02,.6,.72),29);out('v75')
def v78():
    room_(3.6,3.0,(.0,.0,2.4,1.8));w=wood('oak');k=wood('dark');Y=1.36
    for c in(-.98,0,.98):
        for q in(-1,1):box((.06,.30,2.7),(c+q*.47,Y,1.35),k,bev=.008)
        for j in range(8):z=.12+j*.355;box((.90,.29,.035),(c,Y,z),w,bev=.005);tomes(c-.43,c+.43,Y-.02,z+.02,int(c*10)+j*3+40,.26) if j<7 else 0
        box((1.04,.36,.12),(c,Y,2.74),k,bev=.012)
    l=load('wooden_ladder_02',(0,0,0));f=2.5/max(l['dim']);l.scale=(f,)*3;l.location=(.60,.95,0);l.rotation_euler=(D(-12),0,D(4));teal(load('ArmChair_01',(-.80,.35,0),(0,0,38),.95),(.30,.78,.80));lustre(0,.2,2.45,.7);light((0,.2,2.4),None,.1,30,(1,.82,.56),'POINT');warm(50,-.8,-1.4,2.3);cam((.22,-2.15,1.52),(-.02,.6,1.12),29);out('v78')
P.adopt(globals())
if __name__=='__main__':globals()[ARGS[0]]()
