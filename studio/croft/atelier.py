"""Sketches for the London story: its real lamps, the workshop with its magnetic board, and card backs. python3 atelier.py <work folder> writes art/*.svg"""
import random,math,sys
INK='#1d1813'
R=random.Random(5)
DEFS='''<defs><filter id="w" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.4"/></filter>
<linearGradient id="g" x2="1"><stop offset="0" stop-color="#8c6425"/><stop offset=".28" stop-color="#d8ab4c"/><stop offset=".45" stop-color="#f0d083"/><stop offset=".7" stop-color="#b98834"/><stop offset="1" stop-color="#7a5420"/></linearGradient>
<linearGradient id="t" x2="1"><stop offset="0" stop-color="#2f5f59"/><stop offset=".35" stop-color="#6fa39a"/><stop offset="1" stop-color="#2c5650"/></linearGradient>
<linearGradient id="o" x2="1"><stop offset="0" stop-color="#9c4026"/><stop offset=".35" stop-color="#d97c56"/><stop offset="1" stop-color="#8d3a22"/></linearGradient>
<linearGradient id="v" x2="1"><stop offset="0" stop-color="#8fa9ac"/><stop offset=".4" stop-color="#cfdedc"/><stop offset="1" stop-color="#84a0a4"/></linearGradient>
<radialGradient id="l" cx=".47" cy=".7" r=".75"><stop offset="0" stop-color="#fff3bd"/><stop offset=".5" stop-color="#f6cf73"/><stop offset="1" stop-color="#d79a45"/></radialGradient>
<radialGradient id="h"><stop offset="0" stop-color="#ffd98a" stop-opacity=".62"/><stop offset=".45" stop-color="#ffc766" stop-opacity=".22"/><stop offset="1" stop-color="#ffc766" stop-opacity="0"/></radialGradient>
<linearGradient id="wd" x2="0" y2="1"><stop offset="0" stop-color="#8a613c"/><stop offset="1" stop-color="#6b4829"/></linearGradient></defs>'''
def st(d,w,c,o=5):return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+o*2}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def lamp(x,y,h,n='',lit=False,red=False,halo=True):
    """the lamp of the story, as on its cards: wooden grip, brass cap, glass belly, brass bars, painted foot with its number. Drawn in a 460 x 1130 box"""
    k=h/1130;G='url(#g)';o=f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"'
    s=''
    if lit and halo:s+='<ellipse cx="238" cy="620" rx="760" ry="820" fill="url(#h)"/>'
    s+='<ellipse cx="240" cy="1105" rx="235" ry="30" fill="#000" opacity=".3"/>'
    s+=st('M122 300Q118 110 205 62',15,'#c39a45')+st('M356 300Q360 110 265 62',15,'#c39a45')+f'<rect x="183" y="30" width="104" height="40" rx="7" fill="#8f6350" {o}/><path d="M196 42H270" stroke="#c79a82" stroke-width="5"/>'
    for a in(('M112 345Q-34 620 62 905'),('M372 345Q560 620 440 870')):s+=st(a,13,'#a67b33')
    s+=f'<path d="M105 360C20 540 30 720 110 845Q235 890 352 845C445 720 450 540 365 360z" fill="url(#{"l" if lit else "v"})" {o}/>'
    if lit:s+='<path d="M208 815C165 745 205 700 222 625C262 690 268 760 240 815z" fill="#fff6cf"/><path d="M215 815C196 770 214 742 224 705C243 745 245 780 234 815z" fill="#f0a742"/>'
    else:s+=f'<path d="M186 790Q186 715 208 712Q230 715 238 790z" fill="#eee9dd" {o}/><path d="M92 560L112 772" stroke="#f3f4ee" stroke-width="12"/><path d="M118 612L130 725" stroke="#f3f4ee" stroke-width="7"/>'
    s+=f'<path d="M178 775H243V838H178z" fill="{G}" {o}/>'
    s+=st('M372 852H455',14,'#c39a45')+f'<rect x="450" y="818" width="18" height="74" rx="7" fill="{G}" {o}/>'
    s+=f'<path d="M110 842Q235 895 360 842V872Q388 880 386 905Q238 985 90 905Q88 880 110 872z" fill="{G}" {o}/>'
    s+=f'<path d="M78 905Q240 985 398 905Q404 950 440 990Q470 1030 452 1060Q240 1165 24 1060Q8 1030 40 990Q74 950 78 905z" fill="url(#{"o" if red else "t"})" {o}/><path d="M50 990Q240 1085 430 990M24 1046Q240 1150 452 1046" fill="none" stroke="#d8ab4c" stroke-width="8"/>'
    for a in('M108 345Q10 620 62 905','M292 345Q375 620 326 925'):s+=st(a,20,'#cfa048')+f'<path d="{a}" fill="none" stroke="#f0d083" stroke-width="5" transform="translate(-4 0)"/>'
    s+=f'<path d="M105 352Q112 262 180 226Q238 206 294 226Q356 262 366 352Q238 390 105 352z" fill="{G}" {o}/><path d="M206 226L222 190L205 165L214 152H262L270 165L254 190L270 226z" fill="{G}" {o}/><path d="M118 318Q238 352 354 318" fill="none" stroke="#7a5420" stroke-width="5"/>'
    for cx,cy in((96,346),(295,352),(402,335)):s+=f'<circle cx="{cx}" cy="{cy}" r="17" fill="{G}" {o}/>'
    for cx,cy in((42,905),(328,938)):s+=f'<circle cx="{cx}" cy="{cy}" r="19" fill="#b9bcb8" {o}/><path d="M{cx-13} {cy+4}L{cx+13} {cy-5}" stroke="{INK}" stroke-width="6"/>'
    s+=f'<path d="M132 988L288 1002V1086L134 1076z" fill="{G}" {o}/><path d="M146 1002L274 1014V1072L147 1063z" fill="#efe7d3" stroke="{INK}" stroke-width="4"/><text x="211" y="1057" text-anchor="middle" font-family="Playfair Display" font-weight="800" font-size="52" fill="{INK}" transform="rotate(4 211 1040)" style="font-variant-numeric:lining-nums">{n}</text>'
    return f'<g transform="translate({x} {y}) scale({k:.4f})">{s}</g>'
