"""lays the painter's pencil drawing (sketch.png) on her page: i2/v93_g.jpg, and the double-size picture for looking closely"""
from PIL import Image,ImageFilter
import numpy as np
b=Image.open('i2/v93_g.jpg').convert('RGB');s=Image.open('sketch.png').convert('RGB');w,h=s.size;s=s.crop((0,int(h*.115),w,h))
def lay(k):
    B=b.resize((800*k,1340*k),3);a=np.asarray(B).astype('f4')/255;x0,y0,W=[v*k for v in(66,96,668)];H=round(W*s.height/s.width);q=np.asarray(s.resize((W,H),3)).astype('f4')/255;q=(q/np.array([240,228,200])*255).clip(0,1);q=1-(1-q)*1.25;q=q.clip(.08,1)
    a[y0:y0+H,x0:x0+W]*=q;return Image.fromarray((a.clip(0,1)*255).astype('u1'))
lay(1).save('i2/v93_g.jpg',quality=93);lay(2).save('i2/v93_x.jpg',quality=88)
