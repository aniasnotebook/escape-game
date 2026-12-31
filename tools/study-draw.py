import random,math
R=random.Random(21);K='#15100d'
def P(d,f='none',s=K,w=2,o=1,x=''):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" opacity="{o}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def box(x,y,w,h,f,sw=2.2):return P(f'M{x} {y}h{w}v{h}h{-w}z',f,K,sw)
def hat(x,y,w,h,n,o=.4,sl=.35):  # shadow, hatched like on the cards
    return ''.join(P(f'M{x+w*i/n+R.uniform(-1,1):.1f} {y:.1f}l{-h*sl*R.uniform(.7,1):.1f} {h*R.uniform(.6,1):.1f}',w=R.uniform(.8,1.5),o=o) for i in range(n))
def grainv(x,y,w,h,n,o=.35):return ''.join((lambda a,b,l:P(f'M{a:.1f} {b:.1f}q{R.uniform(-2,2):.1f} {l/2:.1f} {R.uniform(-1,1):.1f} {l:.1f}',w=R.uniform(.6,1.5),o=o*R.uniform(.5,1.2)))(R.uniform(x+2,x+w-2),R.uniform(y,y+h*.8),R.uniform(12,h*.2+14)) for _ in range(n))
def grainh(x,y,w,h,n,o=.35):return ''.join((lambda a,b,l:P(f'M{a:.1f} {b:.1f}q{l/2:.1f} {R.uniform(-2,2):.1f} {l:.1f} {R.uniform(-1,1):.1f}',w=R.uniform(.6,1.6),o=o*R.uniform(.5,1.2)))(R.uniform(x,x+w*.9),R.uniform(y+2,y+h-2),R.uniform(20,130)) for _ in range(n))
BK=['#5d4238','#6d4a3c','#46524c','#3d4a4c','#6f5f45','#54453a','#435049','#7a5144','#5a5140','#39424b']
def book(x,y,w,h):  # spine standing on y
    c=R.choice(BK);o=box(x,y-h,w,h,c,2)+P(f'M{x+w*.24} {y-h+4}v{h-8}',s='#ffffff',w=max(1.2,w*.12),o=.10)
    for q in(.13,.19,.8,.86) if R.random()<.7 else(.24,.7):o+=P(f'M{x+1.5} {y-h*(1-q)}h{w-3}',s='#a58f5c',w=1.5,o=.75)
    if R.random()<.55 and w>17:o+=P(f'M{x+w*.2} {y-h*.66}h{w*.6}v{h*.2}h{-w*.6}z','#2b211b','#a58f5c',1.1,.8)+''.join(P(f'M{x+w*.32} {y-h*.61+k*5}h{w*.36}',s='#a58f5c',w=1.1,o=.7) for k in range(3))
    return o+hat(x+w-1,y-h+6,.1,h*.8,1)+P(f'M{x+w-2.5} {y-h+3}v{h-6}',w=2.6,o=.35)
def shelf(x0,x1,y,H,item=None):
    o='';x=x0+4
    while x<x1-16:
        if item and abs(x-item[0])<14:o+=item[1](item[0],y);x+=item[2];item=None;continue
        if R.random()<.09 and x<x1-90:  # a lying pile
            yy=y;W=R.uniform(58,76)
            for _ in range(R.randint(3,5)):
                h=R.uniform(11,17);d=R.uniform(0,8);c=R.choice(BK);o+=box(x+d,yy-h,W-d*1.4,h,c,2)+P(f'M{x+d+6} {yy-h+2}v{h-4}M{x+W-16} {yy-h+2}v{h-4}',s='#a58f5c',w=1.4,o=.7);yy-=h
            x+=W+6;continue
        w=min(R.uniform(13,31),x1-4-x);h=H*R.uniform(.64,.88)
        if R.random()<.07 and x<x1-60:o+=f'<g transform="rotate(9 {x+w} {y})">{book(x+3,y-2,w,h*.92)}</g>';x+=w+17;continue
        o+=book(x,y,w,h);x+=w+R.choice((0,0,0,1,7) if R.random()<.3 else(0,))
    return o
def globe(x,y):
    c=x+38;b=y-66
    return P(f'M{c-20} {y}q20 -12 40 0z','#5a3c26')+P(f'M{c} {y-7}v-14',w=6)+P(f'M{c-39} {b}a39 39 0 0 0 66 27',s='#8f7842',w=4)+f'<circle cx="{c}" cy="{b}" r="33" fill="#566a66" stroke="{K}" stroke-width="2.4"/>'+P(f'M{c-20} {b-18}q12 -10 20 -2q-2 9 -10 11q-2 12 -9 6zM{c+4} {b-4}q14 -8 20 2q-3 14 -11 20q-8 -6 -9 -22z','#8b7b55',K,1.5)+P(f'M{c} {b-33}q-24 33 0 66M{c} {b-33}q24 33 0 66M{c-32} {b-5}q32 9 64 0',w=1,o=.55)+hat(c+18,b-12,14,30,6)
