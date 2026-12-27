# turns the layers of a scene into an inked, flat-colour illustration
import cv2,numpy as np,sys,os,OpenEXR
R=os.path.dirname(os.path.abspath(__file__))
hx=lambda s:[np.array([int(c[i:i+2],16) for i in(0,2,4)],'f4')/255 for c in s.split()]
PAL={ # ink, cool shade tint, warm light, then the paints
 'm':('14122a','5a5f9c','ffe3b0',hx('1d4650 2f6f72 7fb0a0 7d2440 c2453f e8825a f0c08a f7ead0 c98a35 6b3f3a 3a2a44 8f86a8')),
 't':('101a33','4a67a8','ffd9a0',hx('17375e 2c6a94 8fbccb 7c1f33 b8372f e0713c f2b978 f8ecd4 b9803a 5e3232 2c2745 7d93a8')),
 'l':('14201f','4f7a80','ffe6a0',hx('1f423f 4a7466 9dbb98 6e2a2a a8472c d98438 eec275 f6ebcf a87a34 57402f 2b2e33 8a9690')),
 'p':('1b1433','5d549a','ffe0a8',hx('34275a 5a4688 a08fc4 7a2a4a c2476a e08a3c f0c480 f8ecd4 bf8a3a 6b4238 2b2342 8c84a8'))}
def blur(a,s):return cv2.GaussianBlur(a,(0,0),s)
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def load(n):
    f=OpenEXR.File(f'{R}/x/{n}.exr');d={}
    for p in f.parts:
        for k,v in p.channels.items():d[k.replace('ViewLayer.','')]=np.nan_to_num(v.pixels.astype('f4'),posinf=1e4)
    return d
def strokes(h,w,ang,seed,L=26,s=1.1):
    n=np.random.default_rng(seed).random((h,w)).astype('f4');k=np.zeros((2*L+1,2*L+1),'f4');cv2.line(k,(int(L-L*np.cos(ang)),int(L-L*np.sin(ang))),(int(L+L*np.cos(ang)),int(L+L*np.sin(ang))),1,1);n=cv2.filter2D(blur(n,s),-1,k/k.sum());return (n-n.mean())/n.std()
