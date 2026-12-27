"""the last card of each case: everybody is there, told by what they have put down on the table"""
from guests import *
import guests,rooms,stills
def seat(n,x,y,r=0,s=.80):
    old=set(bpy.data.objects);getattr(guests,'L_'+n)();e=empty((x,y,0),(0,0,r),s)
    for o in bpy.data.objects:
        if o not in old and o is not e and o.parent is None and o.type!='LIGHT':o.parent=e
    return e
def table(surf,back,night='night'):
    reset(800,1000,64,hs=.35);still(surf,1,back);window(0,1.98,1.05,1.5,1.3,frame=rooms.wal(),img=night,strength=1.1)
    light((-1.3,-1.0,2.6),(0,.3,0),.6,85,(1,.92,.8));light((1.5,-.4,2.0),(0,.3,0),.8,38,(.85,.92,1))
def view():cam((0,-2.05,2.45),(0,.30,.0),46);sc_=lib.sc
def mE():
    table('tabletop',(.05,.17,.21));seat('baroness',-.47,1.02,0);seat('doctor',.47,1.0,0);seat('notary',-.50,-.30,0);seat('major',.50,-.30,0);seat('painter',0,-.98,0,.76)
    z=0;box((.26,.26,.05),(0,.36,.028),tex('velour_velvet',.2,tint=(.012,.022,.15),rough=.9),bev=.024,rot=(0,0,8));gem(.075,(0,.355,.105),(20,8,10),dia());view();out('mE')
def tE():
    table('rosewood_veneer1',(.05,.10,.24));seat('count',-.50,1.12);seat('abbott',.50,1.12);seat('volkonsky',-.50,.22);seat('keller',.50,.22);seat('professor',-.50,-.72);seat('bastien',.50,-.72)
    tag('hk',(.50+.8*.18,.22+.8*.10,.10));tag('hp',(-.50-.8*.07,-.72+.8*.09,.16));view();out('tE')
def lE():
    table('tabletop',(.07,.18,.13),'fog');seat('croft',-.48,1.06);seat('baron',.48,1.06);seat('vane',-.50,-.06);seat('abel',.50,-.06);seat('pike',0,-.88,0,.84)
    plane(.40,.50,(0,.48,.004),pic(f'{R}/blue.png'),(0,0,6));view();out('lE')
def t36():
    """the conductor's corner of the corridor: his folding seat, his cap, his lantern and his logbook"""
    a=rooms.out;c=rooms.cam;rooms.out=lambda *k:None;rooms.cam=lambda *k,**q:None;rooms.corridor();rooms.out=a;rooms.cam=c;lib.TAGS.clear()
    for o in list(bpy.data.objects):
        if o.name.startswith('Ottoman'):o.hide_render=True
    w=tex('lacquered_cherry_wood',.5);x,y=-.30,-1.55;box((.46,.42,.045),(x,y,.50),w,bev=.010);[box((.040,.040,.50),(x+q*.18,y+p*.16,.25),w,bev=.005) for q in(-1,1) for p in(-1,1)];[box((.36,.022,.030),(x,y+p*.16,.17),w,bev=.004) for p in(-1,1)];[box((.022,.32,.030),(x+q*.18,y,.23),w,bev=.004) for q in(-1,1)]
    g=empty((x-.03,y+.04,.523),(0,0,-24),.92);cap(g);o=load('Lantern_01',(x-.02,y-.62,0),(0,0,10),1.7);b=empty((x+.55,y-.42,.0),(0,0,-22),1.5);notebook(b);k=empty((x+.44,y-.66,.0),(0,0,12),1.3);pencil(k)
    light((.3,-2.6,2.0),(-.2,-1.5,.4),.5,30,(1,.9,.75));cam((.26,-3.35,1.60),(-.02,-.6,.78),33);out('t36')
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
