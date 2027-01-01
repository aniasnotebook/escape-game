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
 new=('Le salon de Mlle Croft','',['« Un voleur qui répare ! dit Mlle Croft, incrédule. Et je suis sa huitième victime. Hier soir, ma lampe était sur cette table. Cette nuit, elle a disparu. Ce matin, elle m’attendait devant la porte ! »',N('La lampe est de nouveau sur la table. À côté, le tournevis que le voleur a oublié. Une autre lampe est posée près de la fenêtre.'),M('Découvrez qui vole ces lampes, et pourquoi il les rapporte réparées.')]),
 flow=['Bouton 1 : « Prendre la liste ». Mlle Croft donne A4.','Bouton 2 : « Fouiller le salon ». On y trouve A5 et A6 sur la table, A7 et A8 près de la fenêtre, A9 au mur.','A6 et A7 vont dans le sac.','Mlle Croft parle de son père plus tard, devant la lampe numéro 1 (A8).','Ensuite : essayer un outil du sac sur une lampe.'],
 rows=[('Si on touche le fauteuil','','Un bon fauteuil. Ce soir, personne n’a envie de s’asseoir.'),
  ('Si on touche les tiroirs','','Des factures de lampes, rangées par année. Les dernières ont dix ans.'),
  ('Si on touche la fenêtre','','Londres, le soir. Beaucoup de fenêtres, et beaucoup de lampes.')],
 stages=[('Tant qu’il reste quelque chose à trouver',['Que vous montre Mlle Croft, et que voyez-vous d’autre dans son salon ?','Regardez la table, la fenêtre et le mur.','Il y a cinq choses à trouver : les deux lampes, le plan, la vitre rouge et le tournevis.']),
  ('Ensuite',['Que peut-on faire avec ce que vous avez dans votre sac ?','Le voleur a ouvert une lampe avant vous. Faites comme lui.','Utilisez le tournevis sur la lampe réparée.'])],
 draw='Enlever les dossiers rouges sur le fauteuil : on croit que c’est un indice. Poser le tournevis sur la table, à côté de la lampe 38.')

st('A3',13,'La coupure de journal',[PA],
 doc=('Incendie chez un chapelier','12 novembre 1885',['Hier soir, quarante chapeaux et un comptoir ont brûlé dans Orchard Street. Aucun blessé. Une lampe Croft a cédé.','« Chaque pièce a été choisie dans son atelier, pas chez nous », déclare la société Sterne & Cie, qui vend ces lampes.','Le lampiste, M. Elias Croft, et son apprenti, Ned Webb, 19 ans, sont introuvables.'],''),
 flow=['Donnée par Mlle Croft en A8, quand elle parle de son père. Si on n’a pas encore regardé la lampe numéro 1, elle la donne en A11.','Elle servira à la fin.'],
 hints=['Que s’est-il passé, il y a dix ans ?','Trois personnes savent ce qu’il y avait dans ces lampes : celui qui les faisait, son apprenti, et la société qui les vendait.','Retenez ce que dit la société Sterne : « Chaque pièce a été choisie dans son atelier. » Il vous reste à savoir si c’est vrai.'],
 draw='Rien à changer. Je pose le texte sur le papier vide.')

st('A4',14,'Ce qu’ils ont vu',[PA],
 doc=('Ce qu’ils ont vu de chez eux','La nuit du vol, novembre 1895',row([('15','une lumière, derrière le château d’eau'),('23','rien vu'),('38','ma maison : je dormais à poings fermés'),('49','une lumière, derrière le gazomètre'),('51','une lumière, derrière la grande cheminée'),('67','une lumière, derrière le pont'),('76','une lumière, derrière l’horloge'),('94','une lumière, derrière le château d’eau')]),'Le numéro est celui de la maison, et de sa lampe.'),
 flow=['Donnée par Mlle Croft, en A2.','Sert en C3, avec le plan.'],
 hints=['Six personnes ont vu une lumière, toujours derrière quelque chose. Où était-elle vraiment ?','Une lumière vue derrière une tour, c’est une ligne sur un plan. Mais le voleur n’a pas travaillé toutes les nuits au même endroit : toutes les lignes ne se croisent pas.','La feuille à trois encres, cachée dans la lampe réparée, dit quelles lampes il a réparées au même endroit. Tracez leurs deux lignes sur le plan de Mlle Croft.'],
 draw='Un simple papier, sans reliure ni coins dorés : c’est la liste de Mlle Croft, pas un registre.')

st('A5',21,'La lampe réparée',['on y essaie un outil'],
 new=('La lampe réparée','',['Une vieille lampe, qui porte le numéro de la maison, le 38 : un gros ventre de verre, et cinq barres de laiton tout autour, comme une cage. À l’intérieur, quelque chose est plus neuf que le reste.']),
 flow=['Trouvée sur la table du salon.','Bouton : « Essayer un objet ».','Tournevis : ouvre A10. Vitre rouge : carte rouge R5.'],
 hints=['Qu’est-ce que le voleur a bien pu changer là-dedans ?','Il faut la démonter. De quoi le faire traîne dans le salon.','Utilisez le tournevis sur la lampe réparée.'],
 draw='Enlever le papier sur la table. C’est le modèle de toutes les lampes Croft.')

st('A6',5,'Un tournevis',[OB],
 new=('Un tournevis','',['Un vieux tournevis au manche de buis. Le voleur l’a oublié en rapportant la lampe 38. Il a tourné bien des vis, et il n’a pas fini.']),
 flow=['Trouvé sur la table du salon, à côté de la lampe réparée. Il va dans le sac.','Il reste dans le sac jusqu’à E1.','Il sert sur A5, puis sur la lampe numéro 1, quand Mlle Croft le demande.'],
 hints=['Qu’est-ce qui tient avec des vis, dans ce salon ?','Le voleur a ouvert une lampe avant vous. Faites comme lui.','Utilisez le tournevis sur la lampe réparée.'],
 draw='Enlever les trois vis et les dossiers : on croit que ce sont des indices.')

st('A7',4,'La vitre rouge',[OB],
 new=('La vitre rouge','',['Une petite vitre rouge, dans un cadre de laiton. Elle était sur l’établi de M. Croft, et sa fille s’en sert de presse-papiers. Quand on regarde à travers, tout ce qui est rouge disparaît.']),
 flow=['Trouvée près de la fenêtre du salon. Elle va dans le sac.','Sert en C2, avec la vitre bleue.'],
 hints=['À quoi sert une vitre rouge, sur l’établi d’un lampiste ?','Elle fait disparaître une couleur. Il en existe une autre, qui en fait disparaître une deuxième.','Gardez-la pour la feuille à trois encres, cachée dans la lampe réparée. Il vous faudra aussi la vitre bleue.'],
 draw='Enlever le crayon.')

st('A8',34,'La lampe numéro 1',['on y essaie un outil'],
 new=('La lampe numéro 1','',['« Mon père, Elias Croft, a fait toutes ces lampes, dit Mlle Croft. Celle-ci est la toute première. Il l’a faite dans notre cuisine, l’a prêtée à la société Sterne comme modèle, puis me l’a offerte. Il a disparu il y a dix ans, après un incendie. Depuis, je ne l’allume plus, et personne n’a le droit de l’ouvrir ! »',N('Le voleur est passé juste à côté, et il n’y a pas touché. Mlle Croft en est presque vexée.')]),
 flow=['Trouvée près de la fenêtre du salon.','Bouton : « Prendre la coupure de journal ». Mlle Croft donne A3.','Tournevis : réponse gratuite de Mlle Croft, sans carte rouge. Ce n’est donc plus une erreur.','Vitres : R6 et R9. Manivelle : R10.','Plus tard, en D3, c’est elle qui vous demande de l’ouvrir.'],
 rows=[('Tournevis sur cette lampe','Mlle Croft pose la main sur sa lampe. « Pas celle-ci. Pas sans une très bonne raison. »','Mlle Croft pose la main sur sa lampe. « Rangez ce tournevis ! Le jour où il faudra l’ouvrir, c’est moi qui vous le demanderai. »')],
 hints=['Pourquoi le voleur n’a-t-il pas pris celle-ci ?','Il répare les lampes qui en ont besoin. Celle-ci n’est peut-être pas comme les autres.','Vous ne pouvez rien en faire pour l’instant. Mlle Croft vous dira quand l’ouvrir.'],
 draw='Enlever le papier, à droite. Garder le socle rouge et la plaque 1.')

