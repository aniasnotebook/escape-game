"""Sketch of the room behind the cards: a craftsman's working bench, as far as possible from the manor's desk (no shelves on the left, no drawers, no lamp).
python3 etabli.py <work folder> writes pics/etabli.svg (1920 x 1080) and pics/etablit.svg (1000 x 1500)"""
import sys,math,random
import atelier as A
from atelier import INK,DEFS,st,wood,board,tools,vice
R=random.Random(11);A.R=random.Random(7)
O=f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
G='fill="url(#g)"'
def wall(w,h,bh=46,bw=124):
    s=f'<rect width="{w}" height="{h}" fill="#a89d88"/>'
    for j in range(int(h/bh)+1):
        for i in range(-1,int(w/bw)+2):
            q=R.uniform(.95,1.04);c='#%02x%02x%02x'%tuple(min(255,int(v*q)) for v in((212,203,184) if R.random()>.07 else (186,142,116)))
            s+=f'<rect x="{i*bw+(j%2)*bw/2+2:.0f}" y="{j*bh+2}" width="{bw-5}" height="{bh-5}" rx="5" fill="{c}" stroke="#8b806c" stroke-width="1.8"/>'
    return s
def bench(w,y,d,e,h,cx,rx):
    """a slab of old wood seen from a little above: y its back, d its depth, e the thickness of its front edge; a half-round cut in the front at cx, with the leather that catches the brass"""
    f=y+d;s=f'<rect x="0" y="{f}" width="{w}" height="{h-f}" fill="#3a2b20"/>'
    for x in(w*.03,w*.9):s+=wood(int(x),f+e-6,int(w*.07),h-f,'#6b4a2e','#452e1a',v=True)
    s+=f'<path d="M{w*.1:.0f} {h-22}H{w*.9:.0f}" stroke="{INK}" stroke-width="34"/><path d="M{w*.1:.0f} {h-22}H{w*.9:.0f}" stroke="#6b4a2e" stroke-width="25"/>'
    s+=f'<rect x="0" y="{y-16}" width="{w}" height="18" fill="#000" opacity=".22"/><rect x="-10" y="{y}" width="{w+20}" height="{d}" fill="#b08452" {O}/>'
    ys=[y,y+d*.2,y+d*.46,y+d*.76,f]
    for k,t in enumerate(ys[1:-1]):s+=f'<path d="M0 {t:.0f}Q{w/2} {t+5:.0f} {w} {t-2:.0f}" stroke="#5a3d22" stroke-width="{3.5+k*.8}" fill="none"/>'
    for a,b in zip(ys,ys[1:]):
        for x in(R.uniform(.1,.4)*w,R.uniform(.55,.95)*w):s+=f'<path d="M{x:.0f} {a+3:.0f}V{b-3:.0f}" stroke="#5a3d22" stroke-width="3"/>'
    for _ in range(int(w/13)):
        t=R.uniform(y+6,f-5);a=R.uniform(0,w*.92);l=R.uniform(40,240);s+=f'<path d="M{a:.0f} {t:.0f}q{l/2:.0f} {R.uniform(-4,4):.0f} {l:.0f} 0" fill="none" stroke="#7c5630" stroke-width="{R.uniform(1,2.6):.1f}" opacity=".6"/>'
    for _ in range(int(w/36)):   # saw cuts and scratches
        t=R.uniform(y+12,f-10);a=R.uniform(0,w);s+=f'<path d="M{a:.0f} {t:.0f}l{R.uniform(-40,46):.0f} {R.uniform(-9,9):.0f}" stroke="#4b3119" stroke-width="2.4" opacity=".7"/>'
    for _ in range(4):   # dark rings left by pots
        a,t,r=R.uniform(.05,.95)*w,R.uniform(y+.3*d,f-.25*d),R.uniform(26,44);s+=f'<ellipse cx="{a:.0f}" cy="{t:.0f}" rx="{r:.0f}" ry="{r*.36:.0f}" fill="none" stroke="#5f3f20" stroke-width="5" opacity=".4"/>'
    # front edge, chipped
    p=f'M-10 {f}';x=0
    s+=f'<rect x="-10" y="{f}" width="{w+20}" height="{e}" fill="#85603a" {O}/>'
    for _ in range(int(w/20)):a,t=R.uniform(0,w),R.uniform(f+6,f+e-5);s+=f'<path d="M{a:.0f} {t:.0f}h{R.uniform(30,150):.0f}" stroke="#54381e" stroke-width="2" opacity=".6"/>'
    for _ in range(int(w/170)):a=R.uniform(0,w);l=R.uniform(14,34);s+=f'<path d="M{a:.0f} {f-2}q{l/2:.0f} {R.uniform(9,18):.0f} {l:.0f} 0z" fill="#5e4023" stroke="{INK}" stroke-width="3"/>'
    # the cut and its leather
    ry=d*.62
    s+=f'<path d="M{cx-rx} {f+e+4}V{f}A{rx} {ry:.0f} 0 0 1 {cx+rx} {f}V{f+e+4}z" fill="#5d4026" {O}/><path d="M{cx-rx+20} {f+4}A{rx-20} {ry-20:.0f} 0 0 1 {cx+rx-20} {f+4}Q{cx+rx*.72:.0f} {f+e+46} {cx} {f+e+52}Q{cx-rx*.72:.0f} {f+e+46} {cx-rx+20} {f+4}z" fill="#9a6a42" {O}/>'
    s+=f'<path d="M{cx-rx+34} {f+6}A{rx-34} {ry-34:.0f} 0 0 1 {cx+rx-34} {f+6}" fill="none" stroke="#e2c69a" stroke-width="3" stroke-dasharray="10 8"/><path d="M{cx-rx*.5:.0f} {f+8}Q{cx-rx*.3:.0f} {f+e*.8:.0f} {cx-rx*.1:.0f} {f+e+30}M{cx+rx*.55:.0f} {f+6}Q{cx+rx*.4:.0f} {f+e*.7:.0f} {cx+rx*.2:.0f} {f+e+28}" stroke="#6d4526" stroke-width="5" fill="none"/>'
    return s+curls(cx,f+e*.5,rx*.5,e*.4,12)