def wood(x,y,w,h,c='#7a5433',d='#4d331d',v=False,n=None,o=5):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="{o}"/>'
    L,T=(h,w) if v else (w,h)
    for _ in range(n or int(T/9)):
        t=R.uniform(3,T-3);a=R.uniform(0,L*.7);l=R.uniform(L*.1,L*.45);b=min(L-2,a+l);u=t+R.uniform(-2,2)
        s+=f'<path d="M{x+t:.0f} {y+a:.0f}L{x+u:.0f} {y+b:.0f}" stroke="{d}" stroke-width="{R.uniform(1,2.4):.1f}" opacity=".55"/>' if v else f'<path d="M{x+a:.0f} {y+t:.0f}Q{x+(a+b)/2:.0f} {y+u+R.uniform(-3,3):.0f} {x+b:.0f} {y+u:.0f}" fill="none" stroke="{d}" stroke-width="{R.uniform(1,2.4):.1f}" opacity=".55"/>'
    return s
def bricks(w,h,bh=34,bw=92,tone=(132,92,74)):
    s=f'<rect width="{w}" height="{h}" fill="#5f4a3f"/>'
    for j in range(int(h/bh)+1):
        for i in range(-1,int(w/bw)+2):
            q=R.uniform(.84,1.08);c='#%02x%02x%02x'%tuple(int(v*q) for v in tone)
            s+=f'<rect x="{i*bw+(j%2)*bw/2+2:.0f}" y="{j*bh+2}" width="{bw-5}" height="{bh-5}" rx="2" fill="{c}" stroke="#3a2b23" stroke-width="1.6"/>'
    return s
def tools(x,y,w,k=1):
    """a rail with its files and pliers"""
    s=wood(x,y,w,30*k,'#7f5a37');i=0;n=max(3,int(w/(58*k)))
    for i in range(n):
        cx=x+(i+.5)*w/n;y0=y+10*k;m=i%4
        if m in(0,2):
            s+=f'<path d="M{cx-8*k} {y0}h{16*k}l{3*k} {62*k}h{-22*k}z" fill="#a9713f" stroke="{INK}" stroke-width="4"/><path d="M{cx-5*k} {y0+62*k}h{10*k}l{-2*k} {(95+18*m)*k}h{-6*k}z" fill="#8e9797" stroke="{INK}" stroke-width="4"/>'
        elif m==1:s+=f'<path d="M{cx-9*k} {y0}L{cx-16*k} {y0+70*k}L{cx-3*k} {y0+96*k}L{cx-8*k} {y0+140*k}M{cx+9*k} {y0}L{cx+16*k} {y0+70*k}L{cx+3*k} {y0+96*k}L{cx+8*k} {y0+140*k}" fill="none" stroke="{INK}" stroke-width="{13*k}"/><path d="M{cx-9*k} {y0}L{cx-16*k} {y0+70*k}L{cx-3*k} {y0+96*k}L{cx-8*k} {y0+140*k}M{cx+9*k} {y0}L{cx+16*k} {y0+70*k}L{cx+3*k} {y0+96*k}L{cx+8*k} {y0+140*k}" fill="none" stroke="#747c7d" stroke-width="{7*k}"/>'
        else:s+=f'<rect x="{cx-6*k}" y="{y0}" width="{12*k}" height="{120*k}" fill="#a9713f" stroke="{INK}" stroke-width="4"/><rect x="{cx-28*k}" y="{y0+108*k}" width="{56*k}" height="{26*k}" rx="4" fill="#747c7d" stroke="{INK}" stroke-width="4"/>'
    return s
