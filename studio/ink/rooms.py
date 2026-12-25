from lib import *
import sys
wal=lambda:tex('walnut_veneer',.7,tint=(.75,.55,.45))
def books(x0,x1,y,z,seed=1,h=.24,par=None,cols=((.22,.03,.03),(.03,.10,.07),(.04,.06,.18),(.20,.12,.05),(.09,.05,.04))):
    random.seed(seed);x=x0;M=[tex('brown_leather',.3,tint=tuple(min(1,v*4) for v in c)) for c in cols];g=brass(.35)
    while x<x1-.02:
        t=random.uniform(.022,.05);H=h*random.uniform(.78,1);box((t,.17,H),(x+t/2,y,z+H/2),random.choice(M),bev=.005,par=par)
        for q in(.16,.8):box((t+.001,.172,.005),(x+t/2,y-.0008,z+H*q),g,bev=0,par=par)
        x+=t+.002
def C(n,d):return eval(os.environ.get('CAM','None')) or d
def A(n,d):return eval(os.environ.get('AIM','None')) or d
def salon():
    reset(800,1000,64,hs=.05)
    room(4.2,4.2,3.2,tex('herringbone_parquet',1.6),tex('wpM',.7,rough=.75),wal(),wh=1.05)
    plane(3.1,2.4,(0,.25,.006),pic(f'{R}/rugM.png',.95))
    clock((-1.42,1.78,0),1.08);tag('clock',(-1.42,1.5,1.87))
    load('GothicCommode_01',(1.32,1.72,0),s=.95);tag('15',(1.32,1.42,.62))
    load('Lantern_01',(1.06,1.66,1.151),(0,0,15),1.0);load('brass_vase_03',(1.58,1.66,1.151),s=.8)
    window(0,2.08,1.95,.95,1.6,frame=wal(),strength=1)
    for s in(-1,1):
        for i in range(6):cyl(.05,2.0,(s*(.55+i*.075),1.96-(i%2)*.04,1.95),tex('velour_velvet',.5,tint=(.42,.04,.07),rough=.9,sheen=.4))
    box((2.1,.05,.05),(0,1.95,2.96),brass(),bev=.02)
    load('side_table_tall_01',(0,.75,0),s=1.12);z=.853
    box((.21,.21,.035),(0,.75,z+.018),tex('velour_velvet',.2,tint=(.012,.022,.15),rough=.9,sheen=.6),bev=.017);gem(.05,(0,.75,z+.082),(12,8,0),dia())
    vitrine(0,.75,z,.30,.30);light((.1,.5,1.75),(0,.75,.9),.08,7,(1,.95,.85));tag('20',(.0,.58,.66))
    load('ArmChair_01',(-.86,.25,0),(0,0,38),.9,mat=pbr((.33,.52,.55),rough=.85));tag('7',(-1.0,.25,.60))
    load('side_table_tall_01',(.86,.1,0),(0,0,20),.86);paper(.17,.11,(.86,.07,.66),(0,0,24),lines=3,col=(.95,.9,.8));tag('11',(.86,-.02,.58))
    load('Chandelier_02',(0,.6,2.25),s=1.15);light((0,.6,2.5),None,.25,75,(1,.68,.38),'POINT');light((1.3,1.5,1.75),None,.06,14,(1,.55,.25),'POINT');light((-1.7,-.6,2.2),(-1,1.5,.9),.7,34,(1,.7,.42));light((1.2,-1.4,2.2),(.6,1,.7),.9,34,(1,.72,.45));light((0,1.7,2.3),(0,0,.6),.8,16,(.35,.55,1))
    cam(C('mA',(1.05,-3.0,1.42)),A('mA',(.0,1,1.12)),37);out('mA')
@star
def vitrine(x,y,z,w=.27,h=.27):
    """a square museum display case: thin glass, brass edges, a small lock in front"""
    b=brass(.25);g=pbr((1,1,1),0,.0,1,1.02,coat=1);q=w/2
    if not os.environ.get('INK'):box((w,w,h),(x,y,z+h/2),g,bev=0)
    for a in(-1,1):
        for c in(-1,1):box((.009,.009,h),(x+a*q,y+c*q,z+h/2),b,bev=.001)
        for k in(0,h):box((w+.009,.009,.012 if k==0 else .009),(x,y+a*q,z+k),b,bev=.001);box((.009,w+.009,.012 if k==0 else .009),(x+a*q,y,z+k),b,bev=.001)
    box((.036,.014,.042),(x,y-q-.006,z+.030),b,bev=.003);cyl(.005,.004,(x,y-q-.014,z+.034),pbr((.01,.01,.01)),(90,0,0));box((.004,.004,.012),(x,y-q-.014,z+.026),pbr((.01,.01,.01)),bev=0)
