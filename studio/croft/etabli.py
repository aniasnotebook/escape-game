"""The room behind the cards: a craftsman's working bench, composed from what Gemini already drew for this story (received pictures), so that every object can be recognised.
python3 etabli.py <work folder> writes pics/etabli.jpg (1920 x 1080) and pics/etablit.jpg (1000 x 1500): models for requests 14 and 15, and the room shown in the trial until they arrive."""
import sys,os
import numpy as np,cv2
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
H=os.path.dirname(os.path.abspath(__file__))+'/nano/recus/'
L=Image.LANCZOS
src=lambda f:Image.open(H+f).convert('RGB')
def cut(f,box,inner=None,it=8,m=3,keep=1):
    """an object out of its picture: box = where it is"""
    im=src(f).crop(box);k=3;im=im.resize((im.width*k,im.height*k),L);a=np.array(im)[:,:,::-1].copy();h,w=a.shape[:2];M=np.zeros((h,w),np.uint8)
    cv2.grabCut(a,M,(m*k,m*k,w-2*m*k,h-2*m*k),np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_RECT)
    b=np.where((M==1)|(M==3),255,0).astype(np.uint8)
    b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(b);o=np.zeros_like(b);z=sorted(range(1,n),key=lambda i:-st[i,4])
    for i in z[:keep]:o[lab==i]=255
    c,_=cv2.findContours(o,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(o,c,-1,255,-1)
    im=im.convert('RGBA');im.putalpha(Image.fromarray(o).filter(ImageFilter.GaussianBlur(1.3)));return im
def poly(f,pts,k=3):
    """the same with an outline given by hand"""
    x0,y0=min(p[0] for p in pts),min(p[1] for p in pts);x1,y1=max(p[0] for p in pts),max(p[1] for p in pts);im=src(f).crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k),L).convert('RGBA');m=Image.new('L',im.size);ImageDraw.Draw(m).polygon([((a-x0)*k,(b-y0)*k) for a,b in pts],fill=255);im.putalpha(m.filter(ImageFilter.GaussianBlur(1.2)));return im
import subprocess,tempfile,random
import atelier as A
D='05-D1.webp'
def rack(a,b):   # a length of the real tool board of D1, with the tips that stick out
    im=src(D).crop((a,304,b,384)).resize(((b-a)*3,240),L).convert('RGBA');m=Image.new('L',im.size);d=ImageDraw.Draw(m);d.rectangle((6 if a<80 else 0,27,im.width-(18 if b>466 else 1),211),fill=255)
    for x,y0,x1 in((95,308,104),(141,308,146),(187,308,192),(235,308,238),(282,308,284),(331,308,331),(380,308,380),(430,308,430)):
        if a<x<b:d.polygon([((x-4-a)*3,10),((x+4-a)*3,10),((x1+4-a)*3,229),((x1-3-a)*3,229)],fill=255)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(1)));return im
