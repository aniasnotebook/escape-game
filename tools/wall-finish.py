import numpy as np
from PIL import Image
rg=np.random.default_rng(3)
def per(h,w,s):  # noise that meets at its edges
    f=np.fft.fft2(rg.normal(size=(h,w)));y=np.fft.fftfreq(h)[:,None]*h;x=np.fft.fftfreq(w)[None]*w
    n=np.fft.ifft2(f*np.exp(-(y**2*(s/h)**2+x**2*(s/w)**2)*6)).real;return n/n.std()
def go(src,box,out,amp,wv,q):
    a=np.asarray(Image.open(src).convert('RGB').crop(box)).astype(float);h,w,_=a.shape;Y,X=np.mgrid[:h,:w]
    dx,dy=per(h,w,60)*amp+per(h,w,14)*amp*.25,per(h,w,60)*amp+per(h,w,14)*amp*.25
    if wv:yy=np.clip(Y+dy,0,h-1.01)
    else:yy=(Y+dy)%h
    xx=(X+dx)%w;x0=np.floor(xx).astype(int)%w;y0=np.floor(yy).astype(int)%h;fx=(xx%1)[...,None];fy=(yy%1)[...,None];x1=(x0+1)%w;y1=(y0+1)%h if not wv else np.minimum(y0+1,h-1)
    b=(a[y0,x0]*(1-fx)+a[y0,x1]*fx)*(1-fy)+(a[y1,x0]*(1-fx)+a[y1,x1]*fx)*fy
    # watercolour: large washes, then the grain of the paper; the gold wears off in places
    b*=(1+.05*per(h,w,150)+.028*per(h,w,40)+.022*per(h,w,3))[...,None]
    Image.fromarray(np.clip(b,0,255).astype('uint8')).save(out,quality=q);print(out,w,h)
go('a.png',(600,840,1200,1680),'/home/user/proto/img/m/mur-m.jpg',.7,0,84)
go('b.png',(1040,0,2080,920),'/home/user/proto/img/m/bois-m.jpg',.8,1,84)
