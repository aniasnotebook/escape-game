"""the last touch, the same for every card: browns stay brown, reds stay deep"""
import cv2,numpy as np,sys
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
for n in sys.argv[1:]:
    I=cv2.imread(f'i2/{n}.jpg').astype('f4')/255;H=cv2.cvtColor(I,cv2.COLOR_BGR2HSV);h,s,v=H[...,0],H[...,1],H[...,2];hh=np.where(h>180,h-360,h)
    deep=ss(.52,.66,s)*(1-ss(6,12,hh))*ss(-40,-25,hh);wood=ss(-10,2,hh)*(1-ss(28,40,hh))*ss(.10,.2,s)*(1-deep)
    H[...,0]=(hh+wood*8)%360;H[...,1]=np.clip(s*(1+.06*deep),0,1);H[...,2]=v*(1-.20*deep)
    cv2.imwrite(f'i2/{n}_g.jpg',(cv2.cvtColor(H,cv2.COLOR_HSV2BGR).clip(0,1)*255).astype('u1'),[1,93])
