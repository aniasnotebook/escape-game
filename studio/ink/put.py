"""finals into the game: python3 put.py NAME ...   (graded picture -> img, number positions -> positions.json)"""
import sys,json,os,shutil
G='/home/user/escape-game';P=json.load(open(G+'/src/positions.json'));AS={'n1':'tEn'}
for n in sys.argv[1:]:
    s=AS.get(n,n)
    if not os.path.exists(f'i2/{s}_g.jpg'):print('no picture',n);continue
    shutil.copy(f'i2/{s}_g.jpg',f'{G}/img/{n}.jpg')
    r=json.load(open(f'r/{s}.json')) if os.path.exists(f'r/{s}.json') else {}
    if r:P[n]=r
open(G+'/src/positions.json','w').write('{\n'+',\n'.join(json.dumps(k)+': '+json.dumps(v) for k,v in P.items())+'\n}\n')
