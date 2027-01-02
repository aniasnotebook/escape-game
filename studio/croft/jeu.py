"""SPOILERS. Writes the game's story file from texts.py, the one place where the words live, and cuts the received pictures into img/.
python3 jeu.py [work folder]: src/stories/3-lamps.js, img/w*.jpg (received pictures), img/lp*.jpg (papers). English: to come once the French is settled; until then both languages say the same thing."""
import json,os,re,sys,shutil
import texts as T
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));I=R+'/img/'
S={s['id']:s for s in T.S}
NUM={i:s['card'] for i,s in S.items()};NUM.update(C3=49,C4=46,F4=71)
RED={r[0]:100+int(r[0][1:]) for r in T.R}
OBJ={'A6','A7','B4','C1','E2','E4'};USE={'A5','A8','B1','B3','B7','C2','A9','D5','F1'}
NEED=dict(A2=['A1'],A3=['A4!'],A11=['A10!'],B2=['B1!'],B6=['B5!'],C3=['C2!','A4!'],C4=['C3!'],D1=['C5!','B8!'],E1=['D3!'],E2=['E1!'],E4=['E3!'],F1=['E4','D4'],F3=['F2'])
OUT=dict(A2=['A1'],A11=['A5','A10'],B2=['B1'],B6=['B3','B5'],C4=['C3'],D1=['C4','C5'],E1=['D3'],E2=['E1'],E4=['E3'],F2=['F1'])
GO=dict(A4='A3',A10='A11',B5='B6',C3='C4',E1='E2',E3='E4')
MACH=dict(A4='huit',A9='fil',A10='vis',B1='chiffre',B5='tambour',B7='plis',B8='trous',C2='encres',C3='rue',C5='blink',D3='tri',E1='vis',E3='cinq',F3='faux')
nom=T.nom
def html(x):
    if isinstance(x,tuple):return f'<h5>Votre mission</h5><p>{nom(x[1])}</p>'
    return '<p>'+nom(x).replace('<i>','<i class="nn">')+'</p>'
def lay(t,sub,ps):return f'<h4>{nom(t)}</h4>'+(f'<h6>{nom(sub)}</h6>' if sub else '')+''.join(map(html,ps))
def cq(s):return re.sub(r'(-?[\d.]+)px',lambda m:f'{float(m[1])/4.4:.2f}cqw',s)   # the papers were drawn on a card 440 px wide
def doc(i,s):
    d=s.get('doc');p=lambda x:f'<p>{nom(x)}</p>'
    if i=='A3':return 'news',f'<div class="mast">Le Courrier de Londres</div><p class="dl"><span>{d[1]}</span><span>Un penny</span></p><div class="hl">{nom(d[0])}</div><div class="cols" lang="fr">'+''.join(map(p,d[2]))+'</div>'
    if i=='A4':return 'note',f'<h3>{nom(d[0])}</h3><h6>{nom(d[1])}</h6>'+''.join(f'<div class="ln"><b>{a}</b><span>{nom(x)}</span></div>' for a,x in d[2])+f'<div class="ln"><span>{nom(d[3])}</span></div>'
    if i=='D4':
        a,b=d[3].split('|');return 'book',f'<h3>{nom(d[0])}</h3>'+''.join(f'<div class="ord"><b>{x}</b>{nom(y)}</div>' for x,y in d[2])+f'<div class="ord">{nom(a)}<em>{nom(b)}</em></div>'
    if i=='D2':return 'blue',f'<h3>{nom(d[0])}</h3><p>{nom(d[2][0])}</p><img src="img/lpvalve.png" alt=""><p class="sg">{nom(d[2][2])}</p>'
    if i=='C2':return 'sheet',f'<p class="eli">{nom(d[2][0])}</p>'
    if i=='B7':return 'fold','<div class="pb">'+''.join(map(p,s['new'][2]))+'</div>'
    if i=='A9':return 'sheet',f'<h3>{nom(s["new"][0])}</h3><div class="pb">'+''.join(map(p,s['new'][2]))+'</div>'
