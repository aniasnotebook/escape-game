"""ordinary surfaces: no stars, medallions or symbols anywhere"""
import cv2,numpy as np,os
def medal(n,pts):
    I=cv2.imread(f't/{n}/diff.jpg');h,w=I.shape[:2];k=w/500;bg=I[int((125 if n=='wpM2' else 215)*k),int((75 if n=='wpM2' else 125)*k)].tolist()
    gold=(58,135,176) if n=='wpM2' else (52,112,150)
    for x,y in pts:
        c=(int(x*k),int(y*k));cv2.circle(I,c,int(39*k),bg,-1,16);r=22*k;cv2.fillPoly(I,[np.array([(c[0]-r,c[1]),(c[0],c[1]-r),(c[0]+r,c[1]),(c[0],c[1]+r)],int)],gold,16)
    cv2.imwrite(f't/{n}/diff.jpg',I,[1,95])
medal('wpM2',[(250,125),(250,375),(0,0),(0,250),(0,500),(500,0),(500,250),(500,500)])
medal('wpB',[(125,250),(375,250),(0,0),(250,0),(500,0),(0,500),(250,500),(500,500)])
S=1024;r=np.random.default_rng(8)
def cloth(n,a,b):  # woven cloth with fine stripes, blue-green-red order
    x=np.arange(S);t=np.where((x%128)<10,1.,0)[None,:,None];I=np.ones((S,S,3))*np.array(a)*(1-t)+np.array(b)*t;g=cv2.GaussianBlur(r.standard_normal((S,S)),(0,0),2);I*=(1+g/g.std()*.03)[...,None];cv2.imwrite(f't/{n}/diff.jpg',I.clip(0,255).astype('u1'),[1,95])
cloth('starblue',(92,72,30),(120,104,58));cloth('starred',(44,34,142),(66,58,170))
w=cv2.imread('t/rosy/diff.jpg').astype('f4');cv2.imwrite('t/sunburst/diff.jpg',(w*np.array([1.25,1.02,.86])).clip(0,255).astype('u1'),[1,95])
