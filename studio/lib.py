import bpy,bmesh,math,os,json,random
from mathutils import Vector,Matrix,Euler
R=os.path.dirname(os.path.abspath(__file__));sc=None;TAGS={}
D=math.radians
def reset(w=800,h=1000,s=80,hdr='brown_photostudio_02',hs=.25,hr=0,exp=0):
    global sc,TAGS
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;TAGS={}
    sc.render.engine='CYCLES';c=sc.cycles;c.samples=s;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.max_bounces=8;c.transmission_bounces=8;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False
    sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','2'))
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=exp
    W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;n=W.node_tree;e=n.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(f'{R}/h/{hdr}.hdr')
    m=n.nodes.new('ShaderNodeMapping');m.inputs['Rotation'].default_value[2]=D(hr);t=n.nodes.new('ShaderNodeTexCoord');n.links.new(t.outputs['Generated'],m.inputs[0]);n.links.new(m.outputs[0],e.inputs[0])
    b=n.nodes['Background'];b.inputs[1].default_value=hs;n.links.new(e.outputs[0],b.inputs[0])
def pbr(col=(.8,.8,.8),metal=0,rough=.5,trans=0,ior=1.45,emit=0,ecol=None,coat=0):
    m=bpy.data.materials.new('p');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*col,1);I['Metallic'].default_value=metal;I['Roughness'].default_value=rough;I['Transmission Weight'].default_value=trans;I['IOR'].default_value=ior;I['Coat Weight'].default_value=coat
    if emit:I['Emission Color'].default_value=(*(ecol or col),1);I['Emission Strength'].default_value=emit
    return m
def thin(col=(1,1,1)):
    return pbr(col,0,0,1,1.02,coat=1)
    m=bpy.data.materials.new('thin');m.use_nodes=True;n=m.node_tree;n.nodes.clear();a=n.nodes.new('ShaderNodeBsdfTransparent');a.inputs[0].default_value=(*col,1);b=n.nodes.new('ShaderNodeBsdfGlossy');b.inputs['Roughness'].default_value=.03;x=n.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.07;o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(a.outputs[0],x.inputs[1]);n.links.new(b.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o.inputs[0]);return m
def brass(r=.25):return pbr((.78,.5,.18),1,r)
def steel(r=.3):return pbr((.6,.6,.62),1,r)
def tex(name,scale=1,tint=None,rough=None,metal=0,bump=1,sheen=0,rot=0):
    name={'herringbone_parquet':'par2','wpL':'wpG2','wpM':'wpM2','rosewood_veneer1':'rosy','rough_linen':'linen2'}.get(name,name)
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];L=n.links.new
    tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/scale,)*3;mp.inputs['Rotation'].default_value=(0,0,D(rot));L(tc.outputs['Object'],mp.inputs[0])
    def img(f,nc):
        t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{R}/t/{name}/{f}.jpg',check_existing=True);t.projection='BOX';t.projection_blend=.1
        if nc:t.image.colorspace_settings.name='Non-Color'
        L(mp.outputs[0],t.inputs[0]);return t.outputs[0]
    if os.path.exists(f'{R}/t/{name}/diff.jpg'):
        c=img('diff',0)
        if tint:
            x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L(c,x.inputs[6]);x.inputs[7].default_value=(*tint,1);c=x.outputs[2]
        L(c,b.inputs['Base Color'])
    elif tint:b.inputs['Base Color'].default_value=(*tint,1)
    if rough is None and os.path.exists(f'{R}/t/{name}/rough.jpg'):L(img('rough',1),b.inputs['Roughness'])
    else:b.inputs['Roughness'].default_value=rough or .5
    if os.path.exists(f'{R}/t/{name}/nor.jpg'):
        g=n.nodes.new('ShaderNodeBump');g.inputs['Strength'].default_value=.35*bump;g.inputs['Distance'].default_value=.004
        r=n.nodes.new('ShaderNodeSeparateColor');L(img('nor',1),r.inputs[0]);L(r.outputs[1],g.inputs['Height']);L(g.outputs[0],b.inputs['Normal'])
    b.inputs['Metallic'].default_value=metal;b.inputs['Sheen Weight'].default_value=sheen*.12
    return m
