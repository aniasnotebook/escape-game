import sys;W0=sys.argv[1:];sys.argv=['x','none']
import builtins
from floors import *
import rooms
PZ=-.003
def curtain(x0,x1,y,z0,z1,m,n=7,seed=1):
    random.seed(seed);ph=[random.uniform(-.5,.5) for _ in range(n+2)];U,V=n*14,60
    def f(bm):
        g=[]
        for j in range(V+1):
            v=j/V;z=z1+(z0-z1)*v;r=[]
            for i in range(U+1):
                u=i/U;k=u*n;a=k*2*math.pi+ph[int(min(k,n))]*.5*math.sin(math.pi*(k%1))+.25*math.sin(3*v+k);sp=1-.10*math.sin(math.pi*min(1,v*1.1))
                x=(x0+x1)/2+(u-.5)*(x1-x0)*sp+.010*math.sin(a*2+4*v);r.append(bm.verts.new((x,y+(.030+.022*v)*math.sin(a)+.008*math.sin(2.7*a+5*v),z)))
            g.append(r)
        for a,b in zip(g,g[1:]):
            for i in range(U):bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    o=mk(f,m,(0,0,0),(0,0,0),None);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.006;return o
def hero(*o):
    for x in o:
        if x:x['hero']=1
        for c in getattr(x,'children_recursive',[]):c['hero']=1