st('A9',48,'Le plan de Mlle Croft',[PA],
 new=('Le plan de Mlle Croft','',['Elle y a mis les huit maisons, chacune avec le numéro de sa lampe, et tout ce qui se voit de loin. Personne d’autre ne l’a jamais regardé de près.']),
 flow=['Trouvé au mur du salon.','Sert en C3, puis en D4.','Trop tôt, le bouton « Tendre les fils » répond sans rien coûter.'],
 rows=[('Avant d’avoir lu la feuille C2','','Six lumières, et trop de lignes. Vous ne savez pas encore lesquelles croire.')],
 hints=['Une lumière vue derrière une tour : où était-elle ?','Tracez la ligne de la maison à la tour, et continuez tout droit. Mais ne gardez que les lampes réparées au même endroit.','La feuille à trois encres, cachée dans la lampe réparée, dit quelles lampes choisir.'],
 draw='Rien à changer. Le plan de Londres vient du jeu, car l’énigme s’en sert.')

st('A10',26,'Les cinq barres',[EN],
 new=('Les cinq barres','',['Chaque barre a une vis. La plupart tournent à gauche, comme toutes les vis du monde. La plupart. Un mot est gravé au dos.']),
 back='La manie de M. Croft : quand le bord d’une vis a une encoche, tout se fait à l’envers.',
 flow=['S’ouvre avec le tournevis, sur A5.','On travaille la lampe sur l’établi : on touche une barre, puis on tourne sa vis.','Ensuite : bouton « Regarder dans la lampe ». Il ouvre A11.'],
 rows=[('Bouton','Démonter la lampe','Démonter la lampe'),('Consigne','Touchez une barre, puis tournez sa vis.','Touchez une barre, puis tournez sa vis.'),
  ('Barre encore prise','Une autre barre retient encore celle-ci.','Une autre barre retient encore celle-ci.'),('Mauvais sens','La vis se serre encore plus : mauvais sens.','La vis se serre encore plus : mauvais sens.'),
  ('Réussi','Le verre se soulève. Dedans, il y a bien plus qu’une mèche.','Le verre se soulève. Dedans, il y a bien plus qu’une mèche.')],
 hints=['Quelle barre passe par-dessus toutes les autres ?','Commencez toujours par celle que rien ne recouvre, et regardez bien le bord de chaque vis. Le dos de la carte vous aidera.','Retirez chaque fois la barre du dessus. Toutes les vis tournent à gauche, sauf celle qui a une encoche, la troisième : elle tourne à droite.'],
 draw='Les barres et les vis restent au même endroit : l’énigme s’en sert.')

st('A11',44,'Dans la lampe',[LI],
 new=('Dans la lampe','',['Du vieux laiton, de la vieille suie, et quatre choses qui n’ont rien de vieux : une vitre bleue, une petite pièce brillante, une feuille pliée menu, et une longue bande de papier, frisée comme un copeau.','Le voleur ne cherchait rien dans cette lampe. Il y a mis quelque chose.']),
 flow=['Bouton : « Fouiller la lampe ». On y trouve A12, B1, C1 et C2.','C1 va dans le sac.','Ensuite : deux pistes à la fois, la bande (chapitre B) et la feuille (chapitre C).'],
 rows=[('Si on touche les barres','','Les cinq barres, bien alignées. Mlle Croft range tout.'),('Si on touche le socle','','Le socle porte le numéro 38. Dessous, le nom des Croft.')],
 hints=['Qu’est-ce qui n’a rien à faire dans une vieille lampe ?','Prenez tout ce qui est neuf. La bande mène à un endroit, la feuille à un autre : vous pouvez vous partager le travail.','Il y a quatre choses à prendre : la vitre bleue, la valve, la feuille et la bande.'],
 draw='Rien à changer : les quatre choses neuves, bien séparées sur le tissu vert.')

st('A12',12,'Une valve neuve',[LI],
 new=('Une valve neuve','',['Cette pièce laisse monter l’huile, et la coupe. Elle est en laiton massif, limée à la main, sans nom de fabricant, et on l’a posée cette nuit.','« Ma lampe marchait très bien ! dit Mlle Croft. Pourquoi changer cette pièce ? » L’ancienne a disparu.']),
 flow=['Trouvée dans la lampe. Elle reste au tableau : elle appartient à la lampe 38, on ne l’essaie nulle part.','Elle apprend à reconnaître une bonne valve, pour D3.'],
 hints=['Pourquoi changer une pièce dans une lampe qui marche ?','Retenez sa forme, et en quoi elle est faite. Vous verrez d’autres valves plus tard.','Il n’y a rien d’autre à faire ici. Elle est neuve, en laiton, et faite à la main.'],
 draw='Montrer les trois anneaux et les larges épaules de la valve, comme en E2. Enlever l’outil coupé, à gauche.')

# ---------------------------------------------------------------- B
st('B1',17,'La bande frisée',[EN],
 new=('La bande frisée','',['Une lettre sous l’autre, et pas un seul mot. La bande refuse de rester à plat : elle se remet à friser, comme si elle se souvenait de quelque chose. Pas une brûlure, pas une trace de doigts.']),
 flow=['Trouvée dans la lampe, en A11.','Réussie, la carte garde la phrase lue : « Marl Lane, trente et un. Lampes. Tournez la lanterne. »','Ensuite : bouton « Donner l’adresse au cocher ». On tape le numéro : 31 ouvre B2. Un autre numéro : carte rouge R15.'],
 rows=[('Bouton','Enrouler la bande','Enrouler la bande'),('Consigne','Choisissez une pièce de la lampe, et enroulez la bande autour. Glissez le doigt dessus pour la faire tourner.','Choisissez une pièce de la lampe, et enroulez la bande autour. Glissez le doigt dessus pour la faire tourner.'),
  ('Les quatre pièces','Brûleur, tube de mèche, poignée, tige','Brûleur, tube de mèche, poignée, tige'),
  ('Réussi','Une adresse. Il la garde là où personne n’irait la chercher : dans une lampe, et en morceaux.','Une adresse. Il l’a cachée là où personne n’irait la chercher : dans une lampe, et en morceaux.'),
  ('Question du cocher','','« Quel numéro ? » demande le cocher.')],
 hints=['Qu’est-ce qui fait friser une bande de papier ?','On a écrit dessus pendant qu’elle était enroulée. Cherchez autour de quoi.','Enroulez-la sur la tige, la dernière des quatre pièces, et tournez : « Marl Lane, trente et un. Lampes. Tournez la lanterne. » Donnez le 31 au cocher.'],
 draw='Remplacer le tissu jaune par le tissu vert de A11 : c’est la même table.')

st('B2',31,'Le marchand de lanternes',[LI],
 new=('Le marchand de lanternes','31, Marl Lane',['Des étagères, de la poussière, et des lampes jusqu’au plafond. Depuis le printemps, la boutique est louée à un certain N. Webb, que personne n’a jamais vu de jour. Pas de porte au fond. Pourtant, la boutique est bien plus courte dedans que dehors.']),
 flow=['S’ouvre avec le numéro 31.','Bouton : « Fouiller la boutique ». On y trouve B3 au fond et B4 au mur.'],
 rows=[('Si on touche la caisse','','La caisse est vide. On ne vend pas grand-chose, ici.'),('Si on touche les étagères','','Des lampes de toutes les tailles. Pas une seule lampe Croft.')],
 hints=['Pourquoi la boutique est-elle plus courte dedans que dehors ?','La bande de papier dit quoi faire de la lanterne. Il manque quelque chose pour y arriver, accroché quelque part.','Regardez l’enseigne, au fond, et prenez la manivelle accrochée au mur de briques. Utilisez-la sur l’enseigne.'],
 draw='Enlever le papier sur le comptoir. Garder la manivelle au mur.')

