import numpy as np
from PIL import Image,ImageDraw,ImageFilter
rg=np.random.default_rng(5);N=1200
def nz(sx,sy):
    f=np.fft.fft2(rg.normal(size=(N,N)));y=np.fft.fftfreq(N)[:,None];x=np.fft.fftfreq(N)[None]
    n=np.fft.ifft2(f*np.exp(-((y*sy)**2+(x*sx)**2)*6)).real;return n/n.std()
def shear(a,k):return np.stack([np.roll(a[:,i],int(round(k*N*np.sin(2*np.pi*i/N)))) for i in range(N)],1)
dust=np.clip(.6*shear(nz(500,9),.05)+.75*nz(380,150)+.35*shear(nz(300,24),-.04),-1.6,3)
m=np.zeros((N,N))
for _ in range(17):  # old words wiped away, nobody can read them
    im=Image.new('L',(N,N));d=ImageDraw.Draw(im);L=rg.uniform(160,440);h=rg.uniform(9,16);ph=rg.uniform(0,6);p=[];x=0
    while x<L:
        t=x/7+ph;p.append((300+x+5*np.sin(t*1.9),600+h*(.55+.45*np.sin(x/23+ph)*np.sin(x/61))*np.sin(t)));x+=1.6
        if rg.random()<.012:
            if len(p)>3:d.line(p,fill=255,width=3)
            p=[];x+=16
    if len(p)>3:d.line(p,fill=255,width=3)
    m+=np.roll(np.asarray(im.filter(ImageFilter.GaussianBlur(2.3))).astype(float)/255,tuple(rg.integers(0,N,2)),(0,1))
a=np.array([52,58,57.])*np.ones((N,N,1))+(dust*4)[...,None]+(nz(3,3)*1.5)[...,None]+(np.clip(m,0,1)*(.6+.4*np.clip(nz(60,60),-1,1))*24)[...,None]
Image.fromarray(np.clip(a,0,255).astype('uint8')).save('/home/user/proto/img/m/st-ardoise.jpg',quality=84)
