"""SPOILERS. Les lampes Croft: proposed French texts, in the order of play. Used by board.py (the review board) and chain.py (the test of the chain).
A step: id, card (its number in the old game), name, tags, new (title, subtitle, paragraphs) or doc, back, flow, rows [label, old, new], hints, stages, draw.
In a paragraph, N(...) is the narrator when somebody else also speaks; M(...) is the mission."""
N=lambda t:f'<i>{t}</i>'
M=lambda t:('M',t)
LI='lieu';OB='objet du sac';EN='énigme';PA='papier'
def row(a):return [(x,y) for x,y in a]

CH=[('A','Le salon','Le début. On ne peut ouvrir que la lampe 38, celle de Mlle Croft.',''),
('B','La boutique','S’ouvre avec A11. Se joue en même temps que le chapitre C.','En même temps que C'),
('C','Le toit','S’ouvre avec A11. Se joue en même temps que le chapitre B.','En même temps que B'),
('D','L’atelier sous la rue','Il faut avoir fini B et C. D3 et D4 se jouent en même temps.',''),
('E','La première lampe','S’ouvre avec D3. La maison F1 peut se visiter avant ou après.',''),
('F','La dernière nuit','F1 s’ouvre avec D4. F2 demande aussi la valve de E4.','')]

# the two screens read before the first card, written like the manor's in src/affaires.js
AFF=dict(n='Les lampes Croft',but='Trouver qui vole les lampes.',
 x='Londres, novembre 1895. Huit lampes ont été volées. Chacune est revenue le lendemain devant la porte de son propriétaire, réparée. L’homme qui les a fabriquées, lui, est porté disparu depuis dix ans.',
 m='Découvrir qui vole ces lampes, et pourquoi il les rapporte réparées.',d='Une heure, avant le prochain vol.')

S=[]
def st(id,card,name,tags,**k):S.append(dict(id=id,card=card,name=name,tags=tags,**k))

# ---------------------------------------------------------------- A
st('A1',1,'Les lampes Croft',['début'],
 new=('Les lampes Croft','Londres, novembre 1895',[N('Un soir de brouillard. Ada Croft, la fille d’un lampiste, vous ouvre avant même que vous ne frappiez.'),'« Entrez, détectives, je vous attendais ! Huit personnes se sont fait voler une lampe. Le lendemain matin, chacune l’a retrouvée devant sa porte… réparée ! Notre nom est gravé dessus. La police trouve cela très drôle. Pas moi ! »']),
 flow=['Première carte. Le temps ne tourne pas encore.','Bouton : « Commencer ». Il ouvre A2.'],
 draw='À refaire : la porte de Mlle Croft, avec le numéro 38, entrouverte, et le salon éclairé derrière. Enlever le mot, et la lampe 38 : elle est déjà sur la table du salon.')

st('A2',10,'Le salon de Mlle Croft',[LI],
 new=('Le salon de Mlle Croft','',['« Un voleur qui répare ! dit Mlle Croft, incrédule. Hier soir, ma lampe était sur cette table. Cette nuit, elle a disparu. Ce matin, elle m’attendait devant la porte, et le voleur avait oublié son tournevis ! J’ai interrogé les sept autres victimes, et j’ai dessiné un plan. »',N('La lampe a repris sa place sur la table. Une deuxième lampe est posée près de la fenêtre.'),M('Découvrez qui vole ces lampes, et pourquoi il les rapporte réparées.')]),
 flow=['Bouton : « Fouiller le salon ». On y trouve A4, A5 et A6 sur la table, A7 et A8 près de la fenêtre, A9 au mur.','A6 et A7 vont dans le sac.','Deux choses à faire en même temps : comprendre la liste (A4), et ouvrir la lampe réparée.','Mlle Croft parle de son père quand la liste est comprise.','Ensuite : essayer un outil du sac sur une lampe.'],
 rows=[('Si on touche le fauteuil','','Le fauteuil est tourné vers la table. Mlle Croft compte y passer la nuit, au cas où le voleur reviendrait.'),
  ('Si on touche les tiroirs','','Les factures de l’atelier Croft, rangées par année. La dernière date de novembre 1885.'),
  ('Si on touche la fenêtre','','Le brouillard a avalé les rues. Il ne reste de Londres que les toits, et des centaines de fenêtres allumées, jusqu’à la Tamise.')],
 stages=[('Tant qu’il reste quelque chose à trouver',['Qu’est-ce que le voleur a laissé derrière lui ?','Regardez bien la table, puis le bord de la fenêtre, et le plan au mur.','Prenez la lampe, le tournevis et la liste sur la table, la vitre rouge et l’autre lampe près de la fenêtre, et le plan au mur.']),
  ('Ensuite',['Le voleur a réparé la lampe de Mlle Croft. Qu’a-t-il changé ?','La réponse est à l’intérieur. Ouvrez la lampe, comme il l’a fait.','Utilisez le tournevis sur la lampe réparée.'])],
 draw='Enlever les dossiers rouges sur le fauteuil : on croit que c’est un indice. Poser le tournevis sur la table, à côté de la lampe 38.')

st('A3',13,'La coupure de journal',[PA],
 doc=('Incendie chez un chapelier','12 novembre 1885',['Hier soir, dans Orchard Street, le feu a pris chez un chapelier. Quarante chapeaux et un comptoir ont brûlé. Personne n’est blessé. Une lampe Croft est en cause : une de ses pièces a cédé.','« Chaque pièce a été choisie dans son atelier, pas chez nous. Nous n’en avons jamais vu une seule », déclare la société Sterne & Cie, qui vend ces lampes. Elle montre un bon de commande signé de sa main.','Le lampiste, M. Elias Croft, et son apprenti, Ned Webb, 19 ans, sont introuvables.'],''),
 flow=['Donnée par Mlle Croft quand on a compris la liste A4 : elle raconte alors la disparition de son père.','Elle sert en D4, puis à la fin.'],
 hints=['Qui accuse M. Croft, dans cet article ?','La société Sterne vendait ces lampes. Que dit-elle pour se défendre ?','Sterne jure n’avoir jamais vu une seule pièce. Gardez la coupure : vous pourrez vérifier, un jour, si c’est vrai.'],
 draw='Rien à changer. Je pose le texte sur le papier vide.')

st('A4',14,'Les huit vols',[EN],
 doc=('Ce qu’ils m’ont raconté','Il y a eu au moins un vol chaque nuit, sept nuits de suite',row([('15','C’était la veille de la pluie.'),('23','Trois nuits avant vous. La grande horloge sonnait deux heures. Il dévissait déjà, de la main gauche.'),('38','Chez moi, la nuit dernière. Je dormais à poings fermés.'),('49','La nuit juste avant vous.'),('51','Le lendemain de la pluie. La grande horloge sonnait deux heures. Il refermait ma porte, de la main droite.'),('67','J’ai été le premier, et le seul, cette nuit-là.'),('76','La veille du 49.'),('94','Il pleuvait à verse.')]),'Le numéro est celui de la maison, et de sa lampe.'),
 flow=['Trouvée sur la table du salon. Se joue en même temps que la lampe (A10).','On range les huit vols sur sept nuits, puis on dit ce que cela prouve.','Réussie : Mlle Croft donne la coupure A3. Elle ne quitte pas la maison avant : le cocher et Tanner Street attendent que la liste soit comprise.'],
 rows=[('Partir avant d’avoir compris la liste','','« Pas encore, dit Mlle Croft. Je veux d’abord savoir ce que dit ma liste. »'),('Bouton','','Ranger les nuits'),('Consigne','','Placez chaque maison sur sa nuit. Ensuite, dites ce que vous en concluez.'),
  ('Les conclusions','','Le voleur court très vite / Une horloge est en retard / Ils sont deux / Un témoin ment'),
  ('Erreur, les nuits','','Une maison, au moins, n’est pas à sa place.'),('Erreur, la conclusion','','« Mais alors, demande Mlle Croft, à deux heures, où était-il ? »'),
  ('Réussi','','« Deux ! » Mlle Croft s’assoit. « Il y a dix ans, deux hommes ont disparu la même nuit. On venait de casser toutes nos vitres… » Elle sort d’un tiroir une vieille coupure de journal, et vous la tend sans la regarder.')],
 hints=['Huit vols en sept nuits. Que s’est-il passé, la nuit où il y en a eu deux ?','Commencez par ceux qui comptent à partir de la nuit dernière. Il reste trois maisons, qui se suivent autour de la pluie.','Dans l’ordre : 67, 15, 94, puis 23 et 51 la même nuit, 76, 49 et 38. Deux vols à la même heure, dans deux maisons différentes : ils sont deux.'],
 note='Nouvelle énigme. La liste servait à tracer des lignes sur le plan ; elle sert maintenant à comprendre qu’il y a deux hommes.',
 draw='Un simple papier, écrit de la main de Mlle Croft.')

st('A5',21,'La lampe réparée',['on y essaie un outil'],
 new=('La lampe réparée','',['C’est une vieille lampe au gros ventre de verre, avec cinq vis sur le dessus, rangées en couronne. Sur le socle, on lit le numéro de la maison : 38. Derrière le verre, une petite pièce brille comme un sou neuf.']),
 flow=['Trouvée sur la table du salon.','Bouton : « Essayer un objet ».','Tournevis : ouvre A10. Vitre rouge : carte rouge R5.'],
 hints=['Qu’est-ce qui peut briller, dans une si vieille lampe ?','Le verre est retenu par les cinq vis du dessus.','Utilisez le tournevis sur la lampe réparée.'],
 draw='Enlever le papier sur la table. C’est le modèle de toutes les lampes Croft.')

