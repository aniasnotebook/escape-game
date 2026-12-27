"""London's paper cards, in papers.py's way, on the workbench: green felt, ochre, brass pins"""
import lampes as LA
from lampes import *
import papers as PA
from papers import *
from papers import leather as _pl
import props as P,guests as G
ARGS=PA.ARGS;GF=(.012,.085,.050);OC_=(.50,.30,.06)
def rug_(c):base();vat(c,.236,.40,0,0,0)
def pin_(x,y,z=.030):lathe([(0,0),(.006,0),(.007,.002),(.0045,.006),(.0045,.010),(.0062,.013),(0,.015)],brass(.22),(X(x),Y(y),z),n=48)
def dk13():
    rug_(GF);p=Pr(4,9,96,164,(222,210,180),12);N=(60,56,52);p.rect(8,13.5,92,14.3,N);p.rect(8,15.2,92,15.6,N);p.rect(8,157,92,157.4,N);p.rect(8,158.2,92,159,N);sheet_(p,'k13',z=.024,zig=1,edge=.25)
    e=E3(X(50),Y(4.6),.012,0,.78);[(lathe([(.018,-.004),(.024,-.004),(.024,.004),(.018,.004)],iron(),(-.075,q*.024,.006),(0,0,0),e,n=48),BX((.150,.012,.004),(.022,-q*.004,.006+.002*q),steel(.25),(0,0,-q*7),bev=.0012,par=e)) for q in(-1,1)];screw((.0,0,.010),(0,0,0),e,.006,30);shot('dk13')
def dk14():
    PA.book('k14',(.010,.075,.045),1,1,ribbon=(.55,.30,.04));pencil(28,5.6,86,4.4,(.03,.03,.04),.0045);shot('dk14')
def dk35():
    base();p=Pr(5,8,95,163,(243,234,208),7);p.rect(8,11,92,160,None,(150,60,44),.35);sheet_(p,'k35',ear='br',z=.004);[pin_(x,y,.006) for x in(9,91) for y in(12,)];shot('dk35')
def dk48():
    rug_(OC_);p=Pr(3,9,97,163,(236,222,184),14);p.rect(5.5,11.5,94.5,160.5,None,(70,60,50),.6);p.rect(6.6,12.6,93.4,159.4,None,(70,60,50),.22);sheet_(p,'k48',z=.024);[pin_(x,y,.026) for x in(6,94) for y in(12,160)];shot('dk48')
def dk19():
    """the bench where he left it: the envelope with a name and no stamp, his pencil, two screws. The letter itself is laid over by the game"""
    base();u=X(1)-X(0);e=E3(X(55),Y(121),.004,-5);c=pbr((.86,.76,.54),rough=.95);BX((70*u,37*u,.004),(0,0,.002),c,bev=.001,par=e)
    BX((60*u,30*u,.0015),(-3*u,3*u,-.0015),c,(0,0,3),bev=0,par=e);i=pbr((.05,.09,.26),rough=.9)
    q=text('Miss A. Croft',11.5*u,(-2*u,-1*u,.0042),i,(0,0,1),.0002,font='caveat',par=e);q.data.offset=.0002
    sheetm(lambda a,b:((a-.5)*34*u,-9*u+.25*u*math.sin(a*9)+(b-.5)*.55*u,.0043),30,2,i,par=e,th=0)
    pencil(37,19.5,76,14.5,(.03,.14,.09),.006);[screw((X(x),Y(y),.004),(0,0,0),None,.0085,a) for x,y,a in((9,109,20),(14,119,70))];shot('dk19')
def dk75():
    PA.book('k75',(.20,.045,.030),1,1,ribbon=(.05,.20,.22));shot('dk75')
def dk50():
    base();N=(28,84,104);p=Pr(4,9,96,163,(214,228,226),4);p.rect(6.6,11.6,93.4,160.4,None,N,.6)
    for i in range(1,12):p.ln([(6.6+i*7.23,11.6),(6.6+i*7.23,160.4)],(186,208,208),.14)
    for i in range(1,20):p.ln([(6.6,11.6+i*7.44),(93.4,11.6+i*7.44)],(186,208,208),.14)
    sheet_(p,'k50',z=.006);e=E3(X(50),Y(4.8),.004,0,1);BX((.200,.017,.004),(0,0,.002),P._aged('dark_wood',.3,(2.9,2.1,1.0),.03,.1,.3,.4,(.9,.7,.4)),bev=.001,par=e);[BX((.0010,.006 if i%5 else .010,.0004),(-.094+i*.0047,.0035,.0042),INK_(),bev=0,par=e) for i in range(41)];shot('dk50')
P.adopt(globals())
if __name__=='__main__':globals()[ARGS[0]]()
