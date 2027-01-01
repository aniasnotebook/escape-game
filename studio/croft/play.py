"""SPOILERS. Les lampes, playable as text, to test the story with people or agents who do not know it.
python3 play.py <port> <folder for the logs>. Then: curl -s localhost:PORT/NAME --data 'aide'. Each NAME is its own game.
Hand puzzles that are only dexterity or sight (A10, B5, B8, E1) are solved by 'manipuler'; the others need the real answer."""
import re,sys,json,os,math,random
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import texts as T,chain as C
ST={s['id']:s for s in T.S};RD={r[0]:r for r in T.R}
strip=lambda x:re.sub(r'<br>','\n',re.sub(r'</?(i|b)>','',x))
ROW=lambda i,l:strip(next(r[2] for r in ST[i]['rows'] if r[0]==l))
NAME={i:s['name'] for i,s in ST.items()}
# what the eye sees in each place, and what it gives (a card, or a small text)
ROOM={'A2':{'lampe sur la table':'A5','tournevis':'A6','feuille sur la table':'A4','petite vitre rouge, près de la fenêtre':'A7','lampe près de la fenêtre':'A8','plan au mur':'A9','fauteuil':'-Si on touche le fauteuil','tiroirs':'-Si on touche les tiroirs','vitres de la fenêtre':'-Si on touche la fenêtre'},
'A11':{'pièce brillante':'A12','bande de papier frisée':'B1','vitre bleue':'C1','feuille pliée':'C2','barres de laiton':'-Si on touche les barres','socle de la lampe':'-Si on touche le socle'},
'B2':{'grande lanterne, au fond':'B3','manivelle au mur':'B4','caisse':'-Si on touche la caisse','étagères':'-Si on touche les étagères'},
'B6':{'lettre sur la table':'B7','établi au fond, avec des tiges de métal':'B8','lit de camp':'-Si on touche le lit','marteau':'-Si on touche le marteau','échelle':'-Si on touche l’échelle'},
'D1':{'papier sur l’établi':'D2','plateau sur l’établi':'D3','registre ouvert sur un tabouret':'D4','porte de fer au fond':'D5','étau':'-Si on touche l’étau','lampe allumée':'-Si on touche la lampe'}}
OBJ={'A6':'tournevis','A7':'rouge','C1':'bleue','B4':'manivelle','E2':'valve1','E4':'valve2'};ON=dict(C.ON)
ON['C3']=('A9','C3!')
HS={15:[38,258],23:[120,280],38:[282,282],49:[282,118],51:[272,250],67:[252,28],76:[176,262],94:[24,208]}
LM={"château d'eau":[108,188],'cheminée':[242,167],'pont':[161,45],'horloge':[107,131],'gazomètre':[204,156]}
BL={47:[212,84],57:[70,60],85:[163,133],73:[170,198],54:[264,84],58:[106,84],63:[34,112],41:[88,242],33:[227,216],29:[224,118]}
ROWS=[['Je n’ai ja','mais écrit :','tu n’as ja','mais quitté'],['Lon','dres. Il pleut','sur tout Lon','dres. Je répare'],['mes l','ainages et','quelques l','ampes :'],['elles ne s','e vendent pas,','et elles ne s','ont'],['pas s','i vieilles. Mes','affaires sont s','ûres.'],['Cherche m','oins loin :','je soigne m','a'],['f','ièvre près','de la f','enêtre :'],['elle n','e ferme pas,','et le froid n','e change jamais.']]
RODS={'brûleur':7,'tube de mèche':4,'poignée':6,'tige':5};WT=['MARL LANE ','TRENTE ET ','UN  LAMPES','TOURNEZ LA','LANTERNE  ']
STRIP=''.join(WT[r][c] for c in range(10) for r in range(5))
VAL=[(7,3,'carré','larges'),(9,2,'carré','larges'),(9,3,'rond','larges'),(9,3,'carré','aucune épaule'),(9,4,'carré','larges'),(9,3,'triangulaire','larges'),(11,3,'carré','larges'),(9,3,'en fente','larges')]
HELP='''COMMANDES
 etat                     ce qui est au tableau, dans le sac, et ce qu'on peut faire
 lire X / dos X           relire une carte (X = son code, par exemple A2), ou son dos
 toucher X : CHOSE        toucher une chose dans un lieu (A2 : tiroirs)
 essayer OBJET sur X      essayer un objet du sac sur une carte
 bouton X                 le bouton d'une carte, quand "etat" en montre un
 resoudre X : REPONSE     donner une réponse à une énigme (la carte dit comment répondre)
 adresse N                donner un numéro au cocher, quand il attend
 porte N                  choisir une porte, quand la question se pose
 indice X                 demander un indice sur une carte : le premier, puis le deuxième, puis la réponse'''
