# pen and ink over painted colour: contours by importance, grain as pen lines, hatching that follows each surface, feathered blacks
import cv2,numpy as np,sys,OpenEXR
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
    t=I+fe*(.5);steps=np.array([.20,.42,.64,.84]);q=sum(ss(s-.022,s+.022,t) for s in steps)/4;tone=.36*I+.64*q
    base=T/(L[...,None]+.05);V=.13+1.02*(L*.55+tone*.45*(.35+.65*L/ (bl(L,30)+.12)).clip(.4,1.5));O=(base*V[...,None]).clip(0,1);g0=O.mean(2,keepdims=True);O=(g0+(O-g0)*1.18).clip(0,1);O=O*(1-hero[...,None])+hero[...,None]*(T*1.12+.05).clip(0,1)
    fk=bl(((ob>6000)&(ob<8000)).astype('f4'),.6)[...,None];O=O*(1-fk)+fk*(A**(1/2.2)*(.86+.18*I[...,None])).clip(0,1)
    tk=bl(tx,.8)[...,None];O=O*(1-tk)+tk*(A**(1/2.2)*(.72+.28*I[...,None]))
    # the inker's rest: on walls and floors the pattern is drawn in patches, thick near shadows and edges, and left out in the light
    u0,i0=np.unique(id_,return_inverse=True);i0=i0.reshape(h,w);a0=np.bincount(i0.ravel())/(h*w);wide=(a0[i0]>.045)&(tx<.5)&(hero<.5)&(~glass)
    wide=cv2.erode(wide.astype('u1'),np.ones((9,9)));wide=bl(wide,3)
    sh=bl(1-I,40);want=nz2(110)*.34+nz2(34)*.12-sh*1.5
    h4,w4=h//4,w//4;q4=cv2.resize((T.clip(0,1)*255).astype('u1'),(w4,h4),interpolation=cv2.INTER_AREA);md4=cv2.medianBlur(q4,21).astype('f4');lum=lambda a:a.astype('f4')@np.array([.3,.59,.11],'f4')
    # whole bricks only: each one is drawn or left out, never half
    jt=(lum(md4)-lum(q4)>255*.022)|(lum(q4)-lum(md4)>255*.16);w4_=cv2.resize(wide,(w4,h4))>.5;_,lb4=cv2.connectedComponents(((~jt)&w4_).astype('u1'),connectivity=4);wn4=cv2.resize(want,(w4,h4),interpolation=cv2.INTER_AREA)
    ct=np.bincount(lb4.ravel());mn=np.bincount(lb4.ravel(),wn4.ravel())/np.maximum(ct,1);bk=(ct>=60)&(ct<h4*w4*.02);bk[0]=False;keep=(mn<(np.quantile(mn[bk],.60) if bk.sum()>30 else 9))|(ct<12);keep[0]=False
    kp=keep[lb4]|((ct[lb4]>h4*w4*.02)&(lb4>0));kp=cv2.dilate(kp.astype('u1'),np.ones((5,5)));gap=(1-kp)*w4_;gap=bl(cv2.resize(gap.astype('f4'),(w,h),interpolation=cv2.INTER_LINEAR),1.5);gap=ss(.4,.6,gap)
    pn=((~jt)&w4_).astype('f4');fl_=bl(q4*pn[...,None],16)/(bl(pn,16)[...,None]+1e-3);md=cv2.resize(fl_,(w,h),interpolation=cv2.INTER_CUBIC)/255.;g_=gap[...,None]
    ratio=(bl(O.mean(2),34)/(bl(md.mean(2),34)+.02)*1.06).clip(.6,1.6)[...,None];O=O*(1-g_)+(md*ratio).clip(0,1)*g_
    # contours
    def jump(f,r=1):
        o=np.zeros((h,w),'f4')
        for dx,dy in((r,0),(0,r),(r,r),(r,-r)):
            k=np.roll(f,(dy,dx),(0,1));o=np.maximum(o,np.abs(f-k) if f.ndim==2 else 1-(f*k).sum(2))
        o[:4]=0;o[:,:4]=0;o[-4:]=0;o[:,-4:]=0;return o
    zz=Z.copy();zz[zz>1e3]=1e3;depth=(jump(zz)/np.minimum(zz,np.roll(zz,1,0)).clip(.2));sil=ss(.05,.14,depth);small=ss(.010,.03,depth);idl=(jump(id_)>0).astype('f4');fold=ss(.12,.45,jump(N,2))*(1-hero)+hero*ss(.02,.10,jump(N,2))
    dks=bl(1-I,5);press=(1+.30*nz2(26)+.22*nz2(80)).clip(.40,1.9)*(.72+.75*dks);wx,wy=nz2(20)*.9+nz2(75)*2.0,nz2(21)*.9+nz2(76)*2.0;yy,xx=np.mgrid[0:h,0:w].astype('f4');mv=lambda f:cv2.remap(f.astype('f4'),xx+wx,yy+wy,1,borderMode=cv2.BORDER_REFLECT)
    near=(1.55-.42*np.log2(zz.clip(1,8))).clip(.35,1.5)
    def line(m,r,th=.5):return ss(th-.18,th+.18,bl(mv(m),r)*r*2.6*press)
    u_,iv=np.unique(ob,return_inverse=True);iv=iv.reshape(h,w);ar=np.bincount(iv.ravel());sm=(1-ss(.0015,.012,ar/(h*w)))[iv];sm=np.where(ob>0,sm,0).astype('f4');sm=cv2.dilate(sm,np.ones((7,7)));hw=np.maximum.reduce([hero,bl(hero,3)*1.6,bl(sm,2)]).clip(0,1);big=line(sil,3.0,.42)*(1-hw)+line(sil,1.5,.5)*hw;mid=line(np.maximum(small,idl),1.5,.50);crowd=1-.85*ss(.16,.34,bl(np.maximum(idl,small),7));mid=mid*crowd;thin=line(fold,1.0,.55)*.9*(.35+.65*crowd);idf=ss(.45,.75,bl(mv(idl),.7))*.75*(1-crowd);mid=np.maximum(mid,idf)
    heavy=line(sil,6.4,.38)*ss(.45,.80,dks+nz2(40)*.06)*(1-hw);K=np.maximum.reduce([big,heavy,mid*ss(.1,.5,near)*(1-gap),thin*(1-gap)])
    # grain and pattern, inked with a fine nib wherever the paint itself has a line
    al=np.log(A@np.array([.3,.59,.11],'f4')+.03);dog=bl(al,1.3)-bl(al,4.2);loc=np.sqrt(bl(dog**2,24))+.02;gr=ss(.95,1.75,-dog/loc)*ss(.022,.055,loc);gr=gr*(~glass)*(1-em);_,lb,sx,_=cv2.connectedComponentsWithStats((gr>.35).astype('u1'),connectivity=8);ln_=np.maximum(sx[:,2],sx[:,3]);gr=gr*np.maximum(lb==0,ln_[lb]>h/170);K=np.maximum(K,gr*(.80-.35*ss(.55,.95,I))*(1-gap))
    # hatching: planes in space cut every surface, so the strokes wrap round legs, cushions and folds
    Nb=np.stack([bl(N[...,i],3) for i in range(3)],-1);fl=np.abs(Nb[...,2])>.75;Pn=P+np.stack([bl(rng.standard_normal((h,w)),9)*.03 for _ in range(3)],-1)
    c1=np.where(fl,(P[...,0]*.55+P[...,1]*.83),P[...,2]*.94+(P[...,0]+P[...,1])*.30);c2=np.where(fl,(P[...,0]*.83-P[...,1]*.55),P[...,2]*.45-(P[...,0]-P[...,1])*.88)
    def hatch(c,cov,seed):
        px=Z/1500*1.0;sp=2.0**np.round(np.log2((px*S*4.0).clip(1e-4)));ph=c/sp+nz2(14)*.10;tr=np.abs(ph%1-.5)*2;id2=np.floor(ph);j=np.sin(id2*12.9898+seed)*43758.5453;j=(j-np.floor(j))-.5;return ss(-.16,.16,cov*(1+.7*j)+nz2(7)*.05-tr-.12)*ss(.04,.16,cov)
    dk=1-I;view=bl((bl(eraw,1)>.0008).astype('f4'),1.5);hv=(1-em)*(1-hero)*(~glass)*(1-view.clip(0,1));H1=hatch(c1,1.0*ss(np.where(fl,.56,.48),np.where(fl,1.0,.98),dk+nz2(60)*.05*(~fl))-.05,1)*hv;H2=hatch(c2,.9*ss(.80,1.02,dk)-.05,5)*hv;blk=ss(np.where(fl,.955,.915),np.where(fl,.99,.955),dk+fe*np.where(fl,.6,.9))*hv
    if os.path.basename(out)[:3] in('k17',):H1=H1*0;H2=H2*0 # things laid flat on cloth: a plain painted shadow, no stray strokes
    K=np.maximum.reduce([K,H1*.78,H2*.72,blk*.92])
    # lettering: no contour round it, and one clean flat colour inside smooth edges
    K=K*(1-bl(cv2.dilate(tx,np.ones((9,9))),1.0).clip(0,1))
    if tx.any():
        big_=bl(tx,4)+1e-4;col=np.stack([bl(O[...,i]*tx,4)/big_ for i in range(3)],-1);out_=1-cv2.dilate(tx,np.ones((5,5)));bo=bl(out_,6)+1e-4;pap=np.stack([bl(O[...,i]*out_,6)/bo for i in range(3)],-1)
        ring_=ss(.02,.25,bl(cv2.dilate(tx,np.ones((7,7))),1))*(1-view.clip(0,1));m_=ss(.36,.60,bl(tx,1.3));O=O*(1-ring_[...,None])+pap*ring_[...,None];O=O*(1-m_[...,None])+col*m_[...,None]
    # white pen on the brightest edges
    cv_=bl((Nb@np.array([-.4,-.35,.85],'f4')),1)-bl((Nb@np.array([-.4,-.35,.85],'f4')),7);hl=ss(.10,.24,cv_)*ss(.45,.75,I)*(1-em);O=O+(1-O)*(hl*.45)[...,None]*np.array([1,.93,.78])
    K=K*(1-em*.85);O=O*(1-K[...,None])+np.minimum(ink,O*.5)*K[...,None]
    O=O*(1+nz2(1.6)*.018)[...,None];O=cv2.resize(O.clip(0,1).astype('f4'),(OW:=min(w//S,1600 if h>w else w//S),round(OW*h/w)),interpolation=cv2.INTER_AREA);cv2.imwrite(out,(O[...,::-1]*255).astype('u1'),[1,93])
if __name__=='__main__':
    import os;R=os.path.dirname(os.path.abspath(__file__));os.makedirs(R+'/i3',exist_ok=True)
    for a in sys.argv[1:]:
        n,_,e=a.partition('=');go(f'{R}/x/{n}',f'{R}/i3/{n}.jpg',float(e or 0))
