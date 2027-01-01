"""SPOILERS. Les lampes, playable as text, to test the story with people or agents who do not know it.
python3 play.py <port> <folder for the logs>. Then: curl -s localhost:PORT/NAME --data 'aide'. Each NAME is its own game.
Every puzzle needs its real answer; what is drawn in the app is described in words."""
import re,sys,json,os,math,random
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import texts as T,chain as C
ST={s['id']:s for s in T.S};RD={r[0]:r for r in T.R}
strip=lambda x:re.sub(r'<br>','\n',re.sub(r'</?(i|b)>','',x))
ROW=lambda i,l:strip(next(r[2] for r in ST[i]['rows'] if r[0]==l))
NAME={i:s['name'] for i,s in ST.items()}
# what the eye sees in each place, and what it gives (a card, or a small text)
ROOM={'A2':{'lampe sur la table':'A5','tournevis':'A6','feuille sur la table':'A4','petite vitre rouge, près de la fenêtre':'A7','lampe près de la fenêtre':'A8','plan au mur':'A9','fauteuil':'-Si on touche le fauteuil','tiroirs':'-Si on touche les tiroirs','vitres de la fenêtre':'-Si on touche la fenêtre'},
'A11':{'pièce brillante':'A12','bande de papier frisée':'B1','vitre bleue':'C1','feuille pliée':'C2','vis':'-Si on touche les vis','socle de la lampe':'-Si on touche le socle'},
'B2':{'grande lanterne, au fond':'B3','manivelle au mur':'B4','caisse':'-Si on touche la caisse','étagères':'-Si on touche les étagères'},
'B6':{'lettre sur la table':'B7','lit de camp':'-Si on touche le lit','marteau':'-Si on touche le marteau','veste pendue':'-Si on touche la veste','marmite et étagère':'-Si on touche la marmite','bottes':'-Si on touche les bottes','seau':'-Si on touche le seau','lanterne pendue au mur':'-Si on touche la lanterne','échelle':'-Si on touche l’échelle'},
'D1':{'papier sur l’établi':'D2','plateau sur l’établi':'D3','registre ouvert sur une caisse':'D4','porte de fer au fond':'D5','étau':'-Si on touche l’étau','lampe allumée':'-Si on touche la lampe'}}
OBJ={'A6':'tournevis','A7':'rouge','C1':'bleue','B4':'manivelle','E2':'valve1','E4':'valve2'};ON=dict(C.ON)
HS={15:[38,258],23:[120,280],38:[282,282],49:[282,118],51:[272,250],67:[252,28],76:[176,262],94:[24,208]}
LM={"château d'eau":[108,188],'cheminée':[242,167],'pont':[161,45],'horloge':[107,131],'gazomètre':[204,156]}
BL={57:[70,60],85:[163,133],73:[170,198],54:[264,84],58:[106,84],63:[34,112],41:[88,242],33:[227,216],29:[224,118]}
ROWS0=[['Je n’ai ja','mais écrit :','tu n’as ja','mais quitté'],['Lon','dres. Il pleut','sur tout Lon','dres. Je répare'],['mes l','ainages et','quelques l','ampes :'],['elles ne s','e vendent pas,','et elles ne s','ont'],['pas s','i vieilles. Mes','affaires sont s','ûres.'],['Cherche m','oins loin :','je soigne m','a'],['f','ièvre près','de la f','enêtre :'],['elle n','e ferme pas,','et le froid n','e change jamais.']]
def half(x):
    k=len(x)//2
    while 0<k<len(x) and x[k-1]==' ':k-=1
    return [x[:k],x[k:]]
