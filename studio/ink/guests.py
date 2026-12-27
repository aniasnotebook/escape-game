"""who is who, told only by what belongs to them: no faces, no figures"""
from lib import *
import lib,sys,os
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
    m=aged('dark_wood',.5,(1,1,1),.0,.55,.55,.38,(.72,.50,.28),coat=.5,edge=.01,rot=90).copy();b=m.node_tree.nodes['Principled BSDF'];N=m.node_tree.nodes;L=m.node_tree.links.new
    x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[0].default_value=.88;L(b.inputs['Base Color'].links[0].from_socket,x.inputs[6]);x.inputs[7].default_value=(*[v*k for v in c],1);L(x.outputs[2],b.inputs['Base Color']);return m
gold=lambda:brass(.28)
def curl(e,loc,r,m,n=4,rot=(90,0,0)):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r*.19;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('NURBS');K=n*14;s.points.add(K-1);s.use_endpoint_u=True
    for i,p in enumerate(s.points):t=i/K;a=t*n*2*math.pi;p.co=(r*(1-t*.86)*math.cos(a),r*(1-t*.86)*math.sin(a),r*.75*t,1);p.radius=1-.25*t
    o=bpy.data.objects.new('c',c);lib.sc.collection.objects.link(o);return put(o,loc,rot,m,e)
def E_(x,y,r=0,s=1,z=0):return empty((x,y,z),(0,0,r),s)
def bowler(e):
    k=paint((.10,.062,.045));lathe([(.0005,.010),(.17,.010),(.222,.022),(.240,.040),(.232,.044),(.205,.030),(.150,.022),(.142,.030)],k,e);lathe([(.142,.020),(.146,.06),(.143,.12),(.125,.175),(.08,.205),(.02,.213)],k,e);lathe([(.1475,.024),(.1495,.045),(.1475,.066)],paint((.42,.03,.03)),e);box((.05,.018,.048),(-.05,-.140,.046),paint((.42,.03,.03)),(0,0,-20),bev=.006,par=e)
def bag(e):
    lm=paint((.110,.012,.018));dk=paint((.045,.006,.010));g=gold();box((.40,.19,.18),(0,0,.095),lm,bev=.035,par=e);o=cyl(.092,.385,(0,0,.185),lm,(0,90,0),bev=.03,par=e);box((.40,.024,.024),(0,0,.283),g,bev=.006,par=e);box((.05,.03,.045),(0,-.014,.268),g,bev=.006,par=e)
    for q in(-1,1):box((.030,.200,.19),(q*.125,0,.097),dk,bev=.006,par=e);box((.036,.010,.03),(q*.125,-.103,.14),g,bev=.003,par=e)
    limb_([(-.085,0,.285),(-.085,0,.345),(-.03,0,.372),(.03,0,.372),(.085,0,.345),(.085,0,.285)],.011,dk,e)
def limb_(P,r,m,e):
    c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;s.order_u=3
    for q,p in zip(s.points,P):q.co=(*p,1)
    o=bpy.data.objects.new('l',c);lib.sc.collection.objects.link(o);return put(o,(0,0,0),(0,0,0),m,e)
def kepi(e):
    n=paint((.016,.030,.105));g=gold();lathe([(.150,.0),(.152,.040),(.136,.096),(.128,.112),(.118,.118),(.104,.112),(.01,.104)],n,e);lathe([(.1535,.004),(.1555,.02),(.1535,.036)],paint((.42,.03,.03)),e);ring(.154,.006,(0,0,.040),g,par=e);ring(.129,.0035,(0,0,.112),paint((.42,.03,.03)),par=e)
    o=lathe([(.10,.0),(.155,-.002),(.200,-.012),(.198,-.002),(.10,.008)],paint((.02,.018,.022)),e,96);o.location=(0,-.108,.004);o.rotation_euler=(D(12),0,0);o.scale=(.70,.72,1);limb_([(-.148,-.045,.030),(-.09,-.140,.026),(0,-.172,.022),(.09,-.140,.026),(.148,-.045,.030)],.0065,g,e);[ball(.013,(q*.150,-.045,.030),g,par=e) for q in(-1,1)];o=lathe([(.0005,.0),(.024,.0),(.022,.008),(.0005,.012)],g,e);o.rotation_euler=(D(94),0,0);o.location=(0,-.150,.072)
def medal(e,cs):
    """a striped ribbon and a plain gold shield"""
    g=gold();box((.110,.018,.014),(0,.150,.010),g,bev=.004,par=e)
    for k in range(5):x=-.044+k*.022;flat([(x-.011,.145),(x+.011,.145),(x*.62+.007,.0),(x*.62-.007,.0)],.006,paint(cs[k%2]),e,.004,bev=0)
    box((.066,.016,.014),(0,-.004,.010),g,bev=.004,par=e);flat([(-.056,-.018),(0,-.006),(.056,-.018),(.056,-.075),(.036,-.115),(0,-.140),(-.036,-.115),(-.056,-.075)],.016,g,e,.002,bev=.005);flat([(-.038,-.034),(0,-.026),(.038,-.034),(.038,-.072),(.024,-.100),(0,-.118),(-.024,-.100),(-.038,-.072)],.004,paint((.05,.10,.32)),e,.017,bev=0)