def curls(x,y,rx,ry,n):
    s=''
    for _ in range(n):
        a,b,k,t=x+R.uniform(-rx,rx),y+R.uniform(-ry,ry),R.uniform(.6,1.25),R.uniform(0,360);p=('M-9 5C-16 -8 2 -16 9 -6C14 3 3 11 -2 4C-5 -1 2 -5 4 -1','M-12 2C-6 -12 10 -9 9 1C8 8 -1 7 0 1')[_%2]
        s+=f'<g transform="translate({a:.0f} {b:.0f}) rotate({t:.0f}) scale({k:.2f} {k*.75:.2f})" fill="none" stroke-linecap="round"><path d="{p}" stroke="{INK}" stroke-width="7"/><path d="{p}" stroke="#e6bb55" stroke-width="3.4"/></g>'
    return s
def g(x,y,k,s,a=0):return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a}) scale({k})">{s}</g>'
SH='<ellipse cx="{}" cy="{}" rx="{}" ry="{}" fill="#000" opacity=".25"/>'
def apron():
    return f'<path d="M0 -46q20 -4 18 18q-2 20 -22 14" fill="none" stroke="{INK}" stroke-width="13"/><path d="M0 -46q20 -4 18 18q-2 20 -22 14" fill="none" stroke="#7d8683" stroke-width="6"/><path d="M-52 24Q-6 -40 52 24" fill="none" stroke="{INK}" stroke-width="17"/><path d="M-52 24Q-6 -40 52 24" fill="none" stroke="#7c5230" stroke-width="9"/><path d="M-64 20Q0 40 64 18L72 110L112 142Q120 300 108 404Q50 392 20 408Q-20 394 -106 402Q-122 300 -112 142L-72 112z" fill="#9a6a42" {O}/><path d="M-60 246Q0 262 62 244L58 330Q0 346 -58 330z" fill="#8a5d38" {O}/><path d="M0 254V338M-40 60Q-52 150 -72 210M44 62Q60 170 84 300M-20 120Q-26 180 -14 226" stroke="#6d4526" stroke-width="4" fill="none"/><path d="M-34 250l6 -52h10l4 52M12 250l-4 -70h12l2 70" fill="#a9713f" {O}/>'
def glass():   # the egg-shaped glass of a lamp, open at both ends, waiting on a peg
    return f'<path d="M-24 -10C-78 46 -86 128 -40 190H40C86 128 78 46 24 -10z" fill="url(#v)" {O}/><ellipse cx="0" cy="-10" rx="24" ry="8" fill="#f2f6f2" {O}/><path d="M-40 190Q-44 200 -40 210Q0 226 40 210Q44 200 40 190Q0 206 -40 190z" fill="#cfdedc" {O}/><path d="M-50 70Q-62 106 -46 148M-36 62Q-44 84 -42 100" stroke="#f9fbf7" stroke-width="7" fill="none" stroke-linecap="round"/>'
