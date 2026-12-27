"""What an illustrator adds and a 3D shape lacks: uneven shapes, and marks drawn on every surface (creases, stitches, scratches, grain).
The marks are textures drawn stroke by stroke with a tapering pen; the ink filter then inks them like any other line."""
import numpy as np,cv2,os
R=os.path.dirname(os.path.abspath(__file__));N=1400
def stroke(I,p,w,v=0.,rng=None):
    """one pen stroke through the points p: starts thin, swells, lifts off"""
    p=np.array(p,'f4');n=max(12,int(np.linalg.norm(np.diff(p,axis=0),axis=1).sum()/3));t=np.linspace(0,len(p)-1,n);k=np.arange(len(p));x=np.interp(t,k,p[:,0]);y=np.interp(t,k,p[:,1]);u=np.linspace(0,1,n);r=w*(np.sin(np.pi*u**.75)**.7)*(1 if rng is None else 1+.35*np.interp(u,np.linspace(0,1,6),rng.uniform(-1,1,6)))
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            if x.max()+ox<-20 or x.min()+ox>N+20 or y.max()+oy<-20 or y.min()+oy>N+20:continue
            for i in range(n-1):
                if r[i]>.25:cv2.line(I,(int((x[i]+ox)*16),int((y[i]+oy)*16)),(int((x[i+1]+ox)*16),int((y[i+1]+oy)*16)),v,max(1,int(round(r[i]*2))),cv2.LINE_AA,4)
def walk(rng,x,y,a,L,bend,n=9):
    P=[(x,y)]
    for _ in range(n):a+=rng.uniform(-bend,bend);x+=np.cos(a)*L/n;y+=np.sin(a)*L/n;P.append((x,y))
    return P
def leather(seed=1):
    g=np.random.default_rng(seed);I=np.full((N,N),1.,'f4')
    for _ in range(34):   # long creases, with short ones branching off
        x,y,a=g.uniform(0,N),g.uniform(0,N),g.uniform(-.5,.5)+(np.pi/2 if g.random()<.3 else 0);P=walk(g,x,y,a,g.uniform(120,420),.35);stroke(I,P,g.uniform(1.6,3.4),.12,g)
        for _ in range(g.integers(1,4)):q=P[g.integers(2,8)];stroke(I,walk(g,*q,a+g.choice((-1,1))*g.uniform(.5,1),g.uniform(30,110),.3,5),g.uniform(1.,2.),.2,g)
    for _ in range(26):   # little families of parallel nicks where it has rubbed
        x,y,a=g.uniform(0,N),g.uniform(0,N),g.uniform(0,3.1)
        for k in range(g.integers(3,7)):stroke(I,walk(g,x+k*11*np.cos(a+1.57),y+k*11*np.sin(a+1.57),a+g.uniform(-.1,.1),g.uniform(24,70),.06,3),1.5,.15,g)
    for _ in range(420):x,y=g.uniform(0,N,2);cv2.circle(I,(int(x),int(y)),int(g.integers(1,3)),float(g.uniform(.1,.4)),-1,cv2.LINE_AA)
    return I
def wood(seed=2):
    g=np.random.default_rng(seed);I=np.full((N,N),1.,'f4');kn=[(g.uniform(0,N),g.uniform(0,N),g.uniform(26,48)) for _ in range(4)]
    f=lambda x,y:sum((18+r)*np.sign(y-b+.01)*np.exp(-((x-a)/(r*3.2))**2-((y-b)/(r*2.4))**2) for a,b,r in kn)
    y=0
    while y<N:
        y+=g.uniform(15,38);x=g.uniform(-300,0)
        while x<N:
            L=g.uniform(160,760);xs=np.linspace(x,x+L,30);ph=g.uniform(0,6);stroke(I,[(q,y+f(q,y)+4*np.sin(q/140+ph)) for q in xs],g.uniform(1.2,3.2),.15,g);x+=L+g.uniform(30,260)
    return I
def cloth(seed=3):
    g=np.random.default_rng(seed);I=np.full((N,N),1.,'f4')
    for _ in range(26):   # folds: long soft strokes with a hook
        x,y,a=g.uniform(0,N),g.uniform(0,N),g.choice((.4,1.2,2.2))+g.uniform(-.3,.3);stroke(I,walk(g,x,y,a,g.uniform(120,380),.22),g.uniform(1.5,3.2),.12,g)
    for _ in range(60):
        x,y=g.uniform(0,N,2)
        for k in range(g.integers(3,6)):stroke(I,[(x+k*9,y),(x+k*9+16,y+22)],1.2,.3,g)
    return I
def make():
    os.makedirs(R+'/t/pen',exist_ok=True)
    for n,f in(('leather',leather),('wood',wood),('cloth',cloth)):cv2.imwrite(f'{R}/t/pen/{n}.png',(f()*255).astype('u1'))
def ink(m,kind,scale=.5,k=.85):
    """lay the drawn marks over the colour of a material"""
    import bpy
    n=m.node_tree;S=n.nodes;L=n.links.new;b=S['Principled BSDF'];i=b.inputs['Base Color'];t=S.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{R}/t/pen/{kind}.png',check_existing=True);t.image.colorspace_settings.name='Non-Color';t.projection='BOX';t.projection_blend=.02
    c=S.new('ShaderNodeTexCoord');a=S.new('ShaderNodeVectorMath');a.operation='ADD';o=S.new('ShaderNodeObjectInfo');q=S.new('ShaderNodeVectorMath');q.operation='SCALE';q.inputs['Scale'].default_value=1/scale;L(c.outputs['Object'],q.inputs[0]);L(q.outputs[0],a.inputs[0]);L(o.outputs['Random'],a.inputs[1]);L(a.outputs[0],t.inputs[0])
    x=S.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=k
    if i.links:L(i.links[0].from_socket,x.inputs[6])
    else:x.inputs[6].default_value=i.default_value
    L(t.outputs[0],x.inputs[7]);L(x.outputs[2],i);return m
def hand(k=1.,skip=()):
    """nothing made by hand is square: every shape bulges, leans and dips a little, all neighbours together"""
    import bpy,bmesh
    from mathutils import noise,Vector
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or o.name in skip or len(o.data.vertices)>4000:continue
        s=max(o.dimensions);
        if s<.05 or s>3.5:continue
        for z in list(o.modifiers):
            if z.type=='BEVEL':z.segments=max(z.segments,2)
        bm=bmesh.new();bm.from_mesh(o.data);E=[e for e in bm.edges if e.calc_length()*max(o.matrix_world.to_scale())>s/7]
        if E:bmesh.ops.subdivide_edges(bm,edges=E,cuts=6,use_grid_fill=True)
        W=o.matrix_world;V=W.inverted();a=min(.012,.010*s**.6)*k
        for v in bm.verts:
            p=W@v.co;d=noise.noise_vector(p*3.1)+noise.noise_vector(p*9+Vector((5,1,7)))*.35;v.co=V@(p+Vector(d)*a)
        bm.to_mesh(o.data);bm.free()
if __name__=='__main__':make()
