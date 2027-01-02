"""Builds the review board of the London story: one file per step (.dc.html) and the index of the canvas.
python3 board.py <work folder>   the folder holds old.json (today's texts) and pics/ ; assets.json (picture -> address) gives the final addresses."""
import json,os,re,sys,html
import texts as T
W=sys.argv[1].rstrip('/');OLD=json.load(open(W+'/old.json'));OC=OLD['cards'];AS=json.load(open(W+'/assets.json')) if os.path.exists(W+'/assets.json') else {}
LOCAL='--local' in sys.argv;H=json.load(open(W+'/heights.json')) if os.path.exists(W+'/heights.json') else {}
def pic(n):return f'file://{W}/pics/{n}' if LOCAL else AS.get(n,n)
def nb(s):
    s=s.replace('« ','«\u00a0').replace(' »','\u00a0»');return re.sub(r' ([:;?!])','\u00a0\\1',s).replace('Mlle ','Mlle\u00a0').replace('M. ','M.\u00a0').replace('& Cie','&\u00a0Cie')
amp=lambda s:re.sub(r'&(?!\w+;|#)','&amp;',nb(s))
CSS='''body{margin:0}
.b{box-sizing:border-box;padding:40px;background:#F1F1F3;color:#17171C;font-family:'Barlow Semi Condensed',system-ui,sans-serif;font-size:24px;line-height:32px}
.b p{margin:0}.hd{display:flex;align-items:center;gap:20px;margin:0 0 28px;flex-wrap:wrap}.id{background:#17171C;color:#fff;font-size:44px;font-weight:700;line-height:64px;padding:0 20px;border-radius:10px}.hd h1{margin:0;font-size:44px;line-height:60px;font-weight:700}
.tg{font-size:22px;line-height:36px;padding:0 14px;border-radius:18px;background:#DEDEE6;color:#33333D;font-weight:600}.tg.par{background:#FFE2B0;color:#5C3A00}
.cards{display:flex;gap:28px;align-items:flex-start}.cap{font-size:24px;font-weight:600;line-height:36px;margin:0 0 8px;color:#55555F}.cap.n{color:#17171C}
.c{position:relative;width:440px;height:737px;border-radius:13px;overflow:hidden;box-shadow:0 6px 14px #0004;background:#333;flex:none}.c>img{position:absolute;inset:0;width:440px;height:737px;display:block}
.c,.c p{font-family:Bitter,serif;color:#241a18;font-variant-numeric:lining-nums}
.o{position:absolute;left:18px;right:18px;bottom:19px;background:#f7ecd6;border:4px solid #4f8069;padding:12px 16px 13px;text-align:center;font-size:17.4px;line-height:23px}.num{position:absolute;left:13px;top:13px;min-width:62px;height:62px;border-radius:50%;background:#f7ecd6;border:5px solid #2f5f4c;font:800 32px/62px 'Playfair Display',serif;text-align:center}.num.no{background:#c4423c;color:#fff;border-color:#241a18}
.odoc{position:absolute;left:38px;right:36px;top:92px;font-size:22.5px;line-height:30px}.odoc h3{font:800 30px/34px 'Playfair Display',serif;margin:0 0 8px}.odoc p{margin:0 0 13px;font-size:inherit;line-height:inherit}.odoc .hand{font:700 25px/30px Caveat,cursive;color:#1f3f8f}
.pl{position:absolute;left:20px;right:20px;bottom:18px;border-style:solid;border-width:21px;padding:1px 3px 2px;filter:drop-shadow(2px 3px 2px #1a0e1270)}
.pl h4{font:800 21px/24px 'Playfair Display',serif;text-align:center;margin:0 0 5px}.pl h6{font:600 15px/18px Bitter,serif;text-align:center;color:#5f5344;margin:0 0 5px}.pl p{font-size:17.2px;line-height:22px;margin:0 0 7px;text-wrap:pretty}.pl p:last-child{margin:0}.pl .r{border-top:1.5px solid;padding-top:7px}.pl i{color:#5f4f3c}.pl h5{font:800 16px/16px 'Playfair Display',serif;color:#f8f1de;display:table;margin:8px 0 6px;padding:5px 11px 6px}
.p1{border-image:url(@plate1.webp@) 88 fill stretch}.p2{border-image:url(@plate2.webp@) 88 fill stretch}.p3{border-image:url(@plate3.webp@) 88 fill stretch}
.p1 h4{color:#2c477a}.p1 h5{background:#34517f}.p1 .r{border-color:#34517f77}.p2 h4{color:#8d4520}.p2 h5{background:#96502a}.p2 .r{border-color:#a65a3077}.p3 h4{color:#6d3b5e}.p3 h5{background:#6d3b5e}.p3 .r{border-color:#6d3b5e77}
.nd{position:absolute;left:36px;right:36px;top:78px;font-size:20.5px;line-height:27px}.nd h3{font:800 29px/33px 'Playfair Display',serif;color:#2c477a;margin:0 0 4px}.nd h6{font:italic 500 19px/24px Bitter,serif;color:#5f5344;margin:0 0 14px}.nd p{margin:0 0 13px;font-size:inherit;line-height:inherit}.nd .hand{font:700 26px/31px Caveat,cursive;color:#1f3f8f}
.rw{display:flex;gap:14px;border-top:1.5px solid #0003;padding:7px 0;font-size:18.6px;line-height:24px}.rw b{flex:none;width:44px;font-weight:700}.rw.w b{width:98px}
.num,.odoc h3,.nd h3,.pl h4{font-variant-numeric:lining-nums!important}
.red:after{content:'';position:absolute;inset:0;border:19px solid #c4423c;mix-blend-mode:multiply;pointer-events:none}.red .pl{bottom:28px;left:28px;right:28px;z-index:2}
.pl.bk{left:58px;right:58px;top:50%;bottom:auto;transform:translateY(-50%)}
.info{flex:1;min-width:470px;background:#fff;border-radius:12px;padding:24px 28px}.info h2,.sec{font-size:26px;line-height:34px;font-weight:700;margin:0 0 10px}.info p{margin:0 0 12px}
.sec{margin:30px 0 10px}table.t{border-collapse:separate;border-spacing:0;overflow:clip;width:100%;background:#fff;border-radius:12px}.t th,.t td{text-align:left;vertical-align:top;padding:12px 18px;border-bottom:1px solid #DCDCE4;font-size:24px;line-height:32px;font-weight:400}.t thead th{font-weight:700;background:#E4E4EB}.t tbody th{font-weight:600;color:#44444E}.t td.a{color:#5A5A64}.t tbody tr:last-child>*{border-bottom:0}
.dr{margin:24px 0 0;background:#E2EAF7;border-radius:12px;padding:14px 20px}.dr.q{background:#FFE9C4}
.ps{position:absolute;left:38px;right:38px;top:84px;font-size:19.5px;line-height:26px}.ps p{margin:0 0 12px;font-size:inherit;line-height:inherit}.ps h3{font:800 29px/33px 'Playfair Display',serif;color:#2c477a;margin:0 0 4px}.ps h6{font:italic 500 18px/23px Bitter,serif;color:#5f5344;margin:0 0 12px}
.ps .ada,.ps .ada *{font-family:'Playwrite FR Moderne',cursive;color:#28407a}.ps .eli{font-family:'La Belle Aurore',cursive;color:#1d2f57}
.ps .mast{font:800 31px/36px 'Playfair Display',serif;text-align:center;letter-spacing:.2px;border-bottom:4px double #2b2724;padding:0 0 5px;color:#211c1a}.ps .dl{display:flex;justify-content:space-between;font:500 14px/22px Bitter,serif!important;border-bottom:1.5px solid #2b2724;margin:0 0 12px!important;color:#3b3430!important}.ps .hl{font:800 33px/36px 'Playfair Display',serif;color:#211c1a;text-align:center;margin:0 0 10px}.ps .cols{column-count:2;column-gap:20px;column-rule:1.5px solid #8c8478;font-size:19.4px;line-height:26px;hyphens:auto}.ps .cols p{margin:0 0 9px;text-indent:12px}
.ps .ln{display:flex;gap:12px;border-top:1.5px solid #8fa3bf;padding:6px 0 5px;font-size:15.5px;line-height:24px}.ps .ln b{flex:none;width:34px;font-weight:400}
.ps .ord{border-top:1.5px solid #b59d6a;padding:9px 0 10px;font-size:23px;line-height:28px}.ps .ord b{display:block;font:700 17px/23px Bitter,serif;color:#5c3a1c}
.pb{position:absolute;left:38px;right:38px;bottom:44px;border-top:1.5px solid #34517f99;padding-top:10px;font-size:18px;line-height:24px}.pb p{margin:0;font-size:inherit;line-height:inherit}
.lt{display:grid;grid-template-columns:78px 95px 100px 1fr;font-family:'La Belle Aurore',cursive;color:#1d2f57;font-size:15.6px;line-height:43px;white-space:nowrap}.lt span{border-right:1.5px dashed #b9ab90;padding:0 3px}.lt span:nth-child(odd){text-align:right}.lt span:nth-child(4n){border:0}
.none{width:440px;height:737px;box-sizing:border-box;border:3px dashed #B9B9C6;border-radius:13px;padding:32px;color:#5A5A64;flex:none}'''
def fill(s):return re.sub(r'@([\w.-]+)@',lambda m:pic(m[1]),s)
def para(x):
    return f'<h5>Votre mission</h5><p>{amp(x[1])}</p>' if isinstance(x,tuple) else f'<p>{amp(x)}</p>'