def bookcase():
    W,H=420,1200;o=box(0,0,W,H,'#2a1f18',0)+grainv(0,0,W,H,60,.3)
    for i in range(7):
        y=176+i*166;o+=box(0,y-150,W-34,150,'#1d1612',2)+hat(0,y-148,W-36,34,46,.5)
        o+=shelf(0,W-36,y,150,(250,globe,84) if i==2 else None)
        o+=box(0,y,W-30,16,'#56402f',2.4)+P(f'M0 {y+4}h{W-32}',s='#8d6c4e',w=1.8,o=.6)+grainh(0,y,W-40,14,16)
    o+=box(W-36,0,36,H,'#4c3829',2.6)+P(f'M{W-28} 0v{H}M{W-10} 0v{H}',w=1.8)+P(f'M{W-25} 0v{H}',s='#8d6c4e',w=2,o=.6)+grainv(W-26,0,16,H,60)
    return W,H,o
def window():
    W,H=420,1200;o=box(0,0,W,H,'#38443f',0)
    x,y,w,h=70,90,300,760
    o+=box(x-26,y-26,w+52,h+44,'#4c3829',2.8)+P(f'M{x-20} {y-20}h{w+40}',s='#8d6c4e',w=2.4,o=.6)+grainv(x-24,y,20,h,26)+grainv(x+w+4,y,20,h,26)
    o+=box(x,y,w,h,'#26333f',2.6)+f'<rect x="{x}" y="{y+h*.45}" width="{w}" height="{h*.55}" fill="#33424d"/>'
    for _ in range(46):o+=f'<circle cx="{R.uniform(x+5,x+w-5):.0f}" cy="{R.uniform(y+5,y+h*.62):.0f}" r="{R.uniform(1,2.4):.1f}" fill="#c9ccc4" opacity=".55"/>'
    o+=f'<circle cx="{x+205}" cy="{y+112}" r="27" fill="#c4c4b4" opacity=".85"/><circle cx="{x+197}" cy="{y+106}" r="6" fill="#a9aa9c" opacity=".7"/><circle cx="{x+213}" cy="{y+121}" r="4" fill="#a9aa9c" opacity=".7"/>'
    o+=f'<clipPath id="v"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#v)">'
    for k,(a,b) in enumerate(((x+30,.50),(x+120,.58),(x+205,.47),(x+276,.6))):  # firs in the snow
        t=y+h*b;o+=''.join(P(f'M{a} {t+j*44}l{-22-j*9} {62+j*4}h{44+j*18}z','#1d2a2c',K,1.4) for j in range(6))
    o+=f'<path d="M{x} {y+h*.93}q150 -34 {w} -6V{y+h}H{x}z" fill="#8f9b9e" opacity=".7"/></g>'
    for j in range(1,3):o+=box(x+w*j/3-5,y,10,h,'#4c3829',2)
    for j in range(1,5):o+=box(x,y+h*j/5-5,w,10,'#4c3829',2)
    o+=box(x-44,y+h+14,w+88,22,'#56402f',2.6)+grainh(x-40,y+h+14,w+80,20,14)
    # curtain on the side of the wall
    c=f'M{x-60} {y-70}C{x+10} {y-60} {x+44} {y-70} {x+62} {y-70}C{x+70} {y+330} {x+36} {y+470} {x-26} {y+560}L{x-22} {H}H{x-70}z';o+=P(c,'#5b3533',K,2.8)
    for j in range(6):o+=P(f'M{x-46+j*19} {y-66}q{10-j*3} 330 {-(j*13)+6} 600',w=1.8,o=.6)+P(f'M{x-41+j*19} {y-60}q{10-j*3} 330 {-(j*13)+6} 560',s='#8a5a52',w=2.4,o=.35)
    o+=P(f'M{x-66} {y+548}q36 22 52 2l-2 18q-26 16 -50 0z','#8f7842')+box(x-70,y-84,W-x+70,12,'#8f7842',2.4)
    return W,H,o
