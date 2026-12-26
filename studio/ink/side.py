import sys;from PIL import Image
o,h,*n=sys.argv[1:];h=int(h);I=[]
for x in n:i=Image.open(x if '/' in x else f'i2/{x}.jpg').convert('RGB');I.append(i.resize((round(i.width*h/i.height),h),3))
O=Image.new('RGB',(sum(i.width+8 for i in I),h),'white');x=0
for i in I:O.paste(i,(x,0));x+=i.width+8
O.save(o)