def plate(new,o=1,cls=''):
    t,s,b=new;h=(f'<h4>{amp(t)}</h4>' if t else '')+(f'<h6>{amp(s)}</h6>' if s else '');first=True
    for x in b:
        q=para(x)
        if first and h:q=q.replace('<p>','<p class="r">',1)
        first=False;h+=q
    return f'<div class="pl p{o} {cls}">{h}</div>'
def newdoc(d,extra=''):
    t,s,b,k=d;h=f'<h3>{amp(t)}</h3>'+(f'<h6>{amp(s)}</h6>' if s else '')
    if b and isinstance(b[0],tuple):
        w=' w' if len(b[0][0])>2 else '';h+=''.join(f'<div class="rw{w}"><b>{amp(a)}</b><span>{amp(x)}</span></div>' for a,x in b);h+=f'<p class="hand" style="margin-top:14px">{amp(k)}</p>'
    else:
        gap={'(Ici, les':252,'(Ici, le d':330}
        for x in b:
            g=next((v for q,v in gap.items() if x.startswith(q)),0)
            h+=f'<div style="height:{g}px"></div>' if g else f'<p class="{"hand" if x.startswith(("Du rouge","E. ")) else ""}">{amp(x)}</p>'
    return f'<div class="nd">{h}</div>'