def lab(x):return cv2.cvtColor(x.reshape(-1,1,3).astype('f4'),cv2.COLOR_RGB2LAB).reshape(x.shape)
def go(n,case=None,out=None):
    d=load(n);case=case or (n[-1] if n.startswith('cast') else n[0]);ink,cool,warm,P=PAL[case];ink,cool,warm=[hx(c)[0] for c in(ink,cool,warm)]
    g=lambda *k:next(d[q] for q in d if any(q.startswith(x) for x in k))
    C=d['Combined'][...,:3].clip(0,60);h,w=C.shape[:2];Z=g('Depth','Z');Z=Z if Z.ndim==2 else Z[...,0];N=np.stack([d['Normal.'+q] for q in 'XYZ'],-1);ob=g('IndexOB','Object Index');mt=g('IndexMA','Material Index');A=g('DiffCol','Diffuse Color')[...,:3].clip(0,1);E=g('Emit','Emission')[...,:3]
    ob=ob if ob.ndim==2 else ob[...,0];mt=mt if mt.ndim==2 else mt[...,0]
    g0=(mt>1000).astype('u1')
    if g0.any():
        E9=cv2.getStructuringElement(2,(11,11));g1=cv2.morphologyEx(cv2.morphologyEx(g0,cv2.MORPH_CLOSE,E9),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(7,7)));add=(g1>0)&(g0==0);noisy=(g1>0)&(blur(g0.astype('f4'),4)<.93)&(cv2.erode(g1,E9)>0)
        if add.sum()>.04*g1.sum():lab_=np.median(mt[g0>0]);mt=np.where(g1>0,lab_,mt).astype('f4');ob=np.where(g1>0,np.median(ob[g0>0]),ob).astype('f4');lone=(mt>1000)&(g1==0);mt=np.where(lone,cv2.medianBlur(mt.astype('u2'),5),mt).astype('f4')
    # light, flattened into four tones with dry-brush edges
    Y=C@np.array([.27,.67,.06],'f4');gl=mt>1000;al=(A@np.array([.27,.67,.06],'f4'));al=blur(al,.8);lit0=ss(.02,.16,al)*(~gl);lY=np.log(Y+.002)-(lit0*.55*(np.log(al+.05)-np.log(.20))).astype('f4');lY=lY.astype('f4');lY=cv2.bilateralFilter(lY,0,.16,1.8);big=blur(lY,60);lY=lY-.35*(big-big.mean());lo,hi=np.percentile(lY,[6,95]);T=((lY-lo)/(hi-lo+1e-6)).clip(-.2,1.3)
    # every object gets its own lights and darks, as an illustrator would give it
    key=(ob*4096+mt).astype('i8');u,inv=np.unique(key,return_inverse=True);inv=inv.reshape(h,w);o=np.argsort(inv.ravel(),kind='stable');v=T.ravel()[o];cnt=np.bincount(inv.ravel());st=np.r_[0,np.cumsum(cnt)];TL=T.copy().ravel()
    for i,c in enumerate(cnt):
        if c<250:continue
        q=v[st[i]:st[i+1]];a0,m0,b0=np.percentile(q,[4,50,96]);sp=max(b0-a0,.10);loc=(q-m0)/sp;tgt=np.clip(.16+.62*m0+.10,.26,.66);k=min(1,c/2500)*.85*(1-.95*float(ss(.10,.26,c/(h*w))));TL[o[st[i]:st[i+1]]]=q*(1-k)+(tgt+loc*min(1.05,max(sp*1.25,.55)))*k
    T=TL.reshape(h,w).clip(-.2,1.3)
    bigm=(cnt[inv]>.07*h*w);T=np.where(bigm&~gl,cv2.bilateralFilter(cv2.bilateralFilter(T.astype('f4'),0,.30,7*h/2010),0,.22,7*h/2010),T)
    # walls, floors and table tops: calm light, without the stains of the texture
    bf=np.zeros((h,w),'f4');LL=np.log(Y+.002)-.95*np.log(al+.03)
    for i,c in enumerate(cnt):
        if c<.045*h*w:continue
        m=((inv==i)&~gl).astype('f4')
        if m.sum()<c*.5:continue
        s0=(4 if n.startswith('l53') else 13)*h/2010;b0=blur(LL*m,s0)/(blur(m,s0)+1e-4);q=b0[m>0];l0,l1,l2=np.percentile(q,[5,50,95]);sp=max(l2-l0,.9);mid=np.clip(np.median(T[m>0]),.36,.62);t=mid+(b0-l1)/sp*.62;T=np.where(m>0,t,T);bf=np.maximum(bf,m)
    # light caught by convex edges, dark in the creases
    nb=np.stack([blur(N[...,i],2.2) for i in range(3)],-1);facing=(nb@np.array([-.45,-.35,.82],'f4'));cv=facing-blur(facing,9);T=T+np.clip(cv,-.35,.35)*.55*(~gl)
    near=np.minimum.reduce([np.abs(T-q) for q in(.13,.34,.70,1.0)]);near=np.exp(-(blur(near,3)/.075)**2);br=(strokes(h,w,-.95,3)*.05+strokes(h,w,-.75,5,14,.8)*.025)*(.01+.09*near);T=T+br
    # local colour: snapped to a small box of paints
    a=A**(1/2.2);met=(a.max(2)<.06)&(Y>.02);met=met&~gl;tn=1-np.exp(-C*1.6/np.percentile(Y,80));cc=(C/(C.max(2,keepdims=True)+1e-4));a=np.where(met[...,None],cc*.75,a);a=np.where(gl[...,None],(.22+.62*(tn*.75+tn.mean(2,keepdims=True)*.25))*np.array([.88,1.0,1.06]),a)
    a=cv2.bilateralFilter(a.astype('f4'),0,.10,5);La=lab(a);Q=lab(np.array(P))
    dist=((La[...,None,:]-Q[None,None])*np.array([.75,1.15,1.15],'f4'));idx=(dist**2).sum(-1)
    idx=np.stack([blur(idx[...,i].astype('f4'),1.0) for i in range(len(P))],-1);w1=np.exp(-idx/60);w1/=w1.sum(-1,keepdims=True)+1e-9;base=(w1@np.array(P)).astype('f4');base=np.where(w1.max(-1,keepdims=True)>.01,base,np.array(P)[idx.argmin(-1)]);base=base*.62+a*.38
    for i,c in enumerate(cnt):
        if c<.045*h*w:continue
        m=(inv==i)&(bf>0)
        if m.any():
            mean=base[m].mean(0);dv=np.abs(base[m]-mean).mean()
            if dv<.13:base[m]=mean+(base[m]-mean)*.72
    edge=.028
    shade=ss(.34-edge,.34+edge,T)[...,None];deep=ss(.10-edge,.10+edge,T)[...,None];lit=ss(.70-edge,.70+edge,T)[...,None];hot=ss(1.0-edge,1.0+edge,T)[...,None]
    pale=ss(.62,.80,base.min(-1))[...,None];sh=base*(cool*.60+.10)*.78+cool*.13;sh=sh*(1-pale)+(base*np.array([.74,.70,.72]))*pale;dp=sh*.72+ink*.34;li=base*.55+(1-(1-base)*(1-warm*.55))*.45;ho=li*.35+warm*.65
    O=dp*(1-deep)+sh*deep;O=O*(1-shade)+base*.94*shade;O=O*(1-lit)+li*lit;O=O*(1-hot)+ho*hot;m1=ss(.52-edge,.52+edge,T)[...,None];m2=ss(.86-edge,.86+edge,T)[...,None];m0=ss(.23-edge,.23+edge,T)[...,None];O=O*(.90+.12*m0)*(.94+.09*m1)*(.97+.07*m2);O=O*(1+.30*(T-blur(T,14)).clip(-.5,.5)[...,None])
    fig=blur((ob>2000).astype('f4'),.7)[...,None];l0=O.mean(2,keepdims=True);O=O*(1-fig)+fig*((ink*.80+cool*.10+O*.16)*(1-lit*.55)+(O*.55+warm*.10)*lit*.55)
    em=ss(.4,1.2,E.max(2))[...,None];O=O*(1-em)+(warm*.35+np.array([1,.98,.9])*.65)*em
    # views through windows are drawn from their own colours
    e1=E.max(2);vw=((e1>.0005)|(cv2.morphologyEx((e1>.0005).astype('u1'),cv2.MORPH_CLOSE,np.ones((9,9)))>0))&(em[...,0]<.5)
    if vw.mean()>.004:
        q=np.percentile(e1[vw],99.3);V=(E/q).clip(0,1)**(1/2.2);V=cv2.bilateralFilter(V.astype('f4'),0,.08,2);l=V.max(2,keepdims=True);V=V/(l+1e-4)*(np.round(l*9)/9*.75+l*.25);O=np.where(vw[...,None],V*.92+ink*.06,O)
    # contours from the geometry: silhouettes heavy, folds fine
    def jump(f):
        r=np.zeros((h,w),'f4');
        for dx,dy in((1,0),(0,1),(1,1),(1,-1)):q=np.roll(f,(dy,dx),(0,1));r=np.maximum(r,np.abs(f-q) if f.ndim==2 else 1-(f*q).sum(2))
        r[:2]=r[-2:]=0;r[:,:2]=r[:,-2:]=0;return r
    iz=1/np.maximum(Z,1e-3);iz=iz/np.percentile(iz,98);sil=(jump(iz)/np.maximum(iz,.05)>.045).astype('f4');idl=((jump(ob)>0)|(jump(mt)>0)).astype('f4');fold=ss(.10,.35,jump(N))*(~gl)
    lum=a.mean(2);tx=ss(.030,.075,np.abs(blur(lum,.9)-blur(lum,2.6)))*.55*(~gl)
    wob=np.stack([blur(np.random.default_rng(i).standard_normal((h,w)).astype('f4'),16) for i in(7,8)]);wob=wob/wob.std()*.45;yy,xx=np.mgrid[0:h,0:w].astype('f4');mv=lambda f,k=1:cv2.remap(f.astype('f4'),xx+wob[0]*k,yy+wob[1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    press=.75+.35*blur(np.random.default_rng(9).standard_normal((h,w)).astype('f4'),30)*60
    L=ss(.20,.46,blur(mv(sil),1.25)*press.clip(.8,1.5));L=np.maximum(L,ss(.30,.6,blur(mv(idl),.7))*.9);L=np.maximum(L,ss(.3,.65,blur(mv(fold),.6))*.7);L=np.maximum(L,blur(mv(tx),.5)*.8*(T>.13))
    L*=1-.75*em[...,0];dry=1-.2*(strokes(h,w,.6,11,7,.7)>1.55);L=(L*dry)[...,None]
    O=mv(O,-.8);O=O*(1-L)+np.minimum(ink,O*.42)*L
    grain=np.random.default_rng(4).standard_normal((h,w)).astype('f4');O=O*(1+blur(grain,.7)[...,None]*.045)+blur(grain,1.6)[...,None]*.02
    O=np.asarray(O).clip(0,1)**.90;l=O.mean(2,keepdims=True);O=(l+(O-l)*1.14).clip(0,1);os.makedirs(f'{R}/i',exist_ok=True);W2=1100 if h>w else round(320*w/h);O=cv2.resize(O.astype('f4'),(W2,round(W2*h/w)),interpolation=cv2.INTER_AREA) if w>W2 else O;cv2.imwrite(out or f'{R}/i/{n}.jpg',(O[...,::-1]*255).astype('u1'),[1,90])
if __name__=='__main__':
    for n in sys.argv[1:]:go(n)