def pic(path,rough=.7,emit=0):
    m=bpy.data.materials.new('i');m.use_nodes=True;n=m.node_tree;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(path);b=n.nodes['Principled BSDF'];n.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if emit:n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
def put(o,loc,rot,mat,par=None):
    if mat:
        o.data.materials.clear();o.data.materials.append(mat)
    o.location=loc;o.rotation_euler=[D(a) for a in rot]
    if par:o.parent=par
    return o
def mk(f,mat,loc,rot,par,smooth=True):
    bm=bmesh.new();f(bm);me=bpy.data.meshes.new('m')
    for q in bm.faces:q.smooth=smooth
    bm.to_mesh(me);bm.free();o=bpy.data.objects.new('m',me);sc.collection.objects.link(o);return put(o,loc,rot,mat,par)
def box(d,loc=(0,0,0),mat=None,rot=(0,0,0),bev=.004,par=None):
    def f(bm):
        bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=d,verts=bm.verts)
        if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(d)*.45),segments=2,profile=.6,affect='EDGES')
    o=mk(f,mat,loc,rot,par,bool(bev))
    if bev:o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def cyl(r,h,loc=(0,0,0),mat=None,rot=(0,0,0),r2=None,v=48,bev=0,par=None):
    o=mk(lambda bm:bmesh.ops.create_cone(bm,cap_ends=True,radius1=r,radius2=r if r2 is None else r2,depth=h,segments=v),mat,loc,rot,par)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)<5
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    else:o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def ball(r,loc,mat,sc_=(1,1,1),par=None):
    o=mk(lambda bm:bmesh.ops.create_uvsphere(bm,u_segments=32 if r>.02 else 12,v_segments=16 if r>.02 else 8,radius=r),mat,loc,(0,0,0),par);o.scale=sc_;return o
def ring(R1,r,loc,mat,rot=(0,0,0),par=None):
    def f(bm):
        N,M=64,12;V=[[bm.verts.new(((R1+r*math.cos(j*2*math.pi/M))*math.cos(i*2*math.pi/N),(R1+r*math.cos(j*2*math.pi/M))*math.sin(i*2*math.pi/N),r*math.sin(j*2*math.pi/M))) for j in range(M)] for i in range(N)]
        for i in range(N):
            for j in range(M):bm.faces.new((V[i][j],V[(i+1)%N][j],V[(i+1)%N][(j+1)%M],V[i][(j+1)%M]))
    return mk(f,mat,loc,rot,par)
def plane(w,h,loc,mat,rot=(0,0,0),par=None):
    me=bpy.data.meshes.new('p');me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);u=me.uv_layers.new()
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[i].uv=c
    o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);return put(o,loc,rot,mat,par)
def text(s,size,loc,mat,rot=(0,0,0),ex=.001,font='playfair',par=None):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=ex;c.bevel_depth=ex*.3;c.align_x='CENTER';c.align_y='CENTER';c.font=bpy.data.fonts.load(f'{R}/f/{font}.ttf',check_existing=True)
    o=bpy.data.objects.new('t',c);sc.collection.objects.link(o);return put(o,loc,rot,mat,par)
def empty(loc=(0,0,0),rot=(0,0,0),s=1):
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e);e.location=loc;e.rotation_euler=[D(a) for a in rot];e.scale=(s,)*3;return e
def load(a,loc=(0,0,0),rot=(0,0,0),s=1,only=None,skip=(),mat=None,ground=True):
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{R}/m/{a}/{a}.gltf');new=[o for o in bpy.data.objects if o not in old]
    for o in list(new):
        if o.type=='MESH' and ((only and not any(k in o.name for k in only)) or any(k in o.name for k in skip)):new.remove(o);bpy.data.objects.remove(o)
    bpy.context.view_layer.update();me=[o for o in new if o.type=='MESH'];P=[o.matrix_world@Vector(c) for o in me for c in o.bound_box]
    lo=[min(p[i] for p in P) for i in range(3)];hi=[max(p[i] for p in P) for i in range(3)]
    e=empty();off=Vector((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2] if ground else -(lo[2]+hi[2])/2))
    for o in new:
        if o.parent is None:o.matrix_world=Matrix.Translation(off)@o.matrix_world;w=o.matrix_world.copy();o.parent=e;o.matrix_world=w
    if mat:
        for o in me:o.data.materials.clear();o.data.materials.append(mat)
    e.location=loc;e.rotation_euler=[D(x) for x in rot];e.scale=(s,)*3;e['dim']=[hi[i]-lo[i] for i in range(3)];e['parts']=[o.name for o in me];return e
