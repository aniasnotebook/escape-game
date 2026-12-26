"""samples in the exact manner of the chest: fine models, real materials, the approved pen"""
import fresh
from train import *
from fresh import *
from fresh import ARGS
from lesson import S as _S
def w1():
    _S('tabletop',.40);load('vintage_suitcase',(0,.06,0),(0,0,-14),.62,only=['02_']);light((.05,-.75,.30),(0,0,.12),.4,6,(1,.88,.72));cm((.24,-.78,.44),(.0,.03,.125),43);out('w1',low=95)
def w2():
    _S('tabletop',.40);load('vintage_suitcase',(0,.06,0),(0,0,-14),.62,only=['01_']);light((.05,-.75,.30),(0,0,.12),.4,6,(1,.88,.72));cm((.24,-.78,.44),(.0,.03,.125),43);out('w2',low=95)
SETS=dict(
 sA='brass_pan_01 brass_pot_01 brass_pot_02 pot_enamel_01 jug_01 metal_jug vintage_electric_kettle wooden_bowl_01 wicker_basket_01',
 sB='electric_stove ClassicNightstand_01 WoodenChair_01 wooden_stool_01 round_wooden_table_01 metal_tool_chest hand_truck CoffeeCart_01 vintage_day_bed',
 sC='alarm_clock_01 wall_clock vintage_flashlight signal_flashlight modified_thermos clipboard vintage_stapler CashRegister_01 standing_picture_frame_01',
 sD='industrial_pipe_lamp hanging_industrial_lamp caged_hanging_light hanging_picture_frame_03 cardboard_box_01 wooden_crate_02 utility_box_02 ceramic_vase_01 wicker_basket_02')
def sheet(n):
    _S('tabletop',.40)
    for i,a in enumerate(SETS[n].split()):
        e=load(a);k=.19/max(e['dim'][0],e['dim'][2]*1.0,.6*e['dim'][1]);e.scale=(k,)*3;e.rotation_euler=(0,0,D(-20));e.location=((i%3-1)*.25,.42-(i//3)*.26,0)
    light((-.25,-.8,.95),(0,.1,.05),.35,16,(1,.90,.76));cm((0,-.85,.98),(0,.17,.04),48);out(n,low=0)
def put(a,x,y,z,size,rot=0,**k):
    """an object from the fixed set, at its real size in metres (its longest side)"""
    e=load(a,**k);f=size/max(e['dim']);e.scale=(f,)*3;e.location=(x,y,z);e.rotation_euler=(0,0,D(rot));return e
_W={}
TONE=dict(oak=(2.05,1.74,1.0),dark=(1.15,.92,.60),blue=(.34,.95,1.55))
def board(L,w,t,loc,rot=(0,0,0),tone='oak'):
    """THE wood of every card: the recipe of the approved chest's floor, nothing else. L runs along the grain (local y), w across, t thick"""
    if tone not in _W:_W[tone]=aged('dark_wood',.62,TONE[tone],.30 if tone=='oak' else .12,.3,.8,.36,(.8,.58,.27),coat=.18,sat=.82,rot=0)
    return box((w,L,t),loc,_W[tone],rot,bev=.004)
def k1():
    random.seed(4);reset(800,1000,64,hs=.10);X=(0,0,90)
    for i in range(14):board(1.7,.147,.03,(-1.0+i*.152,.62,1.5),(90,0,0),'blue')
    for i in range(4):board(2.4,.149,.045,(0,.08+i*.152,.878),X)
    board(2.4,.085,.03,(0,.0,.835),(0,90,90),'dark');board(2.4,.07,.03,(0,.600,.935),(0,90,90),'dark')
    board(2.0,.20,.032,(0,.50,1.42),X);[board(.15,.17,.03,(x,.52,1.33),(0,90,90),'dark') for x in(-.60,.62)]
    for i in range(5):board(2.4,.149,.04,(0,-.02+i*.152,.43),X)
    board(2.4,.07,.03,(0,-.105,.425),(0,90,90),'dark')
    z=1.436;put('brass_pot_01',-.33,.49,z,.23,10);put('metal_jug',-.04,.49,z,.25,0);put('modified_thermos',.17,.49,z,.27,30);put('brass_pot_02',.39,.49,z,.21,15)
    z=.901;put('vintage_electric_kettle',-.33,.27,z,.31,165);put('wicker_basket_01',.06,.40,z,.38,8);put('wicker_basket_02',.40,.32,z,.27,-60);put('brass_pan_01',.10,.10,z,.36,215)
    z=.451;put('wooden_crate_01',-.34,.18,z,.46,8);put('cardboard_box_01',.10,.20,z,.36,-12);put('wooden_crate_01',.56,.20,z,.42,-14)
    light((-.75,-1.1,2.0),(0,.4,1.1),.18,44,(1,.88,.70));light((.9,-.9,1.4),(0,.4,1.1),.6,7,(.75,.84,1));light((0,-1.2,.75),(0,.2,.6),.3,7,(1,.86,.68));cm((.10,-1.25,1.56),(.02,.42,1.14),44);out('k1',low=60)
if ARGS[0] in SETS:sheet(ARGS[0])
else:globals()[ARGS[0]]()
