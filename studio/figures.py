# Faceless people: tailor's-dummy bodies in period clothes, seen from behind or against the light.
import sys
from rooms import *
import lib
def loft(rows,mat,par,p=2.4,pleat=0):
    """rows: (z, half width, half depth, y offset); superellipse sections"""
    def f(bm):
        N=96 if pleat else 48;V=[]
        for z,w,d,y in rows:
            r=[]
            for i in range(N):
                a=2*math.pi*i/N;c,s=math.cos(a),math.sin(a);k=1+pleat*max(0,(1.05-z))*(math.cos(16*a)+.5*math.cos(7*a+1));r.append(bm.verts.new((k*w*math.copysign(abs(c)**(2/p),c),y+k*d*math.copysign(abs(s)**(2/p),s),z)))
            V.append(r)
        for a,b in zip(V,V[1:]):
            for i in range(N):bm.faces.new((a[i],a[(i+1)%N],b[(i+1)%N],b[i]))
        bm.faces.new(V[-1]);bm.faces.new(V[0][::-1])
    o=mk(f,mat,(0,0,0),(0,0,0),par);s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2;return o
def limb(pts,rs,mat,par):
    c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=8;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=3
    for q,p,r in zip(s.points,pts,rs):q.co=(*p,1);q.radius=r
    o=bpy.data.objects.new('l',c);sc_().collection.objects.link(o);return put(o,(0,0,0),(0,0,0),mat,par)
sc_=lambda:lib.sc
def cloth(col,s=.25):
    m=tex('rough_linen',s,tint=tuple(min(1,c*1.15) for c in col),rough=.95,bump=.8);I=m.node_tree.nodes['Principled BSDF'].inputs;I['Sheen Weight'].default_value=.5;I['Sheen Roughness'].default_value=.4;return m
def fuse(obs,vox=.011,it=9):
    bpy.context.view_layer.update();bm=bmesh.new();dg=bpy.context.evaluated_depsgraph_get();par=obs[0].parent;mat=obs[0].data.materials[0]
    for o in obs:
        ev=o.evaluated_get(dg);me=ev.to_mesh();n0=len(bm.verts);bm.from_mesh(me);ev.to_mesh_clear();bm.verts.ensure_lookup_table();bmesh.ops.transform(bm,matrix=par.matrix_world.inverted()@o.matrix_world,verts=bm.verts[n0:])
    for o in obs:bpy.data.objects.remove(o)
    me=bpy.data.meshes.new('f');bm.to_mesh(me);bm.free();n=bpy.data.objects.new('f',me);sc_().collection.objects.link(n);put(n,(0,0,0),(0,0,0),mat,par)
    r=n.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True;t=n.modifiers.new('s','SMOOTH');t.factor=.6;t.iterations=it;return n
def locks(o,c,n,amp,tw=0,axis=2):
    """combed hair: ridges that run away from a crown point (axis 2: down the head; 1: coiled bun seen from behind)"""
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me;C=Vector(c);m=sum((v.co for v in me.vertices),Vector())/len(me.vertices)
    for v in me.vertices:
        p=v.co-C;a=math.atan2(p.y,p.x) if axis==2 else math.atan2(p.z,p.x);r=p.length*(1/.1)
        f=n*a+tw*n*r*.5+1.3*math.sin(2*a+1.7*r);k=abs(math.sin(f/2))**.7-.6;v.co+=(v.co-m).normalized()*amp*(k+.45*math.sin(f*.37+r*3))
    for q in me.polygons:q.use_smooth=True
    return o