st('A6',5,'Un tournevis',[OB],
 new=('Un tournevis','',['Mlle Croft a ramassé ce vieux tournevis devant sa porte, à côté de la lampe. Il a tant servi que le manche de buis a pris la forme d’une main gauche.']),
 flow=['Trouvé sur la table du salon, à côté de la lampe réparée. Il va dans le sac.','Il reste dans le sac jusqu’à E1.','« Une main gauche » : ce détail sert à la toute fin.','Il sert sur A5, puis sur la lampe numéro 1, quand Mlle Croft le demande.'],
 hints=['Qu’est-ce que le voleur a ouvert avec ce tournevis ?','Il était posé à côté de la lampe qu’il rapportait.','Utilisez le tournevis sur la lampe réparée.'],
 draw='Enlever les trois vis et les dossiers : on croit que ce sont des indices.')

st('A7',4,'La vitre rouge',[OB],
 new=('La vitre rouge','',['Une petite vitre rouge, dans un cadre de laiton. C’est un cadeau du père de Mlle Croft. Elle s’en sert de presse-papiers, et n’a jamais su à quoi elle servait. Quand on regarde à travers, tout ce qui est rouge disparaît.']),
 flow=['Trouvée près de la fenêtre du salon. Elle va dans le sac, et en sort quand la feuille C2 est lue.','Sert en C2, avec la vitre bleue.'],
 hints=['Cette vitre efface le rouge. Qu’y aurait-il à lire dessous ?','Cherchez un papier écrit en plusieurs couleurs. Une seule vitre ne suffira peut-être pas.','Gardez-la pour la feuille à deux encres, cachée dans la lampe réparée. Il vous faudra aussi la vitre bleue.'],
 draw='Enlever le crayon.')

st('A8',34,'La lampe numéro 1',['on y essaie un outil'],
 new=('La lampe numéro 1','',['« C’est la numéro 1, dit Mlle Croft. Mon père, Elias Croft, l’a faite dans notre cuisine, avant toutes les autres. Il l’a prêtée à la société Sterne, comme modèle, puis me l’a offerte. Depuis son départ, je ne l’allume plus. Et personne n’a le droit de l’ouvrir ! »',N('Le voleur est passé à côté sans y toucher. Mlle Croft en est presque vexée.')]),
 flow=['Trouvée près de la fenêtre du salon.','Tournevis : réponse gratuite de Mlle Croft, sans carte rouge. Ce n’est donc plus une erreur.','Vitres : R6 et R9. Manivelle : R10.','Plus tard, en D3, c’est elle qui vous demande de l’ouvrir. Le tournevis ouvre alors E1, sans passer par le bouton.'],
 rows=[('Tournevis sur cette lampe','Mlle Croft pose la main sur sa lampe. « Pas celle-ci. Pas sans une très bonne raison. »','Mlle Croft pose la main sur sa lampe. « Rangez ce tournevis ! Le jour où il faudra l’ouvrir, je vous le demanderai moi-même. »'),
  ('Texte de la carte, après D3','','« Allez-y, dit Mlle Croft. Ouvrez la numéro 1. » Elle a déjà débarrassé la table.')],
 hints=['Le voleur avait deux lampes sous la main. Pourquoi a-t-il laissé celle-ci ?','Il ne prend que les lampes qu’il veut réparer. La numéro 1 n’a peut-être pas besoin de lui.','Laissez-la pour l’instant. Mlle Croft vous demandera elle-même de l’ouvrir.'],
 stages=[('Quand Mlle Croft a demandé de l’ouvrir',['Qu’y a-t-il dans la toute première lampe ?','Personne ne l’a ouverte depuis dix ans, et Mlle Croft vous le demande elle-même.','Utilisez le tournevis sur la lampe numéro 1.'])],
 draw='Enlever le papier, à droite. Garder le socle rouge et la plaque 1, et remonter la lampe : l’étiquette ne doit pas les cacher.')

st('A9',48,'Le plan de Mlle Croft',[PA],
 new=('Le plan de Mlle Croft','',['Mlle Croft a dessiné ce plan elle-même, rue par rue. Les huit maisons volées y sont en rouge, et elle a ajouté tout ce qui se voit de loin. « La police s’en est servie pour poser ses tasses ! »']),
 flow=['Trouvé au mur du salon.','Les noms de rues aident à lire la bande B1.','Il sert surtout en D4, pour trouver la maison en danger. C’est la seule fois où l’on y trace des lignes.'],
 rows=[('Les noms de rues','','Hall Street, Malt Lane, Earl Lane, Coal Yard, Park Lane, Marl Lane, Mill Row'),('Avant d’avoir vu le registre','','Vous n’avez encore aucune ligne à tracer.')],
 hints=['À quoi peut servir un plan, quand on cherche quelqu’un ?','Il porte des noms de rues, des numéros, et tout ce qui se voit de loin.','Gardez-le à portée de main : vous aurez une adresse à lire, puis une maison à trouver.'],
 draw='Garder le plan du jeu. Ajouter les sept noms de rues, et enlever la maison 47.')

st('A10',26,'Les traces du voleur',[EN],
 new=('Les traces du voleur','',['Cinq vis tiennent la lampe, et un ressort les resserre toutes si on ne les tourne pas dans le bon ordre. « Mon père ferme toutes ses lampes ainsi, dit Mlle Croft. Il n’a jamais voulu me dire l’ordre ! »','Le voleur, lui, le connaissait. Il a tourné chaque vis une seule fois, à la lueur d’une bougie, et sa bougie a coulé d’un coup.']),
 flow=['S’ouvre avec le tournevis, sur A5.','On regarde chaque vis à la loupe, à côté de la pointe du tournevis, puis on les tourne dans l’ordre.','La carte garde l’ordre trouvé. Il resservira deux fois : sur la lampe numéro 1 (E1), puis sur la porte de fer, vu à l’envers (E3).','Ensuite : bouton « Regarder dans la lampe ». Il ouvre A11.'],
 rows=[('Bouton','Démonter la lampe','Regarder les vis'),('Consigne','Touchez une barre, puis tournez sa vis.','Touchez une vis pour la regarder de près, puis tournez-les dans l’ordre du voleur.'),
  ('Mauvais ordre','La vis se serre encore plus : mauvais sens.','Un ressort claque, et les cinq vis se resserrent. Ce n’est pas l’ordre du voleur.'),
  ('Réussi','Le verre se soulève. Dedans, il y a bien plus qu’une mèche.','Le verre se soulève. Vous avez refait, un par un, les gestes du voleur. Quelque chose glisse au fond de la lampe.')],
 hints=['Le voleur a laissé des traces sur ces vis. Dans quel ordre sont-elles arrivées ?','La cire est tombée en une seule coulée, sur deux vis. Laquelle avait-il déjà tournée à ce moment-là ? Et toutes les éraflures ne se ressemblent pas.','Tournez la 2 (la cire l’a recouverte après), la 4 (il a cassé la cire en la tournant, et son doigt est le plus noir), la 1, la 5, puis la 3 (la pointe du tournevis était déjà ébréchée).'],
 note='Nouvelle énigme, à essayer dans la page des énigmes.',
 draw='Nouveau dessin : le dessus de la lampe, cinq vis en couronne. Cire entière sur la 2, cassée sur la 4. Traces de doigt de plus en plus pâles sur la 4, la 1 et la 5. Double éraflure sur la 3.')

st('A11',44,'Dans la lampe',[LI],
 new=('Dans la lampe','',['Au milieu de la vieille suie, vous trouvez quatre choses toutes neuves : une vitre bleue, une petite pièce brillante, une feuille pliée menu, et une longue bande de papier, frisée comme un copeau.','« Il m’a laissé tout cela ! dit Mlle Croft. Il veut donc que je le retrouve. »']),
 flow=['Bouton : « Fouiller la lampe ». On y trouve A12, B1, C1 et C2.','C1 va dans le sac.','Si on n’a pas encore regardé la lampe numéro 1 (A8), Mlle Croft vous la montre avant de partir.','Ensuite : deux pistes à la fois, la bande (chapitre B) et la feuille (chapitre C).'],
 rows=[('Si on touche les vis','','Mlle Croft a déjà rangé les petites vis en ligne. Elle tient cela de son père.'),('Si on touche le socle','','Sous le socle, deux mots sont gravés : « Croft, Londres ».')],
 hints=['Qu’est-ce que le voleur a laissé dans cette lampe ?','Prenez tout ce qui est neuf. Les deux papiers mènent à deux endroits différents : vous pouvez vous partager le travail.','Prenez la vitre bleue, la petite pièce, la feuille et la bande de papier.'],
 draw='Rien à changer : les quatre choses neuves, bien séparées sur le tissu vert.')

st('A12',12,'Une valve neuve',[LI],
 new=('Une valve neuve','',['C’est une valve : elle laisse monter l’huile jusqu’à la flamme, et elle éteint la lampe quand on tourne la clé. Celle-ci est en laiton massif, sans nom de fabricant, et limée à la main pour cette lampe-là. Le voleur l’a posée cette nuit.','« J’allume ma lampe tous les soirs, et elle marchait très bien ! dit Mlle Croft. Pourquoi changer cette pièce ? » L’ancienne n’est plus là. Elle remet la neuve à sa place.']),
 flow=['Trouvée dans la lampe. Elle reste au tableau : elle appartient à la lampe 38, on ne l’essaie nulle part.','Elle apprend à reconnaître une bonne valve, pour D3.'],
 hints=['La lampe marchait. Pourquoi le voleur a-t-il changé cette pièce ?','Elle est lourde, en laiton, et faite à la main. Plus personne ne travaille ainsi.','Retenez sa forme et son métal. Cette valve ne va que dans la lampe 38, et elle y reste.'],
 draw='Montrer les trois anneaux et les larges épaules de la valve, comme en E2. Enlever l’outil coupé, à gauche.')

