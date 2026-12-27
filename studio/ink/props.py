"""THE FIXED SET. Every object of every card comes from here, once, at the level of the approved chest.
Rule: a fine model from m/ when there is one; otherwise built here with its real parts (seams, hinges, rivets, folds, mouldings).
One wood, one leather, one cloth, one brass, one enamel. Nothing is improvised inside a scene."""
import sys,os,math,random,bpy,bmesh
from mathutils import Vector,Matrix,noise
import lib
_box,_aged,_cyl=lib.box,lib.aged,lib.cyl
from lib import mk,empty,load,light,ring,ball,text,hero,pbr,tex,D,R
# ------------------------------------------------ materials
TONE=dict(oak=(2.05,1.74,1.0),dark=(1.25,.88,.52),grey=(1.35,1.42,1.30),blue=(.36,1.05,1.95),red=(1.35,.42,.26),floor=(1.55,1.36,.90))
_W={}
def wood(tone='oak',along='y'):
    """the wood under the approved chest. The grain follows local y on all four long faces"""
    tone_=tone;tone=tone if along=='y' else tone+'|z'
    k=(tone,len(bpy.data.materials)and bpy.data.materials[0].name)
    try:
        if _W.get(tone) and _W[tone].name:return _W[tone]
    except ReferenceError:pass
    m=_aged('dark_wood',.62,TONE[tone_],.30 if tone_=='oak' else .14,.3,.8,.36,(.8,.58,.27),coat=.18,sat=.82 if tone_!='blue' else 1.0,rot=0);n=m.node_tree;N=n.nodes;L=n.links.new;mp=N['Mapping']
    s=N.new('ShaderNodeSeparateXYZ');c=N.new('ShaderNodeCombineXYZ');a=N.new('ShaderNodeMath');src=mp.inputs[0].links[0].from_socket;L(src,s.inputs[0]);I,J=(2,1) if along=='y' else (1,2);L(s.outputs[0],a.inputs[0]);L(s.outputs[I],a.inputs[1]);L(a.outputs[0],c.inputs[1]);L(s.outputs[J],c.inputs[0]);L(c.outputs[0],mp.inputs[0])
    for q in N:
        if q.type=='TEX_IMAGE':q.projection='FLAT'
    m['wood']=1;m['tone']=tone_;_W[tone]=m;return m
def leather(c,k=1):return _aged('brown_leather',.35,c,.05,.18,.4,.6,(.6,.45,.3))
def cloth(c,s=.30):return tex('linen2',s,tint=c,rough=.95)
def wool(c):return tex('linen2',.16,tint=c,rough=.98)
def brass(q=.3):return pbr((.78,.46,.12),.9,q)
def iron():return pbr((.030,.034,.045),.2,.5)
def steel(q=.35):return pbr((.52,.54,.58),.85,q)
def enamel(c):return pbr(c,rough=.42,coat=.25)
def ink_():return pbr((.03,.02,.02),rough=.9)
# ------------------------------------------------ boards
_raw=_box;_rawcyl=_cyl
def _box(d,loc=(0,0,0),mat=None,rot=(0,0,0),bev=.004,par=None):
    """one piece. In wood its grain runs along its length, as a joiner cuts it; in brick its courses lie flat"""
    if mat is not None and mat.name.startswith('brick'):import backs;return _raw(d,loc,backs.rows((.40,.13,.08),(.30,.095,.065),(.13,.075,.06)),rot,bev,par)
    if mat is None or not mat.get('wood'):return _raw(d,loc,mat,rot,bev,par)
    ax=max(range(3),key=lambda i:d[i]);e=Matrix.Rotation(D(rot[2]),4,'Z')@Matrix.Rotation(D(rot[1]),4,'Y')@Matrix.Rotation(D(rot[0]),4,'X')
    Q={0:Matrix.Rotation(D(90),4,'Z'),1:Matrix.Identity(4),2:Matrix.Rotation(D(90),4,'X')}[ax];dd={0:(d[1],d[0],d[2]),1:tuple(d),2:(d[0],d[2],d[1])}[ax]
    o=_raw(dd,(0,0,0),mat,(0,0,0),bev,par);o.matrix_basis=Matrix.Translation(Vector(loc))@e@Q;return o
def alongz(m):return wood(m['tone'],'z') if m is not None and m.get('wood') and m.get('tone') else m
def _cyl(r,h,loc=(0,0,0),mat=None,*a,**k):return _rawcyl(r,h,loc,alongz(mat) if h>r*2 else mat,*a,**k)
def box(d,loc=(0,0,0),mat=None,rot=(0,0,0),bev=.004,par=None):
    if mat is None or not mat.get('wood'):return _box(d,loc,mat,rot,bev,par)
    who=sys._getframe(1).f_code.co_name;solid=who in('room','panel');ax=2 if solid and d[2]>.25 else max(range(3),key=lambda i:d[i]);e=Matrix.Rotation(D(rot[2]),4,'Z')@Matrix.Rotation(D(rot[1]),4,'Y')@Matrix.Rotation(D(rot[0]),4,'X')
    P={0:Matrix.Rotation(D(90),4,'Z'),1:Matrix.Identity(4),2:Matrix.Rotation(D(90),4,'X')}[ax];dd={0:(d[1],d[0],d[2]),1:tuple(d),2:(d[0],d[2],d[1])}[ax]
    def one(dims,off):
        b=_raw(dims,(0,0,0),mat,(0,0,0),min(bev or .001,min(dims)*.3),par);M=Matrix.Translation(Vector(loc))@e@P@Matrix.Translation(Vector(off))
        b.matrix_basis=M;return b
    w,L,t=dd
    big,k=(w,0) if w>=t else (t,2)
    if big>.24 and min(w,t)<.13 and not solid:           # a wide panel is several boards side by side
        n=max(2,round(big/.155));u=big/n;r=None
        for i in range(n):
            of=[0,0,0];of[k]=-big/2+u*(i+.5);q=[w,L,t];q[k]=u-.0035;r=one(tuple(q),of)
        return r
    return one(dd,(0,0,0))
def cyl(r,h,loc=(0,0,0),mat=None,rot=(0,0,0),r2=None,v=48,bev=0,par=None):return _cyl(r,h,loc,mat,rot,r2,v,bev,par)
def aged(name,*a,**k):
    if name in('planks','wood_table_worn','dark_wood','old_wood_floor'):
        t=(a[1] if len(a)>1 else k.get('tint',(1,1,1)));lum=sum(t)/3
        if name=='planks':return wood('blue' if t[2]>t[0]*1.3 else 'grey' if abs(t[0]-t[2])<.1 else 'oak')
        return wood('dark' if name=='dark_wood' and lum<1 else 'oak')
    return _aged(name,*a,**k)
