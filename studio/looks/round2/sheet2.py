from PIL import Image
for d in '123':
    a=[Image.open(f'out/{d}{k}.png').convert('RGB') for k in 'cpighm'];H=1400
    a=[i.resize((int(i.width*H/i.height),H)) for i in a];g=50
    o=Image.new('RGB',(sum(i.width+g for i in a)+g,H+2*g),(200,200,200));x=g
    for i in a:o.paste(i,(x,g));x+=i.width+g
    o.save(f'out/new-{d}.png')
a=[Image.open(f'out/new-{d}.png') for d in '123'];w=2000;a=[i.resize((w,int(i.height*w/i.width))) for i in a]
o=Image.new('RGB',(w,sum(i.height for i in a)));y=0
for i in a:o.paste(i,(0,y));y+=i.height
o.save('out/all2.png')