etau=lambda:poly(D,[(84,487),(84,501),(65,517),(17,517),(17,500),(29,500),(1,499),(1,492),(36,478),(8,478),(7,455),(20,448),(79,448),(81,469),(71,478),(70,487)],4)
lime1=lambda:poly(D,[(124,496),(137,496),(172,516),(179,525),(172,531),(150,520),(124,505)],4)
lime2=lambda:poly(D,[(135,493),(150,493),(200,505),(206,512),(197,519),(175,513),(136,500)],4)
plan=lambda:poly(D,[(376,492),(461,499),(431,537),(346,526)],4)
marteau=lambda:cut('04-B6.webp',(570,590,735,672))
tournevis=lambda:cut('08-A6-A7-A11.webp',(42,306,354,510))
verre=lambda:cut('08-A6-A7-A11.webp',(1155,74,1284,268))
etagere=lambda:poly('04-B6.webp',[(311,402),(523,401),(523,423),(513,427),(513,448),(505,452),(498,430),(345,430),(343,458),(335,457),(328,428),(311,427)],4)
pied=lambda:src(D).crop((411,606,441,770))
def leather(w,h):return None
def overlay(w,h,board,apr,cur,fi):
    """what is still drawn by hand: the blue plate, the apron, the shavings"""
    I=A.INK;O=f'stroke="{I}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"';R=random.Random(3);x,y,k=apr
    hat=lambda p:''.join(f'<path d="M{a} {b}l{c} {e}" stroke="#4e2f18" stroke-width="2.2" opacity=".75" stroke-linecap="round"/>' for a,b,c,e in p)
    ap=f'<g transform="translate({x+7} {y+10}) scale({k})" opacity=".28"><path d="M-62 30L62 30L74 128L118 160V420H-118V160L-74 128z"/></g><g transform="translate({x} {y}) scale({k})"><path d="M-54 34Q-46 -30 0 -34Q46 -30 54 34" fill="none" stroke="{I}" stroke-width="20"/><path d="M-54 34Q-46 -30 0 -34Q46 -30 54 34" fill="none" stroke="#8a5a33" stroke-width="11"/><path d="M0 -62V-38" stroke="{I}" stroke-width="15" stroke-linecap="round"/><path d="M0 -62V-40" stroke="#9aa19e" stroke-width="6" stroke-linecap="round"/><path d="M-62 28Q0 44 62 28Q62 96 78 128Q94 150 118 156Q126 290 116 414Q60 406 30 416Q-10 424 -50 412Q-90 404 -116 414Q-126 290 -118 156Q-94 150 -78 128Q-62 96 -62 28z" fill="url(#ap)" {O}/>'
    ap+=f'<path d="M-52 40Q0 54 52 40Q54 100 72 134M-52 40Q-54 100 -72 134" fill="none" stroke="#e0bd8c" stroke-width="2.6" stroke-dasharray="7 6"/>'+hat([(-100+i*9,392-abs(i-4)*3,7,-34) for i in range(9)]+[(78+i*5,390,5,-46) for i in range(7)]+[(-104+i*5,190,3,34) for i in range(5)]+[(84+i*6,176,3,40) for i in range(5)])
    for c,a in(('#b5793f',-38),('#7c4a2b',-12),('#c99a5a',20)):ap+=f'<path d="M{a} 250V198Q{a+9} 186 {a+18} 198V250z" fill="{c}" {O}/><path d="M{a+2} 226h14" stroke="#d8ab4c" stroke-width="6"/>'
    ap+=f'<path d="M-66 236Q0 248 66 236L62 330Q0 346 -62 330z" fill="#94623a" {O}/><path d="M-57 246Q0 257 57 246L54 322Q0 336 -54 322z" fill="none" stroke="#e0bd8c" stroke-width="2.6" stroke-dasharray="7 6"/>'+hat([(40+i*4,322,3,-30) for i in range(5)])+'<path d="M-30 100Q-38 150 -30 190M34 90Q40 140 30 180M0 352Q-8 380 -2 404" stroke="#6d4526" stroke-width="3.5" fill="none"/></g>'
    cu=''
    for cx,cy,rx,ry,n in cur:
        for i in range(n):
            a,b=cx+R.uniform(-rx,rx),cy+R.uniform(-ry,ry);t=R.uniform(0,360);z=R.uniform(.7,1.25);p=''.join(f'M{-10+j*7} 6C{-16+j*7} -12 {4+j*7} -14 {2+j*7} 2C{1+j*7} 9 {-6+j*7} 8 {-6+j*7} 1' for j in range(1+i%3))
            cu+=f'<g transform="translate({a:.0f} {b:.0f}) rotate({t:.0f}) scale({z:.2f} {z*.8:.2f})" fill="none" stroke-linecap="round"><path d="{p}" stroke="{I}" stroke-width="7"/><path d="{p}" stroke="#eabf58" stroke-width="3.6"/></g>'
    A.R=random.Random(7)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{A.DEFS}<defs><linearGradient id="ap" x2="1" y2=".4"><stop offset="0" stop-color="#b07a4a"/><stop offset=".5" stop-color="#a06b3f"/><stop offset="1" stop-color="#7d5130"/></linearGradient></defs><g filter="url(#w)">{A.board(*board,4,30)}{ap}{cu}{files(fi)}</g></svg>'
def files(L_):
    I=A.INK;O=f'stroke="{I}" stroke-width="4.5" stroke-linejoin="round"';o=''
    for x,y,a,k,c in L_:
        t=''.join(f'<path d="M{104+i*9} {-9+i*.12:.1f}l10 19M{114+i*9} {-9+i*.12:.1f}l-10 19" stroke="#4d5654" stroke-width="1.5"/>' for i in range(20))
        o+=f'<g transform="translate({x} {y}) rotate({a}) scale({k})"><path d="M4 14Q40 24 84 16L320 14V20L84 30Q30 32 4 20z" opacity=".25"/><path d="M0 0Q2 -15 22 -14Q44 -9 62 -12Q74 -13 80 -8V9Q74 14 62 13Q44 10 22 15Q2 16 0 0z" fill="{c}" {O}/><path d="M14 -6Q40 -1 66 -5M12 4Q40 2 70 5" stroke="#5a3417" stroke-width="2" fill="none"/><rect x="78" y="-9" width="14" height="19" fill="url(#g)" {O}/><path d="M92 -5H100V-10H290L322 -5V6L290 11H100V6H92z" fill="#a3aba8" {O}/>{t}<path d="M102 -7H290" stroke="#dfe4e1" stroke-width="2.5"/></g>'
    return o