def oak():return wood('oak')
def dark():return wood('dark')
# ------------------------------------------------ shapes
def tube(P,r,m,par=None,cyc=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=cyc
    for p,q in zip(s.points,P):p.co=(*q,1)
    o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);c.materials.append(m);o.parent=par;return o
def lathe(P,m,loc=(0,0,0),rot=(0,0,0),par=None,n=48,wave=None):
    """turned on a lathe: P = [(radius, height)...]"""
    def f(bm):
        V=[[bm.verts.new((r*(1+(wave(i/n,j) if wave else 0))*math.cos(2*math.pi*i/n),r*(1+(wave(i/n,j) if wave else 0))*math.sin(2*math.pi*i/n),z)) for i in range(n)] for j,(r,z) in enumerate(P)]
        for a,b in zip(V,V[1:]):
            for i in range(n):bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
        if P[0][0]>1e-4:bm.faces.new(V[0][::-1])
        if P[-1][0]>1e-4:bm.faces.new(V[-1])
    R_=max(p[0] for p in P);o=mk(f,alongz(m) if abs(P[-1][1]-P[0][1])>R_*2 else m,loc,rot,par,True);s=o.modifiers.new('e','EDGE_SPLIT');s.split_angle=D(38);return o
def sheetm(f,U,V,m,loc=(0,0,0),rot=(0,0,0),par=None,th=.004,sm=True):
    """a surface f(u,v)->xyz, u,v in 0..1"""
    def g(bm):
        A=[[bm.verts.new(f(i/U,j/V)) for i in range(U+1)] for j in range(V+1)]
        for a,b in zip(A,A[1:]):
            for i in range(U):bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    o=mk(g,m,loc,rot,par,sm)
    if th:s=o.modifiers.new('s','SOLIDIFY');s.thickness=th;s.offset=0
    return o
def nz(x,y,z=0):return noise.noise(Vector((x,y,z)))
def stitches(P,m,par,n=None,L=.007,w=.0014):
    """small dashes along a line of points"""
    P=[Vector(p) for p in P];S=[0]
    for a,b in zip(P,P[1:]):S.append(S[-1]+(b-a).length)
    n=n or max(3,int(S[-1]/(L*1.9)))
    for i in range(n):
        s=(i+.5)/n*S[-1];k=max(j for j in range(len(P)-1) if S[j]<=s+1e-9);d=(P[k+1]-P[k]);t=(s-S[k])/max(d.length,1e-9);c=P[k]+d*t;d.normalize();tube([tuple(c-d*L/2),tuple(c+d*L/2)],w,m,par)
def knob(loc,rot,par=None,s=1,rose=1):
    b=brass(.25)
    lathe([(0,0),(.034,0),(.036,.004),(.030,.008),(.022,.010),(.013,.016),(.011,.028),(.017,.036),(.028,.044),(.032,.054),(.030,.064),(.020,.071),(0,.073)],b,loc,rot,par).scale=(s,)*3
def keyhole(loc,rot=(90,0,0),par=None,s=1):
    e=empty(loc,rot,s);e.parent=par;b=brass(.25);k=ink_();lathe([(0,0),(.020,0),(.021,.003),(.016,.005),(0,.005)],b,(0,.0,0),(0,0,0),e).scale=(1,1.5,1);_cyl(.0055,.002,(0,.006,.0056),k,par=e);_box((.005,.018,.002),(0,-.006,.0056),k,bev=0,par=e)
def rivets(L,m,rot=(90,0,0),par=None,r=.006):
    for p in L:lathe([(r*1.25,0),(r*1.2,r*.35),(r*.8,r*.8),(0,r)],m,p,rot,par,12)
# ------------------------------------------------ luggage: the fine suitcase, dyed, strapped, open or shut
def _case(col,parts,par,labels=False):
    e=load('vintage_suitcase',(0,0,0),(0,0,0),1,only=parts,ground=False);l=None
    for n in e['parts']:
        o=bpy.data.objects[n];o.data=o.data.copy()
        if 'clasp' in n:continue
        m=o.data.materials[0].copy();N=m.node_tree.nodes;b=N['Principled BSDF'];i=b.inputs['Base Color'];x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1
        h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=.0;h.inputs['Value'].default_value=2.0;m.node_tree.links.new(i.links[0].from_socket,h.inputs['Color']);m.node_tree.links.new(h.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*col,1);m.node_tree.links.new(x.outputs[2],i);o.data.materials[0]=m
    return e
HAV,NVY,GREEN,RED_,OCH,TEAL=(.66,.185,.060),(.06,.13,.36),(.12,.34,.20),(.55,.07,.07),(.92,.50,.10),(.04,.36,.38)
def strap(e,x,d,h,y0,c=(.42,.20,.10),z1=None,buck=.62):
    """a leather strap right round the case at x, stitched both sides, its buckle in front"""
    l=leather(c);b=brass(.25);th=pbr((.86,.72,.44),rough=.9);w=.034;F=y0-d/2;B=y0+d/2;r=.010
    P=[(F-.002,.006),(F-.004,h*.5),(F-.002,h-r),(F+r,h+.004),(y0,h+.006),(B-r,h+.004),(B+.002,h-r),(B+.002,.006)]
    sheetm(lambda u,v:(x+(u-.5)*w,P[min(int(v*7),6)][0]*(1-(v*7-min(int(v*7),6)))+P[min(int(v*7),6)+1][0]*(v*7-min(int(v*7),6)),P[min(int(v*7),6)][1]*(1-(v*7-min(int(v*7),6)))+P[min(int(v*7),6)+1][1]*(v*7-min(int(v*7),6))),4,28,l,par=e,th=.005)
    for q in(-1,1):stitches([(x+q*w*.38,F-.0075,.012),(x+q*w*.38,F-.0085,h*.5),(x+q*w*.38,F-.0070,h-.014)],th,e,L=.008,w=.0012)
    z=h*buck;[tube([(x-.024,F-.011,z-.020),(x+.024,F-.011,z-.020),(x+.024,F-.011,z+.020),(x-.024,F-.011,z+.020)],.0034,b,e,True)];tube([(x,F-.012,z+.020),(x,F-.016,z),(x,F-.012,z-.020)],.0026,b,e)
    _box((w*.9,.005,.075),(x+.002,F-.0105,z-.055),l,(2,2,0),bev=.003,par=e);_box((w*1.25,.008,.012),(x,F-.0125,z-.046),l,bev=.003,par=e);[_cyl(.0022,.002,(x+.002,F-.0140,z-.066-i*.013),ink_(),(90,0,0),par=e) for i in range(2)]
