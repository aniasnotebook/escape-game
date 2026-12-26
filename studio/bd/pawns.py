from real import *
def lathe(P,mat,par,seg=96):
    """turned wood: a smooth profile (radius, height) spun round"""
    Q=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=[Vector(P[max(0,min(len(P)-1,i+k))]) for k in(-1,0,1,2)]
        sharp=len(P[i])>2
        for t in [j/8 for j in range(8)]:Q.append(p1.lerp(p2,t) if 0 else .5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    Q.append(Vector(P[-1]))
    def f(bm):
        V=[[bm.verts.new((max(q.x,.0005)*math.cos(2*math.pi*k/seg),max(q.x,.0005)*math.sin(2*math.pi*k/seg),q.y)) for k in range(seg)] for q in Q]
        for a,b in zip(V,V[1:]):
            for k in range(seg):bm.faces.new((a[k],a[(k+1)%seg],b[(k+1)%seg],b[k]))
        bm.faces.new(V[0][::-1]);bm.faces.new(V[-1])
    return mk(f,mat,(0,0,0),(0,0,0),par)
def paint(c,k=1):
    m=aged('dark_wood',.5,(1,1,1),.0,.55,.55,.38,(.72,.50,.28),coat=.5,edge=.01,rot=90);b=m.node_tree.nodes['Principled BSDF'];N=m.node_tree.nodes;L=m.node_tree.links.new
    x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[0].default_value=.88;L(b.inputs['Base Color'].links[0].from_socket,x.inputs[6]);x.inputs[7].default_value=(*[v*k for v in c],1);L(x.outputs[2],b.inputs['Base Color']);return m
def bare():return paint((.50,.28,.13))
gold=lambda:brass(.28)
def base(e,c,r=.30):lathe([(r,0),(r*1.03,.03),(r*.98,.06),(r*.90,.075)],c,e);ring(r*.92,.014,(0,0,.082),gold(),par=e)
def head(e,z,r=.135):ball(r,(0,0,z),bare(),(1,1,1.04),e)
def curl(e,loc,r,m,n=4,rot=(90,0,0)):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r*.19;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('NURBS');K=n*14;s.points.add(K-1);s.use_endpoint_u=True
    for i,p in enumerate(s.points):t=i/K;a=t*n*2*math.pi;p.co=(r*(1-t*.86)*math.cos(a),r*(1-t*.86)*math.sin(a),r*.75*t,1);p.radius=1-.25*t
    o=bpy.data.objects.new('c',c);lib.sc.collection.objects.link(o);return put(o,loc,rot,m,e)
def bow(e,z,y,m):
    for q in(-1,1):o=mk(lambda bm:bmesh.ops.create_cone(bm,cap_ends=True,radius1=.055,radius2=.014,depth=.085,segments=4),m,(q*.045,y,z),(0,-90*q,0),e);o.scale=(1,.5,1)
    ball(.020,(0,y-.012,z),m,par=e)
def baroness(e):
    c=paint((.17,.012,.075));base(e,c,.33);lathe([(.29,.08),(.31,.13),(.27,.27),(.17,.46),(.115,.58),(.125,.66),(.185,.76),(.18,.83),(.10,.89),(.062,.92),(.06,.97)],c,e)
    for z,r in((.20,.300),(.25,.283)):ring(r,.007,(0,0,z),gold(),par=e)
    ring(.119,.013,(0,0,.585),gold(),par=e);[ball(.0195,(.142*math.cos(a),.142*math.sin(a),.868-.028*max(0,-math.sin(a))),pbr((.95,.91,.82),rough=.15,coat=1),par=e) for a in [k*2*math.pi/20 for k in range(20)]]
    head(e,1.075);s=paint((.46,.45,.47));lathe([(.142,1.10),(.150,1.14),(.146,1.20),(.12,1.25),(.09,1.27)],s,e);[ring(r,.013,(0,0,z),s,par=e) for r,z in((.147,1.125),(.149,1.155),(.143,1.187),(.130,1.216),(.112,1.243))]
    [ring(r,.017,(0,0,z),s,par=e) for r,z in((.092,1.285),(.098,1.315),(.090,1.345),(.070,1.372),(.040,1.392))];ball(.085,(0,0,1.32),s,par=e);[ball(.014,(.112*math.cos(a),.112*math.sin(a),1.262),pbr((.95,.91,.82),rough=.15,coat=1),par=e) for a in [k*2*math.pi/16 for k in range(16)]]
def doctor(e):
    c=paint((.10,.048,.022));base(e,c,.27);lathe([(.235,.08),(.235,.13),(.17,.24),(.145,.50),(.165,.72),(.185,.83),(.15,.92),(.075,.955),(.065,.99)],c,e);w=paint((.9,.86,.76));lathe([(.088,.945),(.092,.97),(.072,1.0)],w,e);head(e,1.10)
    k=paint((.09,.06,.045));lathe([(.20,1.150),(.208,1.158),(.200,1.170),(.125,1.176)],k,e);lathe([(.131,1.172),(.135,1.21),(.128,1.27),(.09,1.315),(.02,1.328)],k,e);ring(.1335,.012,(0,0,1.188),paint((.45,.05,.05)),par=e)
    # his bag, on the floor beside him
    b=empty((.30,-.20,0),(0,0,-16));b.parent=e;lm=paint((.22,.075,.022));box((.25,.13,.13),(0,0,.068),lm,bev=.025,par=b);o=cyl(.065,.235,(0,0,.135),lm,(0,90,0),bev=.02,par=b);box((.25,.016,.018),(0,0,.203),gold(),bev=.004,par=b);box((.035,.02,.03),(0,-.010,.195),gold(),bev=.004,par=b);o=ring(.045,.009,(0,0,.215),lm,(90,0,0),b);[box((.022,.137,.135),(q*.08,0,.069),paint((.17,.07,.025)),bev=.004,par=b) for q in(-1,1)]
def painter(e):
    c=paint((.012,.105,.125));base(e,c,.27);lathe([(.235,.08),(.24,.13),(.19,.26),(.115,.46),(.088,.60),(.100,.70),(.14,.79),(.125,.86),(.07,.91),(.052,.95),(.05,.99)],c,e);w=paint((.93,.89,.80));k=paint((.03,.025,.03))
    n=36;[box((.0385,.012,.075),(.2365*math.cos(a),.2365*math.sin(a),.155),w,(0,0,math.degrees(a)+90),bev=.003,par=e) for a in [i*2*math.pi/n for i in range(n)]];[box((.022,.016,.044),(.2425*math.cos(a),.2425*math.sin(a),.172),k,(0,0,math.degrees(a)+90),bev=.003,par=e) for i in range(n) if i%7 not in(2,6) for a in [(i+.5)*2*math.pi/n]]
    ring(.090,.010,(0,0,.605),gold(),par=e);head(e,1.09,.125);h=paint((.10,.04,.02));lathe([(.131,1.10),(.137,1.14),(.130,1.19),(.09,1.225),(.03,1.235)],h,e);curl(e,(0,0,1.225),.075,h,3,(0,0,0));ball(.05,(0,0,1.262),h,(1,1,.8),e);cyl(.0055,.17,(.03,-.02,1.275),gold(),(0,62,20),par=e);ball(.017,(.105,.005,1.318),pbr((.95,.91,.82),rough=.15,coat=1),par=e)
def notary(e):
    c=paint((.020,.022,.036));base(e,c,.33);lathe([(.29,.08),(.31,.14),(.335,.30),(.33,.45),(.27,.62),(.18,.74),(.095,.80),(.075,.84)],c,e);w=paint((.92,.88,.78));o=lathe([(.10,.795),(.105,.82),(.08,.85)],w,e)
    v=ball(.20,(0,-.165,.50),w,(.80,.86,1.12),e);[ball(.014,(0,-.338+.028*abs(z-.50)*4,z),gold(),par=e) for z in(.44,.53,.62)];bow(e,.775,-.135,paint((.55,.05,.06)));head(e,.955,.14)
    p=empty((-.36,-.24,.052),(0,0,24));p.parent=e;cyl(.042,.30,(0,0,0),w,(0,90,0),bev=.004,par=p);cyl(.030,.302,(0,0,0),paint((.62,.50,.34)),(0,90,0),par=p);cyl(.0445,.026,(0,0,0),paint((.62,.05,.05)),(0,90,0),par=p);cyl(.024,.012,(0,-.046,.004),paint((.55,.03,.03)),(90,0,0),bev=.004,par=p)
def major(e):
    c=paint((.30,.018,.016));base(e,c,.29);lathe([(.25,.08),(.25,.13),(.19,.24),(.165,.42),(.19,.62),(.245,.78),(.235,.86),(.13,.92),(.08,.945),(.075,.98)],c,e);g=gold();ring(.170,.017,(0,0,.43),g,par=e)
    for q in(-1,1):
        o=cyl(.082,.022,(q*.215,0,.872),g,(0,q*14,0),bev=.007,par=e);[cyl(.0085,.062,(q*.222+.078*math.cos(a),.078*math.sin(a),.838-q*.018*math.cos(a)),g,par=e,v=10) for a in [k*2*math.pi/18 for k in range(18)]]
        [ball(.0145,(q*.062,-(r_+.004),z),g,par=e) for z,r_ in((.52,.160),(.62,.176),(.72,.206),(.80,.228))]
    ring(.088,.014,(0,0,.955),paint((.03,.05,.16)),par=e);head(e,1.085);n=paint((.014,.024,.085));o=lathe([(.142,1.115),(.143,1.15),(.132,1.25),(.128,1.262),(.10,1.268),(.01,1.268)],n,e);o.rotation_euler=(0,0,0);ring(.1435,.012,(0,0,1.135),g,par=e);ring(.131,.007,(0,0,1.255),g,par=e);o=cyl(.10,.010,(0,-.115,1.112),paint((.03,.025,.03)),(14,0,0),bev=.004,par=e);o.scale=(1.15,.85,1);ball(.018,(0,-.143,1.19),g,par=e)
def row():
    random.seed(1);reset(hs=.5)
    for i,(f,s) in enumerate(((baroness,1),(doctor,1),(painter,1),(notary,1),(major,1))):
        e=empty(((i-2)*.77,-.0,0),(0,0,(-2,4,0,3,-6)[i]),s);f(e)
    plane(20,20,(0,3,0),pbr((.45,.33,.17)),(90,0,0));plane(20,20,(0,0,0),pbr((.30,.15,.07)));light((-2.2,-3,3.4),(0,0,.6),.5,330,(1,.93,.82));light((0,-1.2,4),(0,3,1.2),2.2,330,(1,.9,.75));light((0,-5,.75),(0,0,.75),1.6,150,(1,.95,.86));light((3,-1.0,2.0),(0,0,.6),.8,60,(.8,.9,1));cam((0,-7.2,1.75),(0,0,.70),84);lib.sc.camera.data.sensor_height*=.80
if __name__=='__main__':row();(layers if os.environ.get('EXR') else shot)('pawns',1600,760)