SKIN=(.42,.25,.17)
def person(loc,rot=0,s=1,coat=(.05,.05,.08),w=1,d=1,hair=(.05,.03,.02),cut='short',hat=None,hatc=(.03,.03,.04),collar=None,puff=0,neck=1,dress=0,band=(.4,.05,.05),extra=(),arms=None,step=0):
    e=empty(loc,(0,0,rot),s);e['person']=1;c=cloth(coat);h=cloth(hair,.12);sk=pbr(SKIN,rough=.7);hc=cloth(hatc,.2)
    b=.17 if dress else .2
    skirt=[(0,.36,.36,.05),(.3,.27,.28,.03),(.7,.195,.185,.01)] if dress else [(.50,.225,.158,.012),(.62,.212,.146,.008),(.85,.182,.122,0)]
    B=[loft([(z,x*w,y*d,o) for z,x,y,o in skirt+[(1.0,b*.84,.108,0),(1.2,b*.99,.132,-.006),(1.33,.208,.128,.002),(1.40,.186,.105,.01),(1.445,.12,.095,.012),(1.475,.07,.072,.012)]],c,e,2.4,.045 if dress else 0)]
    for q in(-1,1):
        P=(arms or {}).get(q) or [(.25,.01,1.12),(.245,-.05,.86)];P=[(q*x*w,y,z) for x,y,z in P];H=Vector(P[1])+(Vector(P[1])-Vector(P[0])).normalized()*.065
        B.append(limb([(q*.10*w,.01,1.375),(q*.225*w,.01,1.375),*P],[.05,.07*(1+puff*1.1),.056,.044],c,e))
        ball(.044,tuple(H),sk,(.9,.9,1.15),e)
    fuse(B)
    if not dress:
        tr=cloth(tuple(x*.55 for x in coat),.1);sh=pbr((.02,.012,.01),rough=.25)
        for q in(-1,1):limb([(q*.095*w,0,.75),(q*.10*w,.005-q*step*.4,.45),(q*.105*w,.01-q*step,.06)],[.095,.078,.07],tr,e);ball(.06,(q*.108*w,-.045-q*step,.04),sh,(.8,1.9,.75),e)
        for z in(.98,1.05):
            for q in(-1,1):ball(.011,(q*.05,.142*d+.012,z),brass(.4),par=e)
        limb([(0,.172*d,.47),(0,.152*d,.8),(0,.137*d,.97)],[.004,.004,.003],pbr((.01,.01,.01)),e)
    limb([(0,.012,1.43),(0,.008,1.52),(0,-.002,1.6)],[.058*neck,.052*neck,.055],sk,e)
    body=e;e=empty((0,0,-.19),(0,0,0),1.10);e.parent=body
    for q in(-1,1):ball(.022,(q*.083,.0,1.655),sk,(.45,.8,1.25),e)
    ball(.1,(0,-.008,1.665),sk,(.80,.98,1.2),e)
    if collar:loft([(1.445,.098,.098,.012),(1.47,.088,.088,.012),(1.515,.078,.08,.008)],pbr(collar,rough=.8),body,2)
    if cut!='bald':
        cap=[ball(.105,(0,.012,1.69),h,(.85,.98,1.10),e),ball(.085,(0,.035,1.632),h,(.86,.75,.80),e)]
        if cut in('short','flat'):cap+=[ball(.05,(q*.062,.022,1.70),h,(.55,1.1,1.15),e) for q in(-1,1)]+[ball(.05,(.028,-.01,1.79),h,(1.3,1.3,.62),e)]
        locks(fuse(cap,.0055,5),(0,-.01,1.80),15,.0012 if hat not in(None,'tiara') else .0042,.35)
        if cut=='bun':locks(fuse([ball(.055,(0,.105,1.74),h,(1.1,.9,1),e)],.004,2),(0,.16,1.74),7,.005,1.6,axis=1)
        if cut=='low':locks(fuse([ball(.06,(0,.09,1.585),h,(1.35,.8,.9),e)],.004,2),(0,.15,1.585),7,.005,1.6,axis=1)
        if cut=='up':
            locks(fuse([ball(.078,(0,.045,1.79),h,(1.12,1.05,.85),e)],.0045,3),(0,.14,1.80),9,.005,1.2,axis=1);locks(fuse([ball(.042,(0,.07,1.862),h,(1.15,1.1,.8),e)],.0035,2),(0,.12,1.862),6,.004,1.6,axis=1)
        if cut=='wild':
            random.seed(4);tf=[]
            for i in range(46):
                a=random.uniform(-.5,3.64);t=random.uniform(-.75,1.3);d=Vector((math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)));p=Vector((0,.012,1.69))+Vector((d.x*.088,d.y*.1,d.z*.112));q=p+d*.022+Vector((d.x*.012,.004,-.030));r=q+Vector((d.x*.022,.004,-.012+.016*random.random()))
                tf.append(limb([tuple(p),tuple(q),tuple(r)],[.022,.016,.002],h,e))
            fuse(tf,.0045,2)
        if cut=='bob':loft([(1.555,.1,.08,.03),(1.62,.108,.1,.02),(1.72,.1,.1,.012)],h,e,2)
    z=1.735
    def brim(R,t=.012,sy=1.1,dz=0,m=None):o=cyl(R,t,(0,-.004,z+dz),m or hc,bev=.005,par=e);o.scale=(1,sy,1)
    if hat=='top':brim(.165);loft([(z,.103,.115,0),(z+.1,.1,.11,0),(z+.2,.112,.12,0),(z+.205,.108,.116,0)],hc,e,2);loft([(z+.008,.106,.118,0),(z+.045,.105,.117,0)],cloth(band),e,2)
    if hat=='bowler':brim(.15,.014);o=ball(.108,(0,0,z+.005),hc,(1,1.1,1.12),e);loft([(z+.004,.11,.121,0),(z+.032,.109,.12,0)],cloth(band),e,2)
    if hat=='fedora':brim(.18,.012);loft([(z,.105,.118,0),(z+.07,.1,.115,0),(z+.125,.075,.105,0),(z+.13,.05,.09,0)],hc,e,2);loft([(z+.006,.108,.121,0),(z+.034,.106,.119,0)],cloth(band),e,2)
    if hat=='cap':loft([(z-.02,.104,.112,0),(z+.045,.106,.114,0),(z+.06,.13,.135,0),(z+.085,.125,.13,0),(z+.092,.09,.1,0)],hc,e,2);o=cyl(.095,.008,(0,-.085,z-.012),pbr((.01,.01,.01),rough=.2),(12,0,0),bev=.003,par=e);ring(.107,.004,(0,0,z+.042),brass(),par=e)
    if hat=='kepi':loft([(z-.02,.104,.112,0),(z+.1,.096,.104,-.01),(z+.106,.09,.097,-.01)],hc,e,2);cyl(.095,.008,(0,-.085,z-.012),pbr((.01,.01,.01),rough=.2),(12,0,0),bev=.003,par=e);ring(.104,.005,(0,0,z+.0),brass(),par=e)
    if hat=='flat':o=ball(.125,(0,-.012,z+.012),hc,(1.02,1.2,.42),e)
    if hat=='cloche':loft([(z-.095,.122,.125,.0),(z-.06,.108,.115,0),(z+.02,.106,.113,0),(z+.07,.085,.092,0),(z+.095,.045,.05,0)],hc,e,2);loft([(z-.062,.113,.12,0),(z-.025,.111,.118,0)],cloth(band),e,2)
    if hat=='turban':
        for i in range(4):o=ring(.088-i*.012,.034,(0,.0,z-.015+i*.032),hc,(8*(-1)**i,6*(-1)**i,0),e)
        ball(.05,(0,0,z+.1),hc,par=e);limb([(.03,-.08,z+.03),(.06,-.07,z+.17),(.13,-.02,z+.26),(.2,.02,z+.25)],[.008,.03,.034,.006],cloth(band,.04),e);ball(.016,(.02,-.115,z+.02),pbr((.03,.1,.6),.2,.1),par=e)
    if hat=='tiara':
        g=pbr((.9,.75,.4),1,.15)
        for i in range(7):
            a=(i-3)*.33;ball(.009+.006*(3-abs(i-3)),(.1*math.sin(a),-.085*math.cos(a),1.775+.013*(3-abs(i-3))),g,par=e)
    e_h=e
    for x in extra:
        e=e_h if x=='specs' else body
        if x=='fur':
            random.seed(2);fm=cloth((.16,.09,.05),.03)
            for i in range(46):a=i*2*math.pi/46;ball(random.uniform(.035,.05),(.165*w*math.cos(a),.012+.13*math.sin(a),1.415+random.uniform(-.014,.014)-abs(math.cos(a))*.02),fm,par=e)
        if x=='epaul':
            for q in(-1,1):o=cyl(.055,.016,(q*.2*w,.005,1.425),brass(.3),(0,q*18,0),bev=.004,par=e);[limb([(q*.2*w+.052*math.cos(a),.005+.052*math.sin(a),1.42),(q*.21*w+.06*math.cos(a),.005+.058*math.sin(a),1.375)],[.006,.006],brass(.3),e) for a in [k*.4 for k in range(16)]]
        if x=='cape':loft([(.55,.36*w,.24,.03),(.9,.32*w,.22,.03),(1.25,.27*w,.19,.02),(1.38,.215*w,.155,.015),(1.44,.14,.12,.015),(1.53,.13,.13,.03)],c,e,2.2)
        if x=='specs':
            for q in(-1,1):ring(.027,.003,(q*.034,-.108,1.675),brass(),(90,0,0),e)
    return body