st('B3',28,'L’enseigne tournante',['on y essaie un outil'],
 new=('L’enseigne tournante','',['Une grande lanterne de bois, faite pour tourner et attirer les clients. Mais elle est contre le mur du fond, là où personne ne peut la voir de la rue. Il y a un trou carré dans son pied.']),
 flow=['Trouvée au fond de la boutique.','Bouton : « Essayer un objet ».','Manivelle : ouvre B5. Tournevis : R2. Vitres : R7.'],
 hints=['À quoi sert une enseigne qu’aucun client ne peut voir ?','Il y a un trou carré dans son pied. Cherchez ce qui va dedans, sur les murs de la boutique.','Utilisez la manivelle sur l’enseigne.'],
 draw='Rien à changer : le trou carré est bien visible.')

st('B4',9,'Une manivelle',[OB],
 new=('Une manivelle','',['Vous la décrochez du mur. Elle est en fer, et bien graissée : elle sert tous les jours.']),
 flow=['Trouvée au mur de la boutique. Elle va dans le sac.','Elle y reste jusqu’à la fin : on peut se tromper avec.'],
 hints=['Que peut-on faire tourner, dans cette boutique ?','Cherchez un trou carré, au pied de quelque chose que personne ne voit de la rue.','Utilisez la manivelle sur l’enseigne.'],
 stages=[('Une fois le mur ouvert',['La manivelle a fait son travail.','Elle n’a plus rien à ouvrir.','Gardez-la ou non, elle ne sert plus.'])],
 draw='Rien à changer : le bout carré va dans le trou de l’enseigne.')

st('B5',37,'Derrière l’enseigne',[EN],
 new=('Derrière l’enseigne','',['Cinq roues, six axes, et quelqu’un qui n’aime pas les visites : il retire les roues en partant.']),
 flow=['S’ouvre avec la manivelle, sur B3.','On pose les roues sur l’établi, puis on tourne la manivelle.','Ensuite : bouton « Passer derrière le mur ». Il ouvre B6.'],
 rows=[('Bouton','Poser les roues','Poser les roues'),('Consigne','Touchez une roue, puis un axe.','Touchez une roue, puis un axe.'),('Essai','Tourner la manivelle','Tourner la manivelle'),
  ('Roues trop serrées','Deux roues se bloquent.','Deux roues se bloquent.'),('Rien ne se touche','La manivelle tourne dans le vide.','La manivelle tourne dans le vide.'),('Mauvais sens','L’enseigne tourne à l’envers, et se referme.','L’enseigne tourne à l’envers, et se referme.'),
  ('Réussi','L’enseigne tourne, et tout le mur avec elle. Derrière : une lampe au verre encore tiède, et personne.','L’enseigne tourne, et tout le mur avec elle. Derrière : une lampe au verre encore tiède, et personne.')],
 hints=['Dans quel sens doit tourner l’enseigne ?','Deux roues qui se touchent tournent en sens contraire. Il en faut un nombre impair, et aucune ne doit en recouvrir une autre.','Il faut trois roues, de la manivelle à l’enseigne : la moyenne, puis la deuxième plus grande, puis la plus grande, sur les trois axes qui montent à la file.'],
 draw='Les axes et les roues restent au même endroit : l’énigme s’en sert.')

st('B6',45,'La pièce derrière le mur',[LI],
 new=('La pièce derrière le mur','',['Un lit de camp, un établi, une lampe encore tiède. Il est parti avant que l’enseigne ait fini de tourner.','Pour un voleur, il laisse beaucoup de choses : un marteau marqué « N. W. », et une lettre sans timbre.']),
 flow=['Bouton : « Fouiller la pièce ». On y trouve B7 et B8.','B7 et B8 se jouent en même temps.'],
 rows=[('Si on touche le lit','','La couverture est bien pliée. Il a dormi ici, et pas qu’une nuit.'),('Si on touche le marteau','','Deux lettres gravées dans le manche : « N. W. »'),('Si on touche l’échelle','','Elle monte à une lucarne. Par là, on sort sans passer par la boutique.')],
 hints=['Il est parti très vite. Qu’a-t-il laissé ?','Une lettre qu’il n’a jamais postée, et quelque chose d’étrange sur son établi. Vous pouvez vous partager le travail.','Prenez la lettre, sur la table, et regardez l’établi, au fond.'],
 draw='Enlever la vitre rouge sur le lit : c’est celle de Mlle Croft. Montrer le marteau en entier, avec « N. W. ».')

st('B7',19,'La lettre jamais postée',[EN],
 new=('La lettre jamais postée','',['Elle est pour Mlle Croft, et sans signature. Une lettre bien ennuyeuse. Mais on l’a pliée et dépliée si souvent que le papier en est tout doux.']),
 flow=['Trouvée en B6.','Un seul mot de la lettre change, dans la partie que les plis cachent. Le message reste le même.','Elle aide à choisir la bonne fenêtre, en C5.'],
 rows=[('Bouton','Plier la lettre','Plier la lettre'),('Consigne','Trois vieux plis dans le papier. Touchez-en deux.','Trois vieux plis dans le papier. Touchez-en deux.'),('Valider','C’est bien le message','C’est bien le message'),
  ('La lettre, à plat','Je n’ai jamais écrit : tu n’as jamais quitté Londres. Il pleut sur tout Londres. Je répare mes lainages et quelques lampes : elles ne se vendent pas, et elles ne sont pas si laides. Mes affaires sont sûres. Cherche moins loin : je soigne ma fièvre près de la fenêtre : elle ne ferme pas, et le froid ne change jamais.','Je n’ai jamais écrit : tu n’as jamais quitté Londres. Il pleut sur tout Londres. Je répare mes lainages et quelques lampes : elles ne se vendent pas, et elles ne sont pas si vieilles. Mes affaires sont sûres. Cherche moins loin : je soigne ma fièvre près de la fenêtre : elle ne ferme pas, et le froid ne change jamais.'),
  ('La lettre, pliée','Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais.','Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais.'),
  ('Réussi','Mlle Croft la relit deux fois, pliée. « Mon père écrivait ainsi. Mais c’est lui qui a appris à écrire à Ned, lettre après lettre : je n’ai jamais su les distinguer. » Deux hommes ont quitté Londres, cet hiver-là. L’un des deux n’est donc jamais parti.','Mlle Croft la relit deux fois, pliée. « Mon père écrivait ainsi. Mais c’est lui qui a appris à écrire à Ned, son apprenti : je n’ai jamais su distinguer leurs deux écritures. » On les croyait partis de Londres tous les deux. L’un des deux n’est donc jamais parti.')],
 hints=['Pourquoi plier et déplier cent fois une lettre qui ne dit rien ?','Ne la lisez pas à plat. Deux des trois plis font disparaître tout ce qui est entre eux.','Pliez selon la première et la dernière ligne : « Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais. »'],
 draw='Enlever la vis, à gauche. Sur l’enveloppe, écrire « Miss A. Croft ».')

