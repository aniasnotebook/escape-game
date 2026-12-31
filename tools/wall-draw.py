import math,random
random.seed(4)
# paper: one repeat of a 1920s pattern, 300 x 420, drawn nine times so the edges meet
def fan(x,y,s,up=1):
    P=lambda a,r:(x+math.sin(math.radians(a))*r*s,y-up*math.cos(math.radians(a))*r*s);o='';A=[-60,-36,-12,12,36,60]
    for a,b in zip(A,A[1:]):  # five ribs of a folded fan, rounded at the edge
        (x1,y1),(x2,y2),(cx,cy)=P(a,40),P(b,40),P((a+b)/2,53)
        o+=f'<path d="M{x} {y}L{x1} {y1}Q{cx} {cy} {x2} {y2}Z" fill="#3a6e60" stroke="#b99b58" stroke-width="1.9" stroke-linejoin="round"/>'
        (x1,y1),(x2,y2),(cx,cy)=P(a+5,33),P(b-5,33),P((a+b)/2,41);o+=f'<path d="M{x1} {y1}Q{cx} {cy} {x2} {y2}" fill="none" stroke="#b99b58" stroke-width="1.1"/>'
    (x1,y1),(x2,y2),(cx,cy)=P(-60,15),P(60,15),P(0,24)
    return o+f'<path d="M{x} {y}L{x1} {y1}Q{cx} {cy} {x2} {y2}Z" fill="#b99b58"/><path d="M{x} {y+up*7*s}l{4.5*s} {up*8*s}l{-4.5*s} {up*8*s}l{-4.5*s} {-up*8*s}z" fill="#b99b58"/>'
def og(cx,cy):  # one pointed oval of the lattice, a double gold line
    o=''
    for k,w,c in((0,2.8,'#b99b58'),(9,1.2,'#8f7f4c')):
        W,H=150-k,210-k*1.5
        for s in(-1,1):o+=f'<path d="M{cx} {cy-H}C{cx+s*18} {cy-H*.62} {cx+s*W} {cy-H*.5} {cx+s*W} {cy}C{cx+s*W} {cy+H*.5} {cx+s*18} {cy+H*.62} {cx} {cy+H}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    return o
T=''
for i in range(-1,4):
    for j in range(-1,4):
        for x,y in((i*300+150,j*420+210),(i*300,j*420)):
            T+=og(x,y)+fan(x,y+4,1.35)+fan(x,y+66,.62,-1)
            T+=f'<circle cx="{x}" cy="{y-210}" r="6" fill="#b99b58"/>'
open('a.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1260"><rect width="900" height="1260" fill="#2c5d51"/>{T}</svg>')
# panelling: one repeat 520 x 460
W,H=520,460
def strokes(x0,y0,x1,y1,n,vert=1,c='#3a1c10'):
    o=''
    for _ in range(n):
        l=random.uniform(14,120);w=random.uniform(.6,2);op=random.uniform(.25,.75)
        if vert:
            x=random.uniform(x0,x1);y=random.uniform(y0,y1-10);y2=min(y1,y+l);d=f'M{x} {y}Q{x+random.uniform(-3,3)} {(y+y2)/2} {x+random.uniform(-2,2)} {y2}'
        else:
            y=random.uniform(y0,y1);x=random.uniform(x0,x1);x2=x+l;d=f'M{x} {y}Q{(x+x2)/2} {y+random.uniform(-2,2)} {x2} {y}'
        o+=f'<path d="{d}" stroke="{c}" stroke-width="{w}" opacity="{op}" fill="none" stroke-linecap="round"/>'
    return o
one=f'''<rect width="{W+1}" height="{H}" fill="#7d4a2c"/>{strokes(4,70,W-4,H,260)}
<rect y="0" width="{W+1}" height="16" fill="#a86a41"/><rect y="16" width="{W+1}" height="26" fill="#8d5533"/><rect y="42" width="{W+1}" height="12" fill="#5d321c"/>{strokes(0,18,W-120,40,60,0)}
<path d="M0 4H{W}" stroke="#dba878" stroke-width="3"/><path d="M0 1H{W}M0 16H{W}M0 42H{W}M0 54H{W}" stroke="#1c0f09" stroke-width="3.2"/><path d="M0 59H{W}" stroke="#1c0f09" stroke-width="7" opacity=".28"/>'''
px,py,pw=50,100,W-100;ph=H-100-40
one+=f'''<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#6a3b21" stroke="#1c0f09" stroke-width="3.6"/>
<path d="M{px} {py}h{pw}l-20 20h{-(pw-40)}z" fill="#4f2a16"/><path d="M{px} {py}l20 20v{ph-40}l-20 20z" fill="#5a3019"/><path d="M{px} {py+ph}l20 -20h{pw-40}l20 20z" fill="#b57549"/><path d="M{px+pw} {py}l-20 20v{ph-40}l20 20z" fill="#9b6039"/>
<rect x="{px+20}" y="{py+20}" width="{pw-40}" height="{ph-40}" fill="#86512f" stroke="#1c0f09" stroke-width="2.6"/>{strokes(px+24,py+24,px+pw-24,py+ph-22,240)}
<path d="M{px} {py}l20 20M{px+pw} {py}l-20 20M{px} {py+ph}l20 -20M{px+pw} {py+ph}l-20 -20" stroke="#1c0f09" stroke-width="2"/><path d="M{px+26} {py+ph-26}H{px+pw-26}" stroke="#d29c6b" stroke-width="2.4" opacity=".8"/>'''
for k in range(16):  # shadow hatched under the moulding, as on the cards
    x=px+26+k*9;one+=f'<path d="M{x} {py+24}l-9 {30-k*1.4}" stroke="#1c0f09" stroke-width="1.8" opacity=".6"/>'
one+=f'<rect y="{H-14}" width="{W+1}" height="14" fill="#4a2714"/><path d="M0 {H-14}H{W}" stroke="#1c0f09" stroke-width="3"/>'
open('b.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W*3}" height="{H}"><defs><g id="o">{one}</g></defs>'+''.join(f'<use xlink:href="#o" x="{i*W}"/>' for i in range(3))+'</svg>')