def clock(loc,s,lit=1):
    e=load('vintage_grandfather_clock_01',(0,0,0),skip=('Hand',))
    for n in e['parts']:
        o=bpy.data.objects[n]
        for i,m in enumerate(o.data.materials):
            if 'glass' in m.name:
                t=bpy.data.materials.new('tr');t.use_nodes=True;q=t.node_tree;q.nodes.clear();a=q.nodes.new('ShaderNodeBsdfTransparent');b=q.nodes.new('ShaderNodeOutputMaterial');q.links.new(a.outputs[0],b.inputs[0]);o.data.materials[i]=t
    g=empty((0,-.10,1.735),(90,0,0));dial(g,.155,9,10);ring(.158,.008,(0,0,.003),brass(),par=g);g.parent=e
    if lit:l=light((0,-.45,2.0),(0,-.1,1.7),.1,3.5*s,(1,.85,.6));l.parent=e
    e.location=loc;e.scale=(s,)*3;return e
def hands(e,h,m):
    # hand meshes: spin about own origin around the local face normal
    for n in e['parts']:
        o=bpy.data.objects[n];a=None
        if 'HourHand' in n or 'hour' in n.lower():a=(h%12+m/60)*30
        elif 'Minute' in n or 'minute' in n:a=m*6
        if a is not None:
            w=o.matrix_world.copy();p=w.translation.copy();bpy.context.view_layer.update();w=o.matrix_world.copy();p=w.translation.copy()
            c=sum((w@Vector(v) for v in o.bound_box),Vector())/8-p;cur=math.degrees(math.atan2(c.x,c.z))
            o.matrix_world=Matrix.Translation(p)@Matrix.Rotation(D(a-cur),4,'Y')@Matrix.Translation(-p)@w
def shelf(cx,y,w,h,n,seed,skip=()):
    m=wal();box((w,.03,h),(cx,y+.16,h/2),m)
    for s in(-1,1):box((.06,.34,h),(cx+s*w/2,y,h/2),m)
    box((w+.2,.42,.1),(cx,y,h+.04),m,bev=.02);box((w+.1,.38,.12),(cx,y,.06),m,bev=.01)
    for i in range(n):
        z=.12+i*(h-.12)/n;box((w,.32,.03),(cx,y,z),m)
        if i not in skip:books(cx-w/2+.05,cx+w/2-.05-(i*37%5)*.05,y-.04,z+.016,seed+i,min(.3,(h/n)*.78))
def cup(x,y,z,rot=0,s=1.0):
    """a white tea cup on its saucer"""
    e=empty((x,y,z),(0,0,rot),s);w=pbr((.86,.82,.72),rough=.3,coat=.6);b=pbr((.05,.16,.42),rough=.4);cyl(.050,.010,(0,0,.006),w,r2=.076,par=e);cyl(.026,.062,(0,0,.044),w,r2=.050,par=e);cyl(.0505,.006,(0,0,.070),b,par=e);cyl(.045,.002,(0,0,.0745),pbr((.16,.06,.02),rough=.1),par=e);ring(.020,.005,(.056,0,.046),w,(90,0,0),par=e)