def vice(x,y,k=1):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="5" stroke-linejoin="round"><path d="M-60 0H60L44 -34H-44z" fill="#59625f"/><rect x="-26" y="-74" width="52" height="42" fill="#69726f"/><path d="M-84 -74H84V-98H54V-122H8V-98H-8V-122H-54V-98H-84z" fill="#7d8683"/><path d="M84 -86H140" stroke-width="13"/><path d="M84 -86H138" stroke="#9aa19e" stroke-width="6"/><path d="M134 -116V-56" stroke-width="10"/></g>'
def jar(x,y,c,k=1):return f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="4"><rect x="-26" y="-62" width="52" height="62" rx="5" fill="{c}"/><rect x="-29" y="-74" width="58" height="15" rx="4" fill="#9d968a"/><rect x="-18" y="-44" width="36" height="22" fill="#e9dfc8" stroke-width="3"/></g>'
def paper(x,y,w,h,a,blue=False):return f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0H{w}L{w-8} {h}H6z" fill="{"#587997" if blue else "#e3d8bd"}" stroke="{INK}" stroke-width="4"/>'+''.join(f'<path d="M{w*.14:.0f} {h*(.22+i*.2):.0f}H{w*(.8-.12*(i%2)):.0f}" stroke="{"#c9dae6" if blue else "#8c7c62"}" stroke-width="3"/>' for i in range(3))+'</g>'
def plan(w,h,o=.3):
    """the plan of a lamp, in white line: only a shape, nothing to read"""
    k=h/1130;P=['M105 360C20 540 30 720 110 845Q235 890 352 845C445 720 450 540 365 360z','M78 905Q240 985 398 905Q404 950 440 990Q470 1030 452 1060Q240 1165 24 1060Q8 1030 40 990Q74 950 78 905z','M105 352Q112 262 180 226Q238 206 294 226Q356 262 366 352Q238 390 105 352z','M108 345Q10 620 62 905','M292 345Q375 620 326 925','M122 300Q118 110 205 62H265Q360 110 356 300','M206 226L222 190L205 165H270L254 190L270 226']
    return f'<g transform="translate({w} 0) scale({k:.3f})" fill="none" stroke="#dbe7ee" stroke-width="5" opacity="{o}">'+''.join(f'<path d="{p}"/>' for p in P)+'<path d="M235 -40V1180" stroke-dasharray="26 10 5 10" stroke-width="3"/><path d="M520 226V1100M505 226H535M505 1100H535" stroke-width="3"/></g>'
