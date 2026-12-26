"""The midnight rendezvous: every card, in the materials of the approved living room"""
import sys;ARGS=sys.argv[1:];sys.argv=['x','none']
import salon as SA
from salon import *
import stills,rooms,lib
from stills import S,velvet,mag,candle,drums,bowler,specs,bag,cog,T_
from rooms import books,clock,cup,C as _c
from lib import *
WK='/home/user/enquetes/work'
def cm(a,b,l=50):cam(a,b,l)
def oak():return aged('wood_table_worn',.6,(1.9,1.35,.95),.06,.35,.8,.45,(.72,.48,.28),coat=.15)
def dark():return aged('dark_wood',.6,(1.0,.80,.62),.08,.35,.8,.5,(.7,.48,.28),coat=.15,sat=.8)
def vel_():
    v=aged('velour_velvet',.4,(.50,.045,.07),0,0,.7,.85);v.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.25;return v
def mroom(w=4.2,d=3.0,rg=None,wall='wpM2',tint=(1.0,1.04,.80),img='salonrug.png'):
    reset(800,1000,64,hs=.07);wd,dk=oak(),dark();rooms.wal=lambda:dk;room(w,d,3.2,pbr((.01,.006,.004)),aged(wall,.7,tint,0,0,.6,.85,shift=False),wd,wh=1.05,trim=dk,ceil=(.55,.50,.42))
    parquet(w,d,aged('dark_wood',.62,(2.3,1.85,1.3),.40,.3,.8,.34,(.8,.55,.3),coat=.18,sat=.62,rot=90),L=.42,B=.084)
    if rg:
        x,y,a,b=rg;m=pic(f'{WK}/{img}',.95);m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.1;box((a,b,.010),(x,y,.005),pbr((.10,.02,.04) if 'salon' in img else (.02,.08,.06),rough=1),bev=.003);plane(a-.004,b-.004,(x,y,.0107),m)
    return wd,dk
def rod(x0,x1,y,z=2.98):
    br=brass(.3);cyl(.018,x1-x0,((x0+x1)/2,y,z),br,(0,90,0));[ball(.035,(x,y,z),br) for x in(x0,x1)]
def frame(cx,y,z,w,h,img='land.png',r=0):
    g=empty((cx,y,z),(90,r,0));m=pic(f'{WK}/{img}',.9);plane(w,h,(0,0,.012),m,par=g);b=brass(.35);w2=dark()
    for s in(-1,1):
        box((w+.15,.075,.05),(0,s*(h/2+.035),.02),w2,bev=.012,par=g);box((.075,h+.0,.05),(s*(w/2+.035),0,.02),w2,bev=.012,par=g);box((w+.012,.012,.03),(0,s*(h/2+.002),.034),b,bev=.003,par=g);box((.012,h,.03),(s*(w/2+.002),0,.034),b,bev=.003,par=g)
def shade_dial(c,s,y):
    """a brass plate over the clock's arch: the name of the house, no moon"""
    b=pbr((.80,.52,.16),rough=.5);k=pbr((.06,.03,.02),rough=.6);z0,r,zd,rd=1.900,.137,1.735,.166;P=[]
    for i in range(61):
        a=math.pi*(i/60*1.3-.15);x,z=r*math.cos(a),z0+r*math.sin(a)
        if math.hypot(x,z-zd)>rd:P.append((x,z))
    a0=math.atan2(P[-1][1]-zd,P[-1][0]);a1=math.atan2(P[0][1]-zd,P[0][0]);P+=[(rd*math.cos(a0+(a1-a0)*i/24),zd+rd*math.sin(a0+(a1-a0)*i/24)) for i in range(1,24)]
    mk(lambda bm:bm.faces.new([bm.verts.new((x*s+c,y,z*s)) for x,z in P]),b,(0,0,0),(0,0,0),None);text('VARENNE',.036*s,(c,y-.004,1.957*s),k,(90,0,0),.0004);[box((.10*s,.002,.0025),(c,y-.002,(1.957+q*.027)*s),k,bev=0) for q in(-1,1)]
def fork(x,y,rot,s=1):
    e=empty((x,y,.012),(0,0,rot),s);m=steel(.22);cyl(.0055,.13,(0,-.075,0),m,(90,0,0),r2=.0035,par=e);box((.026,.026,.004),(0,.002,0),m,bev=.0018,par=e);[box((.0040,.050,.0035),((k-1.5)*.0072,.038,0),m,bev=.0012,par=e) for k in range(4)]
def knife(x,y,rot,s=1):
    e=empty((x,y,.012),(0,0,rot),s);m=steel(.22);cyl(.0070,.095,(0,-.060,0),m,(90,0,0),r2=.0055,par=e);box((.019,.125,.003),(.002,.048,0),m,bev=.0014,par=e)
