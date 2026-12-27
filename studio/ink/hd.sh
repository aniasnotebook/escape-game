#!/bin/bash
# hd.sh FILE SCENE NAME : the same drawing, twice as fine, 1100 px wide -> hd/NAME.jpg
cd "$(dirname "$0")"; export INK=1 TH=2 PV=200 SM=${SM:-4}
for f in lucie5.py lampes6.py; do [ $1 != $f ] && grep -q "^def $2(" $f 2>/dev/null && exit 0; done
timeout 1500 python3 $1 $2 2>&1 | grep -E "^OK|Error" | cut -c1-80; for try in 1 2 3 4 5 6; do flock hd/.lock python3 inkbd_x.py $3 2>&1 | tail -1; [ i2/$3.jpg -nt x/$3.exr ] && break; [ -f x/$3.exr ] || break; sleep $((20+RANDOM%40)); done
[ i2/$3.jpg -nt x/$3.exr ] || { echo "FAILED $3"; exit 0; }; rm -f x/$3.exr; python3 grade.py $3; [ $3 = k52 ] && python3 night52.py
python3 - $3 <<'P'
import sys;from PIL import Image,ImageChops,ImageStat
n=sys.argv[1];i=Image.open(f'i2/{n}_g.jpg').convert('RGB');w=1100;j=i.resize((w,round(w*i.height/i.width)),Image.LANCZOS);j.save(f'hd/{n}.jpg',quality=84,optimize=True)
o=Image.open(f'/home/user/escape-game/img/{n}.jpg').convert('RGB');s=(200,round(200*o.height/o.width));d=ImageStat.Stat(ImageChops.difference(o.resize(s),j.resize(s)).convert('L')).mean[0]
import os;print(n,i.size,'diff %.1f'%d,os.path.getsize(f'hd/{n}.jpg')//1000,'KB was',os.path.getsize(f'/home/user/escape-game/img/{n}.jpg')//1000)
P