def card(img,inner,cls=''):return f'<div class="c {cls}"><img src="{pic(img+".jpg")}" alt="">{inner}</div>'
def oldcard(n,t=None,red=False):
    c=OC[str(n)];num=f'<div class="num{" no" if red else ""}">{n}</div>'
    if c.get('doc'):
        d=c['doc'];d=re.sub(r'<div class="r"[^>]*>|<div>','<div>',d)
        st='top:84px;font-size:18.5px;line-height:24px' if n in(14,75,35) else ''
        if n==50:st='font-size:19px;line-height:25px'
        if n==35:d=d.replace('<p class="hand">','<div style="height:246px"></div><p class="hand">')
        if n==50:d=d.replace('<p class="hand">','<div style="height:340px"></div><p class="hand">')
        return card(c['img'],f'<div class="odoc" style="{st}">{amp(d)}</div>{num}')
    return card(c['img'],f'<div class="o">{amp(c["x"])}</div>{num}')
LET=[['Je n’ai ja','mais écrit :','tu n’as ja','mais quitté'],['Lon','dres. Il pleut','sur tout Lon','dres. Je répare'],['mes l','ainages et','quelques l','ampes :'],['elles ne s','e vendent pas,','et elles ne s','ont'],['pas s','i vieilles. Mes','affaires sont s','ûres.'],['Cherche m','oins loin :','je soigne m','a'],['f','ièvre près','de la f','enêtre :'],['elle n','e ferme pas,','et le froid n','e change jamais.']]
def paper(s):
    i=s['id'];sh=lambda n,x:card('pn_'+n,x)
    if i=='A3':
        t,d,b,_=s['doc'];return sh('news',f'<div class="ps" style="top:78px"><div class="mast">Le Courrier de Londres</div><p class="dl"><span>{d}</span><span>Un penny</span></p><div class="hl">{amp(t)}</div><div class="cols" lang="fr">'+''.join(f'<p>{amp(x)}</p>' for x in b)+'</div></div>')
    if i=='A4':
        t,d,b,k=s['doc'];return sh('note',f'<div class="ps" style="top:92px"><h3 style="font-size:26px;white-space:nowrap">{amp(t)}</h3><h6>{amp(d)}</h6><div class="ada">'+''.join(f'<div class="ln"><b>{a}</b><span>{amp(x)}</span></div>' for a,x in b)+f'<div class="ln"><span>{amp(k)}</span></div></div></div>')
    if i=='D4':
        t,d,b,k=s['doc'];return sh('book',f'<div class="ps" style="top:96px"><h3>{amp(t)}</h3>'+''.join(f'<div class="ord eli"><b>{amp(a)}</b>{amp(x)}</div>' for a,x in b)+f'<div class="ord eli">{amp(k.split("|")[0])}<span style="display:block;margin-top:10px;font-size:29px;color:#1f4fb0;transform:rotate(-2deg)">{amp(k.split("|")[1])}</span></div></div>')
    if i=='D2':
        b=s['doc'][2];return sh('blue',f'<div class="ps" style="top:92px;left:48px;right:46px"><h3>{amp(s["doc"][0])}</h3><p class="eli" style="font-size:24px;line-height:30px;margin-top:8px">{amp(b[0])}</p></div><img src="{pic("pn_valve.png")}" alt="" style="inset:auto;left:120px;top:372px;width:200px;height:auto"><div class="ps" style="top:632px;left:48px;right:46px"><p class="eli" style="font-size:23px;line-height:28px">{amp(b[2])}</p></div>')
    if i=='B7':
        return sh('fold','<div class="ps" style="top:88px;left:30px;right:24px"><div class="lt">'+''.join(f'<span>{amp(c)}</span>' for r in LET for c in r)+'</div><i style="position:absolute;left:124px;top:0;height:344px;border-left:1.5px dashed #b9ab90"></i><i style="position:absolute;left:222px;top:0;height:344px;border-left:1.5px dashed #b9ab90"></i></div><div class="pb">'+''.join(para(x) for x in s['new'][2])+'</div>')
    if i=='C2':
        t,d,b,k=s['doc'];return sh('sheet',f'<div class="ps" style="top:92px"><p class="eli" style="font-size:25px;line-height:31px">{amp(b[0])}</p></div><img src="{pic("pn_dots.png")}" alt="" style="inset:auto;left:34px;top:190px;width:372px;height:197px">')
    if i=='F3b':
        L=next(r[2] for r in s['rows'] if r[0]=='Le bon de commande').split(' / ');h,d=L[0].split('. ',1)
        return sh('book',f'<div class="ps" style="top:96px"><h3>{amp(h)}</h3><p style="font-size:17px;line-height:24px;margin:4px 0 8px">{amp(d)}</p>'+''.join(f'<div class="ord" style="font-size:18px;line-height:26px">{amp(x)}</div>' for x in L[1:4])+f'<p class="eli" style="font-size:27px;line-height:34px;margin-top:16px">{amp(L[4])}</p></div>')
    if i=='A9':
        return sh('sheet',f'<div class="ps" style="top:80px"><h3>{amp(s["new"][0])}</h3></div><img src="{pic("pn_map.jpg")}" alt="" style="inset:auto;left:32px;top:132px;width:376px;height:374px"><div class="pb">'+''.join(para(x) for x in s['new'][2])+'</div>')
