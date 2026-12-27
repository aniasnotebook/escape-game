"""python3 match.py NEW OLD OUT : gives a picture that was drawn again the very colours of the one that was approved"""
import cv2,numpy as np,sys
a,b=[cv2.imread(p) for p in sys.argv[1:3]];b=cv2.resize(b,a.shape[1::-1]);o=a.copy()
for c in range(3):
    s=np.cumsum(np.bincount(a[...,c].ravel(),minlength=256))/a[...,c].size;t=np.cumsum(np.bincount(b[...,c].ravel(),minlength=256))/a[...,c].size;o[...,c]=np.interp(s,t,np.arange(256)).astype('u1')[a[...,c]]
cv2.imwrite(sys.argv[3],o,[1,92])