def body(i):
    s=ST[i];o=[f'[{i}] {s["name"]}'+(' (objet du sac)' if i in OBJ else '')]
    if 'new' in s:
        for p in s['new'][2]:o.append('VOTRE MISSION : '+strip(p[1]) if isinstance(p,tuple) else strip(p))
    if 'doc' in s:
        t,b,x,f=(list(s['doc'])+[''])[:4]
        o+=[t,b]+[(f'  {y[0]} : {y[1]}' if isinstance(y,tuple) else y) for y in x if 'Ici, ' not in y]+([f] if f and f!='hand' else [])
    return [x for x in o if x]
class Game:
    def __init__(g):g.s=['A1'];g.ok=set();g.hint={};g.err=0;g.n=0;g.end=False;g.turnerr=0;g.blink={}
    has=lambda g,i:i in g.s
    bag=lambda g:[i for i in g.s if i in OBJ and C.TOOLS[OBJ[i]][1] not in set(g.s)|g.ok]
    def add(g,i):
        if g.has(i):return ['Vous avez déjà cette carte : '+i]
        g.s.append(i);return g.show(i)
    def show(g,i):
        o=body(i)
        if i=='A8' and 'D3!' in g.ok:o=[o[0],ROW('A8','Texte de la carte, après D3')]
        if 'back' in ST[i]:o.append('(Cette carte a un dos : "dos '+i+'")')
        if i in ROOM:o.append('À voir ici : '+' ; '.join(ROOM[i]))
        o+=g.extra(i);return o
    def extra(g,i):
        d=i+'!' in g.ok
        if i=='A9':
            o=['Le plan (x vers la droite, y vers le bas). Maisons : '+', '.join(f'{k} {tuple(v)}' for k,v in {**HS,**BL}.items())+'. Repères : '+', '.join(f'{k} {tuple(v)}' for k,v in LM.items())]
            if 'C2!' in g.ok:o.append('Énigme : "resoudre A9 : fil 23 pont" tend un fil de la maison 23 au-dessus du pont, et au-delà (on peut aussi partir d’un repère).')
            return o
        if i=='A10' and not d:return ['Énigme de gestes : "resoudre A10 : manipuler". (Cinq barres se croisent ; une seule vis, la troisième, a une encoche au bord.)']
        if i=='B1':return ['La bande, de haut en bas : '+'-'.join(STRIP.replace(' ','_'))]+(['Lu : « Marl Lane, trente et un. Lampes. Tournez la lanterne. »'] if d else ['Énigme : enrouler la bande sur une pièce de la lampe. "resoudre B1 : brûleur", "tube de mèche", "poignée" ou "tige".'])
        if i=='B5' and not d:return ['Énigme de gestes : "resoudre B5 : manipuler"']
        if i=='B7':return ['La lettre, avec ses trois plis marqués 1, 2, 3 :']+[' |'.join(r) for r in ROWS]+['Énigme : toucher deux plis fait disparaître ce qui est entre eux. "resoudre B7 : 1 2"']
        if i=='B8':return ['Sur le mur, l’ombre dessine : 72'] if d else ['Énigme de gestes : "resoudre B8 : manipuler"']
        if i=='C2':return ['Encre noire : 15 et 51.'] if d else ['Des chiffres à l’encre noire, sous des traits rouges et bleus : illisible à l’œil nu.','Énigme : "essayer OBJET sur C2"']
        if i=='C5':return ['Six fenêtres éclairées, numérotées ici de gauche à droite : 1 à 6. "resoudre C5 : suivre 1" regarde une fenêtre un moment. Avec la lampe du toit, "resoudre C5 : envoyer 2 5" envoie deux éclats, une pause, cinq éclats.'] if not d else ['Le passage est ouvert. "porte N" pour choisir une porte.']
        if i=='D2':return ['Le dessin montre : 9 encoches, 3 anneaux, un trou carré, des épaules larges.']
        if i=='D3':
            if d:return ['Huit valves de zinc, avec un minuscule poinçon : une couronne.']
            if not g.has('D2'):return [ROW('D3','Sans le dessin')]
            return [f'Valve {n+1} : {a} encoches, {b} anneaux, trou {c}, épaules : {e}' for n,(a,b,c,e) in enumerate(VAL)]+['Énigme : dites lesquelles sont de M. Clearwell. "resoudre D3 : garder 1 4" ou "resoudre D3 : garder aucune"']
        if i=='E1':return ['L’ergot a fait, depuis le haut : gauche, droite, droite, gauche, droite, gauche, gauche.'] if d else ['Énigme de gestes : "resoudre E1 : manipuler"']
        if i=='E3' and not d:return ['Énigme : sept tours, G ou D. "resoudre E3 : G G G D D D G"']
        if i=='F3' and not d:
            r={x[0]:strip(x[2]) for x in ST['F3']['rows']}
            return ['Question 1 : '+r['Question 1, deux cartes']]+[x.replace(', la bonne','') for x in []]+['Question 2 : '+r['Question 2']]+[f'  {k[8]}) {v}' for k,v in [(a,b) for a,_,b in ST['F3']['rows'][3:7]]]+['Question 3 : '+r['Question 3']]+[f'  {k[8]}) {v}' for k,v in [(a,b) for a,_,b in ST['F3']['rows'][8:12]]]+['"resoudre F3 : CARTE CARTE ; a ; b" (deux codes de cartes, puis deux lettres)']
        return []
    def buttons(g):
        o=[]
        if g.s==['A1']:o.append(('A1','Commencer'))
        if g.has('A8') and not g.has('A3'):o.append(('A8','Prendre la coupure de journal'))
        for a,b,n in[('A10!','A11','Regarder dans la lampe'),('B5!','B6','Passer derrière le mur'),('D3!','E1','Rentrer au salon'),('E1!','E2','Prendre la pièce'),('E3!','E4','Prendre le chiffon')]:
            if a in g.ok and not g.has(b):o.append((a[:-1],n))
        if g.has('C4') and not g.has('C5'):o.append(('C4','Observer les fenêtres'))
        if g.has('F2') and not g.has('F3'):o.append(('F2','Lui parler'))
        return o
    cab=lambda g:bool({'B1!','C3!'}&g.ok or g.has('D4'))
    door=lambda g:'C5!' in g.ok and not g.has('D1')
    def state(g):
        o=['AU TABLEAU : '+', '.join(f'{i} {NAME[i]}'+(' (fait)' if i+'!' in g.ok or i in('A5',) and g.has('A10') else '') for i in g.s if i not in OBJ),'DANS LE SAC : '+(', '.join(f'{OBJ[i]} ({NAME[i]}, {i})' for i in g.bag()) or 'rien')]
        b=g.buttons()
        if b:o.append('BOUTONS : '+', '.join(f'bouton {i} « {n} »' for i,n in b))
        t=[p for p,(a,z) in ON.items() if a in g.s and z not in g.s and z not in g.ok]
        if t:o.append('ON PEUT ESSAYER UN OBJET SUR : '+', '.join(('A9' if p=='C3' else p)+' '+NAME['A9' if p=='C3' else p] for p in t))
        if g.cab():o.append('Le cocher attend une adresse : "adresse N"')
        if g.door():o.append(ROW('C5','Question au sous-sol')+' "porte N"')
        return o+[f'Erreurs : {g.err}. Indices demandés : {sum(g.hint.values())}.']
    def red(g,i):g.err+=1;return [f'CARTE ROUGE : {RD[i][4]}',strip(RD[i][6])]
    def do(g,l):
        g.n+=1;l=l.strip().replace("'",'’');w=l.split(None,1);c=(w[0].lower() if w else 'aide');a=w[1].strip() if len(w)>1 else ''
        up=a.upper().split()[0].rstrip(':') if a else ''
        if c in('aide','help'):return [HELP]
        if c in('etat','état'):return g.state()
        if c=='lire':return g.show(up) if g.has(up) else ['Vous n’avez pas cette carte.']
        if c=='dos':return [strip(ST[up]['back'])] if g.has(up) and 'back' in ST[up] else ['Le dos est celui de toutes les cartes.']
        if c=='bouton':
            b=dict(g.buttons())
            if up not in b:return ['Pas de bouton sur cette carte pour l’instant.']
            z=[x for x in('A8','A3') if up=='A10' and not g.has(x)]
            return sum([['Mlle Clearwell vous montre :']*(j==0)+g.add(x) for j,x in enumerate(z)],[])+g.add({'A1':'A2','A8':'A3','A10':'A11','B5':'B6','D3':'E1','E1':'E2','E3':'E4','C4':'C5','F2':'F3'}[up])
        if c=='toucher':
            m=re.match(r'(\w+)\s*:?\s*(.+)',a)
            if not m or m[1].upper() not in ROOM or not g.has(m[1].upper()):return ['On touche une chose dans un lieu que vous avez : "toucher A2 : tiroirs".']
            i=m[1].upper();q=m[2].lower();k=[x for x in ROOM[i] if q in x] or [x for x in ROOM[i] if any(len(y)>3 and y in x for y in re.split(r'\W+',q))]
            if len(k)!=1:return ['Rien de tel ici.' if not k else 'Précisez : '+' ou '.join(k)]
            v=ROOM[i][k[0]];return [ROW(i,v[1:])] if v[0]=='-' else g.add(v)
        if c=='essayer':
            m=re.match(r'(.+?)\s+sur\s+(\w+)',a)
            if not m:return ['"essayer tournevis sur A5"']
            p=m[2].upper();q=m[1].lower();t=next((v for k,v in [('tournevis','tournevis'),('rouge','rouge'),('bleue','bleue'),('manivelle','manivelle'),('valve1','valve1'),('première valve','valve1'),('valve2','valve2'),('dernière valve','valve2')] if k in q),None)
            if not t or t not in[OBJ[i] for i in g.bag()]:return ['Vous n’avez pas cet objet dans votre sac.']
            if p=='C2' and 'C2' in g.s and 'C2!' not in g.ok and t in('rouge','bleue'):
                g.blink[t]=1
                if 'rouge' in g.blink and 'bleue' in g.blink:g.ok.add('C2!');return [ROW('C2','Réussi')]
                return [ROW('C2','Avec une seule vitre')+' (La vitre reste posée sur la feuille.)']
            p='C3' if p=='A9' else p
            if p not in ON or ON[p][0] not in g.s:return ['Cette carte n’est pas au tableau, ou rien ne s’y essaie.']
            if ON[p][1] in g.s or ON[p][1] in g.ok:return ['C’est déjà fait.']
            if p=='C2':return g.red(C.BAD.get((t,p),'R22'))
            r=C.USE.get((t,p))
            if r=='free':return g.add('E1') if 'D3!' in g.ok else [ROW('A8','Tournevis sur cette lampe')]
            return g.add(r) if r else g.red(C.BAD.get((t,p),'R22'))
        if c=='adresse':
            if not g.cab():return ['Vous n’avez pas encore d’adresse à donner.']
            n=re.sub(r'\D','',a);d=g.has('D4')
            if n=='31':return g.add('B2')
            if n=='47':return g.add('C4')
            if n=='63':return g.add('F1') if d or g.has('E4') else [ROW('F1','Le 63, avant d’avoir vu le registre')]
            if n in('38','72'):return [ROW('C3',f'Le {n}, donné au cocher')]
            if g.blink.get('r15') and not(n in('73',) or d and n in('33','41','58') or n and int(n) in HS):g.err+=1;return ['CARTE ROUGE',ROW('C3','Une deuxième mauvaise maison')]
            if not(n=='73' or d and n in('33','41','58') or n and int(n) in HS):g.blink['r15']=1
            return g.red('R19' if n=='73' else 'R16' if n=='33' and d else 'R17' if n=='41' and d else 'R18' if n=='58' and d else 'R21' if n and int(n) in HS else 'R15')
        if c=='porte':
            if not g.door():return ['Aucune porte à choisir pour l’instant.']
            return g.add('D1') if re.sub(r'\D','',a)=='72' else (g.red('R20') if not g.blink.get('r20') and not g.blink.update(r20=1) else ['CARTE ROUGE',ROW('C5','Une deuxième mauvaise porte')])
        if c=='indice':
            if not g.has(up):return ['Vous n’avez pas cette carte.']
            if {'A2':'A11','A6':'A10','B2':'B5','A11':'C2' if all(map(g.has,('A12','B1','C1'))) else '','B6':'B8' if g.has('B7') else '','C5':'D1','D3':'E1','D4':'F1','E2':'F3' if 0 else '','A5':'A10','A10':'A11','B1':'B2','B3':'B5','B5':'B6','C4':'C5','D5':'E3','E1':'E2','E3':'E4','F1':'F2','F2':'F3'}.get(up) in g.s or up in('B7','B8','C2') and up+'!' in g.ok or up in('A7','C1') and 'C2!' in g.ok or up=='A4' and 'C3!' in g.ok or up=='A9' and g.has('C4') and not g.has('D4'):return ['C’est déjà fait.']
            s=ST[up];sg=s.get('stages',[]);h=s.get('hints')
            if up=='A2':h=sg[0][1] if any(x not in g.s for x in('A4','A5','A6','A7','A8','A9')) else sg[1][1]
            elif up=='C5':h=sg[2 if 'C5!' in g.ok else 1 if 'B7!' in g.ok else 0][1]
            elif up=='A8' and g.has('E1'):return ['C’est déjà fait.']
            elif up=='A8' and 'D3!' in g.ok:h=sg[0][1]
            elif up=='F1' and g.has('E4'):h=sg[0][1]
            elif up=='D3':h=sg['D3!' in g.ok][1]
            elif up=='E2':h=sg['E3!' in g.ok][1]
            elif up=='B4' and 'B5!' in g.ok:h=sg[0][1]
            elif up=='D5' and g.has('E2'):h=sg[0][1]
            elif up=='A9' and 'C2!' in g.ok:h=ST['C3']['hints']
            k=(up,h[0]);n=g.hint.get(k,0);g.hint[k]=min(n+1,3);return [f'Indice {min(n,2)+1} sur 3 : '+strip(h[min(n,2)])]
        if c in('resoudre','résoudre'):
            m=re.match(r'(\w+)\s*:?\s*(.*)',a);i=m[1].upper() if m else '';r=m[2].strip().lower() if m else ''
            if not g.has(i):return ['Vous n’avez pas cette carte.']
            win=lambda:(g.ok.add(i+'!'),[ROW(i,'Réussi')])[1]
            if i+'!' in g.ok and i!='A9':return ['C’est déjà fait.']
            if i in('A10','B5','B8','E1'):return win()+g.extra(i) if 'manip' in r else ['"manipuler"']
            if i=='B1':
                k=next((x for x in RODS if x in r),None)
                if not k:return ['Choisissez : '+', '.join(RODS)]
                n=RODS[k];t=[STRIP[j::n] for j in range(n)];return ['Autour de cette pièce, on lit :']+[x.replace(' ','_') for x in t]+(win() if n==5 else [])
            if i=='B7':
                f=sorted(set(map(int,re.findall(r'[123]',r))))
                if len(f)!=2:return ['Il faut deux plis différents.']
                o=['Pliée, la lettre dit : '+' '.join(''.join(x[:f[0]]+x[f[1]:]) for x in ROWS)];return o+win() if f==[1,3] else o+['Cela ne veut pas dire grand-chose.']
            if i=='A9':
                if 'C2!' not in g.ok:return [ROW('A9','Avant d’avoir lu la feuille C2')]
                P={**{str(k):v for k,v in {**HS,**BL}.items()},**LM};r=r.replace('’',"'");f=sorted((r.find(k),k) for k in P if k in r);f=[k for _,k in f]
                if len(f)!=2:return ['"fil 23 pont" : une maison (ou un repère), puis un repère. Repères : '+', '.join(LM)]
                (x,y),(u,v)=P[f[0]],P[f[1]];d=math.hypot(u-x,v-y);o=[]
                for k,(p,q) in P.items():
                    if k.isdigit() and k not in f and ((p-x)*(u-x)+(q-y)*(v-y))/d>d and abs((p-x)*(v-y)-(q-y)*(u-x))/d<7:o.append(k)
                g.blink.setdefault('fils',set()).add(tuple(f));e=[f'Le fil part de {f[0]}, passe par {f[1]}, et va jusqu’au bord du plan. Au-delà du repère, il touche : '+(', '.join(o) or 'aucune maison')]
                if {('15',"château d'eau"),('51','cheminée')}<=g.blink['fils'] and 'C3!' not in g.ok:g.ok.add('C3!');e.append(ROW('C3','Réussi'))
                return e
            if i=='C5':
                n=list(map(int,re.findall(r'\d',r)))
                if 'suiv' in r and n and 1<=n[0]<=6:
                    o=[];rd=random.Random(n[0]*7+g.n);prev=None;k=n[0]-1
                    while len(o)<8:
                        q=(4,6) if k==3 else (rd.randint(2,6),rd.randint(2,6))
                        if k!=3 and (q==(4,6) or q==prev):continue
                        o+=[q,q] if k==1 else [q];prev=q
                    g.blink.setdefault('vu',set()).update(o[:8])
                    return [f'Fenêtre {n[0]} : '+' / '.join(f'{x} éclats, pause, {y} éclats' for x,y in o[:8])]
                if 'envo' in r:
                    if n==[4,6]:return win()
                    g.err+=1;return [ROW('C5','Réponse d’une autre fenêtre' if tuple(n) in g.blink.get('vu',()) else 'Aucune réponse')]
                return ['"suivre 3" ou "envoyer 2 5"']
            if i=='D3':
                if not g.has('D2'):return [ROW('D3','Sans le dessin')]
                if 'aucun' in r:return win()+[ROW('D3','Mlle Clearwell, ensuite')]
                g.err+=1;return [ROW('D3','Erreur')]
            if i=='E3':
                n=''.join(re.findall(r'[gd]',r))
                if n=='dggdgdd':return win()
                g.err+=1
                if n=='gddgdgg':g.turnerr+=1;return [ROW('E3','La même erreur, encore' if g.turnerr>1 else 'Les tours de la lampe, à l’endroit')]
                return [ROW('E3','Erreur')]
            if i=='F3':
                p=[x.strip() for x in r.split(';')]
                if len(p)!=3:return ['"CARTE CARTE ; a ; b"']
                q=set(p[0].upper().split());e=[]
                if q!={'D3','E2'}:e.append(ROW('F3','Erreur, un papier' if q&{'A3','A4','A9','B1','B7','C2','D2','D4'} else 'Erreur, une seule des deux pièces' if q&{'D3','E2'} else 'Erreur, d’autres objets'))
                elif p[1]!='b':e.append(ROW('F3','Erreur, question 2'))
                elif p[2]!='c':e.append(ROW('F3','Erreur, question 3, mais le bon nom' if p[2]=='b' else 'Erreur, question 3'))
                if e:g.err+=1;return e
                g.end=True;g.s.append('F4');return ['FIN']+[strip(x) for x in ST['F4']['end']]
            return ['Rien à résoudre sur cette carte.']
        return ['Commande inconnue. "aide" pour la liste.']
G={}
if __name__=='__main__':
    port,log=int(sys.argv[1]),sys.argv[2];os.makedirs(log,exist_ok=True)
    class H(BaseHTTPRequestHandler):
        def do_POST(h):
            n=re.sub(r'\W','',h.path) or 'x';q=h.rfile.read(int(h.headers.get('content-length',0))).decode();g=G.get(n)
            if not g:g=G[n]=Game();pre=body('A1')+['"bouton A1" pour commencer, "aide" pour les commandes.']
            else:pre=[]
            try:o=pre+g.do(q)
            except Exception as e:o=['ERREUR DU PROGRAMME '+repr(e)]
            o='\n'.join(o)+'\n';open(f'{log}/{n}.log','a').write(f'> {q}\n{o}\n');b=o.encode()
            h.send_response(200);h.send_header('content-type','text/plain; charset=utf-8');h.send_header('content-length',str(len(b)));h.end_headers();h.wfile.write(b)
        def log_message(h,*a):pass
    ThreadingHTTPServer(('127.0.0.1',port),H).serve_forever()
