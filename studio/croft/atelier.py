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
def doc(w,h,s):return f'<svg xmlns="http://www.w3.org/2000/svg" id="s" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}<g filter="url(#w)">{s}</g></svg>'
if __name__=='__main__':
    O=sys.argv[1]+'/art/'
    for k in(1,2,3):
        for n,(w,h) in(('large',(1920,1080)),('haut',(1000,1500))):open(f'{O}sc{k}-{n}.svg','w').write(doc(w,h,scene(w,h,k)))
        for n,(w,h) in(('pc',(1440,900)),('tel',(460,960))):open(f'{O}cl{k}-{n}.svg','w').write(doc(w,h,close(w,h,k)))
    for k in(1,2):open(f'{O}bk{k}.svg','w').write(doc(*back(k)))