# ---------------------------------------------------------------- B
st('B1',17,'Les petites lampes',[EN],
 new=('Les petites lampes','',['Sur cette longue bande de papier, il n’y a pas une seule lettre, mais des rangées de petites lampes dessinées. « Une lettre pour moi ! dit Mlle Croft. Mais dans quelle langue ? »']),
 flow=['Trouvée dans la lampe, en A11.','Réussie, la carte garde la phrase lue : « Ada. Marl Lane, trente et un. Tourne la lanterne. »','Ensuite : bouton « Donner l’adresse au cocher ». On tape le numéro : 31 ouvre B2. Un autre numéro : carte rouge R15.'],
 rows=[('Bouton','Enrouler la bande','Déchiffrer la bande'),('Consigne','Choisissez une pièce de la lampe, et enroulez la bande autour. Glissez le doigt dessus pour la faire tourner.','Touchez une petite lampe, puis une lettre. La même lampe vaut toujours la même lettre.'),
  ('Lettre déjà prise','','Cette lettre est déjà prise par une autre petite lampe.'),
  ('Réussi','Une adresse. Il la garde là où personne n’irait la chercher : dans une lampe, et en morceaux.','« Ada… Personne ne m’appelle plus ainsi », dit Mlle Croft.'),
  ('Question du cocher','','« Et à quel numéro ? » demande le cocher.')],
 hints=['À qui écrit-on, et par quel mot commence une lettre ?','Le premier mot est un prénom. Cherchez ensuite, sur le plan de Mlle Croft, un nom de rue qui a les mêmes lettres aux mêmes places.','Le premier mot est ADA. Le nom se termine par LANE : Earl est impossible, car le E sert déjà, donc c’est MARL LANE. On lit ensuite : TRENTE ET UN, TOURNE LA LANTERNE. Donnez le 31 au cocher.'],
 note='Nouvelle énigme, à essayer dans la page des énigmes.',
 draw='Nouveau dessin : la bande à plat, sur le tissu vert de A11. Les petites lampes sont dessinées par le jeu.')

st('B2',31,'Le marchand de lanternes',[LI],
 new=('Le marchand de lanternes','31, Marl Lane',['Des lampes poussiéreuses montent jusqu’au plafond. La boutique est louée depuis le printemps. « Mais le marchand, personne ne l’a jamais vu de jour », dit le cocher.','Il n’y a pas de porte au fond. Pourtant, la boutique est bien plus courte dedans que dehors, et des traces de pas s’arrêtent net contre le mur.']),
 flow=['S’ouvre avec le numéro 31.','Bouton : « Fouiller la boutique ». On y trouve B3 au fond et B4 au mur.'],
 rows=[('Si on touche la caisse','','La caisse est vide, et couverte de poussière. Le marchand ne cherche pas à vendre.'),('Si on touche les étagères','','Il y a des lampes de toutes les tailles, mais pas une seule lampe Croft.')],
 hints=['Pourquoi la boutique est-elle plus courte dedans que dehors ?','La bande de papier disait : « Tournez la lanterne. » Trouvez la lanterne, et de quoi la faire tourner.','Regardez l’enseigne, au fond, et prenez la manivelle accrochée au mur. Utilisez-la sur l’enseigne.'],
 draw='Enlever le papier sur le comptoir. Ajouter des traces de pas dans la poussière, jusqu’au mur du fond. Garder la manivelle au mur.')

st('B3',28,'L’enseigne tournante',['on y essaie un outil'],
 new=('L’enseigne tournante','',['C’est une grande lanterne de bois, faite pour tourner et attirer les clients. Mais le marchand l’a installée contre le mur du fond, là où personne ne la voit de la rue. Dans son pied, au milieu d’un cadre de laiton, on voit le bout d’une tige carrée.']),
 flow=['Trouvée au fond de la boutique.','Bouton : « Essayer un objet ».','Manivelle : ouvre B5. Tournevis : R2. Vitres : R7.'],
 hints=['À quoi sert une enseigne que personne ne voit de la rue ?','Quelque chose doit s’emboîter sur la tige carrée. Regardez les murs de la boutique.','Utilisez la manivelle sur l’enseigne.'],
 draw='Garder le trou carré. Ajouter au sol des rayures en arc de cercle : elles montrent dans quel sens l’enseigne tourne.')

st('B4',9,'Une manivelle',[OB],
 new=('Une manivelle','',['Vous la décrochez du mur. Son bout est creux, et le creux est carré. Toute la boutique est couverte de poussière, sauf cette manivelle : elle est propre, bien graissée, et elle sert tous les jours.']),
 flow=['Trouvée au mur de la boutique. Elle va dans le sac.','Elle y reste jusqu’à la fin : on peut se tromper avec.'],
 hints=['Qu’est-ce que le marchand fait tourner tous les jours, dans cette boutique ?','Cherchez une tige carrée, au pied d’un objet que personne ne voit de la rue.','Utilisez la manivelle sur l’enseigne.'],
 stages=[('Une fois le mur ouvert',['Le mur est ouvert. La manivelle peut-elle encore servir ?','Elle n’était faite que pour l’enseigne.','Vous n’en avez plus besoin.'])],
 draw='Rien à changer : le bout carré va dans le trou de l’enseigne.')

st('B5',37,'La lanterne du marchand',[EN],
 new=('La lanterne du marchand','',['La manivelle fait tourner un tambour, derrière une fente étroite. À chaque cran, on n’y voit passer qu’un petit trait de lumière.','Sur le socle, il y a quatre boutons de laiton, et ces mots gravés : « Du soir au matin ».']),
 flow=['S’ouvre avec la manivelle, sur B3.','La dernière image, la flamme trop haute et le verre noir, annonce la lampe de l’institutrice (F1).','On tourne vite pour voir l’image, puis on appuie sur les quatre boutons dans l’ordre.','Ensuite : bouton « Passer derrière le mur ». Il ouvre B6.'],
 rows=[('Bouton','Poser les roues','Tourner la manivelle'),('Mauvais ordre','L’enseigne tourne à l’envers, et se referme.','Les quatre boutons remontent d’un coup. L’ordre n’est pas le bon.'),
  ('Réussi','L’enseigne tourne, et tout le mur avec elle. Derrière : une lampe au verre encore tiède, et personne.','La lanterne tourne, et tout le mur avec elle. Derrière le mur, il y a une pièce, et personne dedans.')],
 hints=['Un trait à la fois, cela ne veut rien dire. Et si l’œil les voyait tous ensemble ?','Tournez longtemps et vite. C’est la même lampe, à quatre moments de la nuit : que deviennent l’huile et la suie, heure après heure ?','D’abord la lampe pleine et propre, le triangle. Puis le rond, allumée. La vague a autant d’huile, mais plus de suie : on vient de la souffler. Enfin le carré, rallumée, presque vide et toute noire.'],
 stages=[('Une fois l’image vue',['C’est la même lampe, à quatre moments de la nuit. Lequel vient en premier ?','L’huile descend, et la suie monte. Mais deux images ont autant d’huile l’une que l’autre.','Triangle, rond, vague, puis carré.'])],
 note='Nouvelle énigme, à essayer dans la page des énigmes.',
 draw='Nouveau dessin : la lanterne ouverte, son tambour derrière une fente, et quatre boutons de laiton sur le socle. L’image du tambour est dessinée par le jeu.')

st('B6',45,'La pièce derrière le mur',[LI],
 new=('La pièce derrière le mur','',['Un lit de camp, une marmite, des bottes sous la table : quelqu’un vit ici. Il est parti avant que la lanterne ait fini de tourner.','Il n’a rien eu le temps de ranger : sa soupe est encore tiède.']),
 flow=['Bouton 1 : « Fouiller la pièce ». Chaque objet touché dit une chose, et une seule. On y trouve aussi la lettre B7.','Bouton 2 : « Dire qui vit ici ». Il ouvre B8.','B7 et B8 se jouent en même temps.'],
 rows=[('Si on touche le lit','','Il n’y a qu’un seul lit, et un seul oreiller.'),
  ('Si on touche le marteau','','Deux lettres sont gravées dans le manche : « N. W. »'),
  ('Si on touche la veste','','On a cousu une pièce à chaque coude. Celle du bras droit est déjà usée jusqu’à la trame. Celle du bras gauche est comme neuve.'),
  ('Si on touche la marmite','','Il reste un fond de soupe tiède. Sur l’étagère, deux ronds sans poussière marquent la place de deux bols.'),
  ('Si on touche les bottes','','Les semelles sont blanches de chaux. Entre les clous, de minuscules copeaux dorés sont restés plantés.'),
  ('Si on touche le seau','','Un reste de chaux. Sur l’étiquette : « Pour blanchir les murs des caves ».'),
  ('Si on touche les clés','','Sur les étiquettes, on lit « porte », « réserve », « caisse »… Ce sont les clés de la boutique, et elles n’ouvrent rien d’autre.'),
  ('Si on touche l’échelle','','L’échelle monte à une lucarne, restée ouverte. C’est par là qu’il est parti.')],
 hints=['L’homme qui vit ici est parti très vite. Qu’a-t-il laissé ?','Touchez tout, et notez ce que chaque objet raconte. Il y a aussi une lettre sur la table. Vous pouvez vous partager le travail.','Regardez le lit, le marteau, la veste, la marmite, les bottes et le seau. Prenez la lettre, puis dites qui vit ici.'],
 draw='Enlever la vitre rouge sur le lit et l’établi aux tiges. Ajouter une veste pendue, des bottes, un seau de chaux, une marmite, une étagère vide et une petite lanterne à bougie. Montrer des copeaux de laiton sous une semelle. Montrer le marteau en entier, avec « N. W. ».')

