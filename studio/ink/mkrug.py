"""the rug of the approved living room, in petrol blue for the attic"""
import sys,builtins;builtins.sys=sys;sys.argv=['x','noop']
s=open('study.py').read();i=s.rindex("globals()[sys.argv[1]]()");i=s.rindex('\n',0,i);g={'__name__':'study'};exec(compile(s[:i],'study.py','exec'),g);g['rug']('rugA0.png',1560,1200)
import cv2,numpy as np
# same weave, other dyes: every red becomes the same shade of petrol blue, the pale threads become straw
I=cv2.imread('rugA0.png').astype('f4')/255;L=I@np.array([.114,.587,.299],'f4');K=np.array([[0,.05,.07,.10],[.18,.10,.17,.25],[.40,.18,.33,.44],[.62,.52,.66,.62],[1,.9,.95,.9]],'f4')
O=np.stack([np.interp(L,K[:,0],K[:,c]) for c in(3,2,1)],-1);cv2.imwrite('rugA.png',(O*.62*255).clip(0,255).astype('u1'))
