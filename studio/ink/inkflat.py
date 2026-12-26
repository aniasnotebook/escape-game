# pen and ink over painted colour: contours by importance, grain as pen lines, hatching that follows each surface, feathered blacks
import cv2,numpy as np,sys,os,OpenEXR
bl=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def load(f):
    d={}
    for p in OpenEXR.File(f).parts:
        for k,v in p.channels.items():d[k.replace('ViewLayer.','')]=np.nan_to_num(v.pixels.astype('f4'),posinf=1e4)
    return d
def auto(C,E,A):
    # exposure as an eye would set it: the middle of the picture lands on a clear mid tone, lamps and windows left out
    y=(C@np.array([.3,.59,.11],'f4'))[E.max(-1)<.01];want=np.clip(.27+.50*float(((A@np.array([.3,.59,.11],'f4')).clip(0,1)**(1/2.2)).mean()),.40,.70);lo,hi=.02,60
    for _ in range(24):
        k=(lo*hi)**.5;t=y*k;t=(t*(1+t/9)/(1+t)).clip(0,1)**(1/2.2);v=np.percentile(t,55)*.6+t.mean()*.4
        lo,hi=(k,hi) if v<want else (lo,k)
    return k
def go(n,out,ex=1.0,ink=(.055,.045,.075)):
    d=load(n+'.exr');g=lambda *k:next(d[q] for q in d if any(q.startswith(x) for x in k));one=lambda a:a if a.ndim==2 else a[...,0]
    v3=lambda p:np.stack([d[p+'.'+c] for c in 'XYZ'],-1)
    C=g('Combined')[...,:3];A=g('DiffCol','Diffuse Color')[...,:3];Z=one(g('Depth','Z'));N=v3('Normal');P=v3('Position');ob=one(g('IndexOB','Object Index'));mt=one(g('IndexMA','Material Index'));E=g('Emit','Emission')[...,:3]
    A0=A;S=2;h,w=C.shape[:2];up=lambda a,m=cv2.INTER_LINEAR:cv2.resize(a.astype('f4'),(w*S,h*S),interpolation=m)
    C=C*auto(C,E,A0) if ex==0 else C;ex=ex or 1;C=up(C,cv2.INTER_CUBIC).clip(0);A=up(A,cv2.INTER_CUBIC).clip(0,1);Z=up(Z,cv2.INTER_NEAREST);N=up(N);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-6;P=up(P);eraw=up(E).max(2);em=ss(.3,1,eraw);id_=up(ob*2048+mt,cv2.INTER_NEAREST);h*=S;w*=S;ob=np.floor(id_/2048);mt=id_-ob*2048;glass=mt>1000;tx=(ob>8000).astype('f4');hero=bl(((ob>4000)).astype('f4'),1.2)
    ink=np.array(ink,'f4');rng=np.random.default_rng(3);nz=lambda s:(lambda q:q/q.std())(bl(rng.standard_normal((h//2,w//2)),s/2))
    nz2=lambda s:cv2.resize(nz(s),(w,h))
    # painted colour: real colour, tone-mapped, then smoothed into brush patches
    T=C*ex;T=T*(1+T/9)/(1+T);T=T.clip(0,1)**(1/2.2);
    for _ in range(3):T=cv2.bilateralFilter(T.astype('f4'),0,.09,5)
    L=T@np.array([.3,.59,.11],'f4');ill=(C@np.array([.3,.59,.11],'f4'))*ex/(A@np.array([.3,.59,.11],'f4')*.9+.035);I=np.log(bl(ill,1.4)+.01);lo,hi=np.percentile(I[~glass],[4,97]);lo=min(lo,hi-2.0);I=((I-lo)/(hi-lo)).clip(0,1)
    fe=nz2(1.3)*.022+cv2.resize(cv2.filter2D(rng.standard_normal((h//2,w//2)).astype('f4'),-1,np.eye(15,dtype='f4')[::-1]/15),(w,h))*.09
    t=I+fe*(.5);steps=np.array([.20,.42,.64,.84]);q=sum(ss(s-.022,s+.022,t) for s in steps)/4;tone=.50*I+.50*q
    base=T/(L[...,None]+.05);V=.13+1.02*(L*.55+tone*.45*(.35+.65*L/ (bl(L,30)+.12)).clip(.4,1.5));O=(base*V[...,None]).clip(0,1);g0=O.mean(2,keepdims=True);O=(g0+(O-g0)*1.18).clip(0,1);O=O*(1-hero[...,None])+hero[...,None]*(T*1.12+.05).clip(0,1)
    fk=bl(((ob>6000)&(ob<8000)).astype('f4'),.6)[...,None];O=O*(1-fk)+fk*(A**(1/2.2)*(.86+.18*I[...,None])).clip(0,1)
    tk=bl(tx,.8)[...,None];O=O*(1-tk)+tk*(A**(1/2.2)*(.72+.28*I[...,None]))
    # flat colour, as printed: the paint keeps its own colour, light falls in three flat steps with a cut edge, no glow
    import os
    if os.environ.get('FLAT'):
        a_=A.copy()
        for _ in range(2):a_=cv2.bilateralFilter(a_.astype('f4'),0,.10,6)
        m_=a_.mean(2);met=1-ss(.012,.035,m_)  # glass, sky and bare metal have no paint of their own: keep what the eye sees
        a_=a_.clip(0,1)**(1/2.3)
        # light in three flat steps; the edge of a shadow is one clean stroke, never a cloud
        Ig=cv2.bilateralFilter(bl(I,3).astype('f4'),0,.16,18);J=bl(Ig,3)+nz2(30)*.010
        lo_,hi_=np.percentile(Ig[~glass],[22,62]);hi_=max(hi_,lo_+.16)
        s1=ss(lo_-.012,lo_+.012,J);s2=ss(hi_-.012,hi_+.012,J)
        lit_=.62+.23*s1+.17*s2;cold=np.array([.88,.94,1.10],'f4');warm=np.array([1.03,1.0,.93],'f4');tint=cold*(1-s1[...,None])+warm*s1[...,None]
        F=a_*lit_[...,None]*tint*1.30+.03;F=F/(1+np.maximum(F-.72,0)*.45);g_=F.mean(2,keepdims=True);F=g_+(F-g_)*.92;F=F*np.array([1.0,.97,.915],'f4')+np.array([.015,.010,.0],'f4')
        # brass and copper: one crisp patch of light, on small things only
        u0,iv0=np.unique(id_,return_inverse=True);iv0=iv0.reshape(h,w);small_=(np.bincount(iv0.ravel())<h*w*.02)[iv0];dT=bl(T.mean(2)-F.mean(2),1.6);sp_=ss(.10,.13,dT)*small_
        F=F+sp_[...,None]*.75*(T-F)
        e_=np.maximum(em,met)[...,None];F=F*(1-e_)+e_*(T*np.array([1,.97,.90],'f4'));gl_=glass[...,None].astype('f4');F=F*(1-gl_)+gl_*T
        O=F.clip(0,1)
    # contours
    def jump(f,r=1):
        o=np.zeros((h,w),'f4')
        for dx,dy in((r,0),(0,r),(r,r),(r,-r)):
            k=np.roll(f,(dy,dx),(0,1));o=np.maximum(o,np.abs(f-k) if f.ndim==2 else 1-(f*k).sum(2))
        o[:4]=0;o[:,:4]=0;o[-4:]=0;o[:,-4:]=0;return o
    zz=Z.copy();zz[zz>1e3]=1e3;depth=(jump(zz)/np.minimum(zz,np.roll(zz,1,0)).clip(.2));sil=ss(.05,.14,depth);small=ss(.010,.03,depth);idl=(jump(id_)>0).astype('f4');fold=ss(.12,.45,jump(N,2))*(1-hero)+hero*ss(.02,.10,jump(N,2))
    press=(1+.30*nz2(26)).clip(.45,1.7);wx,wy=nz2(20)*.9,nz2(21)*.9;yy,xx=np.mgrid[0:h,0:w].astype('f4');mv=lambda f:cv2.remap(f.astype('f4'),xx+wx,yy+wy,1,borderMode=cv2.BORDER_REFLECT)
    near=(1.55-.42*np.log2(zz.clip(1,8))).clip(.35,1.5)
    sh=bl(1-I,9);lean=(.50+1.05*ss(.22,.80,sh))*(1+.38*nz2(11)).clip(.35,1.8) if os.environ.get('FLAT') else 1
    lift=1-ss(.62,.86,bl(I,6))*ss(.15,.75,nz2(16)) if os.environ.get('FLAT') else 1
    def line(m,r,th=.5):return ss(th-.18,th+.18,bl(mv(m),r)*r*2.6*press*lean)*lift
    u_,iv=np.unique(ob,return_inverse=True);iv=iv.reshape(h,w);ar=np.bincount(iv.ravel());sm=(1-ss(.0015,.012,ar/(h*w)))[iv];sm=np.where(ob>0,sm,0).astype('f4');sm=cv2.dilate(sm,np.ones((7,7)));hw=np.maximum.reduce([hero,bl(hero,3)*1.6,bl(sm,2)]).clip(0,1);big=ss(.24,.60,bl(mv(sil),3.0)*3.0*2.6*press*np.maximum(lean,.80))*(1-hw)+line(sil,1.5,.5)*hw;mid=line(np.maximum(small,idl),1.5,.50);crowd=1-.85*ss(.16,.34,bl(np.maximum(idl,small),7));mid=mid*crowd;thin=line(fold,1.0,.55)*.9*(.35+.65*crowd);idf=ss(.45,.75,bl(mv(idl),.7))*.75*(1-crowd);mid=np.maximum(mid,idf)
    K=np.maximum.reduce([big,mid*ss(.1,.5,near),thin])
    # grain and pattern, inked with a fine nib wherever the paint itself has a line
    al=np.log(A@np.array([.3,.59,.11],'f4')+.03);dog=bl(al,1.3)-bl(al,4.2);loc=np.sqrt(bl(dog**2,24))+.02;gr=ss(.95,1.75,-dog/loc)*ss(.022,.055,loc);gr=gr*(~glass)*(1-em);_,lb,sx,_=cv2.connectedComponentsWithStats((gr>.35).astype('u1'),connectivity=8);ln_=np.maximum(sx[:,2],sx[:,3]);gr=gr*np.maximum(lb==0,ln_[lb]>h/170);K=np.maximum(K,gr*(.95 if os.environ.get('FLAT') else .80-.35*ss(.55,.95,I)))
    # hatching: planes in space cut every surface, so the strokes wrap round legs, cushions and folds
    Nb=np.stack([bl(N[...,i],3) for i in range(3)],-1);fl=np.abs(Nb[...,2])>.75;Pn=P+np.stack([bl(rng.standard_normal((h,w)),9)*.03 for _ in range(3)],-1)
    c1=np.where(fl,(P[...,0]*.55+P[...,1]*.83),P[...,2]*.94+(P[...,0]+P[...,1])*.30);c2=np.where(fl,(P[...,0]*.83-P[...,1]*.55),P[...,2]*.45-(P[...,0]-P[...,1])*.88)
    def hatch(c,cov,seed):
        px=Z/1500*1.0;sp=2.0**np.round(np.log2((px*S*4.0).clip(1e-4)));ph=c/sp+nz2(14)*.10;tr=np.abs(ph%1-.5)*2;id2=np.floor(ph);j=np.sin(id2*12.9898+seed)*43758.5453;j=(j-np.floor(j))-.5;return ss(-.16,.16,cov*(1+.7*j)+nz2(7)*.05-tr-.12)*ss(.04,.16,cov)
    dk=1-I;view=bl((bl(eraw,1)>.0008).astype('f4'),1.5);hv=(1-em)*(1-hero)*(~glass)*(1-view.clip(0,1));H1=hatch(c1,1.0*ss(.56,1.0,dk)-.05,1)*hv;H2=hatch(c2,.9*ss(.80,1.02,dk)-.05,5)*hv;blk=ss(.955,.99,dk+fe*.6)*hv
    K=np.maximum.reduce([K,H1*.78,H2*.72,blk*.92])
    K=K*(1-bl(cv2.dilate(tx,np.ones((3,3))),.6).clip(0,1))
    # white pen on the brightest edges
    cv_=bl((Nb@np.array([-.4,-.35,.85],'f4')),1)-bl((Nb@np.array([-.4,-.35,.85],'f4')),7);hl=ss(.10,.24,cv_)*ss(.45,.75,I)*(1-em)*(0 if os.environ.get('FLAT') else 1);O=O+(1-O)*(hl*.45)[...,None]*np.array([1,.93,.78])
    K=K*(1-em*.85);O=O*(1-K[...,None])+np.minimum(ink,O*.5)*K[...,None]
    O=O*(1+nz2(1.6)*.018)[...,None];O=cv2.resize(O.clip(0,1).astype('f4'),(OW:=min(w//S,1100 if h>w else w//S),round(OW*h/w)),interpolation=cv2.INTER_AREA);cv2.imwrite(out,(O[...,::-1]*255).astype('u1'),[1,93])
if __name__=='__main__':
    import os;R=os.path.dirname(os.path.abspath(__file__));os.makedirs(R+'/i2',exist_ok=True)
    for a in sys.argv[1:]:
        n,_,e=a.partition('=');go(f'{R}/x/{n}',f'{R}/i2/{n}{os.environ.get("SUF","")}.jpg',float(e or 0))