def rope_(C,r,par=None,step=1,col=(.70,.52,.26)):
    m=pbr(col,rough=.95);k=ink_();C=[Vector(p) for p in C]
    if len(C)>3:
        Q=[C[0]*2-C[1]]+C+[C[-1]*2-C[-2]];S=[]
        for i in range(1,len(Q)-2):
            a,b,c,d=Q[i-1:i+3];n=max(2,int((c-b).length/(r*1.5)))
            S+=[.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3) for u in[j/n for j in range(n)]]
        C=S+[C[-1]]
    tube([tuple(p) for p in C],r,m,par)
    for i in range(1,len(C)-1,step):
        T=(C[i+1]-C[i-1]).normalized();A=T.orthogonal().normalized();B=T.cross(A);tube([tuple(C[i]+(A*math.cos(a)+B*math.sin(a))*r*1.02+T*(a/6.28-.5)*r*1.9) for a in[j*math.pi/6 for j in range(13)]],r*.13,k,par)
def suitcase(p,dims,col,rot=0,straps=1,rope=0,labels=None,s=1):
    """shut, standing on its base (dims w,d,h)"""
    w,d,h=dims;e=empty(p,(0,0,rot) if not isinstance(rot,tuple) else rot,s);c=_case(col,['01_'],e);c.parent=e;D0=c['dim'];hh=h/.559;c.scale=(w/.694,d/.24,hh);c.location=(0,0,D0[2]/2*hh)
    if straps:[strap(e,q*w*.27,d*.985,h*.966,-.002) for q in(-1,1)]
    [_box((w*.075,.034,.012),(q*w*.37,-.004,h+.004),brass(.25),bev=.003,par=e) for q in(-1,1)]
    H=h
    if labels:
        for i,x,z,lw,lh,r in labels:
            from lesson import label_
            import train;n,k,a,b=train.LB[i];g=empty((0,-(d/2-.120),0));g.parent=e;label_(g,x*w/.62,z*h/.50,lw,lh,r,n,k,a,b)
    if rope:
        k_=h+.030;[rope_([(.030+j*.021+.003*math.sin(a),math.cos(a)*.024,k_+math.sin(a)*.024) for a in[t*math.pi/12 for t in range(25)]],.0095,e,2) for j in range(3)]
        C=[(.072+.045*math.sin(t*2.2)+.006*math.sin(t*8),-.024-(d/2-.004)*min(1,t*3)**.8,k_-(h*.92)*t**1.25) for t in[j/44 for j in range(45)]];rope_(C,.0095,e,1);x,y,z=C[-1];[tube([(x+q*.002,y,z),(x+q*.007,y-.004,z-.016),(x+q*.015,y,z-.036)],.0022,pbr((.70,.52,.26),rough=.95),e) for q in(-1.3,-.6,.1,.8)]
    return e
def opencase(p,rot,w,d,h,col,lin,lid=108,s=1):
    """lying open: handle side towards us, lid leaning back, quilted lining, ribbon, stays"""
    e=empty(p,rot,s);k=w/.694;kd=d/.559;kh=h/.135
    M=Matrix(((-1,0,0,0),(0,0,-1,0),(0,-1,0,0),(0,0,0,1)))
    S=Matrix.Diagonal((k,kd,kh,1))
    def part(names,par,extra=Matrix.Identity(4)):
        old=set(bpy.data.objects);c=_case(col,names,par)
        for n in c['parts']:
            o=bpy.data.objects[n];me=o.data;bpy.context.view_layer.update()
            W=o.matrix_world.copy();o.parent=None;o.matrix_world=Matrix.Identity(4);me.transform(W)
            o.parent=par;o.matrix_parent_inverse=Matrix.Identity(4);o.matrix_basis=Matrix.Identity(4);o['tmp']=1
        return[bpy.data.objects[n] for n in c['parts']],c['dim']
    # the loader centres what it loads, so the known real bounds put each half back in place
    def fit(obs,lo,hi):
        P=[v.co for o in obs for v in o.data.vertices];a=[min(q[i] for q in P) for i in range(3)];T=Matrix.Translation(Vector([lo[i]-a[i] for i in range(3)]))
        for o in obs:o.data.transform(S@M@T);o.data.flip_normals() if False else None
    A,_=part(['01_bottom','01_handle'],e);fit(A,(-.347,-.007,0),None)
    g=empty((0,0,0),(-lid,0,0));g.parent=e;B,_=part(['01_top'],g);fit(B,(-.347,-.110,0),None)
    zc=h;[setattr(o,'location',(0,d/2,h*1.0)) for o in A];g.location=(0,d/2,h*1.0)
    n=cloth(lin,.35);t=.030;dk=tuple(c*.55 for c in lin)
    # tray lining: floor and four soft walls
    def loop(u,ins):
        W,D_=w/2-ins,d/2-ins;rr=.062*k;q=(u%1)*4;a=int(q);f=q-a;sx,sy=((1,1),(-1,1),(-1,-1),(1,-1))[a];cx,cy=sx*(W-rr),sy*(D_-rr);L1=.35
        n0=((1,1),(-1,1),(-1,-1),(1,-1))[(a+1)%4];ang=a*90
        if f<L1:t_=math.radians(ang+90*f/L1);return(cx+rr*math.cos(t_),cy+rr*math.sin(t_))
        g_=(f-L1)/(1-L1);t_=math.radians(ang+90);nx_,ny_=n0[0]*(W-rr),n0[1]*(D_-rr);return((cx+(nx_-cx)*g_)+rr*math.cos(t_),(cy+(ny_-cy)*g_)+rr*math.sin(t_))
    sheetm(lambda u,v:(*loop(u,.031+.014*(1-v)**1.6+.0015*nz(u*30,v*2)),.024+v*(h-.034)),160,5,n,par=e,th=.004)
    sheetm(lambda u,v:(lambda p:(p[0]*v,p[1]*v,.040+.002*nz(p[0]*v*9,p[1]*v*9,3)))(loop(u,.036)),120,8,n,par=e,th=.002)
    # lid lining: buttoned padding, with an elastic pocket
    lw,ld=w-2*t,d-2*t;nx,ny=min(6,max(4,round(lw/.13))),min(4,max(3,round(ld/.13)))
    def pad(u,v):
        a,b=u*nx,v*ny;f=abs(math.sin(math.pi*(a+b)/1))*abs(math.sin(math.pi*(a-b)/1));return((u-.5)*lw,-d/2+(v-.5)*ld,.016-.026*f**.45*min(1,u*14,14-u*14,v*12,12-v*12))
    zL=.045*kh;sheetm(lambda u,v:(pad(u,v)[0],pad(u,v)[1],zL+pad(u,v)[2]),nx*14,ny*14,n,par=g,th=.003)
    b=brass();[lathe([(.008,0),(.007,.003),(0,.005)],b,((i/nx-.5)*lw,-d/2+(j/ny-.5)*ld,zL+.014),(180,0,0),g,14) for i in range(1,nx) for j in range(1,ny)]
    # stays that hold the lid, and the two locks
    for q in(-1,1):
        x=q*(w/2-.020);a=math.radians(lid);y1,z1=-d*.42*math.cos(-a)+d/2,h+(-d*.42)*math.sin(-a);tube([(x,d*.10,h*.92),(x,(d*.10+y1)/2-.012,(h*.92+z1)/2+.006),(x,y1,z1)],.0042,brass(.3),e)
        zf=h*.80;x=q*w*.27;_box((.060,.010,.044),(x,-d/2-.004,zf),b,bev=.004,par=e);_box((.030,.014,.022),(x,-d/2-.008,zf+.004),b,bev=.004,par=e);rivets([(x+u*.023,-d/2-.009,zf-.014) for u in(-1,1)],b,par=e,r=.003)
    return e
