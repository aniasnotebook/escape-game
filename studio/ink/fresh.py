"""New places for the objects, built from the approved rooms: same materials, same lamps, same pen."""
import manor
from manor import *
from manor import ARGS
import london as LO, train as TR
from london import oroom,desk_,brick,watch,loupe_,tomes,FELT,tiles,IRON,BR
from train import cab,lum,lampe,jum,tube,troom
from salon import teal
def hit(x,y,z=3):
    bpy.context.view_layer.update();ok,p,n,_,_,_=lib.sc.ray_cast(bpy.context.evaluated_depsgraph_get(),Vector((x,y,z)),Vector((0,0,-1)));return p,n
GOLD=lambda:pbr((.86,.50,.07),.25,.32)
STEEL=lambda:pbr((.30,.36,.42),.35,.34)
def lay(x,y,z=1.0,r=0,s=1.5,m=None):
    """a key resting on whatever is under it"""
    p,n=hit(x,y,z);e=key((0,0,0),(0,0,0),s,m);q=n.to_track_quat('Z','Y');e.rotation_euler=(q@Euler((0,0,D(r))).to_quaternion()).to_euler();e.location=p+n*.018;return p
def m7n():
    wd,dk=mroom(4.2,2.4,(0,-.1,3,2));ch=teal(load('ArmChair_01',(0,.10,0),(0,0,16),.95));lay(.03,-.10,.75,24,2.3,GOLD())
    light((-.8,-1.1,2.0),(0,0,.4),.35,34,(1,.86,.66));light((.9,-.9,1.5),(0,0,.5),.4,12,(.65,.75,1));light((0,-.5,2.2),(0,1.2,1),.5,16,(1,.88,.7));light((.15,-.5,1.25),(0,-.08,.5),.12,5,(1,.97,.9));cm((.08,-.70,1.16),(.0,.0,.52),42);out('m7n',low=80)
def l4n():
    wd,dk=oroom(4,2.4,1);load('ArmChair_01',(0,.10,0),(0,0,-20),.95,mat=aged('brown_leather',.5,(1.0,.40,.24),.05,.3,.6,.55,(.75,.45,.28)));lay(-.02,-.08,.75,158,2.3,STEEL())
    light((-.8,-1.1,2.0),(0,0,.4),.35,34,(1,.86,.66));light((.9,-.9,1.5),(0,0,.5),.4,12,(.65,.75,1));light((0,-.5,2.2),(0,1.2,1),.5,16,(1,.88,.7));light((-.15,-.5,1.25),(0,-.08,.5),.12,5,(1,.97,.9));cm((-.20,-.66,1.14),(.03,.0,.54),42);out('l4n',low=80)
def t52n():
    wd,dk=cab();hero(load('vintage_binocular',(.13,1.13,.882),(0,0,24),1.25));lampe(.52,1.22,.88,7);hero(paper(.17,.12,(-.17,1.09,.8815),(0,0,14),lines=4,col=(.95,.72,.42)));tag('glow',(.18,1.07,.93))
    lum();light((-.2,.4,1.7),(.13,1.13,.9),.2,8,(1,.92,.8));cm((.0,.10,1.44),(.13,1.2,1.05),40);out('t52n',low=100)
def l26n():
    wd,dk=oroom(4,3,1);desk_(0,.62,wd,dk);z=.803;e=watch(0,-10,.02,.50,1.0);e.location.z+=z;lampe(.44,.78,z,9);tomes(-.50,-.22,.84,z,8,.22)
    p=empty((-.30,.48,z+.002),(0,0,14));plane(.26,.32,(0,0,0),pic(f'{WK}/blue2.png',.9),par=p);light((-.6,-.5,2.0),(0,.55,.8),.35,22,(1,.88,.7));light((.8,-.3,1.6),(0,.6,.8),.4,8,(.65,.75,1));light((0,.1,2.4),(0,1.5,1.4),.5,12,(1,.9,.75));cm((.02,-.05,1.36),(.01,.60,.84),42);out('l26n',low=90)
