# new French texts. card: (title, subtitle, [paragraphs]) ; title None = no title on the card. N(..)=narration in a card that has dialogue
N=lambda t:f'<i class="nn">{t}</i>'
M=lambda t:('M',t)
P={
1:('La malle du grenier','',[N('Votre oncle, un vieux détective, vous a légué sa malle. Il a laissé un mot sur le couvercle.'),'« Prenez ma lampe, et inspectez tous les recoins. Cette malle est à vous… si vous savez l’ouvrir ! »',M('Ouvrez la malle, et apprenez à jouer en chemin.')]),
10:('Le grenier','',['Un fauteuil, beaucoup de livres, et la fameuse malle, au milieu de la poussière. Quelqu’un a laissé tomber quelque chose sur le tapis.']),
8:('La malle','',['Elle a voyagé dans onze villes. Elle est fermée, et il faut une clé pour l’ouvrir.']),
3:('Une clé dorée','',['Elle est froide, un peu lourde, et très bien astiquée.']),
11:('Dans la malle','',['Une lettre, un petit coffre et un filtre rouge vous attendent. Le filtre file droit dans votre sac.']),
15:('DOC','',['<p class="ov1">Cher successeur,</p><p>J’ai renversé mon encre rouge sur cette lettre… Mais une tache n’arrête pas un détective !</p><div class="ed">Le numéro de mon coffre<b>4 1 7 2</b><i class="redx"></i></div><p class="cta">Avant de l’ouvrir, regardez bien le dos du coffre.</p>']),
20:(None,'',['Quatre molettes ferment ce petit coffre. Il n’a pas une seule rayure : votre oncle en a toujours pris grand soin.']),
70:('L’insigne','',['C’est l’insigne de détective de votre oncle. Il est à vous, maintenant. Il ne reste plus qu’une question.']),
30:(None,'',['Crac ! La clé vient de casser dans la serrure.','Dans une vraie enquête, trois fausses pistes en peu de temps vous coûtent une minute.']),
}
row=lambda r:'<table>'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in r)+'</table>'
L={
1:('Les lampes Croft','Londres, novembre 1895',[N('Un mot vous attend sous la porte.'),'« Huit personnes de la ville se sont fait voler une lampe. Le lendemain matin, chacune l’a retrouvée devant sa porte… réparée ! Notre nom est gravé dessus. La police en rit, moi pas. Venez vite, je vous en prie ! A. Croft »']),
10:('Le salon de Mlle Croft','',['« Un voleur qui répare ! On m’a ri au nez… » '+N('La lampe posée sur la table est revenue ce matin. Celle de la fenêtre est la sienne. Le tournevis, par terre, n’est à personne.'),M('Trouvez le voleur, et pourquoi il répare.')]),
13:('DOC','',['<h3>Incendie chez un chapelier</h3><p><i>12 novembre 1885</i></p><p>Hier soir, quarante chapeaux et un comptoir ont brûlé dans Orchard Street. Personne n’est blessé. Une lampe Croft a cédé.</p><p>« Chaque pièce a été choisie dans son atelier, pas chez nous », déclare la société Sterne &amp; Cie, qui vend ces lampes.</p><p>M. Croft et son apprenti, Ned Webb, 19 ans, sont introuvables depuis.</p>']),
14:('DOC','',['<h3>Novembre 1895 : ce qu’ils ont vu</h3>'+row([('15','une lumière, derrière le château d’eau'),('23','rien'),('38','rien : on dormait à poings fermés'),('49','une lumière, derrière le gazomètre'),('51','une lumière, derrière la grande cheminée'),('67','une lumière, derrière le pont'),('76','une lumière, derrière l’horloge'),('94','une lumière, derrière le château d’eau')])+'<p class="hand">Le numéro est écrit sous la lampe.</p>']),
21:('La lampe réparée','',['Elle porte le numéro 38, et elle est vraiment laide : un gros ventre de verre, enfermé dans cinq barres de laiton. À l’intérieur, quelque chose est plus neuf que le reste.']),
5:('Un tournevis','',['Un vieux tournevis au manche de buis. Il a tourné bien des vis, et il peut encore servir.']),
4:('La vitre rouge','',['Une petite vitre rouge, dans un cadre de laiton. Mlle Croft l’a trouvée sur l’établi de son père, et en a fait un presse-papiers. Quand on regarde à travers, tout ce qui est rouge disparaît.']),
34:('La lampe de Mlle Croft','',['« C’est la numéro 1. Mon père l’a faite dans notre cuisine, l’a prêtée à la société comme modèle, puis me l’a offerte. Depuis son départ, je ne l’allume plus, et personne n’a le droit de l’ouvrir ! » '+N('Le voleur n’est jamais venu pour celle-ci. Mlle Croft en est presque vexée.')]),
48:(None,'',['Mlle Croft a marqué en rouge les huit maisons, avec le numéro de chaque lampe. Elle a aussi dessiné tout ce qui se voit de loin.']),
26:(None,'',['Chaque barre tient par une vis. Presque toutes se desserrent vers la gauche, comme d’habitude… Presque toutes. Un mot est gravé au dos.']),
44:('Dans la lampe','',['Au milieu du vieux laiton et de la suie, quatre choses n’ont rien de vieux : une vitre bleue, une petite pièce brillante, une feuille pliée et une longue bande de papier frisée. Le voleur n’a rien pris dans cette lampe. Il y a mis quelque chose.']),
8:('La vitre bleue','',['Une petite vitre bleue, dans un cadre de laiton. Son crochet permet d’y accrocher une autre vitre. Quand on regarde à travers, tout ce qui est bleu disparaît.']),
12:('Une valve neuve','',['Cette pièce laisse monter l’huile, ou la coupe. Elle est en laiton massif, limée à la main, sans nom de fabricant, et on l’a posée cette semaine. Pourtant, la lampe marchait très bien avant : sa propriétaire le jure. Quant à l’ancienne valve, elle a disparu.']),
17:(None,'',['Les lettres se suivent, l’une sous l’autre, sans former un seul mot. La bande ne veut pas rester à plat : elle se remet toujours à friser. Elle n’a ni brûlure, ni trace de doigts.']),
35:('DOC','',['<p class="hand">J’ai réparé ces deux lampes sur mon toit, et les autres où j’ai pu.</p><p class="hand h2">J’ai mis du rouge et du bleu par-dessus, en cas de visite.</p>']),
31:('Le marchand de lanternes','31, Marl Lane',['De la poussière, et des lampes jusqu’au plafond. Depuis le printemps, la boutique est louée à un certain N. Webb, que personne n’a jamais vu de jour. Au fond, il n’y a pas de porte. Pourtant, la boutique est bien plus courte dedans que dehors.']),
28:('L’enseigne tournante','',['Cette grande lanterne de bois devait tourner pour attirer les clients. Mais elle est contre le mur du fond, et personne ne peut la voir de la rue. Il y a un trou carré dans son pied.']),
9:('Une manivelle','',['Vous la décrochez du mur, et la posez sur le comptoir. Elle est en fer, et bien graissée : elle sert tous les jours.']),
37:(None,'',['Cinq roues, six axes, et un locataire qui n’aime pas les visites : il retire les roues en partant.']),
45:('La pièce derrière le mur','',['Un lit de camp, un établi, une lampe encore tiède… L’homme est parti avant que l’enseigne ait fini de tourner. Il a laissé un marteau marqué « N. W. », et une lettre sans timbre.']),
19:(None,'',['La lettre est adressée à Mlle Croft, sans signature. Elle est bien ennuyeuse. Pourtant, on l’a pliée et dépliée si souvent que le papier est devenu tout doux.']),
64:(None,'',['Des tiges tordues, comme la cage d’une lampe après une tempête, et une petite lampe sur un rail. Mais l’homme qui travaille ici range même ses vis par taille : ce désordre n’est pas un hasard.']),
47:('Le toit du 47','',['Un toit plat, une échelle, une chaise de fer, une lampe à volet. Personne n’habite ici : l’homme y travaille les nuits claires, et d’ici, on voit sa fenêtre.','Sur le volet, il a écrit à la craie : « Répétez-moi exactement la même chose, et je saurai que vous êtes un ami. »']),
52:(None,'',['Des lumières s’allument et s’éteignent quand les gens passent avec une lampe. Prenez votre temps, et notez ce que vous voyez. L’un d’eux ne fait pas que passer.']),
72:('L’atelier sous la rue','',['Des limes, des étaux, du verre, et un registre de commandes ouvert sur un tabouret. La porte du fond vient de se fermer.','Mlle Croft pose la main sur l’établi, là où un coude a usé le bois. Elle ne dit rien.']),
50:('DOC','',['<h3>La valve</h3><p>En laiton, d’une seule pièce. Jamais en zinc : dans une boutique chauffée, il tient un hiver, et dans une maison calme, dix ans au plus. Ensuite, la maison brûle.</p><p class="hand">E. Croft, 1884. Pour la porte, voir au dos.</p>']),
61:(None,'',['Ce sont les anciennes valves : une par lampe réparée, huit en tout. Si une seule est de la main de M. Croft, l’incendie est sa faute.']),
56:('La dernière porte','',['Elle est en fer, sans poignée ni trou de serrure. Au milieu, il n’y a qu’un creux à neuf encoches. De la lumière passe dessous et, de l’autre côté, quelqu’un retient son souffle.']),
75:('DOC','',['<h3>Dernière page</h3>'+row([('1884','Un boulanger, à côté du four. Le château d’eau cache le pont.'),('Janv. 1885','Un chapelier, Orchard Street. L’horloge cache le château d’eau.'),('Oct. 1885','Une institutrice, qui lit tard. L’horloge cache le gazomètre.'),('Oct. 1885','Une vitrine : la lampe décore, on ne l’allume jamais. Le gazomètre cache le pont.')])+'<p class="hand">Vu de la porte de chacun. L’une des quatre ne peut pas attendre : c’est pour cette nuit.</p>']),
39:(None,'',['Un fiacre vous ramène au salon. Il faut faire vite : au lever du jour, l’homme sera parti pour de bon. « Allez-y », dit Mlle Croft, et elle regarde par la fenêtre.','Sous les barres, une bague de laiton tient tout. Il n’y a plus de vis, juste une rainure et un ergot d’acier.']),
11:('La première valve','',['Du laiton massif, neuf encoches, trois anneaux, un trou carré. Sous le pied, il y a deux poinçons : « E. C. 1884 », et « Vu et approuvé, Sterne & Cie ». Un an avant l’incendie, la société avait donc la bonne valve entre les mains.']),
67:(None,'',['La valve entre sans un bruit, jusqu’aux épaules, et tourne comme une clé. Cette porte a été faite pour une seule visite.']),
16:('La dernière valve','',['Du laiton, neuf encoches, trois anneaux, un trou carré. Les traits de lime brillent encore : il l’a faite ce soir, pour une seule lampe. Elle est plus lourde qu’elle n’en a l’air.']),
63:('La maison de l’institutrice','',[N('L’institutrice ouvre tout de suite : elle lisait. Sur la table, au milieu des cahiers, brûle une lampe Croft. La flamme est bien trop haute, et elle monte.'),'« Elle fait cela depuis lundi ! »']),
79:('Juste à temps','',['La vieille valve sort en trois morceaux, puis tombe en poussière. La neuve prend sa place, et la flamme se couche, ronde et calme. « Dites-lui que je n’ai jamais cru ce journal ! » dit l’institutrice.','Vous courez jusqu’à la porte de fer. « C’est fait. » Derrière, une chaise grince. Il écoute, maintenant : prenez la carte 70.']),
70:('La largeur d’une main','',['« Dix ans… Sterne a juré que chaque pièce sortait de mon atelier ! C’était sa parole contre la mienne, et lui, il avait des papiers. Ne m’apportez pas de papiers. Montrez-moi quelque chose qui pèse dans la main ! »']),
22:(None,'',['Un tournevis ne sert à rien sur du papier. Maintenant, il y a un trou dedans.']),
30:(None,'',['Une manivelle n’a rien à faire sur une lampe : le verre fait un petit crac. Vous remettez tout en place, l’air de rien.']),
33:(None,'',['La lampe est dans la vitrine, astiquée comme une pomme, et aussi froide que le verre. Personne n’en a jamais approché une allumette.']),
41:(None,'',['La lampe est à côté du four depuis onze ans, et elle brûle comme au premier jour. Le boulanger vous donne un petit pain chaud, et un drôle de regard : il est quatre heures du matin.']),
42:(None,'',['À travers la vitre bleue, la lampe de Mlle Croft est une lampe bleue. Rien de plus.']),
57:(None,'',['Un monsieur très endormi, en très longue chemise de nuit, vous ouvre. Il ne voit pas du tout de quoi vous parlez.']),
58:(None,'',['Depuis 1886, la maison est à un dentiste. La chapellerie n’est plus qu’une histoire que les voisins racontent, avec de plus en plus de chapeaux.']),
73:(None,'',['C’est un entrepôt vide. L’homme a bien travaillé ici, une nuit, mais il ne reste qu’une brique tiède, et beaucoup de courants d’air.']),
74:(None,'',['La première valve irait. Mais c’est la seule qui date d’avant l’incendie, et une porte de fer l’attend.','« Il en a fait une autre, dit Mlle Croft. Je connais mon père ! »']),
}
BK={'p':{20:'Je lis toujours de droite à gauche.'},'l':{26:'La manie de M. Croft : quand le bord d’une vis a une encoche, tout se fait à l’envers.',50:'Il faut à cette porte le cœur de la première lampe, et les mêmes tours, dans le même ordre, mais vus de la chaise qui est derrière.',75:'Jusqu’au Nouvel An 1885, j’ai coulé chaque valve moi-même. Ensuite, c’est Sterne.'}}
ORD={'p':[1,10,8,3,11,15,20,70,30],'l':[1,10,13,14,21,5,4,34,48,26,44,12,17,8,35,31,28,9,37,45,19,64,47,52,72,50,61,75,56,39,11,67,16,63,79,70,22,30,33,41,42,57,58,73,74]}
def lay(c):
    t,s,b=c;h=(f'<h4>{t}</h4>' if t else '')+(f'<h6>{s}</h6>' if s else '')
    return h+''.join(f'<h5>Votre mission</h5><p>{x[1]}</p>' if isinstance(x,tuple) else f'<p>{x}</p>' for x in b)
import re
def nb(s):
    s=s.replace('« ','«\u00a0').replace(' »','\u00a0»');return re.sub(r' ([:;?!])','\u00a0\\1',s)
if __name__=='__main__':
    import json,os
    assert set(ORD['p'])==set(P) and set(ORD['l'])==set(L),(set(ORD['l'])^set(L))
    out={k:{n:({'doc':nb(c[2][0])} if c[0]=='DOC' else {'lay':nb(lay(c))}) for n,c in T.items()} for k,T in (('p',P),('l',L))}
    js='const PR='+json.dumps(out,ensure_ascii=False)+',PB='+json.dumps({k:{n:nb(x) for n,x in v.items()} for k,v in BK.items()},ensure_ascii=False)+''';
for(const k in PR)for(const n in PR[k]){const c=STORIES[k].cards[n],q=PR[k][n];if(q.doc)c.doc=[q.doc,q.doc];else{c.lay=[q.lay,q.lay];delete c.x;delete c.x2}}
for(const k in PB)for(const n in PB[k])STORIES[k].cards[n].back=[PB[k][n],PB[k][n]];
'''
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../src/stories/9-prop.js'),'w').write(js)