def jewel(r,loc,rot=(0,0,0)):
    # the diamond as an illustrator paints it: flat facets from white to ice blue
    o=gem(r,loc,rot,None);M=[]
    for c in((.93,.98,1),(.62,.86,.98),(.30,.62,.90),(.80,.94,1),(.45,.75,.95),(.16,.40,.72)):m=pbr(c,rough=.25);m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(*c,1);m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.22;M.append(m)
    o.data.materials.clear();[o.data.materials.append(m) for m in M]
    import bmesh as B;bm=B.new();bm.from_mesh(o.data);B.ops.dissolve_limit(bm,angle_limit=.02,verts=bm.verts,edges=bm.edges)
    for i,f in enumerate(sorted(bm.faces,key=lambda f:(round(f.calc_center_median().z,3),math.atan2(f.calc_center_median().y,f.calc_center_median().x)))):f.smooth=False;f.material_index=0 if f.normal.z>.9 else (i*5+i//3)%6
    bm.to_mesh(o.data);bm.free();hero(o);return o
def clearcase(x,y,z,w,h):
    b=brass(.25);q=w/2;out=[]
    for a in(-1,1):
        for c in(-1,1):out.append(box((.011,.011,h),(x+a*q,y+c*q,z+h/2),b,bev=.002))
        for t in(z+.006,z+h):out+=[box((w+.011,.011,.011),(x,y+a*q,t),b,bev=.002),box((.011,w+.011,.011),(x+a*q,y,t),b,bev=.002)]
    out.append(box((.045,.012,.05),(x,y-q-.008,z+.04),b,bev=.003));cyl(.005,.004,(x,y-q-.016,z+.045),pbr((.02,.015,.02)),(90,0,0));hero(*out)
def teal(e,c=(.30,.78,.80)):
    for n in e['parts']:
        for m in bpy.data.objects[n].data.materials:
            N=m.node_tree.nodes;L=m.node_tree.links.new;b=N['Principled BSDF']
            if not b.inputs['Base Color'].links:continue
            q=b.inputs['Base Color'].links[0].from_socket;w=N.new('ShaderNodeRGBToBW');L(q,w.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.07;r.inputs[2].default_value=.14;L(w.outputs[0],r.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';L(q,x.inputs[6]);x.inputs[7].default_value=(*c,1);L(r.outputs[0],x.inputs[0]);L(x.outputs[2],b.inputs['Base Color'])
def salon(name='salon',figs=None):
    rug('salonrug.png',1560,1200);reset(hs=.07)
    wood=aged('wood_table_worn',.6,(1.9,1.35,.95),.06,.35,.8,.45,(.72,.48,.28),coat=.15);dk=aged('dark_wood',.6,(1.0,.80,.62),.08,.35,.8,.5,(.7,.48,.28),coat=.15,sat=.8);rooms.wal=lambda:dk
    wp=aged('wpM2',.7,(1.25,1.2,1.1),0,0,.6,.85,shift=False)
    room(4.2,4.2,3.2,pbr((.01,.006,.004)),wp,wood,wh=1.05,trim=dk,ceil=(.55,.50,.42))
    parquet(4.2,4.2,aged('dark_wood',.62,(2.3,1.85,1.3),.40,.3,.8,.34,(.8,.55,.3),coat=.18,sat=.62,rot=90),L=.42,B=.084)
    m=pic('salonrug.png',.95);m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.1;w,h=3.1,2.35;box((w,h,.010),(0,.25,.005),pbr((.10,.02,.04),rough=1),bev=.003);plane(w-.004,h-.004,(0,.25,.0107),m)
    fr=pbr((.62,.50,.34),rough=1);c=bpy.data.curves.new('f','CURVE');c.dimensions='3D';c.bevel_depth=.0022;c.bevel_resolution=1
    for s in(-1,1):
        for i in range(260):
            y=.25-h/2+i*h/259;sp=c.splines.new('POLY');sp.points.add(1);l=random.uniform(.05,.07)
            for q,p in zip(sp.points,((s*w/2,y,.006),(s*(w/2+l),y+random.uniform(-.012,.012),.002))):q.co=(*p,1)
    o=bpy.data.objects.new('f',c);lib.sc.collection.objects.link(o);o.data.materials.append(fr)
    rooms.clock((-1.42,1.78,0),1.08);k=brass(.38);o=cyl(.118,.006,(-1.42,1.78-.118*1.08,1.985*1.08),k,(90,0,0),v=64,bev=.002);o.scale=(.80,.40,1);load('GothicCommode_01',(1.32,1.72,0),s=.95);hero(load('Lantern_01',(1.06,1.66,1.151),(0,0,15),1.15));load('brass_vase_03',(1.58,1.66,1.151),s=.8)
    flame((1.06,1.66,1.245),1.0,0);light((1.06,1.60,1.27),None,.03,11,(1,.60,.27),'POINT')
    window(0,2.08,1.95,.95,1.6,frame=dk,strength=1.3)
    vel=aged('velour_velvet',.4,(.50,.045,.07),0,0,.7,.85);vel.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.25
    curtain(-.96,-.46,1.95,.55 if 0 else .95,2.95,vel,5,1);curtain(.46,.96,1.95,.95,2.95,vel,5,2);br=brass(.3);cyl(.018,2.15,(0,1.95,2.98),br,(0,90,0));[ball(.035,(s*1.09,1.95,2.98),br) for s in(-1,1)];[ring(.026,.005,(s*(.48+i*.10),1.95,2.972),br,(0,90,0)) for s in(-1,1) for i in range(5)]
    load('side_table_tall_01',(0,.75,0),s=1.12);z=.853;cu=box((.24,.24,.06),(0,.75,z+.035),tex('velour_velvet',.2,tint=(.10,.13,.46),rough=.9,sheen=.6),bev=.028);hero(cu);jewel(.085,(0,.735,z+.135),(16,8,10));clearcase(0,.75,z,.34,.34)
    teal(load('ArmChair_01',(-.86,.25,0),(0,0,38),.9));load('side_table_tall_01',(.86,.1,0),(0,0,20),.86);hero(paper(.21,.14,(.86,.07,.66),(0,0,24),lines=4,col=(1,.96,.86)))
    load('Chandelier_02',(0,.6,2.25),s=1.15)
    for k in range(6):a=k*math.pi/3;light((.30*math.cos(a),.6+.30*math.sin(a),2.42),None,.05,30,(1,.78,.52),'POINT')
    light((0,1.85,2.2),(.1,0,.2),.7,34,(.42,.58,1));light((1.2,-2.6,2.0),(0,.8,.8),1.8,95,(1,.84,.64));l=light((.0,.35,2.15),(0,.75,.93),.05,170,(1,.94,.84),'SPOT');l.data.spot_size=D(24);l.data.spot_blend=.8
    if figs:figs()
    cam((1.05,-3.0,1.42),(0,1,1.12),37);c=lib.sc.camera.data;c.sensor_height*=1.34;c.shift_y=-170/1340;(layers if os.environ.get('EXR') else shot)(name,800,1340)
if W0==['salon']:salon()