st('B8',64,'L’établi',[EN],
 new=('L’établi','',['Des tiges tordues, comme la cage d’une lampe après la tempête, et une petite lampe sur un rail. Un homme qui range ses vis par taille ne laisse pas de désordre par hasard.']),
 flow=['Trouvé en B6.','Le nombre 72 reste écrit sur la carte. Il sert en C5, pour choisir la porte.'],
 rows=[('Bouton','Déplacer la lampe','Déplacer la lampe'),('Consigne','La lampe est allumée. Déplacez-la sur l’établi jusqu’à ce que l’ombre au mur ait un sens.','La lampe est allumée. Déplacez-la sur l’établi jusqu’à ce que l’ombre, au mur, ait un sens.'),('Presque','Les traits se rejoignent presque. Encore un peu.','Les traits se rejoignent presque. Encore un peu.'),
  ('Réussi','Chaque tige a trouvé sa place sur le mur. Un nombre : il a noté une porte, pour quelqu’un qui penserait à déplacer la lampe.','Sur le mur, chaque tige a trouvé sa place. Un nombre : il a noté une porte, pour quelqu’un qui penserait à déplacer la lampe.'),
  ('Texte de la carte, ensuite','Des tiges tordues, et une lampe. Depuis un seul endroit, elles ont un sens.','Des tiges tordues, et une lampe. D’un seul endroit, elles ont un sens.')],
 hints=['Pourquoi tordre des tiges, et laisser une lampe devant ?','Déplacez doucement la lampe, et regardez le mur, pas les tiges.','Quand la lampe est vers la droite, l’ombre dessine 72. C’est le numéro d’une porte de cave : gardez-le pour le passage qui s’ouvre dans la rue, sous le toit du 47.'],
 draw='Enlever la roue rouge sur les tuyaux. Les tiges et la lampe restent au même endroit.')

# ---------------------------------------------------------------- C
st('C1',8,'La vitre bleue',[OB],
 new=('La vitre bleue','',['Une petite vitre bleue, dans un cadre de laiton. Elle a un crochet, comme si une autre pouvait s’y accrocher. Quand on regarde à travers, tout ce qui est bleu disparaît.']),
 flow=['Trouvée dans la lampe, en A11. Elle va dans le sac.','Sert en C2, avec la vitre rouge (A7).'],
 hints=['Pourquoi cacher une vitre dans une lampe ?','Elle fait disparaître une couleur, et son crochet attend une autre vitre.','Utilisez-la sur la feuille à trois encres, en même temps que la vitre rouge de Mlle Croft.'],
 draw='La poser sur le tissu vert de A11 : c’est là qu’on la trouve. Garder le crochet.')

st('C2',35,'La feuille à trois encres',[EN],
 doc=('Sur mon toit','',['Ces deux-là, je les ai réparées sur mon toit. Les autres, où j’ai pu.','(Ici, les chiffres noirs, sous des traits rouges et bleus.)','Du rouge et du bleu par-dessus, en cas de visite.'],'hand'),
 flow=['Trouvée dans la lampe, en A11.','On y pose les vitres de son sac. Il faut les deux en même temps.','Tournevis : R1. Manivelle : R11.'],
 rows=[('Bouton','Regarder par les verres','Essayer un objet'),('Consigne','Placez vos vitres devant la feuille.','Placez vos vitres devant la feuille.'),('Sans vitre','Vous n’avez pas encore de vitre colorée.','Trois encres l’une sur l’autre : on ne lit rien à l’œil nu.'),('Avec une seule vitre','Quelque chose gêne encore.','Quelque chose gêne encore.'),('Valider','Ce sont ces deux lampes','Ce sont ces deux lampes'),
  ('Réussi','15 et 51. Deux lampes, et un seul toit.','15 et 51. Deux lampes, et un seul toit.')],
 hints=['Que voulait cacher celui qui a écrit cette feuille ?','Les vrais numéros sont en noir. Il faut faire disparaître le rouge et le bleu en même temps.','Avec la vitre rouge du salon et la vitre bleue de la lampe, vous lisez 15 et 51. Cherchez ces deux lampes sur la liste « Ce qu’ils ont vu ».'],
 draw='Ajouter des traces de plis : cette feuille était pliée dans la lampe. Enlever les punaises.')

st('C3',48,'Le plan, et les deux fils',[EN],
 new=('Le plan de Mlle Croft','',['Elle y a mis les huit maisons, chacune avec le numéro de sa lampe, et tout ce qui se voit de loin. Personne d’autre ne l’a jamais regardé de près.']),
 flow=['C’est la carte A9. Le bouton « Tendre les fils » marche dès que C2 est réussie.','Avec A4 : la lampe 15 par le château d’eau, la lampe 51 par la grande cheminée.','Ensuite : bouton « Donner l’adresse au cocher ». 47 ouvre C4. 57 ou un autre numéro : R15. 73 : R19. Une des huit maisons : R21.'],
 rows=[('Bouton','Tendre les fils','Tendre les fils'),('Consigne','Vous avez deux fils. Touchez une maison, puis un repère : le fil part de l’une, passe par l’autre, et continue.','Vous avez deux fils. Touchez une maison, puis un repère : le fil part de l’une, passe par l’autre, et continue.'),
  ('Réussi','Les deux fils se croisent sur une seule maison. Voilà son toit.','Les deux fils se croisent sur une seule maison. Voilà son toit.')],
 hints=['Deux lampes, et un seul toit. Où est-il ?','Cherchez les lampes 15 et 51 sur la liste « Ce qu’ils ont vu ». Tendez un fil de chaque maison à ce qu’on voyait devant la lumière, et laissez-le continuer.','La lampe 15 par le château d’eau, la lampe 51 par la grande cheminée. Les fils se croisent au 47. Donnez le 47 au cocher.'],
 draw='Rien à changer.')

st('C4',47,'Le toit du 47',[LI],
 new=('Le toit du 47','',['Personne. Une échelle, un toit plat, une chaise de fer, et une lampe à volet. Il travaille ici les nuits claires, mais il n’y habite pas. D’ici, on voit sa fenêtre.','Sur le volet, à la craie : « Redites-le-moi tel quel : je saurai que c’est un ami. »']),
 flow=['S’ouvre avec le numéro 47.','Bouton : « Observer les fenêtres ». Il ouvre C5.'],
 rows=[('Trop tôt, sans la lettre B7','Tant de fenêtres, et toutes clignotent. Vous pourriez rester là jusqu’au matin. Quelque chose, quelque part, doit dire quoi chercher.','Supprimé. On peut observer tout de suite : ce n’est jamais une erreur.')],
 hints=['Que peut-on surveiller, depuis cette chaise ?','Regardez les fenêtres d’en face. L’une d’elles vous parle.','Observez les fenêtres. Si vous ne savez pas laquelle est la sienne, il vous manque une lettre : suivez l’autre piste, celle de la bande de papier.'],
 draw='Un vrai toit plat, sans planches. Ajouter des traces de craie sur le volet.')