st('B7',19,'La lettre jamais postée',[EN],
 new=('La lettre jamais postée','',['La lettre est pour Mlle Croft, et personne ne l’a signée. Elle parle de pluie, de lainages et de fièvre : rien de bien passionnant. Pourtant, on l’a pliée et dépliée si souvent que le papier en est tout doux.']),
 flow=['Trouvée en B6.','Un seul mot de la lettre change, dans la partie que les plis cachent. Le message reste le même.','Elle aide à choisir la bonne fenêtre, en C5.'],
 rows=[('Bouton','Plier la lettre','Plier la lettre'),('Consigne','Trois vieux plis dans le papier. Touchez-en deux.','Cinq vieux plis dans le papier. Touchez-en deux.'),('Valider','C’est bien le message','C’est bien le message'),
  ('La lettre, à plat','Je n’ai jamais écrit : tu n’as jamais quitté Londres. Il pleut sur tout Londres. Je répare mes lainages et quelques lampes : elles ne se vendent pas, et elles ne sont pas si laides. Mes affaires sont sûres. Cherche moins loin : je soigne ma fièvre près de la fenêtre : elle ne ferme pas, et le froid ne change jamais.','Je n’ai jamais écrit : tu n’as jamais quitté Londres. Il pleut sur tout Londres. Je répare mes lainages et quelques lampes : elles ne se vendent pas, et elles ne sont pas si vieilles. Mes affaires sont sûres. Cherche moins loin : je soigne ma fièvre près de la fenêtre : elle ne ferme pas, et le froid ne change jamais.'),
  ('La lettre, pliée','Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais.','Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais.'),
  ('Réussi','Mlle Croft la relit deux fois, pliée. « Mon père écrivait ainsi. Mais c’est lui qui a appris à écrire à Ned, lettre après lettre : je n’ai jamais su les distinguer. » Deux hommes ont quitté Londres, cet hiver-là. L’un des deux n’est donc jamais parti.','Mlle Croft relit deux fois la lettre pliée, et doit s’asseoir sur le lit de camp. « On dirait l’écriture de mon père… Mais Ned Webb, son apprenti, a appris à écrire avec lui, et je n’ai jamais su distinguer leurs lettres. Dix ans ! Et pas un mot. »'),('Ensuite, si sa fenêtre a déjà répondu','','« Une fenêtre qui ne change jamais… C’est celle qui nous a répondu ! » dit Mlle Croft.')],
 hints=['Pourquoi plier cent fois une lettre qui ne dit rien ?','Ce sont les plis qui parlent, pas les phrases.','Pliez selon le premier et le dernier pli : « Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais. »'],
 draw='Dans la lettre, « laides » devient « vieilles ». Enlever la vis, à gauche. Sur l’enveloppe, écrire « Miss A. Croft ».')

st('B8',64,'Qui vit ici ?',[EN],
 new=('Qui vit ici ?','',['Mlle Croft regarde la pièce sans oser y toucher. « Dites-moi qui habite là. Et où il va, le soir. »']),
 flow=['S’ouvre depuis B6.','On complète le rapport : six trous, et plusieurs réponses pour chacun. Chaque réponse se prouve avec un objet de la pièce.','Le rapport dit ce qu’il faut chercher dans le couloir des caves, en C5.'],
 rows=[('Le rapport','','L’homme qui vit ici s’appelle [Elias Croft / Ned Webb / M. Sterne]. Il dort [seul / avec un autre homme]. Il est [droitier / gaucher]. Chaque soir, il porte [du courrier / de la soupe / des lampes] à quelqu’un, [sur un toit / dans une cave / dans une autre boutique]. Pour trouver la bonne porte, il faudra chercher, sur le seuil, [de la sciure / du charbon / de la farine / des copeaux de laiton].'),
  ('Une ou deux erreurs','','Vous y êtes presque. Une ou deux réponses ne tiennent pas.'),('Plus d’erreurs','','Plusieurs réponses ne tiennent pas. Revoyez les objets de la pièce.'),
  ('Réussi','','« Ned ! dit Mlle Croft. Il vit ici, et il nourrit quelqu’un qui se cache… » Elle fait briller un copeau de laiton au bout de son doigt. « Quelqu’un qui fabrique des valves. »')],
 hints=['Que fait cet homme, tous les soirs, avec deux bols ?','Un objet seul ne dit pas grand-chose. Rapprochez la veste du marteau, et le seau des bottes. Puis regardez mieux ce qui brille sous les semelles.','Ned Webb (le marteau, et le journal) dort seul, et il est droitier (la veste). Chaque soir, il porte de la soupe (la marmite) dans une cave (le seau, et la chaux des bottes). Devant la bonne porte, il y aura des copeaux de laiton, comme sous ses semelles.'],
 note='Nouvelle énigme. Elle remplace l’ombre des tiges, et apprend à faire le rapport de la fin.',
 draw='Reprendre le dessin de B6.')

# ---------------------------------------------------------------- C
st('C1',8,'La vitre bleue',[OB],
 new=('La vitre bleue','',['Une petite vitre bleue, dans un cadre de laiton. Quand on regarde à travers, tout ce qui est bleu disparaît.']),
 flow=['Trouvée dans la lampe, en A11. Elle va dans le sac, et en sort quand la feuille C2 est lue.','Sert en C2, avec la vitre rouge (A7).'],
 hints=['Pourquoi le voleur a-t-il laissé une vitre dans cette lampe ?','Mlle Croft en a une toute pareille dans son salon, mais d’une autre couleur.','Utilisez-la sur la feuille à deux encres. Elle n’y montre pas la même chose que la vitre rouge.'],
 draw='La poser sur le tissu vert de A11 : c’est là qu’on la trouve. Enlever le crochet.')

st('C2',35,'La feuille à deux encres',[EN],
 doc=('Mon toit','',['Mon toit est dans Tanner Street. Trouvez lequel.','(Ici, les chiffres noirs, sous des traits rouges et bleus.)'],''),
 flow=['Trouvée dans la lampe, en A11.','On y pose les vitres de son sac, l’une après l’autre : chacune montre un texte différent.','Ensuite, si la liste A4 est comprise : bouton « Aller dans Tanner Street ». Il ouvre C3.','Tournevis : R1. Manivelle : R11.'],
 rows=[('Consigne','Placez vos vitres devant la feuille.','Posez une vitre sur la feuille, et faites-la glisser.'),('Sans vitre','Vous n’avez pas encore de vitre colorée.','Des milliers de petits points rouges et bleus. À l’œil nu, on ne lit rien.'),
  ('Avec la vitre bleue','','Mon voisin de gauche a plus de cheminées que moi. Une maison plus haute me cache l’horloge.'),('Avec la vitre rouge','','À gauche, aucun toit ne dépasse le mien. Une seule autre maison a autant de cheminées que moi.')],
 hints=['Pourquoi deux couleurs, sur une feuille illisible ?','Une vitre efface l’encre de sa couleur, et laisse voir l’autre. Mlle Croft a une vitre dans son salon, et il y en avait une dans la lampe.','Lisez la feuille avec la vitre rouge, puis avec la vitre bleue. Vous aurez quatre renseignements. Allez ensuite dans Tanner Street.'],
 note='Nouvelle énigme, à essayer dans la page des énigmes.',
 draw='Une feuille pliée, comme les autres papiers. Les points sont dessinés par le jeu.')

st('C3',48,'Tanner Street',[EN],
 new=('Tanner Street','',['Sept maisons se serrent les unes contre les autres. La lune se lève à gauche, et la grande horloge est à droite. « Il pleut de la suie, par ici, dit le cocher. À quelle porte je vous laisse ? »']),
 flow=['S’ouvre depuis C2.','On choisit la maison sur le dessin. La 47 ouvre C4. Une autre : R15.'],
 rows=[('Bouton','Tendre les fils','Choisir une maison'),('Réussi','Les deux fils se croisent sur une seule maison. Voilà son toit.','Une échelle est posée contre le mur du 47. Vous montez.'),('Une deuxième mauvaise maison','','Une dame en bonnet de nuit vous ouvre, une bougie à la main. Elle vous conseille d’aller dormir, vous aussi.'),
  ('Le 38, donné au cocher','','« Le 38 ? Mais c’est chez moi ! » dit Mlle Croft.')],
 hints=['Que voit-on, et que ne voit-on pas, depuis chaque toit ?','Prenez les quatre renseignements un par un, et barrez les maisons qui ne vont pas.','C’est le 47. À sa gauche, le 45 a plus de cheminées que lui, et aucun toit ne dépasse le sien. À droite, le 53 lui cache l’horloge. Et seul le 59 a, comme lui, une seule cheminée.'],
 note='Nouvelle carte. Le plan de Mlle Croft ne sert donc plus qu’une fois à tracer des lignes, en D4.',
 draw='Nouveau dessin : sept maisons vues de face, la nuit, aux numéros 39, 43, 45, 47, 53, 55 et 59. Hauteurs et cheminées exactes, lune à gauche, horloge à droite.')

