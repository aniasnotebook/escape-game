"""table tops (z?) and the sheet of paper"""
# card backs: brush strokes in few colours, with a cut-out skyline
import numpy as np,cv2,sys
from ink import strokes,hx,blur
H,W=1340,800
def lay(bg,cols,ang,seed,dens):
    O=np.ones((H,W,3),'f4')*bg
    for i,(c,t) in enumerate(zip(cols,dens)):
        n=strokes(H,W,ang+(i%3-1)*.05,seed+i,70,7)+.55*strokes(H,W,ang,seed+40+i,30,1.0);m=np.clip((n-t)*6,0,1)[...,None];O=O*(1-m)+c*m
    return O

from ink import hx,strokes,blur
for n,c in(('zm','1d4650 21505a 1a3f49'),('zt','1d3155 22385f 192b4d'),('zl','244745 294f4c 1f3f3d'),('zp','35295f 3c2f6a 2f2456')):
    c=hx(c);O=lay(c[0],[c[1],c[2]],.0,7,[.6,.9]);O=O[:800];O=np.vstack([O[:400],O[:400][::-1]]);O=np.hstack([O[:,:400],O[:,:400][:,::-1]]);cv2.imwrite(f'i/{n}.jpg',(O[...,::-1]*255).astype('u1'),[1,88])
r=np.random.default_rng(1);P=np.ones((1340,800,3),'f4')*hx('f6ecd6')[0];g=blur(r.standard_normal((1340,800)).astype('f4'),1.2);s=strokes(1340,800,.1,3,30,4);P*=(1+g*.03-np.clip(s-1.5,0,1)*.035)[...,None];cv2.imwrite('i/paper.jpg',(P.clip(0,1)[...,::-1]*255).astype('u1'),[1,90])
