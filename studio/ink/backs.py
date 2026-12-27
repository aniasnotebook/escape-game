"""the backs of the cards: one drawn view for each adventure, with a plain disc for the number"""
from guests import *
import rooms
UP=.02   # one bar only, never a cross: near the middle, or high up on the train
def snow():return pbr((.80,.88,1),rough=.9)
def fir(x,y,s=1):
    g=paint((.03,.16,.13));n=snow();cyl(.05*s,.3*s,(x,y,.12*s),paint((.16,.08,.04)))
    for i in range(5):
        z=(.28+i*.27)*s;r=(.46-.082*i)*s;cyl(r,.40*s,(x,y,z+.12*s),g,(0,0,i*17),r2=r*.22,v=11);cyl(r*.80,.16*s,(x,y,z+.255*s),n,(0,0,i*17+9),r2=r*.22,v=9)
def hill(w,d,loc,seed,h=.25,m=None,n=60):
    random.seed(seed);P=[(random.uniform(-w/2,w/2),random.uniform(-d/2,d/2),random.uniform(.25,1)) for _ in range(9)]
    def f(bm):
        V=[[bm.verts.new((-w/2+w*i/n,-d/2+d*j/n,h*sum(c*math.exp(-((-w/2+w*i/n-a)**2+(-d/2+d*j/n-b)**2)/(.05*w*w)) for a,b,c in P)/2)) for i in range(n+1)] for j in range(n+1)]
        for a,b in zip(V,V[1:]):
            for i in range(n):bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    return mk(f,m or snow(),loc,(0,0,0),None)
def roof(w,d,h,loc,m,ov=.10):
    def f(bm):
        a=[bm.verts.new(p) for p in((-w/2-ov,-d/2-ov,0),(w/2+ov,-d/2-ov,0),(w/2+ov,d/2+ov,0),(-w/2-ov,d/2+ov,0))];t=[bm.verts.new((-w/2+h*.55,0,h)),bm.verts.new((w/2-h*.55,0,h))]
        for q in((a[0],a[1],t[1],t[0]),(a[1],a[2],t[1]),(a[2],a[3],t[0],t[1]),(a[3],a[0],t[0]),(a[3],a[2],a[1],a[0])):bm.faces.new(q)
    return mk(f,m,loc,(0,0,0),None,False)
def pane(x,y,z,w,h,lit=1,fr=None):
    box((w+.07,.06,h+.07),(x,y,z),fr or paint((.80,.74,.60)),bev=.008);box((w,.02,h),(x,y-.030,z),pbr((1,.62,.16) if lit else (.06,.10,.20),rough=.4,emit=.75 if lit else 0,ecol=(1,.50,.09)),bev=0);(glow(x,y-.28,z,4.5) if lit else 0)
    box((w,.03,.024),(x,y-.036,z+UP*h),fr or paint((.80,.74,.60)),bev=0);box((w+.14,.09,.05),(x,y-.03,z-h/2-.05),snow(),bev=.018)