def library():
    reset(800,1000,64,hs=.04)
    room(4.2,4.2,3.2,tex('dark_wood',1.4),tex('wpB',.7,rough=.8),wal(),wh=1.05)
    plane(3.0,2.3,(0,0,.006),pic(f'{R}/rugB.png',.95))
    shelf(-1.0,1.85,1.75,2.7,7,3);shelf(1.0,1.85,1.75,2.7,7,30);[tag('s%d'%(7-i),(.0,1.62,.12+i*(2.7-.12)/7+.13)) for i in range(2,7)];[tag('g%d'%i,(x,1.72,.12+3*(2.7-.12)/7+.17)) for i,x in enumerate((-1.02,-.80,-.42,.36,.62,.98))]
    load('small_wooden_table_01',(0,.35,0),s=1.5);z=.80
    B=[tex('brown_leather',.3,tint=c) for c in((.8,.12,.1),(.1,.35,.25),(.14,.2,.55),(.6,.4,.15),(.25,.15,.12))];g=brass(.4)
    for i in range(5):box((.25-.01*i,.18,.032),(-.45,.33,z+.017+i*.034),B[i],(0,0,(i*47%17)-8),bev=.006);box((.23-.01*i,.174,.022),(-.45,.332,z+.017+i*.034),pbr((.75,.66,.48)),(0,0,(i*47%17)-8),bev=.001)
    load('treasure_chest',(.06,.42,z),s=.34);tag('32',(.06,.2,.95))
    for i,(x,y) in enumerate(((.40,.02),(.57,.13),(.42,.21))):cup(x,y,z,-40+i*50)
    for x in(-.23,.33):load('Lantern_01',(x,.54,z),(0,0,20),1.05);flame((x,.54,z+.125),1.4,5)
    load('side_table_01',(-.98,.3,0),s=.8)
    for i in range(4):load('wine_bottles_01',(-.52+i*.17,-.27+(i%2)*.09,.006),(0,0,i*50),1.1,only=['bordeaux'])
    load('GreenChair_01',(1.05,.1,0),(0,0,-48),.9)
    paper(.21,.29,(-.02,.1,z+.002),(0,0,-9),lines=11);tag('38',(-.05,-.05,.72))
    light((0,-.2,2.75),(0,.5,.7),.5,60,(1,.7,.42));light((-1.6,-1.2,2.4),(-.9,1.6,1.4),.8,55,(1,.68,.4));light((1.7,-1.2,2.4),(1,1.6,1.4),.8,48,(1,.68,.4));light((1.9,.6,2),(0,.3,.7),.8,16,(.4,.6,1))
    cam((.75,-2.3,1.72),(0,.9,1.12),36);out('mB')
def bunk(x,side):
    v=tex('velour_velvet',.5,tint=(.07,.12,.30),rough=.9,sheen=.4)
    box((.82,1.95,.2),(x,.35,.4),tex('rosewood_veneer1',.6),bev=.01);box((.78,1.9,.16),(x,.35,.56),tex('rough_linen',.4,tint=(.95,.9,.82)),bev=.06);box((.81,1.25,.17),(x,.0,.565),v,bev=.06);b=box((.62,.36,.14),(x,1.08,.70),tex('rough_linen',.4,tint=(1,.97,.92)),(18,0,3),bev=.065)
def cabin(tint):
    w=tex('rosewood_veneer1',.8,tint=tint)
    room(2.3,2.8,2.4,tex('deco',.62,rough=.95),w,w,ceil=(.55,.5,.42),wh=1.0,trim=tex('lacquered_cherry_wood',.5,tint=(.6,.35,.25)))
    for z in(1.06,2.1):box((2.3,.02,.012),(0,1.36,z),brass(),bev=.003)
    window(.15,1.39,1.55,.8,.85,frame=brass(.35),strength=1)
    for s in(-1,1):
        for i in range(3):cyl(.035,1.0,(.15+s*(.5+i*.05),1.31-(i%2)*.02,1.56),tex('velour_velvet',.4,tint=(.07,.12,.30),rough=.9,sheen=.4))
    box((.62,.36,.035),(.15,1.2,.86),tex('lacquered_cherry_wood',.4),bev=.01);cyl(.02,.84,(.15,1.2,.42),brass())
def shade(x,y,z,p=14):
    cyl(.05,.012,(x,y,z+.006),brass());cyl(.007,.2,(x,y,z+.1),brass());cyl(.085,.12,(x,y,z+.24),pbr((1,.72,.42),rough=.8,emit=3.2,ecol=(1,.5,.2)),r2=.05);light((x,y-.02,z+.15),None,.04,p,(1,.62,.3),'POINT')