def board(x,y,w,h,kind,f=26,close=False):
    """the magnetic board: 1 enamel, 2 dark steel in its wooden frame, 3 the blue plan on its steel sheet"""
    s=f'<rect x="{x+10}" y="{y+14}" width="{w}" height="{h}" fill="#000" opacity=".3"/>'
    if kind==1:
        s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#34517f" stroke="{INK}" stroke-width="6"/><rect x="{x+f*.8}" y="{y+f*.8}" width="{w-f*1.6}" height="{h-f*1.6}" rx="12" fill="#bfc1b2" stroke="{INK}" stroke-width="3"/>'
        for a,b in((x+f*.55,y+f*.55),(x+w-f*.55,y+f*.55),(x+f*.55,y+h-f*.55),(x+w-f*.55,y+h-f*.55)):s+=f'<circle cx="{a}" cy="{b}" r="{f*.34}" fill="#d0a550" stroke="{INK}" stroke-width="3"/>'
        for a,b,r in((.07,.0,.8),(.4,1,.8)):
            cx,cy=x+w*a,y+h*b;s+='<path d="M'+'L'.join(f'{cx+math.cos(t)*R.uniform(9,19)*r:.0f} {cy+math.sin(t)*R.uniform(7,15)*r:.0f}' for t in[i*.7 for i in range(9)])+'z" fill="#3b3029"/>'
    if kind==2:
        s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4a5357" stroke="{INK}" stroke-width="5"/>'
        s+=wood(x-f*.3,y-f*.5,w+f*.6,f)+wood(x-f*.3,y+h-f*.5,w+f*.6,f)+wood(x-f*.5,y-f*.5,f,h+f,v=True)+wood(x+w-f*.5,y-f*.5,f,h+f,v=True)
    if kind==3:
        s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5d6669" stroke="{INK}" stroke-width="6"/><path d="M{x+f*.8} {y+f*.9}Q{x+w*.5} {y+f*.6} {x+w-f*.8} {y+f}L{x+w-f} {y+h-f*.8}Q{x+w*.5} {y+h-f*1.1} {x+f} {y+h-f*.8}z" fill="#3b566c" stroke="{INK}" stroke-width="4"/>'
        g=''.join(f'<path d="M{x+f*1.6+i*64:.0f} {y+f*1.6}V{y+h-f*1.6}"/>' for i in range(int((w-f*3)/64)+1))+''.join(f'<path d="M{x+f*1.6} {y+f*1.6+i*64:.0f}H{x+w-f*1.6}"/>' for i in range(int((h-f*3)/64)+1))
        s+=f'<g stroke="#a9c3d4" stroke-width="1.5" opacity=".2">{g}</g><g transform="translate(0 {y+h*.1:.0f})">'+''.join(plan(x+w*q-h*.16,h*.8,.17) for q in((.5,) if w<h else (.2,.5,.8)))+'</g>'
        for a,b in((x+w*.06,y),(x+w*.94,y),(x+w*.06,y+h),(x+w*.94,y+h)):s+=f'<rect x="{a-30}" y="{b-f*.9}" width="60" height="{f*1.8}" rx="5" fill="url(#g)" stroke="{INK}" stroke-width="4"/>'
    return s
def scene(w,h,kind):
    tall=h>w;s=bricks(w,h);by=int(h*(.845 if tall else .80))
    bx,bw,bt,bh=(150,w-290,95,by-330) if tall else (395,w-760,62,by-150)
    # shelves of lamps, on the left
    sw=(118 if tall else 318);ns=6 if tall else 4;sh=(by-40)/ns;num=0
    s+=f'<rect width="{sw}" height="{by}" fill="#3f2b1b" opacity=".92"/>'
    for i in range(ns):
        y=30+(i+1)*sh
        if tall:s+=lamp(18,y-sh*.9,sh*.9,'',i==2) if i%2==0 else jar(36,y,'#6d8a7f',1.1)+jar(86,y,'#a8683f',1)
        else:
            a=lambda j,l=False:lamp(28+j*140,y-sh*.9,sh*.9,'',l)
            s+=(a(0)+a(1,i==1)) if i%2==0 else a(0,i==1)+jar(192,y,'#6d8a7f',1.25)+jar(262,y,'#a8683f',1.15)
        s+=wood(0,y,sw,16)
    s+=wood(sw-8,0,26,by,v=True)+wood(0,0,sw,20)
    s+=board(bx,bt,bw,bh,kind,30)
    # on the right: the tools, and a tall chimney glass on the bench
    if tall:s+=tools(bx,bt+bh+48,bw,.9)
    else:s+=tools(w-318,110,290,1)+wood(w-318,395,290,16)+jar(w-270,395,'#8d9aa0',1.2)+jar(w-195,395,'#6d8a7f',1)+jar(w-120,395,'#a8683f',1.25)+jar(w-55,395,'#b9a46c',1)
    # the bench
    s+=f'<rect x="0" y="{by-10}" width="{w}" height="40" fill="#000" opacity=".25"/>'+wood(0,by,w,46,'#96693f','#5c3d22',n=16)+wood(0,by+46,w,h-by-46,'#6e4a2c','#452e1a')
    nd=3 if tall else 6
    for i in range(nd):
        dw=w/nd;s+=wood(int(i*dw+16),by+62,int(dw-32),h-by-84,'#7c5533','#4d331d')+f'<circle cx="{i*dw+dw/2:.0f}" cy="{by+62+(h-by-84)/2:.0f}" r="11" fill="url(#g)" stroke="{INK}" stroke-width="4"/>'
    L=300 if tall else 400
    s+=vice(w*.13 if tall else w*.245,by+16,.72 if tall else .8)+jar(w*(.3 if tall else .345),by+10,'#b9a46c',.9)+paper(int(w*.5),by-34,150,46,-2,True)+paper(int(w*.58 if not tall else w*.56),by-22,130,40,3)+f'<path d="M{w*.42:.0f} {by+8}l92 -14" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M{w*.42:.0f} {by+8}l34 -5" stroke="#b5793f" stroke-width="10" stroke-linecap="round"/><path d="M{w*.42+40:.0f} {by+2}l50 -8" stroke="#a3aaa9" stroke-width="6"/>'
    s+=lamp(w-(190 if tall else 225),by-L+22,L,'38',True)
    return s
