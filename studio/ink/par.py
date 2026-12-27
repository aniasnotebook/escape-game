"""is it on par? every named card beside the two approved drawings, same height: python3 par.py OUT.png CARD ..."""
import sys;from PIL import Image
def g(p,h=860,b=None):
    i=Image.open(p).convert('RGB');i=i.crop(b) if b else i;return i.resize((round(i.width*h/i.height),h),3)
o,*n=sys.argv[1:];I=[g('keep/salon_ink.jpg'),g('keep/guests.jpg',b=(0,0,540,782))]+[g(f'i2/{x}_g.jpg') for x in n];W=sum(i.width+8 for i in I);O=Image.new('RGB',(W,860),'white');x=0
for i in I:O.paste(i,(x,0));x+=i.width+8
O.save(o)