def comp7():
    reset(800,1000,64,hs=.04);cabin((.95,.6,.5));bunk(-.7,0);shade(.36,1.24,.878)
    e=empty((.05,1.15,.878),(0,0,8));case(e,True);tag('12',(.02,1.05,.80))
    load('ornate_mirror_01',(.82,1.33,1.55),s=.9,ground=False);load('vintage_suitcase',(.75,.95,0),(0,0,-14),1.0,only=['02_']);[trunk_((x,y,z),(w_,d_,h_),c_,r_) for x,y,z,w_,d_,h_,c_,r_ in((-.10,.30,.0,.62,.36,.20,(.16,.32,.36),24),(-.10,.30,.20,.52,.32,.17,(.62,.30,.14),18),(-.09,.30,.37,.40,.26,.13,(.55,.10,.12),30),(-.72,.55,.66,.42,.30,.14,(.20,.34,.24),-8))];load('fishermans_hat',(-.72,-.05,.655),(0,0,30),.95,mat=tex('velour_velvet',.2,tint=(.25,.05,.08),rough=.9,sheen=.5))
    d=tex('lacquered_cherry_wood',.6,tint=(.8,.5,.4));box((.05,.8,2.0),(1.12,.0,1.0),d,bev=.01);box((.03,.03,.16),(1.08,-.2,1.12),brass(),bev=.004);ball(.03,(1.06,-.2,1.0),brass());tag('21',(1.04,-.13,1.16))
    e=empty((.2,.0,.012),(0,0,30),1.7);screw(e);tag('5',(.24,.06,.01))
    box((.42,.16,.02),(-.05,-.12,.01),tex('rough_linen',.3,tint=(.8,.75,.65)),(0,0,14),bev=.008) if 0 else None
    tag('40',(1.0,-.42,.62))
    light((0,-.9,2.25),(0,.6,.6),.5,34,(1,.72,.45));light((.1,1.2,1.9),(0,-.3,.4),.6,12,(.4,.6,1))
    tag('16',(-.12,1.1,.90));tag('bolt',(1.04,-.13,1.10));cam((.34,-2.12,1.58),(.12,.75,.98),27);out('tA')
def trunk_(p,d,c,rot):
    e=empty(p,(0,0,rot));l=pbr(c,rough=.55);t=pbr((.20,.09,.04),rough=.5);b=brass(.3);w,q,h=d;box((w,q,h-.006),(0,0,h/2),l,bev=.018,par=e)
    for x in(-w*.28,w*.28):box((.035,q+.008,h+.004),(x,0,h/2),t,bev=.003,par=e);box((.045,.012,.03),(x,-q/2-.004,h*.55),b,bev=.002,par=e)
    for x in(-1,1):
        for y in(-1,1):box((.05,.05,h+.002),(x*(w/2-.02),y*(q/2-.02),h/2),b,bev=.012,par=e)
    cyl(.009,.11,(0,-q/2-.022,h*.55),t,(0,90,0),par=e)
def screw(e,m=None):
    m=m or brass(.3);cyl(.009,.004,(0,0,.009),m,(0,90,0),bev=.001,par=e);cyl(.0042,.03,(.017,0,.009),m,(0,90,0),r2=.001,par=e)
    for i in range(8):ring(.0040-.0003*i,.0008,(.006+i*.003,0,.009),m,(0,84,0),par=e)
    box((.0012,.015,.0024),(-.0022,0,.009),pbr((.05,.03,.02)),bev=0,par=e)
def case(e,op=True):
    l=tex('brown_leather',.3,tint=(.45,.12,.12));v=tex('velour_velvet',.15,tint=(.06,.08,.3),rough=.9,sheen=.6);box((.2,.15,.05),(0,0,.025),l,bev=.01,par=e);box((.18,.13,.012),(0,0,.049),v,bev=.005,par=e);ring(.03,.007,(0,0,.054),v,par=e)
    box((.2,.045,.15),(0,.095,.115),l,(-14,0,0),bev=.01,par=e);box((.175,.012,.125),(0,.072,.115),pbr((.75,.7,.6),rough=.4),(-14,0,0),bev=.005,par=e);box((.03,.01,.02),(0,-.077,.04),brass(),bev=.002,par=e)
@star
def plate(e,n,flip=0,screws=(1,1),s=1):
    a=empty((0,0,0),(0,flip,0),s);a.parent=e;cyl(.075,.008,(0,0,0),brass(.28),(90,0,0),bev=.002,par=a);cyl(.062,.003,(0,-.005,0),pbr((.02,.05,.14),rough=.15,coat=1),(90,0,0),par=a);text(n,.085,(0,-.0075,0),pbr((.95,.9,.78),rough=.3),(90,0,0),.0008,par=a)
    for k,z in zip(screws,(.068,-.068)):cyl(.0045,.004,(0,-.006,z),steel() if k else pbr((.01,.01,.01)),(90,0,0),par=a)