def main():
    W=sys.argv[1] if len(sys.argv)>1 else None
    if W:
        for n in('news','note','fold','book','sheet','blue'):shutil.copy(f'{W}/pics/pn_{n}.jpg',f'{I}lp{n}.jpg')
        shutil.copy(W+'/pics/pn_valve.png',I+'lpvalve.png');shutil.copy(W+'/pics/traces.png',I+'ltraces.png')
        for f in os.listdir(W+'/pics'):
            m=re.match(r'nv_([A-Z]\d+)\.jpg$',f)
            if m:shutil.copy(f'{W}/pics/{f}',f"{I}w{'back' if m[1]=='K3' else {**NUM,**RED}[m[1]]}.jpg")
    im=lambda n,old:f'w{n}' if os.path.exists(f'{I}w{n}.jpg') else old
    two=lambda x:[x,x];C={}
    nid=lambda k:f'done{NUM[k[:-1]]}' if k.endswith('!') else NUM[k]
    for i,s in S.items():
        if i=='F4':continue
        n=NUM[i];c=dict(t='start' if i=='A1' else 'end' if i=='F3' else 'obj' if i in OBJ else 'use' if i in USE else 'place',n=two(nom(s['name'])))
        d=doc(i,s)
        if d:c.update(img='lp'+d[0],pap='lp '+d[0],doc=two(d[1]))
        else:
            old={'C3':'k47','C4':'k47','B8':'k45'}.get(i,f'k{s["card"]}')
            if i=='E1':old='w26c' if os.path.exists(I+'w26c.jpg') else old
            c.update(img=im(n,old),lay=two(lay(*s['new'])))
        if i in NEED:c['need']=[nid(k) for k in NEED[i]]
        if i in OUT:c['out']=[NUM[k] for k in OUT[i]]
        if 'back' in s:c['back']=two(nom(s['back']))
        h=s.get('hints') or (s['stages'][0][1] if s.get('stages') else None)
        if h:c['h']=two([nom(x) for x in h])
        if i in MACH:
            r={a:b for a,_,b in s.get('rows',[])};m=dict(k=MACH[i],win=two(nom(r.get('Réussi',''))))
            if i in GO:m['go']=NUM[GO[i]]
            if i in('A4','D3','F3','B8'):pass
            c['mach']=m
        if i in('B1','B7','C2','A9'):c['overlay']={'B1':'bande','B7':'plis','C2':'encres','A9':'plan'}[i]
        C[n]=c
    C[NUM['A9']]['mach']['after']=[NUM['D4']];C[NUM['D3']]['mach']['after']=[NUM['D2']]
    f=C[70];f['endpic']=im(71,'k71');f['q']=[];f['end']=two('<br>'.join(nom(x) for x in S['F4']['end']))
    # a wrong try shows the new picture of the card it was made on
    AS=dict(R2=28,R7=28,R3=56,R12=56,R5=21,R6=34,R9=34,R8=17,R11=17,R13=63,R14=11,R21=115,R22=5)
    for i,tr,_,pic,t,_,tx in T.R:C[RED[i]]=dict(t='no',img=im(RED[i],im(AS.get(i,0),pic)),n=two(nom(t)),lay=two(f'<p>{nom(tx)}</p>'))
    J=lambda x:json.dumps(x,ensure_ascii=False)
    A=T.AFF;o='/* SPOILERS. Written by studio/croft/jeu.py from studio/croft/texts.py: change the words there, never here. */\nSTORIES.l={\n'
    o+=f" poster:{{bg:'#2c4a74',ink:'#fff',at:'50% 30%'}},look:'manor',ton:'lampe',tagline:{J(two(nom(A['but'])))},name:{J(two(nom(A['n'])))},when:['London, 1895','Londres, 1895'],pitch:{J(two(nom(A['x'])))},\n"
    o+=" theme:{e:'#c9973a',d:'#1d3353',d2:'#2c4a74'},back:'"+('wback' if os.path.exists(I+'wback.jpg') else 'bl')+"',table:'zl',cover:'"+C[1]['img']+"',ink:'#c9973a',bag:{items:[]},\n"
    r2={a:b for a,_,b in S['F2']['rows']};o+=f" ready:{J(two(nom(r2['Message, une seule fois'])))},\n cards:{{\n"+',\n'.join(f' {n}:{J(c)}' for n,c in sorted(C.items()))+'},\n'
    o+=f" nb:{J({**{k:v for k,v in NUM.items() if k!='F4'},**RED})},\n"
    o+=f" rows:{J({i:{a:nom(b) for a,_,b in s['rows']} for i,s in S.items() if s.get('rows')})},\n"
    o+=f" ind:{J({i:dict(h=[nom(x) for x in s.get('hints',[])],st=[[nom(x) for x in h] for _,h in s.get('stages',[])]) for i,s in S.items()})}}};\n"
    o=re.sub(r"\"img\": \"(\w+)\"",r"img:'\1'",o);o=re.sub(r"\"endpic\": \"(\w+)\"",r"endpic:'\1'",o)
    open(R+'/src/stories/3-lamps.js','w').write(o);print(len(C),'cards,',sum(c['img'][0]=='w' for c in C.values()),'with their new picture')
    a=open(R+'/src/affaires.js').read();k=a.index(' l:{no:2');e=a.index(' t:{no:3')
    a=a[:k]+f" l:{{no:2,back:'{'wback' if os.path.exists(I+'wback.jpg') else 'bl'}',n:{J(two(nom(A['n'])))},ou:['London, 1895','Londres, 1895'],but:{J(two(nom(A['but'])))},\n  x:{J([[nom(A['x'])],[nom(A['x'])]])},m:{J(two(nom(A['m'])))},d:{J(two(nom(A['d'])))}}},\n"+a[e:]
    open(R+'/src/affaires.js','w').write(a)
if __name__=='__main__':main()