st('C5',52,'Les fenêtres',[EN],
 new=('Les fenêtres','',['Des lumières s’allument et s’éteignent, quand les gens passent avec une lampe. Prenez votre temps, et des notes. L’un d’eux ne fait pas que passer.']),
 flow=['S’ouvre depuis C4.','Réussi : le passage s’ouvre dans la rue.','Ensuite : bouton « Choisir une porte ». On tape un numéro : 72 ouvre D1. Un autre numéro : R20.'],
 rows=[('Consigne','Touchez une fenêtre pour la suivre. Avec la lampe du toit, vous pouvez répondre.','Touchez une fenêtre pour la suivre. Avec la lampe du toit, vous pouvez répondre.'),
  ('Boutons','Éclairer, Pause, Envoyer','Éclairer, Attendre, Envoyer'),
  ('Réponse d’une autre fenêtre','Une lampe vous répond une fois, par politesse, puis reprend sa route. Ce n’est pas lui.','Une lampe vous répond une fois, par politesse, puis reprend sa route. Ce n’est pas lui.'),
  ('Aucune réponse','Pas de réponse. Aucune fenêtre ne dit cela.','Pas de réponse. Aucune fenêtre ne dit cela.'),
  ('Réussi','La fenêtre s’éteint. Puis, en bas dans la rue, un ressort se détend, et une petite porte s’ouvre. Derrière, des marches, et un long couloir de portes de cave, chacune avec son numéro. L’une d’elles est la sienne. Ne l’aurait-il pas noté quelque part, à sa façon ?','La fenêtre s’éteint. Puis, en bas dans la rue, un ressort se détend, et une petite porte s’ouvre. Derrière, des marches, et un long couloir de portes de cave, chacune avec son numéro. L’une d’elles est la sienne. Il l’a sûrement noté quelque part, à sa façon.'),
  ('Question au sous-sol','','Des portes, des deux côtés. Laquelle ouvrez-vous ?')],
 stages=[('Tant que la fenêtre n’a pas répondu',['Parmi toutes ces fenêtres, laquelle est la sienne ?','La lettre pliée dit que sa fenêtre ne change jamais. Suivez chacune assez longtemps : l’une d’elles dit tout deux fois, puis change. Répondez-lui ensuite comme il l’a écrit sur le volet.','C’est la troisième fenêtre éclairée de la rangée du haut, en partant de la droite : quatre éclats, une pause, six éclats. Faites exactement pareil, et envoyez.']),
  ('Une fois le passage ouvert',['Quelle porte est la sienne ?','Il a noté le numéro dans la pièce où il dort, derrière l’enseigne.','Sur l’établi, l’ombre des tiges dessine 72. Ouvrez la porte 72.'])],
 draw='Les fenêtres restent au même endroit : l’énigme s’en sert.')

# ---------------------------------------------------------------- D
st('D1',72,'L’atelier sous la rue',[LI],
 new=('L’atelier sous la rue','',['Des limes, des étaux, du verre, et un registre de commandes posé ouvert sur un tabouret. La porte du fond vient de se fermer.','Mlle Croft pose la main sur l’établi, là où un coude a usé le bois. Elle ne dit rien.']),
 flow=['S’ouvre avec le numéro 72. Il faut donc B8 et C5.','Bouton : « Fouiller l’atelier ». On y trouve D2 et D3 sur l’établi, D4 sur le tabouret, D5 au fond.','D3 et D4 se jouent en même temps.'],
 rows=[('Trop tôt','Pas encore. Une porte de cave, peut-être. Mais le passage est-il ouvert, et êtes-vous bien sûrs du numéro ?','Supprimé. La question ne se pose qu’une fois le passage ouvert.'),
  ('Si on touche l’étau','','L’étau est encore serré sur une toute petite pièce.'),('Si on touche la lampe','','Le verre est brûlant. Il travaillait encore il y a une minute.')],
 hints=['Pourquoi l’homme qui travaille ici se cache-t-il ?','Il n’ouvrira pas sans une bonne raison. Son dessin, son plateau et son registre racontent la même histoire. Vous pouvez vous partager le travail.','Il y a quatre choses à voir : le dessin et le plateau sur l’établi, le registre sur le tabouret, et la porte de fer.'],
 draw='Le registre doit être celui de D4 : couverture brune, coins dorés.')

st('D2',50,'Le dessin de 1884',[PA],
 doc=('La valve','',['En laiton, d’une seule pièce. Jamais en zinc : il tient un hiver dans une boutique chauffée, dix ans au plus dans une maison calme. Ensuite, la maison brûle.','(Ici, le dessin de la valve.)','E. Croft, 1884. Pour la porte, voir au dos.'],'hand'),
 back='La porte veut le cœur de la première lampe, et les mêmes tours, dans le même ordre, vus de la chaise qui est derrière.',
 flow=['Trouvé sur l’établi de D1.','Il sert de modèle en D3.','Le dos sert en E3.'],
 hints=['À quoi reconnaît-on une vraie valve de M. Croft ?','Comptez les encoches et les anneaux, regardez le trou et les épaules, puis comparez avec le plateau. Et lisez le dos.','Elle a neuf encoches, trois anneaux, un trou carré et des épaules larges. Au dos, il dit ce que veut la porte : le cœur de sa première lampe.'],
 draw='Dessiner la même valve qu’en E2, au trait.')

st('D3',61,'Le plateau de valves',[EN],
 new=('Le plateau de valves','',['Les anciennes valves : une par lampe réparée, huit en tout, chacune dans sa case. S’il y en a une seule de la main de M. Croft, l’incendie est sa faute.']),
 flow=['Trouvé sur l’établi de D1.','Il faut avoir vu le dessin D2.','Réussi : c’est Mlle Croft qui propose d’ouvrir la lampe numéro 1. Bouton : « Rentrer au salon ». Il ouvre E1.'],
 rows=[('Bouton','Trier les valves','Trier les valves'),('Sans le dessin','','Huit valves, et rien pour les comparer.'),
  ('Consigne','Touchez une valve pour la tenir à côté du dessin, touchez-la encore pour l’écarter. Ne gardez que les siennes.','Touchez une valve pour la tenir à côté du dessin, touchez-la encore pour l’écarter. Ne gardez que celles de M. Croft.'),
  ('Boutons','Mettre de côté, La remettre, J’ai fini de trier','Mettre de côté, La remettre, J’ai fini de trier'),
  ('Erreur','Regardez mieux. Au moins une de celles que vous gardez est différente aussi.','Regardez mieux. Au moins une de celles que vous gardez est différente aussi.'),
  ('Réussi','Aucune n’est de lui. Vous en pesez une dans la main : légère comme un bouton. Sous la dorure, on trouve du zinc, et un nom : Sterne & Cie. Et pas deux pareilles : on les a fait couler là où c’était le moins cher. C’est un début, pas une preuve. Il vous faut, à côté, une pièce plus vieille que l’incendie.','Aucune n’est de lui. Vous en pesez une dans la main : légère comme un bouton. Sous la dorure, il y a du zinc, et un nom : Sterne & Cie. Et pas deux pareilles : la société les a fait couler là où c’était le moins cher. C’est un début, pas une preuve. Il vous faut, à côté, une pièce plus vieille que l’incendie.'),
  ('Mlle Croft, ensuite','','« La numéro 1 a été faite avant toutes les autres, et personne ne l’a jamais ouverte… Rentrons. Cette fois, c’est moi qui vous le demande. »')],
 stages=[('Pendant le tri',['M. Croft a-t-il fait une seule de ces valves ?','Comparez chacune avec le dessin de 1884. Une seule différence suffit.','Aucune n’est de lui : elles ont toutes un défaut. Mettez-les toutes de côté.']),
  ('Après le tri',['Où trouver une valve plus vieille que l’incendie ?','Une lampe a été faite avant toutes les autres, et le voleur l’a laissée à sa place.','Rentrez au salon avec Mlle Croft, et ouvrez la lampe numéro 1.'])],
 draw='Les huit valves restent au même endroit, chacune avec son défaut : l’énigme s’en sert.')

st('D4',75,'Le registre de commandes',[PA],
 doc=('Dernière page','',row([('1884','Un boulanger, à côté du four. Le château d’eau cache le pont.'),('Janv. 1885','Un chapelier, Orchard Street. L’horloge cache le château d’eau.'),('Oct. 1885','Une institutrice, qui lit tard. L’horloge cache le gazomètre.'),('Oct. 1885','Une vitrine, pour décorer, jamais allumée. Le gazomètre cache le pont.')]),'Vu de la porte de chacun. L’une des quatre ne peut pas attendre. Cette nuit.'),
 back='Jusqu’au Nouvel An 1885, j’ai coulé chaque valve moi-même. Ensuite, c’est Sterne.',
 flow=['Trouvé sur le tabouret de D1.','On choisit la lampe en danger, puis on cherche sa maison sur le plan A9. On peut y retendre les fils.','Ensuite : bouton « Donner l’adresse au cocher ». 63 ouvre F1. 33, 41 et 58 : cartes rouges R16, R17, R18.'],
 hints=['Quatre lampes, et une seule en danger. Laquelle ?','Lisez aussi le dos de cette page, le dessin de la valve et la coupure de journal. Trois de ces lampes peuvent attendre.','La valve du boulanger est en laiton. La boutique du chapelier a déjà brûlé. La lampe de la vitrine n’est jamais allumée. Il reste l’institutrice. Sur le plan, la ligne du gazomètre à l’horloge continue jusqu’au 63. Donnez le 63 au cocher.'],
 note='« Registre » remplace « carnet » : dans l’app, « Carnet » est déjà un bouton.',
 draw='Rien à changer. C’est le modèle du registre.')