def stetho(e):
    k=paint((.05,.10,.16));s=steel(.25);limb_([(-.075,.20,.012),(-.085,.13,.012),(-.03,.07,.012),(.0,.0,.012)],.0075,s,e);limb_([(.075,.20,.012),(.085,.13,.012),(.03,.07,.012),(.0,.0,.012)],.0075,s,e);[ball(.014,(q*.073,.205,.013),k,par=e) for q in(-1,1)];limb_([(0,.01,.013),(.0,-.08,.013),(-.09,-.13,.013),(-.12,-.06,.013),(-.20,-.05,.013),(-.235,-.13,.013)],.0095,k,e);o=lathe([(.0005,.0),(.036,.0),(.038,.008),(.030,.018),(.012,.024),(.0005,.025)],s,e);o.location=(-.24,-.165,0)
def board(e):
    """a small draughts board and its pieces"""
    f=paint((.20,.08,.03));box((.40,.40,.022),(0,0,.011),f,bev=.005,par=e);a,b=paint((.75,.55,.30)),paint((.14,.05,.03));[box((.058,.058,.004),(-.145+.058*i,-.145+.058*j,.0235),a if (i+j)%2 else b,bev=0,par=e) for i in range(6) for j in range(6)]
    for i,j,c in((0,0,1),(2,0,1),(1,1,1),(4,0,1),(3,3,0),(1,5,0),(5,5,0),(4,4,0)):cyl(.022,.014,(-.145+.058*i,-.145+.058*j,.032),paint((.85,.74,.52) if c else (.45,.03,.03)),bev=.004,par=e)
def lipstick(e):
    g=gold();c=lathe([(.0005,0),(.024,0),(.025,.004),(.025,.060),(.021,.062),(.021,.085),(.0005,.085)],g,e);lathe([(.0165,.084),(.017,.12),(.0155,.135),(.006,.150),(.0005,.151)],paint((.60,.03,.07)),e);o=lathe([(.0005,0),(.024,0),(.026,.004),(.026,.076),(.0005,.080)],paint((.05,.05,.07)),e);o.rotation_euler=(0,D(90),D(-35));o.location=(.045,-.06,.026)
def tweezers(e):
    s=steel(.22);[limb_([(-.15,0,.012),(-.06,q*.020,.012),(.05,q*.018,.012),(.16,q*.003,.012)],.0085,s,e) for q in(-1,1)];box((.05,.020,.018),(-.15,0,.012),s,bev=.005,par=e)
def ruler(e):
    y=paint((.80,.50,.08));k=pbr((.06,.04,.04),rough=.8);box((.36,.050,.008),(0,0,.005),y,bev=.002,par=e);[box((.0028,.022 if i%5 else .034,.0006),(-.165+.0165*i,.024-(.011 if i%5 else .017),.0093),k,bev=0,par=e) for i in range(21)]
def pearls(e):
    """a necklace left undone: a loose double bend, never a closed loop, a gold clasp at each end"""
    m=pbr((.95,.90,.80),rough=.12,coat=1);g=gold();P=[(-.24+.48*u-.05*math.sin(u*math.pi*3.1),.135*math.sin(u*math.pi*3.1+.35)*(1-.45*u)) for u in [i/500 for i in range(501)]];last=None;L=[]
    for p in P:
        if last is None or math.dist(p,last)>=.0262:L.append(p);last=p
    [ball(.0132,(*p,.0132),m,par=e) for p in L[1:-1]];[ball(.0105,(*p,.0110),g,par=e) for p in(L[0],L[-1])]
def fan(e,c=(.17,.012,.075)):
    w=paint((.50,.30,.14));n=15;V=[];cl=paint(c)
    for i in range(n):
        a=D(18+i*144/(n-1));z=.010+.005*(i%2);box((.30,.013,.004),(.15*math.cos(a),.15*math.sin(a),z),w,(0,0,math.degrees(a)),bev=.001,par=e)
    def f(bm):
        R0,R1=.165,.335;N=(n-1)*2;P=[]
        for i in range(N+1):
            a=D(18+i*144/N);z=.013+.013*(i%2);P.append((bm.verts.new((R0*math.cos(a),R0*math.sin(a),z)),bm.verts.new((R1*math.cos(a),R1*math.sin(a),z))))
        for a,b in zip(P,P[1:]):bm.faces.new((a[0],a[1],b[1],b[0]))
    o=mk(f,cl,(0,0,0),(0,0,0),e,False);o.modifiers.new('s','SOLIDIFY').thickness=.002
    for R_ in(.325,.180):limb_([(R_*math.cos(D(18+i*4.8)),R_*math.sin(D(18+i*4.8)),.024) for i in range(31)],.0042,gold(),e)
    cyl(.015,.022,(0,0,.014),gold(),bev=.004,par=e);limb_([(0,0,.012),(.02,-.06,.006),(-.01,-.11,.005)],.0035,gold(),e);[limb_([(-.01,-.11,.006),(-.01+k*.007,-.17,.005)],.003,gold(),e) if 0 else limb_([(-.01,-.105,.006),(-.01+k*.004,-.14,.006),(-.01+k*.008,-.175,.004)],.003,gold(),e) for k in range(-3,4)]
