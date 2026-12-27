"""the train's extra paper cards: each sheet lies in its own place"""
import rail3
from rail3 import *
import papers as PA
from papers import *
from papers import leather as _pl
import props as P,guests as G
ARGS=PA.ARGS;E3=lambda x,y,z,r=0,s=1:empty((x,y,z),(0,0,r),s);N=(8,26,46);BL=(.014,.034,.10)
def rug_(c):base();vat(c,.236,.40,0,0,0)
def pin_(x,y,z=.030):lathe([(0,0),(.006,0),(.007,.002),(.0045,.006),(.0045,.010),(.0062,.013),(0,.015)],P.brass(.22),(X(x),Y(y),z),n=48)
def dt16():
    """the staff notice board: blue boards, brass pins, a key on its hook"""
    base('planks');[P._box((.040,.44,.010),(X(-2+i*12.5),Y(86),.004),P.wood('blue'),bev=.002) for i in range(10)]
    p=Pr(5,13.5,95,164);p.rect(7.5,16,92.5,33,(17,40,68));p.rect(7.5,16,92.5,161.5,None,N,.5);p.rect(8.9,34.4,91.1,160,None,N,.22);sheet_(p,'t16',z=.0125);[pin_(x,y,.0135) for x in(9,91) for y in(15.2,162)]
    e=empty((X(74),Y(5.4),.016),(0,0,86),.62);k=P.brass(.28);ring(.018,.0036,(0,.0,0),k,par=e);tube([(0,-.018,0),(0,-.085,0)],.0036,k,e);[P._box((.017,.006,.006),(.009,-.066-q*.013,0),k,bev=.001,par=e) for q in(0,1)];lathe([(0,0),(.0055,0),(.0062,.002),(.004,.010),(.0065,.016),(0,.018)],k,(X(66),Y(5.4),.010),n=32);shot('dt16')
def dt17b():
    """the driver's note, on the floor plate of the engine: rivets, a lump of coal, a rag"""
    base();g=pbr((.10,.115,.14),.35,.45);P._box((.60,.80,.006),(0,0,.003),g,bev=0)
    [lathe([(0,0),(.0085,0),(.0080,.003),(.004,.0052),(0,.0058)],P.steel(.35),(X(x),Y(y),.006),n=32) for x in(1.6,98.4) for y in range(6,168,20)];P._box((.60,.004,.0008),(0,Y(11.4),.0064),INK_(),bev=0)
    p=Pr(6,14,94,163,(232,214,170),8);sheet_(p,'t17b',z=.0085,edge=.34,ear='br');random.seed(5);c=pbr((.045,.045,.060),rough=.35)
    for x,y,s in((14,6.6,.013),(23,8.0,.008),(30,5.4,.0055)):
        def f(bm):
            q=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=s)
            for v in bm.verts:v.co*=random.uniform(.75,1.15)
        mk(f,c,(X(x),Y(y),.006+s*.7),(20,30,40),None,False)
    e=E3(X(70),Y(5.6),.008,3,.40);G.spanner(e);shot('dt17b')
def dt55():
    """a page torn out of the controllers' duty book, on the blue blanket"""
    base();vat(BL,.236,.40,0,0,0);p=Pr(4.5,11,95.5,163,(238,226,196),6);p.ln([(17,13),(17,161)],(176,74,62),.35)
    for y in(40,88,136):p.dot(10.5,y,1.25,(34,40,66))
    sheet_(p,'t55',z=.022,edge=.30,ear='br')
    t=empty((X(74),Y(5.6),.020),(0,0,-5));P._box((.080,.034,.0012),(0,0,.001),pbr((.90,.60,.22),rough=.95),bev=0,par=t);P._box((.062,.0014,.0004),(0,.009,.0018),INK_(),bev=0,par=t);P._box((.050,.0014,.0004),(-.006,.0,.0018),INK_(),bev=0,par=t);P._box((.062,.0014,.0004),(0,-.009,.0018),INK_(),bev=0,par=t);ring(.0042,.0008,(.034,0,.0018),P.brass(.3),par=t);shot('dt55')
def dt26():
    """the Inspector's report: a printed form in a dark leather folder, his fountain pen above"""
    base('tabletop');B(-1,2,101,168,.006,_pl((.10,.030,.014)),bev=.002);B(2.4,9.4,97.6,166.4,.004,P.cloth((.20,.05,.05)),.004,bev=.001)
    p=Pr(5,13,95,163.5);p.rect(7.5,15.5,92.5,32,None,N,.6);p.rect(8.7,16.7,91.3,30.8,None,N,.25);p.ln([(7.5,150),(92.5,150)],N,.4);p.ln([(56,158),(90,158)],N,.25);sheet_(p,'t26',z=.0105)
    b=P.brass(.25)
    for x in(1.6,98.4):
        for y in(5,166):B(x-3.4,y-3.4,x+3.4,y+3.4,.0085,b,bev=.001)
    G.pen(E3(X(52),Y(5.4),.009,2,.62));shot('dt26')
P.adopt(globals())
if __name__=='__main__':globals()[ARGS[0]]()
