"""a winter evening after the sun is down: flat bands of colour and long flat clouds, laid like a printer would"""
import numpy as np,cv2
W,H=1340,2000;S=2;w,h=W*S,H*S;yy,xx=np.mgrid[0:h,0:w].astype('f4');y=yy/h;x=xx/w
r=np.random.default_rng(8)
def wave(x,seed,a):
    q=np.random.default_rng(seed);return sum(a/(k**1.1)*np.sin(x*2*np.pi*k*q.uniform(.8,1.2)+q.uniform(0,7)) for k in range(1,9))
B=[(-1,(22,30,72)),(.09,(33,42,92)),(.18,(56,58,116)),(.265,(92,76,134)),(.335,(142,96,140)),(.40,(196,122,132)),(.455,(232,158,124)),(.50,(246,196,140))]
O=np.zeros((h,w,3),'f4')
for i,(t,c) in enumerate(B):
    m=(y>t+wave(x[:1],20+i,.006))[...,None];O=np.where(m,np.array(c,'f4'),O)
def cloud(cy,cx,L,T,c,lit,seed):
    global O
    u=(x[0]-cx)/L;q=np.random.default_rng(seed);env=np.clip(1-u*u,0,1)**.6
    b=np.zeros(w,'f4')
    for k in range(9):a=q.uniform(-.85,.85);rr=q.uniform(.16,.36);b=np.maximum(b,np.sqrt(np.clip(1-((u-a)/rr)**2,0,1))*q.uniform(.5,1)*(1-abs(a)*.5))
    top=cy-T*b;bot=cy+T*.18*env*(1+.5*np.sin(u*9+seed))
    m=(y>top)&(y<bot)&(b>0);O=np.where(m[...,None],np.array(c,'f4'),O)
    e=m&(y>bot-T*.22*env);O=np.where(e[...,None],np.array(lit,'f4'),O)
    ed=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_GRADIENT,np.ones((7,7)))*1.;O=O*(1-.55*ed[...,None])+np.array((24,22,48),'f4')*.55*ed[...,None]
cloud(.13,.24,.34,.045,(48,54,106),(92,80,138),1);cloud(.225,.86,.36,.050,(78,70,128),(150,104,146),2);cloud(.31,.30,.42,.040,(112,84,136),(206,130,136),3);cloud(.455,.80,.34,.030,(160,104,138),(240,168,132),4)
O=cv2.resize(np.clip(O,0,255),(W,H),interpolation=cv2.INTER_AREA);cv2.imwrite('dusk_train.png',O[...,::-1].astype('u1'))