# ------------------------------------------------ cloth things
def fold(w,d,h,col,loc,rot=0,par=None,layers=3,stripe=None,fringe=0,kn=0,rim=None):
    """a folded piece: layers with a round fold in front, sagging a little, a woven stripe, a hem"""
    e=empty(loc,(0,0,rot));e.parent=par;m=(wool if kn else cloth)(col);s=cloth(stripe) if stripe else None;t=h/layers;sd=random.uniform(0,50)
    for i in range(layers):
        o=_box((w*(1-.012*i),d*(1-.014*((i*7)%3)),t*.97),(random.uniform(-.004,.004),random.uniform(-.005,.005),t*(i+.5)),None,(0,0,random.uniform(-1.2,1.2)),bev=0,par=e);o.data.materials.append(m)
        bm=bmesh.new();bm.from_mesh(o.data);E=[q for q in bm.edges if abs(q.verts[0].co.z-q.verts[1].co.z)<1e-6];bmesh.ops.subdivide_edges(bm,edges=E,cuts=12,use_grid_fill=True)
        for v in bm.verts:
            x,y=v.co.x/w*2,v.co.y/d*2;v.co.z+=(.10*t*nz(x*2.2+sd,y*2.2,i*3)-(abs(x)**7+abs(y)**7)*t*.12*(1 if v.co.z>0 else -1));v.co.x+=.006*nz(y*3,i*5,sd)*abs(x);v.co.y+=.006*nz(x*3,i*5+9,sd)*abs(y)
        bm.to_mesh(o.data);bm.free();b=o.modifiers.new('b','BEVEL');b.width=t*.42;b.segments=3;b.limit_method='ANGLE';b.angle_limit=D(50);[setattr(p,'use_smooth',True) for p in o.data.polygons]
    if s:
        for q in(-.30,-.22):sheetm(lambda u,v,q=q:(q*w*1.0+(v-.5)*.020,(u-.5)*d*1.03 if .06<u<.94 else (u-.5)*d*1.035,h*.985 if .06<u<.94 else h*.55),20,2,s,par=e,th=.004)
    if fringe:[tube([(x,-d/2-.002,h*.45),(x+.003*math.sin(x*90),-d/2-.020,h*.30),(x+.004,-d/2-.030,.004)],.0026,m,e) for x in[(-.5+(i+.5)/18)*w*.94 for i in range(18)]]
    if rim:stitches([(-w*.46,-d*.50,h*(layers-.5)/layers),(w*.46,-d*.50,h*(layers-.5)/layers)],cloth(rim),e,L=.010,w=.0014)
    return e
def pile(x,y,z,w,cols,d=.30,h=.052,stripe=None,par=None):
    for i,c in enumerate(cols):fold(w,d,h,c,(x+random.uniform(-.008,.008),y,z+i*(h+.001)),random.uniform(-1.5,1.5),par,2,stripe=None if stripe is None else stripe,rim=(.45,.36,.22) if sum(c)>1.2 else (.8,.7,.5))
def shirt(loc,rot,col,par=None):
    e=empty(loc,(0,0,rot));e.parent=par;m=cloth(col,.2);k=cloth(tuple(c*.80 for c in col),.2);w,d=.29,.36
    sheetm(lambda u,v:((u-.5)*w,(v-.5)*d,.030+.016*min(1,8*u,8-8*u)*min(1,10*v,10-10*v)+.0035*nz(u*7,v*7,rot)),34,34,m,par=e,th=.022)
    _box((.034,d*.90,.004),(0,-.012,.0605),m,bev=.0015,par=e);[lathe([(.0066,0),(.0066,.0022),(.004,.0028),(0,.0024)],pbr((.92,.88,.78),rough=.3),(0,.085-j*.072,.0628),(0,0,0),e,16) for j in range(4)];stitches([(.013,.14,.063),(.013,-.17,.063)],k,e,L=.005,w=.0007);stitches([(-.013,.14,.063),(-.013,-.17,.063)],k,e,L=.005,w=.0007)
    for q in(-1,1):o=mk(lambda bm,q=q:bm.faces.new([bm.verts.new(p) for p in(((0,.128,.066),(q*.030,.070,.068),(q*.078,.118,.066),(q*.062,.165,.060),(0,.168,.060)) if q>0 else ((0,.128,.066),(0,.168,.060),(q*.062,.165,.060),(q*.078,.118,.066),(q*.030,.070,.068)))]),m,(0,0,0),(0,0,0),e,False);o.modifiers.new('s','SOLIDIFY').thickness=.007;stitches([(q*.004,.126,.070),(q*.030,.076,.0715),(q*.070,.116,.070)],k,e,L=.005,w=.0007)
    _box((.075,.060,.0035),(.075,.052,.0520),m,bev=.0015,par=e);return e
def quilt(x,y,z,w,d,col,par=None,drop=.17,side=0,band=(.80,.52,.14)):
    """a buttoned eiderdown: padded diamonds, falling over the sides in soft waves"""
    m=cloth(col,.35);nx,ny=round(w/.13),round(d/.13);T=w+2*drop
    def f(u,v):
        s=(u-.5)*T;a,b=(s/w+.5)*nx,v*ny;pf=(abs(math.sin(math.pi*(a+b)/2))*abs(math.sin(math.pi*(a-b)/2)))**.45*.034;r=.05;over=abs(s)-(w/2-r);yy=(v-.5)*d
        wv=.012*math.sin(v*d*17+1.3*math.sin(v*9))
        if over<=0:return(s,yy,pf+.006*nz(s*3,yy*3))
        a_=min(over/r,math.pi/2);dn=max(0,over-r*math.pi/2);q=1 if s>0 else -1;return(q*(w/2-r+(r+pf)*math.sin(a_)+wv*min(1,dn/drop)),yy,-r+(r+pf)*math.cos(a_)-dn)
    o=sheetm(f,nx*11,ny*11,m,(x,y,z),(0,0,0),par,th=.010)
    g=cloth(band)
    for v0 in(.035,):sheetm(lambda u,v:(lambda p:(p[0]*1.004,p[1]+(v-.5)*.035,p[2]+.006))(f(u,v0)),nx*11,3,g,(x,y,z),(0,0,0),par,th=.008)
    return o
