"""the sleeping car's own cloths: navy striped wall cloth, red carpet with a plain lozenge lattice"""
import cv2,numpy as np;from PIL import Image,ImageDraw,ImageFilter
S=1024;r=np.random.default_rng(8);x=np.arange(S)%256;I=np.ones((S,S,3))*np.array((66,26,9));I[:,x>=128]=(55,20,7)
for q in(124,252):I[:,(x>=q)&(x<q+6)]=(52,96,120)
g=cv2.GaussianBlur(r.standard_normal((S,S)),(0,0),2);I*=(1+g/g.std()*.02)[...,None];cv2.imwrite('t/wpN/diff.jpg',I.transpose(1,0,2).clip(0,255).astype('u1'),[1,95])
def carpet(f,w,d,cell,px):
    W,H=int(w*px),int(d*px);P=Image.new('RGB',(W,H),(68,9,19));D=ImageDraw.Draw(P);c=cell*px;b=.17*px
    nx=max(1,round((W-2*b)/c));cx=(W-2*b)/nx;ny=round((H-2*b)/c);cy=(H-2*b)/ny
    lz=lambda x,y,a,fl:D.polygon([(x-a,y),(x,y-a),(x+a,y),(x,y+a)],fill=fl)
    for i in range(nx):
        for j in range(ny):
            x,y=b+(i+.5)*cx,b+(j+.5)*cy
            D.polygon([(x-cx/2,y),(x,y-cy/2),(x+cx/2,y),(x,y+cy/2)],fill=((74,10,20),(64,8,18))[(i+j)%2]);D.line([(x-cx/2,y),(x,y-cy/2),(x+cx/2,y),(x,y+cy/2),(x-cx/2,y)],fill=(34,4,14),width=int(px*.009));lz(x,y,c*.13,(150,100,44));lz(x,y,c*.07,(68,9,19))
    for k,(o,t,fl) in enumerate(((0,.17,(12,18,40)),(.012,.012,(150,100,44)),(.145,.012,(150,100,44)))):
        o*=px;t*=px;D.rectangle((o,o,W-o,o+t),fill=fl);D.rectangle((o,H-o-t,W-o,H-o),fill=fl);D.rectangle((o,o,o+t,H-o),fill=fl);D.rectangle((W-o-t,o,W-o,H-o),fill=fl)
    s=.13*px;m=.085*px
    for n,L in((int((W-2*m)/s),W),(int((H-2*m)/s),H)):
        for i in range(n+1):
            p=m+i*(L-2*m)/n
            for q in(m,(H if L==W else W)-m):lz(*((p,q) if L==W else (q,p)),px*.034,(150,100,44))
    n=np.asarray(P).astype('f4');z=cv2.resize(r.standard_normal((H//40+2,W//40+2)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);n*=(1+.05*z)[...,None];Image.fromarray(n.clip(0,255).astype('u1')).save(f)
carpet('carpC.png',2.3,2.8,.165,640);carpet('carpH.png',1.5,8.4,.165,400)

Image.fromarray((np.asarray(Image.open('carpC.png')).astype('f4')*.55).astype('u1')).save('carpD.png')
a=np.asarray(Image.open('carpC.png')).astype('f4');red=(a[...,1]<a[...,0]*.45)[...,None];Image.fromarray(np.where(red,a*np.array([.52,.17,.17]),a*.45).astype('u1')).save('carpE.png')
