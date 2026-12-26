"""papers.py's sheets for the train, London and the practice case, on the fixed set's wood"""
import rail
from rail import *
import papers as PA,props as P,sys
P.adopt(PA.__dict__)
getattr(PA,PA.ARGS[0])()
