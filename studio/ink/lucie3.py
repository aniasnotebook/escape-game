"""The manor, third hand: no gloves, no hanging coat, no candles in pairs, a drawn fire, a finer diamond."""

import lucie,lucie2
from lucie2 import *

from manor import umbrellas
import guests as G,props as P,bpy
def tongue(e,x,y,z,w,h,lean,col,k):
    """one flame: a flat leaf with a bent tip, like a brush stroke"""
    pts=[(-.50,0),(-.62,.16),(-.52,.34),(-.30,.52),(-.20,.70),(lean,1.0),(.10,.76),(.34,.56),(.56,.34),(.60,.16),(.48,0)]
    G.flat([(p*w,q*h) for p,q in pts],.004,pbr(col,rough=1,emit=.22,ecol=col),empty((0,0,0),(0,0,0),par=e) if 0 else e,0,0,(x,y,z)) if 0 else P_poly(e,[(x+p*w,z+q*h) for p,q in pts],y,col)
def P_poly(e,pts,y,col):
    import bmesh
    me=bpy.data.meshes.new('fl');bm=bmesh.new();n=len(pts);S=[]
    for i in range(n):
        p0,p1,p2,p3=[pts[(i+j)%n] for j in(-1,0,1,2)]
        sharp=lambda i:i%n in(0,5,n-1)
        for t in range(6):
            t/=6;S.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d_)*t*t+(-a+3*b-3*c+d_)*t**3) for a,b,c,d_ in zip(p0,p1,p2,p3)))
    f=bm.faces.new([bm.verts.new((x,y,z)) for x,z in S]);r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,.006,0));bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new('fl',me);bpy.context.collection.objects.link(o);o.parent=e;me.materials.append(pbr(col,rough=1,emit=.22,ecol=col))
_h=lucie.hearth
def hearth(x,y,rot=0,on=1):
    e=_h(x,y,rot,0)
    if on:
        for X,w,h,l,Y in((-.15,.15,.30,.22,-.13),(.02,.20,.44,-.20,-.12),(.18,.14,.27,.10,-.13)):
            P_poly(e,[(X+p*w,.27+q*h) for p,q in((-.50,0),(-.62,.16),(-.52,.34),(-.28,.52),(-.14,.72),(l,1),(.14,.74),(.36,.54),(.56,.34),(.60,.16),(.48,0))],Y,(.80,.07,.01))
            P_poly(e,[(X+p*w*.55,.275+q*h*.58) for p,q in((-.50,0),(-.62,.16),(-.52,.34),(-.28,.52),(-.14,.72),(l,1),(.14,.74),(.36,.54),(.56,.34),(.60,.16),(.48,0))],Y-.012,(1,.50,.03))
    return e
lucie.hearth=lucie2.hearth=hearth
def v77():
    room_(4.4,4.6);lathe([(0,0),(.30,0),(.32,-.02),(.24,-.03),(.22,-.05),(.10,-.06),(0,-.06)],pbr((.86,.80,.68),rough=.9),(0,0,3.19));lustre(0,0,2.30,1.0);[ring(.018,.005,(0,0,2.79+i*.030),brass(.25),(90,0,90*(i%2))) for i in range(12)]
    M=[pbr(c,rough=.6,emit=.07,ecol=c) for c in((.80,.92,1),(.10,.38,.80),(.02,.12,.50),(.28,.62,.95))];e=E3(.13,-.47,2.325,0,1.0);o=lathe([(0,0),(.040,0),(.074,-.026),(.074,-.032),(.040,-.078),(0,-.118)],M[0],(0,0,-.014),par=e,n=8)
    [o.data.materials.append(m) for m in M[1:]]
    for i,f in enumerate(o.data.polygons):f.use_smooth=False;f.material_index=(i*3+(i//8)*2+i//16)%4
    ring(.011,.003,(0,0,0),brass(.25),(90,0,0),par=e);tube([(0,0,.010),(0,.010,.045)],.0022,brass(.25),e);hero(o)
    [light((.46*math.cos(a),.46*math.sin(a),2.62),None,.05,9,(1,.80,.55),'POINT') for a in(0,1.6,3.2,4.7)];light((.2,-1.4,1.6),(0,0,2.3),.3,26,(1,.92,.80));light((-1.4,-.8,1.8),(0,0,2.3),.4,14,(.58,.70,1));cam((.24,-1.55,1.98),(.06,0,2.34),52);out('v77',low=120)
def v5():
    room_(3.4,2.4);commode(0,.62,0,2.2,.62,.74,3);lampe(.40,.66,.768,12);jcase(-.09,.50,.772,-10,1.40);warm(42);light((-.1,-.6,1.7),(0,.5,1.0),.4,16,(1,.96,.9));cm((.10,-.72,1.44),(.04,.44,.90),38);out('v5',low=90)
def v40():
    plinth();top(1.9,.9,.45,.74);k=E3(-.02,.52,.86,-20,1.35);k.rotation_euler=(D(-14),0,D(-20));G.kepi(k);G.medal(E3(.30,.18,.745,-12,1.15),((.42,.03,.03),(.85,.80,.66),(.03,.10,.32)));P._cyl(.115,.012,(-.27,.16,.750),enamel((.90,.86,.74)),bev=.004);G.mug(E3(-.27,.16,.757,150,1.05))
    warm(28);light((-.1,-.3,1.7),(-.2,.2,.75),.25,6,(1,.95,.85));cm((.10,-.78,1.46),(.02,.40,.86),40);out('v40',low=90)
import inspect,re
_s=inspect.getsource(lucie2.v89);i=_s.index("g=load('garden_glo");j=_s.index("box((3,.04");exec(_s[:i]+"m_=E3(-.16,-.16,.008,-24,1.45);G.medal(m_,((.42,.03,.03),(.85,.80,.66),(.03,.10,.32)))\n    "+_s[j:].replace('cam((.34,-2.35,1.62),(-.10,1.0,1.34),29)','cam((.42,-2.10,1.72),(-.12,.95,1.12),31)'),globals())
_s=inspect.getsource(lucie.v70);exec(_s.replace("coat(-1.32,1.64,1.68);","umbrellas(-1.30,1.45);").replace("def v70","def v70"),globals())
import lucie as _l
_s=inspect.getsource(lucie2.v65);exec(_s,globals())
_s=inspect.getsource(lucie2.v80);exec(_s,globals())
if __name__=='__main__':globals()[ARGS[0]]()
