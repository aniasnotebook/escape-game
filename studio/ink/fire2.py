"""one fire, drawn as a brush would: a single red shape with split tongues, an orange one inside, a yellow heart; its foot hides behind the front log.
and the photograph of the manor, and the little clock, for the mantelpiece."""
import bpy,bmesh,math,random
from shapely.geometry import Polygon,box as sbox
from shapely.ops import unary_union
from mathutils.geometry import tessellate_polygon
from mathutils import Vector
import lib
from lib import *
import props as P
from lucie import wood
INK_=lambda:pbr((.02,.015,.02),rough=.6)
def flat(poly,Y,mat,par,z0=0):
    g=[poly] if poly.geom_type=='Polygon' else list(poly.geoms)
    for q in g:
        pts=list(q.exterior.coords)[:-1]
        if len(pts)<4:continue
        me=bpy.data.meshes.new('fl');V_=[(x,Y,z+z0) for x,z in pts];me.from_pydata(V_,[],[tuple(range(len(V_)))]);me.update();o=bpy.data.objects.new('fl',me);lib.sc.collection.objects.link(o);o.parent=par;o.data.materials.append(mat)
def tongue(x,w,h,lean,sway):
    L_,R_=[],[]
    for k in range(33):
        t=k/32;cx=x+lean*t**1.5+1.35*sway*math.sin(t*4.6)*(.3+.7*t);hw=w*.5*(1-t)**.85*(1+.55*math.sin(math.pi*min(1,t*1.25)));L_.append((cx-hw,h*t));R_.append((cx+hw,h*t))
    return Polygon(L_+R_[::-1]).buffer(0)
def soft(ps,r):return unary_union(ps).buffer(r,resolution=12).buffer(-1.75*r,resolution=12).buffer(.75*r,resolution=12).simplify(.0008)
def fire(x,y,z,s=1):
    e=empty((x,y,z),(0,0,0),s);T=tongue
    red=[T(-.25,.13,.20,-.07,.025),T(-.15,.17,.37,-.04,.035),T(-.03,.20,.44,.05,-.045),T(.08,.20,.55,-.03,.045),T(.19,.16,.36,.06,-.030),T(.27,.11,.21,.07,.02),sbox(-.30,-.02,.31,.06)]
    ora=[T(-.19,.12,.20,-.04,.025),T(-.09,.14,.29,.02,-.030),T(.05,.16,.40,-.03,.036),T(.17,.12,.24,.04,-.022),sbox(-.24,-.02,.24,.045)]
    yel=[T(-.12,.10,.15,-.02,.018),T(.01,.12,.25,.02,-.024),T(.11,.09,.15,.02,.014),sbox(-.17,-.02,.16,.03)]
    for ps,Y,c in((red,.05,(.50,.020,.004)),(ora,.02,(.93,.24,.012)),(yel,-.01,(1,.60,.07))):flat(soft(ps,.007),Y,pbr(c,rough=1,emit=.10,ecol=c),e)
    b=wood('dark');cut=pbr((.62,.40,.20),rough=.9)
    for X,Yy,Z,l,r,a in((0,-.055,-.005,.60,.042,2),(.03,.10,.03,.52,.040,-5)):P._cyl(r,l,(X,Yy,Z),b,(0,90+a,0),bev=.006,par=e);[P._cyl(r*.86,.004,(X+q*(l/2+.001)*math.cos(D(a)),Yy,Z-q*(l/2)*math.sin(D(a))),cut,(0,90+a,0),bev=.001,par=e) for q in(-1,1)]
def standf(x,y,z):
    """a photograph of the manor, in a brass frame"""
    e=empty((x,y,z),(0,0,-14));b=brass(.25);P._box((.20,.016,.26),(0,0,.13),b,(-10,0,0),bev=.006,par=e);f=empty((0,-.0085,.130),(-10,0,0));f.parent=e;P._box((.155,.012,.215),(0,0,0),pbr((.88,.82,.66),rough=.9),bev=.001,par=f)
    sky=pbr((.80,.68,.46),rough=1);wall=pbr((.60,.44,.26),rough=1);roof=pbr((.24,.15,.09),rough=1);lit=pbr((.93,.86,.66),rough=1);pg=lambda pts,Y,m:flat(Polygon(pts),Y,m,f)
    pg([(-.066,-.085),(.066,-.085),(.066,.085),(-.066,.085)],-.0065,sky);pg([(-.066,-.085),(.066,-.085),(.066,-.045),(-.066,-.040)],-.0072,pbr((.70,.58,.38),rough=1))
    for q in(-.032,.032):pg([(q-.007,.02),(q+.007,.02),(q+.007,.062),(q-.007,.062)],-.0078,roof)
    pg([(-.050,-.045),(.050,-.045),(.050,.020),(-.050,.020)],-.0084,wall);pg([(-.057,.018),(.057,.018),(.040,.050),(-.040,.050)],-.0090,roof)
    for i in(-1,0,1):
        for j in(0,1):
            if i or j:pg([(i*.032-.0065,-.030+j*.028),(i*.032+.0065,-.030+j*.028),(i*.032+.0065,-.013+j*.028),(i*.032-.0065,-.013+j*.028)],-.0096,lit)
    pg([(-.008,-.045),(.008,-.045),(.008,-.016),(-.008,-.016)],-.0096,roof);pg([(-.007,-.047),(.007,-.047),(.022,-.085),(-.022,-.085)],-.0090,lit)
def tclock(x,y,z,h=11,m=5):
    """a small brass clock with twelve marks and two hands"""
    b=brass(.25);lathe=P.lathe;lathe([(0,0),(.075,0),(.078,.012),(.022,.03),(.016,.07),(.016,.10),(0,.10)],b,(x,y,z));Z=z+.165;P._cyl(.078,.045,(x,y,Z),b,(90,0,0),bev=.007);P._cyl(.065,.050,(x,y,Z),pbr((.95,.92,.84),rough=.6),(90,0,0),bev=.002);k=INK_()
    for i in range(12):a=D(i*30);w=.0048 if i%3==0 else .0026;l=.012 if i%3==0 else .008;P._box((w,.003,l),(x+math.sin(a)*.052,y-.0265,Z+math.cos(a)*.052),k,(0,i*30,0),bev=0)
    for a,l,w in((h*30+m/2,.026,.0070),(m*6,.040,.0046)):r=D(a);P._box((w,.003,l),(x+math.sin(r)*l*.42,y-.0285,Z+math.cos(r)*l*.42),k,(0,a,0),bev=0)
    P._cyl(.006,.004,(x,y-.029,Z),b,(90,0,0),bev=.001)