def close(w,h,kind):
    """the same board once the game has moved near it: it fills the screen, its edge shows a little"""
    f=30;s=bricks(w,h);m=12;return s+board(m,m-4,w-2*m,h-2*m+10,kind,f,True)
def back(k):
    W,H=712,1252
    if k==1:
        s=f'<rect width="{W}" height="{H}" fill="#54402f"/>'+wood(0,0,W,H,'#5d452f','#3c2a1a',True,120);nums=['15','23','38','49','1','51','67','76','94'];hh=345
        for r in range(3):
            y=60+(r+1)*380
            for c in range(3):n=nums[r*3+c];s+=lamp(40+c*224,y-hh,hh,n,n!='1',n=='1',False)
            s+=wood(0,y,W,30,'#946a42')+f'<rect y="{y+30}" width="{W}" height="26" fill="#000" opacity=".28"/>'
        return W,H,s
    if k==2:
        s=bricks(W,H,44,118,(120,84,68))+f'<ellipse cx="356" cy="600" rx="620" ry="700" fill="url(#h)"/>'
        by=1010;s+=wood(0,by,W,54,'#96693f','#5c3d22',n=14)+wood(0,by+54,W,H-by-54,'#6e4a2c','#452e1a',n=26)
        return W,H,s+lamp(-8,by-610,650,'15')+lamp(456,by-610,650,'1',False,True)+lamp(165,by-880,960,'38',True,False,False)

ST='#c9bfa8';o5=f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"'
def stone(x,y,w,h,c=ST,n=14):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {o5}/>'
    for _ in range(n):
        a=x+R.uniform(6,w-30);b=y+R.uniform(6,h-6);s+=f'<path d="M{a:.0f} {b:.0f}l{R.uniform(6,24):.0f} {R.uniform(-2,2):.0f}" stroke="#8f866f" stroke-width="2" opacity=".6"/>'
    return s