def sky(img,y,z,w,h,k=.55):
    m=pic(f'{WK}/{img}',1);b=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(m.node_tree.nodes['Image Texture'].outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=k
    for l in list(b.inputs['Base Color'].links):m.node_tree.links.remove(l)
    b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Specular IOR Level'].default_value=0;return plane(w,h,(0,y,z),m,(90,0,0))
def back_(img,dist=30,flip=0,k=.55,zoom=1,dx=0,dy=0,low=60):
    """the sky: fills the whole picture, square to the eye so that the moon stays round"""
    c=lib.sc.camera;h=dist*48.24/c.data.lens*zoom;W,H=bpy.data.images.load(f'{WK}/{img}',check_existing=True).size;w=h*W/H
    if w<h*800/1340:w=h*800/1340;h=w*H/W
    o=sky(img,0,0,-w if flip else w,h,k);o.matrix_world=c.matrix_world.copy() if 0 else Matrix.Identity(4);o.parent=c;o.rotation_euler=(0,0,0);o.location=(dx*w,-low/1340*dist*48.24/c.data.lens+dy*h,-dist);return o
def flakes(n,x0,x1,y0,y1,z0,z1,r=.022):
    random.seed(12);m=pbr((.9,.95,1),rough=1,emit=.8,ecol=(.9,.95,1));[ball(r*random.uniform(.6,1.3),(random.uniform(x0,x1),random.uniform(y0,y1),random.uniform(z0,z1)),m) for _ in range(n)]
SNOW=lambda:pbr((.62,.74,.95),rough=.95)
WARM=lambda k=1.0:pbr((1,.60,.16),rough=.7,emit=k,ecol=(1,.62,.20))
def lit(x,y,z,w,h,fr,wn,rot=0,cols=2,rows=3,snow=0,sill=None):
    """a lit window seen from the street"""
    e=empty((x,y,z),(0,0,rot));box((w,.02,h),(0,0,0),wn,bev=0,par=e);s=sill or fr
    for q in(-1,1):box((.05,.06,h+.06),(q*w/2,-.02,0),fr,bev=.006,par=e);box((w+.06,.06,.05),(0,-.02,q*h/2),fr,bev=.006,par=e)
    for i in range(1,cols):box((.024,.04,h),(w*(i/cols-.5),-.015,0),fr,bev=.003,par=e)
    for i in range(1,rows):box((w,.04,.024),(0,-.015,h*(i/rows-.5)),fr,bev=.003,par=e)
    box((w+.24,.14,.07),(0,-.05,-h/2-.06),s,bev=.01,par=e);box((w+.24,.08,.12),(0,-.03,h/2+.09),s,bev=.012,par=e)
    if snow:box((w+.20,.12,.045),(0,-.05,-h/2-.005),snow,bev=.02,par=e)
    return e
def reverbere(x,y,s=1,snow=0):
    """the inventor's own street lamp, as on his blue plan: a fluted post, a square tapered lantern"""
    e=empty((x,y,0),(0,0,18),s);m=pbr((.012,.060,.045),rough=.5);b=BR(.35)
    for r,h,z in((.17,.10,.05),(.13,.34,.27),(.15,.05,.46),(.055,1.55,1.24),(.085,.05,1.10),(.085,.05,2.02),(.04,.24,2.14)):cyl(r,h,(0,0,z),m,bev=.01,par=e)
    cyl(.012,.46,(0,0,1.93),m,(0,90,0),par=e);box((.22,.22,.04),(0,0,2.27),m,bev=.006,par=e)
    a,c,h,z=.11,.19,.46,2.29;g=pbr((1,.62,.16),rough=.7,emit=.62,ecol=(1,.60,.16))
    def gl(bm):
        V=[bm.verts.new((sx*r*.97,sy*r*.97,q)) for r,q in((a,z),(c,z+h)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
        for i in range(4):bm.faces.new((V[i],V[(i+1)%4],V[4+(i+1)%4],V[4+i]))
    mk(gl,g,(0,0,0),(0,0,0),e,False)
    for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):tube([(sx*a,sy*a,z),(sx*c,sy*c,z+h)],.012,m,e)
    for q in(-1,1):box((c*2+.05,.03,.03),(0,q*c,z+h),m,bev=.004,par=e);box((.03,c*2+.05,.03),(q*c,0,z+h),m,bev=.004,par=e)
    cyl(c*1.45,.17,(0,0,z+h+.10),m,(0,0,45),r2=.09,v=4,par=e);cyl(.075,.10,(0,0,z+h+.22),m,bev=.01,par=e);cyl(.03,.06,(0,0,z+h+.30),b,bev=.008,par=e)
    if snow:cyl(c*1.40,.10,(0,0,z+h+.17),snow,(0,0,45),r2=.10,v=4,par=e)
    light((x+.35*s,y-.35*s,(z+h*.4)*s),None,.10,45*s,(1,.76,.42),'POINT');return e
def cobbles(x0,x1,y0,y1,z=0,a=.26,b=.17):
    random.seed(2);m=aged('plastered_wall_02',.5,(.30,.33,.36),.30,.2,.6,.75,(.6,.6,.6));j=0;y=y0;box((x1-x0,y1-y0,.02),((x0+x1)/2,(y0+y1)/2,z-.05),pbr((.012,.014,.018),rough=1),bev=0)
    while y<y1:
        x=x0-(j%2)*a/2
        while x<x1:box((a-.016,b-.014,.07),(x+a/2,y+b/2,z-.03+random.uniform(-.006,.006)),m,bev=.018);x+=a
        y+=b;j+=1
def lZn():
    reset(800,1000,64,hs=.10);cobbles(-1.9,2.6,-2.8,9);st=aged('plastered_wall_02',.8,(.62,.56,.46),.12,.3,.6,.8,(.7,.65,.55))
    for i in range(14):box((1.0,.86,.16),(-2.25,-2.4+i*.88,.04),st,bev=.02)
    X=-2.72;br=brick();w=dark();cr=pbr((.72,.64,.48),rough=.8);W=WARM(.9);k=pbr((.03,.05,.08),rough=.4)
    for i in range(4):
        y=-1.2+i*2.7;box((.30,2.66,5.4),(X-.15,y,2.7),br,bev=.01);box((.42,2.70,.16),(X-.12,y,5.4),cr,bev=.02);box((.34,2.68,.10),(X-.10,y,2.62),cr,bev=.012);box((.36,2.68,.30),(X-.12,y,.15),cr,bev=.01)
        dc=((.02,.10,.075),(.30,.03,.04),(.02,.05,.14),(.45,.22,.03))[i];d=empty((X+.02,y+.72,1.14),(0,0,90));box((.78,.06,2.0),(0,0,0),pbr(dc,rough=.5),bev=.008,par=d)
        for q in(-1,1):box((.10,.12,2.2),(q*.45,-.02,.05),cr,bev=.01,par=d)
        for zz,hh in((.45,.80),(-.50,.70)):
            for q in(-1,1):box((.52,.03,.03),(0,-.04,zz+q*hh/2),k,bev=.004,par=d);box((.03,.03,hh),(q*.25,-.04,zz),k,bev=.004,par=d)
        box((1.08,.26,.12),(0,-.08,1.18),cr,bev=.015,par=d);ball(.032,(.28,-.07,-.05),BR(),par=d);box((1.0,.36,.14),(0,-.22,-1.02),cr,bev=.012,par=d)
        lit(X+.03,y-.55,1.50,.86,1.35,w,W if i!=1 else k,90,3,3,0,cr)
        for q in(-.66,.02,.70):lit(X+.03,y+q,3.75,.50,1.25,w,W if (i+int(q*2))%2 else k,90,2,3,0,cr)
    reverbere(-1.62,.35,1.22)
    p=empty((X+.05,.21,1.86),(0,0,90));p.location=(X+.05,.21,1.86);box((.60,.03,.34),(0,-.02,0),BR(),bev=.004,par=p);box((.56,.02,.30),(0,-.035,0),pbr((.012,.075,.050),rough=.5),bev=.002,par=p);text('LARCH\nSTREET',.100,(0,-.048,0),pbr((.97,.90,.70),rough=.6),(90,0,0),.0008,par=p)
    light((1.2,-2.6,4.2),(-2,1,1.2),1.6,260,(.62,.74,1));light((-.6,-1.6,3.4),(-2.6,1.2,1.6),.8,90,(1,.86,.62));light((1.5,5,4),(-2,4,1),2,200,(1,.84,.55));cam((.10,-3.4,1.62),(-1.45,1.6,1.95),30);back_('fog2.png',40,zoom=1.0,dx=.03,dy=.10);out('lZn',low=60)
def m1n():
    reset(800,1000,64,hs=.10);s=SNOW();mk(lambda bm:bmesh.ops.create_grid(bm,x_segments=90,y_segments=90,size=9),s,(0,4,0),(0,0,0),None)
    g=bpy.data.objects[-1] if 0 else [o for o in lib.sc.objects if o.type=='MESH'][-1];random.seed(3)
    for v in g.data.vertices:x,y=v.co.x,v.co.y;v.co.z=.05*math.sin(x*1.3+y*.7)+.04*math.sin(x*.6-y*1.9)+.10*min(1,abs(x)/2)
    st=aged('plastered_wall_02',1.4,(.92,.76,.54),.05,.2,.6,.85,(.8,.72,.6));cr=pbr((.80,.74,.60),rough=.85);w=dark();W=WARM(1.0);k=pbr((.03,.06,.13),rough=.4);Y=8
    box((8.6,.6,4.7),(0,Y+.3,2.35),st,bev=.01);[box((8.9,.80,.16),(0,Y+.25,z),cr,bev=.02) for z in(2.42,4.72)];[box((.34,.72,4.7),(x,Y+.26,2.35),cr,bev=.02) for x in(-4.2,-1.35,1.35,4.2)]
    # the roof under its snow, and three chimneys
    def roof(bm):
        V=[bm.verts.new(p) for p in((-4.6,Y-.25,4.8),(4.6,Y-.25,4.8),(3.6,Y+1.3,6.5),(-3.6,Y+1.3,6.5))];bm.faces.new(V)
    mk(roof,pbr((.055,.075,.11),rough=.8),(0,0,0),(0,0,0),None,False).modifiers.new('s','SOLIDIFY').thickness=.08
    mk(lambda bm:bm.faces.new([bm.verts.new(p) for p in((-4.4,Y-.02,5.12),(4.4,Y-.02,5.12),(3.85,Y+.95,6.18),(-3.85,Y+.95,6.18))]),s,(0,0,0),(0,0,0),None,False).modifiers.new('s','SOLIDIFY').thickness=.10
    for i in range(7):box((9.0-i*.29,.05,.05),(0,Y-.20+i*.22,4.90+i*.243),pbr((.03,.045,.07),rough=.8),bev=.01)
    box((9.1,.34,.16),(0,Y-.22,4.90),s,bev=.07);box((7.4,.40,.16),(0,Y+1.25,6.56),s,bev=.07)
    for x,h in((-2.9,1.2),(.7,1.4),(3.0,1.0)):box((.62,.5,h),(x,Y+1.0,6.2+h/2),brick(),bev=.01);box((.74,.62,.10),(x,Y+1.0,6.2+h),cr,bev=.01);box((.70,.58,.12),(x,Y+1.0,6.28+h),s,bev=.05)
    for i,x in enumerate((-3.45,-2.15,0,2.15,3.45)):
        lit(x,Y-.02,3.55,.74,1.45,w,W if i not in(1,) else k,0,2,3,s,cr)
        if x:lit(x,Y-.02,1.25,.74,1.60,w,W if i!=4 else k,0,2,4,s,cr)
    box((1.3,.16,2.5),(0,Y-.04,1.25),cr,bev=.02);box((1.7,.6,.14),(0,Y-.22,2.60),cr,bev=.02);box((1.6,.55,.10),(0,Y-.24,2.70),s,bev=.045)
    for q in(-1,1):
        box((.44,.06,2.0),(q*.23,Y-.13,1.14),pbr((.25,.03,.035),rough=.55),bev=.01)
        for z,h in((1.60,.80),(.65,.60)):
            for t in(-1,1):box((.30,.02,.025),(q*.23,Y-.17,z+t*h/2),w,bev=.004);box((.025,.02,h),(q*.23+t*.14,Y-.17,z),w,bev=.004)
    ball(.035,(.05,Y-.20,1.10),BR());[box((2.0+i*.5,.35,.14),(0,Y-.45-i*.32,.27-i*.12),cr if i%2 else s,bev=.03) for i in range(3)]
    # the gate: two pillars, each with its lantern, the leaves open on the park
    I_=pbr((.012,.018,.026),rough=.5)
    for q in(-1,1):
        x=q*1.75;box((.52,.52,2.1),(x,2.4,1.05),st,bev=.02);box((.68,.68,.12),(x,2.4,2.12),cr,bev=.02);box((.62,.62,.10),(x,2.4,2.21),s,bev=.045);box((.64,.64,.20),(x,2.4,.12),cr,bev=.02)
        load('Lantern_01',(x,2.36,2.25),(0,0,190),2.4,mat=pbr((.34,.15,.022),rough=.4));flame((x,2.36,2.25+.107*2.4),2.4,26)
        h=empty((q*1.48,2.45,.18),(0,0,90-q*20 if q<0 else 90+20));L=1.35
        for zz in(.18,1.45):box((L,.035,.05),(L/2,0,zz),I_,bev=.006,par=h)
        for i in range(8):cyl(.014,1.62,(.05+i*.178,0,.86),I_,par=h);cyl(.026,.10,(.05+i*.178,0,1.71),I_,r2=.002,v=8,par=h)
    light((-5,-2,8),(0,7,2),2.5,900,(.55,.70,1));light((2.5,.2,5),(.5,8,2.2),1.5,360,(1,.84,.60));light((0,-1.5,2.6),(0,3,.3),1.2,60,(.65,.78,1));
    fl=aged('plastered_wall_02',.6,(.40,.44,.52),.25,.2,.6,.8,(.6,.6,.6));random.seed(4)
    for i in range(22):
        for q in(-1,0,1):box((.52,.38,.08),(q*.55+random.uniform(-.03,.03),-1.6+i*.42,.10),fl,(0,0,random.uniform(-3,3)),bev=.03)
    cam((.45,-2.6,1.75),(.0,7,3.05),33);back_('night.png',40,flip=1,zoom=1.05,dx=.0,dy=.0);out('m1n',low=60)
def tEn():
    reset(800,1000,64,hs=.10);s=SNOW();random.seed(9)
    mk(lambda bm:bmesh.ops.create_grid(bm,x_segments=100,y_segments=100,size=16),s,(0,8,0),(0,0,0),None);g=[o for o in lib.sc.objects if o.type=='MESH'][-1]
    for v in g.data.vertices:x,y=v.co.x,v.co.y;v.co.z=-.12+.10*math.sin(x*.9+y*.5)*math.sin(y*.7)
    # mountains: grey rock, snow on the upper half
    rk=pbr((.09,.16,.32),rough=.95,emit=.16,ecol=(.10,.20,.45));sn=pbr((.60,.74,.98),rough=.95,emit=.22,ecol=(.50,.68,1))
    for x,y,r,h in((-13,26,7,9),(-6.5,28,7.5,13),(1.5,27,7,9.5),(9,28,8,12)):
        def pk(bm,x=x,y=y,r=r,h=h):
            N=22;A=[]
            for j in range(12):
                t=j/11;A.append([bm.verts.new((x+math.cos(a)*r*(1-t)*(1+.16*math.sin(i*2.7+j*1.3)),y+math.sin(a)*r*(1-t)*.6,-.3+h*t**.92+.25*math.sin(i*1.9+j)*(t<.95))) for i in range(N) for a in[i*2*math.pi/N]])
            for a,b in zip(A,A[1:]):
                for i in range(N):f=bm.faces.new((a[i],a[(i+1)%N],b[(i+1)%N],b[i]));f.material_index=1 if (A.index(a)+(i*5%4))>5 else 0
        mk(pk,rk,(0,0,0),(0,0,0),None,False)
        def cap(bm,x=x,y=y,r=r,h=h):
            N=22;A=[]
            for j in range(12):
                t=j/11;A.append([(x+math.cos(a)*r*(1-t)*(1+.16*math.sin(i*2.7+j*1.3)),y-.12+math.sin(a)*r*(1-t)*.6*1.03,-.3+h*t**.92+.25*math.sin(i*1.9+j)*(t<.95)+.04) for i in range(N) for a in[i*2*math.pi/N]])
            for j in range(12-1):
                for i in range(N):
                    if j>6+(i%2):bm.faces.new([bm.verts.new(p) for p in(A[j][i],A[j][(i+1)%N],A[j+1][(i+1)%N],A[j+1][i])])
            bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.001)
        mk(cap,sn,(0,0,0),(0,0,0),None,False)
    # the line and the sleeping car
    t=empty((.2,2.6,0),(0,0,0));ir=steel(.35);sl=dark()
    T=empty((0,0,0),(0,0,-62));T.location=(1.0,1.2,0)
    for i in range(46):box((.26,2.5,.12),(-22+i*.62,0,-.02),sl,bev=.012,par=T)
    for q in(-1,1):box((34,.07,.14),(-8,q*.72,.11),ir,bev=.01,par=T)
    nv=pbr((.006,.022,.075),rough=.45,coat=.2);cr=pbr((.78,.68,.46),rough=.7);b=BR(.35);W=WARM(.55);k=pbr((.015,.018,.024),rough=.6)
    for c in range(3):
        C_=empty((1.6-c*7.6,0,0));C_.parent=T;box((7.2,2.1,1.95),(0,0,1.85),nv,bev=.05,par=C_);box((7.24,2.14,.62),(0,0,2.28),cr,bev=.03,par=C_);[box((7.26,2.16,.035),(0,0,z),b,bev=.004,par=C_) for z in(1.95,2.62,1.08)]
        cyl(1.10,7.3,(0,0,2.60),pbr((.10,.12,.16),rough=.8),(0,90,0),v=40,par=C_).scale=(.42,1.0,1);q_=cyl(1.02,7.2,(0,0,2.70),s,(0,90,0),v=40,par=C_);q_.scale=(.42,1,1)
        for i in range(7):
            x=-3.0+i*1.0;box((.66,2.18,.50),(x,0,2.28),W if (i+c)%4 else k,bev=.01,par=C_);[box((.045,2.20,.56),(x+u*.35,0,2.28),b,bev=.006,par=C_) for u in(-1,1)]
        for x in(-2.7,-1.7,1.7,2.7):
            for y in(-.76,.76):cyl(.40,.10,(x,y,.52),k,(90,0,0),par=C_);ring(.40,.03,(x,y+(.05 if y>0 else -.05),.52),ir,(90,0,0),par=C_);cyl(.10,.14,(x,y,.52),ir,(90,0,0),par=C_)
        for x in(-2.2,2.2):box((1.7,.10,.20),(x,-.86,.62),k,bev=.02,par=C_);box((1.7,.10,.20),(x,.86,.62),k,bev=.02,par=C_)
        text('NIGHT EXPRESS',.24,(-1.9 if c==0 else 0,-1.075,1.52),pbr((.90,.62,.18),rough=.5),(90,0,0),.003,par=C_)
    light((-5,-5,7),(0,3,1.5),2.5,900,(.60,.74,1));light((3,-3,4),(.5,2,1.6),1.4,260,(1,.86,.64));cam((-2.0,-4.2,1.75),(-1.1,3,2.5),29);back_('night.png',60,zoom=1.05,dy=.05);out('tEn',low=60)
if __name__=='__main__':globals()[ARGS[0]]()