st('C4',47,'Le toit du 47',[LI],
 new=('Le toit du 47','',['Ici, vous êtes au-dessus du brouillard, sous les étoiles. Il n’y a personne, seulement une chaise de fer, et une lampe à volet tournée vers les maisons d’en face.','Sur le volet, on a écrit à la craie : « Répondez-moi comme je vous parle, et je saurai que c’est un ami. »']),
 flow=['S’ouvre avec le numéro 47.','Bouton : « Observer les fenêtres ». Il ouvre C5.'],
 rows=[('Trop tôt, sans la lettre B7','Tant de fenêtres, et toutes clignotent. Vous pourriez rester là jusqu’au matin. Quelque chose, quelque part, doit dire quoi chercher.','Supprimé. On peut observer tout de suite : ce n’est jamais une erreur.')],
 hints=['Qui peut parler à quelqu’un, d’un toit à une fenêtre, en pleine nuit ?','Sa lampe éclaire les maisons d’en face. Quelqu’un, là-bas, doit pouvoir la voir.','Observez les fenêtres d’en face.'],
 draw='Un vrai toit plat, sans planches, qui sort du brouillard : les rues sont cachées, les fenêtres d’en face restent nettes. Ajouter des traces de craie sur le volet.')

st('C5',52,'Les fenêtres',[EN],
 new=('Les fenêtres','',['Derrière les vitres, les lumières s’allument et s’éteignent : les gens vont de pièce en pièce avec leur lampe. Vous vous asseyez à tour de rôle sur la chaise de fer, et vous prenez des notes.']),
 flow=['S’ouvre depuis C4.','Chaque fenêtre dit trois fois la même chose, puis change, sauf une. Seule la lettre pliée (B7) dit qu’il faut regarder plus longtemps.','Réussi : le passage s’ouvre dans la rue.','Ensuite, avec le rapport B8 : bouton « Chercher les copeaux de laiton ». Il ouvre D1. Sans le rapport, on peut aller dans la boutique, et revenir.'],
 rows=[('Consigne','Touchez une fenêtre pour la suivre. Avec la lampe du toit, vous pouvez répondre.','Touchez une fenêtre pour la suivre. Avec la lampe du toit, vous pouvez répondre.'),
  ('Boutons','Éclairer, Pause, Envoyer','Éclairer, Attendre, Envoyer'),
  ('Réponse d’une autre fenêtre','Une lampe vous répond une fois, par politesse, puis reprend sa route. Ce n’est pas lui.','Une lampe vous répond une fois, par politesse, puis reprend sa route. Ce n’est pas lui.'),
  ('Aucune réponse','Pas de réponse. Aucune fenêtre ne dit cela.','Pas de réponse. Aucune fenêtre ne dit cela.'),
  ('Réussi','La fenêtre s’éteint. Puis, en bas dans la rue, un ressort se détend, et une petite porte s’ouvre. Derrière, des marches, et un long couloir de portes de cave, chacune avec son numéro. L’une d’elles est la sienne. Ne l’aurait-il pas noté quelque part, à sa façon ?','La fenêtre s’éteint. En bas, dans la rue, un ressort se détend, et une petite porte s’ouvre. Quelques marches descendent vers un long couloir de caves, aux murs blancs de chaux. Il y a là vingt portes, et elles se ressemblent toutes.'),
  ('Sans le rapport B8','','« Nous n’allons pas réveiller vingt familles ! dit Mlle Croft. Quelqu’un descend ici tous les soirs. Trouvons d’abord où il habite. »'),('Avec le rapport B8','','Devant une seule porte, des copeaux de laiton brillent sur le seuil. Elle n’est même pas fermée à clé : on vient d’y entrer en courant.')],
 stages=[('Tant qu’on n’a pas plié la lettre',['Parmi toutes ces fenêtres, laquelle est celle du voleur ?','Les lumières changent sans cesse, au hasard des gens qui passent. Regardez chaque fenêtre assez longtemps.','Il a écrit ce qu’il faut chercher dans une lettre. Pour la trouver, suivez l’autre piste, celle de la bande de papier.']),
  ('Ensuite, tant que la fenêtre n’a pas répondu',['Parmi toutes ces fenêtres, laquelle est celle du voleur ?','La lettre pliée le dit : sa fenêtre ne change jamais. Suivez chacune assez longtemps, car les autres se répètent un moment, puis changent. Ensuite, répondez-lui comme il vous parle.','C’est la troisième fenêtre éclairée de la rangée du haut, en partant de la droite : quatre éclats, une pause, six éclats. Faites exactement pareil, et envoyez.']),
  ('Une fois le passage ouvert',['Quelqu’un descend dans ces caves tous les soirs. Où habite-t-il ?','La bande aux petites lampes mène chez lui. Ses affaires vous diront ce qu’il faut chercher devant ces portes.','Il vit derrière la lanterne, à Marl Lane. Dites qui il est : il a des copeaux de laiton sous ses semelles. Cherchez les mêmes, devant les portes des caves.'])],
 draw='Les fenêtres restent au même endroit : l’énigme s’en sert.')

# ---------------------------------------------------------------- D
st('D1',72,'L’atelier sous la rue',[LI],
 new=('L’atelier sous la rue','',['Des limes et des étaux couvrent l’établi, et deux bols de soupe y fument encore. Un registre de commandes est resté ouvert sur une caisse. Au fond, une porte de fer vient de se refermer.','Le bois de l’établi est creusé à gauche, là où un coude s’est posé pendant des mois. Mlle Croft y met la main. Elle ne dit rien.']),
 flow=['S’ouvre depuis C5, avec le rapport B8.','Bouton : « Fouiller l’atelier ». On y trouve D2 et D3 sur l’établi, D4 sur la caisse, D5 au fond.','D3 et D4 se jouent en même temps.'],
 rows=[('Trop tôt','Pas encore. Une porte de cave, peut-être. Mais le passage est-il ouvert, et êtes-vous bien sûrs du numéro ?','Supprimé. La question ne se pose qu’une fois le passage ouvert.'),
  ('Si on touche l’étau','','L’étau est vide. Tout autour, des copeaux de laiton brillent comme de l’or.'),('Si on touche la lampe','','Le verre est brûlant. Il y a une minute, on travaillait encore ici.')],
 hints=['L’homme qui travaille ici s’est enfermé. De quoi a-t-il peur ?','Il n’ouvrira pas sans une bonne raison. Son dessin, son plateau et son registre racontent la même histoire : vous pouvez vous partager le travail.','Prenez le dessin et le plateau sur l’établi, et le registre sur la caisse. Regardez aussi la porte de fer, au fond.'],
 draw='Le registre doit être celui de D4 : couverture brune, coins dorés. Ajouter deux bols de soupe et une balance sur l’établi, un tabouret vide devant, et poser le registre sur une caisse.')

st('D2',50,'Le dessin de 1884',[PA],
 doc=('La valve','',['En laiton, d’une seule pièce, et jamais en zinc. Elle pèse dix-sept onces. Dans une boutique chauffée, le zinc tient un hiver. Dans une maison calme, dix ans, pas un de plus. Puis il cède, et la maison brûle.','(Ici, le dessin de la valve.)','E. Croft, 1884. Pour la porte, voir au dos.'],'hand'),
 back='La porte s’ouvre avec la valve de ma première lampe, et dans le même ordre que toutes mes lampes. Mais je l’ai réglée assis sur ma chaise, de l’autre côté.',
 flow=['Trouvé sur l’établi de D1.','Il sert de modèle en D3.','Le dos sert en E3, et la carte sert encore à la fin.'],
 hints=['À quoi reconnaît-on une valve de M. Croft ?','Comptez les encoches et les anneaux, regardez le trou et les épaules, puis comparez avec le plateau. Lisez aussi le dos.','Elle a neuf encoches, trois anneaux, un trou carré et des épaules larges. Au dos, il dit ce que veut la porte : le cœur de sa première lampe.'],
 draw='Dessiner la même valve qu’en E2, au trait.')

