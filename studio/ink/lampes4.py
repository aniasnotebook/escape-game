"""Backgrounds for two machines of the London game: the bench where the shadow falls, and the vice that holds the piece."""
from lampes3 import *
def bgshade():
    """bare plaster above a bench, seen square on; wide shot, cropped to the machine's frame"""
    reset(1000,1080,64,hs=.10);plane(3.2,2.8,(0,.62,1.3),pbr((.80,.70,.48),rough=.95),(90,0,0))
    wd,dk=wood('oak'),wood('dark');BX((3,1.8,.05),(0,-.28,.715),wd,bev=.008);BX((3,.035,.07),(0,.60,.775),dk,bev=.006)
    [BX((3,.0025,.004),(0,-.37+i*.24,.741),INK_(),bev=0) for i in range(0,4)]
    tools(-.46,.50,.74,10);screwdr(.46,.49,.74,-14,1.0)
    light((0,.10,1.05),(0,.62,1.10),.12,9,(1,.84,.54));light((-.6,-1.0,1.9),(0,.4,.9),.5,22,(1,.88,.68));light((.8,-.9,1.7),(0,.4,.9),.5,12,(1,.88,.68))
    cam((0,-1.15,1.62),(0,.46,.98),36);out('bgshade')
def bgwind():
    """the iron vice's jaws on a bench, brick behind: the brass piece lies across them"""
    reset(1000,590,64,hs=.10);brickw(3.2,2.8,.62,1.3);wd,dk=wood('oak'),wood('dark');BX((3,1.8,.05),(0,-.27,.715),wd,bev=.008)
    [BX((3,.0025,.004),(0,-.32+i*.20,.741),INK_(),bev=0) for i in range(5)]
    for q in(-1,1):
        BX((.10,.17,.13),(q*.47,.10,.805),dk,bev=.010);BX((.13,.19,.030),(q*.47,.10,.755),iron(),bev=.005);[screw((q*.47+i*.045,.022,.771),(0,0,20),None,.010,30) for i in(-1,1)]
    L3(26,(0,.2,.85));cam((0,-.98,1.36),(0,.16,.86),40);out('bgwind')
if __name__=='__main__':globals()[ARGS[0]]()