def desk():
    W,H=2400,210;o=P(f'M0 24H{W}V74H0z','#6a4c35',K,3)+P(f'M0 28H{W}',s='#a47e59',w=3,o=.65)+grainh(0,28,W,42,240,.45)+box(0,74,W,24,'#553b28',2.8)+P(f'M0 79H{W}',s='#8d6c4e',w=2,o=.6)+box(0,98,W,H,'#453020',2.6)+hat(0,100,W,16,260,.5)+grainh(0,100,W,100,300,.4)
    for i in range(8):
        x=20+i*300;o+=box(x,126,260,110,'#4d3624',2.4)+P(f'M{x+7} {133}h246',s='#8d6c4e',w=1.8,o=.5)+f'<circle cx="{x+130}" cy="172" r="9" fill="#8f7842" stroke="{K}" stroke-width="2.4"/>'
    return W,H,o
def lamp():
    W,H=230,330;c=115;o=P(f'M{c-46} 322q0 -20 46 -22q46 2 46 22z','#8f7842',K,2.8)+P(f'M{c-34} 311q34 -12 66 0',s='#d8c07e',w=2,o=.7)+P(f'M{c-6} 302V120h12V302z','#8f7842',K,2.6)+''.join(f'<ellipse cx="{c}" cy="{q}" rx="12" ry="7" fill="#a08748" stroke="{K}" stroke-width="2.4"/>' for q in(280,206,136))
    o+=P(f'M{c-92} 118Q{c-84} 36 {c-30} 26H{c+30}Q{c+84} 36 {c+92} 118Q{c} 134 {c-92} 118z','#4f7262',K,3)+P(f'M{c-76} 104Q{c-66} 48 {c-28} 38',s='#a9c4ae',w=6,o=.5)+P(f'M{c-92} 118Q{c} 134 {c+92} 118',s='#e6cf8c',w=4,o=.9)+P(f'M{c-30} 26q30 -12 60 0',s=K,w=2.4,f='#8f7842')+hat(c+46,44,34,60,9,.45,.1)
    return W,H,o+P(f'M{c+30} 128v44',s='#a08748',w=2.4)+f'<circle cx="{c+30}" cy="175" r="4" fill="#a08748" stroke="{K}" stroke-width="1.6"/>'
def things():  # what a detective leaves on a desk
    W,H=250,150;b=148;o=''
    for y,w,h,x,c in((b,176,24,8,'#5d4238'),(b-24,160,20,18,'#46524c'),(b-44,168,22,10,'#6f5f45')):o+=box(x,y-h,w,h,c,2.6)+P(f'M{x+w-30} {y-h+2}v{h-4}M{x+20} {y-h+2}v{h-4}',s='#a58f5c',w=2,o=.8)+P(f'M{x+3} {y-h+4}h{w-6}',s='#fff',w=2,o=.14)
    o+=f'<g transform="rotate(-8 90 {b-74})"><circle cx="76" cy="{b-79}" r="4" fill="none"/></g>'+P(f'M196 {b}v-34q0 -10 10 -10h20q10 0 10 10v34z','#33444b',K,2.6)+box(206,b-56,20,13,'#8f7842',2.4)+P(f'M202 {b-30}v22',s='#9fb0b0',w=3.4,o=.5)+P(f'M216 {b-56}L238 {b-126}',s=K,w=6)+P(f'M216 {b-56}L238 {b-126}',s='#6d4a3c',w=3)
    o+=P(f'M24 {b-68}L74 {b-78}','none',K,11)+P(f'M26 {b-68}L74 {b-78}','none','#6d4a3c',6)+f'<ellipse cx="108" cy="{b-80}" rx="36" ry="14" fill="#9fb0ad" fill-opacity=".55" stroke="{K}" stroke-width="8.5"/><ellipse cx="108" cy="{b-80}" rx="36" ry="14" fill="none" stroke="#a08748" stroke-width="4.5"/>'+P(f'M86 {b-83}q14 -7 30 -6',s='#fff',w=2.4,o=.5)
    return W,H,o
def ledge():
    W,H=560,46;o=P(f'M60 24q3 -9 14 -9h62q12 0 12 9v8H60z','#5b5f5c',K,2.4)+box(58,8,92,11,'#6a4c35',2.4)+P('M190 24l46 -5l1 9l-46 5z','#d9d7cd',K,2.2)+P('M262 26l28 2l-1 8l-28 -2z','#d9d7cd',K,2.2)+P('M318 28l20 -6l3 8l-20 6z','#b98f7d',K,2.2)
    return W,H,o
for n,f in dict(livres=bookcase,fenetre=window,bureau=desk,lampe=lamp,objets=things,craies=ledge).items():
    W,H,o=f();open(n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>')