ROWS=[[a]+half(b)+half(c)+[d] for a,b,c,d in ROWS0]   # five folds: 1 to 5, between the six pieces
MSG='ADA MARL LANE TRENTE ET UN TOURNE LA LANTERNE';SG={};[SG.setdefault(c,len(SG)+1) for c in MSG if c!=' ']
SHAPE={k:('ronde','carrée')[i%2]+', '+('sans flamme','petite flamme','grande flamme','flamme penchée à gauche','flamme penchée à droite')[i//2] for i,k in enumerate(SG)}
SCREW=['vis 1 (en haut) : une éraflure simple, une trace de doigt noire, assez pâle','vis 2 (en haut à droite) : recouverte d’une goutte de cire entière et lisse, une éraflure simple qui dépasse','vis 3 (en bas à droite) : une double éraflure, deux traits parallèles','vis 4 (en bas à gauche) : des morceaux de cire cassée tout autour, une trace de doigt très noire par-dessus, une éraflure simple','vis 5 (en haut à gauche) : une trace de doigt presque effacée, une éraflure simple']
STREET=dict(zip((39,43,45,47,53,55,59),zip((3,3,2,3,4,4,5),(4,3,2,1,2,4,1))))
REP={'B8':[('nom',['Elias Clearwell','Ned Webb','M. Sterne'],1),('dort',['seul','avec un autre homme'],0),('main',['droitier','gaucher'],0),('porte',['du courrier','de la soupe','des lampes'],1),('où',['sur un toit','dans une cave','dans une autre boutique'],1),('chercher, sur le seuil',['de la sciure','du charbon','de la farine','des copeaux de laiton'],3)],
'F3':[('derrière la porte',['Elias Clearwell','Ned Webb'],0),('main',['droitier','gaucher'],1),('montré par',['la veste de la pièce cachée','l’établi de l’atelier','le marteau'],1),('pas pris la numéro 1 car',['elle était trop bien gardée','il la savait sûre','il ne l’a pas vue'],1),('pas frappé car',['il la croyait absente','il n’osait pas se montrer','il voulait être payé'],1)]}
rep=lambda i:['  '+str(k+1)+'. '+n+' : '+' / '.join(f'{chr(97+j)}) {x}' for j,x in enumerate(o)) for k,(n,o,_) in enumerate(REP[i])]
VAL=[(7,3,'carré','larges',12),(9,3,'carré','larges',12),(9,3,'rond','larges',12),(9,3,'carré','aucune épaule',11),(9,3,'carré','larges',13),(9,3,'triangulaire','larges',12),(9,3,'carré','larges',12),(9,4,'carré','larges',13)]
HELP='''COMMANDES
 etat                     ce qui est au tableau, dans le sac, et ce qu'on peut faire
 lire X / dos X           relire une carte (X = son code, par exemple A2), ou son dos
 toucher X : CHOSE        toucher une chose dans un lieu (A2 : tiroirs)
 essayer OBJET sur X      essayer un objet du sac sur une carte
 bouton X                 le bouton d'une carte, quand "etat" en montre un
 resoudre X : REPONSE     donner une réponse à une énigme (la carte dit comment répondre)
 adresse N                donner un numéro au cocher, quand il attend
 indice X                 demander un indice sur une carte : le premier, puis le deuxième, puis la réponse'''
def body(i):
    s=ST[i];o=[f'[{i}] {s["name"]}'+(' (objet du sac)' if i in OBJ else '')]
    if 'new' in s:
        for p in s['new'][2]:o.append('VOTRE MISSION : '+strip(p[1]) if isinstance(p,tuple) else strip(p))
    if 'doc' in s:
        t,b,x,f=(list(s['doc'])+[''])[:4]
        o+=[t,b]+[(f'  {y[0]} : {y[1]}' if isinstance(y,tuple) else y) for y in x if 'Ici, ' not in y]+([f] if f and f!='hand' else [])
    return [x.replace('|','\nEn marge, à l’encre fraîche : ') for x in o if x]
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
            o=['Noms de rues écrits sur le plan : '+ROW('A9','Les noms de rues')+'.','Le plan (x vers la droite, y vers le bas). Maisons volées, en rouge : '+', '.join(f'{k} {tuple(v)}' for k,v in HS.items())+'. Autres maisons : '+', '.join(f'{k} {tuple(v)}' for k,v in BL.items())+'. Repères : '+', '.join(f'{k} {tuple(v)}' for k,v in LM.items())]
            if g.has('D4'):o.append('On peut tendre un fil : "resoudre A9 : fil pont cheminée" part du premier, passe par le second, et continue tout droit.')
            return o
        if i=='A4':return ['Compris : ils sont deux.'] if d else ['Énigme : ranger les huit maisons sur sept nuits, de la première à la dernière, puis conclure. "resoudre A4 : 15, 23, 38 49, 51, 67, 76, 94 ; b" (une virgule entre deux nuits). Conclusions : a) le voleur court très vite  b) une horloge est en retard  c) ils sont deux  d) un témoin ment']
        if i=='A10':return ['L’ordre trouvé : 2 (en haut à droite), 4 (en bas à gauche), 1 (en haut), 5 (en haut à gauche), 3 (en bas à droite).'] if d else ['Une seule coulée de cire va de la vis 2 à la vis 4. La pointe du tournevis a un petit éclat en son milieu.']+SCREW+['Énigme : "resoudre A10 : 1 2 3 4 5" (l’ordre des vis)']
        if i=='B1':return ['Lu : « Ada. Marl Lane, trente et un. Tourne la lanterne. »'] if d else ['La bande (un numéro par dessin de lampe) : '+' / '.join('-'.join(str(SG[c]) for c in w) for w in MSG.split()),'Les dessins : '+' ; '.join(f'{SG[c]} = {SHAPE[c]}' for c in SG),'Énigme : "resoudre B1 : le texte en clair"']
        if i=='B5' and not d:return ['Les quatre boutons : triangle, rond, vague, carré. Énigme : "resoudre B5 : tourner lentement" ou "tourner vite", puis "resoudre B5 : boutons rond vague carré triangle"']
        if i=='B7':return ['La lettre, avec ses cinq plis, notés ici | et numérotés de 1 à 5 de gauche à droite :']+['|'.join(x) for x in ROWS]+['Énigme : toucher deux plis fait disparaître ce qui est entre eux. "resoudre B7 : 1 2"']
        if i=='B8':return ['Rapport fait : Ned Webb, droitier, porte de la soupe dans une cave, et rapporte des copeaux de laiton sous ses semelles.'] if d else ['Le rapport à compléter :']+rep('B8')+['"resoudre B8 : a a a a a a" (une lettre par ligne)']
        if i=='C2':
            o=[ROW('C2','Sans vitre')]
            for k,n in(('rouge','Avec la vitre rouge'),('bleue','Avec la vitre bleue')):
                if k in g.blink:o.append(n+' : « '+ROW('C2',n)+' »')
            return o+([] if d else ['"essayer OBJET sur C2"'])
        if i=='C3':return ['De gauche à droite : '+' ; '.join(f'numéro {n}, {h} étages, {c} cheminée'+('s' if c>1 else '') for n,(h,c) in STREET.items())]+([] if d else ['"resoudre C3 : 39"'])
        if i=='C5':return ['Six fenêtres éclairées, numérotées ici de gauche à droite : 1 à 6. "resoudre C5 : suivre 1" regarde une fenêtre un moment. Avec la lampe du toit, "resoudre C5 : envoyer 2 5" envoie deux éclats, une pause, cinq éclats.'] if not d else ['Le passage est ouvert.']
        if i=='D2':return ['Le dessin montre : 9 encoches, 3 anneaux, un trou carré, des épaules larges.']
        if i=='D3':
            if d:return ['Huit valves de zinc, avec un minuscule poinçon : une couronne.']
            if not g.has('D2'):return [ROW('D3','Sans le dessin')]
            return [f'Valve {n+1} : {a} encoches, {b} anneaux, trou {c}, épaules : {e}' for n,(a,b,c,e,_) in enumerate(VAL)]+['Énigme : dites lesquelles sont de M. Clearwell. "resoudre D3 : garder 1 4" ou "garder aucune". Il y a une balance : "resoudre D3 : peser 1".']
        if i=='E1' and not d:return ['Cinq vis en couronne, comme sur l’autre lampe : 1 en haut, 2 en haut à droite, 3 en bas à droite, 4 en bas à gauche, 5 en haut à gauche. "resoudre E1 : 1 2 3 4 5"']
        if i=='E3' and not d:return ['Les cinq points, vus de votre côté : haut, haut-droite, bas-droite, bas-gauche, haut-gauche. "resoudre E3 : haut, bas-droite, ..." (les cinq, dans l’ordre)']
        if i=='F3' and not d:
            o=['LE BON DE COMMANDE']+ROW('F3','Le bon de commande').split(' / ')
            if 'F3a' not in g.ok:return o+['"resoudre F3 : CARTE CARTE CARTE" : la carte qui prouve le mensonge de la ligne 1, puis 2, puis 3 (une même carte peut servir deux fois).']
            return [ROW('F3','Les trois lignes tombent')]+rep('F3')+['"resoudre F3 : a a a a a"']
        return []
    def buttons(g):
        o=[]
        if g.s==['A1']:o.append(('A1','Commencer'))
        for a,b,n in[('A10!','A11','Regarder dans la lampe'),('B5!','B6','Passer derrière le mur'),('D3!','E1','Rentrer au salon'),('E1!','E2','Prendre la valve'),('E3!','E4','Prendre le chiffon')]:
            if a in g.ok and not g.has(b):o.append((a[:-1],n))
        if g.has('B6') and not g.has('B8'):o.append(('B6','Dire qui vit ici'))
        if 'C2!' in g.ok and not g.has('C3'):o.append(('C2','Aller dans Tanner Street'))
        if g.door() and 'B8!' in g.ok:o.append(('C5','Chercher les copeaux de laiton'))
        if g.has('C4') and not g.has('C5'):o.append(('C4','Observer les fenêtres'))
        if g.has('F2') and not g.has('F3'):o.append(('F2','Lui parler'))
        return o
    cab=lambda g:'B1!' in g.ok or g.has('D4')
    door=lambda g:'C5!' in g.ok and not g.has('D1')
    def state(g):
        o=['AU TABLEAU : '+', '.join(f'{i} {NAME[i]}'+(' (fait)' if i+'!' in g.ok or i in('A5',) and g.has('A10') else '') for i in g.s if i not in OBJ),'DANS LE SAC : '+(', '.join(f'{OBJ[i]} ({NAME[i]}, {i})' for i in g.bag()) or 'rien')]
        b=g.buttons()
        if b:o.append('BOUTONS : '+', '.join(f'bouton {i} « {n} »' for i,n in b))
        t=[p for p,(a,z) in ON.items() if a in g.s and z not in g.s and z not in g.ok and p!='A9']
        if t:o.append('ON PEUT ESSAYER UN OBJET SUR : '+', '.join(p+' '+NAME[p] for p in t))
        if g.cab():o.append('Le cocher attend une adresse : "adresse N"')
        if g.door() and 'B8!' not in g.ok:o.append('Le couloir des caves : '+ROW('C5','Sans le rapport B8'))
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
            if up=='C2' and 'A4!' not in g.ok:return [ROW('A4','Partir avant d’avoir compris la liste')]
            z=[x for x in('A8',) if up=='A10' and not g.has(x)]
            return ([ROW('C5','Avec le rapport B8')] if up=='C5' else [])+sum([['Mlle Clearwell vous montre :']*(j==0)+g.add(x) for j,x in enumerate(z)],[])+g.add({'A1':'A2','C2':'C3','C5':'D1','B6':'B8','A10':'A11','B5':'B6','D3':'E1','E1':'E2','E3':'E4','C4':'C5','F2':'F3'}[up])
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
            if p=='C2' and 'C2' in g.s and t in('rouge','bleue') and 'C2!' not in g.ok:
                g.blink[t]=1
                if 'rouge' in g.blink and 'bleue' in g.blink:g.ok.add('C2!')
                return ['On lit : « '+ROW('C2','Avec la vitre '+t)+' »']
            if p not in ON or ON[p][0] not in g.s:return ['Cette carte n’est pas au tableau, ou rien ne s’y essaie.']
            if ON[p][1] in g.s or ON[p][1] in g.ok:return ['C’est déjà fait.']
            if p=='C2':return g.red(C.BAD.get((t,p),'R22'))
            r=C.USE.get((t,p))
            if r=='free':return g.add('E1') if 'D3!' in g.ok else [ROW('A8','Tournevis sur cette lampe')]
            return g.add(r) if r else g.red(C.BAD.get((t,p),'R22'))
        if c=='adresse':
            if not g.cab():return ['Vous n’avez pas encore d’adresse à donner.']
            if 'A4!' not in g.ok:return [ROW('A4','Partir avant d’avoir compris la liste')]
            n=re.sub(r'\D','',a);d=g.has('D4')
            if n=='31':return g.add('B2')
            if n=='47':return ['« Le 47 de quelle rue ? » demande le cocher.']
            if d and not g.has('E4') and n in('33','41','58','63','73'):return [ROW('F1','Une maison du registre, sans la dernière valve')]
            if n=='63':return g.add('F1') if g.has('E4') else [ROW('F1','Une maison du registre, sans la dernière valve')] if d else [ROW('F1','Le 63, avant d’avoir vu le registre')]
            if n=='38':return [ROW('C3',f'Le {n}, donné au cocher')]
            if g.blink.get('r15') and not(n in('73',) or d and n in('33','41','58') or n and int(n) in HS):g.err+=1;return ['CARTE ROUGE',ROW('C3','Une deuxième mauvaise maison')]
            if not(n=='73' or d and n in('33','41','58') or n and int(n) in HS):g.blink['r15']=1
            return g.red('R19' if n=='73' else 'R16' if n=='33' and d else 'R17' if n=='41' and d else 'R18' if n=='58' and d else 'R21' if n and int(n) in HS else 'R15')
        if c=='indice':
            if not g.has(up):return ['Vous n’avez pas cette carte.']
            if {'A2':'A11','A6':'A10','B2':'B5','A11':'C2' if all(map(g.has,('A12','B1','C1'))) else '','B6':'B8' if g.has('B7') else '','C5':'D1','D3':'E1','D4':'F1','E2':'F3' if 0 else '','A5':'A10','A10':'A11','B1':'B2','B3':'B5','B5':'B6','C3':'C4','C4':'C5','D5':'E3','E1':'E2','E3':'E4','F1':'F2','F2':'F3'}.get(up) in g.s or up in('B7','B8','C2') and up+'!' in g.ok or up in('A7','C1') and 'C2!' in g.ok or up=='A4' and 'A4!' in g.ok or up=='A9' and g.has('F1'):return ['C’est déjà fait.']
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
            elif up=='F3' and 'F3a' in g.ok:h=sg[0][1]
            elif up=='B5' and 'img' in g.blink:h=sg[0][1]
            k=(up,h[0]);n=g.hint.get(k,0);g.hint[k]=min(n+1,3);return [f'Indice {min(n,2)+1} sur 3 : '+strip(h[min(n,2)])]
        if c in('resoudre','résoudre'):
            m=re.match(r'(\w+)\s*:?\s*(.*)',a);i=m[1].upper() if m else '';r=m[2].strip().lower() if m else ''
            if not g.has(i):return ['Vous n’avez pas cette carte.']
            win=lambda:(g.ok.add(i+'!'),[ROW(i,'Réussi')])[1]
            if i+'!' in g.ok and i!='A9':return ['C’est déjà fait.']
            num=[int(x) for x in re.findall(r'\d+',r)]
            if i=='A4':
                a4,_,c4=r.partition(';');nn=[sorted(map(int,re.findall(r'\d+',x))) for x in a4.split(',')]
                if len(nn)!=7:return ['Il faut sept nuits, séparées par des virgules.']
                if nn!=[[67],[15],[94],[23,51],[76],[49],[38]]:g.err+=1;return [ROW('A4','Erreur, les nuits')]
                if c4.strip()[:1]!='c':g.err+=1;return [ROW('A4','Erreur, la conclusion')]
                return win()+g.add('A3')
            if i in('A10','E1'):
                if num==[2,4,1,5,3]:return win()+(g.extra(i) if i=='A10' else [])
                g.err+=1;return [ROW(i,'Mauvais ordre')]
            if i=='B1':
                u=re.sub(r'[^A-Z]','',r.upper())
                if u==MSG.replace(' ',''):return win()+g.extra(i)
                return ['Ce n’est pas encore ce que disent les petites lampes.'+(' Le début est juste.' if MSG.replace(' ','').startswith(u[:3]) and u else '')]
            if i=='B5':
                if 'lent' in r:return ['Un petit trait de lumière passe, puis un autre, ailleurs, puis un autre. Cela ne ressemble à rien.']
                if 'vit' in r:
                    g.blink['img']=1
                    return ['Les traits se rejoignent, et quatre lampes apparaissent côte à côte, chacune avec un signe dessous.','Vague : huile aux deux tiers, éteinte, un filet de fumée, le verre noirci à mi-hauteur. Triangle : pleine d’huile, éteinte, le verre propre. Carré : presque vide, allumée, la flamme bien trop haute, le verre très noir. Rond : huile aux deux tiers, allumée, petite flamme, le verre à peine noirci.']
                k=[x for x in re.findall(r'triangle|rond|vague|carr',r)]
                if k==['triangle','rond','vague','carr']:return win()
                if len(k)==4:g.err+=1;return [ROW('B5','Mauvais ordre')]
                return ['"tourner lentement", "tourner vite", ou "boutons ..."']
            if i=='B8' or i=='F3' and 'F3a' in g.ok:
                w=re.findall(r'[a-e]',r);L=REP[i]
                if len(w)!=len(L):return [f'Il faut {len(L)} lettres.']
                e=sum(ord(x)-97!=q[2] for x,q in zip(w,L))
                if e:g.err+=1;return [ROW(i,'Une ou deux erreurs' if e<3 else 'Plus d’erreurs')]
                if i=='B8':return win()
                g.ok.add('F3!');g.end=True;g.s.append('F4');return ['FIN']+[strip(x) for x in ST['F4']['end']]
            if i=='F3':
                w=r.upper().split()
                if len(w)!=3:return ['Trois cartes : "resoudre F3 : A1 A2 A3"']
                bad=[str(k+1) for k,(x,q) in enumerate(zip(w,({'D3','D4'},{'E2'},{'D2','E2','A12'}))) if x not in q]
                if bad:g.err+=1;return [ROW('F3','Erreur, une preuve')+' (ligne '+', '.join(bad)+')']
                g.ok.add('F3a');return g.extra('F3')
            if i=='C3':
                if num==[47]:return win()+g.add('C4')
                if num and num[0] in STREET:
                    if g.blink.get('r15'):g.err+=1;return ['CARTE ROUGE',ROW('C3','Une deuxième mauvaise maison')]
                    g.blink['r15']=1;return g.red('R15')
                return ['"resoudre C3 : 39"']
            if i=='B7':
                f=sorted(set(x for x in num if 1<=x<=5))
                if len(f)!=2:return ['Il faut deux plis différents.']
                o=['Pliée, la lettre dit : '+' '.join(''.join(x[:f[0]]+x[f[1]:]) for x in ROWS)];return o+win()+([ROW('B7','Ensuite, si sa fenêtre a déjà répondu')] if 'C5!' in g.ok else []) if f==[1,5] else o+['Cela ne veut pas dire grand-chose.']
            if i=='A9':
                if not g.has('D4'):return [ROW('A9','Avant d’avoir vu le registre')]
                P={**{str(k):v for k,v in {**HS,**BL}.items()},**LM};r=r.replace('’',"'");f=sorted((r.find(k),k) for k in P if k in r);f=[k for _,k in f]
                if len(f)!=2:return ['"fil pont cheminée" : deux repères (ou une maison et un repère). Repères : '+', '.join(LM)]
                (x,y),(u,v)=P[f[0]],P[f[1]];d=math.hypot(u-x,v-y);o=[]
                for k,(a_,b_) in P.items():
                    if k.isdigit() and k not in f and ((a_-x)*(u-x)+(b_-y)*(v-y))/d>d and abs((a_-x)*(v-y)-(b_-y)*(u-x))/d<7:o.append(k)
                return [f'Le fil part de {f[0]}, passe par {f[1]}, et va jusqu’au bord du plan. Au-delà, il touche : '+(', '.join(o) or 'aucune maison')]
            if i=='C5':
                n=list(map(int,re.findall(r'\d',r)))
                if 'suiv' in r and n and 1<=n[0]<=6:
                    o=[];rd=random.Random(n[0]*7+g.n);prev=None;k=n[0]-1
                    while len(o)<8:
                        q=(4,6) if k==3 else (rd.randint(2,6),rd.randint(2,6))
                        if k!=3 and (q==(4,6) or q==prev):continue
                        o+=[q]*3 if k!=3 else [q];prev=q
                    g.blink.setdefault('vu',set()).update(o[:8])
                    return [f'Fenêtre {n[0]} : '+' / '.join(f'{x} éclats, pause, {y} éclats' for x,y in o[:8])]
                if 'envo' in r:
                    if n==[4,6]:return win()
                    g.err+=1;return [ROW('C5','Réponse d’une autre fenêtre' if tuple(n) in g.blink.get('vu',()) else 'Aucune réponse')]
                return ['"suivre 3" ou "envoyer 2 5"']
            if i=='D3':
                if not g.has('D2'):return [ROW('D3','Sans le dessin')]
                if 'pes' in r and num and 1<=num[0]<=8:return [f'La valve {num[0]} pèse {VAL[num[0]-1][4]} onces.']
                if 'aucun' in r:return win()+[ROW('D3','Mlle Clearwell, ensuite')]
                g.err+=1;return [ROW('D3','Si on garde seulement des valves parfaites' if num and set(num)<={2,5,7} else 'Erreur')]
            if i=='E3':
                n=[x.strip().replace(' ','-').replace('en-','') for x in re.split(r'[,;]',r)];Z=['haut','haut-droite','bas-droite','bas-gauche','haut-gauche'];n=[x.replace('haut-à','haut').replace('bas-à','bas').replace('-à-','-') for x in n]
                if any(x not in Z for x in n) or len(n)!=5:return ['Cinq points, séparés par des virgules : '+', '.join(Z)]
                if [Z.index(x)+1 for x in n]==[5,3,1,2,4]:return win()
                g.err+=1
                if [Z.index(x)+1 for x in n]==[2,4,1,5,3]:g.turnerr+=1;return [ROW('E3','La même erreur, encore' if g.turnerr>1 else 'Les tours de la lampe, à l’endroit')]
                return [ROW('E3','Erreur')]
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