st('D3',61,'Le plateau de valves',[EN],
 new=('Le plateau de valves','',['Huit vieilles valves attendent dans leurs petites cases, une pour chaque lampe réparée, à côté d’une balance. « Le journal accuse mon père, dit Mlle Croft. S’il a fabriqué une seule de ces valves, alors le journal a raison… »']),
 flow=['Trouvé sur l’établi de D1.','Il faut avoir vu le dessin D2.','À l’œil, trois valves sont parfaites. Il faut penser à les peser.','Réussi : c’est Mlle Croft qui propose d’ouvrir la lampe numéro 1. Bouton : « Rentrer au salon ». Il ouvre E1.'],
 rows=[('Bouton','Trier les valves','Trier les valves'),('Sans le dessin','','Il y a huit valves, et rien pour les comparer. Il vous faut un modèle.'),
  ('Consigne','Touchez une valve pour la tenir à côté du dessin, touchez-la encore pour l’écarter. Ne gardez que les siennes.','Comparez les valves avec le dessin, et servez-vous de la balance. Ne gardez que celles de M. Croft.'),
  ('Boutons','Mettre de côté, La remettre, J’ai fini de trier','Peser, Mettre de côté, La remettre, J’ai fini de trier'),
  ('Erreur','Regardez mieux. Au moins une de celles que vous gardez est différente aussi.','Regardez mieux : ce que vous gardez n’est pas comme le dessin.'),('Si on garde seulement des valves parfaites','','« À l’œil, oui, dit Mlle Croft. Mais mon père disait que l’œil ne suffit jamais. »'),
  ('Réussi','Aucune n’est de lui. Vous en pesez une dans la main : légère comme un bouton. Sous la dorure, on trouve du zinc, et un nom : Sterne & Cie. Et pas deux pareilles : on les a fait couler là où c’était le moins cher. C’est un début, pas une preuve. Il vous faut, à côté, une pièce plus vieille que l’incendie.','Aucune de ces valves n’est de M. Croft. Sous la dorure, vous trouvez du zinc, et un minuscule poinçon : une couronne.'),
  ('Mlle Croft, ensuite','','« Les siennes étaient en laiton, je le sais ! dit Mlle Croft. Mais qui nous croira ? » Elle réfléchit. « La numéro 1… Personne ne l’a ouverte depuis dix ans. Rentrons ! Cette fois, c’est moi qui vous le demande. »')],
 stages=[('Pendant le tri',['Comment être sûr qu’une valve est bien de M. Croft ?','Trois d’entre elles ressemblent parfaitement au dessin. Mais l’œil ne dit pas en quoi elles sont faites.','Pesez les valves 2, 5 et 7 : elles sont bien trop légères. Aucune n’est de lui, mettez-les toutes de côté.']),
  ('Après le tri',['Où trouver une vraie valve de M. Croft ?','M. Croft a fait une lampe avant toutes les autres, et le voleur l’a laissée à sa place.','Rentrez au salon avec Mlle Croft, et ouvrez la lampe numéro 1.'])],
 draw='Trois valves (2, 5 et 7) deviennent identiques au dessin de 1884. Ajouter une petite balance à côté du plateau, et une minuscule couronne sous une valve retournée.')

st('D4',75,'Le registre de commandes',[PA],
 doc=('Dernière page','',row([('1884','Un boulanger, à côté du four. Le château d’eau cache le pont.'),('Janv. 1885','Un chapelier, Orchard Street. L’horloge cache le château d’eau.'),('Oct. 1885','Une institutrice, qui lit tard. L’horloge cache le gazomètre.'),('Oct. 1885','Une vitrine, pour décorer, jamais allumée. Le gazomètre cache le pont.')]),'Vu de la porte de chacun.|Encore une, cette nuit.'),
 back='Jusqu’au Nouvel An 1885, j’ai coulé chaque valve moi-même. Ensuite, Sterne me les a livrées toutes faites, et bien dorées. Même celle de ma fille.',
 flow=['Trouvé sur la caisse de D1.','On choisit la lampe en danger, puis on cherche sa maison sur le plan A9. Bouton : « Tendre un fil », d’un repère à un autre.','Ensuite : bouton « Donner l’adresse au cocher ». 63 ouvre F1, mais seulement quand on a la dernière valve. 33, 41 et 58 : cartes rouges R16, R17, R18.'],
 hints=['Quatre lampes, et une seule en danger cette nuit. Laquelle ?','Lisez aussi le dos de cette page, le dessin de la valve et la coupure de journal. Trois de ces lampes peuvent attendre.','La valve du boulanger est en laiton. La boutique du chapelier a déjà brûlé. La lampe de la vitrine n’est jamais allumée. Il reste l’institutrice. Sur le plan, la ligne du gazomètre à l’horloge continue jusqu’au 63. Donnez le 63 au cocher.'],
 note='« Registre » remplace « carnet » : dans l’app, « Carnet » est déjà un bouton.',
 draw='Rien à changer. C’est le modèle du registre.')

st('D5',56,'La dernière porte',['on y essaie un outil'],
 new=('La dernière porte','',['La porte est en fer, sans poignée et sans trou de serrure. Il n’y a qu’un creux, à neuf encoches. Un rai de lumière passe dessous. De l’autre côté, quelqu’un retient son souffle.']),
 flow=['Trouvée au fond de D1.','Bouton : « Essayer un objet ».','Première valve (E2) : ouvre E3. Manivelle : R12. Tournevis : R3.'],
 hints=['Avez-vous déjà vu un objet à neuf encoches ?','Il faut une valve faite par M. Croft lui-même. Le dos de son dessin dit où la trouver.','La première valve est dans la lampe numéro 1. Triez d’abord les valves du plateau : Mlle Croft vous demandera ensuite d’ouvrir la lampe.'],
 stages=[('Une fois la première valve trouvée',['Qu’avez-vous dans votre sac qui a neuf encoches ?','Le dos du dessin le dit : la porte veut le cœur de la première lampe.','Utilisez la première valve sur la dernière porte.'])],
 draw='Rien à changer. C’est le modèle de la porte.')

# ---------------------------------------------------------------- E
st('E1',39,'La première lampe',[EN],
 new=('La première lampe','',['Un fiacre vous ramène au salon, au grand galop. « Allez-y », dit Mlle Croft, et elle regarde par la fenêtre.','Cinq vis tiennent la lampe numéro 1. Personne ne l’a touchée depuis dix ans : il n’y a ni suie, ni cire, ni la moindre éraflure.']),
 flow=['S’ouvre depuis D3, quand Mlle Croft le demande. Le tournevis a servi : Mlle Croft le garde, et il quitte le sac.','Il n’y a plus de traces à lire. On se souvient de ce que Mlle Croft a dit en A10 : son père ferme toutes ses lampes dans le même ordre.','Ensuite : bouton « Prendre la valve ». Il donne E2.'],
 rows=[('Bouton','Tourner la bague','Tourner les vis'),('Mauvais ordre','La rainure s’arrête net. Un ressort renvoie l’ergot tout en haut.','Un ressort claque, et les cinq vis se resserrent.'),
  ('Réussi','La bague glisse avec un petit soupir d’air. Au cœur de la lampe, quelque chose de lourd brille : prenez la carte 11. La voiture attend devant la porte.','Le verre se soulève avec un petit soupir d’air. Au cœur de la lampe, du laiton brille. « C’est bien lui, dit Mlle Croft tout bas. Toujours le même ordre. » Devant la maison, le fiacre attend.')],
 hints=['Il n’y a aucune trace sur ces vis. Comment connaître l’ordre ?','Vous avez déjà ouvert une lampe de M. Croft ce soir. Mlle Croft vous a dit quelque chose, à ce moment-là.','C’est le même ordre que sur la lampe réparée : 2, 4, 1, 5, puis 3.'],
 note='L’ancienne bague à rainures disparaît. Ce qu’on a compris au début suffit, et c’est le plaisir de cette étape.',
 draw='Reprendre le dessin de A10, avec le socle rouge et la plaque 1, et sans aucune trace.')

st('E2',11,'La première valve',[OB],
 new=('La première valve','',['La valve est en laiton massif, avec neuf encoches, trois anneaux et un trou carré. Vous la retournez. Sous le pied, il y a deux poinçons : « E. C. 1884 », et une petite couronne, avec ces mots : « Vu et approuvé, Sterne & Cie ».']),
 flow=['Trouvée dans la lampe numéro 1. Elle va dans le sac, et y reste jusqu’à la fin.','Sur D5 : ouvre E3. Sur F1 : R14.'],
 stages=[('Avant d’ouvrir la porte',['Que prouve cette valve ? Et que peut-elle ouvrir ?','Dans l’atelier, une porte n’a pas de serrure, seulement un creux à neuf encoches.','Utilisez la première valve sur la dernière porte.']),
  ('Après',['Que prouve cette valve ?','La société Sterne jure qu’elle n’a choisi aucune pièce. Regardez bien les deux poinçons.','Gardez-la pour l’homme derrière la porte : c’est une de vos deux preuves.'])],
 draw='C’est le modèle de la valve. Les poinçons, avec la petite couronne, doivent se voir quand on la retourne.')

st('E3',67,'La serrure',[EN],
 new=('La serrure','',['La valve entre sans un bruit, jusqu’aux épaules, et tourne comme une clé. Autour du creux, il y a cinq points, en couronne. De l’autre côté, une chaise grince, puis plus rien.']),
 flow=['S’ouvre avec la première valve, sur D5.','Il faut l’ordre des vis (A10) et le dos du dessin (D2). Vu de l’autre côté de la porte, la droite devient la gauche.','Ensuite : bouton « Prendre le chiffon ». Il donne E4.'],
 rows=[('Bouton','Tourner la pièce','Tourner la valve'),('Consigne','La pièce entre dans la serrure. Sept tours.','Tournez la valve vers chacun des cinq points, dans l’ordre.'),
  ('Erreur','Elle revient au départ d’un coup.','Elle revient au départ d’un coup.'),('Les tours de la lampe, à l’endroit','Exactement les tours de la lampe. Elle va jusqu’au bout, et revient d’un coup.','C’est bien l’ordre des lampes, mais la porte n’en veut pas. La valve revient d’un coup.'),
  ('La même erreur, encore','Exactement les tours de la lampe, et pourtant elle revient au départ. Où était-il assis, quand il a écrit cela ?','C’est bien l’ordre des lampes, et la porte n’en veut toujours pas. Où est-il assis, celui qui a fabriqué cette porte ?'),
  ('Réussi','La porte s’ouvre de la largeur d’une main, et vous reprenez la valve. Il y a une chaîne. « Allez-vous-en », dit une voix. « Non. Attendez. Il reste une lampe à réparer, cette nuit, et la moitié de la rue est réveillée à cause de vous. Vous avez mon carnet. Vous savez laquelle. » Un objet lourd, dans un chiffon, passe par la fente.','La porte s’ouvre de la largeur d’une main, retenue par une chaîne. Vous reprenez la valve. « Allez-vous-en ! » dit une voix qui tremble. Mlle Croft a pâli, mais elle ne dit rien. « Non… Attendez. Il reste une lampe à réparer cette nuit. Là-bas, on nous a vus tous les deux, et personne ne nous ouvrira. Vous avez le registre : vous savez laquelle. » Un objet lourd passe par la fente, enveloppé dans un chiffon.')],
 hints=['Dans quel ordre tourner la valve ?','Lisez le dos du dessin de 1884. L’ordre, vous le connaissez. Mais la chaise est de l’autre côté de la porte.','Ce qui est à droite pour lui est à gauche pour vous. Partez du point en haut à gauche, puis en bas à droite, tout en haut, en haut à droite, et en bas à gauche.'],
 draw='Cinq points de laiton en couronne autour du creux, à la même place que les vis de la lampe.')

