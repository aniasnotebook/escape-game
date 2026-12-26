"""is it on par? finished cards beside the two approved drawings, same height, four at a time
python3 par.py OUTPREFIX FOLDER CARD ...      -> OUTPREFIX1.png, OUTPREFIX2.png ..."""
import sys;from PIL import Image
def g(p,h=860,b=None):
    i=Image.open(p).convert('RGB');i=i.crop(b) if b else i;return i.resize((round(i.width*h/i.height),h),3)
o,d,*n=sys.argv[1:];A=[g('keep/salon_ink.jpg'),g('keep/guests.jpg',b=(0,0,540,782))]
for k in range(0,len(n),4):
    I=A+[g(f'{d}/{x}.jpg') for x in n[k:k+4]];W=sum(i.width+8 for i in I);O=Image.new('RGB',(W,860),'white');x=0
    for i in I:O.paste(i,(x,0));x+=i.width+8
    O.save(f'{o}{k//4+1}.png');print(o,k//4+1,n[k:k+4])
