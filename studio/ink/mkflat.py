"""Drawn flat pieces: the four table tops (they repeat without a seam), the red paint that hides words, the paper of dialogs."""
import numpy as np,cv2;from PIL import Image,ImageDraw,ImageFilter
S=800;Z=2;T=S*Z
def rep(a,s):return cv2.GaussianBlur(np.tile(a,(3,3)),(0,0),s)[a.shape[0]:2*a.shape[0],a.shape[1]:2*a.shape[1]]
def noise(r,s):n=rep(r.standard_normal((T//4,T//4)).astype('f4'),s);n/=n.std();return cv2.resize(n,(T,T))
def wood(n,cols,line,seed,rows=4):
    r=np.random.default_rng(seed);h=T//rows;P=Image.new('RGB',(T,T));D=ImageDraw.Draw(P);x_=np.arange(0,T+1,10)
    for k in range(rows):
        y0=k*h;j=int(r.uniform(.1,.9)*T);a=b=j
        for (u,v),c in(((a,a+T),cols[k%len(cols)]),):
            for o in(0,-T):D.rectangle((u+o,y0,v+o,y0+h),fill=c)
        for i in range(26):
            y=y0+r.uniform(10,h-10);x0=r.uniform(0,T);L=r.uniform(60,700);p=r.uniform(0,6.28);w=int(r.choice([2,2,3,4]))
            if min(abs(x0-a),abs(x0-b))<20:continue
            e=x0+L
            for q in(a,b,a+T,b+T):
                if x0<q<e:e=q-14
            for o in(0,-T):D.line([(x+o,y+3*np.sin(x/T*6.283*2+p)) for x in np.arange(x0,e,12)],fill=line,width=w)
        for q in(a,b):D.line((q,y0,q,y0+h),fill=line,width=7);[D.ellipse((q+s*18-4,y0+t-4,q+s*18+4,y0+t+4),fill=line) for s in(-1,1) for t in(26,h-26)]
        D.line([(x,y0+2*np.sin(x/T*6.283*3+k)) for x in x_],fill=line,width=9)
        if k==0:D.line([(x,T+2*np.sin(x/T*6.283*3)) for x in x_],fill=line,width=9)
    fin(P,n,r)
def cloth(n,c,dk,lt,seed,step=100):
    r=np.random.default_rng(seed);P=Image.new('RGB',(T,T),c);D=ImageDraw.Draw(P)
    for i in range(0,T//step):
        for j in range(0,T//step):
            x,y=(i+.5)*step,(j+.5)*step
            if (i+j)%2:D.rectangle((x-6,y-6,x+6,y+6),fill=lt)
    for i in range(150):
        x,y=r.uniform(0,T,2);m=int(r.integers(4,11))
        for k in range(m):
            for ox in(0,-T):
                for oy in(0,-T):D.line((x+k*11+ox,y+k*2+oy,x+k*11+44+ox,y+k*2-26+oy),fill=dk,width=2)
    fin(P,n,r)
def fin(P,n,r):
    I=np.asarray(P).astype('f4')*(1+noise(r,30)*.025+noise(r,2)*.02)[...,None];Image.fromarray(I.clip(0,255).astype('u1')).resize((S,S),3).save(f'fl/{n}.jpg',quality=88)
import os;os.makedirs('fl',exist_ok=True)
wood('zp',rows=5,cols=[(92,60,38),(84,53,33),(98,65,41),(88,57,36)],line=(38,24,20),seed=1);wood('zm',rows=5,cols=[(78,44,36),(70,38,32),(84,49,39),(74,41,34)],line=(30,17,18),seed=2)
cloth('zt',(30,52,98),(20,35,70),(92,112,148),3);cloth('zl',(32,88,68),(20,62,48),(82,130,104),4)
def daub(n,seed,W=1000,H=250):
    """a broad brush of red paint: ragged ends, a few dry streaks"""
    r=np.random.default_rng(seed);A=Image.new('L',(W,H),0);D=ImageDraw.Draw(A)
    for k in range(5):
        y=36+k*(H-72)/4;x0=r.uniform(66,92);x1=W-r.uniform(66,92);pts=[(x,y+7*np.sin(x/140+k)+r.uniform(-2,2)) for x in np.linspace(x0,x1,40)];D.line(pts,fill=255,width=58,joint='curve')
        for e in(0,1):
            for q in range(6):yy=y-26+q*10;L=r.uniform(4,34);D.line(((x0-L if not e else x1),yy,(x0 if not e else x1+L),yy),fill=255,width=9)
    A=A.filter(ImageFilter.GaussianBlur(5)).point(lambda v:255 if v>125 else 0);B=A.filter(ImageFilter.MaxFilter(9));o=Image.new('RGBA',(W+20,H+20),(0,0,0,0));o.paste((58,12,18,255),(10,10),B);o.paste((186,44,38,255),(10,10),A);s=Image.new('RGBA',o.size,(0,0,0,0));d=ImageDraw.Draw(s)
    for i in range(34):x=r.uniform(40,W-260);y=r.uniform(24,H-24);L=r.uniform(60,240);d.line([(x+t*L+10,y+5*np.sin((x+t*L)/140)+10) for t in np.linspace(0,1,10)],fill=((146,28,28,255) if i%3 else (214,78,64,255)),width=int(r.choice([3,4,6])))
    m=Image.new('L',o.size,0);m.paste(A.filter(ImageFilter.MinFilter(7)),(10,10));o.paste(s,(0,0),Image.composite(s.getchannel('A'),Image.new('L',o.size,0),m));o.resize((o.width*7//10,o.height*7//10),3).save(f'fl/{n}.png',optimize=True)
daub('daub',5)
def scribble(n,seed,W=1000,H=330):
    """a red pencil going back and forth over something, by hand"""
    r=np.random.default_rng(seed);o=Image.new('RGBA',(W,H),(0,0,0,0));D=ImageDraw.Draw(o)
    for pas,(c,w,st) in enumerate((((150,22,26,255),30,21),((196,42,40,255),17,17),((226,88,72,255),7,23))):
        P=[];x=46+pas*7;k=0
        while x<W-60:
            y=(46 if k%2 else H-46)+r.uniform(-26,26);P.append((x+(26 if k%2 else -4)+r.uniform(-5,5),y));x+=st+r.uniform(-4,4);k+=1
        Q=[]
        for (a,b),(e,f) in zip(P,P[1:]):Q+=[(a+(e-a)*t+4*np.sin(t*3.14),b+(f-b)*t) for t in np.linspace(0,1,9)]
        D.line(Q,fill=c,width=w,joint='curve')
        for q in P:D.ellipse((q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2),fill=c)
    o.resize((W*7//10,H*7//10),3).save(f'fl/{n}.png',optimize=True)
scribble('scrib',7)