def corridor():
    reset(800,1000,64,hs=.03);w=tex('rosewood_veneer1',.8,tint=(.95,.6,.5));t=tex('lacquered_cherry_wood',.5,tint=(.7,.42,.3))
    room(1.7,8.4,2.4,tex('deco',.62,rough=.95),w,w,ceil=(.6,.55,.45),wh=.95,trim=t)
    for i,n in enumerate(['6','8','7','6','5']):
        y=-.9+i*1.0;box((.06,.74,1.98),(.83,y,.99),t,bev=.012)
        for z,h in((1.42,.8),(.5,.62)):box((.02,.54,h),(.795,y,z),tex('rosewood_veneer1',.5,tint=(.8,.5,.4)),bev=.008)
        ball(.028,(.77,y-.27,1.0),brass());e=empty((.70,y-.42,1.74+i*.0),(0,0,0),1.45);box((.12,.012,.02),(.05,.012,0),brass(),bev=.003,par=e);plate(e,'9' if i==0 else n,180 if i==0 else 0,(0,1) if i==0 else (1,1))
        tag('d%d'%i,(.70,y-.42,1.55))
    for i in range(4):
        y=-1.5+i*1.45;window(-.845,y,1.5,.85,.9,90,brass(.35),strength=1);light((-.7,y,1.6),(.6,y-.2,.5),.5,5,(.4,.6,1))
        cyl(.07,.09,(0,y,2.33),pbr((1,.75,.45),emit=5,ecol=(1,.55,.25)));light((0,y,2.2),None,.08,13,(1,.65,.35),'POINT')
    box((.03,8,.03),(-.78,0,.98),brass(),bev=.012)
    box((.5,.17,.62),(-.55,3.9,1.35),wal(),bev=.01)if 0 else None
    c=empty((-.67,.35,1.62));m=wal();box((.16,.42,.5),(0,0,0),m,bev=.012,par=c) if 0 else None
    box((.62,.12,.72),(.05,4.12,1.5),wal(),bev=.012);box((.5,.03,.58),(.05,4.05,1.5),tex('lacquered_cherry_wood',.4),bev=.01);cyl(.03,.03,(.24,4.03,1.5),brass(),(90,0,0));tag('48',(.05,4.0,1.42))
    load('Ottoman_01',(-.5,-.35,0),(0,0,90),.62);paper(.21,.29,(-.52,-.45,.392),(0,0,20),lines=10);tag('17',(-.50,-.45,.42))
    load('side_table_tall_01',(-.58,1.25,0),s=1.0);paper(.21,.29,(-.58,1.2,.763),(0,0,-12),lines=8,col=(.7,.75,.8));tag('36',(-.58,1.12,.72))
    text('',.1,(0,0,0),brass());paper(.3,.4,(-.5,4.17,1.5),(90,0,0),img=f'{R}/notes.png');tag('44',(-.5,4.1,1.5));cam((-.38,-3.5,1.56),(.14,1.2,1.24),36);out('tB')
def comp9():
    reset(800,1000,64,hs=.04);cabin((.62,.62,.5));bunk(.72,1);shade(-.06,1.24,.878)
    load('vintage_binocular',(.26,1.12,.878),(0,0,20),1.0);tag('52',(.32,1.03,.80))
    load('vintage_suitcase',(-.72,.55,0),(0,0,16),1.15,only=['02_']);tag('57',(-.72,.4,.32))
    load('book_encyclopedia_set_01',(-.86,1.2,1.28),s=.7);box((.5,.22,.025),(-.86,1.25,1.265),wal(),bev=.005)
    load('round_spectacles',(.6,.1,.668),(0,0,40),1.1);load('seadogs_compass',(.75,-.25,.655),(0,0,20),1.0)
    d=wal();load('fishermans_hat',(-.80,1.2,1.51),(0,0,30),.8,mat=tex('velour_velvet',.2,tint=(.12,.1,.09),rough=.9,sheen=.4))
    light((0,-.9,2.25),(0,.6,.6),.5,34,(1,.76,.5));light((.1,1.2,1.9),(0,-.3,.4),.6,12,(.4,.6,1))
    cam((-.36,-2.08,1.56),(.0,.75,.98),31);out('tC')