def panel(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {o5}/><path d="M{x+9} {y+h-9}V{y+9}H{x+w-9}" fill="none" stroke="#0c1d17" stroke-width="4" opacity=".7"/><path d="M{x+w-9} {y+9}V{y+h-9}H{x+9}" fill="none" stroke="#7fa591" stroke-width="3" opacity=".7"/>'
def door(x,y,w,h):
    """a London front door: six panels, a ring knocker, a letter plate, a knob"""
    g='#2c5646';s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{g}" {o5}/>';c=w*.1;pw=(w-3*c)/2
    for j,(a,b) in enumerate(((.05,.2),(.30,.27),(.68,.26))):
        for i in(0,1):s+=panel(x+c+i*(pw+c),y+h*a,pw,h*b,'#346452')
    m=x+w/2;s+=f'<path d="M{m} {y+6}V{y+h-6}" stroke="#1b3a2f" stroke-width="3"/>'
    s+=f'<circle cx="{m}" cy="{y+h*.225}" r="13" fill="url(#g)" {o5}/>'+st(f'M{m-17} {y+h*.235}A22 26 0 1 0 {m+17} {y+h*.235}',7,'#d8ab4c',4)
    s+=f'<rect x="{m-48}" y="{y+h*.605}" width="96" height="30" rx="4" fill="url(#g)" {o5}/><rect x="{m-36}" y="{y+h*.605+9}" width="72" height="11" fill="#6b4a1c" stroke="{INK}" stroke-width="3"/>'
    return s+f'<circle cx="{x+w-c*.55:.0f}" cy="{y+h*.625:.0f}" r="14" fill="url(#g)" {o5}/>'
def fan(cx,y,r,n='38'):
    s=f'<path d="M{cx-r} {y}A{r} {r} 0 0 1 {cx+r} {y}z" fill="#f0d28c" {o5}/>'
    for a in(30,60,90,120,150):t=math.radians(a);s+=f'<path d="M{cx+math.cos(t)*r*.34:.0f} {y-math.sin(t)*r*.34:.0f}L{cx+math.cos(t)*r:.0f} {y-math.sin(t)*r:.0f}" stroke="{INK}" stroke-width="10"/><path d="M{cx+math.cos(t)*r*.34:.0f} {y-math.sin(t)*r*.34:.0f}L{cx+math.cos(t)*r:.0f} {y-math.sin(t)*r:.0f}" stroke="#e9e0cb" stroke-width="5"/>'
    s+=f'<path d="M{cx-r*.36} {y}A{r*.36} {r*.36} 0 0 1 {cx+r*.36} {y}z" fill="#e9e0cb" {o5}/>'
    return s+f'<text x="{cx}" y="{y-9}" text-anchor="middle" font-family="Playfair Display" font-weight="800" font-size="{r*.25:.0f}" fill="{INK}" style="font-variant-numeric:lining-nums">{n}</text>'
def rail(x0,x1,y,h,n,sl=0):
    """iron railings with spear heads; sl: how much they go down from left to right"""
    s=''
    for i in range(n):
        t=i/(n-1);x=x0+(x1-x0)*t;yy=y+sl*t;s+=f'<path d="M{x:.0f} {yy+16:.0f}V{yy+h:.0f}" stroke="{INK}" stroke-width="13"/><path d="M{x-2:.0f} {yy+18:.0f}V{yy+h:.0f}" stroke="#4b5358" stroke-width="4"/><path d="M{x:.0f} {yy-34:.0f}Q{x+17:.0f} {yy-4:.0f} {x:.0f} {yy+18:.0f}Q{x-17:.0f} {yy-4:.0f} {x:.0f} {yy-34:.0f}z" fill="#2b3135" stroke="{INK}" stroke-width="3"/>'
    for d in(.1,.9):s+=f'<path d="M{x0-20} {y+h*d-sl*.03:.0f}L{x1+20} {y+h*d+sl*1.03:.0f}" stroke="{INK}" stroke-width="15"/><path d="M{x0-20} {y+h*d-3-sl*.03:.0f}L{x1+20} {y+h*d-3+sl*1.03:.0f}" stroke="#4b5358" stroke-width="4"/>'
    return s
def cobbles(W,y,H):
    s=f'<rect y="{y}" width="{W}" height="{H-y}" fill="#3c3a37"/>';yy=y+6;h=24;j=0
    while yy<H:
        w=h*2.1;x=-w*R.random()
        while x<W:
            ww=w*R.uniform(.8,1.2);q=R.uniform(.86,1.1);s+=f'<rect x="{x:.0f}" y="{yy:.0f}" width="{ww-6:.0f}" height="{h-6:.0f}" rx="{h*.3:.0f}" fill="#{int(128*q):02x}{int(125*q):02x}{int(116*q):02x}" stroke="{INK}" stroke-width="3.4"/><path d="M{x+ww*.2:.0f} {yy+h*.24:.0f}h{ww*.4:.0f}" stroke="#b9b6a8" stroke-width="3" opacity=".55"/>';x+=ww
        yy+=h;h*=1.13;j+=1
    return s
def news(x,y,a,k=1):
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})"><path d="M0 0L128 -12L134 34L8 48z" fill="#e6dcc2" {o5}/><path d="M0 0L8 48M10 10L124 -1" stroke="{INK}" stroke-width="3"/><path d="M14 18L62 13M15 26L63 21M17 34L64 30M74 12L124 7M75 20L126 15M76 28L127 23" stroke="#6e6552" stroke-width="3"/></g>'
def umb(x,y,h,a):
    """a rolled umbrella leaning on the wall"""
    return f'<g transform="translate({x} {y}) rotate({a})">'+st(f'M0 0V{-h*.94}Q0 {-h*1.08} 24 {-h*1.07}Q44 {-h*1.05} 42 {-h*.97}',9,'#8a5a34',4)+f'<path d="M0 -6Q-20 {-h*.4} -15 {-h*.72}L0 {-h*.8}L15 {-h*.72}Q20 {-h*.4} 0 -6z" fill="#2c3440" {o5}/><path d="M0 -10Q-4 {-h*.4} 0 {-h*.78}M-13 {-h*.5}H13" stroke="#59677a" stroke-width="4" fill="none"/></g>'