def pillow(loc,rot,w,d,h,col,par=None,trim=None):
    e=empty(loc,rot);e.parent=par;m=cloth(col)
    for q in(-1,1):
        def f(u,v,q=q):
            a,b=(u-.5)*2,(v-.5)*2;k=max(0,(1-abs(a)**2.6))**.55*max(0,(1-abs(b)**2.6))**.55;c=1-.10*(1-abs(abs(a)-0)**2)*abs(b)**4;ed=1-.07*math.sin(math.pi*u)*(abs(b)**3)
            return(a*w/2*(1-.06*math.sin(math.pi*v)*abs(a)**3),b*d/2*(1-.06*math.sin(math.pi*u)*abs(b)**3),q*(h/2*k+.010*nz(a*2.4,b*2.4,q*7)*k+.004*nz(a*7,b*7,q)*k))
        sheetm(f,34,26,m,par=e,th=0)
    P=[(w/2*(1-.06*math.sin(math.pi*t))*q,(t-.5)*d,0) for q in(1,) for t in[i/20 for i in range(21)]]+[(-(t-.5)*w,d/2*(1-.06*math.sin(math.pi*t)),0) for t in[i/20 for i in range(21)]]+[(-w/2*(1-.06*math.sin(math.pi*t)),-(t-.5)*d,0) for t in[i/20 for i in range(21)]]+[((t-.5)*w,-d/2*(1-.06*math.sin(math.pi*t)),0) for t in[i/20 for i in range(21)]];tube(P,.0055,cloth(trim or col),e,True);return e
def bed(x,wd=None,dk=None):
    """the sleeping berth: panelled base with two drawers, mattress ticking, sheet turned down, eiderdown, two pillows"""
    s=1 if x<0 else -1;o,k=wood('oak'),wood('dark');b=brass();box((.80,1.95,.05),(x,.35,.47),k);box((.80,1.95,.05),(x,.35,.04),k);box((.70,.030,.36),(x,-.625,.25),o,bev=.004);[box((.60,.018,.022),(x,-.643,.25+q*.12),k,bev=.005) for q in(-1,1)];[box((.022,.018,.262),(x+q*.30,-.643,.25),k,bev=.005) for q in(-1,1)];[box((.05,.06,.42),(x+q*.375,-.60,.25),k) for q in(-1,1)]
    F=x+s*.395;[box((.040,.06,.42),(F,y,.25),k) for y in(-.60,.35,1.30)];_box((.74,1.90,.40),(x,.35,.25),pbr((.02,.012,.01),rough=1),bev=0)
    for y in(-.125,.825):
        box((.030,.86,.36),(F-s*.006,y,.25),o,bev=.004)
        for q in(-1,1):box((.018,.78,.022),(F+s*.014,y,.25+q*.135),k,bev=.005);box((.018,.022,.29),(F+s*.014,y+q*.38,.25),k,bev=.005)
        lathe([(.020,0),(.020,.003),(.008,.005),(.007,.014),(.015,.022),(.014,.030),(0,.034)],b,(F+s*.012,y,.25),(0,90*s,0));0
    w=(.92,.86,.72);_box((.79,1.92,.15),(x,.35,.565),cloth(w),bev=.045);[tube([(x+s*.398,-.60+i*.05,.505),(x+s*.402,-.60+i*.05,.565),(x+s*.392,-.60+i*.05,.625)],.0030,cloth((.10,.16,.34))) for i in range(39)]
    quilt(x,-.02,.655,.78,1.20,(.07,.13,.32),drop=.14)
    sheetm(lambda u,v:((u-.5)*.90,.56+(v-.5)*.20,.690+.008*nz(u*6,v*3)-(.10*max(0,abs(u-.5)-.42)/.08)),30,10,cloth(w),(x,0,0),(0,0,0),None,th=.012);stitches([(x-.36,.475,.700),(x+.36,.475,.700)],cloth((.10,.16,.34)),None,L=.014,w=.002)
    pillow((x,1.06,.745),(16,0,2),.64,.40,.17,w,trim=(.10,.16,.34));pillow((x+.05*s,.90,.80),(40,0,-6),.42,.30,.14,(.52,.09,.08),trim=(.80,.52,.14))
def tablecloth(x,y,z,w,d,drop,col=(.92,.86,.72),hem=(.10,.16,.34),par=None):
    """a real cloth: flat on top, folds down the sides, fuller at the corners, a woven border"""
    m=cloth(col,.35);N=260
    def per(t,k):
        L=2*(w+d);s=(t%1)*L;r=.012
        if s<w:p=(-w/2+s,-d/2);n=(0,-1);c=min(s,w-s)
        elif s<w+d:p=(w/2,-d/2+s-w);n=(1,0);c=min(s-w,w+d-s)
        elif s<2*w+d:p=(w/2-(s-w-d),d/2);n=(0,1);c=min(s-w-d,2*w+d-s)
        else:p=(-w/2,d/2-(s-2*w-d));n=(-1,0);c=min(s-2*w-d,L-s)
        co=max(0,1-c/.12);wv=(.011*math.sin(s*30+2.2*math.sin(s*5))+.004*math.sin(s*71))*(1-.4*co);ou=.006+k*(.018+wv+.050*co**1.6);q=Vector((p[0],p[1]))+Vector(n)*ou
        if co>0:dg=Vector((math.copysign(1,p[0]),math.copysign(1,p[1])))*.030*co*k;q+=dg
        return q
    def f(u,v):q=per(u,min(1,v*1.0));return(q.x,q.y,-.004-drop*v*(1-.05*math.sin(u*2*(w+d)*30))+(.004 if v==0 else 0))
    sheetm(f,N,14,m,(x,y,z),(0,0,0),par,th=.004);sheetm(lambda u,v:((u-.5)*(w+.012),(v-.5)*(d+.012),.0015*nz(u*5,v*5)),20,20,m,(x,y,z),(0,0,0),par,th=.005)
    if hem:
        g=cloth(hem)
        for v0,t in((.86,.010),(.93,.004)):sheetm(lambda u,v:(lambda a:(a[0]*1.006,a[1]*1.006,a[2]+(v-.5)*t))(f(u,v0)),N,1,g,(x,y,z),(0,0,0),par,th=.003)
# ------------------------------------------------ house things
def lampe(x,y,z,p=12):
    """a small table lamp: turned brass foot, pleated shade with a braid top and bottom"""
    b=brass(.25);lathe([(0,0),(.060,0),(.062,.006),(.055,.012),(.040,.017),(.020,.024),(.012,.034),(.018,.046),(.021,.058),(.013,.072),(.008,.090),(.0075,.150),(.013,.158),(.013,.168),(.007,.174),(.007,.20),(0,.20)],b,(x,y,z))
    sh=pbr((1,.84,.56),rough=.8,emit=.62,ecol=(1,.76,.44));n=36;lathe([(.094,.165),(.086,.200),(.075,.240),(.063,.285)],sh,(x,y,z),n=n*6,wave=lambda t,j:.045*abs(math.sin(math.pi*t*n))-.02)
    r=cloth((.48,.08,.07));ring(.094,.0052,(x,y,z+.166),r);ring(.064,.0042,(x,y,z+.285),r);light((x,y-.02,z+.13),None,.04,p,(1,.70,.40),'POINT')