def office():
    reset(800,1000,64,hs=.05);wd=tex('planks',1.5,rough=.6)
    room(4,4,3.1,wd,tex('wpL',.6,rough=.85),tex('walnut_veneer',.7,tint=(.6,.42,.33)),wh=1.0)
    plane(3.0,2.2,(0,.0,.006),pic(f'{R}/rugL.png',.95))
    window(-.1,1.98,1.95,1.0,1.55,frame=wal(),img='fog',strength=1.3)
    shelf(1.35,1.72,1.05,2.5,6,60);load('vintage_wooden_drawer_01',(-1.25,1.45,0),s=.72);tag('16',(-1.25,1.05,.48))
    load('Lantern_01',(-1.55,1.42,.785),s=1.1);flame((-1.55,1.42,.92),1.4,6);load('book_encyclopedia_set_01',(-1.05,1.45,.785),s=.85)
    load('small_wooden_table_01',(.1,.55,0),s=1.5);z=.80;shade(.62,.68,z,13)
    paper(.21,.29,(-.02,.4,z+.002),(0,0,8),lines=10);tag('45',(-.02,.3,.74));load('vintage_pocket_watch',(-.38,.36,z+.008),(90,0,20),1.5,ground=False);tag('26',(-.43,.28,.72))
    load('decorative' if 0 else 'cigarette_case',(.32,.38,z),(0,0,20),.7,only=['cover_b'])if 0 else None;load('seadogs_compass',(.33,.42,z),(0,0,20),1.1)
    load('ArmChair_01',(.98,.2,0),(0,0,-42),.92,mat=tex('brown_leather',.5,tint=(.8,.5,.4)))
    bin_=pbr((.10,.08,.07),.8,.45);cyl(.17,.34,(-.85,.1,.17),bin_,r2=.21);cyl(.19,.02,(-.85,.1,.325),tex('snow_02',.12,tint=(.05,.05,.05)));random.seed(2)
    for i in range(16):box((.07,.05,.002),(-.85+random.uniform(-.1,.1),.1+random.uniform(-.1,.1),.34+random.uniform(0,.03)),tex('rough_linen',.1,tint=random.choice([(.05,.04,.04),(.3,.2,.12),(.12,.09,.07)])),(random.uniform(-40,40),random.uniform(-40,40),random.uniform(0,180)),bev=0)
    tag('13',(-.85,-.1,.2));tag('17',(.35,-.3,.03));paper(.21,.29,(.35,-.3,.009),(0,0,-24),lines=7)
    tag('4',(1.0,.1,.60))
    load('fancy_picture_frame_02',(-1.25,1.94,1.85),s=.95,ground=False);cover_canvas((-1.25,1.90,1.85),.42,.52)
    light((-.4,-.3,2.8),(0,.6,.6),.6,55,(1,.74,.48));light((-1.7,-1.1,2.1),(-1,1.4,.8),.8,30,(1,.7,.42));light((1.5,-1.2,2.3),(1.2,1.4,1.2),.8,32,(1,.7,.42));light((0,1.7,2.3),(0,0,.5),.8,20,(.45,.62,.9))
    cam(C('lA',(-.95,-2.65,1.5)),A('lA',(.0,.9,1.06)),36);out('lA')
def cover_canvas(loc,w,h):
    plane(w,h,loc,pic(f'{R}/blue.png'),(90,0,0))
