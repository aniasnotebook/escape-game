import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
rg=np.random.default_rng(3)
def nz(h,w,s):
    f=np.fft.fft2(rg.normal(size=(h,w)));y=np.fft.fftfreq(h)[:,None];x=np.fft.fftfreq(w)[None];n=np.fft.ifft2(f*np.exp(-((y*s)**2+(x*s)**2)*6)).real;return n/n.std()
for n in('livres','fenetre','bureau','lampe','objets','craies'):
    a=np.asarray(Image.open(n+'.png').convert('RGBA')).astype(float);h,w,_=a.shape;Y,X=np.mgrid[:h,:w];al=a[...,3:]/255;a[...,:3]*=al
    dy,dx=nz(h,w,50)*1.1+nz(h,w,12)*.35,nz(h,w,50)*1.1+nz(h,w,12)*.35
    b=np.stack([map_coordinates(a[...,k],[Y+dy,X+dx],order=1,mode='nearest') for k in range(4)],-1);al=np.maximum(b[...,3:]/255,1e-3)
    c=b[...,:3]/al*(1+.07*nz(h,w,130)+.035*nz(h,w,34)+.03*nz(h,w,3))[...,None]
    g=c.mean(-1,keepdims=True);c=g+(c-g)*.8  # held back: seen after the cards
    Image.fromarray(np.dstack([np.clip(c,0,255),b[...,3]]).astype('uint8')).save(n+'.webp',quality=86)