st('E4',16,'La dernière valve',[OB],
 new=('La dernière valve','',['Vous dépliez le chiffon. C’est une valve en laiton, avec neuf encoches, trois anneaux et un trou carré. Les traits de lime brillent encore : il l’a faite ce soir, pour une seule lampe.']),
 flow=['Donnée par la fente de la porte. Elle va dans le sac.','Sur F1 : ouvre F2.'],
 hints=['Pour quelle lampe a-t-il fait cette valve ?','La dernière page du registre donne quatre lampes. Une seule est en danger cette nuit.','C’est celle de l’institutrice, au 63. Donnez ce numéro au cocher, puis utilisez la dernière valve sur sa lampe.'],
 draw='Montrer les trois anneaux, comme en E2.')

# ---------------------------------------------------------------- F
st('F1',63,'La maison de l’institutrice',['on y essaie un outil'],
 new=('La maison de l’institutrice','',[N('L’institutrice vous ouvre tout de suite, un livre à la main. Sur la table, au milieu des cahiers, la flamme de sa lampe Croft est bien trop haute, et elle monte toujours. Mlle Croft éloigne les cahiers, et pose un seau de sable au pied de la table.'),'« On a voulu me la voler, la nuit dernière, mais je lis jusqu’au matin ! dit l’institutrice. Et ce soir, la clé tourne dans le vide. Je ne peux plus l’éteindre… »']),
 flow=['S’ouvre avec le numéro 63, depuis D4, quand on a la dernière valve.','Bouton : « Essayer un objet ».','Dernière valve (E4) : ouvre F2. Première valve : R14. Manivelle : R13.'],
 rows=[('Une maison du registre, sans la dernière valve','','« Et que ferons-nous là-bas, les mains vides ? dit Mlle Croft. Il nous faut d’abord une valve neuve. »'),('Le 63, avant d’avoir vu le registre','Une maison étroite, endormie. Ici, on n’a jamais rien volé à personne, et vous n’avez aucune raison de frapper. Pas encore.','Une fenêtre est encore allumée : quelqu’un lit. Vous n’avez aucune raison de frapper. (Gratuit, sans carte rouge.)')],
 hints=['Pourquoi cette lampe ne s’éteint-elle plus ?','La clé commande une seule pièce, et cette pièce va céder. Un seul homme sait en faire une neuve.','Il est derrière la porte de fer de l’atelier. Il vous faut la dernière valve.'],
 stages=[('Quand on a la dernière valve',['Pour quelle lampe a-t-il limé cette valve ?','Elle ne va que dans une seule lampe.','Utilisez la dernière valve sur la lampe de l’institutrice.'])],
 draw='Ajouter un seau de sable au pied de la table.')

st('F2',79,'Juste à temps',[LI],
 new=('Juste à temps','',['Mlle Croft vide le seau de sable sur la lampe, et la flamme meurt enfin. Elle tire le tournevis de sa poche, et tourne les cinq vis sans hésiter : elle connaît l’ordre, maintenant. La vieille valve sort en trois morceaux. Vous posez la neuve, et la flamme renaît, ronde et calme. « Je n’ai jamais cru ce journal ! » dit l’institutrice à Mlle Croft.','Vous courez jusqu’à la porte de fer. « C’est fait ! » dit Mlle Croft. Derrière, une chaise grince. Il écoute, maintenant.']),
 flow=['S’ouvre avec la dernière valve, sur F1.','Bouton : « Lui parler ». Il ouvre F3. On peut d’abord relire ses cartes.'],
 rows=[('Message, une seule fois','Vous avez tout ce qu’il faut. Relisez vos cartes si vous voulez. Quand vous serez prêts à lui parler, prenez la carte 70.','Vous avez tout ce qu’il faut. Relisez vos cartes si vous voulez, puis allez lui parler.')],
 hints=['Qui attend de vos nouvelles ?','Il est derrière la porte de fer. Relisez vos cartes avant de lui parler : il vous demandera des preuves.','Allez lui parler.'],
 draw='Enlever le tournevis : il a quitté le sac. Garder la petite flamme ronde, et la vieille valve grise en trois morceaux.')

st('F3',70,'Le papier qui l’a condamné',['rapport'],
 new=('Le papier qui l’a condamné','',['« Dix ans ! dit la voix. Dix ans que tout le monde croit ce papier. » Une feuille jaunie glisse par la fente. « Il contient trois mensonges. Prouvez-les, un par un, et j’ouvrirai cette porte. »']),
 flow=['Première partie : le bon de commande montré par la société Sterne. Pour chaque ligne, on pose la carte qui prouve le mensonge.','Seconde partie : le rapport, comme en B8. On dit qui est derrière la porte, et pourquoi il se cache.','Bouton : « Lui répondre ».'],
 rows=[('Le bon de commande','','Sterne & Cie. Londres, le 5 janvier 1885. / 1. Moi, Elias Croft, je fabrique moi-même toutes les valves de mes lampes, jusqu’à la dernière. / 2. La société Sterne n’en a jamais examiné une seule. / 3. J’ai choisi le métal moi-même, et j’ai pris le moins cher. / Signé : Elias Croft'),
  ('Bonnes preuves','La première valve et le plateau','Ligne 1 : le plateau de valves, ou le dos du registre. Ligne 2 : la première valve, « Vu et approuvé ». Ligne 3 : le dessin de 1884, ou la première valve, en laiton.'),
  ('Erreur, une preuve','','« Cela ne prouve rien contre cette ligne », dit la voix.'),
  ('Les trois lignes tombent','','Un long silence. « Alors ce papier ne vaut plus rien, dit la voix. Mais vous… savez-vous à qui vous parlez ? »'),
  ('Le rapport','','L’homme derrière la porte est [Elias Croft / Ned Webb]. Il est [droitier / gaucher], comme le montre [la veste de la pièce cachée / l’établi de l’atelier / le marteau]. Il n’a pas pris la lampe numéro 1, car [elle était trop bien gardée / il la savait sûre / il ne l’a pas vue]. Il n’a pas frappé chez Mlle Croft, car [il la croyait absente / il n’osait pas se montrer / il voulait être payé].'),
  ('Une ou deux erreurs','','« Presque », dit la voix, très bas.'),('Plus d’erreurs','','Un long silence. Vous n’avez pas encore compris qui vous écoute.')],
 hints=['Ce papier contient trois mensonges. Qu’avez-vous vu, ce soir, qui dit le contraire ?','Comparez chaque ligne avec ce que vous avez tenu dans la main : des valves, un dessin, des poinçons. Retournez tout.','Ligne 1 : le plateau de valves. Ligne 2 : la première valve. Ligne 3 : le dessin de 1884.'],
 stages=[('Pour le rapport',['Deux hommes ont volé ces lampes. Lequel vous parle ?','L’un est droitier, l’autre gaucher. Vous avez vu la veste du premier, et l’établi du second.','C’est Elias Croft. Il est gaucher, comme le montre l’établi. Il savait la numéro 1 sûre, et il n’osait pas se montrer à sa fille.'])],
 note='Nouvelle énigme. Elle remplace les trois questions de la fin, et reprend la façon de faire de B8.',
 draw='La même porte qu’en D5, à peine ouverte, avec la chaîne. Ajouter une feuille jaunie qui dépasse de la fente.')

st('F4',71,'La fin',['fin'],
 flow=['S’affiche quand le rapport est juste.','Dernière image : le salon, et la lampe numéro 1 près de la fenêtre.'],
 end=['Vous glissez par la fente une valve de zinc et la première valve. Pendant un long moment, il ne se passe rien. Puis vous entendez le petit bruit d’une valve en laiton que l’on retourne, encore et encore. « La même couronne, sur les deux… dit la voix. Et ils avaient approuvé la mienne ! Elle est revenue de leur bureau le jour où je t’ai donné la lampe, Ada. J’étais si fier que je n’ai même pas regardé sous le pied. Quant à leur bon de commande, je ne l’ai jamais signé : ils ont copié ma signature sur mes factures. »',
  'La chaîne tombe. « Dix ans, papa ! dit Mlle Croft. Tu aurais pu frapper. » Il avait disparu pour qu’on la laisse tranquille. La nuit dernière, il n’a pas osé la réveiller, mais il a laissé dans sa lampe de quoi le retrouver. Et le tournevis, il l’a oublié exprès. Ce soir, quand il l’a vue descendre l’escalier, il a eu peur, et il s’est enfermé.',
  'Pendant dix ans, Elias Croft n’a pas compris pourquoi une de ses lampes avait brûlé. Au printemps, il en a ouvert une. Sous la dorure de Sterne, il a trouvé du zinc, gris et mince comme du papier, et il a su que toutes les autres allaient brûler aussi. Alors, nuit après nuit, ils sont allés à deux remettre une vraie valve dans chaque lampe. Ned Webb n’a jamais cessé de le croire : c’est lui qui a loué la boutique, apporté la soupe, et gardé la lettre que M. Croft n’osait pas poster.',
  'Le lendemain, le journal imprime deux valves en première page, côte à côte. M. Sterne quitte Londres si vite qu’il en oublie son chapeau.',
  'Ce soir-là, près de la fenêtre du salon, un père et sa fille allument la lampe numéro 1, et Ned Webb apporte trois bols. C’est une bien vieille lampe, et elle donne une lumière merveilleuse.'],
 draw='La lampe numéro 1 doit être allumée, et on doit voir son socle rouge : c’est la dernière phrase de l’histoire.')

