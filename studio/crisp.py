# clean drawn textures: parquet with sharp boards, green office paper
import numpy as np,cv2,os
r=np.random.default_rng(2);os.makedirs('t/par2',exist_ok=True);os.makedirs('t/wpG',exist_ok=True)
S=2048;u=S//16;I=np.zeros((S,S,3),'f4');G=np.zeros((S,S),'f4')
boards={}
for y in range(16):
    for x in range(16):
        k=(x-y)%8;hor=k<4;a=k if hor else 7-k;key=(hor,(x-a)%16,y) if hor else (hor,x,(y-a)%16)
        if key not in boards:n=r.random((7,2) if hor else (2,7)).astype('f4');boards[key]=(r.uniform(.72,1.12),cv2.resize(n,(4*u,u) if hor else (u,4*u),interpolation=cv2.INTER_CUBIC))
        v,g=boards[key];g=g[:,a*u:(a+1)*u] if hor else g[a*u:(a+1)*u];b=np.array([.20,.35,.52])*v*(.84+.32*g)[...,None];d=(.03,.05,.08)
        if hor:b[:4]=b[-4:]=d
        else:b[:,:4]=b[:,-4:]=d
        if a==0:
            if hor:b[:,:7]=d
            else:b[:7]=d
        I[y*u:y*u+u,x*u:x*u+u]=b
cv2.imwrite('t/par2/diff.jpg',(I*255).clip(0,255).astype('u1'))
p=cv2.imread('t/wpL/diff.jpg').astype('f4')/255;l=p.mean(2);t=((l-np.percentile(l,20))/(np.percentile(l,99)-np.percentile(l,20))).clip(0,1)[...,None];b=np.array([.24,.30,.13])*(.9+.0*t);o=b*(1-t)+np.array([.42,.66,.80])*t;cv2.imwrite('t/wpG/diff.jpg',(o*255).astype('u1'))
for a,b in(('wpM','wpM2'),('wpG','wpG2')):
    os.makedirs(f't/{b}',exist_ok=True);cv2.imwrite(f't/{b}/diff.jpg',cv2.rotate(cv2.imread(f't/{a}/diff.jpg'),cv2.ROTATE_90_CLOCKWISE),[1,95])