def ceil_lamp(x,y,z,s=1):
    b=brass(.25);e=empty((x,y,z),(180,0,0),s);lathe([(0,0),(.115,0),(.118,.008),(.105,.016),(.085,.020),(.085,.034),(.092,.040),(.092,.046),(0,.046)],b,par=e);g=pbr((1,.86,.60),emit=.85,ecol=(1,.76,.45));lathe([(.080,.046),(.088,.070),(.084,.100),(.062,.125),(.030,.138),(0,.141)],g,par=e,n=80,wave=lambda t,j:.03*abs(math.sin(math.pi*t*16)));lathe([(.012,.138),(.013,.146),(.006,.150),(.007,.158),(0,.162)],b,par=e)
    for i in range(3):a=i*2.094;tube([(math.cos(a)*.092,math.sin(a)*.092,.044),(math.cos(a)*.096,math.sin(a)*.096,.085),(math.cos(a)*.06,math.sin(a)*.06,.130),(0,0,.142)],.0035,b,e)
def panel(w,h,loc,rot=(0,0,0),par=None,m=None,t=None):
    """a raised panel in its moulding (front = -y)"""
    e=empty(loc,rot);e.parent=par;m=m or wood('oak');t=t or wood('dark');box((w,.010,h),(0,.002,0),m,bev=.002,par=e)
    for q in(-1,1):box((w+.020,.024,.020),(0,-.006,q*h/2),t,bev=.007,par=e);box((.020,.024,h+.020),(q*w/2,-.006,0),t,bev=.007,par=e);box((w-.070,.010,.007),(0,-.006,q*(h/2-.040)),t,bev=.002,par=e);box((.007,.010,h-.073),(q*(w/2-.040),-.006,0),t,bev=.002,par=e)
def door(loc,rot=0,w=.78,h=2.02,kn=1,glass=0,par=None,kick=1,frame=1):
    """a compartment door seen from outside (front = -y): stiles, rails, two raised panels, knob, keyhole, hinges, brass kick plate"""
    e=empty(loc,(0,0,rot));e.parent=par;o,k=wood('oak'),wood('dark');b=brass(.25)
    if frame:[box((.075,.13,h+.09),(q*(w/2+.045),.0,(h+.09)/2),k,bev=.010,par=e) for q in(-1,1)];box((w+.20,.15,.085),(0,-.005,h+.085),k,bev=.012,par=e);box((w+.26,.18,.030),(0,-.010,h+.140),k,bev=.010,par=e)
    for q in(-1,1):box((.105,.045,h),(q*(w/2-.0525),0,h/2),o,bev=.004,par=e)
    for z,t in((.10,.20),(.92,.13),(h-.065,.13)):box((w-.21,.045,t),(0,0,z),o,bev=.004,par=e)
    pw=w-.23;panel(pw,.62,(0,.006,.53),par=e)
    if glass!=1:panel(pw,h-1.16,(0,.006,(h-.13+.985)/2),par=e)
    if kick:_box((w-.03,.006,.15),(0,-.026,.09),b,bev=.002,par=e);rivets([(x*(w-.06)/2,-.029,z) for x in(-1,-.5,0,.5,1) for z in(.025,.155)],b,par=e,r=.0045)
    knob((kn*(w/2-.055),-.022,.98),(90,0,0),e);keyhole((kn*(w/2-.055),-.0225,.90),par=e)
    for z in(.28,1.0,1.74):
        if z<h:x=-kn*(w/2+.004);_cyl(.011,.085,(x,-.028,z),b,bev=.002,par=e);[lathe([(.011,0),(.012,.004),(.005,.010),(0,.012)],b,(x,-.028,z+q*.0425),(0,0 if q>0 else 180,0),e,16) for q in(-1,1)];_box((.030,.004,.080),(x+kn*.018,-.0245,z),b,bev=.001,par=e);rivets([(x+kn*.024,-.027,z+u) for u in(-.026,0,.026)],b,par=e,r=.0030)
    return e
def plate_(loc,rot,r,par=None,rim=(.08,.14,.34)):
    w=pbr((.93,.89,.78),rough=.3);e=empty(loc,rot);e.parent=par;lathe([(0,.006),(r*.40,.004),(r*.55,.006),(r*.66,.012),(r*.95,.022),(r,.024),(r*.96,.018),(r*.66,.006),(r*.45,0),(0,0)],w,par=e);ring(r*.90,.0022,(0,0,.0215),pbr(rim,rough=.4),par=e);ring(r*.68,.0012,(0,0,.0135),pbr(rim,rough=.4),par=e);return e
def cutlery(loc,rot,kind,par=None,s=1):
    e=empty(loc,rot,s);e.parent=par;m=steel(.28)
    sheetm(lambda u,v:((u-.5)*(.007+.008*max(0,1-v*2.2)**.7),v*.115-.10,.004+.003*math.sin(v*3)),4,14,m,par=e,th=.0024)
    if kind=='knife':sheetm(lambda u,v:((u-.35)*(.019*(1-max(0,v-.75)*3.2*(u))),.012+v*.115,.005),6,14,m,par=e,th=.0018)
    elif kind=='fork':
        sheetm(lambda u,v:((u-.5)*(.007+.018*min(1,v*1.6)),.012+v*.030,.005+.004*v),6,8,m,par=e,th=.0022);[tube([((k-1.5)*.0072,.040,.009),((k-1.5)*.0074,.065,.010),((k-1.5)*.0072,.090,.014)],.0019,m,e) for k in range(4)]
    else:sheetm(lambda u,v:((u-.5)*.032*math.sin(math.pi*min(1,.12+v*.88))**.6,.010+v*.055,.006-.007*math.sin(math.pi*u)*math.sin(math.pi*v)),10,12,m,par=e,th=.002)
    return e
def ttable(x,y,wd=None,lampon=1,seed=1):
    k=wood('dark');box((.60,.62,.03),(x,y,.735),wood('oak'));tablecloth(x,y,.757,.62,.64,.24)
    lathe([(0,0),(.17,0),(.175,.012),(.150,.026),(.070,.045),(.040,.080),(.032,.16),(.045,.24),(.050,.30),(.030,.38),(.028,.60),(.05,.70),(0,.72)],k,(x,y,0))
    for q in(-1,1):plate_((x-.02,y+q*.17,.760),(0,0,0),.112);cutlery((x+.13,y+q*.17,.760),(0,0,90 if q else 0),'knife');cutlery((x-.17,y+q*.17,.760),(0,0,0),'fork');pillow((x-.02,y+q*.17,.792),(0,0,20*q),.09,.06,.020,(.92,.86,.72))
    if lampon:lampe(x+(.18 if x>0 else -.18),y,.760,9)