def render(svg,w,h):
    d=tempfile.mkdtemp();open(d+'/a.html','w').write('<body style="margin:0;background:none">'+svg);open(d+'/a.js','w').write(f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{d}/a.html');await p.screenshot({{path:'{d}/a.png',omitBackground:true}});await b.close()}})()")
    subprocess.run(['node',d+'/a.js'],check=True);return Image.open(d+'/a.png').convert('RGBA')
def mirror(t,w,h):
    o=Image.new('RGB',(w,h));tw,th=t.size;f=t.transpose(Image.FLIP_LEFT_RIGHT)
    for j,y in enumerate(range(0,h,th)):
        for i,x in enumerate(range(0,w,tw)):q=(f if i%2 else t);o.paste(q.transpose(Image.FLIP_TOP_BOTTOM) if j%2 else q,(x,y))
    return o
def put(o,im,x,y,w,a=0,sh=8,flip=False):
    """x, y: top left; w: width on the page"""
    im=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
    if a:im=im.rotate(a,expand=True,resample=Image.BICUBIC)
    im=im.resize((w,round(im.height*w/im.width)),L).filter(ImageFilter.UnsharpMask(1.5,70,2))
    if sh:s=Image.new('RGBA',(im.width+40,im.height+40));s.paste((30,18,8,120),(20,20),im.getchannel('A').point(lambda v:v*.45));s=s.filter(ImageFilter.GaussianBlur(6));o.paste(s,(x-20+sh,y-20+sh),s)
    o.paste(im,(x,y),im)
def room(tall):
    w,h=(1000,1500) if tall else (1920,1080);by,top,e=(1190,190,72) if tall else (800,176,66)
    k=2.36;t=src(D).crop((54,98,470,302));o=mirror(t.resize((round(t.width*k),round(t.height*k)),L).filter(ImageFilter.UnsharpMask(1.5,60,2)),w,h)
    o=ImageEnhance.Brightness(o).enhance(1.03)
    # under the bench: shade, and its thick legs
    u=ImageEnhance.Brightness(o.crop((0,0,w,h-by))).enhance(.34);o.paste(u,(0,by))
    T=src('09-A12-E2-E4.webp');wo=mirror(T.crop((3,622,441,700)).resize((1020,top),L).filter(ImageFilter.UnsharpMask(2,70,2)),w,top);ed=ImageEnhance.Brightness(mirror(T.crop((3,640,441,670)).resize((1020,e),L).filter(ImageFilter.UnsharpMask(2,70,2)),w,e)).enhance(.66)
    # the same brown as the bench of D1, not the red of the parlour
    q=lambda im:Image.merge('RGB',[c.point(lambda v,m=m:min(255,int(v*m))) for c,m in zip(im.split(),(.98,1.14,1.12))])
    lg=pied();lw=96 if tall else 130;lg=q(lg.resize((lw,round(lg.height*lw/lg.width)),L))
    for x in(30,w-30-lw):o.paste(lg,(x,by+top+e-4))
    d=ImageDraw.Draw(o);d.line((0,by+top+e+2,w,by+top+e+2),fill=(20,14,9),width=12);o.paste(q(wo),(0,by));o.paste(q(ed),(0,by+top));
    for y,z in((by,6),(by+top,6),(by+top+e,7)):d.line([(x,y+round(2*np.sin(x/37)+1.5*np.sin(x/11))) for x in range(0,w+8,8)],fill=(29,20,14),width=z)
    R=random.Random(4)
    for _ in range(w//26):
        x,y=R.randint(0,w),R.randint(by+14,by+top-10);d.line((x,y,x+R.randint(-46,50),y+R.randint(-12,12)),fill=(92,58,32),width=R.choice((2,2,3)))
    g=verre()
    if tall:
        put(o,rack(70,262),22,1050,340,sh=6)
        for x in(520,636,752):put(o,g,x,1062,108,sh=7)
        v=render(overlay(w,h,(150,95,710,937),(74,330,.56),[(318,1262,60,18,10),(600,1330,50,14,6)],[(640,1262,14,.98,'#b5793f'),(700,1350,-4,.9,'#7c4a2b')]),w,h);o.paste(v,(0,0),v)
        put(o,etau(),24,1166,236);put(o,marteau(),300,1274,270,sh=5);put(o,plan(),800,1204,186,sh=4)
    else:
        put(o,rack(70,262),22,82,344,sh=7)
        put(o,etagere(),1574,300,334,sh=8)
        for x in(1596,1690,1784):put(o,g,x,148,108,sh=5)
        put(o,rack(262,472),1580,520,322,sh=7)
        v=render(overlay(w,h,(395,62,1160,714),(192,300,.95),[(400,930,80,20,15),(360,850,40,14,5),(1180,930,60,14,7)],[(500,842,7,1.05,'#b5793f'),(520,934,-4,1,'#7c4a2b')]),w,h);o.paste(v,(0,0),v)
        put(o,etau(),40,768,270);put(o,marteau(),890,812,290,sh=5);put(o,plan(),1250,818,340,sh=5);put(o,tournevis(),1640,806,240,-8,sh=4)
    return o
if __name__=='__main__':
    for n,t in(('etabli',0),('etablit',1)):room(t).save(f'{sys.argv[1]}/pics/{n}.jpg',quality=92)