def newcard(s,o=1):
    return paper(s) or card('c2_'+s['id'],plate(s['new'],o))
def table(head,rows,ws):
    g=''.join(f'<th scope="col" style="width:{w}%">{h}</th>' for h,w in zip(head,ws));b=''
    for r in rows:
        b+='<tr>'+f'<th scope="row">{amp(r[0])}</th>'+''.join(f'<td class="{"a" if i==0 and len(r)>2 else ""}">{amp(x) if x else "Rien"}</td>' for i,x in enumerate(r[1:]))+'</tr>'
    return f'<table class="t"><thead><tr>{g}</tr></thead><tbody>{b}</tbody></table>'
LV=['1. La question','2. La piste','3. La réponse']
ENI={'A4','A10','B1','B5','B7','B8','C2','C3','C5','D3','D4','E1','E3','F3'}
def phone(n,t):return f'<div><p class="cap n">{t}</p><img src="{pic(n+".jpg")}" alt="" style="width:340px;height:736px;display:block;border-radius:22px"></div>'
def step(s):
    """one card: what is seen, what happens, and every sentence of the game about it"""
    i=s['id'];par=next(c[3] for c in T.CH if c[0]==i[0])
    h=f'<div class="hd"><span class="id">{i}</span><h1>{amp(s["name"])}</h1>'+''.join(f'<span class="tg">{t}</span>' for t in s['tags'])+(f'<span class="tg par">{par}</span>' if par else '')+'</div><div class="cards">';w=80
    if i=='F4':h+=f'<div><p class="cap n">La dernière image</p>{card("c2_F4","")}</div>'
    else:h+=f'<div><p class="cap n">La carte</p>{newcard(s)}</div>'
    w+=468
    if 'back' in s:h+=f'<div><p class="cap n">Au dos</p>{card("c2_K3",plate(("","",[s["back"]]),1,"bk"))}</div>';w+=468
    if i in ENI:h+=phone('en_'+i,'L’énigme, sur téléphone');w+=368
    if i=='F3':h+=phone('en_F3b','Puis le rapport');w+=368
    h+='<div class="info"><h2>Ce qui se passe</h2>'+''.join(f'<p>{amp(x)}</p>' for x in s['flow'])+'</div></div>';w+=560
    rows=[(r[0],r[2]) for r in s.get('rows',[]) if r[2] and not r[2].startswith('Supprimé')]
    if i=='A10':rows.insert(0,('Au-dessus de la carte','Un outil retrouvé. La lame entre juste dans les vis.'))
    if 'end' in s:rows=[('La fin, '+str(k+1),x) for k,x in enumerate(s['end'])]
    for k,t in PLUS.get(i,[]):rows.append((k,t))
    if rows:h+='<div class="sec">Les phrases qui s’affichent pendant le jeu</div>'+table(['Quand','Texte'],rows,[26,74])
    if 'hints' in s:h+='<div class="sec">Les indices</div>'+table(['','Texte'],[(LV[k],x) for k,x in enumerate(s['hints'])],[26,74])
    for when,hs in s.get('stages',[]):h+=f'<div class="sec">Les indices. {amp(when)}</div>'+table(['','Texte'],[(LV[k],x) for k,x in enumerate(hs)],[26,74])
    return h,max(w,1480)