GC=[(.80,.22,.08),(.88,.62,.12),(.70,.74,.80),(.03,.03,.03)]
def lab():
    reset(800,1000,64,hs=.04)
    room(4,4,3.1,tex('tilesL',1.3),tex('brick2',1.1));m=wal()
    for z in(.0,):box((4,.06,.14),(0,1.97,.07),m)
    paper(.62,.86,(1.12,1.975,1.86),(90,0,0));ink_=pbr((.05,.03,.05),rough=.9);box((.52,.004,.012),(1.12,1.968,2.12),ink_,bev=0);tag('12',(1.12,1.95,1.86))
    for i in range(3):box((.50,.004,.075),(1.12,1.968,2.03-i*.2),pbr((.45,.05,.04),rough=.9),bev=0);[box((.50-.12*(k%2),.004,.014),(1.12-.03*(k%2),1.968,1.965-i*.2-k*.03),ink_,bev=0) for k in range(3)]
    box((.95,.22,.03),(1.12,1.86,1.30),m,bev=.004);random.seed(5)
    for i in range(5):
        x=.76+i*.18;h=(.17,.13,.20)[i%3];co=pbr([(.10,.30,.18),(.50,.24,.06),(.14,.24,.42)][i%3],rough=.2,coat=1);cyl(.058,h,(x,1.86,1.315+h/2),co,bev=.012);cyl(.052,.04,(x,1.86,1.315+h+.018),co,r2=.020);cyl(.020,.05,(x,1.86,1.315+h+.055),co);cyl(.024,.028,(x,1.86,1.315+h+.09),pbr((.50,.34,.18),rough=.7));box((.07,.004,.07),(x,1.800,1.315+h*.45),pbr((.92,.86,.70),rough=.8),bev=0)
    load('WoodenTable_01',(0,.95,0),s=1.55);z=.851
    load('chemistry_set',(-.35,1.05,z),s=1.25);load('vintage_microscope',(.62,.95,z),(0,0,35),1.0);load('Lantern_01',(1.02,.82,z),(0,0,10),1.05);tag('47',(1.02,.7,z-.03))
    c=GC
    for i,(v,k) in enumerate(zip((3,7,5,2),c)):gauge((-1.12+i*.42,1.92,1.98),v,k,.9)
    cyl(.025,1.7,(-.49,1.95,1.72),pbr((.72,.32,.16),1,.35),(0,90,0));tag('38',(-.49,1.85,1.66))
    for x in(-1.33,.35):cyl(.025,1.7,(x,1.95,.87),pbr((.72,.32,.16),1,.35))
    load('wooden_crate_01',(-.82,.05,0),(0,0,18),1.0);load('metal_toolbox',(-.80,.07,.355),(0,0,6),.9);load('barrel_stove' if 0 else 'Ottoman_01',(.9,.0,0),(0,0,20),.7)
    tag('6',(-.76,-.17,.17))
    paper(.3,.42,(.18,.6,z+.002),(0,0,8),img=f'{R}/blue.png') if 0 else paper(.21,.29,(.2,.66,z+.002),(0,0,-10),lines=9);tag('62',(.2,.55,z-.05))
    light((-.3,-.2,2.8),(0,1,.8),.6,60,(1,.74,.46));light((-1.7,-.8,2.3),(-.9,1.7,1.6),.7,32,(1,.7,.4));light((1.5,1.5,2.2),(0,.6,.6),.8,24,(.45,.65,.95));light((.9,.2,2.2),(.6,1,.9),.4,14,(1,.7,.4))
    cam((.8,-2.5,1.6),(-.02,.9,1.16),36);out('lB')
@star
def gauge(loc,v,col,s=1,par=None):
    e=empty(loc,(0,0,0),s);e.parent=par;k=pbr(col,1,.3) if col[0]>.1 else pbr(col,.3,.25,coat=1);cyl(.17,.07,(0,0,0),k,(90,0,0),bev=.01,par=e);ring(.158,.024,(0,-.036,0),k,(90,0,0),par=e);cyl(.146,.002,(0,-.036,0),pbr((.92,.87,.75),rough=.5),(90,0,0),par=e);b=pbr((.03,.02,.02),rough=.6)
    for i in range(10):
        a=D(-135+i*30);x,z_=math.sin(a),math.cos(a);text(str(i),.044,(x*.098,-.038,z_*.098),b,(90,0,0),.0003,par=e);box((.006,.002,.02),(x*.133,-.038,z_*.133),b,(0,math.degrees(a),0),bev=0,par=e)
    a=-135+v*30;n=empty((0,-.042,0),(0,a,0));n.parent=e;box((.009,.002,.10),(0,0,.04),pbr((.6,.03,.03),rough=.4),bev=0,par=n);cyl(.014,.006,(0,-.043,0),brass(),(90,0,0),par=e)
if __name__=='__main__':
    for n in sys.argv[1:]:
        try:globals()[n]()
        except Exception as x:
            import traceback;traceback.print_exc();print('BAD',n)
