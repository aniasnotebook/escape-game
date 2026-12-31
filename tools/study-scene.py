# the detectives' study, drawn whole: one wide picture, one tall one for phones. The slate is a plain rectangle: its place is written in floor.tsx (SC)
import re
src=open('mk.py').read();exec(src[:src.index('for n,f in dict(')])
def g(s,x,y,k=1,x2=''):return f'<g transform="translate({x} {y}) scale({k}) {x2}">{s}</g>'
def slate(l,t,r,b):
    F=30;o=P(f'M{l-F-6} {t-F+14}h{r-l+2*F+12}v{b-t+2*F+8}h{-(r-l+2*F+12)}z','#0d0f0e','none',0,.45)
    o+=box(l-F,t-F,r-l+2*F,b-t+2*F,'#5a4230',3.4)
    o+=P(f'M{l-F+5} {t-F+5}H{r+F-6}',s='#9a7753',w=3,o=.6)+P(f'M{l-F+5} {t-F+8}V{b+F-6}',s='#9a7753',w=2.4,o=.4)
    o+=grainh(l-F,t-F,r-l+2*F,F,int((r-l)/16),.45)+grainh(l-F,b,r-l+2*F,F,int((r-l)/16),.45)+grainv(l-F,t,F,b-t,int((b-t)/14),.45)+grainv(r,t,F,b-t,int((b-t)/14),.45)
    for x,y,a,c in((l,t,-1,-1),(r,t,1,-1),(l,b,-1,1),(r,b,1,1)):o+=P(f'M{x} {y}l{a*F} {c*F}',w=2.4)
    o+=f'<rect id="S" x="{l}" y="{t}" width="{r-l}" height="{b-t}" fill="#343a39" stroke="{K}" stroke-width="3.4"/>'
    y=b+F-4;o+=box(l+(r-l)*.06,y,(r-l)*.88,20,'#6a4c35',3)+P(f'M{l+(r-l)*.06+4} {y+4}h{(r-l)*.88-8}',s='#a47e59',w=2.4,o=.6)+P(f'M{l+(r-l)*.06} {y+20}h{(r-l)*.88}v7h{-(r-l)*.88}z','#3a2a1e',K,2)
    W,H,c=ledge();return o+g(c.replace(c[c.index('<path d="M58 8'):c.index('<path d="M190')] if '<path d="M58 8' in c else '',''),l+(r-l)*.09,y-33,1)
def moulding(W,y):return box(-4,y-22,W+8,22,'#4c3829',2.8)+P(f'M0 {y-17}H{W}',s='#8d6c4e',w=2.2,o=.55)+box(-4,y,W+8,12,'#3a2a1e',2.4)
def shelfwide(x0,x1,y,H,item=None):return box(x0,y-H,x1-x0,H,'#1d1612',2.6)+hat(x0,y-H+3,x1-x0-4,H*.24,int((x1-x0)/8),.5)+shelf(x0,x1,y,H,item)+box(x0-3,y,x1-x0+6,17,'#56402f',2.6)+P(f'M{x0} {y+4}H{x1}',s='#8d6c4e',w=2,o=.6)+grainh(x0,y,x1-x0-20,14,int((x1-x0)/26))
def case(x0,x1,H,n,items={}):
    o=box(x0,-4,x1-x0,H+8,'#2a1f18',0);h=H/n
    for i in range(n):o+=shelfwide(x0+(0 if x0<0 else 34),x1-36,(i+1)*h-17,h-20,items.get(i))
    o+=box(x1-36,-4,36,H+8,'#4c3829',2.8)+P(f'M{x1-28} 0v{H}M{x1-9} 0v{H}',w=1.8)+P(f'M{x1-25} 0v{H}',s='#8d6c4e',w=2.4,o=.6)+grainv(x1-26,0,16,H,int(H/18))
    if x0>=0:o+=box(x0,-4,34,H+8,'#4c3829',2.8)+P(f'M{x0+9} 0v{H}M{x0+26} 0v{H}',w=1.8)+grainv(x0+9,0,16,H,int(H/18))
    return o
def desktop(W,y,H):
    o=P(f'M-6 {y}H{W+6}V{y+64}H-6z','#6a4c35',K,3.4)+P(f'M0 {y+5}H{W}',s='#a47e59',w=3.4,o=.65)+grainh(0,y,W,60,int(W/9),.45)
    o+=box(-6,y+64,W+12,28,'#553b28',3)+P(f'M0 {y+70}H{W}',s='#8d6c4e',w=2.4,o=.6)+box(-6,y+92,W+12,H-y,'#453020',3)+hat(0,y+94,W,20,int(W/9),.5)+grainh(0,y+94,W,H-y-94,int(W/8),.4)
    n=max(3,round(W/420));w=W/n
    for i in range(n):
        x=i*w+22;o+=box(x,y+124,w-44,H-y-150 if H-y-150<190 else 176,'#4d3624',2.8)+P(f'M{x+8} {y+132}h{w-62}',s='#8d6c4e',w=2,o=.5)+f'<circle cx="{x+w/2-22}" cy="{y+124+min(190,H-y-150)*.46}" r="12" fill="#8f7842" stroke="{K}" stroke-width="2.8"/>'
    return o
def papers(k=1):
    o=''
    for a,x in((-7,0),(4,26),(-2,10)):o+=f'<g transform="translate({x} 0) rotate({a} 80 20)">{P("M0 6l150 -4l6 26l-158 6z","#b8ad92",K,2.4)}{"".join(P(f"M14 {12+j*5}l{118-j*14} -3",w=1.3,o=.55) for j in range(3))}</g>'
    return o
W_,H_,WIN=window();WIN=WIN.replace('<path d="M0 0h420v1200h-420z" fill="#38443f"','<path d="M0 0h1v1h-1z" fill="none"',1)
LW,LH,LA=lamp();TW,TH,TS=things()
def wide():
    W,H=2880,1620;l,t,r,b=490,170,2390,1170;d=1330
    o=box(-4,-4,W+8,H+8,'#38443f',0)+g(WIN,2424,60,1.14)+case(-60,430,d+10,7,{2:(190,globe,84)})+moulding(W,40)
    o+=slate(l,t,r,b)+desktop(W,d,H)
    o+=g(TS,60,d+16-150*1.55,1.55)+g(LA,2500,d+22-322*1.62,1.62)+g(papers(),390,d-8,1.15)
    return W,H,o,(l,t,r,b)
def tall():
    W,H=1400,2100;l,t,r,b=200,270,1200,1660;d=1850
    o=box(-4,-4,W+8,H+8,'#38443f',0)+g(WIN,1216,250,1.35)+case(-240,166,d+10,8)+shelfwide(-10,W+10,212,196,(960,globe,84))+slate(l,t,r,b)+desktop(W,d,H)
    o+=g(TS,60,d+14-150*1.1,1.1)+g(papers(),1080,d-6,1.1)
    return W,H,o,(l,t,r,b)
for n,f in(('large',wide),('haut',tall)):
    R.seed(21);W,H,o,s=f();print(n,W,H,s);open(f'sc-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>')