# sentences written in src/lampes.js, next to the riddles
PLUS={'A3':[('Bouton qui y mène','Lire la coupure')],'A11':[('Bouton qui y mène','Regarder dans la lampe')],'B5':[('Au-dessus de la carte','La tige carrée. La manivelle s’emboîte dans le pied de la lanterne.'),('Consigne','Tournez la manivelle, puis appuyez sur les quatre boutons, du soir au matin.'),('Sous la manivelle','Tourner (gardez le doigt appuyé)')],
'B6':[('Boutons','Fouiller. Dire qui vit ici.'),('Bouton qui y mène','Passer derrière le mur')],'B7':[('Si on la plie mal','Pliée ainsi, la lettre ne veut rien dire.')],'B8':[('Bouton','Faire son portrait'),('Consigne','Touchez un blanc du rapport, puis une réponse.'),('Pour valider','C’est notre réponse')],
'B1':[('Bouton, ensuite','Donner une adresse'),('Si on dit 47','« Le 47 de quelle rue ? » demande le cocher.')],'C2':[('Bouton','Poser une vitre'),('Sous la feuille','Vitre rouge. Vitre bleue. Nous avons tout lu.'),('Bouton, ensuite','Aller dans Tanner Street')],'C3':[('Consigne','Choisissez une maison.')],'C4':[('Bouton','Observer les fenêtres'),('Bouton qui y mène','Monter sur le toit')],
'C5':[('Bouton','Suivre les lumières'),('Bouton, ensuite','Chercher les copeaux de laiton (ou « Ouvrir une porte », sans le rapport)')],'D3':[('Sous la balance','Peser. Mettre de côté. La remettre.'),('Bouton, ensuite','Rentrer au salon')],'D4':[('Boutons','Tendre un fil sur le plan. Donner une adresse.'),('Consigne','Touchez deux repères : le fil part du premier, passe par le second, et continue tout droit.')],
'E2':[('Bouton qui y mène','Prendre la valve')],'E3':[('Au-dessus de la carte','Neuf encoches. La valve entre dans la porte.')],'E4':[('Bouton qui y mène','Prendre le chiffon')],'F2':[('Au-dessus de la carte','La dernière valve. La valve a trouvé sa lampe.')],'F3':[('Bouton','Lui répondre'),('Consigne','Touchez une ligne du papier, puis la carte qui prouve le mensonge.'),('Pour valider','Poser cette preuve'),('Bouton qui y mène','Lui parler')]}
RP=dict(R1='R1',R2='B3',R7='B3',R3='D5',R12='D5',R5='A5',R6='A8',R9='A8',R8='B1',R11='B1',R13='F1',R14='E2',R15='R15',R21='R15',R22='A6')
def red(r):
    i,tr,_,_,t,_,new=r
    return f'<div class="hd"><span class="id">{i}</span><h1 style="font-size:28px;line-height:36px;flex:1">{amp(tr)}</h1></div>'+card('c2_'+RP.get(i,i),plate((t,"",[new])),"red"),520