def rows(a,b,gap,W=.22,H=.075,k=.35):
    """bricks or tiles laid in rows that run along the wall, whatever way it faces"""
    m=pbr(a,rough=.85);n=m.node_tree;N=n.nodes;L=n.links.new;t=N.new('ShaderNodeTexBrick');g=N.new('ShaderNodeNewGeometry');p=N.new('ShaderNodeSeparateXYZ');L(g.outputs['Position'],p.inputs[0]);nn=N.new('ShaderNodeSeparateXYZ');L(g.outputs['True Normal'],nn.inputs[0]);q=N.new('ShaderNodeMath');q.operation='ABSOLUTE';L(nn.outputs[0],q.inputs[0]);r=N.new('ShaderNodeMath');r.operation='GREATER_THAN';r.inputs[1].default_value=.7;L(q.outputs[0],r.inputs[0])
    x=N.new('ShaderNodeMix');L(r.outputs[0],x.inputs[0]);L(p.outputs[0],x.inputs[2]);L(p.outputs[1],x.inputs[3]);c=N.new('ShaderNodeCombineXYZ');L(x.outputs[0],c.inputs[0]);L(p.outputs[2],c.inputs[1]);L(c.outputs[0],t.inputs['Vector'])
    for k_,v in(('Color1',(*a,1)),('Color2',(*b,1)),('Mortar',(*gap,1)),('Scale',1),('Mortar Size',.0075),('Mortar Smooth',.1),('Bias',-.1),('Brick Width',W),('Row Height',H)):t.inputs[k_].default_value=v
    L(t.outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
def sky(top,low,name):
    import numpy as np,cv2
    r=np.random.default_rng(3);H,W=1000,1200;y=np.linspace(0,1,H)[:,None,None]**1.3;I=np.array(top)*(1-y)+np.array(low)*y;n=cv2.GaussianBlur(r.standard_normal((H,W)),(0,0),sigmaX=90,sigmaY=16);n=n/n.std();n2=cv2.GaussianBlur(r.standard_normal((H,W)),(0,0),sigmaX=34,sigmaY=8);n=n+.45*n2/n2.std();I=I*(1+.16*np.tanh(np.round(n*1.6)/1.6))[...,None];cv2.imwrite(f'{R}/{name}.png',(I[...,::-1].clip(0,1)*255).astype('u1'));return f'{R}/{name}.png'
def night(top=(.035,.07,.20),low=(.16,.27,.50),name='sky_m',cool=(.55,.70,1)):
    reset(800,1000,64,hs=.10);m=pic(sky(top,low,name),1,emit=.55);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);[m.node_tree.links.remove(l) for l in list(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].links)]
    plane(30,24,(0,14,8),m,(90,0,0))
    def raw(loc,at,size,p,c):
        o=light(loc,at,size,p);o.data.color=c
    raw((-5,-5,7),(0,0,1),1.6,520,cool);raw((5,-3,4),(0,1,1),2,120,(1,.86,.66))
def glow(x,y,z,p=14,c=(1,.62,.22)):
    o=light((x,y,z),None,.12,p,kind='POINT');o.data.color=c
def bm():
    night();hill(14,9,(0,1,-.05),4,.45);br=rows((.46,.15,.10),(.33,.10,.085),(.62,.52,.44));st=paint((.62,.60,.62));sl=aged('dark_wood',.4,(.9,1.05,1.5),.1,.3,.6,.6)
    y=1.6;box((3.0,1.3,1.7),(0,y,.95),br,bev=.01);roof(3.0,1.3,.85,(0,y,1.80),snow());box((3.16,1.46,.07),(0,y,1.80),st,bev=.01);box((1.0,1.6,2.05),(0,y-.12,1.12),br,bev=.01)
    def gable(b):
        v=[b.verts.new(p) for p in((-.62,-1,0),(.62,-1,0),(0,-1,.72),(-.62,.8,0),(.62,.8,0),(0,.8,.72))]
        for q in((0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2),(1,0,3,4)):b.faces.new([v[i] for i in q])
    mk(gable,snow(),(0,y-.0,2.15),(0,0,0),None,False);mk(gable,br,(0,y-.06,2.12),(0,0,0),None,False).scale=(.86,.97,.86)
    for x in(-1.05,1.05):box((.26,.26,.75),(x,y+.1,2.55),br,bev=.01);box((.34,.34,.07),(x,y+.1,2.93),st,bev=.01);box((.30,.30,.05),(x,y+.1,2.99),snow(),bev=.02)
    for x in(-1.20,-.78,.78,1.20):[pane(x,y-.66,z,.24,.40,l) for z,l in((1.36,x!=1.20),(.62,x!=-.78))]
    [pane(x,y-.93,1.52,.24,.40,1) for x in(-.22,.22)];box((.46,.08,.80),(0,y-.94,.56),paint((.50,.04,.05)),bev=.02);cyl(.012,.10,(.15,y-1.0,.56),brass());box((.62,.10,.95),(0,y-.92,.60),st,bev=.02);[box((.9-.0*i,.22,.09),(0,y-1.05-.2*i,.16-.08*i),st,bev=.01) for i in range(3)]
    for x,yy,s in((-2.15,.9,1.35),(2.2,1.0,1.5),(-1.75,-.6,.85),(1.85,-.75,.95),(-3.0,2.5,1.7),(3.0,2.6,1.6)):fir(x,yy,s)
    for x in(-.55,.55):cyl(.018,.8,(x,-.35,.45),paint((.05,.05,.07)));box((.11,.11,.15),(x,-.35,.92),pbr((1,.8,.4),emit=1.4,ecol=(1,.7,.3)),bev=.01);glow(x,-.47,.92,16);box((.15,.15,.03),(x,-.35,1.01),paint((.05,.05,.07)),bev=.005)
    cam((0,-7.4,2.5),(0,1,2.45),50);out('bm')