st('D5',56,'La dernière porte',['on y essaie un outil'],
 new=('La dernière porte','',['En fer, sans poignée, sans trou de serrure : juste un creux à neuf encoches. Un rai de lumière passe dessous. De l’autre côté, quelqu’un retient son souffle.']),
 flow=['Trouvée au fond de D1.','Bouton : « Essayer un objet ».','Première valve (E2) : ouvre E3. Manivelle : R12. Tournevis : R3.'],
 hints=['Avez-vous déjà vu quelque chose qui a neuf encoches ?','Il faut la valve de M. Croft lui-même, pas une copie. Le dos du dessin dit où la trouver.','La première valve est dans la lampe numéro 1. Triez d’abord les valves du plateau, et elle vous demandera de l’ouvrir.'],
 stages=[('Une fois la première valve trouvée',['Qu’avez-vous dans votre sac qui a neuf encoches ?','Cette porte attend une seule visite.','Utilisez la première valve sur la dernière porte.'])],
 draw='Rien à changer. C’est le modèle de la porte.')

# ---------------------------------------------------------------- E
st('E1',39,'La première lampe',[EN],
 new=('La première lampe','',['Un fiacre, et retour au salon, vite : au lever du jour, il sera parti, et pour de bon. « Allez-y », dit Mlle Croft, et elle regarde par la fenêtre.','Les barres n’ont pas résisté. Dessous, une bague de laiton tient tout, et il n’y a plus aucune vis : juste une rainure, et un ergot d’acier.']),
 flow=['S’ouvre depuis D3, quand Mlle Croft le demande. Le tournevis a servi : il quitte le sac.','La carte garde les sept tours. Ils serviront en E3.','Ensuite : bouton « Prendre la pièce ». Il donne E2.'],
 rows=[('Bouton','Tourner la bague','Tourner la bague'),
  ('Consigne','Un ergot d’acier est pris dans la rainure. Glissez le doigt sur la bague pour la tourner et voir tout autour. Puis envoyez l’ergot à gauche ou à droite, jusqu’à la sortie.','Un ergot d’acier est pris dans la rainure. Glissez le doigt sur la bague pour la tourner et voir tout autour. Puis envoyez l’ergot à gauche ou à droite, jusqu’à la sortie.'),
  ('Erreur','La rainure s’arrête net. Un ressort renvoie l’ergot tout en haut.','La rainure s’arrête net. Un ressort renvoie l’ergot tout en haut.'),
  ('Réussi','La bague glisse avec un petit soupir d’air. Au cœur de la lampe, quelque chose de lourd brille : prenez la carte 11. La voiture attend devant la porte.','La bague glisse avec un petit soupir d’air. Au cœur de la lampe, quelque chose de lourd brille. Le fiacre attend devant la porte.'),
  ('Texte de la carte, ensuite','La bague est ôtée. Vous avez noté le chemin de l’ergot, du haut jusqu’à la sortie.','La bague est ôtée. Vous avez noté le chemin de l’ergot, du haut jusqu’à la sortie.')],
 hints=['Par où l’ergot peut-il sortir ?','La rainure fait tout le tour de la bague. Partez du bas : une seule rainure en sort. Remontez-la.','Depuis le haut : gauche, droite, droite, gauche, droite, gauche, gauche.'],
 draw='La bague et ses rainures restent au même endroit. Garder le socle rouge.')

st('E2',11,'La première valve',[OB],
 new=('La première valve','',['Du laiton massif, neuf encoches, trois anneaux, un trou carré. Sous le pied, deux poinçons : « E. C. 1884 », et « Vu et approuvé, Sterne & Cie ». La société avait la bonne valve entre les mains, un an avant l’incendie.']),
 flow=['Trouvée dans la lampe numéro 1. Elle va dans le sac, et y reste jusqu’à la fin.','Sur D5 : ouvre E3. Sur F1 : R14.'],
 stages=[('Avant d’ouvrir la porte',['Que prouve cette valve ? Et que peut-elle ouvrir ?','Sous la rue, une porte n’a pas de serrure, seulement un creux.','Utilisez la première valve sur la dernière porte.']),
  ('Après',['Que prouve cette valve ?','Regardez les deux poinçons, sous le pied.','Gardez-la pour M. Croft : c’est une de vos deux preuves.'])],
 draw='Rien à changer. C’est le modèle de la valve.')

st('E3',67,'La serrure',[EN],
 new=('La serrure','',['La valve entre sans un bruit, jusqu’aux épaules, et tourne comme une clé. Cette porte a été faite pour une seule visite.']),
 flow=['S’ouvre avec la première valve, sur D5.','Il faut les sept tours de E1 et le dos de D2.','Ensuite : bouton « Prendre le chiffon ». Il donne E4.'],
 rows=[('Bouton','Tourner la pièce','Tourner la valve'),('Consigne','La pièce entre dans la serrure. Sept tours.','La valve entre dans la serrure. Sept tours.'),
  ('Trop tôt','Elle ouvrirait. Mais pour dire quoi ? Vous ne savez pas encore ce que viennent faire là les vieilles valves de son plateau (carte 61).','Supprimé. On n’a la première valve qu’après avoir trié le plateau.'),
  ('Erreur','Elle revient au départ d’un coup.','Elle revient au départ d’un coup.'),('Les tours de la lampe, à l’endroit','Exactement les tours de la lampe. Elle va jusqu’au bout, et revient d’un coup.','Exactement les tours de la lampe. Elle va jusqu’au bout, et revient d’un coup.'),
  ('La même erreur, encore','Exactement les tours de la lampe, et pourtant elle revient au départ. Où était-il assis, quand il a écrit cela ?','Exactement les tours de la lampe, et pourtant elle revient au départ. Où était-il assis, quand il a écrit cela ?'),
  ('Réussi','La porte s’ouvre de la largeur d’une main, et vous reprenez la valve. Il y a une chaîne. « Allez-vous-en », dit une voix. « Non. Attendez. Il reste une lampe à réparer, cette nuit, et la moitié de la rue est réveillée à cause de vous. Vous avez mon carnet. Vous savez laquelle. » Un objet lourd, dans un chiffon, passe par la fente.','La porte s’ouvre de la largeur d’une main, et vous reprenez la valve. Il y a une chaîne. « Allez-vous-en ! » dit une voix. « Non… Attendez. Il reste une lampe à réparer, cette nuit, et la moitié de la rue est réveillée à cause de vous. Vous avez mon registre. Vous savez laquelle. » Un objet lourd, dans un chiffon, passe par la fente.')],
 hints=['Dans quel sens tourner, et combien de fois ?','Lisez le dos du dessin de 1884. Ces tours, vous les avez déjà faits, sur la première lampe. Mais la chaise est de l’autre côté de la porte.','De l’autre côté, la gauche devient la droite. Tournez à droite, gauche, gauche, droite, gauche, droite, droite.'],
 draw='La valve reste au même endroit : l’énigme s’en sert.')

