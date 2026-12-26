"""the set, on the chest's own table"""
import fresh
from train import *
from fresh import *
from fresh import ARGS
from lesson import S as _S
import props as P
from props import *
P.adopt(globals())
def st(n,c,a,l=43,p=6,**k):light((.05,-.75,.34),(0,0,.12),.35,p,(1,.88,.72));cm(c,a,l);out(n,**{'low':80,**k})
def a1():_S('tabletop',.4);suitcase((0,.10,0),(.46,.17,.32),HAV,-14,1,1);st('a1',(.20,-.86,.46),(0,.05,.17))
def a2():_S('tabletop',.4);opencase((0,.02,0),(0,0,-8),.52,.36,.10,HAV,(.62,.10,.09));st('a2',(.12,-.90,.66),(0,.10,.16))
def a3():
    _S('tabletop',.4);hatbox(-.16,.20,0,.13,.15,(.05,.34,.36));cap_((.13,.16,0),(0,0,14),1.0);e=empty((-.12,-.10,0),(0,0,-14),.62);tin(e);e=empty((.13,-.14,0),(0,0,12),.62);cashbox(e);st('a3',(.05,-.80,.62),(0,.03,.08))
def a4():
    _S('tabletop',.4);random.seed(2);pile(-.17,.22,0,.26,((.92,.86,.72),(.92,.86,.72),(.52,.09,.08)),d=.20,h=.04);shirt((.14,.12,0),-8,(.92,.86,.72));lampe(.17,.40,0,3);bowler((-.16,-.06,0),(0,0,20),.8);plate_((.12,-.16,0),(0,0,0),.09);cutlery((.23,-.16,0),(0,0,0),'knife');cutlery((.01,-.16,0),(0,0,0),'fork');jar(-.02,.02,0,(.05,.11,.30));fold(.17,.24,.045,(.52,.09,.08),(-.18,-.28,0),12,None,3,(.90,.80,.52),1,1);st('a4',(.05,-.90,.74),(0,.03,.06))
def a5():
    wd,dk=troom(2.2,2.6,2.4,.92,'carpC.png');bed(-.62);door((.62,1.20,0));lum();cam((.42,-1.75,1.45),(-.05,.6,.85),27);out('a5')
def a6():
    wd,dk=troom(2.7,3,2.4,.92,'carpC.png');ttable(0,.3);chaise(-.05,-.42,180);chaise(.05,1.0,0);ceil_lamp(0,.3,2.4);lum();cam((.7,-1.75,1.45),(0,.4,.72),32);out('a6')
globals()[ARGS[0]]()