def bt():
    global UP;UP=.24
    night((.42,.46,.72),(1.0,.70,.36),'sky_t',(1,.80,.60));bk=lib.sc.objects;w=[q for q in bk if q.type=='MESH'][0];w.location.x+=6;w.scale.x*=1.7;w.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.25;st=aged('plastered_wall_02',1.2,(.50,.62,1.0),.0,.2,.6,.8)
    from mathutils import noise
    PK=((-3.1,8.6,4.1,2.6),(-.9,9.6,3.2,2.0),(1.0,8.9,5.6,3.1),(4.6,8.8,4.6,2.8),(7.6,9.0,6.0,3.3),(10.6,8.8,4.4,2.6))
    def hgt(x,y):
        z=0
        for a,b,h,w in PK:
            d=math.hypot(x-a,(y-b)*1.0)/w;ang=math.atan2(y-b,x-a);rid=1+.20*math.sin(ang*5+a*3)+.10*math.sin(ang*11+b)
            z=max(z,h*max(0,1-d*rid)**1.12)
        n=noise.ridged_multi_fractal(Vector((x*.75,y*.75,3.1)),1.0,2.1,5,1.0,2.0);return z*(.86+.10*n)+.10*n-.2
    U,V=230,90
    def f(bm):
        g=[[bm.verts.new((x,y,hgt(x,y))) for x in [-5+18*i/U for i in range(U+1)]] for y in [5.2+5.4*j/V for j in range(V+1)]]
        for a,b in zip(g,g[1:]):
            for i in range(U):bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
        bm.normal_update()
        for q in bm.faces:
            c=q.calc_center_median();n=noise.noise(c*1.6);q.material_index=1 if (abs(noise.noise(Vector((c.x*2.2+c.z*.5,c.y*1.0,c.z*.8))))<.085 and c.z<3.4) or (c.z<1.5+.5*n and q.normal.z<.6) else 0
    o=mk(f,None,(0,0,0),(0,0,0),None);o.data.materials.append(snow());o.data.materials.append(pbr((.24,.31,.52),rough=.9));hill(30,10,(3,1.5,-.2),7,.5)
    r=paint((.012,.045,.20));c=paint((.86,.78,.60));g=brass(.3);k=paint((.05,.05,.07));box((30,1.5,.35),(4,.6,.12),snow(),bev=.1)
    for q in(-1,1):box((30,.05,.06),(4,.6+q*.30,.33),steel(.35),bev=.01)
    for i in range(-24,60):box((.10,.95,.05),(i*.28,.6,.285),paint((.22,.12,.07)),bev=.01)
    for j,x0 in enumerate((-5.24,-2.62,0,2.62,5.24,7.86)):
        box((2.5,.92,.62),(x0,.6,.86),r,bev=.03);box((2.5,.90,.46),(x0,.6,1.38),c,bev=.02);box((2.56,1.0,.10),(x0,.6,1.64),k,bev=.04);box((2.5,.80,.12),(x0,.6,1.72),snow(),bev=.05);[box((2.5,.012,.028),(x0,.6-.466,z),g,bev=.003) for z in(.66,1.10)]
        for i in range(6):pane(x0-1.0+i*.40,.6-.44,1.38,.24,.30,(i+j)%4!=1,g)
        for i in(-.85,.85):
            for q in(-.18,.18):cyl(.15,.06,(x0+i+q,.6-.36,.48),k,(90,0,0));ring(.125,.018,(x0+i+q,.6-.40,.48),steel(.3),(90,0,0))
        box((.10,.6,.5),(x0+1.31,.6,.95),k,bev=.01)
    for x,yy,s in((-1.9,2.4,1.3),(1.2,2.6,1.4),(3.6,2.5,1.6),(5.6,2.7,1.5),(7.8,2.6,1.7),(-1.55,-1.75,.80),(.9,-1.2,.85),(3.1,-1.15,1.0),(4.6,-1.0,1.15)):fir(x,yy,s)
    
    for a,t,z,p,c_ in(((-5,-1,8),(1,8.6,2.8),3,1500,(1,.80,.62)),((3,-1,9),(8,9,2.5),3,2300,(1,.78,.60)),((-1,-7,8),(-1,-2.2,0),5,1500,(.90,.92,1))):
        o=light(a,t,z,p);o.data.color=c_
    cam((-4.1,-4.3,3.0),(1.35,2.4,2.12),39);out('bt')
