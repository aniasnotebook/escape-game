"""python3 carte.py <received picture> <out.jpg> [x0 x1]: cut (never retouch) to a card, 1100 x 1842, the way that worked for the trunk."""
import sys
from PIL import Image,ImageFilter as F
im=Image.open(sys.argv[1]).convert('RGB')
if len(sys.argv)>3:im=im.crop((int(sys.argv[3])+2,2,int(sys.argv[4])-2,im.height-2))
w,h=im.size;r=1100/1842
if w/h<r:n=round(w/r);y=(h-n)//2;im=im.crop((0,y,w,y+n))
else:n=round(h*r);x=(w-n)//2;im=im.crop((x,0,x+n,h))
im=im.resize((im.width*2,im.height*2),Image.LANCZOS).filter(F.UnsharpMask(1.2,60,2)).resize((1100,1842),Image.LANCZOS).filter(F.UnsharpMask(1.6,70,2));im.save(sys.argv[2],quality=90)