os.makedirs('t/planks',exist_ok=True);S=2048;I=np.zeros((S,S,3),'f4');n=9;bh=S/n
for i in range(n):
    y0,y1=round(i*bh),round((i+1)*bh);cut=r.integers(0,S)
    for (x0,x1) in((cut,cut+S*5//9),(cut+S*5//9,cut+S)):
        w=x1-x0;hh=y1-y0;g=cv2.resize(r.random((9,3)).astype('f4'),(w,hh),interpolation=cv2.INTER_CUBIC);yy=np.arange(hh)[:,None]+14*np.sin(np.arange(w)[None]/w*6+r.uniform(0,6));lines=(np.abs(((yy+g*50)%46)-23)<1.6)
        b=np.array([.17,.27,.42])*r.uniform(.75,1.15)*(.85+.3*g)[...,None];b=np.where(lines[...,None],b*.72,b);b[:4]=b[-4:]=(.03,.04,.07);b[:,:6]=(.03,.04,.07);I[np.ix_(np.arange(y0,y1),np.arange(x0,x1)%S)]=b
cv2.imwrite('t/planks/diff.jpg',(I*255).clip(0,255).astype('u1'))
from PIL import Image,ImageDraw
import math
# deco carpet: fans in rows, for the train
S=1024;im=Image.new('RGB',(S,S),(120,22,34));d=ImageDraw.Draw(im);q=S//4
for row in range(-1,9):
    for col in range(-1,6):
        cx=col*q+(q//2 if row%2 else 0);cy=row*q//2+q//2
        for k,(R,c) in enumerate(((q//2,(214,160,84)),(q//2-9,(120,22,34)),(q//2-34,(214,160,84)),(q//2-42,(28,42,84)),(q//2-78,(214,160,84)),(q//2-84,(120,22,34)))):d.pieslice((cx-R,cy-R,cx+R,cy+R),180,360,fill=c)
        for a in range(0,181,30):d.line((cx+30*math.cos(math.radians(a)),cy-30*math.sin(math.radians(a)),cx+(q//2-42)*math.cos(math.radians(a)),cy-(q//2-42)*math.sin(math.radians(a))),fill=(214,160,84),width=5)
os.makedirs('t/deco',exist_ok=True);im.rotate(90).save('t/deco/diff.jpg',quality=95)
# calm polished veneer with clean grain
m=cv2.imread('t/rosewood_veneer1/diff.jpg').reshape(-1,3).mean(0)/255;S=1024;y,x=np.mgrid[0:S,0:S].astype('f4');wv=30*np.sin(x/S*2*np.pi)+14*np.sin(x/S*4*np.pi+1)
g=np.sin((y+wv)*2*np.pi/S*24)+.6*np.sin((y+wv*1.4)*2*np.pi/S*61);f=1-.30*(np.abs(g)<.12)+.05*np.sin((y+wv)*2*np.pi/S*7);I=np.clip(m[None,None]*1.05*f[...,None],0,1);os.makedirs('t/rosy',exist_ok=True);cv2.imwrite('t/rosy/diff.jpg',(I*255).astype('u1'))
l=cv2.cvtColor(cv2.imread('t/rough_linen/diff.jpg'),cv2.COLOR_BGR2GRAY).astype('f4')/255;l=l/l.mean()*.80;os.makedirs('t/linen2',exist_ok=True);l=np.clip(.80+(l-.80)*.5,0,1);cv2.imwrite('t/linen2/diff.jpg',(np.stack([l*.95,l*.99,l],-1)*255).astype('u1'))
# plaid travel blanket and inlaid table top
S=1024;I=np.ones((S,S,3),'f4')*np.array([.36,.17,.12]);y,x=np.mgrid[0:S,0:S]
def band(c,w,p,col,al):
    global I
    m=(((c+w//2)%p)<w).astype('f4')[...,None]*al;I=I*(1-m)+np.array(col)*m
for c in(x,y):band(c,120,512,(.62,.40,.22),.55);band(c,18,512,(.55,.82,.95),.8);band(c+256,44,512,(.16,.12,.50),.65);band(c+170,10,512,(.55,.82,.95),.5)
I*=(1+.05*np.where(((x+y)//4)%2,1,-1))[...,None];os.makedirs('t/plaid',exist_ok=True);cv2.imwrite('t/plaid/diff.jpg',(I*255).clip(0,255).astype('u1'))
b=cv2.imread('t/rosy/diff.jpg').astype('f4')/255;b=b*1.15;br=np.array([.30,.62,.86]);t=S
for k,(o,w) in enumerate(((70,14),(104,5))):
    m=np.zeros((S,S),'f4');cv2.rectangle(m,(o,o),(S-o,S-o),1,w);b=np.where(m[...,None]>0,br,b)
m=np.zeros((S,S),'f4')
for q in((70,70),(S-70,70),(70,S-70),(S-70,S-70)):
    for R in(150,120):cv2.circle(m,q,R,1,6)
b=np.where((m*((x>70)&(x<S-70)&(y>70)&(y<S-70)))[...,None]>0,br,b);os.makedirs('t/inlay',exist_ok=True);cv2.imwrite('t/inlay/diff.jpg',(b*255).clip(0,255).astype('u1'))
S=1024;r=np.random.default_rng(8);I=np.ones((S,S,3),'f4')*np.array([.20,.27,.12]);g=cv2.GaussianBlur(r.standard_normal((S,S)).astype('f4'),(0,0),3);I*=(1+g/g.std()*.04)[...,None]
for o,w in((90,12),(120,4)):cv2.rectangle(I,(o,o),(S-o,S-o),(.32,.64,.84),w)
I[:50]=I[-50:]=I[:,:50]=I[:,-50:]=(.09,.13,.24);os.makedirs('t/baize',exist_ok=True);cv2.imwrite('t/baize/diff.jpg',(I*255).clip(0,255).astype('u1'))
for n in('baize','inlay'):
    I=cv2.imread(f't/{n}/diff.jpg');cv2.imwrite(f't/{n}/diff.jpg',np.roll(I,(I.shape[0]//2,I.shape[1]//2),(0,1)),[1,95])
# designed surfaces: star cloth, inlaid sunburst wood, Victorian tiles, clean bricks
from PIL import Image,ImageDraw,ImageFilter
def save(im,n):os.makedirs(f't/{n}',exist_ok=True);im.save(f't/{n}/diff.jpg',quality=95)
def star(d,x,y,R,r_,n,c,a0=0):d.polygon([(x+(R if i%2==0 else r_)*math.cos(a0+math.pi*i/n),y+(R if i%2==0 else r_)*math.sin(a0+math.pi*i/n)) for i in range(2*n)],fill=c)
def cloth_(n,bg,a,b):
    S=1024;im=Image.new('RGB',(S,S),bg);d=ImageDraw.Draw(im);q=S//4
    for i in range(-1,5):
        for j in range(-1,9):
            x=i*q+(q//2 if j%2 else 0)+q//4;y=j*q//2+q//4;star(d,x,y,30,11,4,a,math.pi/4*0);d.ellipse((x+q//2-5,y-5,x+q//2+5,y+5),fill=b)
    save(im,n)
cloth_('starred',(142,34,44),(232,178,92),(200,120,80));cloth_('starblue',(30,72,92),(232,190,110),(110,160,160))
S=1024;im=Image.new('RGB',(S,S),(122,72,46));d=ImageDraw.Draw(im);c=S//2
for i in range(24):d.polygon([(c,c),(c+900*math.cos(i*math.pi/12),c+900*math.sin(i*math.pi/12)),(c+900*math.cos((i+1)*math.pi/12),c+900*math.sin((i+1)*math.pi/12))],fill=((146,88,54) if i%2 else (112,62,42)))
for R,w,cc in((330,10,(222,170,96)),(350,4,(222,170,96)),(120,8,(222,170,96))):d.ellipse((c-R,c-R,c+R,c+R),outline=cc,width=w)
star(d,c,c,112,40,8,(222,170,96));d.rectangle((0,0,S-1,S-1),outline=(222,170,96),width=10);save(im,'sunburst')
def tiles(n,A,B,Cc,D_,g):
    S=1024;q=S//4;im=Image.new('RGB',(S,S),A);d=ImageDraw.Draw(im)
    for i in range(4):
        for j in range(4):
            x,y=i*q,j*q;d.rectangle((x,y,x+q,y+q),fill=A if (i+j)%2 else B);cx,cy=x+q//2,y+q//2;h=q//2-26
            d.polygon([(cx-h,cy),(cx,cy-h),(cx+h,cy),(cx,cy+h)],fill=Cc);k=h//2;d.rectangle((cx-k,cy-k,cx+k,cy+k),fill=D_);star(d,cx,cy,k-8,k//3,4,A)
    for i in range(5):d.line((i*q,0,i*q,S),fill=g,width=8);d.line((0,i*q,S,i*q),fill=g,width=8)
    save(im,n)
tiles('tilesL',(222,206,168),(62,104,92),(176,84,52),(38,60,58),(30,36,36))
S=1024;im=Image.new('RGB',(S,S),(52,34,32));d=ImageDraw.Draw(im);rr=np.random.default_rng(12);h=S//14
for j in range(14):
    for i in range(-1,7):
        x=i*S//6+(S//12 if j%2 else 0);k=float(rr.uniform(.86,1.1)) if i<6 and i>=0 else 1;c_=tuple(int(v*k) for v in(134,72,58));d.rounded_rectangle((x+5,j*h+5,x+S//6-5,j*h+h-5),7,fill=c_)
save(im.rotate(90),'brick2')
S=1024;im=Image.new('RGB',(S,S),(104,116,112));d=ImageDraw.Draw(im);d.rectangle((0,0,S,S),fill=(92,108,106));save(im,'iron')
I=cv2.imread('t/sunburst/diff.jpg');cv2.imwrite('t/sunburst/diff.jpg',np.roll(I,(I.shape[0]//2,I.shape[1]//2),(0,1)),[1,95])