RED,GRN,BLU,CRM=(.30,.03,.06),(.016,.065,.038),(.010,.045,.130),(.72,.64,.48)
def coat(cx,y,top):
    '''a long empty overcoat on its peg: collar, lapels, buttons, sleeves hanging straight'''
    c=pbr((.010,.020,.048),rough=.95);l=pbr((.005,.010,.026),rough=.95);b=pbr((.85,.55,.18),rough=.4);U,V=60,50
    def W(v):return .070+.135*min(1,v/.10)**.5*(1 if v<.10 else 1)+.045*max(0,v-.45)
    def f(bm):
        g=[]
        for j in range(V+1):
            v=j/V;w=W(v);r=[]
            for i in range(U+1):
                u=i/U*2-1;h=.055*(1-u*u)**.5+(.012*v*math.sin(u*9+.6)*(1-abs(u)**4) if v>.35 else 0);r.append(bm.verts.new((cx+u*w,y-h,top-.05-v*1.02-.018*(u*u if v<.2 else 0)+.010*math.sin(u*9)*(v>.98))))
            g.append(r)
        for a,q in zip(g,g[1:]):
            for i in range(U):bm.faces.new((a[i],a[i+1],q[i+1],q[i]))
    mk(f,c,(0,0,0),(0,0,0),None)
    for s in(-1,1):
        def sl(bm,s=s):
            P=[(.156,-.075,.030),(.178,-.088,.040),(.194,-.115,.048),(.203,-.160,.050),(.208,-.30,.050),(.214,-.50,.049),(.220,-.70,.047)];g=[]
            for x,z,r in P:g.append([bm.verts.new((cx+s*x+r*math.cos(a),y-.016+.9*r*math.sin(a),top+z)) for a in [math.pi*k/12 for k in range(24)]])
            for a,q in zip(g,g[1:]):
                for k in range(24):bm.faces.new((a[k],a[(k+1)%24],q[(k+1)%24],q[k]))
            bm.faces.new(g[0]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        mk(sl,c,(0,0,0),(0,0,0),None);cyl(.052,.055,(cx+s*.220,y-.022,top-.69),l,(0,-s*3,0),bev=.004);ball(.007,(cx+s*.205,y-.076,top-.69),b)
        mk(lambda bm:bm.faces.new([bm.verts.new((cx+s*a,y-d,top-z)) for a,d,z in((.0,.066,.40),(.100,.064,.20),(.078,.064,.165),(.098,.064,.135),(.055,.060,.045),(.022,.060,.06))]),l,(0,0,0),(0,0,0),None).modifiers.new('s','SOLIDIFY').thickness=.006
        box((.105,.012,.050),(cx+s*.115,y-.052,top-.66),l,(0,s*3,0),bev=.004)
    box((.004,.004,.60),(cx+.012,y-.070,top-.74),l,bev=0);[ball(.011,(cx-.022,y-.066,top-.46-k*.105),b) for k in range(4)];cyl(.055,.05,(cx,y-.02,top-.045),l,bev=.008);ring(.020,.0035,(cx,y-.02,top+.005),b,(90,0,0))
def vat(col,w,d,x,y,rot=6):
    e=velvet(col,w,d,rot=rot,cloth='velour_velvet' if col==RED else 'plain',trim=(.62,.10,.08) if col==CRM else None);e.location=(x,y,0);return e
def clearcase(x,y,z,w,h):
    b=pbr((.80,.50,.14),rough=.35,emit=.10,ecol=(1,.62,.16));q=w/2;o=[]
    for a in(-1,1):
        for c in(-1,1):o.append(box((.011,.011,h),(x+a*q,y+c*q,z+h/2),b,bev=.002))
        for t in(z+.006,z+h):o+=[box((w+.011,.011,.011),(x,y+a*q,t),b,bev=.002),box((.011,w+.011,.011),(x+a*q,y,t),b,bev=.002)]
    o.append(box((.045,.012,.05),(x,y-q-.008,z+.04),b,bev=.003));k=pbr((.02,.015,.02));cyl(.006,.004,(x,y-q-.016,z+.045),k,(90,0,0));box((.005,.004,.016),(x,y-q-.016,z+.034),k,bev=0);hero(*o)
# ---- cards
def m1():
    S('tabletop',1.7);vat(RED,.62,.42,.03,-.05,-5);bowler((-.02,.08,.012),1.22);paper(.20,.12,(.10,-.165,.016),(0,0,-10),col=(1,.96,.86));text('Minuit',.052,(.10,-.165,.0178),pbr((.03,.02,.05)),(0,0,-10),.0002)
    key((-.13,-.18,.022),(0,0,32),1.25,pbr((1,.66,.12),rough=.7,emit=.8,ecol=(1,.60,.10)));load('Lantern_01',(-.30,.15,0),s=1.35);flame((-.30,.15,.145),1.4,2.5);window(.03,1.2,.62,1.05,1.2,frame=dark(),cols=3)
    v=vel_();curtain(-.80,-.42,1.02,-.02,1.5,v,4,1);curtain(.48,.86,1.02,-.02,1.5,v,4,2);light((.1,-.4,1.2),(.03,.02,.05),.25,6,(1,.94,.85));cm((0,-.95,.52),(0,.12,.17),42);out('m1')
def m7():S('tabletop',1.2);vat(RED,.46,.34,0,0,7);key((.022,0,.03),(0,0,26),1.8,brass(.18));cm((0,-.36,.40),(0,0,0),49);out('m7',low=70)
def m5():S('tabletop',1.2);vat(BLU,.46,.34,0,0,-7);key((.018,0,.03),(0,0,-22),1.8,steel(.18));light((.1,-.3,.6),(0,0,.02),.15,3,(1,1,1));cm((0,-.36,.40),(0,0,0),49);out('m5',low=70)
def m11():
    S('tabletop',1.3);vat(GRN,.40,.33,.01,-.03,3);paper(.24,.15,(0,-.02,.014),(0,0,-7),col=(1,.98,.90));candle((-.155,.185,0),.95,.05,0)
    cm((0,-.3,.46),(0,0,0),50);out('m11')
def m35():
    S('tabletop',1.3);l=aged('brown_leather',.3,(.30,.62,.52),0,.2,.4,.7,sat=.9);box((.37,.27,.008),(-.015,-.03,.004),l,(0,0,-7),bev=.002);g=empty((-.015,-.03,.009),(0,0,-7))
    for a in(-1,1):
        for b in(-1,1):box((.034,.034,.004),(a*.166,b*.117,0),brass(.3),bev=.001,par=g)
    paper(.24,.15,(-.02,-.03,.011),(0,0,-7),col=(1,.86,.60));candle((.125,.15,0),.9,.045,1.8)
    e=empty((-.12,.150,.010),(0,0,24));cyl(.0055,.13,(0,0,0),pbr((.35,.05,.05),rough=.4),(0,90,0),r2=.004,par=e);cyl(.006,.018,(.072,0,0),brass(),(0,90,0),par=e);cyl(.0045,.026,(.093,0,0),steel(.2),(0,90,0),r2=.0006,par=e);cm((0,-.3,.46),(0,0,0),50);out('m35')
def m15():
    mroom(4,2.4,(0,-.25,2.2,1.35));load('GothicCommode_01',(0,.82,0),s=1);hero(load('Lantern_01',(-.33,.82,1.212),(0,0,15),1.15));flame((-.33,.82,1.33),1.4,3);load('brass_vase_03',(.31,.82,1.212),s=.95);cyl(.016,.006,(0,.522,1.03),brass(),(90,0,0));box((.005,.006,.016),(0,.518,1.027),pbr((.01,.01,.01)),bev=0)
    frame(.02,1.18,1.87,.72,.50);v=vel_();curtain(-1.32,-.80,1.08,.02,2.95,v,5,1);curtain(.86,1.38,1.08,.02,2.95,v,5,2)
    light((-.9,-.7,2.2),(0,.7,1.0),.5,42,(1,.84,.64));light((1.3,-.5,1.9),(0,.7,1),.6,20,(.5,.62,1));light((0,-.6,2.6),(0,.9,1.8),.4,18,(1,.9,.75));cm((.22,-1.95,1.60),(0,.6,1.04),38);out('m15',low=90)
def m20():
    mroom(4.2,3.0,(.0,.0,2.6,1.7));load('side_table_tall_01',(0,0,0),s=1.3);z=.99;hero(box((.23,.23,.05),(0,0,z+.028),tex('velour_velvet',.2,tint=(.10,.13,.46),rough=.9,sheen=.6),bev=.024));jewel(.070,(0,-.01,z+.112),(16,8,10));clearcase(0,0,z,.31,.30)
    v=vel_();curtain(-1.25,-.62,1.36,.02,2.95,v,6,1)
    light((.1,-.2,2.0),(0,0,1.08),.05,16,(1,.95,.86));light((-1.0,-.9,2.1),(0,.5,1.2),.6,40,(1,.84,.64));light((1.2,-.3,1.7),(0,.2,1),.5,20,(.5,.62,1));cm((.42,-1.18,1.46),(0,0,1.03),45);out('m20',low=110)
def _bag(n,items,c=None):bag(n,(.03,.085,.055),items,c)
def m22():_bag('m22',[lambda:mag((-.13,.14,.02),(0,0,-28),1.35),lambda:candle((.17,.16,.0),1.15,.12,0),lambda:specs((-.02,-.16,.012),(0,0,8),(.95,.50,.04))],((.62,-.98,.86),(0,.08,.06),44))
def mbag():_bag('mbag',[lambda:mag((-.17,.2,.02),(0,0,-28),1.35),T_('9',-.1,.19),lambda:candle((.16,.17,.0),1.2,.12,0),T_('24',.17,.17),lambda:specs((0,-.10,.012),(0,0,8),(.95,.50,.04)),T_('lens',0,-.13)])
def m29():
    """the false stone; through the lens, the brass number plate of the library door, upside down"""
    wd,dk=mroom(3.4,2.3);y=1.10;box((1.0,.05,2.4),(.12,y,1.2),dk,bev=.01);box((.86,.05,2.3),(.12,y-.03,1.15),wd,bev=.008)
    for z,h in((.42,.60),(1.46,1.05)):
        for s in(-1,1):box((.62,.03,.03),(.12,y-.06,z+s*h/2),dk,bev=.008);box((.03,.03,h),(.12+s*.31,y-.06,z),dk,bev=.008)
    ball(.035,(-.24,y-.10,.92),brass(.25));cyl(.012,.05,(-.24,y-.07,.92),brass(.25),(90,0,0));T=.55;M=aged('dark_wood',.62,(2.0,1.5,1.0),.22,.3,.8,.34,(.8,.55,.3),coat=.18,sat=.75)
    [box((.157,.9,.03),(i*.16,-.62,T-.015),M,(0,0,0),bev=.003) for i in range(-6,7)]
    e=vat(BLU,.34,.25,0,0,8);e.location=(-.01,-.62,T);hero(gem(.050,(-.065,-.65,T+.062),(20,10,0),dia((.93,.97,1),2.2)));gem(.013,(.05,-.70,T+.024),(40,10,0),dia((.93,.97,1),2.2))
    b=brass(.2);e=empty((.05,-.47,T+.262),(84,0,0),2.1);ring(.05,.0052,(0,0,0),b,par=e);cyl(.0485,.002,(0,0,-.001),wd,par=e);box((.066,.042,.0025),(0,0,.0008),b,bev=.0012,par=e);box((.060,.036,.002),(0,0,.0016),pbr((.02,.09,.10),rough=.5),bev=.001,par=e);text('19',.032,(0,0,.0029),pbr((1,.95,.8),emit=.5),(0,0,180),.0002,par=e)
    [cyl(.0016,.002,(a*.029,c*.0,.0026),b,par=e) for a in(-1,1) for c in(0,)];cyl(.007,.03,(0,-.066,0),b,(90,0,0),par=e);cyl(.010,.055,(0,-.104,0),pbr((.24,.09,.04),rough=.5),(90,0,0),r2=.012,bev=.003,par=e)
    light((-.6,-1.0,T+.85),(0,-.6,T+.1),.3,11,(1,.80,.56));light((.7,-.9,T+.6),(0,-.6,T+.1),.4,7,(.55,.68,1));light((-.6,.1,1.6),(.1,1.0,1.0),.4,22,(1,.86,.62));cm((.03,-1.28,T+.46),(0,-.58,T+.165),44);out('m29',low=120)
def m32():
    S('tabletop',1.2);vat(GRN,.60,.44,0,.02,-6);load('treasure_chest',(0,.05,.008),(0,0,12),.42);e=empty((-.002,-.092,.133),(0,0,12));drums(e,4,.042,.021)
    w=dark();[box((1.6,.20,.022),(0,.62,z),w,bev=.004) for z in(-.01,.34,.69)];box((1.6,.02,1.2),(0,.73,.4),w);books(-.75,.78,.62,.0,21,.29);books(-.75,.78,.62,.351,22,.29);light((-.3,.0,.9),(0,.6,.25),.3,8,(1,.82,.58));cm((-.22,-.62,.36),(0,.02,.12),43);out('m32',low=120)
def m92(op=0):
    mroom(3,1.9,(.0,-.55,2.2,1.0));c=1.08;yy=.70;clock((0,yy,0),c);rooms.wal();shade_dial(0,c,yy-.112*c)
    v=vel_();curtain(-1.15,-.55,.86,.02,2.95,v,6,1);curtain(.62,1.2,.86,.02,2.95,v,6,2)
    if op:
        z=1.17;y=yy-.188;w=dark();dk=pbr((.045,.10,.13),rough=.9);box((.26,.012,.80),(0,y,z),dk,bev=0)
        for q in(-1,1):box((.022,.034,.84),(q*.134,y-.014,z),w,bev=.004);box((.006,.03,.80),(q*.120,y-.012,z),brass(.3),bev=.001)
        for q in(-1,1):box((.29,.034,.024),(0,y-.014,z+q*.41),w,bev=.004)
        [cog(r,(x,y-.018,zz),n) for r,x,zz,n in((.056,-.048,1.475,26),(.036,.044,1.455,16),(.024,.082,1.50,12),(.022,.012,1.525,12))]
        cyl(.004,.44,(0,y-.034,1.24),brass(.2));cyl(.050,.012,(0,y-.036,1.02),brass(.15),(90,0,0),bev=.004);[box((.070,.003,.003),(0,y-.043,1.02+k*.013),brass(.45),bev=0) for k in(-1,0,1)]
        for x,h in((-.078,1.14),(.078,1.20)):cyl(.0022,1.42-h,(x,y-.022,(1.42+h)/2),brass(.3));cyl(.017,.12,(x,y-.028,h-.06),brass(.2),bev=.004)
        box((.25,.085,.014),(0,y-.05,.815),w,bev=.004);box((.12,.07,.016),(0,y-.055,.830),tex('velour_velvet',.2,tint=(.45,.04,.08),rough=.9),bev=.006);hero(jewel(.056,(0,y-.060,.892),(20,10,0)));light((0,y-.40,1.12),(0,y,.90),.05,3.0,(1,.95,.85))
        g=empty((.150,y-.02,z),(0,0,-62));box((.29,.022,.84),(.145,0,0),w,bev=.004,par=g);box((.20,.026,.72),(.145,0,0),pbr((.30,.42,.46),rough=.2),bev=.002,par=g);ball(.011,(.27,-.02,0),brass(),par=g)
        light((-.7,-.8,2.0),(0,yy,1.2),.4,36,(1,.84,.64));light((.9,-.7,1.5),(0,yy,1.1),.5,16,(.5,.62,1));cm((.22,-.95,1.38),(.03,yy,1.18),42);out('m97',low=110)
    else:light((-.7,-.8,2.3),(0,yy,1.6),.5,44,(1,.84,.64));light((.9,-.7,1.6),(0,yy,1.3),.6,24,(.5,.62,1));light((.1,-.8,1.2),(0,yy,1.0),.5,14,(1,.88,.7));cm((.16,-.90,1.66),(0,yy,1.60),37);out('m92',low=90)
def m97():m92(1)
def m46():
    mroom(4,1.2);m=dark();box((2,.03,2.6),(0,.5,1.3),m)
    for i in range(5):box((2,.36,.035),(0,.33,.45+i*.42),m,bev=.004);box((2,.02,.055),(0,.145,.45+i*.42),oak(),bev=.006)
    books(-.9,-.40,.26,.905,45,.33);books(.26,.9,.26,.905,48,.33);books(-.9,.95,.26,1.325,44,.33);books(-.9,.9,.26,1.745,46,.33);books(-.9,.9,.26,.485,47,.33);g=brass(.22);x=-.385;d=pbr((.04,.03,.03))
    B=[pbr(c,rough=.6) for c in((.008,.020,.065),(.040,.085,.015),(.30,.10,.010),(.055,.016,.045),(.13,.012,.008),(.36,.19,.018))]
    for i in range(6):
        w=.098;h=.335-.012*(i*2%3);box((w,.18,h),(x+w/2,.25,.905+h/2),B[i],bev=.008);yy=.159;c=x+w/2;hero(*[box((w+.002,.005,.007),(c,yy,.905+h*u),g,bev=0) for u in(.10,.15,.86,.91)])
        z=.905+h*.50;hero(box((.076,.005,.070),(c,yy,z),d,bev=.003));gp=pbr((.95,.66,.20),rough=.5,emit=.15,ecol=(1,.7,.25));R_=.031
        mk(lambda bm:bm.faces.new([bm.verts.new((c+R_*math.cos(math.pi*k/24),yy-.0035,z-.012+R_*math.sin(math.pi*k/24))) for k in range(25)]),gp,(0,0,0),(0,0,0),None);box((.066,.003,.005),(c,yy-.0035,z-.018),gp,bev=0)
        A=math.pi*(.18+.128*i);mk(lambda bm:bm.faces.new([bm.verts.new(p) for p in((c-.0045,yy-.005,z-.012),(c+.0045,yy-.005,z-.012),(c+.020*math.cos(A),yy-.005,z-.012+.020*math.sin(A)))]),d,(0,0,0),(0,0,0),None);x+=w+.003
    light((-.6,-.7,1.9),(0,.3,1.2),.3,18,(1,.80,.55));light((.8,-.5,1.3),(0,.3,1.1),.4,10,(.5,.65,1));light((-.08,-.7,1.2),(-.08,.2,1.08),.2,5,(1,.95,.85));cm((.10,-.80,1.32),(-.08,.3,1.10),40);out('m46',low=100)
def m54():
    reset(800,1000,72,hs=.05);room(2.4,1.8,2.6,tex('old_wood_floor',1),pbr((.05,.03,.03)));planked(.86,-1.4,1.4,2.7);w=dark();b=brass(.3);box((1.5,.03,.11),(.0,.835,1.86),w,bev=.008)
    for x in(-.42,-.06,.30):cyl(.013,.07,(x,.80,1.87),b,(78,0,0));ball(.018,(x,.765,1.878),b)
    coat(.30,.735,1.80)
    load('wooden_crate_01',(0,.2,0),(0,0,5),1.3);z=.46;load('wooden_lantern_01',(-.24,.32,z),s=.7);flame((-.24,.32,z+.10),1.2,3);bowler((.16,.33,z),1)
    gl=pbr((.70,.84,.90),rough=.15);gd=brass(.2)
    for x,r,q in((-.10,12,0),(.09,-16,1)):
        g=empty((x,.03,z+.006),(0,0,r));box((.14,.18,.005),(0,0,0),gl,bev=.001,par=g);[box((a,c,.007),(dx,dy,.001),gd,bev=.001,par=g) for a,c,dx,dy in((.148,.008,0,.088),(.148,.008,0,-.088),(.008,.18,.070,0),(.008,.18,-.070,0))]
        [box((l,.004,.001),(dx,dy,.004),gd,(0,0,t),bev=0,par=g) for l,dx,dy,t in(((.05,-.02,.04,20),(.06,.02,.0,70),(.04,-.03,-.04,-30),(.05,.02,-.05,8)) if q else ((.06,.01,.04,-15),(.04,-.03,.01,80),(.05,.02,-.02,35),(.05,-.01,-.055,-5)))]
    tag('54',(0,-.08,z));light((.5,-.7,1.9),(.05,.4,.8),.4,18,(1,.88,.70));light((-.6,-.3,1.5),(.1,.5,.9),.4,9,(.5,.65,1));light((.2,-.5,1.7),(.30,.7,1.3),.3,10,(1,.92,.8));cm((.30,-1.35,1.40),(.06,.30,.98),36);out('m54',low=60)
def m61():
    reset(800,1000,72,hs=.06);room(1.5,1.7,2.6,tex('planks',1.2),pbr((.05,.03,.03)));planked(.82,-.9,.9,2.7);w=dark()
    for z in(1.42,):box((1.4,.24,.03),(0,.70,z),w,bev=.005);[box((.03,.20,.16),(x,.70,z-.09),w,bev=.006) for x in(-.45,.45)]
    for i,(x,c,h) in enumerate(((-.40,(.55,.12,.08),.15),(-.22,(.10,.28,.30),.19),(-.06,(.75,.55,.20),.13))):cyl(.066,h,(x,.70,1.436+h/2),pbr(c,rough=.6),bev=.004);cyl(.069,.026,(x,.70,1.436+h),pbr((.62,.60,.55),.6,.4),bev=.004);box((.07,.004,.05),(x,.632,1.436+h*.45),pbr((.90,.84,.66),rough=.8),bev=0)
    for i,c in enumerate(((.80,.74,.60),(.30,.42,.55),(.72,.22,.16),(.80,.74,.60))):box((.30-.01*i,.20,.036),(.26,.70,1.454+i*.037),tex('rough_linen',.3,tint=c,rough=.95),(0,0,(i*37%7)-3),bev=.014)
    e=empty((.07,-.05,.17),(78,0,35));m=steel(.35);cyl(.15,.32,(0,0,0),m,r2=.185,par=e);cyl(.172,.004,(0,0,.158),pbr((.05,.06,.08),rough=.6),par=e);ring(.185,.008,(0,0,.16),m,par=e);[ring(r,.004,(0,0,z),m,par=e) for r,z in((.160,-.07),(.172,.05))];ring(.17,.005,(0,.03,.17),m,(60,0,0),par=e)
    W_=pbr((.16,.36,.50),.0,.08);HL=pbr((.80,.92,1),rough=.5,emit=.5)
    def pud(cx,cy,a,b,sd,z,mt):
        R=lambda t:1+.16*math.sin(2*t+sd)+.12*math.sin(3*t+1.7*sd)+.07*math.sin(5*t+.6*sd)
        mk(lambda bm:bm.faces.new([bm.verts.new((cx+a*R(t)*math.cos(t),cy+b*R(t)*math.sin(t),z)) for t in [2*math.pi*k/90 for k in range(90)]]),mt,(0,0,0),(0,0,0),None)
    pud(-.10,-.27,.33,.15,.8,.006,W_)
    for x,y,a,b,sd in((-.50,-.36,.035,.018,1),(-.43,-.44,.02,.011,3),(.30,-.40,.03,.015,2),(-.12,-.50,.026,.013,5)):pud(x,y,a,b,sd,.006,W_)
    for x,y,l,q in((-.22,-.22,.13,6),(-.17,-.245,.06,6),(-.02,-.33,.10,-4),(.05,-.30,.05,-4)):box((l,.007,.001),(x,y,.008),HL,(0,0,q),bev=0)
    for x,r,c in((-.44,9,(.55,.08,.06)),(-.24,3,(.10,.28,.30))):
        g=empty((x,.60,0),(-9,r,0));cyl(.012,1.30,(0,0,.88),w,par=g);[cyl(.0065,.27,(.027*k-.108,0,.135),pbr((.7,.5,.22),rough=.9),(0,(4-k)*4,0),par=g) for k in range(9)];cyl(.055,.10,(0,0,.29),pbr(c,rough=.7),r2=.030,bev=.004,par=g);cyl(.057,.012,(0,0,.26),brass(.4),par=g)
    load('wooden_crate_01',(.42,.50,0),(0,0,-12),.8);light((.3,-.7,2.3),(0,.1,.3),.3,34,(1,.84,.62));light((-.5,-.6,1.4),(0,.4,.7),.4,10,(.5,.65,1));light((0,-.2,2.2),(0,.8,1.4),.3,12,(1,.86,.66));cm((.0,-1.45,1.55),(0,.2,.62),33);out('m61',low=110)
def m27():
    S('tabletop',1.4);vat(RED,.46,.38,0,0,6);box((.16,.16,.022),(-.02,.06,.024),tex('velour_velvet',.2,tint=(.10,.13,.46),rough=.9),bev=.010);hero(jewel(.050,(-.02,.055,.080),(20,8,8)));clearcase(-.02,.06,.010,.205,.185)
    key((.05,-.125,.024),(0,0,14),1.45,brass(.18));k=pbr((.9,.95,1),emit=.6);[box((l,.0006,.0016),(x,-.0435,z),k,(0,a,0),bev=0) for l,x,z,a in((.05,.035,.060,-32),(.035,.045,.050,-28),(.03,.020,.050,-36))];cm((.14,-.52,.40),(.0,.0,.068),44);out('m27',low=110)
def m44():
    S('tabletop',1.2);vat(BLU,.44,.34,.04,.0,-5);hero(jewel(.062,(.065,.01,.067),(16,8,0)));candle((-.095,-.02,.014),1.0,.07,1.6,(0,0,200));light((-.35,-.5,.35),(-.09,0,.07),.2,4,(1,.86,.66));k=pbr((.09,.06,.06),rough=1)
    cm((0,-.52,.30),(-.02,0,.070),44);out('m44',low=110)
def umbrellas(x,y):
    '''four rolled umbrellas in a brass stand: each one clear of its neighbours'''
    b=pbr((.70,.42,.11),rough=.45);k=pbr((.05,.02,.02),rough=.8)
    for z,r in((.03,.125),(.17,.140),(.31,.155)):ring(r,.009,(x,y,z),b)
    [cyl(.006,.30,(x+.140*math.cos(a),y+.140*math.sin(a),.165),b,(0,0,0)) for a in [i*math.pi/5 for i in range(10)]];cyl(.12,.012,(x,y,.018),b,bev=.003)
    for dx,c,h in((-.105,(.32,.02,.02),.62),(-.035,(.02,.07,.18),.72),(.040,(.45,.24,.03),.66),(.110,(.03,.14,.08),.60)):
        t=math.degrees(math.atan2(dx*.9,.5));g=empty((x+dx*.55,y+(.02 if abs(dx)<.05 else -.02),.03),(0,t,0));m_=pbr(c,rough=.8);w=pbr((.42,.18,.05),rough=.5)
        cyl(.010,h*.86,(0,0,h*.43),m_,r2=.030,bev=.002,par=g);cyl(.031,.03,(0,0,h*.60),pbr(tuple(q*.5 for q in c)),r2=.031,par=g);cyl(.008,.10,(0,0,h*.90),w,par=g);R=.030;P=[(R-R*math.cos(a),0,h*.95+R*math.sin(a)) for a in [math.pi*i/14*1.15 for i in range(15)]]
        for p,q in zip(P,P[1:]):
            v=Vector(q)-Vector(p);cyl(.0085,v.length*1.25,tuple((Vector(p)+Vector(q))/2),w,(0,math.degrees(math.atan2(v.x,v.z)),0),v=16,par=g)
def tomes(x0,x1,y,z,seed,h):
    '''books wide enough to be drawn one by one'''
    random.seed(seed);x=x0;M=[pbr(c,rough=.65) for c in((.10,.012,.010),(.012,.045,.03),(.014,.025,.065),(.13,.055,.014),(.05,.02,.012),(.17,.10,.03))];g=pbr((.70,.45,.14),rough=.5)
    while x<x1-.03:
        t=random.uniform(.036,.068);H=h*random.uniform(.80,1);box((t-.003,.17,H),(x+t/2,y,z+H/2),random.choice(M),bev=.006)
        for q in random.choice(((.16,.82),(.80,),(.14,.20,.84))):box((t-.002,.172,.006),(x+t/2,y-.0008,z+H*q),g,bev=0)
        x+=t
def mB():
    """the library: 3 cups, 5 books lying flat, 2 lamps, 4 bottles. Nothing else may look like one of these"""
    wd,dk=mroom(4.2,4.2,(0,-.05,3.1,2.35),'wpG2' if 0 else 'wpM2',(1.1,1.3,1.0),'rugG.png');n=7;H=2.7
    for cx,sd in((-1.0,3),(1.0,30)):
        y=1.85;w=1.75;box((w,.03,H),(cx,y+.16,H/2),dk)
        for s in(-1,1):box((.06,.34,H),(cx+s*w/2,y,H/2),wd);box((.040,.012,H-.30),(cx+s*w/2,y-.176,H/2),dk,bev=.004)
        box((w+.2,.42,.1),(cx,y,H+.04),wd,bev=.02);box((w+.14,.39,.04),(cx,y,H-.03),dk,bev=.01);box((w+.1,.38,.12),(cx,y,.06),wd,bev=.01)
        for i in range(n):
            z=.12+i*(H-.12)/n;box((w,.32,.03),(cx,y,z),wd);tomes(cx-w/2+.05,cx+w/2-.05-(i*37%5)*.05,y-.04,z+.016,sd+i,min(.3,(H/n)*.80))
    [tag('s%d'%(7-i),(.0,1.62,.12+i*(H-.12)/7+.13)) for i in range(2,7)];[tag('g%d'%i,(x,1.72,.12+3*(H-.12)/7+.17)) for i,x in enumerate((-1.02,-.80,-.42,.36,.62,.98))]
    load('small_wooden_table_01',(0,.35,0),s=1.5,mat=wd);z=.80
    B=[pbr(c,rough=.6) for c in((.20,.015,.015),(.015,.09,.05),(.015,.045,.14),(.40,.17,.02),(.09,.02,.07))];L=[]
    for i in range(5):r=(i*47%17)-8;L+=[box((.30-.012*i,.19,.010),(-.45,.33,z+.005+i*.052+q),B[i],(0,0,r),bev=.002) for q in(0,.040)]+[box((.27-.012*i,.18,.032),(-.448,.336,z+.025+i*.052),pbr((.80,.70,.48)),(0,0,r),bev=0),box((.010,.19,.05),(-.45-(.145-.006*i),.33,z+.025+i*.052),B[i],(0,0,r),bev=.002)]
    hero(*L);hero(load('treasure_chest',(.06,.42,z),s=.34));tag('32',(.06,.2,.95))
    for i,(x,y) in enumerate(((.40,.02),(.57,.13),(.42,.21))):cup(x,y,z,-40+i*50)
    for x in(-.23,.33):hero(load('Lantern_01',(x,.54,z),(0,0,20),1.2,mat=pbr((.80,.50,.14),rough=.4,emit=.08,ecol=(1,.6,.2))));flame((x,.54,z+.142),1.8,5)
    load('side_table_01',(-.98,.3,0),s=.8)
    umbrellas(-.50,-.13)
    teal(load('ArmChair_01',(1.05,.05,0),(0,0,-44),.86),(1.0,.62,.22));hero(paper(.21,.29,(-.02,.1,z+.002),(0,0,-9),lines=11,col=(1,.96,.86)));tag('38',(-.05,-.05,.72))
    light((0,-.2,2.75),(0,.5,.7),.5,72,(1,.86,.66));light((-1.6,-1.2,2.4),(-.9,1.6,1.4),.8,62,(1,.84,.62));light((1.7,-1.2,2.4),(1,1.6,1.4),.8,56,(1,.84,.62));light((1.9,.6,2),(0,.3,.7),.8,20,(.5,.65,1));light((.3,-1.9,1.9),(0,.2,.7),.5,40,(1,.92,.8));cam((.75,-2.3,1.72),(0,.9,1.12),36);out('mB')
if __name__=='__main__':globals()[ARGS[0]]()