CAST={
'baroness':dict(coat=(.30,.05,.16),dress=1,cut='up',hair=(.45,.43,.4),hat='tiara',w=.92,collar=(.7,.6,.45)),
'doctor':dict(coat=(.10,.08,.06),cut='short',hair=(.12,.07,.04),extra=['specs'],w=1.0,collar=(.75,.7,.6)),
'pianist':dict(coat=(.04,.16,.22),dress=1,cut='low',hair=(.02,.015,.015),w=.8,neck=.85),
'notary':dict(coat=(.05,.05,.06),cut='bald',w=1.2,d=1.35,collar=(.75,.7,.6)),
'major':dict(coat=(.32,.05,.05),cut='short',hair=(.2,.12,.06),hat='kepi',hatc=(.05,.06,.14),extra=['epaul'],w=1.06),
'count':dict(coat=(.03,.03,.05),hat='fedora',extra=['cape'],w=1.0),
'abbott':dict(coat=(.10,.22,.16),dress=1,cut='bob',hair=(.28,.10,.04),hat='cloche',hatc=(.45,.24,.08),w=.8,band=(.10,.22,.16)),
'volkonsky':dict(coat=(.28,.04,.10),dress=1,hat='turban',hatc=(.05,.10,.35),extra=['fur'],w=.95,band=(.75,.7,.6)),
'keller':dict(coat=(.16,.11,.06),hat='bowler',hatc=(.05,.035,.025),w=1.14,d=1.25),
'professor':dict(coat=(.11,.13,.10),cut='wild',hair=(.42,.4,.37),extra=['specs'],w=.95),
'bastien':dict(coat=(.04,.07,.18),hat='cap',hatc=(.04,.07,.18),w=1.03),
'croft':dict(coat=(.16,.10,.22),dress=1,cut='up',hair=(.24,.10,.04),puff=.7,w=.8,neck=.85,collar=(.75,.7,.6)),
'baron':dict(coat=(.04,.04,.05),hat='fedora',extra=['fur'],w=1.18,d=1.25,band=(.05,.12,.4)),
'vane':dict(coat=(.20,.18,.15),cut='short',hair=(.03,.02,.02),w=.92,collar=(.75,.7,.6)),
'pike':dict(coat=(.24,.13,.05),cut='wild',hair=(.35,.33,.3),extra=['specs'],w=.97),
'abel':dict(coat=(.05,.10,.10),hat='flat',hatc=(.16,.13,.08),w=1.15,d=1.1)}
def who(n,loc,rot=0,s=1,**k):return person(loc,rot,s,**{**CAST[n],**k})
ROWS={'x':['pike','abbott','professor'],'m':['baroness','doctor','pianist','notary','major'],'t':['count','abbott','volkonsky','keller','professor','bastien'],'l':['croft','baron','vane','abel','pike']}
def cast(k,pv=60,sm=20):
    ns=ROWS[k];n=len(ns);reset(hs=.05);plane(30,8,(0,1.6,1),pbr({'m':(.10,.22,.24),'t':(.30,.13,.06),'l':(.34,.22,.08),'x':(.34,.22,.08)}[k],rough=.9),(90,0,0))
    for i,q in enumerate(ns):
        x=(i-(n-1)/2)*.86;r=[158,-160,150,-155,162,-150][i];who(q,(x,0,0),r)
        light((x-.1,1.1,2.35),(x,0,1.6),.25,30,(1,.66,.32));light((x+.55,.4,1.9),(x,0,1.6),.25,10,(1,.8,.55));light((x-.8,-1.6,2.2),(x,0,1.55),.8,4,(.5,.65,1));light((x,.7,1.5),(x,1.6,1.62),.1,9,(1,.72,.42),'POINT')
    cam((0,-24,1.6),(0,0,1.6),36*24/.86);s=sc_();s.render.resolution_x=round(500*n*1.1/.72*.72/1.1*1.0)*1;s.render.resolution_y=500;s.render.resolution_x=500*n
    s.render.resolution_y=501;lib.out(f'cast_{k}l' if k=='x' else f'cast_{k}')
