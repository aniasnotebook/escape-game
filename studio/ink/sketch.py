import cv2,sys,numpy as np
a,b=sys.argv[1:3];x0,y0,x1,y1=map(float,sys.argv[3:7]);I=cv2.imread(a);h,w=I.shape[:2];I=I[int(y0*h):int(y1*h),int(x0*w):int(x1*w)];I=cv2.resize(I,(880,1280),interpolation=cv2.INTER_CUBIC)
g=cv2.bilateralFilter(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),9,30,9).astype('f4');bl=cv2.GaussianBlur(g,(0,0),14);d=np.clip((bl-g)/75,0,1)**.8
t=1-g/255;R=np.random.RandomState(3);n=cv2.GaussianBlur(R.rand(*g.shape).astype('f4'),(0,0),1);n=(n-n.mean())/n.std()
Y,X=np.indices(g.shape);hat=(np.sin((X+Y*.8)*.62+n*.3)>.25)*np.clip((cv2.GaussianBlur(t,(0,0),5)-.52)*1.6,0,.45)
v=np.clip(np.maximum(d*1.05,hat)*(1+.18*n),0,1)[...,None]
P=np.array([200,228,240],'f4');K=np.array([70,62,66],'f4');O=P*(1-v)+K*v;e=np.minimum.reduce([X,879-X,Y,1279-Y])/60.;m=np.clip(e+.25*n*.3,0,1)[...,None];O=P*(1-m)+O*m
cv2.imwrite(b,O.astype('u1'))
