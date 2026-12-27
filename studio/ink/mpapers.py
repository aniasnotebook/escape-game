"""the manor's paper cards, in papers.py's way, with the fixed set's objects laid beside them"""
import lucie
from lucie import *
import papers as PA
from papers import *
from papers import leather as _pl
import props as P,guests as G
ARGS=PA.ARGS;TEAL_=(.020,.115,.130);CRIM=(.26,.030,.045)
def soft(pts,n=9):
    """the same points, joined by a soft curve instead of straight pieces"""
    from mathutils import Vector as V;q=[V(a) for a in pts];q=[2*q[0]-q[1]]+q+[2*q[-1]-q[-2]];o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3];o+=[tuple(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)) for u in[k/n for k in range(n)]]
    return o+[tuple(q[-2])]
def rug_(c):base();vat(c,.236,.40,0,0,0)
def dv14():
    PA.book('v14',(.020,.090,.105),1,1,ribbon=(.42,.05,.06));pencil(24,6.0,88,4.6,(.45,.05,.05),.0045);shot('dv14')
def dv16():
    rug_(CRIM);p=Pr(3.5,14,96.5,164.5);N=(28,84,92);p.rect(6,16.5,94,162,None,N,.55);p.rect(7.4,17.9,92.6,160.6,None,N,.22);sheet_(p,'v16',z=.022);fork_=G.E_(X(24),Y(7.2),-90,.62,.020);P.cutlery((X(32),Y(6),.020),(0,0,-90),'fork',None,.72);P.cutlery((X(70),Y(7.4),.020),(0,0,92),'knife',None,.72);shot('dv16')
def dv17():
    base();p=Pr(5,13,95,164,(238,224,190),4)
    p.ln([(8,30.4),(92,30.4)],(150,52,46),.35)
    sheet_(p,'v17',ear='tr',edge=.18);e=empty((X(22),Y(6.4),.012),(0,90,8),.62);[lathe(q,m,par=e,n=28) for q,m in(([(0,-.030),(.018,-.030),(.018,-.024),(.010,-.021),(.010,.021),(.018,.024),(.018,.030),(0,.030)],wood('oak')),([(.0102,-.020),(.0165,-.017),(.0165,.017),(.0102,.020)],cloth((.50,.06,.08))))]
    tube(soft([(X(30),Y(6),.004),(X(42),Y(4),.0035),(X(56),Y(8),.0035),(X(66),Y(5),.0035)]),.0006,cloth((.50,.06,.08)));lathe([(.0105,0),(.0120,.002),(.0095,.018),(.0078,.024),(0,.026)],P.steel(.3),(X(80),Y(6),.001),n=28);shot('dv17')
def dv19():
    rug_(TEAL_);p=Pr(4,14.5,96,164);p.ln([(7,31.5),(93,31.5)],(150,52,46),.45);sheet_(p,'v19',z=.022,ear='br');flatcard(X(26),Y(7.2),.020,5,.075,.030);pencil(46,8.2,92,5.2,(.02,.16,.18),.026);shot('dv19')
def dv13():
    base();p=Pr(4,12.5,96,164,(236,214,166),9);sheet_(p,'v13',edge=.2,ear='tr');G.pen(E3(X(60),Y(5.6),.004,3,.60));shot('dv13')
def dv29():
    """the last letter: blue-grey paper on the hall rug, the opened envelope and the ribbon of the bundle"""
    rug_(CRIM);p=Pr(4,14.5,96,164.5,(216,224,220),9);sheet_(p,'v29',z=.022,edge=.2,ear='br')
    box((.40*100*K,.105*100*K,.0016),(X(27),Y(7.2),.020),pbr((.86,.82,.70),rough=.95),(0,0,4),bev=0);tube([(X(7.6),Y(2.2),.0216),(X(27),Y(8.4),.0216),(X(46.6),Y(3.4),.0216)],.0005,pbr((.10,.08,.08)))
    tube(soft([(X(56),Y(9),.022),(X(64),Y(4.5),.024),(X(73),Y(8.5),.022),(X(82),Y(4.6),.024),(X(94),Y(8),.022)]),.0022,cloth((.62,.07,.08)));shot('dv29')
def dv8():
    rug_(CRIM);N=(18,50,104);p=Pr(4,15,96,164.5,(188,210,218),6);p.rect(6.4,17.4,93.6,20.6,N);p.rect(6.4,17.4,93.6,162,None,N,.5);sheet_(p,'v8',z=.026)
    for i,(dx,dy,r) in enumerate(((-1.0,-1.0,1.2),(1.0,-.6,-1.4))):box((.92*100*K,1.49*100*K,.0016),(X(50+dx),Y(89+dy),.0205+i*.0020),pbr((.30,.46,.56),rough=.95),(0,0,r),bev=0)
    P.rope_(soft([(X(8),Y(6),.022),(X(26),Y(8),.022),(X(48),Y(5),.022),(X(70),Y(8),.022),(X(91),Y(6),.022)]),.0030,col=(.62,.10,.09));shot('dv8')
def dv96():
    PA.book('v96',(.20,.022,.034),1,0,ribbon=(.03,.16,.18));G.pen(E3(X(60),Y(4.0),.004,2,.60));shot('dv96')
def v93():
    """the painter's page, seen from above; comp93.py lays the drawing on it"""
    base();p=Pr(5,8,95,166,(240,228,200),4);sheet_(p,'v93p',edge=.2)
    for i in range(3):box((.90*100*K,1.58*100*K,.0014),(X(50+.8*(i+1)),Y(87+.7*(i+1)),.0010-.0002*i),pbr((.86,.80,.66),rough=.95),(0,0,0),bev=0)
    pencil(66,4.4,97,2.6,(.06,.20,.22),.006);P._box((.034,.017,.010),(X(16),Y(4.0),.006),pbr((.70,.42,.36),rough=.9),(0,0,9),bev=.003);shot('v93')
P.adopt(globals())
if __name__=='__main__':globals()[ARGS[0]]()
