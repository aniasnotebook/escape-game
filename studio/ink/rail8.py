"""the train's cover, on a winter evening just after sunset: its own sky"""
from rail3 import *
import inspect,rail as _r
def n1():
    t=inspect.getsource(_r.n1).replace('def n1','def _n1').replace("'night.png'","'dusk_train.png'").replace("reset(","reset(");exec(t,dict(_r.__dict__,**{k:v for k,v in globals().items() if k not in _r.__dict__}),(d:={}));d['_n1']()
def n74():
    t=inspect.getsource(_r.n74).replace('def n74','def _n74')
    a="HAV,-10,1,1)";assert a in t;t=t.replace(a,"HAV,-10,1,0);_cord((-.04,.40,.728),-10)")
    g=dict(_r.__dict__,_cord=_cord);exec(t,g);g['_n74']()
def _cord(p,rot):
    """the very cord of the old newspapers: same thickness, two strands, the same fat double knot, cut ends hanging"""
    e=empty(p,(0,0,rot));X=-.02;r=.0115
    for q in(-1,1):   # right round the case, like a parcel
        x=X+q*.014;rope_([(x,.128,.30),(x,.128,.452),(x,.105,.474),(x,0,.476),(x,-.105,.474),(x,-.134,.450),(x,-.142,.30),(x,-.140,.10),(x,-.134,.014)],r,e,2)
    for q in(-1,1):   # the double knot: three turns across the two strands
        for j in range(3):rope_([(X+q*.010+.022*math.cos(a+j),-.156+.018*math.sin(a+j),.375+(j-1)*.021+q*.007*math.cos(a)) for a in[k_*math.pi/6 for k_ in range(13)]],r,e,2)
if __name__=='__main__':globals()[ARGS[0]]()
