import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
rg=np.random.default_rng(3)
def nz(h,w,s):n=gaussian_filter(rg.normal(size=(h,w)).astype('float32'),s*.55,mode='wrap');return n/n.std()
SL=Image.open('/home/user/proto/img/m/st-ardoise.jpg').convert('RGB') if __import__('os').path.exists('/home/user/proto/img/m/st-ardoise.jpg') else Image.open('slate.jpg')
SL.save('slate.jpg',quality=95);SL=np.asarray(SL).astype('float32')
for n,(l,t,r,b),lamp in(('large',(490,170,2390,1170),(2686,1130)),('haut',(200,270,1200,1660),None)):
    a=np.asarray(Image.open(f'sc-{n}.png').convert('RGB')).astype('float32');h,w,_=a.shape;Y,X=np.mgrid[:h,:w].astype('float32')
    dy,dx=nz(h,w,50)*1.1+nz(h,w,12)*.35,nz(h,w,50)*1.1+nz(h,w,12)*.35
    c=np.stack([map_coordinates(a[...,k],[Y+dy,X+dx],order=1,mode='nearest') for k in range(3)],-1)*(1+.07*nz(h,w,130)+.035*nz(h,w,34)+.03*nz(h,w,3))[...,None]
    g=c.mean(-1,keepdims=True);c=g+(c-g)*.82
    ry,rx=b-t-6,r-l-6;s=np.tile(SL,(-(-ry//1200),-(-rx//1200),1))[:ry,:rx];q=s.mean((0,1));sm=gaussian_filter(rg.normal(size=(ry,rx)).astype('float32'),(26,150));sm/=sm.std();sn=gaussian_filter(rg.normal(size=(ry,rx)).astype('float32'),(170,60));sn/=sn.std();s=q+(s-q)*.38+(np.clip(sm,-1.5,2.5)*2.2*(1+.4*sn)+sn*1.4)[...,None]
    e=np.minimum.reduce([Y[:ry,:rx],X[:ry,:rx],ry-Y[:ry,:rx],rx-X[:ry,:rx]]);s=s*(1-.32*np.exp(-e/55)-.10*np.exp(-e/260))[...,None]
    day=c.copy();day[t+3:b-3,l+3:r-3]=s;Image.fromarray(np.clip(day,0,255).astype('uint8')).save(f'jour-{n}.png')
    m=np.full((h,w),.76,'float32')*(1-.22*np.clip((Y-t)/h,0,1));tint=np.array([.93,1,1.05],'float32');c=c*m[...,None]*tint
    if lamp:
        d=np.hypot(X-lamp[0],(Y-lamp[1])*1.05);c=c*(1+.75*np.exp(-(d/300)**2))[...,None]+np.array([62,42,14],'float32')*np.exp(-(d/330)**2)[...,None]
    c[t+3:b-3,l+3:r-3]=s;Image.fromarray(np.clip(c,0,255).astype('uint8')).save(f'/home/user/proto/img/m/sc-{n}.jpg',quality=82,optimize=True,progressive=True)