def light(loc,at,size,power,col=(1,.8,.55),kind='AREA'):
    l=bpy.data.lights.new('l',kind);l.energy=power;l.color=col
    if kind=='AREA':l.size=size
    else:l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc
    if at is not None:o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def cam(loc,at,lens=50,fs=0,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_start=.001;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o;o.location=loc
    o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if fs:c.dof.use_dof=True;c.dof.aperture_fstop=fs;c.dof.focus_distance=(Vector(focus or at)-Vector(loc)).length
def tag(k,p):TAGS[k]=p
def flame(loc,s=1,power=6,par=None):
    ball(.006*s,loc,pbr((1,.5,.1),emit=45,ecol=(1,.48,.13)),(1,1,2.6),par)
    if not par:light(Vector(loc)+Vector((0,0,.03*s)),None,.02,power,(1,.55,.22),'POINT')
def gem(r,loc,rot,mat):
    bm=bmesh.new();N=16;ringv=lambda R,z,n,o:[bm.verts.new((R*math.cos((i+o)*2*math.pi/n),R*math.sin((i+o)*2*math.pi/n),z)) for i in range(n)]
    ringv(.56,.34,8,.5);ringv(.8,.2,8,0);ringv(1,.03,N,0);ringv(1,-.02,N,0);ringv(.5,-.46,8,.5);bm.verts.new((0,0,-.86));bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.scale(bm,vec=(r,)*3,verts=bm.verts)
    me=bpy.data.meshes.new('g');bm.to_mesh(me);o=bpy.data.objects.new('g',me);sc.collection.objects.link(o);return put(o,loc,rot,mat)
def dia(col=(1,1,1),ior=2.3):return pbr(col,0,0,1,ior)
def key(loc,rot,s=1,mat=None,kind='old',tag_=None):
    m=mat or brass(.3);e=empty(loc,rot,s)
    if kind=='old':
        for x,y in((-.018,0),(.0,.018),(.0,-.018)):ring(.013,.0035,(x-.05,y,0),m,par=e)
        cyl(.0045,.112,(-.001,0,0),m,(0,90,0),par=e);ring(.006,.003,(-.026,0,0),m,(0,90,0),par=e)
        box((.012,.022,.004),(.042,-.012,0),m,bev=.001,par=e);box((.005,.012,.004),(.030,-.008,0),m,bev=.001,par=e);ball(.0055,(.055,0,0),m,par=e)
    else:
        cyl(.007,.085,(.0,0,0),m,(0,90,0),par=e);cyl(.006,.075,(-.045,0,0),m,(90,0,0),par=e)
        for y in(-.038,.038):ball(.009,(-.045,y,0),m,par=e)
        box((.03,.011,.011),(.052,0,0),m,bev=.001,par=e);ring(.0085,.003,(.034,0,0),m,(0,90,0),par=e)
    return e
def paper(w,h,loc,rot=(0,0,0),img=None,lines=0,col=(.78,.68,.5)):
    e=empty(loc,rot);(plane(w,h,(0,0,.0008),pic(img),par=e) if img else 0);box((w,h,.0006),(0,0,0),tex('rough_linen',.3,tint=col,rough=.9,bump=.2),bev=0,par=e)
    k=pbr((.05,.03,.03),rough=.8);random.seed(int(w*1e4))
    for i in range(lines):
        L=w*random.uniform(.55,.8);box((L,h*.012,.0001),(-(w*.8-L)/2,h*.36-i*h*.72/max(lines-1,1),.0005),k,bev=0,par=e)
    return e
def room(w,d,h,floor,wall,wains=None,ceil=(.5,.46,.4),wh=1.0,trim=None):
    plane(w,d,(0,0,0),floor);plane(w,h,(0,d/2,h/2),wall,(90,0,0));plane(d,h,(-w/2,0,h/2),wall,(90,0,90));plane(d,h,(w/2,0,h/2),wall,(90,0,-90));plane(w,d,(0,0,h),pbr(ceil,rough=.9),(180,0,0))
    if wains:
        t=trim or wains
        for D_,L_ in(((w,.03,wh),(0,d/2-.015,wh/2)),((.03,d,wh),(-w/2+.015,0,wh/2)),((.03,d,wh),(w/2-.015,0,wh/2))):box(D_,L_,wains,bev=0)
        for z,t_ in((wh,.05),(.07,.14),(h-.05,.12)):
            box((w,.07,t_),(0,d/2-.035,z),t,bev=.012);box((.07,d,t_),(-w/2+.035,0,z),t,bev=.012);box((.07,d,t_),(w/2-.035,0,z),t,bev=.012)
        n=int(w/.62)
        for i in range(n):
            x=-w/2+(i+.5)*w/n;ww=w/n*.72
            for dx,dz,sx,sz in((0,wh*.3,ww,.02),(0,-wh*.3,ww,.02),(-ww/2,0,.02,wh*.6),(ww/2,0,.02,wh*.6)):box((sx,.03,sz),(x+dx,d/2-.035,wh*.54+dz),t,bev=.008)
def crop(img,a):
    from PIL import Image
    f=f'{R}/sky_{img}_{round(a*100)}.png'
    if not os.path.exists(f):
        i=Image.open(f'{R}/{img}.png');W,H=i.size;h=min(H,int(W/a));w=int(h*a);x=max(0,min(W-w,580-int(w*.7)));i.crop((x,max(0,250-int(h*.3)),x+w,max(0,250-int(h*.3))+h)).save(f+f'.{os.getpid()}.png');os.replace(f+f'.{os.getpid()}.png',f)
    return f
def window(cx,y,z,w,h,rot=0,frame=None,img='night',strength=1,par=None):
    e=empty((cx,y,z),(0,0,rot));sky=pic(crop(img,w/h),1);b=sky.node_tree.nodes['Principled BSDF'];b.inputs['Emission Strength'].default_value=.55*strength;sky.node_tree.links.new(sky.node_tree.nodes['Image Texture'].outputs[0],b.inputs['Emission Color']);b.inputs['Specular IOR Level'].default_value=0;b.inputs['Base Color'].default_value=(0,0,0,1)
    for l in list(b.inputs['Base Color'].links):sky.node_tree.links.remove(l)
    plane(w,h,(0,-.005,0),sky,(90,0,0),par=e)
    f=frame or tex('walnut_veneer',.6)
    for d_,l_ in(((w+.14,.07,.08),(0,-.03,h/2)),((w+.2,.13,.07),(0,-.05,-h/2)),((.08,.07,h),(-w/2,-.03,0)),((.08,.07,h),(w/2,-.03,0)),((.035,.05,h),(0,-.03,0)),((w,.05,.035),(0,-.03,h*.12))):box(d_,l_,f,bev=.008,par=e)
    if img!='fog':ball(1,(0,-.045,-h/2+.045),tex('snow_02',.4,tint=(.6,.75,1)),(w*.47,.04,.055),par=e)
    return e
ROM=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']
def dial(e,r,h,m,face=(.86,.78,.6),sec=None):
    cyl(r,.004*r/.1,(0,0,0),pbr(face,rough=.45),v=72,par=e);k=pbr((.02,.015,.02),rough=.4);u=r/.1;ring(r*.70,.0006*u,(0,0,.002*u),k,par=e);ring(r*.96,.0008*u,(0,0,.002*u),k,par=e)
    for i in range(12):a=D(90-i*30);text(ROM[i],.027*u,(math.cos(a)*r*.83,math.sin(a)*r*.83,.0022*u),k,(0,0,-i*30),.0003*u,par=e)
    for i in range(60):a=D(i*6);box((.002*u if i%5 else .004*u,.0008*u if i%5 else .0018*u,.0004*u),(math.cos(a)*r*.68,math.sin(a)*r*.68,.0023*u),k,(0,0,i*6),bev=0,par=e)
    for L,w,ang in((.045,.0085,(h%12+m/60)*30),(.066,.0055,m*6)):
        p=empty((0,0,.005*u),(0,0,-ang));p.parent=e;box((w*u*.45,L*u*1.15,.001*u),(0,L*u*.46,0),k,bev=0,par=p);q=box((w*u*1.3,w*u*1.3,.001*u),(0,L*u*.72,0),k,(0,0,45),bev=0,par=p)
    cyl(.005*u,.004*u,(0,0,.006*u),brass(),par=e)
def still(surf='dark_wood',lay=1.0,back=(.03,.02,.02),tint=None):
    plane(6,6,(0,0,0),tex(surf,lay,tint=tint or ((.42,.34,.40) if surf=='dark_wood' else None),rough=.5 if surf=='lacquered_cherry_wood' else None));plane(8,5,(0,2.4,2),pbr(back,rough=.9),(90,0,0))
    light((-.6,-.35,.75),(0,0,.03),.35,13,(1,.72,.42));light((.7,.5,.5),(0,0,.03),.5,7,(.45,.62,1));light((0,.1,1.1),(0,0,0),.25,5,(1,.9,.75))
def out(name,fog=0):
    from bpy_extras.object_utils import world_to_camera_view as wc
    c=sc.camera.data
    if sc.render.resolution_y==1000:sc.render.resolution_y=1340;c.sensor_height*=1.34;c.shift_y=-170/1340
    bpy.context.view_layer.update();t={k:[round(v[0]*100,1),round(100-v[1]*100,1)] for k,p in TAGS.items() for v in[wc(sc,sc.camera,Vector(p))]}
    json.dump(t,open(f'{R}/r/{name}.json','w'))
    if os.environ.get('NR'):return
    if os.environ.get('INK'):
        v=bpy.context.view_layer
        for i,o in enumerate(x for x in sc.objects if x.type in('MESH','FONT','CURVE')):o.pass_index=i+1+(2000 if o.get('shade') else 0)
        for i,m in enumerate(bpy.data.materials):
            b=m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None;m.pass_index=i+1+(1000 if (b and b.inputs['Transmission Weight'].default_value>.3) or 'glass' in m.name.lower() or any(x.type=='BSDF_GLASS' or x.type=='BSDF_TRANSPARENT' for x in (m.node_tree.nodes if m.use_nodes else [])) else 0)
        v.use_pass_z=v.use_pass_normal=v.use_pass_object_index=v.use_pass_material_index=v.use_pass_diffuse_color=v.use_pass_emit=True
        S=sc.render.image_settings
        if hasattr(S,'media_type'):S.media_type='MULTI_LAYER_IMAGE'
        sc.render.resolution_percentage=int(os.environ.get('PV','150'));S.file_format='OPEN_EXR_MULTILAYER';S.color_depth='16';sc.cycles.samples=int(os.environ.get('SM','24'));sc.render.filepath=f'{R}/x/{name}.exr';os.makedirs(f'{R}/x',exist_ok=True);bpy.ops.render.render(write_still=True);print('OK',name,t,flush=True);return
    if os.environ.get('PV'):sc.render.resolution_percentage=int(os.environ['PV']);sc.cycles.samples=int(os.environ.get('SM','24'))
    sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=92;sc.render.filepath=f'{R}/r/{name}.jpg';bpy.ops.render.render(write_still=True);print('OK',name,t,flush=True)
    if fog:
        m=bpy.data.materials.new('z');m.use_nodes=True;n=m.node_tree;n.nodes.clear();c=n.nodes.new('ShaderNodeCameraData');d=n.nodes.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=fog;e=n.nodes.new('ShaderNodeEmission');o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(c.outputs['View Distance'],d.inputs[0]);n.links.new(d.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],o.inputs[0])
        bpy.context.view_layer.material_override=m;sc.cycles.samples=4;sc.cycles.use_denoising=False;sc.view_settings.view_transform='Raw';sc.view_settings.look='None';sc.view_settings.exposure=0;sc.render.image_settings.file_format='PNG';sc.world.node_tree.nodes['Background'].inputs[1].default_value=9;sc.render.filepath=f'{R}/r/{name}_z.png';bpy.ops.render.render(write_still=True)