st('E4',16,'La dernière valve',[OB],
 new=('La dernière valve','',['Du laiton, neuf encoches, trois anneaux, un trou carré, et des traits de lime encore brillants. Il l’a faite ce soir, pour une seule lampe. Elle est plus lourde qu’elle n’en a l’air.']),
 flow=['Donnée par la fente de la porte. Elle va dans le sac.','Sur F1 : ouvre F2.'],
 hints=['Quelle lampe attend cette valve ?','Le registre de commandes donne quatre lampes, à la dernière page. Une seule est en danger cette nuit.','C’est celle de l’institutrice, au 63. Donnez ce numéro au cocher, puis utilisez la dernière valve sur sa lampe.'],
 draw='Montrer les trois anneaux, comme en E2.')

# ---------------------------------------------------------------- F
st('F1',63,'La maison de l’institutrice',['on y essaie un outil'],
 new=('La maison de l’institutrice','',[N('L’institutrice ouvre tout de suite : elle lisait. Sur la table ronde, au milieu des cahiers, une lampe Croft. La flamme est bien trop haute, et elle monte.'),'« Elle fait cela depuis lundi ! » dit-elle.']),
 flow=['S’ouvre avec le numéro 63, depuis D4.','Bouton : « Essayer un objet ».','Dernière valve (E4) : ouvre F2. Première valve : R14. Tournevis : R4. Manivelle : R13.'],
 rows=[('Le 63, avant d’avoir vu le registre','Une maison étroite, endormie. Ici, on n’a jamais rien volé à personne, et vous n’avez aucune raison de frapper. Pas encore.','Une maison étroite, endormie. Ici, on n’a jamais rien volé à personne. Vous laissez dormir la rue. (Gratuit, sans carte rouge.)')],
 hints=['Pourquoi cette flamme monte-t-elle ?','La pièce qui la retient va céder. Il en faut une neuve, et un seul homme sait la faire.','Il est derrière la dernière porte. Quand il vous a donné la dernière valve, utilisez-la sur cette lampe.'],
 draw='Rien à changer.')

st('F2',79,'Juste à temps',[LI],
 new=('Juste à temps','',['La vieille valve sort en trois morceaux, puis tombe en poussière. La neuve prend sa place, et la flamme se couche, ronde et calme. « Dites-lui que je n’ai jamais cru ce journal ! » dit l’institutrice.','Retour à la porte de fer, en courant. « C’est fait. » Derrière, une chaise grince. Il écoute, maintenant.']),
 flow=['S’ouvre avec la dernière valve, sur F1.','Bouton : « Lui parler ». Il ouvre F3. On peut d’abord relire ses cartes.'],
 rows=[('Message, une seule fois','Vous avez tout ce qu’il faut. Relisez vos cartes si vous voulez. Quand vous serez prêts à lui parler, prenez la carte 70.','Vous avez tout ce qu’il faut. Relisez vos cartes si vous voulez, puis allez lui parler.')],
 hints=['Qui attend de vos nouvelles ?','Il est derrière sa porte de fer. Relisez vos cartes avant de lui parler : il ne croit que ce qui pèse dans la main.','Allez lui parler.'],
 draw='Enlever le tournevis : il a quitté le sac. Garder la petite flamme ronde, et la vieille valve grise en trois morceaux.')

st('F3',70,'La largeur d’une main',['rapport'],
 new=('La largeur d’une main','',['« Dix ans ! dit la voix. Sterne a juré que chaque pièce sortait de mon atelier. Sa parole contre la mienne, et lui, il avait des papiers. Ne m’apportez pas de papiers. Montrez-moi quelque chose qui pèse dans la main. »']),
 flow=['Trois questions. On répond en touchant ses cartes, puis les phrases.','Bouton : « Les glisser dans la fente ».'],
 rows=[('Question 1, deux cartes','Pas de papiers. Deux choses à peser dans la main qui, côte à côte, prouvent ce qu’a fait la maison Sterne. Lesquelles glissez-vous dans la fente ?','Pas de papiers. Deux choses à peser dans la main qui, côte à côte, prouvent ce qu’a fait la société Sterne. Lesquelles glissez-vous dans la fente ?'),
  ('Bonne réponse','La première valve et le plateau','La première valve et le plateau de valves'),
  ('Question 2','Les huit lampes contenaient toutes du zinc. Pourquoi aucune n’avait-elle mis le feu en dix ans ?','Les huit lampes contenaient toutes du zinc. Pourquoi aucune n’a-t-elle mis le feu en dix ans ?'),
  ('Réponse a','Ned Webb les réparait en secret depuis 1885','Ned Webb les réparait en secret depuis 1885'),
  ('Réponse b, la bonne','Elles étaient dans des maisons calmes, où le zinc met ce temps-là','Elles étaient dans des maisons calmes, où le zinc tient jusqu’à dix ans'),
  ('Réponse c','Leurs propriétaires ne les allumaient presque jamais','Leurs propriétaires ne les allumaient presque jamais'),
  ('Réponse d','La société avait prévenu les propriétaires','La société avait prévenu les propriétaires'),
  ('Question 3','Qui est derrière la porte, et pourquoi n’est-il jamais venu prendre la lampe numéro 1 ?','Qui est derrière la porte, et pourquoi n’a-t-il pas pris la lampe numéro 1 ?'),
  ('Réponse a','Ned Webb : personne ne lui en a parlé','Ned Webb : personne ne lui en a parlé'),
  ('Réponse b','Elias Croft : elle était trop bien gardée','Elias Croft : elle était trop bien gardée'),
  ('Réponse c, la bonne','Elias Croft : il la savait sûre, et n’osait pas se montrer à sa fille','Elias Croft : il la savait sûre, et n’osait pas se montrer à sa fille'),
  ('Réponse d','Ned Webb : il la savait sûre, et n’osait pas se montrer à Mlle Croft','Ned Webb : il la savait sûre, et n’osait pas se montrer à Mlle Croft')],
 hints=['M. Croft sait ce qu’il a dessiné. Que ne sait-il pas ?','Il faut deux pièces, côte à côte : celle qui était dans les lampes, et celle qui aurait dû y être.','Donnez-lui le plateau de valves et la première valve, que la société a approuvée en 1884. Il prenait les lampes pour les rendre sûres, mais n’osait pas se montrer à sa fille.'],
 draw='Rien à changer : la même porte qu’en D5, à peine ouverte, avec la chaîne.')

st('F4',71,'La fin',['fin'],
 flow=['S’affiche quand le rapport est juste.','Dernière image : le salon, et la lampe numéro 1 près de la fenêtre.'],
 end=['Les deux pièces passent dans la fente. Pendant un long moment, rien. Puis le petit bruit d’une valve en laiton que l’on retourne, encore et encore. « Approuvée… dit la voix. Ils l’avaient approuvée ! Elle est revenue de leur bureau le jour où je t’ai donné la lampe, Ada. Je n’ai jamais regardé sous le pied. »',
  'La chaîne tombe. Il y a dix ans, un journal a fait d’Elias Croft l’homme qui avait brûlé une boutique. Il n’avait rien pour se défendre, et il a disparu, pour qu’on laisse sa fille tranquille. Au printemps, il a ouvert une de ses vieilles lampes, il a vu le zinc, gris et mince comme du papier, et il a compté les années sur ses doigts.',
  'Alors il est sorti, nuit après nuit, remettre sa pièce à lui dans chaque lampe, avant qu’il ne soit trop tard. Ned Webb, qui n’a jamais cessé de le croire, a loué la boutique, prêté ses outils, et apporté la soupe.',
  'Le journal imprime deux valves en première page, côte à côte, et M. Sterne quitte Londres en oubliant son chapeau.',
  'Ce soir-là, près de la fenêtre du salon, quelqu’un allume la lampe numéro 1. C’est une bien vieille lampe. Elle donne une lumière merveilleuse.'],
 draw='La lampe numéro 1 doit être allumée, et on doit voir son socle rouge : c’est la dernière phrase de l’histoire.')

