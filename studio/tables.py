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
    c=hx(c);q=np.random.default_rng(4).standard_normal((800,800)).astype('f4');w=lambda a,b:np.tile(cv2.GaussianBlur(np.tile(q,(3,3)),(0,0),sigmaX=a,sigmaY=b)[800:1600,800:1600],(1,1))
    g=w(14,.8);v=w(.8,14);O=c[0]*(1+.035*g/g.std()+.035*v/v.std())[...,None];cv2.imwrite(f'i/{n}.jpg',(O.clip(0,1)[...,::-1]*255).astype('u1'),[1,88])  # plain woven cloth, repeats without a seam
r=np.random.default_rng(1);P=np.ones((1340,800,3),'f4')*hx('f6ecd6')[0];g=blur(r.standard_normal((1340,800)).astype('f4'),1.2);s=strokes(1340,800,.1,3,30,4);P*=(1+g*.03-np.clip(s-1.5,0,1)*.035)[...,None];cv2.imwrite('i/paper.jpg',(P.clip(0,1)[...,::-1]*255).astype('u1'),[1,90])

H_,W_=1340,800;q=np.random.default_rng(11);nz=lambda s:(lambda g:g/g.std())(cv2.GaussianBlur(q.standard_normal((H_,W_)).astype('f4'),(0,0),s))
y,x=np.mgrid[0:H_,0:W_].astype('f4');wob=nz(26)*2.2+nz(5)*1.3
d=np.minimum(np.minimum(x-17,W_-18-x),np.minimum(y-17,H_-18-y))+wob;A=np.clip(d,0,1.5)/1.5
S_=hx('f3e6c8')[0]*(1+.018*nz(2)+.022*nz(70))[...,None];S_*=(1-.17*np.exp(-np.clip(d,0,None)/16)-.06*np.exp(-np.clip(d,0,None)/70))[...,None]*np.array([1,.985,.95])**(1+np.exp(-np.clip(d,0,None)/40))[...,None]
for f,ax in((H_*.335,y),(H_*.668,y),(W_*.5,x)):
    u=ax-f+nz(60)*1.1;S_*=(1-.075*np.exp(-(u/1.6)**2)-.05*np.exp(-np.clip(u,0,None)/26)*(u>0)+.028*np.exp(-np.clip(-u,0,None)/20)*(u<=0))[...,None]
T_=hx('231c33')[0]*(1+.05*nz(1.2))[...,None];sh=cv2.GaussianBlur(np.roll(A,(9,5),(0,1)),(0,0),7);T_=T_*(1-.55*sh)[...,None]
ln=np.clip(1-np.abs(d-1)/1.8,0,1)*.75;O=T_*(1-A[...,None])+S_*A[...,None];O=O*(1-ln[...,None])+hx('14122a')[0]*ln[...,None];cv2.imwrite('i/sheet.jpg',(O.clip(0,1)[...,::-1]*255).astype('u1'),[1,88])