def sheet():
    reset(hs=.35);plane(20,20,(0,0,0),pbr((.1,.06,.05)));plane(20,8,(0,3,4),pbr((.55,.45,.33)),(90,0,0))
    for i,n in enumerate(CAST):who(n,((i%8-3.5)*.72,1.2-1.6*(i//8),.0 if i>7 else 1.25),0)
    light((-3,-4,5),(0,0,1.3),2,500,(1,.8,.55));cam((0,-9,2.2),(0,0,1.55),75);sc_().render.resolution_x=1500;sc_().render.resolution_y=900
    sc_().cycles.samples=16;sc_().render.resolution_percentage=70;sc_().render.filepath=R+'/r/_sheet.png';bpy.ops.render.render(write_still=True)
import rooms
def shades():
    """the people of a final scene are drawn as shadows against the light: their outline tells who they are"""
    for o in sc_().objects:
        p=o
        while p.parent:p=p.parent
        if p.get('person'):o['shade']=1
def build(fn):
    a=rooms.out;b=rooms.cam;rooms.out=lambda *k:None;rooms.cam=lambda *k,**q:None;fn();rooms.out=a;rooms.cam=b
# gestures: (elbow, hand) for the arm on side 1 or -1; the body looks along -y
HIP=[(.33,.05,1.17),(.23,-.06,.99)];CHIN=[(.27,-.10,1.12),(.10,-.20,1.42)];POINT=[(.30,-.20,1.28),(.30,-.52,1.38)];BACK=[(.29,.12,1.14),(.08,.19,.98)];OPEN=[(.32,-.08,1.16),(.44,-.30,1.24)];HOLD=[(.27,-.06,1.13),(.10,-.24,1.14)]
def cane(x,y,z=.92):cyl(.010,z,(x,y,z/2),wal());ball(.022,(x,y,z),brass(.2))
def rim(x,y,z=2.3,p=16,at=None):light((x,y,z),at or (0,-.6,1.5),.3,p,(1,.66,.34))
def mE():
    build(rooms.salon)
    who('baroness',(-.52,-.70,0),-118,.98,arms={1:HOLD,-1:HIP});who('doctor',(-.98,.10,0),-62,.98,arms={-1:CHIN});who('pianist',(-.16,.62,0),-20,.94,arms={1:HOLD,-1:HOLD});who('notary',(.98,.18,0),72,.98,arms={1:BACK,-1:BACK});who('major',(.50,-.74,0),128,1.0,arms={-1:POINT,1:HIP})
    rim(-1.2,.9);rim(1.1,.9);cam((0,-3.05,1.62),(0,1,1.30),35);shades();out('mE')
def lE():
    build(rooms.office)
    who('croft',(-.54,-.66,0),-122,.98,arms={1:HOLD,-1:HOLD});who('baron',(-1.0,.12,0),-60,.98,arms={1:HIP});who('vane',(.22,.70,0),18,.96,arms={1:OPEN});who('abel',(1.02,.22,0),74,.98,arms={1:HOLD,-1:HOLD});who('pike',(.48,-.72,0),124,.98,arms={-1:CHIN,1:BACK})
    rim(-1.2,.9);rim(1.1,.9);cam((0,-3.0,1.62),(0,1,1.30),35);shades();out('lE')
def tE():
    reset(800,1000,64,hs=.03);w=tex('rosewood_veneer1',.8,tint=(.95,.6,.5));t=tex('lacquered_cherry_wood',.5,tint=(.7,.42,.3))
    room(2.7,7.4,2.5,tex('deco',.62,rough=.95),w,w,ceil=(.6,.55,.45),wh=.95,trim=t);linen=pbr((.8,.74,.62),rough=.9)
    for i in range(3):
        y=-.9+i*1.55
        for q in(-1,1):
            window(q*1.345,y,1.5,.95,.9,-q*90,brass(.35));box((.72,.8,.03),(q*.95,y,.76),linen,bev=.01);box((.7,.78,.3),(q*.95,y,.62),linen,bev=.02);shade(q*1.08,y+.12,.775,9)
            cyl(.034,.06,(q*.78,y-.16,.805),pbr((.75,.7,.62),rough=.2),r2=.042);cyl(.036,.002,(q*.78,y-.16,.832),pbr((.10,.04,.02),rough=.2));cyl(.065,.006,(q*.78,y-.16,.778),pbr((.75,.7,.62),rough=.2))
        cyl(.1,.09,(0,y,2.43),pbr((1,.75,.45),emit=4,ecol=(1,.55,.25)));light((0,y,2.25),None,.08,15,(1,.65,.35),'POINT')
    window(0,3.68,1.5,.8,.95,frame=brass(.35))
    who('count',(-.46,.30,0),-60,.98,arms={-1:CHIN});who('volkonsky',(-.42,-.95,0),-128,.98,arms={-1:OPEN,1:HIP});who('abbott',(.62,.62,0),58,.95,arms={1:HOLD,-1:HOLD});who('keller',(.0,.25,0),-14,.98,arms={1:HOLD,-1:HOLD});at_=lambda x,y,r,l,z:(x-l*math.sin(D(r)),y+l*math.cos(D(r)),z);tag('hk',at_(.0,.25,-14,-.27,1.12));tag('hp',at_(.44,-1.02,140,.20,.95));who('bastien',(.16,2.2,0),4,.98);who('professor',(.44,-1.02,0),140,.98,arms={-1:BACK,1:BACK})
    rim(-.9,1.6,2.2,22);rim(.9,1.6,2.2,22);light((0,-3.2,2.2),(0,.5,1.0),1,26,(1,.72,.45));cam((0,-3.4,1.62),(0,1,1.36),36);shades();out('tE')
def t36():
    build(rooms.corridor)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' and o.data.type=='POINT':o.data.energy*=.22
    for m in bpy.data.materials:
        if m.name.startswith('p') and m.use_nodes and m.node_tree.nodes.get('Principled BSDF'):
            e=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            if e.default_value==5:e.default_value=1.2
    person((.36,-.62,0),128,.98,arms={-1:[(.29,-.13,1.14),(.20,-.36,1.12)],1:[(.27,.03,1.12),(.26,-.02,.88)]},step=.09,collar=(.03,.03,.045),coat=(.03,.03,.04),hat='fedora',hatc=(.03,.03,.035),hair=(.02,.02,.02),band=(.02,.02,.03));light((.2,1.2,2.1),(.5,-.8,1.4),.3,12,(.4,.6,1));cam((-.42,-3.3,1.56),(.22,.8,1.42),36);out('t36')
if __name__=='__main__':globals()[sys.argv[1]](*sys.argv[2:])