def bl():
    night((.03,.09,.09),(.34,.46,.36),'sky_l',(.62,.85,.82));random.seed(4);k=paint((.035,.05,.05));w=paint((.82,.76,.60));sl=aged('dark_wood',.4,(.9,1.0,1.0),.1,.3,.6,.6);st=aged('plastered_wall_02',.5,(.9,.95,.95),.35,.5,.7,.8)
    for i in range(42):
        for j in range(34):
            y=-4.2+i*.24;box((.225,.225,.07),(-4+j*.24+(i%2)*.12,y,.01+random.uniform(-.008,.008)),st,bev=.03)
    def house(x,y,W,H,t,seed):
        br=rows(tuple(a*b for a,b in zip((.44,.16,.10),t)),tuple(a*b for a,b in zip((.30,.105,.075),t)),(.55,.48,.40));random.seed(seed);sl=rows((.12,.17,.19),(.075,.11,.13),(.02,.03,.035),.26,.115);box((W,1.2,H),(x,y,H/2),br,bev=.01);roof(W,1.2,.75,(x,y,H),sl);box((W+.12,1.32,.07),(x,y,H),w,bev=.01)
        for q in(-.32,.32):box((.24,.24,.6),(x+q*W,y+.1,H+.55),br,bev=.01);[cyl(.045,.2,(x+q*W+a,y+.1,H+.93),paint((.55,.24,.12))) for a in(-.06,.06)]
        for z in [1.75+i*.75 for i in range(int((H-1.9)/.75)+1)]:[pane(x+q*W,y-.62,z,.26,.44,random.random()<.6) for q in(-.27,.27)]
        box((.42,.08,.95),(x-.24*W,y-.62,.50),paint(random.choice(((.05,.20,.16),(.45,.05,.05)))),bev=.02);pane(x+.22*W,y-.62,.72,.5,.55,1)
    house(-1.75,2.2,1.6,3.0,(1,.86,.78),1);house(0,3.6,1.7,2.4,(.85,.95,.9),2);house(1.8,2.2,1.7,3.5,(1,.9,.75),3);house(-3.3,1.6,1.5,3.4,(.8,.9,.9),4);house(3.4,1.6,1.5,2.9,(1,.86,.78),5)
    y=-.6;cyl(.16,.20,(0,y,.12),k,r2=.12,bev=.02);cyl(.10,.35,(0,y,.36),k,r2=.05,bev=.01);cyl(.042,2.1,(0,y,1.35),k);ring(.055,.018,(0,y,.60),k);ring(.055,.018,(0,y,2.15),k)
    gl=pbr((1,.82,.42),rough=.3,emit=1.5,ecol=(1,.72,.30));cyl(.11,.42,(0,y,2.62),gl,r2=.185,v=6);[limb_([(.115*math.cos(a),y+.115*math.sin(a),2.41),(.190*math.cos(a),y+.190*math.sin(a),2.84)],.012,k,None) for a in [i*math.pi/3 for i in range(6)]];cyl(.24,.17,(0,y,2.92),k,r2=.06,v=6);ball(.045,(0,y,3.04),k);glow(0,y-.32,2.6,150);glow(0,y-.5,.9,14)
    cam((.5,-7.4,1.9),(0,1,2.35),50);out('bl')
def bp():
    import lesson
    reset(800,1000,64,hs=.35);still('planks',1,(.14,.09,.24));lesson.trunk((.0,.62,0),(0,0,-10),1.25);rooms.books(-.42,-.05,.16,0,3,.26);load('Lantern_01',(.36,.10,0),(0,0,10),1.7);flame((.36,.10,.18),1.6,3)
    import stills;stills.mag((-.14,-.16,.01),(0,0,-28),2.0);glow(.36,-.08,.26,5)
    for i in range(-14,15):box((.206,.03,3.2),(i*.21,1.94,1.55),aged('dark_wood',.6,(1.35,1.22,1.05),.22,.3,.7,.7,(.7,.55,.4)) if i==-14 else lib.sc.objects[-1].data.materials[0],bev=.006)
    cam((0,-1.95,1.05),(0,.4,.62),46);out('bp')
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