# ---------------------------------------------------------------- red cards: id, try, old card or None, picture, old text, new text
R=[
('R1','Tournevis sur un papier (B1, B7, C2, A9)',22,'k22','Un trou dans le papier',None,'Un tournevis, sur du papier ? Maintenant, il y a un trou dedans. Ce n’est pas le bon outil.'),
('R2','Tournevis sur l’enseigne (B3)',None,'k28','Pas une vis','Pas une vis sur l’enseigne : il a mis des chevilles. Et le trou carré ne veut pas d’une lame.','L’enseigne tient par des chevilles de bois : il n’y a pas une seule vis. Et ce n’est pas une lame qui fera tourner la tige carrée.'),
('R3','Tournevis sur la dernière porte (D5)',None,'k56','Des rivets','','La porte tient par des rivets, et il n’y a pas une seule vis. De l’autre côté, vous entendez une chaise qui recule un peu.'),
('R5','Vitre rouge sur la lampe réparée (A5)',None,'k21','Une lampe rouge','À travers la vitre rouge, la lampe 38 est une lampe rouge. Les barres de laiton ne bougent pas pour une couleur.','À travers la vitre rouge, la lampe 38 est une lampe rouge. Les vis, elles, n’ont pas bougé.'),
('R6','Vitre rouge sur la lampe numéro 1 (A8)',None,'k34','Regarder, seulement','« Regarder, vous pouvez », dit Mlle Croft, les yeux sur vos mains. Vous regardez. C’est une lampe, en rouge.','« Vous pouvez regarder, mais pas toucher », dit Mlle Croft. À travers la vitre, sa lampe devient toute rouge, et rien d’autre ne change.'),
('R7','Vitre rouge ou bleue sur l’enseigne (B3)',None,'k28','Une autre couleur','Vous regardez l’enseigne à travers la vitre rouge. Bois rouge, poussière rouge, et toujours le même trou carré. / À travers la vitre bleue, l’enseigne n’a pas tourné d’un pouce.','À travers la vitre, le bois change de couleur, et la poussière aussi. Mais l’enseigne n’a pas tourné d’un pouce.'),
('R8','Vitre rouge ou bleue sur la bande, la lettre ou le plan (B1, B7, A9)',None,'k17','Rien ne disparaît','','À travers la vitre, le papier change de couleur, mais rien ne disparaît. Ce n’est pas le bon papier.'),
('R9','Vitre bleue sur la lampe numéro 1 (A8)',42,'k42','La lampe en bleu','Vous regardez la lampe de Mlle Croft à travers la vitre bleue. C’est une lampe bleue. Rien de plus.','À travers la vitre, la lampe numéro 1 devient toute bleue. Elle a l’air d’avoir froid, et c’est tout.'),
('R10','Manivelle sur la lampe numéro 1 (A8)',30,'k30','Trop fort','Une manivelle, sur une lampe ? Le verre fait un petit crac. Vous remettez tout en place, l’air de rien. / Une manivelle, sur une lampe. Mlle Croft vous la prend sans un mot, et vous la rend quand vous vous êtes excusés.','Vous essayez la manivelle sur la lampe, et le verre fait un petit crac. Mlle Croft vous la prend sans un mot, et vous la rend quand vous vous êtes excusés.'),
('R11','Manivelle sur un papier (B7, C2, A9)',None,'dk35','Un papier froissé','','La manivelle froisse un peu le papier. Mlle Croft le lisse du plat de la main, et vous regarde de travers.'),
('R12','Manivelle sur la dernière porte (D5)',None,'k56','Dans le vide','Vous essayez la manivelle dans le creux. Elle tourne, et rien n’accroche. Le creux a neuf encoches.','La manivelle tourne dans le creux, mais rien n’accroche. Elle est bien trop petite.'),
('R13','Manivelle sur la lampe de l’institutrice (F1)',None,'k63','Ce n’est pas une pendule','','« C’est une lampe, pas une pendule ! » dit l’institutrice. La flamme monte toujours.'),
('R14','Première valve sur la lampe de l’institutrice (F1)',74,'k11','Pas celle-ci',None,'La première valve refuse d’entrer. C’était un modèle, et elle est trop large d’un cheveu pour cette lampe-là.'),
('R15','Un numéro qui ne mène à rien (57, ou un autre)',57,'k57','La mauvaise maison',None,'Un monsieur très endormi vous ouvre, en très longue chemise de nuit. Il ne voit pas du tout de quoi vous parlez.'),
('R16','Le 33, depuis D4',33,'k33','Une lampe pour décorer',None,'La lampe est dans la vitrine, astiquée comme une pomme, et aussi froide que la vitre. Personne n’en a jamais approché une allumette. Elle peut attendre.'),
('R17','Le 41, depuis D4',41,'k41','La lampe du boulanger',None,'La lampe est à côté du four depuis onze ans, et elle brûle comme au premier jour. Le boulanger vous donne un petit pain chaud, et un drôle de regard : il fait encore nuit.'),
('R18','Le 58, depuis D4',58,'k58','Orchard Street',None,'Un dentiste est installé ici depuis 1886. Les voisins racontent encore l’incendie de la chapellerie, avec un peu plus de chapeaux chaque année.'),
('R19','Le 73, depuis D4',73,'k74','Un entrepôt vide',None,'Le voleur a bien travaillé dans cet entrepôt, une nuit. Il n’y reste qu’une brique tiède et beaucoup de courants d’air.'),
('R21','Une des huit maisons du plan, depuis D4',None,'k57','Déjà raconté','','Ici, on a déjà tout raconté à Mlle Croft. La lampe est à sa place, et tout le monde voudrait dormir.'),
('R22','Tout autre essai sans rapport',None,'k5','Rien ne bouge','','Vous essayez, pour voir. Il ne se passe rien.'),
]
RDRAW={'R1':'Montrer la bande frisée de B1, trouée, sur la table du salon.','R9':'La lampe doit être près de la fenêtre, comme en A8, pas sur la table.','R10':'La plaque doit dire 1, et le socle être rouge : c’est la lampe de A8.','R15':'Le numéro de la porte ne doit plus se lire : cette carte sert pour plusieurs maisons. Enlever la petite lampe et le tissu bleu.',
'R2':'Reprendre le dessin de B3.','R3':'Reprendre le dessin de D5.','R5':'Reprendre le dessin de A5.','R6':'Reprendre le dessin de A8.','R7':'Reprendre le dessin de B3.','R8':'Reprendre le dessin du papier essayé.','R11':'Reprendre le dessin du papier essayé.','R12':'Reprendre le dessin de D5.','R13':'Reprendre le dessin de F1.','R14':'Exactement la valve et la table de E2.','R21':'Reprendre le dessin de R15.','R22':'Reprendre le dessin de la carte essayée.'}
PARTS=[('A10','La couronne de cinq vis, avec ses traces, et le tournevis ébréché','à dessiner'),('B1','Les petites lampes de la bande','dessinées par le jeu'),('B5','Le tambour, la manivelle, les quatre boutons','à dessiner, sauf l’image du tambour'),('B7','La lettre à plier','dessinée par le jeu'),('B8','La veste, le marteau, la marmite, les bottes, le seau, la lanterne','à dessiner'),('C2','Les points de deux encres, et les deux vitres','dessinés par le jeu'),('C3','La rue de sept maisons','à dessiner'),('C5','Les fenêtres allumées','dessinées par le jeu sur la carte'),('D3','Huit valves, dont trois parfaites, et une balance','v0 à v7 à refaire, balance à dessiner'),('D4','Le plan : maisons, pont, tours, horloge','mhouse, mblock, mtower, mbridge, mchimney, mclock, mgas'),('E1','La même couronne de vis, sans traces','à dessiner'),('E3','Le creux de la porte et ses cinq points','disc, plock à refaire'),('F3','Le bon de commande de Sterne','dessiné par le jeu')]

# ---------------------------------------------------------------- the family name: change it here only. The texts above are written with "Croft", today's name; old texts keep it.
NOM='Clearwell'
def nom(x):
    if isinstance(x,str):return x.replace('Croft',NOM)
    if isinstance(x,(list,tuple)):return type(x)(nom(y) for y in x)
    return x
for s in S:
    for k in s:
        if k=='rows':s[k]=[(nom(a),o,nom(n)) for a,o,n in s[k]]
        elif k!='id':s[k]=nom(s[k])
R=[(i,nom(t),n,im,nom(a),o,nom(x)) for i,t,n,im,a,o,x in R];RDRAW={k:nom(v) for k,v in RDRAW.items()};CH=nom(CH);PARTS=nom(PARTS);AFF={k:nom(v) for k,v in AFF.items()}