def palette(e):
    w=paint((.36,.16,.055))
    def f(bm):
        n=140;O=[]
        for i in range(n):
            t=2*math.pi*i/n;r=1-.34*math.exp(-((t-5.35)/.22)**2);O.append((.225*math.cos(t)*r,.165*math.sin(t)*r*(1+.10*math.cos(t))))
        top=[bm.verts.new((*p,.014)) for p in O];bot=[bm.verts.new((*p,.002)) for p in O];bm.faces.new(top);bm.faces.new(bot[::-1])
        for k in range(n):bm.faces.new((bot[k],bot[(k+1)%n],top[(k+1)%n],top[k]))
    mk(f,w,(0,0,0),(0,0,0),e,False)
    for i,c in enumerate(((.85,.82,.72),(.90,.55,.03),(.75,.20,.02),(.50,.02,.03),(.04,.14,.50),(.03,.30,.26),(.12,.28,.05))):
        a=D(205-i*30);x,y=.165*math.cos(a),.112*math.sin(a)+.008;m=pbr(c,rough=.25,coat=1);lathe([(.0005,.0),(.030,.0),(.032,.006),(.029,.013),(.018,.018),(.0005,.0195)],m,e);o=lib.sc.collection.objects[-1];o.location=(x,y,.013);o.rotation_euler=(0,0,i);o.scale=(1.1,.85,1)
    for x,y,c in((-.03,-.03,(.50,.02,.03)),(.06,.0,(.04,.14,.50)),(.015,-.075,(.90,.55,.03))):o=ball(.03,(x,y,.013),pbr(c,rough=.4),par=e);o.scale=(1.3,.7,.12)
def brush(e,c,L=.40):
    lathe([(.0005,-L*.62),(.0045,-L*.60),(.0095,-L*.12),(.0070,.0)],paint((.42,.03,.03) if c[0]<.3 else (.03,.09,.20)),e);o=lib.sc.collection.objects[-1];lathe([(.0072,.0),(.0085,.012),(.0085,.060),(.0105,.075)],steel(.25),e);p=lib.sc.collection.objects[-1];lathe([(.0105,.074),(.0135,.095),(.0095,.120),(.0008,.142)],pbr(c,rough=.6),e);q=lib.sc.collection.objects[-1]
    for v in(o,p,q):v.rotation_euler=(D(-90),0,0);v.location=(0,0,.014)
def tube(e,c=(.03,.30,.26)):
    m=pbr((.80,.80,.78),rough=.35)
    def f(bm):
        G=[]
        for i in range(13):
            t=i/12;w=.036-.0*t;h=.024*(1-t)**.6+.002;G.append([bm.verts.new((w*math.cos(a)*(1+.12*t),.15*t,h+.001+h*math.sin(a))) for a in [k*2*math.pi/28 for k in range(28)]])
        for a,b in zip(G,G[1:]):
            for k in range(28):bm.faces.new((a[k],a[(k+1)%28],b[(k+1)%28],b[k]))
        bm.faces.new(G[0][::-1]);bm.faces.new(G[-1])
    mk(f,m,(0,0,0),(0,0,0),e);box((.090,.018,.010),(0,.150,.006),m,bev=.003,par=e);cyl(.017,.030,(0,-.018,.025),paint((.03,.03,.035)),(90,0,0),bev=.003,par=e)
    o=lathe([(.0372,.0),(.0378,.004),(.0365,.040),(.0355,.044)],pbr(c),e);o.rotation_euler=(D(-90),0,0);o.location=(0,.028,.0225);o.scale=(1,.60,1)
def bigbow(e):
    m=paint((.36,.02,.028))
    for q in(-1,1):
        def f(bm):
            G=[];U,V=16,10
            for i in range(U+1):
                u=i/U;w=.028+.062*math.sin(u*1.75);row=[]
                for s in(1,-1):
                    for j in range(V+1):
                        v=-1+2*j/V;v*=s;row.append(bm.verts.new((q*(.015+.135*u),v*w,.034+s*(.004+.024*math.sin(math.pi*min(1,u*.85+.1)))*(1-.55*v*v)+.004*math.cos(v*9)*(1-u))))
                G.append(row)
            for a,b in zip(G,G[1:]):
                for j in range(len(a)):bm.faces.new((a[j],a[(j+1)%len(a)],b[(j+1)%len(a)],b[j]))
            bm.faces.new(G[-1])
        o=mk(f,m,(0,0,0),(0,0,0),e);o.modifiers.new('s','SUBSURF').render_levels=1
    box((.046,.060,.050),(0,0,.036),m,bev=.016,par=e)
