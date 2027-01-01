"""python3 montage.py <work folder> <out.html> <card>...: the received pictures (pics/nv_ID.jpg) with their texts, side by side"""
import sys,os
W,O,*I=sys.argv[1:];sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.argv=['board.py',W,'--local']
import board as b,texts as T
h='<div class="cards">'
for i in I:
    s=next(x for x in T.S if x['id']==i);h+=f'<div><p class="cap n">{b.amp(s["name"])}</p>{b.card("nv_"+i,b.plate(s["new"],1))}</div>'
open(O,'w').write(b.page_html('x',80+len(I)*468-28,0,h+'</div>'))
