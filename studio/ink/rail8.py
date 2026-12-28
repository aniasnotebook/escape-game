"""the train's cover, on a winter evening just after sunset: its own sky"""
from rail3 import *
import inspect,rail as _r
def n1():
    t=inspect.getsource(_r.n1).replace('def n1','def _n1').replace("'night.png'","'dusk_train.png'").replace("reset(","reset(");exec(t,dict(_r.__dict__,**{k:v for k,v in globals().items() if k not in _r.__dict__}),(d:={}));d['_n1']()
if __name__=='__main__':globals()[ARGS[0]]()