def scroll(e):
    w=paint((.90,.83,.66));r=paint((.42,.025,.03));lathe([(.0,.0),(.047,.0),(.050,.004),(.050,.396),(.047,.40),(.0,.40)],w,e);o=lib.sc.collection.objects[-1];o.rotation_euler=(0,D(90),0);o.location=(-.20,0,.052)
    for q in(-1,1):c=curl(e,(q*.2015,0,.052),.036,pbr((.30,.20,.12)),3,(0,90,0));c.scale=(1,1,.05)
    cyl(.0525,.030,(0,0,.052),r,(0,90,0),bev=.002,par=e);[limb_([(q*.004,-.050,.060),(q*.03,-.085,.012),(q*.045,-.15,.004)],.006,r,e) for q in(-1,1)];o=lathe([(.0005,0),(.034,0),(.036,.006),(.028,.011),(.024,.008),(.0005,.009)],r,e);o.location=(0,-.050,.062);o.rotation_euler=(D(62),0,0)
def pen(e):
    k=paint((.02,.02,.03));g=gold();o=lathe([(.0005,0),(.0125,.004),(.0135,.05),(.0145,.13),(.0135,.17),(.0095,.19)],k,e);o.rotation_euler=(0,D(90),0);o.location=(-.1,0,.016);[ring(.0142,.0022,(x,0,.016),g,(0,90,0),e) for x in(.02,.035)]
    o=mk(lambda bm:bmesh.ops.create_cone(bm,cap_ends=True,radius1=.0095,radius2=.0008,depth=.05,segments=20),g,(.113,0,.014),(0,90,0),e);o.scale=(.45,1,1)
def inkwell(e):
    gl=paint((.03,.07,.16));o=box((.13,.13,.085),(0,0,.044),gl,bev=.018,par=e);cyl(.034,.03,(0,0,.10),gl,bev=.004,par=e);cyl(.040,.024,(0,0,.124),gold(),bev=.006,par=e);ball(.013,(0,0,.142),gold(),par=e);box((.082,.003,.045),(0,-.066,.044),paint((.90,.83,.66)),bev=0,par=e);text('INK',.026,(0,-.0685,.044),pbr((.05,.04,.05)),(90,0,0),.0004,par=e)
def L_baroness():
    pearls(E_(-.02,-.19,-6,1.0));fan(E_(.0,.03,-4,1.05))
def L_doctor():bag(E_(.03,.17,-10,.98));bowler(E_(-.14,-.19,18,.92));stetho(E_(.27,-.15,10,.88))
def L_painter():
    palette(E_(-.03,.10,-8,1.18));brush(E_(.21,-.14,-50,1.0),(.50,.02,.03));brush(E_(.20,-.24,-64,1.0),(.04,.14,.50));tube(E_(-.17,-.24,24,1.0))
def L_notary():scroll(E_(-.04,.12,12,1.0));inkwell(E_(.20,-.05,-14,1.05));bigbow(E_(-.13,-.24,-8,1.05));pen(E_(.12,-.27,-24,1.15))
def L_major():k=E_(0,.18,-22,1.08);k.rotation_euler=(D(-16),0,D(-22));k.location.z=.035;kepi(k);medal(E_(-.15,-.21,-12,1.12),((.42,.03,.03),(.85,.78,.60)));medal(E_(.13,-.21,10,1.12),((.04,.12,.34),(.85,.78,.60)))