def coil():
    s=''
    for i in range(5):s+=f'<ellipse cx="{i*3-6}" cy="{i*2}" rx="{62-i*5}" ry="{70-i*5}" fill="none" stroke="{INK}" stroke-width="9"/><ellipse cx="{i*3-6}" cy="{i*2}" rx="{62-i*5}" ry="{70-i*5}" fill="none" stroke="#d3a244" stroke-width="5"/>'
    return f'<path d="M-4 -82v22" stroke="{INK}" stroke-width="13"/>'+s+f'<path d="M-30 52l16 26M30 50l-14 26" stroke="#5a3d22" stroke-width="9"/>'
def hammer():return f'<path d="M0 6L206 -6L208 12L0 24z" fill="#c98f55" {O}/><path d="M196 -40H232Q240 0 232 44H200Q190 0 196 -40z" fill="#7d8683" {O}/><path d="M200 -28h26" stroke="#c2c8c5" stroke-width="5"/>'
def file_(c='#b98049'):return f'<path d="M0 0Q30 -14 74 -7V11Q30 18 0 8z" fill="{c}" {O}/><rect x="74" y="-7" width="14" height="18" {G} {O}/><path d="M88 -6H236L252 2L236 10H88z" fill="#939b99" {O}/>'+''.join(f'<path d="M{100+i*13} 9l9 -13" stroke="#59625f" stroke-width="2.4"/>' for i in range(10))
def roll():   # leather roll of fine tools
    s=f'<path d="M0 0L300 -12L330 66L-18 80z" fill="#8a5d38" {O}/><path d="M-10 46L322 32" stroke="#e2c69a" stroke-width="3" stroke-dasharray="9 7"/><path d="M300 -12q28 -6 34 16q20 60 6 72q-10 8 -24 -8" fill="#a5754a" {O}/>'
    for i in range(7):
        x=20+i*39;c=('#b98049','#7c4a2b','#c79a58')[i%3];s+=f'<path d="M{x+4} 40L{x+1} {-22-(i*17)%23}H{x+13}L{x+15} 40z" fill="#9aa2a0" {O}/><path d="M{x-2} 36H{x+21}L{x+18} 70Q{x+9} 76 {x+1} 70z" fill="{c}" {O}/>'
    return s
def oilcan():return SH.format(6,2,62,13)+f'<path d="M-48 0Q-54 -40 -18 -62H18Q54 -40 48 0Q0 12 -48 0z" {G} {O}/><path d="M-10 -62L-6 -84L66 -150L72 -144L12 -62z" {G} {O}/><path d="M-46 -20q-44 -14 -24 -46q16 -18 46 -2" fill="none" stroke="{INK}" stroke-width="13"/><path d="M-46 -20q-44 -14 -24 -46q16 -18 46 -2" fill="none" stroke="#d3a244" stroke-width="6"/>'
def cap():return SH.format(4,2,74,14)+f'<path d="M-66 0Q-62 -66 -18 -78L-10 -100H10L18 -78Q62 -66 66 0Q0 18 -66 0z" {G} {O}/><path d="M-60 -18Q0 2 60 -18" stroke="#7a5420" stroke-width="4" fill="none"/>'
def tin():
    s=SH.format(4,4,64,15)+f'<path d="M-54 -30V0Q0 18 54 0V-30z" fill="#8c9592" {O}/><ellipse cx="0" cy="-30" rx="54" ry="15" fill="#4f5855" {O}/>'
    for i,(x,y) in enumerate(((-30,-32),(-10,-26),(12,-33),(32,-30),(0,-36))):s+=f'<circle cx="{x}" cy="{y}" r="8" fill="#b9bfbc" stroke="{INK}" stroke-width="3"/><path d="M{x-5} {y+2-i%3}h10" stroke="{INK}" stroke-width="2.4"/>'
    return s
def vise():
    c='#7d8683';return SH.format(0,2,120,16)+f'<path d="M-78 0Q-70 -26 -34 -30V-52H46V-30Q84 -26 92 0z" fill="#59625f" {O}/><path d="M-20 -52V-74H-60Q-84 -80 -84 -112V-128H-22V-96H30V-128H92V-112Q90 -78 62 -74H30V-52z" fill="{c}" {O}/><rect x="-26" y="-134" width="16" height="36" fill="#aab1ae" {O}/><rect x="20" y="-134" width="16" height="36" fill="#aab1ae" {O}/><path d="M92 -96H150" stroke="{INK}" stroke-width="21"/><path d="M92 -96H148" stroke="#9aa19e" stroke-width="12"/><path d="M150 -140V-46" stroke="{INK}" stroke-width="16"/><path d="M150 -138V-50" stroke="#9aa19e" stroke-width="7"/><circle cx="150" cy="-140" r="9" fill="{c}" {O}/><circle cx="150" cy="-46" r="9" fill="{c}" {O}/><path d="M-10 -116H20" stroke="{INK}" stroke-width="24"/><path d="M-10 -116H20" stroke="#e0b24d" stroke-width="15"/>'
