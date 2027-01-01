"""The papers of the story, made like the manor's: one plain cloth for all, the paper alone on it, nothing lying around.
python3 papers.py <work folder>: writes pics/pn_*.jpg from the manor's own sheets (img/dv*.jpg, drawn by code), cloth turned blue."""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
W=sys.argv[1];I=lambda n:Image.open(f'/home/user/escape-game/img/dv{n}.jpg').convert('RGB')
def blue(im):
    a=np.asarray(im).astype('f4');r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.clip((r-np.maximum(g,b)-38)/30,0,1)[...,None];l=(r/150)[...,None]
    c=np.array([44,74,116],'f4')*l;return Image.fromarray(np.clip(a*(1-m)+c*m,0,255).astype('u1'))
def tint(im,col,box=None):   # the sheet takes another colour, its grain stays
    a=np.asarray(im).astype('f4');m=np.clip((a.min(-1)-120)/50,0,1)[...,None];g=a.mean(-1,keepdims=True)/240
    return Image.fromarray(np.clip(a*(1-m)+np.array(col,'f4')*g*m,0,255).astype('u1'))
def rules(im,ys,x0,x1,col,w=2):
    d=ImageDraw.Draw(im)
    for y in ys:d.line((x0,y,x1,y),fill=col,width=w)
    return im
out=lambda im,n:im.save(f'{W}/pics/pn_{n}.jpg',quality=90)
out(tint(blue(I(19)),(226,222,210)),'news')
out(blue(I(17)),'note');out(blue(I(29)),'fold');out(blue(I(96)),'book');out(blue(I(19)),'sheet')
p=tint(blue(I(19)),(176,200,214));d=ImageDraw.Draw(p)
for k in range(1,20):
    for L in(((88,190+k*82),(1010,190+k*82)),((60+k*52,175),(60+k*52,1740)))[:2]:
        if L[1][0]<1020 and L[1][1]<1760:d.line(L,fill=(160,187,203),width=2)
d.rectangle((86,172,1014,1748),outline=(70,104,136),width=4);out(p,'blue')