def scraper(x,y):return f'<g transform="translate({x} {y})" fill="none"><path d="M-34 0V-44Q-34 -62 -18 -58M34 0V-44Q34 -62 18 -58M-34 -26H34" stroke="{INK}" stroke-width="13"/><path d="M-34 0V-44Q-34 -62 -18 -58M34 0V-44Q34 -62 18 -58M-34 -26H34" stroke="#555e63" stroke-width="5"/></g>'
def plant(x,y,k=1):
    s=''.join(f'<circle cx="{math.cos(t)*R.uniform(8,48):.0f}" cy="{-118+math.sin(t)*R.uniform(8,48):.0f}" r="{R.uniform(17,26):.0f}" fill="{c}" stroke="{INK}" stroke-width="3.5"/>' for t,c in[(i*.55,('#3f6a4a','#4d7b56','#345a40')[i%3]) for i in range(20)])
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M-5 -60H5V-90H-5z" fill="#6b4829" {o5}/>{s}<path d="M-40 -62H40L30 0H-30z" fill="#8f8a7c" {o5}/><path d="M-46 -72H46V-54H-46z" fill="#a49e8d" {o5}/></g>'
def fog(W,ys):return '<defs><filter id="f" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="16"/></filter></defs><g filter="url(#f)">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#e6dcc3" opacity="{a}"/>' for x,y,rx,ry,a in ys)+'</g>'
def seuil(k):
    W,H=712,1252
    if k==1:   # the whole doorway, seen from the pavement
        s=bricks(W,H,31,86,(140,88,68));cx=356;dw=262;dy=330;db=900;r=dw/2+6
        s+=f'<path d="M{cx-r-46} {dy}A{r+46} {r+46} 0 0 1 {cx+r+46} {dy}z" fill="{ST}" {o5}/>'+''.join(f'<path d="M{cx+math.cos(math.radians(a))*(r+4):.0f} {dy-math.sin(math.radians(a))*(r+4):.0f}L{cx+math.cos(math.radians(a))*(r+44):.0f} {dy-math.sin(math.radians(a))*(r+44):.0f}" stroke="{INK}" stroke-width="3.5"/>' for a in range(18,180,18))+f'<path d="M{cx-20} {dy-r-54}L{cx+20} {dy-r-54}L{cx+15} {dy-r+2}H{cx-15}z" fill="#ddd4bd" {o5}/>'
        s+=fan(cx,dy,r)+stone(cx-r-8,dy-2,2*r+16,20,'#ddd4bd',5)+door(cx-dw/2,dy+18,dw,db-dy-18)
        for q in(-1,1):
            x=cx+q*(dw/2+31)-25;s+=stone(x,dy+16,50,db-dy-16,'#d5cbb4',10)+f'<path d="M{x+15} {dy+46}V{db-34}M{x+35} {dy+46}V{db-34}" stroke="#a0967e" stroke-width="5"/>'+stone(x-9,dy-6,68,30,'#ddd4bd',3)+stone(x-7,db-32,64,32,'#ddd4bd',3)
        for x in(14,W-106):s+=f'<rect x="{x}" y="250" width="92" height="300" fill="#efcf86" {o5}/><path d="M{x} 400H{x+92}M{x+46} 250V550" stroke="{INK}" stroke-width="11"/><path d="M{x} 400H{x+92}M{x+46} 250V550" stroke="#e9e0cb" stroke-width="5"/><path d="M{x+4} 254H{x+34}Q{x+34} 390 {x+4} 470zM{x+88} 254H{x+58}Q{x+58} 390 {x+88} 470z" fill="#8a3f3a" opacity=".85" stroke="{INK}" stroke-width="3.5"/>'+stone(x-10,222,112,30,'#d5cbb4',4)+stone(x-12,550,116,24,'#d5cbb4',4)
        s+=f'<circle cx="{cx+r+72}" cy="622" r="17" fill="url(#g)" {o5}/><circle cx="{cx+r+72}" cy="622" r="6" fill="#efe7d3" stroke="{INK}" stroke-width="3"/>'
        s+=stone(128,db,456,50,'#d0c6af')+stone(92,db+50,528,54,'#c4baa2')+stone(56,db+104,600,58,'#b8ae97')
        s+=rail(18,98,770,300,4)+rail(614,694,770,300,4)+cobbles(W,db+162,H)
        s+=umb(520,902,215,8)+scraper(160,db+50)+news(372,db+72,-4,.95)
        s+=f'<ellipse cx="290" cy="850" rx="330" ry="330" fill="url(#h)"/>'+lamp(212,db+62-340,340,'38',True,False,False)
        return W,H,s+fog(W,((70,1120,210,40,.5),(620,1150,240,44,.5),(330,1205,300,30,.34)))
    # closer: the lamp on the top step, the street going away in the fog
    s='<defs><linearGradient id="sk" x2="0" y2="1"><stop offset="0" stop-color="#8f8a78"/><stop offset=".6" stop-color="#d6bd8a"/><stop offset="1" stop-color="#e3d2a6"/></linearGradient></defs>'+f'<rect width="{W}" height="{H}" fill="url(#sk)"/>'
    far='#a79b80'
    s+=f'<g stroke="#6f6653" stroke-width="3" fill="{far}"><path d="M150 690V250L172 180L194 250V690z"/><path d="M146 262H198V300H146z"/></g><circle cx="172" cy="281" r="15" fill="#f0dfae" stroke="#6f6653" stroke-width="3"/><path d="M172 281V270M172 281H180" stroke="#6f6653" stroke-width="3"/>'
    def house(x,y,w,c,wc,ink,lw):
        q=f'<path d="M{x} 800V{y}L{x+w*.16:.0f} {y-52}H{x+w*.84:.0f}L{x+w} {y}V800z" fill="{c}" stroke="{ink}" stroke-width="{lw}"/>'+''.join(f'<rect x="{x+w*a:.0f}" y="{y-96}" width="{w*.15:.0f}" height="54" fill="{c}" stroke="{ink}" stroke-width="{lw}"/><path d="M{x+w*a+5:.0f} {y-96}v-16h8v16M{x+w*a+w*.15-13:.0f} {y-96}v-16h8v16" fill="{c}" stroke="{ink}" stroke-width="{lw}"/>' for a in(.2,.64))
        for j in range(4):
            for i in range(2):q+=f'<rect x="{x+w*(.18+i*.4):.0f}" y="{y+34+j*88}" width="{w*.22:.0f}" height="52" fill="{wc if (i+j)%3 else c}" stroke="{ink}" stroke-width="{lw}"/><path d="M{x+w*(.29+i*.4):.0f} {y+34+j*88}v52M{x+w*(.18+i*.4):.0f} {y+60+j*88}h{w*.22:.0f}" stroke="{ink}" stroke-width="{lw*.6}"/>'
        return q
    s+=house(200,440,120,'#98886e','#f3dc9c','#5c5243',3)+house(-20,360,170,'#86654f','#f5d98d','#3c2f27',4)
    s+=fog(W,((110,690,260,70,.75),(170,480,210,36,.4)))
    s+=f'<rect x="300" y="-10" width="420" height="880" fill="#8c5844"/>'
    br=bricks(430,880,38,104,(146,92,70));s+=f'<svg x="296" y="-10" width="430" height="880">{br}</svg><path d="M298 0V860" stroke="{INK}" stroke-width="6"/>'
    s+=stone(372,-10,64,872,'#d5cbb4',16)+f'<path d="M392 0V800M416 0V800" stroke="#a0967e" stroke-width="5"/>'+stone(360,806,88,56,'#ddd4bd',5)+door(436,-360,340,1222)
    s+=f'<circle cx="336" cy="292" r="20" fill="url(#g)" {o5}/><circle cx="336" cy="292" r="7" fill="#efe7d3" stroke="{INK}" stroke-width="3"/>'
    s+=cobbles(300,800,H)+rail(26,262,660,330,7,70)
    s+=stone(236,860,500,66,'#d0c6af')+stone(168,926,560,80,'#c4baa2',18)+stone(96,1006,640,90,'#b8ae97',20)+cobbles(W,1096,H)
    s+=umb(646,868,420,6)+news(505,965,-5,1.15)
    s+=f'<ellipse cx="420" cy="700" rx="420" ry="460" fill="url(#h)"/>'+lamp(288,912-640,640,'38',True,False,False)
    return W,H,s+fog(W,((60,1090,230,44,.55),(560,1200,300,36,.35)))
def doc(w,h,s):return f'<svg xmlns="http://www.w3.org/2000/svg" id="s" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}<g filter="url(#w)">{s}</g></svg>'
if __name__=='__main__':
    O=sys.argv[1]+'/art/'
    for k in(1,2,3):
        for n,(w,h) in(('large',(1920,1080)),('haut',(1000,1500))):open(f'{O}sc{k}-{n}.svg','w').write(doc(w,h,scene(w,h,k)))
        for n,(w,h) in(('pc',(1440,900)),('tel',(460,960))):open(f'{O}cl{k}-{n}.svg','w').write(doc(w,h,close(w,h,k)))
    for k in(1,2):open(f'{O}bks{k}.svg','w').write(doc(*seuil(k)))
    for k in(1,2):open(f'{O}bk{k}.svg','w').write(doc(*back(k)))