def sheet():return f'<path d="M0 0L250 -10L286 78L-30 92z" fill="#4f7296" {O}/><path d="M250 -10q26 -2 30 14q24 60 20 74q-6 12 -16 0" fill="#7d9bb8" {O}/><g fill="none" stroke="#dbe7ee" stroke-width="3.5"><ellipse cx="86" cy="40" rx="38" ry="24"/><ellipse cx="86" cy="40" rx="22" ry="13"/><path d="M168 20h60M166 38h74M164 56h52"/></g>'
def rag():return f'<path d="M0 8Q40 -22 92 -6Q150 -26 176 10Q196 44 150 56Q96 74 48 58Q-22 54 0 8z" fill="#3d6a55" {O}/><path d="M20 18Q66 10 92 34M150 8Q120 20 118 48M44 50Q60 34 52 26" stroke="#26483a" stroke-width="4" fill="none"/>'
def rods(h):   # brass tubes and rods standing in the corner
    s=''
    for i,(x,t,w_) in enumerate(((0,0,16),(24,-40,11),(44,30,22),(74,-14,12),(94,60,17))):s+=f'<path d="M{x+i*3} {t}H{x+i*3+w_}L{x+w_} {h}H{x}z" {G} {O}/><ellipse cx="{x+i*3+w_/2}" cy="{t}" rx="{w_/2}" ry="4" fill="#5d4217" stroke="{INK}" stroke-width="3"/>'
    return s
def stump():return SH.format(4,2,84,16)+f'<path d="M-74 -52L-80 0Q0 20 80 0L74 -52z" fill="#8a6238" {O}/><ellipse cx="0" cy="-52" rx="74" ry="19" fill="#c69a63" {O}/><ellipse cx="0" cy="-52" rx="46" ry="11" fill="none" stroke="#8a6238" stroke-width="3"/><ellipse cx="0" cy="-52" rx="20" ry="5" fill="none" stroke="#8a6238" stroke-width="3"/><path d="M-26 -58Q-22 -96 0 -98Q22 -96 26 -58Q0 -48 -26 -58z" {G} {O}/>'
def scene(tall):
    w,h=(1000,1500) if tall else (1920,1080);s=wall(w,h)+f'<rect width="{w}" height="{h}" fill="url(#sun)"/>'
    if tall:
        bx,by,bw,bh=150,95,710,937;y,d,e=1200,165,58
        s+=board(bx,by,bw,bh,4,30)
        s+=g(74,250,.55,apron())+tools(20,1066,430,.8)
        s+=wood(560,1054,420,22,'#7f5a37')+''.join(g(x,1092,.4,glass()) for x in(606,676,746))+g(72,700,.72,coil())
        s+=g(890,520,.9,rods(760))
        s+=bench(w,y,d,e,h,310,150)
        s+=g(742,1292,.95,vise())+g(70,1262,.72,stump())+g(392,1232,.62,roll())+g(520,1322,.62,sheet())+g(905,1330,.7,oilcan())+g(12,1336,.56,hammer(),4)+curls(560,1290,90,20,7)+curls(840,1330,40,20,4)
    else:
        bx,by,bw,bh=395,62,1160,714;y,d,e=806,158,58
        s+=board(bx,by,bw,bh,4,30)
        s+=tools(24,70,340,1.12)+g(190,386,.93,apron())
        s+=wood(1590,70,312,24,'#7f5a37')+''.join(g(x,118,.74,glass()) for x in(1672,1820))+g(1690,470,1.05,coil())+g(1800,400,1,rods(430))
        s+=bench(w,y,d,e,h,420,210)
        s+=g(150,880,1,stump())+g(20,946,.72,hammer(),-5)+g(690,852,1,roll())+g(1120,858,.95,sheet())+g(1530,916,.98,vise())+g(1760,900,1,oilcan())+g(1000,938,1,tin())+g(720,944,.9,file_('#7c4a2b'),-3)+g(1770,930,.7,rag())+curls(1400,930,90,18,9)+curls(330,870,110,16,6)
    light='<radialGradient id="sun" cx=".3" cy="-.1" r="1.2"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".45"/><stop offset=".6" stop-color="#ffe9b0" stop-opacity=".06"/><stop offset="1" stop-color="#3a2410" stop-opacity=".2"/></radialGradient>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}<defs>{light}</defs><g filter="url(#w)">{s}</g></svg>'
if __name__=='__main__':
    for n,t in(('etabli',0),('etablit',1)):open(f'{sys.argv[1]}/pics/{n}.svg','w').write(scene(t))
