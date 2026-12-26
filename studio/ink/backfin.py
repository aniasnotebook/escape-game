"""falling snow, lamp halo and the border, painted over the inked backs"""
import cv2,numpy as np,sys
B=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
def go(n):
    O=cv2.imread(f'i2/{n}.jpg').astype('f4')/255;h,w=O.shape[:2];k=w/800;r=np.random.default_rng(5)
    if n=='bt':
        H=cv2.cvtColor(O.astype('f4'),cv2.COLOR_BGR2HSV);H[...,1]=np.clip(H[...,1]*1.35,0,1);O=cv2.cvtColor(H,cv2.COLOR_HSV2BGR);t=np.linspace(1,0,h)[:,None,None];O=O*(1+(np.array([.92,1.0,1.10])-1)*t)
    warm=((O[...,2]>.93)&(O[...,1]>.72)&(O[...,0]<.80)).astype('f4')
    if n=='bt':warm[:int(h*.40)]=0
    halo=B(warm,34*k)*.55+B(warm,9*k)*.25;O=O+(1-O)*np.clip(halo,0,.5)[...,None]*np.array([.30,.62,1.])
    if n=='bm':
        m=np.zeros((h,w),'f4')
        for i in range(210):cv2.circle(m,(int(r.uniform(0,w)),int(r.uniform(0,h*.96))),int(round(k*r.choice([1.6,2.2,3.2,4.6],p=[.42,.33,.18,.07]))),float(r.uniform(.75,1)),-1,cv2.LINE_AA)
        m=B(m,.7)[...,None];O=O*(1-m)+m*np.array([1,.98,.95])
    ink=np.array([.17,.09,.07]);cr=np.array([.80,.92,.97]);y,x=np.mgrid[0:h,0:w].astype('f4');wob=B(r.standard_normal((h,w)),18);wob=wob/wob.std()*.35*k;d=np.minimum.reduce([x,y,w-1-x,h-1-y])+wob
    band=lambda a,b:np.clip((d-a*k)/1.2+.5,0,1)*np.clip((b*k-d)/1.2+.5,0,1)
    for a,b,c in((-99,17,cr),(17,21,ink),(26,29,cr)):q=band(a,b)[...,None];O=O*(1-q)+c*q
    cv2.imwrite(f'i2/{n}_f.jpg',(O.clip(0,1)*255).astype('u1'),[1,92])
for n in sys.argv[1:]:go(n)