def chaise(x,y,r,s=1):
    e=load('GreenChair_01',(x,y,0),(0,0,r),.98*s)
    for n in e['parts']:
        o=bpy.data.objects[n];o.data=o.data.copy()
        for i,m in enumerate(o.data.materials):
            m=m.copy();o.data.materials[i]=m;N=m.node_tree.nodes;b=N['Principled BSDF'].inputs['Base Color']
            if b.links:
                h=N.new('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.inputs[0].default_value=.85;m.node_tree.links.new(b.links[0].from_socket,h.inputs[6]);h.inputs[7].default_value=(.50,.62,1.5,1);m.node_tree.links.new(h.outputs[2],b)
    return e
def hatbox(x,y,z,r,h,c,lid=1,par=None):
    """round box in striped paper, stitched rims, a ribbon with its bow"""
    a,b_=cloth(c),cloth(tuple(min(1,q*1.9+.03) for q in c));g=cloth((.88,.80,.62));rd=cloth((.50,.08,.07));e=empty((x,y,z));e.parent=par
    lathe([(0,0),(r-.004,0),(r,.004),(r,h),(r-.006,h)],a,par=e,n=64);[_box((.010,.0022,h-.045),(math.cos(t)*r,math.sin(t)*r,(h-.045)/2+.004),b_,(0,0,math.degrees(t)+90),bev=0,par=e) for t in[i*math.pi/18 for i in range(36)]]
    if lid:
        lathe([(0,h+.010),(r*.96,h+.010),(r+.007,h+.004),(r+.010,h-.002),(r+.010,h-.046),(r+.006,h-.048)],g,par=e,n=64);stitches([(math.cos(t)*(r+.0115),math.sin(t)*(r+.0115),h-.040) for t in[i*math.pi/24 for i in range(49)]],rd,e,L=.009,w=.0012)
        sheetm(lambda u,v:((v-.5)*.030,(u-.5)*2*(r+.012) if .06<u<.94 else math.copysign(r+.013,u-.5),h+.013 if .06<u<.94 else h+.010-(.94-0)*0-(.06-min(u,1-u))/.06*.056),40,2,rd,par=e,th=.003)
    return e
def cap_(loc,rot,s=1,col=(.05,.11,.30)):
    """a railwayman's cap: wool crown with its piping and seams, braided band, leather peak and strap, brass badge and buttons"""
    e=empty(loc,rot,s);m=wool(col);k=pbr((.018,.020,.030),rough=.85);b=brass(.25);g=cloth((.80,.52,.14));dk=wool(tuple(c*.55 for c in col))
    lathe([(.098,0),(.100,.004),(.101,.050),(.103,.054)],dk,par=e,n=64);lathe([(.101,.052),(.112,.066),(.128,.086),(.134,.100),(.131,.110),(.120,.117),(.090,.121),(.045,.122),(0,.1215)],m,par=e,n=72,wave=lambda t,j:.010*nz(math.cos(t*6.283)*2.5,math.sin(t*6.283)*2.5,j*.35))
    ring(.1335,.0036,(0,0,.102),g,par=e);ring(.1025,.0030,(0,0,.053),g,par=e);[ring(.1022,.0016,(0,0,z),g,par=e) for z in(.013,.043)]
    ring(.108,.0014,(0,0,.1190),dk,par=e)
    lathe([(.010,0),(.009,.004),(0,.006)],m,(0,0,.1215),par=e,n=16)
    def pk(u,v):
        a=math.pi*(1.15+.70*u);r=.099+v*(.062*math.sin(math.pi*(.12+.76*u))**.55);return(math.cos(a)*r,math.sin(a)*r,.016-.012*v-.004*v*v*math.sin(math.pi*u))
    sheetm(pk,36,8,k,par=e,th=.005);tube([pk(i/36,1.0) for i in range(37)],.0034,k,e)
    st=[(math.cos(a)*.1055,math.sin(a)*.1055,.020-.010*math.sin(math.pi*(a/math.pi-1.13)/.74)) for a in[math.pi*(1.13+.74*i/24) for i in range(25)]];sheetm(lambda u,v:(lambda p:(p[0],p[1],p[2]+(v-.5)*.011))(st[min(24,int(u*24))]),24,1,k,par=e,th=.003)
    for q in(0,24):p=st[q];lathe([(.0085,0),(.0085,.003),(.005,.006),(0,.007)],b,p,(90,0,62 if q else -62),e,16)
    # badge: a small winged wheel is a figure too many: a plain oval with a rim and two laurel-free bars
    f=empty((0,-.1045,.036),(90,0,0));f.parent=e;o=lathe([(0,0),(.019,0),(.020,.002),(.017,.005),(.015,.0045),(0,.0045)],b,par=f,n=40);o.scale=(1.25,.85,1);[_box((.024,.0026,.0016),(0,y,.0052),dk,bev=.0006,par=f) for y in(-.005,0,.005)]
    return e
def bowler(loc,rot,s=1,col=(.045,.050,.075),band=(.50,.08,.07)):
    e=empty(loc,rot,s);m=wool(col);lathe([(.100,.006),(.101,.030),(.103,.060),(.100,.085),(.088,.106),(.064,.121),(.034,.128),(0,.130)],m,par=e,n=64).scale=(1,1.18,1)
    def br(u,v):a=u*2*math.pi;r=.098+v*.052;return(math.cos(a)*r,math.sin(a)*r*1.18,.006+.022*v*v*abs(math.cos(a))**2)
    sheetm(br,72,8,m,par=e,th=.005);g=cloth(tuple(c*.5 for c in col));tube([br(i/72,1) for i in range(72)],.0046,g,e,True);sheetm(lambda u,v:(math.cos(u*6.2832)*.1035,math.sin(u*6.2832)*.1035*1.18,.012+v*.026),64,2,cloth(band),par=e,th=.003)
    for q in(-1,1):sheetm(lambda u,v,q=q:(.106+.008*math.sin(math.pi*u),q*u*.036,.014+.022*v+(.5-v)*.010*(1-u)),8,3,cloth(band),par=e,th=.004)
    _box((.010,.012,.024),(.110,0,.025),cloth(band),bev=.003,par=e);return e
def tin(e):
    """the school's money tin: pressed sheet with rolled edges, hinged lid, clasp, bail handle, an enamel plaque of a small house"""
    c=(.012,.105,.090);m=enamel(c);b=brass(.25);cr=enamel((.94,.87,.66));k=ink_()
    _box((.30,.20,.150),(0,0,.077),m,bev=.018,par=e);_box((.312,.212,.040),(0,0,.178),m,bev=.012,par=e);_box((.280,.180,.012),(0,0,.202),m,bev=.006,par=e)
    def rr(w,d,z,r=.018):return[(math.copysign(w/2-r,x)+r*cx,math.copysign(d/2-r,y)+r*cy,z) for x,y,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for cx,cy in[(math.cos(D(a0+t)),math.sin(D(a0+t))) for t in(0,30,60,90)]]
    for w,d,z,r in((.306,.206,.008,.0045),(.303,.203,.030,.0026),(.303,.203,.140,.0026),(.316,.216,.160,.0046),(.306,.206,.195,.0030)):tube(rr(w,d,z),r,m if r<.004 else b,e,True)
    [(_box((.034,.006,.040),(q*.095,-.108,.158),b,bev=.003,par=e),_box((.018,.010,.018),(q*.095,-.112,.150),b,bev=.003,par=e),rivets([(q*.095+u*.011,-.111,.172) for u in(-1,1)],b,par=e,r=.0028)) for q in(-1,1)]
    _box((.150,.005,.088),(0,-.102,.084),b,bev=.004,par=e);_box((.140,.006,.078),(0,-.103,.084),cr,bev=.003,par=e);h=enamel((.52,.09,.07));_box((.052,.004,.026),(0,-.107,.070),h,bev=.001,par=e)
    mk(lambda bm:bm.faces.new([bm.verts.new(p) for p in((-.034,-.1095,.083),(.034,-.1095,.083),(0,-.1095,.107))]),h,(0,0,0),(0,0,0),e,False);_box((.008,.004,.014),(.016,-.1075,.104),h,bev=0,par=e);_box((.010,.005,.016),(0,-.1085,.066),cr,bev=.001,par=e);[_box((.008,.005,.008),(q*.016,-.1085,.073),cr,bev=.001,par=e) for q in(-1,1)];rivets([(x*.066,-.106,.084+z*.035) for x in(-1,1) for z in(-1,1)],b,par=e,r=.0025)
    [(_box((.022,.030,.006),(q*.062,0,.210),b,bev=.002,par=e),ring(.008,.0024,(q*.062,0,.217),b,(90,0,0),par=e)) for q in(-1,1)];tube([(-.062,0,.219),(-.060,0,.240),(-.044,0,.252),(.044,0,.252),(.060,0,.240),(.062,0,.219)],.0045,b,e);_cyl(.0085,.070,(0,0,.252),wood('dark'),(0,90,0),bev=.003,par=e)
    return e
def cashbox(e,s=1):
    """a steel cash box, open: rolled edges, hinges, coin tray, lock plate; the scratches are on the inside of the lock"""
    c=(.085,.105,.150);m=enamel(c);b=brass(.25);k=pbr((.05,.055,.06),rough=.85);st=steel(.3);w,d,h=.34,.24,.125
    _box((w,d,.010),(0,0,.005),m,par=e);[_box((w,.008,h),(0,q*(d/2-.004),h/2),m,bev=.003,par=e) for q in(-1,1)];[_box((.008,d,h),(q*(w/2-.004),0,h/2),m,bev=.003,par=e) for q in(-1,1)];_box((w-.016,d-.016,.003),(0,0,.0115),k,bev=0,par=e)
    R4=lambda W,Dp,z:[(-W/2,-Dp/2,z),(W/2,-Dp/2,z),(W/2,Dp/2,z),(-W/2,Dp/2,z)];tube(R4(w,d,h),.0055,m,e,True);tube(R4(w+.004,d+.004,.006),.0055,m,e,True);tube(R4(w+.002,d+.002,.030),.0022,b,e,True)
    [_box((.003,d-.02,.050),(x,0,.037),k,bev=0,par=e) for x in(-.056,.056)];_box((w-.02,.003,.050),(0,.02,.037),k,bev=0,par=e)
    [_cyl(.005,.060,(q*.10,d/2+.004,h+.002),b,(0,90,0),bev=.001,par=e) for q in(-1,1)]
    g=empty((0,d/2,h),(-18,0,0));g.parent=e;_box((w,.008,d),(0,.004,d/2),m,bev=.003,par=g);_box((w-.030,.004,d-.030),(0,-.002,d/2),k,bev=.004,par=g);[_box((.008,.034,d),(q*(w/2-.004),-.014,d/2),m,bev=.003,par=g) for q in(-1,1)];_box((w,.034,.008),(0,-.014,d-.004),m,bev=.003,par=g);tube([(-w/2,-.031,.004),(-w/2,-.031,d),(w/2,-.031,d),(w/2,-.031,.004)],.0045,m,g);rivets([(x*(w/2-.028),-.005,z) for x in(-1,1) for z in(.03,d-.03)],b,(90,0,0),g,.004)
    _box((.070,.006,.062),(0,-d/2-.002,.075),b,bev=.004,par=e);rivets([(x*.027,-d/2-.005,.075+z*.023) for x in(-1,1) for z in(-1,1)],b,par=e,r=.0035);_cyl(.0065,.003,(0,-d/2-.0055,.083),ink_(),(90,0,0),par=e);_box((.0055,.003,.020),(0,-d/2-.0055,.070),ink_(),bev=0,par=e)
    for x,r in((-.024,24),(.004,-15),(.026,18)):_box((.0035,.002,.052),(x,-d/2+.0085,.085),st,(0,r,0),bev=0,par=e)
    [(_box((.012,.010,.030),(q*(w/2+.004),0,.075),b,bev=.002,par=e),tube([(q*(w/2+.010),-.035,.080),(q*(w/2+.022),-.032,.055),(q*(w/2+.022),.032,.055),(q*(w/2+.010),.035,.080)],.004,b,e)) for q in(-1,1)]
    return e
def jar(x,y,z,c,s=1,lab=1):
    m=enamel(c);b=brass(.3);lathe([(0,0),(.048,0),(.052,.004),(.053,.012),(.051,.016),(.051,.108),(.053,.112),(.053,.122),(0,.122)],m,(x,y,z));lathe([(.054,.122),(.056,.126),(.054,.134),(.030,.142),(.010,.145),(.009,.152),(.013,.158),(.011,.166),(0,.169)],m,(x,y,z));ring(.0535,.0024,(x,y,z+.119),b);ring(.0525,.0018,(x,y,z+.014),b)
def screen_():pass
def adopt(G=None):
    """every scene, old helper and room uses the set, whatever its file"""
    names='box aged oak dark tube bed lampe ttable chaise hatbox cap_ tin cashbox cyl'.split()
    me=os.path.dirname(os.path.abspath(__file__));mods=[v.__dict__ for v in list(sys.modules.values()) if getattr(v,'__file__',None) and os.path.dirname(os.path.abspath(v.__file__))==me and v.__name__!='props']
    for d in mods+([G] if G is not None else []):
        for n in names:
            if n in d:d[n]=globals()[n]