def flat(P,t,m,e,z=0,rot=0,loc=(0,0),bev=.002):
    """a flat cut-out: outline P, thickness t"""
    def f(bm):
        lo=[bm.verts.new((x,y,0)) for x,y in P];hi=[bm.verts.new((x,y,t)) for x,y in P];bm.faces.new(hi);bm.faces.new(lo[::-1])
        for i in range(len(P)):j=(i+1)%len(P);bm.faces.new((lo[i],lo[j],hi[j],hi[i]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    o=mk(f,m,(*loc,z),(0,0,rot),e,False)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
    return o
def felt(e,c,band,brim=.225,crown=.125,h=.155,dent=1):
    """a soft hat: brim, crown with a crease, ribbon"""
    k=paint(c);lathe([(.0005,.008),(brim*.7,.008),(brim*.94,.018),(brim,.036),(brim*.965,.040),(brim*.84,.026),(crown*1.14,.020),(crown*1.08,.028)],k,e)
    o=lathe([(crown*1.08,.018),(crown*1.07,.06),(crown*.99,h*.80),(crown*.88,h*.97),(crown*.70,h),(crown*.42,h*(.86 if dent else 1.04)),(.012,h*(.78 if dent else 1.07))],k,e);o.scale=(.92,1.10,1);r=lathe([(crown*1.105,.022),(crown*1.11,.040),(crown*1.085,.066)],paint(band),e);r.scale=(.92,1.10,1);box((.018,.055,.050),(crown*1.03,-.01,.046),paint(band),bev=.005,par=e)
def felthat(e):
    k=paint((.62,.32,.08));lathe([(.0005,.004),(.150,.004),(.196,.0),(.200,.010),(.172,.034),(.150,.060),(.146,.10),(.132,.150),(.098,.188),(.05,.204),(.006,.207)],k,e);lathe([(.1525,.050),(.1535,.066),(.1495,.092)],paint((.06,.26,.18)),e);b=empty((.09,-.128,.078),(74,0,34),.72);b.parent=e;bigbow(b);[o.data.materials.clear() or o.data.materials.append(paint((.06,.26,.18))) for o in b.children]
def cbrush(e):
    w=paint((.40,.18,.06));P=[(.16*math.cos(t),.040*math.sin(t)) for t in [i*2*math.pi/40 for i in range(40)]];flat([(x if x<0 else x*1.0,y) for x,y in P],.022,w,e,.050,bev=.006);random.seed(4)
    for i in range(26):
        for j in range(5):
            x=-.135+i*.0108;y=-.026+j*.013
            if (x/.15)**2+(y/.034)**2<1:cyl(.0046,.05,(x,y,.025),pbr((.72,.58,.36),rough=.9),(random.uniform(-5,5),random.uniform(-5,5),0),r2=.0040,v=6,par=e)
def spool(e,c):
    w=paint((.62,.40,.18));[cyl(.036,.010,(0,0,z),w,bev=.002,par=e) for z in(.005,.085)];[ring(.0255+.001*(i%2),.0042,(0,0,.014+i*.0072),pbr(c,rough=.6),(random.uniform(-3,3),0,0),e) for i in range(10)]
def hatbox(e):
    a,b=paint((.50,.05,.12)),paint((.90,.80,.62));N=20
    for i in range(N):
        t=2*math.pi*(i+.5)/N;box((.0505,.012,.19),(.155*math.cos(t),.155*math.sin(t),.095),a if i%2 else b,(0,0,math.degrees(t)+90),bev=.001,par=e)
    lathe([(.0005,.185),(.166,.185),(.170,.19),(.170,.232),(.164,.240),(.0005,.242)],a,e);ring(.169,.005,(0,0,.194),gold(),par=e);g=empty((0,-.01,.243),(0,0,20),1.05);g.parent=e;bigbow(g);[o.data.materials.clear() or o.data.materials.append(b) for o in g.children]
def script(e):
    [box((.19,.26,.004),(.002*i,.001*i,.003+i*.0042),pbr((.90,.84,.70),rough=.8),(0,0,(i*37%5)-2),bev=.0005,par=e) for i in range(5)];k=pbr((.10,.05,.06),rough=.8);text('ACT ONE',.030,(.008,.085,.0235),k,ex=.0002,par=e);[box((.13-.03*(i%3),.005,.0004),(.008-.015*(i%3)/2,.045-.024*i,.0232),k,bev=0,par=e) for i in range(6)]
def ringbox(e):
    c=paint((.05,.08,.26));v=pbr((.86,.80,.70),rough=.9);box((.13,.11,.052),(0,0,.026),c,bev=.010,par=e);box((.108,.088,.012),(0,0,.051),v,bev=.005,par=e);box((.13,.040,.105),(0,.070,.100),c,(-16,0,0),bev=.010,par=e);box((.108,.010,.084),(0,.048,.098),v,(-16,0,0),bev=.004,par=e);ring(.026,.0042,(0,0,.070),gold(),(90,0,0),e);o=gem(.022,(0,0,.108),(8,0,0),dia());o.parent=e
def tin(e):
    b=paint((.05,.22,.30));g=gold();box((.150,.100,.045),(0,0,.0225),b,bev=.010,par=e);box((.156,.106,.022),(0,0,.050),b,bev=.008,par=e);box((.120,.062,.002),(0,0,.0615),pbr((.90,.84,.68),rough=.8),bev=0,par=e);text('TALC',.036,(0,0,.0628),pbr((.08,.05,.06)),ex=.0003,par=e)
def books(e,cols=((.40,.05,.05),(.05,.22,.20),(.10,.12,.34))):
    z=0
    for i,c in enumerate(cols):
        g=empty((0,0,z),(0,0,(i*53%19)-9));g.parent=e;w,d,h=.30-.025*i,.215-.015*i,.050;k=paint(c);[box((w,d,.006),(0,0,q),k,bev=.002,par=g) for q in(.003,h-.003)];box((.008,d,h),(-w/2,0,h/2),k,bev=.003,par=g);box((w-.012,d-.014,h-.010),(-.002,0,h/2),pbr((.88,.80,.62),rough=.9),bev=0,par=g);[box((.0015,.004,h+.0005),(-w/2-.004,q*d,h/2),gold(),bev=0,par=g) for q in(-.3,.3)];box((w*.99,.0015,.001),(0,-d/2+.010,h),gold(),bev=0,par=g);z+=h
def lantern(e,s=1.2):
    o=load('Lantern_01',(0,0,0),s=s);o.parent=e
def cap(e):
    n=paint((.025,.055,.20));g=gold();lathe([(.150,.0),(.152,.045),(.150,.05)],n,e);o=lathe([(.150,.045),(.178,.085),(.182,.10),(.165,.112),(.08,.116),(.006,.116)],n,e);lathe([(.1535,.004),(.1555,.022),(.1535,.040)],paint((.50,.05,.04)),e);o=lathe([(.10,.0),(.155,-.002),(.205,-.014),(.203,-.004),(.10,.008)],paint((.02,.018,.022)),e,96);o.location=(0,-.108,.004);o.rotation_euler=(D(12),0,0);o.scale=(.70,.72,1)
    limb_([(-.148,-.045,.040),(-.09,-.143,.036),(0,-.176,.032),(.09,-.143,.036),(.148,-.045,.040)],.0065,g,e);[ball(.012,(q*.150,-.045,.040),g,par=e) for q in(-1,1)];box((.075,.010,.034),(0,-.166,.078),g,(-20,0,0),bev=.004,par=e)
def tickets(e):
    for i,c in enumerate(((.86,.66,.30),(.80,.42,.28),(.88,.80,.58))):
        g=empty((.02*i,.018*i,.002+.004*i),(0,0,-14+15*i));g.parent=e;box((.20,.095,.003),(0,0,0),pbr(c,rough=.8),bev=.0005,par=g);k=pbr((.16,.07,.05),rough=.8);[box((a,b,.0006),(x,y,.0018),k,bev=0,par=g) for a,b,x,y in((.18,.0025,0,.040),(.18,.0025,0,-.040),(.0025,.08,-.09,0),(.0025,.08,.09,0),(.10,.010,-.02,.015),(.07,.005,-.035,-.010))];[cyl(.0065,.0036,(x,y,.0004),pbr((.05,.04,.05)),par=g) for x,y in((.066,.018),(.066,-.016))]
def watch(e):
    g=gold();cyl(.062,.016,(0,0,.009),g,bev=.005,par=e);f=empty((0,0,.0175));f.parent=e;dial(f,.052,8,20);ring(.057,.005,(0,0,.018),g,par=e);cyl(.008,.020,(0,.072,.009),g,(90,0,0),par=e);ring(.014,.003,(0,.090,.009),g,par=e);[ring(.0095,.0022,(.016+.0135*i,.108+.030*math.sin(i*.55),.007),g,(0 if i%2 else 75,0,30),par=e) for i in range(13)]
def handbag(e):
    c=paint((.30,.06,.22));P=[(-.15,0),(.15,0),(.165,.06),(.135,.16),(.10,.185),(-.10,.185),(-.135,.16),(-.165,.06)];o=flat(P,.095,c,e,0,bev=.016);o.rotation_euler=(D(90),0,0);o.location=(0,.047,0);[box((.215,.018,.018),(0,q*.013,.190),gold(),bev=.005,par=e) for q in(-1,1)];[box((.046,.022,.022),(0,-.002,.208),gold(),bev=.006,par=e)];limb_([(-.10,0,.19),(-.10,0,.27),(-.04,0,.315),(.04,0,.315),(.10,0,.27),(.10,0,.19)],.009,c,e);box((.30,.004,.004),(0,-.050,.115),gold(),bev=.001,par=e)
def notebook(e):
    k=paint((.05,.22,.20));box((.17,.235,.020),(0,0,.010),pbr((.90,.84,.70),rough=.8),bev=.002,par=e);box((.176,.24,.004),(0,0,.001),k,bev=.001,par=e);[ring(.011,.0022,(-.070+i*.0155,.115,.012),steel(.3),(0,90,0),e) for i in range(10)];i_=pbr((.16,.20,.45),rough=.8);[box((.13-.035*(i%3),.0035,.0004),(-.008*(i%3),.078-.022*i,.0204),i_,bev=0,par=e) for i in range(8)]
def pencil(e,c=(.80,.42,.04)):
    cyl(.0095,.20,(0,0,.010),paint(c),(0,90,0),v=6,par=e);cyl(.0098,.018,(-.108,0,.010),gold(),(0,90,0),par=e);cyl(.009,.018,(-.125,0,.010),pbr((.72,.25,.25)),(0,90,0),bev=.003,par=e);cyl(.0095,.028,(.114,0,.010),pbr((.82,.62,.38)),(0,90,0),r2=.003,par=e);cyl(.003,.010,(.132,0,.010),pbr((.05,.05,.06)),(0,90,0),r2=.0004,par=e)
def notes(e):
    for j in range(2):
        g=empty((.03*j,.02*j,.045*j),(0,0,8-18*j));g.parent=e;box((.215,.105,.044),(0,0,.022),pbr((.48,.58,.42),rough=.8),bev=.002,par=g);[box((.2155,.1055,.0008),(0,0,.006+.0045*i),pbr((.22,.30,.20)),bev=0,par=g) for i in range(9)];box((.18,.075,.001),(0,0,.0445),pbr((.30,.42,.27)),bev=0,par=g);box((.17,.065,.001),(0,0,.0449),pbr((.52,.62,.45)),bev=0,par=g);box((.045,.108,.0465),(0,0,.022),pbr((.88,.78,.55),rough=.8),bev=.001,par=g)
def cane(e):
    lathe([(.0005,-.30),(.008,-.298),(.0095,-.27),(.012,.24),(.0125,.27)],paint((.05,.03,.025)),e);o=lib.sc.collection.objects[-1];p=lathe([(.0125,.255),(.018,.262),(.0165,.285),(.030,.310),(.033,.335),(.022,.360),(.0005,.366)],steel(.22),e);q=lathe([(.0005,-.315),(.0095,-.312),(.010,-.275)],gold(),e)
    for v in(o,p,q):v.rotation_euler=(0,D(90),0);v.location=(0,0,.034)
def briefcase(e):
    c=paint((.32,.12,.035));d=paint((.16,.055,.018));box((.36,.10,.24),(0,0,.12),c,bev=.016,par=e);box((.362,.106,.135),(0,-.004,.178),d,bev=.014,par=e)
    for q in(-1,1):box((.034,.112,.17),(q*.10,-.004,.165),c,bev=.004,par=e);box((.044,.012,.036),(q*.10,-.062,.088),gold(),bev=.004,par=e)
    limb_([(-.055,0,.245),(-.050,0,.285),(.050,0,.285),(.055,0,.245)],.010,d,e)
def tie(e):
    a,b=paint((.05,.10,.30)),paint((.75,.52,.16));n=11
    for i in range(n):
        y0,y1=-.20+i*.034,-.20+(i+1)*.034;w=lambda y:.050-.030*((y+.20)/.374);flat([(-w(y0),y0-.012),(w(y0),y0+.012),(w(y1),y1+.012),(-w(y1),y1-.012)],.008,b if i%3==2 else a,e,bev=0)
    flat([(-.050,-.212),(.050,-.188),(.0,-.245)],.008,a,e,bev=0);flat([(-.030,.215),(.030,.215),(.018,.165),(-.018,.165)],.024,a,e,bev=.005)
def crumple(e):
    m=pbr((.90,.84,.70),rough=.9);random.seed(6)
    def f(bm):
        bmesh.ops.create_icosphere(bm,subdivisions=3,radius=.052)
        for v in bm.verts:v.co*=random.uniform(.80,1.12)
    mk(f,m,(0,0,.046),(0,0,0),e,False)
def flatcap(e):
    """a cloth cap: flat top, short peak in front, one stitched seam"""
    k=paint((.20,.12,.055));o=lathe([(.140,-.02),(.144,.015),(.166,.045),(.160,.082),(.11,.098),(.02,.102),(.0005,.102)],k,e);o.scale=(1,1.10,1);v=lathe([(.10,.0),(.155,-.002),(.205,-.012),(.203,-.002),(.10,.010)],paint((.09,.055,.03)),e);v.location=(0,-.088,.014);v.scale=(.66,.52,1);v.rotation_euler=(D(14),0,0)
def keys(e):
    ring(.075,.0055,(0,0,.012),steel(.3),par=e)
    for i,(a,s,m) in enumerate(((-70,1.35,brass(.25)),(-38,1.2,steel(.3)),(-105,1.25,steel(.35)),(-8,1.05,brass(.3)))):k=key((.150*math.cos(D(a)),.150*math.sin(D(a)),.014+.007*i),(0,0,a),s,m);k.parent=e
def mug(e):
    w=paint((.10,.22,.42));lathe([(.0005,.0),(.050,.0),(.055,.006),(.056,.105),(.0585,.110),(.052,.108),(.050,.095),(.0005,.092)],w,e);cyl(.050,.002,(0,0,.094),pbr((.16,.07,.03),rough=.15),par=e);limb_([(.054,0,.090),(.090,0,.088),(.094,0,.050),(.086,0,.028),(.054,0,.026)],.007,w,e);ring(.0572,.0022,(0,0,.107),pbr((.03,.05,.10)),par=e)
def umbrella(e):
    k=paint((.03,.09,.09));N=8;prof=[(.006,-.30),(.014,-.27),(.026,-.12),(.036,.05),(.040,.13),(.026,.165),(.014,.185)]
    def f(bm):
        V=[]
        for r,z in prof:V.append([bm.verts.new((r*(1+.30*math.cos(N*t))*math.cos(t+z*3),r*(1+.30*math.cos(N*t))*math.sin(t+z*3),z)) for t in [j*2*math.pi/64 for j in range(64)]])
        for a,b in zip(V,V[1:]):
            for j in range(64):bm.faces.new((a[j],a[(j+1)%64],b[(j+1)%64],b[j]))
    o=mk(f,k,(0,0,.046),(0,90,0),e);cyl(.0055,.60,(-.03,0,.046),steel(.3),(0,90,0),par=e);cyl(.031,.014,(.055,0,.046),paint((.50,.05,.04)),(0,90,0),bev=.002,par=e);limb_([(.18,0,.046),(.29,0,.046),(.355,0,.046),(.385,-.045,.046),(.35,-.085,.046),(.315,-.072,.046)],.0125,paint((.46,.22,.07)),e)
def spec_(e,s=.22):
    o=load('round_spectacles',(0,0,0));d=max(o['dim']);o.scale=(s/d,)*3;o.parent=e
def spanner(e,s=1):
    import stills;o=set(bpy.data.objects);stills.wrench(0,0,0,.012,s)
    for q in bpy.data.objects:
        if q not in o and q.parent is None:q.parent=e
def bulb(e):
    o=lathe([(.0005,-.062),(.030,-.054),(.056,-.022),(.060,.010),(.046,.046),(.028,.070),(.024,.086)],pbr((1,.86,.42),rough=.15,coat=1,emit=.35,ecol=(1,.75,.30)),e);p=lathe([(.025,.082),(.027,.090),(.025,.098),(.027,.106),(.025,.114),(.027,.122),(.020,.132),(.008,.140),(.0005,.141)],gold(),e)
    for v in(o,p):v.rotation_euler=(D(-80),0,24*math.pi/180);v.location=(0,0,.060)
# whole people, as the things they put down: each laid out on a square about .9 wide
def L_count():felt(E_(-.12,.18,-14,.98),(.045,.040,.055),(.42,.03,.04));board(E_(.11,-.20,-16,.84))
def L_abbott():felthat(E_(-.05,.11,-12,1.15));cbrush(E_(.10,-.25,14,1.15));a=E_(-.25,-.16,30,1.1,.04);a.rotation_euler=(D(90),0,D(30));spool(a,(.55,.05,.08));b=E_(-.13,-.30,0,1.0,.036);b.rotation_euler=(D(90),0,D(-35));spool(b,(.05,.30,.36))
def L_volkonsky():hatbox(E_(-.07,.13,8,1.12));lipstick(E_(.21,-.12,-20,1.25));script(E_(-.07,-.235,10,.92))
def L_keller():ringbox(E_(-.10,.10,-14,1.65));tweezers(E_(.19,.08,62,1.15));tin(E_(-.13,-.21,-10,1.45));[gem(r,(x,y,r*.75),(18,a,0),m) for x,y,r,a,m in((.13,-.15,.040,8,pbr((.10,.75,.30),0,0,.88,2.2)),(.225,-.21,.030,-10,pbr((.10,.75,.30),0,0,.88,2.2)))]
def L_professor():books(E_(-.07,.10,8,1.25));lantern(E_(.235,.06,-12),1.45);notebook(E_(-.03,-.21,-20,.85));pencil(E_(.18,-.20,28,1.1),(.45,.05,.04))
def L_bastien():k=E_(-.02,.13,-18,1.12);k.rotation_euler=(D(-26),0,D(-18));k.location.z=.075;cap(k);watch(E_(-.14,-.21,75,1.35));tickets(E_(.13,-.22,10,1.05))
def L_croft():handbag(E_(-.05,.13,-10,1.20));notebook(E_(.15,-.18,-14,1.0));pencil(E_(-.12,-.20,24,1.15))
def L_baron():felt(E_(-.03,.12,-16,1.12),(.050,.050,.060),(.05,.12,.40),dent=1);notes(E_(-.13,-.20,-8,1.05));cane(E_(.10,-.17,52,1.05))
def L_vane():briefcase(E_(-.03,.13,-8,1.15));tie(E_(-.16,-.19,-62,1.0));crumple(E_(.19,-.16,0,1.35))
def L_abel():k=E_(-.02,.17,-14,1.15);k.rotation_euler=(D(-15),0,D(-14));k.location.z=.05;flatcap(k);keys(E_(.10,-.12,8,1.0));mug(E_(-.21,-.19,20,1.15))
def L_pike():umbrella(E_(.0,.17,14,1.05));ruler(E_(-.13,-.08,16,.95));spanner(E_(.02,-.26,8),1.30);bulb(E_(.24,-.10,0,1.15))
ROWS={'m':['baroness','doctor','painter','notary','major'],'t':['count','abbott','volkonsky','keller','professor','bastien'],'l':['croft','baron','vane','abel','pike']}
BG=dict(baroness=(.80,.52,.56),doctor=(.72,.62,.44),painter=(.42,.68,.68),notary=(.50,.58,.72),major=(.74,.84,.95),count=(.50,.58,.72),abbott=(.72,.66,.46),volkonsky=(.42,.66,.70),keller=(.84,.66,.46),professor=(.56,.66,.52),bastien=(.84,.74,.48),croft=(.80,.70,.50),baron=(.62,.56,.72),vane=(.52,.68,.66),abel=(.82,.60,.46),pike=(.84,.76,.50))
def allhero():
    for o in lib.sc.objects:
        if o.type in('MESH','CURVE','FONT'):o['hero']=1
def one(n):
    """one guest, on a plain square"""
    random.seed(1);reset(800,801,hs=float(os.environ.get('HS','.42')));globals()['L_'+n]();plane(6,6,(0,0,0),pbr(tuple(.68*v+.32*.95 for v in BG[n]),rough=1));light((-1.0,.35,1.55),(0,0,0),.10,float(os.environ.get('KP','75')),(1,.96,.88));light((1.0,-1.2,1.5),(0,0,.05),.7,16,(.9,.95,1));cam((0,-1.02,1.28),(0,-.015,.07),dict(doctor=64,vane=65,baron=64,count=66,painter=70,abbott=67,volkonsky=67,major=66,pike=68,abel=70).get(n,72));out('c_'+n)
if __name__=='__main__':
    for n in sys.argv[1:]:one(n)