def page_html(title,w,h,body):
    css=CSS;n=[0]
    def bg(m):n[0]+=1;nonlocal css;css+='\n.u%d{background:url(%s)%s}'%(n[0],m[2],m[3]);return f'<{m[1]} class="u{n[0]}" style="{m[4]}{m[5]}"'
    body=re.sub(r'<(\w+) style="([^"]*?)background:url\(([^)]*)\)([^;"]*);?([^"]*)"',lambda m:bg([m[0],m[1],m[3],m[4],m[2],m[5]]),body)
    f='https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@400;500;600;700&family=Bitter:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Playfair+Display:wght@800&family=Caveat:wght@700&family=Special+Elite&family=La+Belle+Aurore&family=Playwrite+FR+Moderne:wght@400&display=swap'.replace('&','&amp;')
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{f}">
<style>
{fill(css)}
</style>
</helmet>
<div class="b" style="width: {w}px; {"" if LOCAL and not h else f"height: {h}px"}">
{fill(body)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h or 800}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def main():
    import extra
    P=[('go','Commencer ici'),('ch','Le dos et l’établi')]+[(c[0].lower(),f'{c[0]}. {c[1]}') for c in T.CH]+[('r','Cartes rouges'),('z','Énigmes et boutons')]
    BO=[]   # path, page, title, w, body
    BO.append(('Main','go','Commencer ici',*extra.start(sys.modules[__name__])));BO+=extra.choices(sys.modules[__name__])
    BO.append(('A0','a','A0 · L’ordre de mission',*extra.order(sys.modules[__name__])))
    for s in T.S:b,w=step(s);BO.append((s['id'],s['id'][0].lower(),f'{s["id"]} · {s["name"]}',b,w))
    for r in T.R:b,w=red(r);BO.append((r[0],'r',f'{r[0]} · {r[4]}',b,w))
    BO.append(('P1','z','P1 · Les énigmes, une par une',*extra.puzzles(sys.modules[__name__])));BO.append(('M1','z','M1 · Les boutons et les petits mots',*extra.words(sys.modules[__name__])))
    out=W+'/out/project';os.makedirs(out,exist_ok=True)
    for f in os.listdir(out):os.remove(out+'/'+f)
    boards={};pos={};notes={};order=[]
    per={'go':1,'ch':2,'r':6,'z':2}
    for pid,_ in P:
        mine=[b for b in BO if b[1]==pid];y=0
        ttl={'go':f'Les lampes {T.NOM}, carte par carte','ch':'Le dos des cartes et l’établi','r':'Les cartes rouges : tous les essais ratés','z':'Les énigmes et les boutons'}.get(pid) or next(f'Chapitre {c[0]}. {c[1]}. {c[2]}' for c in T.CH if c[0].lower()==pid)
        k=per.get(pid,3);rows=[mine[i:i+k] for i in range(0,len(mine),k)];wmax=max(sum(b[4]+80 for b in r)-80 for r in rows)
        notes['t-'+pid]=dict(kind='title1',x=0,y=-240,w=240,maxW=max(wmax,1500),text=ttl,page=pid)
        for r in rows:
            x=0
            for p,_,t,b,w in r:
                h=H.get(p,0);f=p+'.dc.html';boards[f]=dict(x=x,y=y,w=w,h=h or 800,title=t,page=pid);order.append(f);open(f'{out}/{f}','w').write(page_html(t,w,h,b));x+=w+80
            y+=max(H.get(b[0],800) for b in r)+130
    json.dump(dict(v=3,createdOnFiles=dict(v=1,at='2027-01-01T12:00:00Z'),title=f'Les lampes {T.NOM} : cartes et textes',launch=dict(view='canvas',page='go'),pages=[dict(id=i,name=n) for i,n in P],boards=boards,order=order,notes=notes,designSystems=[]),open(out+'/canvas.json','w'),ensure_ascii=False)
    print(len(BO),'boards')
if __name__=='__main__':main()