# ---------------------------------------------------------------- red cards: id, try, old card or None, picture, old text, new text
R=[
('R1','Tournevis sur un papier (B1, B7, C2, C3)',22,'k22','Un trou dans le papier',None,'Un tournevis, sur du papier ? Maintenant, il y a un trou dedans.'),
('R2','Tournevis sur l’enseigne (B3)',None,'k28','Pas une vis','Pas une vis sur l’enseigne : il a mis des chevilles. Et le trou carré ne veut pas d’une lame.','Pas une vis sur l’enseigne : elle tient par des chevilles. Et le trou carré ne veut pas d’une lame.'),
('R3','Tournevis sur la dernière porte (D5)',None,'k56','Des rivets','','Des rivets, et pas une seule vis. De l’autre côté, une chaise recule un peu.'),
('R4','Tournevis sur la lampe de l’institutrice (F1)',None,'k63','Pas les mains vides','','Ouvrir cette lampe, oui. Mais vous n’avez rien à mettre à la place de la vieille valve, et la flamme monte toujours.'),
('R5','Vitre rouge sur la lampe réparée (A5)',None,'k21','Une lampe rouge','À travers la vitre rouge, la lampe 38 est une lampe rouge. Les barres de laiton ne bougent pas pour une couleur.','À travers la vitre rouge, la lampe 38 est une lampe rouge. Les barres de laiton ne bougent pas pour une couleur.'),
('R6','Vitre rouge sur la lampe numéro 1 (A8)',None,'k34','Regarder, seulement','« Regarder, vous pouvez », dit Mlle Croft, les yeux sur vos mains. Vous regardez. C’est une lampe, en rouge.','« Regarder, vous pouvez », dit Mlle Croft, les yeux sur vos mains. Vous regardez. C’est une lampe, en rouge.'),
('R7','Vitre rouge ou bleue sur l’enseigne (B3)',None,'k28','Le même trou carré','Vous regardez l’enseigne à travers la vitre rouge. Bois rouge, poussière rouge, et toujours le même trou carré. / À travers la vitre bleue, l’enseigne n’a pas tourné d’un pouce.','Bois d’une autre couleur, poussière d’une autre couleur, et toujours le même trou carré. L’enseigne n’a pas tourné d’un pouce.'),
('R8','Vitre rouge ou bleue sur la bande, la lettre ou le plan (B1, B7, C3)',None,'k17','Rien ne disparaît','','À travers la vitre, le papier change de couleur, et rien ne disparaît.'),
('R9','Vitre bleue sur la lampe numéro 1 (A8)',42,'k42','La lampe en bleu','Vous regardez la lampe de Mlle Croft à travers la vitre bleue. C’est une lampe bleue. Rien de plus.','Vous regardez la lampe numéro 1 à travers la vitre bleue. C’est une lampe bleue. Rien de plus.'),
('R10','Manivelle sur la lampe numéro 1 (A8)',30,'k30','Trop fort','Une manivelle, sur une lampe ? Le verre fait un petit crac. Vous remettez tout en place, l’air de rien. / Une manivelle, sur une lampe. Mlle Croft vous la prend sans un mot, et vous la rend quand vous vous êtes excusés.','Une manivelle, sur une lampe ? Le verre fait un petit crac. Mlle Croft vous la prend sans un mot, et vous la rend quand vous vous êtes excusés.'),
('R11','Manivelle sur un papier (B7, C2, C3)',None,'dk35','Un papier froissé','','Une manivelle, sur du papier ? Il se froisse un peu, et n’en dit pas plus.'),
('R12','Manivelle sur la dernière porte (D5)',None,'k56','Dans le vide','Vous essayez la manivelle dans le creux. Elle tourne, et rien n’accroche. Le creux a neuf encoches.','Vous essayez la manivelle dans le creux. Elle tourne, et rien n’accroche. Le creux a neuf encoches.'),
('R13','Manivelle sur la lampe de l’institutrice (F1)',None,'k63','Ce n’est pas une pendule','','« C’est une lampe, pas une pendule ! » dit l’institutrice. La flamme monte toujours.'),
('R14','Première valve sur la lampe de l’institutrice (F1)',74,'k11','Pas celle-ci',None,'La première valve irait. Mais c’est la seule qui reste d’avant l’incendie, et vous en aurez encore besoin. « Il en a fait une autre, dit Mlle Croft. Je connais mon père ! »'),
('R15','Un numéro qui ne mène à rien (57, ou un autre)',57,'k57','La mauvaise maison',None,'Un monsieur très endormi, en très longue chemise de nuit, ne voit pas du tout de quoi vous parlez.'),
('R16','Le 33, depuis D4',33,'k33','Une lampe pour décorer',None,'La voilà, dans la vitrine, astiquée comme une pomme, et aussi froide que la vitre. Personne n’en a jamais approché une allumette.'),
('R17','Le 41, depuis D4',41,'k41','La lampe du boulanger',None,'Onze ans à côté d’un four, et elle brûle comme au premier jour. Le boulanger vous donne un petit pain chaud, et un drôle de regard : il est quatre heures du matin.'),
('R18','Le 58, depuis D4',58,'k58','Orchard Street',None,'Un dentiste, depuis 1886. La chapellerie n’est plus qu’une histoire que les voisins racontent, avec beaucoup de chapeaux dedans.'),
('R19','Le 73, depuis C3',73,'k74','Un entrepôt vide',None,'Il a bien travaillé ici, une nuit. Il ne reste qu’une brique tiède et beaucoup de courants d’air.'),
('R20','Une autre porte que la 72, depuis C5',None,'k56','La mauvaise cave','','Du charbon, un vélo sans roues, et encore du charbon. Ce n’est pas la bonne porte.'),
('R21','Une des huit maisons du plan, depuis C3 ou D4',None,'k57','Déjà raconté','','Ici, on vous a déjà tout dit. La lampe est à sa place, et tout le monde voudrait dormir.'),
('R22','Tout autre essai sans rapport',None,'k5','Rien ne bouge','','Vous essayez, pour voir. Rien ne bouge.'),
]
RDRAW={'R1':'Montrer la bande frisée de B1, trouée, sur la table du salon.','R9':'La lampe doit être près de la fenêtre, comme en A8, pas sur la table.','R10':'La plaque doit dire 1, et le socle être rouge : c’est la lampe de A8.','R15':'Le numéro de la porte ne doit plus se lire : cette carte sert pour plusieurs maisons. Enlever la petite lampe et le tissu bleu.',
'R20':'Nouveau dessin : une petite cave pleine de charbon.','R2':'Reprendre le dessin de B3.','R3':'Reprendre le dessin de D5.','R4':'Reprendre le dessin de F1.','R5':'Reprendre le dessin de A5.','R6':'Reprendre le dessin de A8.','R7':'Reprendre le dessin de B3.','R8':'Reprendre le dessin du papier essayé.','R11':'Reprendre le dessin du papier essayé.','R12':'Reprendre le dessin de D5.','R13':'Reprendre le dessin de F1.','R14':'Exactement la valve et la table de E2.','R21':'Reprendre le dessin de R15.','R22':'Reprendre le dessin de la carte essayée.'}
PARTS=[('A10','Cinq barres et leurs vis','b0 à b4, s0 et s1, plamp'),('B1','Quatre pièces de laiton, et la bande','rod0 à rod3'),('B5','La plaque, cinq roues, la manivelle','pplate, g18 à g42, gc, go'),('B7','La lettre à plier','dessinée par le jeu'),('B8','Les tiges, la petite lampe, le mur','glim, bgshade'),('C2','Les traits de trois encres, les deux vitres','dessinés par le jeu'),('C3','Le plan : maisons, pont, tours, horloge','mhouse, mblock, mtower, mbridge, mchimney, mclock, mgas'),('C5','Les fenêtres allumées','dessinées par le jeu sur la carte'),('D3','Huit valves, et la valve au trait','v0 à v7, vplan'),('E1','La bague et l’ergot','pdrum'),('E3','Le disque de la serrure','disc, plock')]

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
