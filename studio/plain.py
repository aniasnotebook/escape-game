"""ordinary surfaces: no stars, medallions or symbols anywhere"""
import cv2,numpy as np,os
S=1024;r=np.random.default_rng(8)
def cloth(n,a,b):  # woven cloth with fine stripes, blue-green-red order
    x=np.arange(S);t=np.where((x%128)<10,1.,0)[None,:,None];I=np.ones((S,S,3))*np.array(a)*(1-t)+np.array(b)*t;g=cv2.GaussianBlur(r.standard_normal((S,S)),(0,0),2);I*=(1+g/g.std()*.03)[...,None];cv2.imwrite(f't/{n}/diff.jpg',I.clip(0,255).astype('u1'),[1,95])
cloth('clothblue',(92,72,30),(120,104,58));cloth('clothred',(44,34,142),(66,58,170))
w=cv2.imread('t/rosy/diff.jpg').astype('f4');cv2.imwrite('t/tabletop/diff.jpg',(w*np.array([1.25,1.02,.86])).clip(0,255).astype('u1'),[1,95])

def stripes(n,a,b,line):  # plain striped wallpaper
    x=np.arange(S)%256;I=np.ones((S,S,3))*np.array(a);I[:,(x>=128)]=b
    for q in(124,252):I[:,(x>=q)&(x<q+6)]=line
    g=cv2.GaussianBlur(r.standard_normal((S,S)),(0,0),2);I*=(1+g/g.std()*.02)[...,None];I=I.transpose(1,0,2);cv2.imwrite(f't/{n}/diff.jpg',I.clip(0,255).astype('u1'),[1,95])
stripes('wpM2',(82,72,30),(72,60,22),(70,130,160));stripes('wpG2',(62,82,46),(52,70,36),(64,122,146));stripes('wpB',(48,70,36),(40,60,28),(56,110,140))
def floor(n,A,B,C,g):  # plain tiled floor: squares with a small square in the middle
    q=S//4;I=np.zeros((S,S,3))
    for i in range(4):
        for j in range(4):
            y,x=i*q,j*q;I[y:y+q,x:x+q]=A if (i+j)%2 else B;I[y+86:y+q-86,x+86:x+q-86]=C
    for i in range(5):
        k=i*q;I[max(k-4,0):k+4]=g;I[:,max(k-4,0):k+4]=g
    cv2.imwrite(f't/{n}/diff.jpg',I.astype('u1'),[1,95])
floor('tilesL',(168,206,222),(92,104,62),(52,84,176),(36,36,30))
# pale card for single objects: the object stands out at once
I=np.ones((S,S,3))*np.array((214,214,204.))*(1+.012*r.standard_normal((S,S)))[...,None];os.makedirs('t/pale',exist_ok=True);cv2.imwrite('t/pale/diff.jpg',I.clip(0,255).astype('u1'),[1,95])
