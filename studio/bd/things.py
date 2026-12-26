from pawns import *
def E_(x,y,r=0,s=1,z=0):return empty((x,y,z),(0,0,r),s)
def bowler(e):
    k=paint((.10,.062,.045));lathe([(.0005,.010),(.17,.010),(.222,.022),(.240,.040),(.232,.044),(.205,.030),(.150,.022),(.142,.030)],k,e);lathe([(.142,.020),(.146,.06),(.143,.12),(.125,.175),(.08,.205),(.02,.213)],k,e);lathe([(.1475,.024),(.1495,.045),(.1475,.066)],paint((.42,.03,.03)),e);box((.05,.018,.048),(-.05,-.140,.046),paint((.42,.03,.03)),(0,0,-20),bev=.006,par=e)
def bag(e):
    lm=paint((.20,.07,.022));dk=paint((.10,.035,.012));g=gold();box((.40,.19,.18),(0,0,.095),lm,bev=.035,par=e);o=cyl(.092,.385,(0,0,.185),lm,(0,90,0),bev=.03,par=e);box((.40,.024,.024),(0,0,.283),g,bev=.006,par=e);box((.05,.03,.045),(0,-.014,.268),g,bev=.006,par=e)
    for q in(-1,1):box((.030,.200,.19),(q*.125,0,.097),dk,bev=.006,par=e);box((.036,.010,.03),(q*.125,-.103,.14),g,bev=.003,par=e)
    limb_([(-.085,0,.285),(-.085,0,.345),(-.03,0,.372),(.03,0,.372),(.085,0,.345),(.085,0,.285)],.011,dk,e)
def limb_(P,r,m,e):
    c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;s.order_u=3
    for q,p in zip(s.points,P):q.co=(*p,1)
    o=bpy.data.objects.new('l',c);lib.sc.collection.objects.link(o);return put(o,(0,0,0),(0,0,0),m,e)
def kepi(e):
    n=paint((.016,.030,.105));g=gold();lathe([(.150,.0),(.152,.05),(.140,.15),(.137,.166),(.11,.172),(.01,.168)],n,e);lathe([(.1535,.004),(.1555,.02),(.1535,.036)],paint((.42,.03,.03)),e);ring(.154,.006,(0,0,.040),g,par=e);ring(.139,.007,(0,0,.158),g,par=e);[ring(r,.0035,(0,0,.172),g,par=e) for r in(.05,.085)]
    o=lathe([(.10,.0),(.155,-.002),(.200,-.012),(.198,-.002),(.10,.008)],paint((.02,.018,.022)),e,96);o.location=(0,-.072,.004);o.rotation_euler=(D(9),0,0);o.scale=(.92,.95,1);limb_([(-.148,-.045,.030),(-.09,-.140,.026),(0,-.172,.022),(.09,-.140,.026),(.148,-.045,.030)],.0065,g,e);[ball(.013,(q*.150,-.045,.030),g,par=e) for q in(-1,1)];o=lathe([(.0005,.0),(.024,.0),(.022,.008),(.0005,.012)],g,e);o.rotation_euler=(D(94),0,0);o.location=(0,-.147,.10)
def epaul(e):
    g=gold();r=paint((.42,.03,.03));box((.112,.17,.014),(0,.09,.014),r,bev=.006,par=e);box((.080,.100,.018),(0,.122,.018),g,bev=.006,par=e);cyl(.013,.018,(0,.148,.032),g,bev=.006,par=e)
    lathe([(.0005,.006),(.088,.006),(.092,.016),(.086,.028),(.074,.022),(.0005,.022)],g,e);lib.sc.collection.objects[-1].location=(0,-.02,0);ring(.066,.006,(0,-.02,.026),g,par=e)
    for k in range(27):
        a=D(180+(k-1)*7.2);z=random.uniform(-.004,.004);limb_([(.084*math.cos(a),-.02+.084*math.sin(a),.022),(.108*math.cos(a),-.02+.108*math.sin(a),.026),(.128*math.cos(a),-.02+.128*math.sin(a),.012),(.128*math.cos(a)+z,-.075-.02+.128*math.sin(a),.008)],.0072,g,e)
def pearls(e):
    m=pbr((.95,.90,.80),rough=.12,coat=1);P=[(.235*math.cos(t)*(1+.10*math.sin(3*t)),.155*math.sin(t)+.030*math.sin(2*t)) for t in [i*2*math.pi/400 for i in range(401)]];d=0;last=None
    for p in P:
        if last is None or math.dist(p,last)>=.0345:ball(.0172,(*p,.0172),m,par=e);last=p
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
        a=D(205-i*30);x,y=.165*math.cos(a),.112*math.sin(a)+.008;m=pbr(c,rough=.25,coat=1);lathe([(.0005,.0),(.030,.0),(.032,.006),(.024,.014),(.013,.018),(.006,.026),(.0005,.029)],m,e);o=lib.sc.collection.objects[-1];o.location=(x,y,.013);o.rotation_euler=(0,0,i);o.scale=(1.1,.85,1)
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
def L_doctor():bag(E_(.03,.17,-10,.98));bowler(E_(-.12,-.19,18,.92));e=load('round_spectacles',(.225,-.235,0),(0,0,-24),1.0);d=max(e['dim']);e.scale=(.20/d,)*3
def L_painter():
    palette(E_(-.03,.10,-8,1.18));brush(E_(.21,-.14,-50,1.0),(.50,.02,.03));brush(E_(.20,-.24,-64,1.0),(.04,.14,.50));tube(E_(-.17,-.24,24,1.0))
def L_notary():scroll(E_(-.04,.12,12,1.0));inkwell(E_(.20,-.05,-14,1.05));bigbow(E_(-.13,-.24,-8,1.05));pen(E_(.12,-.27,-24,1.15))
def L_major():k=E_(0,.13,-22,1.12);k.rotation_euler=(D(-16),0,D(-22));k.location.z=.035;kepi(k);epaul(E_(-.17,-.255,152,.88));epaul(E_(.17,-.255,-152,.88))
def go(n):
    random.seed(1);reset(hs=1.5 if n=='major' else .9);globals()['L_'+n]();plane(6,6,(0,0,0),pbr(dict(baroness=(.80,.60,.64),doctor=(.76,.66,.50),painter=(.52,.72,.72),notary=(.60,.66,.76),major=(.86,.80,.62))[n],rough=1));light((-1.1,-.5,1.9),(0,0,0),.35,50,(1,.95,.86));light((1.2,-1.0,1.3),(0,0,.05),.9,14 if n!='major' else 26,(.9,.95,1));cam((0,-1.02,1.28),(0,-.03,.05),55);(layers if os.environ.get('EXR') else shot)('th_'+n,640,860)
if __name__=='__main__':go(sys.argv[1])
