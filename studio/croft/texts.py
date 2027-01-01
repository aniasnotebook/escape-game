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
 flow=['Bouton : « Fouiller le salon ». On y trouve A4, A5 et A6 sur la table, A7 et A8 près de la fenêtre, A9 au mur.','A6 et A7 vont dans le sac.','Mlle Croft parle de son père plus tard, devant la lampe numéro 1 (A8).','Ensuite : essayer un outil du sac sur une lampe.'],
 rows=[('Si on touche le fauteuil','','Le fauteuil est tourné vers la table. Mlle Croft compte y passer la nuit, au cas où le voleur reviendrait.'),
  ('Si on touche les tiroirs','','Les factures de l’atelier Croft, rangées par année. La dernière date de novembre 1885.'),
  ('Si on touche la fenêtre','','Le brouillard a avalé les rues. Il ne reste de Londres que les toits, et des centaines de fenêtres allumées, jusqu’à la Tamise.')],
 stages=[('Tant qu’il reste quelque chose à trouver',['Qu’est-ce que le voleur a laissé derrière lui ?','Regardez bien la table, puis le bord de la fenêtre, et le plan au mur.','Prenez la lampe, le tournevis et la liste sur la table, la vitre rouge et l’autre lampe près de la fenêtre, et le plan au mur.']),
  ('Ensuite',['Le voleur a réparé la lampe de Mlle Croft. Qu’a-t-il changé ?','La réponse est à l’intérieur. Ouvrez la lampe, comme il l’a fait.','Utilisez le tournevis sur la lampe réparée.'])],
 draw='Enlever les dossiers rouges sur le fauteuil : on croit que c’est un indice. Poser le tournevis sur la table, à côté de la lampe 38.')

st('A3',13,'La coupure de journal',[PA],
 doc=('Incendie chez un chapelier','12 novembre 1885',['Hier soir, dans Orchard Street, le feu a pris chez un chapelier. Quarante chapeaux et un comptoir ont brûlé. Personne n’est blessé. Une lampe Croft est en cause : une de ses pièces a cédé.','« Chaque pièce a été choisie dans son atelier, pas chez nous. Nous n’en avons jamais vu une seule », déclare la société Sterne & Cie, qui vend ces lampes.','Le lampiste, M. Elias Croft, et son apprenti, Ned Webb, 19 ans, sont introuvables.'],''),
 flow=['Donnée par Mlle Croft en A8, quand elle parle de son père. Si on n’a pas encore regardé la lampe numéro 1, elle vous la montre dès que la lampe 38 est ouverte (A11), et donne la coupure.','Elle servira à la fin.'],
 hints=['Qui accuse M. Croft, dans cet article ?','La société Sterne vendait ces lampes. Que dit-elle pour se défendre ?','Sterne jure n’avoir jamais vu une seule pièce. Gardez la coupure : vous pourrez vérifier, un jour, si c’est vrai.'],
 draw='Rien à changer. Je pose le texte sur le papier vide.')

st('A4',14,'Ce qu’ils ont vu',[PA],
 doc=('Ce qu’ils ont vu de chez eux','La nuit où l’on a volé leur lampe',row([('15','une lumière, derrière le château d’eau'),('23','rien vu'),('38','chez moi : je dormais à poings fermés'),('49','une lumière, derrière le gazomètre'),('51','une lumière, derrière la grande cheminée'),('67','une lumière, derrière le pont'),('76','une lumière, derrière l’horloge'),('94','une lumière, derrière le château d’eau')]),'Le numéro est celui de la maison, et de sa lampe.'),
 flow=['Trouvée sur la table du salon.','Sert en C3, avec le plan.'],
 hints=['Six personnes ont vu une lumière dans la nuit. Et si c’était le voleur, au travail ?','Chacune l’a vue derrière une tour, un pont ou une horloge : depuis sa maison, cela donne une direction. Mais le voleur a travaillé à plusieurs endroits.','La feuille à trois encres, cachée dans la lampe réparée, dit quelles lampes il a réparées au même endroit. Tracez leurs deux lignes sur le plan de Mlle Croft.'],
 draw='Un simple papier, sans reliure ni coins dorés : c’est la liste de Mlle Croft, pas un registre.')

st('A5',21,'La lampe réparée',['on y essaie un outil'],
 new=('La lampe réparée','',['C’est une vieille lampe au gros ventre de verre, enfermée dans cinq barres de laiton comme dans une cage. Sur le socle, on lit le numéro de la maison : 38. Derrière le verre, une petite pièce brille comme un sou neuf.']),
 flow=['Trouvée sur la table du salon.','Bouton : « Essayer un objet ».','Tournevis : ouvre A10. Vitre rouge : carte rouge R5.'],
 hints=['Qu’est-ce qui peut briller, dans une si vieille lampe ?','Les cinq barres retiennent le verre, et chacune tient par une vis.','Utilisez le tournevis sur la lampe réparée.'],
 draw='Enlever le papier sur la table. C’est le modèle de toutes les lampes Croft.')

st('A6',5,'Un tournevis',[OB],
 new=('Un tournevis','',['Mlle Croft a ramassé ce vieux tournevis devant sa porte, à côté de la lampe. Il a tant servi que le manche de buis a pris la forme d’une main.']),
 flow=['Trouvé sur la table du salon, à côté de la lampe réparée. Il va dans le sac.','Il reste dans le sac jusqu’à E1.','Il sert sur A5, puis sur la lampe numéro 1, quand Mlle Croft le demande.'],
 hints=['Qu’est-ce que le voleur a ouvert avec ce tournevis ?','Il était posé à côté de la lampe qu’il rapportait.','Utilisez le tournevis sur la lampe réparée.'],
 draw='Enlever les trois vis et les dossiers : on croit que ce sont des indices.')

st('A7',4,'La vitre rouge',[OB],
 new=('La vitre rouge','',['Une petite vitre rouge, dans un cadre de laiton. C’est un cadeau du père de Mlle Croft. Elle s’en sert de presse-papiers, et n’a jamais compris à quoi sert son petit crochet. Quand on regarde à travers, tout ce qui est rouge disparaît.']),
 flow=['Trouvée près de la fenêtre du salon. Elle va dans le sac, et en sort quand la feuille C2 est lue.','Sert en C2, avec la vitre bleue.'],
 hints=['Cette vitre efface le rouge. Qu’y aurait-il à lire dessous ?','Cherchez un papier écrit en plusieurs couleurs. Une seule vitre ne suffira peut-être pas.','Gardez-la pour la feuille à trois encres, cachée dans la lampe réparée. Il vous faudra aussi la vitre bleue.'],
 draw='Enlever le crayon. Ajouter le même petit crochet que sur la vitre bleue.')

st('A8',34,'La lampe numéro 1',['on y essaie un outil'],
 new=('La lampe numéro 1','',['« C’est la numéro 1, dit Mlle Croft. Mon père, Elias Croft, l’a faite dans notre cuisine, avant toutes les autres. Il l’a prêtée à la société Sterne, comme modèle, puis me l’a offerte. Après un incendie, on est venu casser nos vitres, et il a disparu. Voilà dix ans que je ne l’allume plus. Et personne n’a le droit de l’ouvrir ! »',N('Le voleur n’y a pas touché. Presque vexée, elle vous tend une vieille coupure de journal.')]),
 flow=['Trouvée près de la fenêtre du salon.','Bouton : « Prendre la coupure de journal ». Mlle Croft donne A3.','Tournevis : réponse gratuite de Mlle Croft, sans carte rouge. Ce n’est donc plus une erreur.','Vitres : R6 et R9. Manivelle : R10.','Plus tard, en D3, c’est elle qui vous demande de l’ouvrir. Le tournevis ouvre alors E1, sans passer par le bouton.'],
 rows=[('Tournevis sur cette lampe','Mlle Croft pose la main sur sa lampe. « Pas celle-ci. Pas sans une très bonne raison. »','Mlle Croft pose la main sur sa lampe. « Rangez ce tournevis ! Le jour où il faudra l’ouvrir, je vous le demanderai moi-même. »'),
  ('Texte de la carte, après D3','','« Allez-y, dit Mlle Croft. Ouvrez la numéro 1. » Elle a déjà débarrassé la table.')],
 hints=['Le voleur avait deux lampes sous la main. Pourquoi a-t-il laissé celle-ci ?','Il ne prend que les lampes qu’il veut réparer. La numéro 1 n’a peut-être pas besoin de lui.','Prenez la coupure de journal, et laissez la lampe pour l’instant. Mlle Croft vous demandera elle-même de l’ouvrir.'],
 stages=[('Quand Mlle Croft a demandé de l’ouvrir',['Qu’y a-t-il dans la toute première lampe ?','Personne ne l’a ouverte depuis dix ans, et Mlle Croft vous le demande elle-même.','Utilisez le tournevis sur la lampe numéro 1.'])],
 draw='Enlever le papier, à droite. Garder le socle rouge et la plaque 1, et remonter la lampe : l’étiquette ne doit pas les cacher.')

st('A9',48,'Le plan de Mlle Croft',[PA],
 new=('Le plan de Mlle Croft','',['Mlle Croft a dessiné ce plan elle-même, rue par rue. Les huit maisons volées y sont en rouge, et elle a ajouté tout ce qui se voit de loin. « La police s’en est servie pour poser ses tasses ! »']),
 flow=['Trouvé au mur du salon.','Sert en C3, puis en D4.','Trop tôt, le bouton « Tendre les fils » répond sans rien coûter.'],
 rows=[('Avant d’avoir lu la feuille C2','','Six personnes ont vu une lumière, et leurs lignes partent dans tous les sens. Vous ne savez pas encore lesquelles suivre.')],
 hints=['Six personnes ont vu la lumière du voleur. D’où venait-elle ?','Partez d’une maison, passez par ce qui cachait la lumière, et continuez tout droit. Il faut deux lampes réparées au même endroit.','La feuille à trois encres, cachée dans la lampe réparée, dit quelles lampes choisir.'],
 draw='Rien à changer. Le plan de Londres vient du jeu, car l’énigme s’en sert.')

st('A10',26,'Les cinq barres',[EN],
 new=('Les cinq barres','',['Les cinq barres se croisent autour du verre, et chacune tient par une vis. « Elles tournent presque toutes à gauche, dit Mlle Croft. Presque… Mon père avait ses manies. Regardez ce qu’il a gravé au dos ! »']),
 back='Une vis qui a une encoche au bord se dévisse à l’envers. E. C.',
 flow=['S’ouvre avec le tournevis, sur A5.','On travaille la lampe sur l’établi : on touche une barre, puis on tourne sa vis.','Ensuite : bouton « Regarder dans la lampe ». Il ouvre A11.'],
 rows=[('Bouton','Démonter la lampe','Démonter la lampe'),('Consigne','Touchez une barre, puis tournez sa vis.','Touchez une barre, puis tournez sa vis.'),
  ('Barre encore prise','Une autre barre retient encore celle-ci.','Une autre barre retient encore celle-ci.'),('Mauvais sens','La vis se serre encore plus : mauvais sens.','La vis se serre encore plus : mauvais sens.'),
  ('Réussi','Le verre se soulève. Dedans, il y a bien plus qu’une mèche.','Le verre se soulève. Dans la lampe, il y a bien plus qu’une mèche.')],
 hints=['Quelle barre passe par-dessus toutes les autres ?','Commencez toujours par la barre que rien ne recouvre, et regardez le bord de sa vis. Le dos de la carte explique la manie de M. Croft.','Retirez chaque fois la barre du dessus. Toutes les vis tournent à gauche, sauf la troisième, qui a une encoche : elle tourne à droite.'],
 draw='Les barres et les vis restent au même endroit : l’énigme s’en sert.')

st('A11',44,'Dans la lampe',[LI],
 new=('Dans la lampe','',['Au milieu de la vieille suie, vous trouvez quatre choses toutes neuves : une vitre bleue, une petite pièce brillante, une feuille pliée menu, et une longue bande de papier, frisée comme un copeau.','« Il m’a laissé tout cela ! » dit Mlle Croft. Elle enfile déjà son manteau. « Je viens avec vous. »']),
 flow=['Bouton : « Fouiller la lampe ». On y trouve A12, B1, C1 et C2.','C1 va dans le sac.','Ensuite : deux pistes à la fois, la bande (chapitre B) et la feuille (chapitre C).'],
 rows=[('Si on touche les barres','','Mlle Croft a déjà rangé les cinq barres par taille. Elle tient cela de son père.'),('Si on touche le socle','','Sous le socle, deux mots sont gravés : « Croft, Londres ».')],
 hints=['Qu’est-ce que le voleur a laissé dans cette lampe ?','Prenez tout ce qui est neuf. Les deux papiers mènent à deux endroits différents : vous pouvez vous partager le travail.','Prenez la vitre bleue, la petite pièce, la feuille et la bande de papier.'],
 draw='Rien à changer : les quatre choses neuves, bien séparées sur le tissu vert.')

st('A12',12,'Une valve neuve',[LI],
 new=('Une valve neuve','',['C’est une valve : elle laisse monter l’huile jusqu’à la flamme, et elle éteint la lampe quand on tourne la clé. Celle-ci est en laiton massif, sans nom de fabricant, et limée à la main pour cette lampe-là. Le voleur l’a posée cette nuit.','« J’allume ma lampe tous les soirs, et elle marchait très bien ! dit Mlle Croft. Pourquoi changer cette pièce ? » L’ancienne n’est plus là. Elle remet la neuve à sa place.']),
 flow=['Trouvée dans la lampe. Elle reste au tableau : elle appartient à la lampe 38, on ne l’essaie nulle part.','Elle apprend à reconnaître une bonne valve, pour D3.'],
 hints=['La lampe marchait. Pourquoi le voleur a-t-il changé cette pièce ?','Elle est lourde, en laiton, et faite à la main. Plus personne ne travaille ainsi.','Retenez sa forme et son métal. Cette valve ne va que dans la lampe 38, et elle y reste.'],
 draw='Montrer les trois anneaux et les larges épaules de la valve, comme en E2. Enlever l’outil coupé, à gauche.')

# ---------------------------------------------------------------- B
st('B1',17,'La bande frisée',[EN],
 new=('La bande frisée','',['Les lettres se suivent l’une sous l’autre, sans former un seul mot. Vous lissez la bande à plat, et elle se remet aussitôt à friser. Elle ne porte ni brûlure, ni tache d’huile, ni trace de doigts.']),
 flow=['Trouvée dans la lampe, en A11.','Réussie, la carte garde la phrase lue : « Marl Lane, trente et un. Lampes. Tournez la lanterne. »','Ensuite : bouton « Donner l’adresse au cocher ». On tape le numéro : 31 ouvre B2. Un autre numéro : carte rouge R15.'],
 rows=[('Bouton','Enrouler la bande','Enrouler la bande'),('Consigne','Choisissez une pièce de la lampe, et enroulez la bande autour. Glissez le doigt dessus pour la faire tourner.','Choisissez une pièce de la lampe, et enroulez la bande autour. Glissez le doigt dessus pour la faire tourner.'),
  ('Les quatre pièces','Brûleur, tube de mèche, poignée, tige','Brûleur, tube de mèche, poignée, tige'),
  ('Réussi','Une adresse. Il la garde là où personne n’irait la chercher : dans une lampe, et en morceaux.','C’est une adresse, cachée au fond d’une lampe.'),
  ('Question du cocher','','« Et à quel numéro ? » demande le cocher.')],
 hints=['Pourquoi cette bande se remet-elle toujours à friser ?','Quelqu’un a écrit dessus pendant qu’elle était enroulée autour d’une pièce de la lampe. Retrouvez laquelle.','Enroulez-la sur la tige, la dernière des quatre pièces, et tournez : « Marl Lane, trente et un. Lampes. Tournez la lanterne. » Donnez le 31 au cocher.'],
 draw='Remplacer le tissu jaune par le tissu vert de A11 : c’est la même table.')

st('B2',31,'Le marchand de lanternes',[LI],
 new=('Le marchand de lanternes','31, Marl Lane',['Des lampes poussiéreuses montent jusqu’au plafond. Un certain N. Webb loue la boutique depuis le printemps. « Personne ne l’a jamais vu de jour », dit le cocher.','Il n’y a pas de porte au fond. Pourtant, la boutique est bien plus courte dedans que dehors, et des traces de pas s’arrêtent net contre le mur.']),
 flow=['S’ouvre avec le numéro 31.','Bouton : « Fouiller la boutique ». On y trouve B3 au fond et B4 au mur.'],
 rows=[('Si on touche la caisse','','La caisse est vide, et couverte de poussière. N. Webb ne cherche pas à vendre.'),('Si on touche les étagères','','Il y a des lampes de toutes les tailles, mais pas une seule lampe Croft.')],
 hints=['Pourquoi la boutique est-elle plus courte dedans que dehors ?','La bande de papier disait : « Tournez la lanterne. » Trouvez la lanterne, et de quoi la faire tourner.','Regardez l’enseigne, au fond, et prenez la manivelle accrochée au mur. Utilisez-la sur l’enseigne.'],
 draw='Enlever le papier sur le comptoir. Ajouter des traces de pas dans la poussière, jusqu’au mur du fond. Garder la manivelle au mur.')

st('B3',28,'L’enseigne tournante',['on y essaie un outil'],
 new=('L’enseigne tournante','',['C’est une grande lanterne de bois, faite pour tourner et attirer les clients. Mais N. Webb l’a installée contre le mur du fond, là où personne ne la voit de la rue. Il y a un trou carré dans son pied.']),
 flow=['Trouvée au fond de la boutique.','Bouton : « Essayer un objet ».','Manivelle : ouvre B5. Tournevis : R2. Vitres : R7.'],
 hints=['À quoi sert une enseigne que personne ne voit de la rue ?','Quelque chose doit entrer dans le trou carré. Regardez les murs de la boutique.','Utilisez la manivelle sur l’enseigne.'],
 draw='Garder le trou carré. Ajouter au sol des rayures en arc de cercle : elles montrent dans quel sens l’enseigne tourne.')

st('B4',9,'Une manivelle',[OB],
 new=('Une manivelle','',['Vous la décrochez du mur. Toute la boutique est couverte de poussière, sauf cette manivelle : elle est propre, bien graissée, et elle sert tous les jours.']),
 flow=['Trouvée au mur de la boutique. Elle va dans le sac.','Elle y reste jusqu’à la fin : on peut se tromper avec.'],
 hints=['Qu’est-ce que N. Webb fait tourner tous les jours, dans cette boutique ?','Cherchez un trou carré, au pied d’un objet que personne ne voit de la rue.','Utilisez la manivelle sur l’enseigne.'],
 stages=[('Une fois le mur ouvert',['Le mur est ouvert. La manivelle peut-elle encore servir ?','Elle n’était faite que pour l’enseigne.','Vous n’en avez plus besoin.'])],
 draw='Rien à changer : le bout carré va dans le trou de l’enseigne.')

st('B5',37,'Derrière l’enseigne',[EN],
 new=('Derrière l’enseigne','',['Derrière l’enseigne, il y a un mécanisme à six axes, mais quelqu’un a retiré ses cinq roues. N. Webb n’aime pas les visites.']),
 flow=['S’ouvre avec la manivelle, sur B3.','On pose les roues sur l’établi, puis on tourne la manivelle.','Ensuite : bouton « Passer derrière le mur ». Il ouvre B6.'],
 rows=[('Bouton','Poser les roues','Poser les roues'),('Consigne','Touchez une roue, puis un axe.','Touchez une roue, puis un axe.'),('Essai','Tourner la manivelle','Tourner la manivelle'),
  ('Roues trop serrées','Deux roues se bloquent.','Deux roues se bloquent.'),('Rien ne se touche','La manivelle tourne dans le vide.','La manivelle tourne dans le vide.'),('Mauvais sens','L’enseigne tourne à l’envers, et se referme.','L’enseigne tourne à l’envers, et se referme.'),
  ('Réussi','L’enseigne tourne, et tout le mur avec elle. Derrière : une lampe au verre encore tiède, et personne.','L’enseigne tourne, et tout le mur avec elle. Derrière, il y a une pièce. Le verre de la lampe est encore tiède, mais vous ne voyez personne.')],
 hints=['Dans quel sens tourne l’enseigne ? Le plancher en garde la trace.','Deux roues qui se touchent tournent en sens contraire. Il en faut donc un nombre impair, et aucune ne doit en recouvrir une autre.','Il faut trois roues, de la manivelle à l’enseigne : la moyenne, puis la deuxième plus grande, puis la plus grande, sur les trois axes qui montent à la file.'],
 draw='Les axes et les roues restent au même endroit : l’énigme s’en sert.')

st('B6',45,'La pièce derrière le mur',[LI],
 new=('La pièce derrière le mur','',['Un lit de camp, un établi, une lampe encore tiède : quelqu’un vit ici. Il est parti avant que l’enseigne ait fini de tourner.','Dans sa hâte, il a laissé un marteau marqué « N. W. », et une lettre sans timbre.']),
 flow=['Bouton : « Fouiller la pièce ». On y trouve B7 et B8.','B7 et B8 se jouent en même temps.'],
 rows=[('Si on touche le lit','','La couverture est pliée avec soin. Quelqu’un dort ici depuis des mois.'),('Si on touche le marteau','','Deux lettres sont gravées dans le manche : « N. W. »'),('Si on touche l’échelle','','L’échelle monte à une lucarne, restée ouverte. C’est par là qu’il est parti.')],
 hints=['L’homme qui vit ici est parti très vite. Qu’a-t-il laissé ?','Il a laissé une lettre sur la table, et de drôles de tiges tordues sur l’établi. Vous pouvez vous partager le travail.','Prenez la lettre, sur la table, et regardez l’établi, au fond.'],
 draw='Enlever la vitre rouge sur le lit : c’est celle de Mlle Croft. Montrer le marteau en entier, avec « N. W. ».')

st('B7',19,'La lettre jamais postée',[EN],
 new=('La lettre jamais postée','',['La lettre est pour Mlle Croft, et personne ne l’a signée. Elle parle de pluie, de lainages et de fièvre : rien de bien passionnant. Pourtant, on l’a pliée et dépliée si souvent que le papier en est tout doux.']),
 flow=['Trouvée en B6.','Un seul mot de la lettre change, dans la partie que les plis cachent. Le message reste le même.','Elle aide à choisir la bonne fenêtre, en C5.'],
 rows=[('Bouton','Plier la lettre','Plier la lettre'),('Consigne','Trois vieux plis dans le papier. Touchez-en deux.','Trois vieux plis dans le papier. Touchez-en deux.'),('Valider','C’est bien le message','C’est bien le message'),
  ('La lettre, à plat','Je n’ai jamais écrit : tu n’as jamais quitté Londres. Il pleut sur tout Londres. Je répare mes lainages et quelques lampes : elles ne se vendent pas, et elles ne sont pas si laides. Mes affaires sont sûres. Cherche moins loin : je soigne ma fièvre près de la fenêtre : elle ne ferme pas, et le froid ne change jamais.','Je n’ai jamais écrit : tu n’as jamais quitté Londres. Il pleut sur tout Londres. Je répare mes lainages et quelques lampes : elles ne se vendent pas, et elles ne sont pas si vieilles. Mes affaires sont sûres. Cherche moins loin : je soigne ma fièvre près de la fenêtre : elle ne ferme pas, et le froid ne change jamais.'),
  ('La lettre, pliée','Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais.','Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais.'),
  ('Réussi','Mlle Croft la relit deux fois, pliée. « Mon père écrivait ainsi. Mais c’est lui qui a appris à écrire à Ned, lettre après lettre : je n’ai jamais su les distinguer. » Deux hommes ont quitté Londres, cet hiver-là. L’un des deux n’est donc jamais parti.','Mlle Croft relit deux fois la lettre pliée, et doit s’asseoir sur le lit de camp. « On dirait l’écriture de mon père… Mais c’est lui qui a appris à écrire à Ned Webb, son apprenti, et je n’ai jamais su les distinguer. Dix ans ! Et pas un mot. »')],
 hints=['Pourquoi plier cent fois une lettre qui ne dit rien ?','Ce sont les plis qui parlent, pas les phrases.','Pliez selon le premier et le dernier pli : « Je n’ai jamais quitté Londres. Je répare mes lampes : elles ne sont pas sûres. Cherche ma fenêtre : elle ne change jamais. »'],
 draw='Dans la lettre, « laides » devient « vieilles ». Enlever la vis, à gauche. Sur l’enveloppe, écrire « Miss A. Croft ».')

st('B8',64,'L’établi',[EN],
 new=('L’établi','',['Sur cet établi, chaque vis est rangée par taille, et chaque outil a sa place. Seules quelques tiges partent dans tous les sens, tordues, devant une petite lampe posée sur un rail.']),
 flow=['Trouvé en B6.','Le nombre 72 reste écrit sur la carte. Il sert en C5, pour choisir la porte.'],
 rows=[('Bouton','Déplacer la lampe','Déplacer la lampe'),('Consigne','La lampe est allumée. Déplacez-la sur l’établi jusqu’à ce que l’ombre au mur ait un sens.','La lampe est allumée. Déplacez-la sur l’établi jusqu’à ce que l’ombre, au mur, ait un sens.'),('Presque','Les traits se rejoignent presque. Encore un peu.','Les traits se rejoignent presque. Encore un peu.'),
  ('Réussi','Chaque tige a trouvé sa place sur le mur. Un nombre : il a noté une porte, pour quelqu’un qui penserait à déplacer la lampe.','Sur le mur, l’ombre des tiges dessine un nombre. Quelqu’un a caché là un numéro de porte.'),
  ('Texte de la carte, ensuite','Des tiges tordues, et une lampe. Depuis un seul endroit, elles ont un sens.','Quand la lampe est au bon endroit, l’ombre des tiges dessine un nombre sur le mur.')],
 hints=['Pourquoi poser une lampe devant des tiges tordues ?','Déplacez doucement la lampe, et regardez le mur, pas les tiges.','Quand la lampe est vers la droite, l’ombre dessine 72. C’est le numéro d’une porte, pas celui d’une maison.'],
 draw='Enlever la roue rouge sur les tuyaux. Les tiges et la lampe restent au même endroit.')

# ---------------------------------------------------------------- C
st('C1',8,'La vitre bleue',[OB],
 new=('La vitre bleue','',['Une petite vitre bleue, dans un cadre de laiton, avec un petit crochet au bord. Quand on regarde à travers, tout ce qui est bleu disparaît.']),
 flow=['Trouvée dans la lampe, en A11. Elle va dans le sac, et en sort quand la feuille C2 est lue.','Sert en C2, avec la vitre rouge (A7).'],
 hints=['Pourquoi le voleur a-t-il laissé une vitre dans cette lampe ?','Mlle Croft en a une toute pareille dans son salon, mais d’une autre couleur.','Utilisez-la sur la feuille à trois encres, en même temps que la vitre rouge.'],
 draw='La poser sur le tissu vert de A11 : c’est là qu’on la trouve. Garder le crochet.')

st('C2',35,'La feuille à trois encres',[EN],
 doc=('Sur mon toit','',['Ces deux-là, je les ai réparées sur mon toit. Les autres, où j’ai pu.','(Ici, les chiffres noirs, sous des traits rouges et bleus.)','Le reste ne sert qu’à tromper les curieux.'],'hand'),
 flow=['Trouvée dans la lampe, en A11.','On y pose les vitres de son sac. Il faut les deux en même temps.','Tournevis : R1. Manivelle : R11.'],
 rows=[('Bouton','Regarder par les verres','Essayer un objet'),('Consigne','Placez vos vitres devant la feuille.','Placez vos vitres devant la feuille.'),('Sans vitre','Vous n’avez pas encore de vitre colorée.','Les trois encres se mélangent. À l’œil nu, on ne lit rien.'),('Avec une seule vitre','Quelque chose gêne encore.','Une couleur a disparu, mais l’autre gêne encore.'),('Valider','Ce sont ces deux lampes','Ce sont ces deux lampes'),
  ('Réussi','15 et 51. Deux lampes, et un seul toit.','Il reste deux numéros, à l’encre noire : 15 et 51. Le voleur a réparé ces deux lampes sur le même toit.')],
 hints=['Qu’est-ce que le voleur a caché sous le rouge et le bleu ?','Les vrais numéros sont en noir. Il faut effacer les deux autres couleurs en même temps.','Avec la vitre rouge du salon et la vitre bleue de la lampe, vous lisez 15 et 51. Cherchez ces deux lampes sur la liste « Ce qu’ils ont vu ».'],
 draw='Ajouter des traces de plis : cette feuille était pliée dans la lampe. Enlever les punaises.')

st('C3',48,'Le plan, et les deux fils',[EN],
 new=('Le plan de Mlle Croft','',['Mlle Croft a dessiné ce plan elle-même, rue par rue. Les huit maisons volées y sont en rouge, et elle a ajouté tout ce qui se voit de loin. « La police s’en est servie pour poser ses tasses ! »']),
 flow=['C’est la carte A9. Le bouton « Tendre les fils » marche dès que C2 est réussie.','Avec A4 : la lampe 15 par le château d’eau, la lampe 51 par la grande cheminée.','Ensuite : bouton « Donner l’adresse au cocher ». 47 ouvre C4. 57 ou un autre numéro : R15. 73 : R19. Une des huit maisons : R21. Le 38 et le 72 ont une réponse gratuite.'],
 rows=[('Bouton','Tendre les fils','Tendre les fils'),('Consigne','Vous avez deux fils. Touchez une maison, puis un repère : le fil part de l’une, passe par l’autre, et continue.','Vous avez deux fils. Touchez une maison, puis un repère : le fil part de l’une, passe par l’autre, et continue.'),
  ('Réussi','Les deux fils se croisent sur une seule maison. Voilà son toit.','Les deux fils se croisent sur une seule maison. C’est sur ce toit que le voleur travaille.'),
  ('Le 38, donné au cocher','','« Le 38 ? Mais c’est chez moi ! » dit Mlle Croft.'),
  ('Une deuxième mauvaise maison','','Une dame en bonnet de nuit vous ouvre, une bougie à la main. Elle vous conseille d’aller dormir, vous aussi.'),
  ('Le 72, donné au cocher','','« Dans cette rue, les maisons s’arrêtent au 60 », dit le cocher.')],
 hints=['Le voleur a réparé deux lampes sur le même toit. Où est ce toit ?','Cherchez les lampes 15 et 51 sur la liste « Ce qu’ils ont vu ». Tendez un fil de chaque maison à ce qui cachait la lumière, et laissez-le continuer.','La lampe 15 par le château d’eau, la lampe 51 par la grande cheminée. Les fils se croisent au 47. Donnez le 47 au cocher.'],
 draw='Rien à changer.')

st('C4',47,'Le toit du 47',[LI],
 new=('Le toit du 47','',['Le toit sort du brouillard comme une île. Il n’y a personne, seulement une chaise de fer, et une lampe à volet tournée vers les maisons d’en face. Le voleur travaille ici, mais il n’y habite pas.','Sur le volet, il a écrit à la craie : « Redites-le-moi tel quel : je saurai que c’est un ami. »']),
 flow=['S’ouvre avec le numéro 47.','Bouton : « Observer les fenêtres ». Il ouvre C5.'],
 rows=[('Trop tôt, sans la lettre B7','Tant de fenêtres, et toutes clignotent. Vous pourriez rester là jusqu’au matin. Quelque chose, quelque part, doit dire quoi chercher.','Supprimé. On peut observer tout de suite : ce n’est jamais une erreur.')],
 hints=['Que regarde le voleur, quand il s’assoit sur cette chaise ?','Sa lampe éclaire les maisons d’en face. Quelqu’un, là-bas, doit pouvoir la voir.','Observez les fenêtres d’en face.'],
 draw='Un vrai toit plat, sans planches, qui sort du brouillard : les rues sont cachées, les fenêtres d’en face restent nettes. Ajouter des traces de craie sur le volet.')

st('C5',52,'Les fenêtres',[EN],
 new=('Les fenêtres','',['Derrière les vitres, les lumières s’allument et s’éteignent : les gens vont de pièce en pièce avec leur lampe. Vous vous asseyez à tour de rôle sur la chaise de fer, et vous prenez des notes.']),
 flow=['S’ouvre depuis C4.','Réussi : le passage s’ouvre dans la rue.','Ensuite : bouton « Choisir une porte ». On tape un numéro : 72 ouvre D1. Un autre numéro : R20.'],
 rows=[('Consigne','Touchez une fenêtre pour la suivre. Avec la lampe du toit, vous pouvez répondre.','Touchez une fenêtre pour la suivre. Avec la lampe du toit, vous pouvez répondre.'),
  ('Boutons','Éclairer, Pause, Envoyer','Éclairer, Attendre, Envoyer'),
  ('Réponse d’une autre fenêtre','Une lampe vous répond une fois, par politesse, puis reprend sa route. Ce n’est pas lui.','Une lampe vous répond une fois, par politesse, puis reprend sa route. Ce n’est pas lui.'),
  ('Aucune réponse','Pas de réponse. Aucune fenêtre ne dit cela.','Pas de réponse. Aucune fenêtre ne dit cela.'),
  ('Réussi','La fenêtre s’éteint. Puis, en bas dans la rue, un ressort se détend, et une petite porte s’ouvre. Derrière, des marches, et un long couloir de portes de cave, chacune avec son numéro. L’une d’elles est la sienne. Ne l’aurait-il pas noté quelque part, à sa façon ?','La fenêtre s’éteint. En bas, dans la rue, un ressort se détend, et une petite porte s’ouvre. Quelques marches descendent vers un long couloir de caves, où chaque porte a son numéro. L’une d’elles est la sienne.'),
  ('Question au sous-sol','','Le couloir est bordé de portes. Laquelle ouvrez-vous ?'),
  ('Une deuxième mauvaise porte','','Vous trouvez quarante pots de confiture, rangés par année. Ce n’est pas la bonne cave.')],
 stages=[('Tant qu’on n’a pas plié la lettre',['Parmi toutes ces fenêtres, laquelle est celle du voleur ?','Les lumières changent sans cesse, au hasard des gens qui passent. Regardez chaque fenêtre assez longtemps.','Il a écrit ce qu’il faut chercher dans une lettre. Pour la trouver, suivez l’autre piste, celle de la bande de papier.']),
  ('Ensuite, tant que la fenêtre n’a pas répondu',['Parmi toutes ces fenêtres, laquelle est celle du voleur ?','La lettre pliée le dit : sa fenêtre ne change jamais. Suivez chacune assez longtemps, car l’une d’elles dit tout deux fois, puis change. Sur le volet, il vous demande de lui répondre tel quel.','C’est la troisième fenêtre éclairée de la rangée du haut, en partant de la droite : quatre éclats, une pause, six éclats. Faites exactement pareil, et envoyez.']),
  ('Une fois le passage ouvert',['Quelle porte est celle du voleur ?','Il a noté le numéro dans la pièce où il dort, derrière l’enseigne.','Sur l’établi, l’ombre des tiges dessine 72. Ouvrez la porte 72.'])],
 draw='Les fenêtres restent au même endroit : l’énigme s’en sert.')

# ---------------------------------------------------------------- D
st('D1',72,'L’atelier sous la rue',[LI],
 new=('L’atelier sous la rue','',['Des limes et des étaux couvrent l’établi, et deux bols de soupe y fument encore. Un registre de commandes est resté ouvert sur un tabouret. Au fond, une porte de fer vient de se refermer.','Mlle Croft pose la main sur le bois, là où un coude l’a usé. Elle ne dit rien.']),
 flow=['S’ouvre avec le numéro 72. Il faut donc B8 et C5.','Bouton : « Fouiller l’atelier ». On y trouve D2 et D3 sur l’établi, D4 sur le tabouret, D5 au fond.','D3 et D4 se jouent en même temps.'],
 rows=[('Trop tôt','Pas encore. Une porte de cave, peut-être. Mais le passage est-il ouvert, et êtes-vous bien sûrs du numéro ?','Supprimé. La question ne se pose qu’une fois le passage ouvert.'),
  ('Si on touche l’étau','','L’étau est vide. Tout autour, des copeaux de laiton brillent comme de l’or.'),('Si on touche la lampe','','Le verre est brûlant. Il y a une minute, on travaillait encore ici.')],
 hints=['L’homme qui travaille ici s’est enfermé. De quoi a-t-il peur ?','Il n’ouvrira pas sans une bonne raison. Son dessin, son plateau et son registre racontent la même histoire : vous pouvez vous partager le travail.','Prenez le dessin et le plateau sur l’établi, et le registre sur le tabouret. Regardez aussi la porte de fer, au fond.'],
 draw='Le registre doit être celui de D4 : couverture brune, coins dorés. Ajouter deux bols de soupe sur l’établi.')

st('D2',50,'Le dessin de 1884',[PA],
 doc=('La valve','',['En laiton, d’une seule pièce, et jamais en zinc. Le zinc tient un hiver dans une boutique chauffée, dix ans au plus dans une maison calme. Ensuite, il cède, et la maison brûle.','(Ici, le dessin de la valve.)','E. Croft, 1884. Pour la porte, voir au dos.'],'hand'),
 back='La porte veut le cœur de ma première lampe, et les mêmes tours, dans le même ordre, vus de la chaise qui est derrière.',
 flow=['Trouvé sur l’établi de D1.','Il sert de modèle en D3.','Le dos sert en E3.'],
 hints=['À quoi reconnaît-on une valve de M. Croft ?','Comptez les encoches et les anneaux, regardez le trou et les épaules, puis comparez avec le plateau. Lisez aussi le dos.','Elle a neuf encoches, trois anneaux, un trou carré et des épaules larges. Au dos, il dit ce que veut la porte : le cœur de sa première lampe.'],
 draw='Dessiner la même valve qu’en E2, au trait.')

st('D3',61,'Le plateau de valves',[EN],
 new=('Le plateau de valves','',['Huit vieilles valves attendent dans leurs petites cases, une pour chaque lampe réparée. « Le journal accuse mon père, dit Mlle Croft. Si une seule de ces valves est de sa main, l’incendie est sa faute… »']),
 flow=['Trouvé sur l’établi de D1.','Il faut avoir vu le dessin D2.','Réussi : c’est Mlle Croft qui propose d’ouvrir la lampe numéro 1. Bouton : « Rentrer au salon ». Il ouvre E1.'],
 rows=[('Bouton','Trier les valves','Trier les valves'),('Sans le dessin','','Il y a huit valves, et rien pour les comparer. Il vous faut un modèle.'),
  ('Consigne','Touchez une valve pour la tenir à côté du dessin, touchez-la encore pour l’écarter. Ne gardez que les siennes.','Touchez une valve pour la tenir à côté du dessin, touchez-la encore pour l’écarter. Ne gardez que celles de M. Croft.'),
  ('Boutons','Mettre de côté, La remettre, J’ai fini de trier','Mettre de côté, La remettre, J’ai fini de trier'),
  ('Erreur','Regardez mieux. Au moins une de celles que vous gardez est différente aussi.','Regardez mieux : ce que vous gardez n’est pas comme le dessin.'),
  ('Réussi','Aucune n’est de lui. Vous en pesez une dans la main : légère comme un bouton. Sous la dorure, on trouve du zinc, et un nom : Sterne & Cie. Et pas deux pareilles : on les a fait couler là où c’était le moins cher. C’est un début, pas une preuve. Il vous faut, à côté, une pièce plus vieille que l’incendie.','Aucune de ces valves n’est de M. Croft. Vous en pesez une dans la main : elle est légère comme un bouton. Sous la dorure, vous trouvez du zinc, et un minuscule poinçon : une couronne. Elles sont toutes différentes : quelqu’un les a achetées là où c’était le moins cher.'),
  ('Mlle Croft, ensuite','','« Les siennes étaient en laiton, je le sais ! dit Mlle Croft. Mais qui nous croira ? » Elle réfléchit. « La numéro 1… Personne ne l’a jamais ouverte. Rentrons ! Cette fois, c’est moi qui vous le demande. »')],
 stages=[('Pendant le tri',['M. Croft a-t-il fabriqué une seule de ces valves ?','Comparez chacune avec le dessin de 1884. Une seule différence suffit.','Aucune n’est de lui : elles ont toutes un défaut. Mettez-les toutes de côté.']),
  ('Après le tri',['Où trouver une vraie valve de M. Croft ?','M. Croft a fait une lampe avant toutes les autres, et le voleur l’a laissée à sa place.','Rentrez au salon avec Mlle Croft, et ouvrez la lampe numéro 1.'])],
 draw='Ajouter une minuscule couronne sous une valve retournée. Les huit valves restent au même endroit, chacune avec son défaut : l’énigme s’en sert.')

st('D4',75,'Le registre de commandes',[PA],
 doc=('Dernière page','',row([('1884','Un boulanger, à côté du four. Le château d’eau cache le pont.'),('Janv. 1885','Un chapelier, Orchard Street. L’horloge cache le château d’eau.'),('Oct. 1885','Une institutrice, qui lit tard. L’horloge cache le gazomètre.'),('Oct. 1885','Une vitrine, pour décorer, jamais allumée. Le gazomètre cache le pont.')]),'Vu de la porte de chacun. L’une des quatre ne passera pas la nuit.'),
 back='Jusqu’au Nouvel An 1885, j’ai coulé chaque valve moi-même. Ensuite, Sterne me les a livrées toutes faites, et bien dorées.',
 flow=['Trouvé sur le tabouret de D1.','On choisit la lampe en danger, puis on cherche sa maison sur le plan A9. On peut y retendre les fils.','Ensuite : bouton « Donner l’adresse au cocher ». 63 ouvre F1. 33, 41 et 58 : cartes rouges R16, R17, R18.'],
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
 new=('La première lampe','',['Un fiacre vous ramène au salon, au grand galop. Il faut faire vite : l’homme de l’atelier peut encore s’enfuir. « Allez-y », dit Mlle Croft, et elle regarde par la fenêtre.','Vous retirez les cinq barres. Dessous, une bague de laiton tient tout, sans une seule vis : il n’y a qu’une rainure, et un ergot d’acier.']),
 flow=['S’ouvre depuis D3, quand Mlle Croft le demande. Le tournevis a servi : il quitte le sac.','La carte garde les sept tours. Ils serviront en E3.','Ensuite : bouton « Prendre la pièce ». Il donne E2.'],
 rows=[('Bouton','Tourner la bague','Tourner la bague'),
  ('Consigne','Un ergot d’acier est pris dans la rainure. Glissez le doigt sur la bague pour la tourner et voir tout autour. Puis envoyez l’ergot à gauche ou à droite, jusqu’à la sortie.','Un ergot d’acier est pris dans la rainure. Glissez le doigt sur la bague pour la tourner et voir tout autour. Puis envoyez l’ergot à gauche ou à droite, jusqu’à la sortie.'),
  ('Erreur','La rainure s’arrête net. Un ressort renvoie l’ergot tout en haut.','La rainure s’arrête net. Un ressort renvoie l’ergot tout en haut.'),
  ('Réussi','La bague glisse avec un petit soupir d’air. Au cœur de la lampe, quelque chose de lourd brille : prenez la carte 11. La voiture attend devant la porte.','La bague glisse avec un petit soupir d’air. Au cœur de la lampe, du laiton brille. Devant la maison, le fiacre attend.'),
  ('Texte de la carte, ensuite','La bague est ôtée. Vous avez noté le chemin de l’ergot, du haut jusqu’à la sortie.','Vous avez retiré la bague, et noté le chemin de l’ergot, du haut jusqu’à la sortie.')],
 hints=['Par où l’ergot peut-il sortir ?','La rainure fait tout le tour de la bague. Partez du bas, où il n’y a qu’une sortie, et remontez.','Depuis le haut : gauche, droite, droite, gauche, droite, gauche, gauche.'],
 draw='La bague et ses rainures restent au même endroit. Garder le socle rouge.')

st('E2',11,'La première valve',[OB],
 new=('La première valve','',['La valve est en laiton massif, avec neuf encoches, trois anneaux et un trou carré. Vous la retournez. Sous le pied, il y a deux poinçons : « E. C. 1884 », et une petite couronne, avec ces mots : « Vu et approuvé, Sterne & Cie ».']),
 flow=['Trouvée dans la lampe numéro 1. Elle va dans le sac, et y reste jusqu’à la fin.','Sur D5 : ouvre E3. Sur F1 : R14.'],
 stages=[('Avant d’ouvrir la porte',['Que prouve cette valve ? Et que peut-elle ouvrir ?','Dans l’atelier, une porte n’a pas de serrure, seulement un creux à neuf encoches.','Utilisez la première valve sur la dernière porte.']),
  ('Après',['Que prouve cette valve ?','La société Sterne jure qu’elle n’a choisi aucune pièce. Regardez bien les deux poinçons.','Gardez-la pour l’homme derrière la porte : c’est une de vos deux preuves.'])],
 draw='C’est le modèle de la valve. Les poinçons, avec la petite couronne, doivent se voir quand on la retourne.')

st('E3',67,'La serrure',[EN],
 new=('La serrure','',['La valve entre sans un bruit, jusqu’aux épaules, et tourne comme une clé. De l’autre côté, une chaise grince, puis plus rien.']),
 flow=['S’ouvre avec la première valve, sur D5.','Il faut les sept tours de E1 et le dos de D2.','Ensuite : bouton « Prendre le chiffon ». Il donne E4.'],
 rows=[('Bouton','Tourner la pièce','Tourner la valve'),('Consigne','La pièce entre dans la serrure. Sept tours.','La valve entre dans la serrure. Sept tours.'),
  ('Trop tôt','Elle ouvrirait. Mais pour dire quoi ? Vous ne savez pas encore ce que viennent faire là les vieilles valves de son plateau (carte 61).','Supprimé. On n’a la première valve qu’après avoir trié le plateau.'),
  ('Erreur','Elle revient au départ d’un coup.','Elle revient au départ d’un coup.'),('Les tours de la lampe, à l’endroit','Exactement les tours de la lampe. Elle va jusqu’au bout, et revient d’un coup.','Exactement les tours de la lampe. Elle va jusqu’au bout, et revient d’un coup.'),
  ('La même erreur, encore','Exactement les tours de la lampe, et pourtant elle revient au départ. Où était-il assis, quand il a écrit cela ?','Exactement les tours de la lampe, et pourtant elle revient au départ. Où était-il assis, quand il a écrit cela ?'),
  ('Réussi','La porte s’ouvre de la largeur d’une main, et vous reprenez la valve. Il y a une chaîne. « Allez-vous-en », dit une voix. « Non. Attendez. Il reste une lampe à réparer, cette nuit, et la moitié de la rue est réveillée à cause de vous. Vous avez mon carnet. Vous savez laquelle. » Un objet lourd, dans un chiffon, passe par la fente.','La porte s’ouvre de la largeur d’une main, retenue par une chaîne. Vous reprenez la valve. « Allez-vous-en ! » dit une voix. Mlle Croft a pâli, mais elle ne dit rien. « Non… Attendez. Il reste une lampe à réparer cette nuit. Là-bas, on m’a vu, et je ne peux pas y retourner. Vous avez mon registre : vous savez laquelle. » Il vous passe un objet lourd, enveloppé dans un chiffon.')],
 hints=['Dans quel sens tourner la valve, et combien de fois ?','Lisez le dos du dessin de 1884. Ces tours, vous les avez déjà faits, sur la lampe numéro 1. Mais la chaise est de l’autre côté de la porte.','De l’autre côté, la gauche devient la droite. Tournez à droite, gauche, gauche, droite, gauche, droite, droite.'],
 draw='La valve reste au même endroit : l’énigme s’en sert.')

st('E4',16,'La dernière valve',[OB],
 new=('La dernière valve','',['Vous dépliez le chiffon. C’est une valve en laiton, avec neuf encoches, trois anneaux et un trou carré. Les traits de lime brillent encore : il l’a faite ce soir, pour une seule lampe.']),
 flow=['Donnée par la fente de la porte. Elle va dans le sac.','Sur F1 : ouvre F2.'],
 hints=['Pour quelle lampe a-t-il fait cette valve ?','La dernière page du registre donne quatre lampes. Une seule est en danger cette nuit.','C’est celle de l’institutrice, au 63. Donnez ce numéro au cocher, puis utilisez la dernière valve sur sa lampe.'],
 draw='Montrer les trois anneaux, comme en E2.')

# ---------------------------------------------------------------- F
st('F1',63,'La maison de l’institutrice',['on y essaie un outil'],
 new=('La maison de l’institutrice','',[N('L’institutrice vous ouvre tout de suite, un livre à la main. Sur la table, au milieu des cahiers, la flamme de sa lampe Croft est bien trop haute, et elle monte toujours. Mlle Croft éloigne les cahiers, et pose un seau de sable au pied de la table.'),'« On a voulu me la voler, lundi, mais je lis toute la nuit ! dit l’institutrice. Et ce soir, la clé tourne dans le vide. Je ne peux plus l’éteindre… »']),
 flow=['S’ouvre avec le numéro 63, depuis D4.','Bouton : « Essayer un objet ».','Dernière valve (E4) : ouvre F2. Première valve : R14. Tournevis : R4. Manivelle : R13.'],
 rows=[('Le 63, avant d’avoir vu le registre','Une maison étroite, endormie. Ici, on n’a jamais rien volé à personne, et vous n’avez aucune raison de frapper. Pas encore.','Une fenêtre est encore allumée : quelqu’un lit. Vous n’avez aucune raison de frapper. (Gratuit, sans carte rouge.)')],
 hints=['Pourquoi cette lampe ne s’éteint-elle plus ?','La clé commande une seule pièce, et cette pièce va céder. Un seul homme sait en faire une neuve.','Il est derrière la porte de fer de l’atelier. Il vous faut la dernière valve.'],
 stages=[('Quand on a la dernière valve',['Pour quelle lampe a-t-il limé cette valve ?','Elle ne va que dans une seule lampe.','Utilisez la dernière valve sur la lampe de l’institutrice.'])],
 draw='Ajouter un seau de sable au pied de la table.')

st('F2',79,'Juste à temps',[LI],
 new=('Juste à temps','',['La vieille valve sort en trois morceaux, puis tombe en poussière. Vous posez la neuve, et la flamme redescend, ronde et calme. « Je n’ai jamais cru ce journal ! » dit l’institutrice à Mlle Croft.','Vous courez jusqu’à la porte de fer. « C’est fait ! » dit Mlle Croft. Derrière, une chaise grince. Il écoute, maintenant.']),
 flow=['S’ouvre avec la dernière valve, sur F1.','Bouton : « Lui parler ». Il ouvre F3. On peut d’abord relire ses cartes.'],
 rows=[('Message, une seule fois','Vous avez tout ce qu’il faut. Relisez vos cartes si vous voulez. Quand vous serez prêts à lui parler, prenez la carte 70.','Vous avez tout ce qu’il faut. Relisez vos cartes si vous voulez, puis allez lui parler.')],
 hints=['Qui attend de vos nouvelles ?','Il est derrière la porte de fer. Relisez vos cartes avant de lui parler : il lui faut des preuves qui pèsent dans la main.','Allez lui parler.'],
 draw='Enlever le tournevis : il a quitté le sac. Garder la petite flamme ronde, et la vieille valve grise en trois morceaux.')

st('F3',70,'La largeur d’une main',['rapport'],
 new=('La largeur d’une main','',['« Dix ans ! dit la voix. Dix ans que Sterne montre ses papiers, et que tout le monde le croit. Gardez les vôtres ! Donnez-moi quelque chose qui pèse dans la main. »']),
 flow=['Trois questions. On répond en touchant ses cartes, puis les phrases.','Bouton : « Les glisser dans la fente ».'],
 rows=[('Question 1, deux cartes','Pas de papiers. Deux choses à peser dans la main qui, côte à côte, prouvent ce qu’a fait la maison Sterne. Lesquelles glissez-vous dans la fente ?','Deux objets, côte à côte, prouvent que la société Sterne a menti. Lesquels glissez-vous dans la fente ?'),
  ('Bonne réponse','La première valve et le plateau','La première valve et le plateau de valves'),
  ('Question 2','Les huit lampes contenaient toutes du zinc. Pourquoi aucune n’avait-elle mis le feu en dix ans ?','Les huit lampes contenaient toutes du zinc. Pourquoi aucune n’a-t-elle mis le feu en dix ans ?'),
  ('Réponse a','Ned Webb les réparait en secret depuis 1885','Ned Webb les réparait en secret depuis 1885'),
  ('Réponse b, la bonne','Elles étaient dans des maisons calmes, où le zinc met ce temps-là','Chez des particuliers, une lampe chauffe bien moins que dans une boutique'),
  ('Réponse c','Leurs propriétaires ne les allumaient presque jamais','Leurs propriétaires ne les allumaient presque jamais'),
  ('Réponse d','La société avait prévenu les propriétaires','La société avait prévenu les propriétaires'),
  ('Question 3','Qui est derrière la porte, et pourquoi n’est-il jamais venu prendre la lampe numéro 1 ?','Qui est derrière la porte, et pourquoi n’a-t-il pas pris la lampe numéro 1 ?'),
  ('Réponse a','Ned Webb : personne ne lui en a parlé','Ned Webb : personne ne lui en a parlé'),
  ('Réponse b','Elias Croft : elle était trop bien gardée','Elias Croft : elle était trop bien gardée'),
  ('Réponse c, la bonne','Elias Croft : il la savait sûre, et n’osait pas se montrer à sa fille','Elias Croft : il la savait sûre, et n’osait pas se montrer à sa fille'),
  ('Réponse d','Ned Webb : il la savait sûre, et n’osait pas se montrer à Mlle Croft','Ned Webb : il la savait sûre, et n’osait pas se montrer à Mlle Croft'),
  ('Erreur, un papier','','Le papier revient aussitôt par la fente. « J’ai dit : pas de papiers ! »'),
  ('Erreur, une seule des deux pièces','','Il pèse les deux objets, longtemps. « Celui-ci, oui… Mais l’autre ne prouve rien. »'),
  ('Erreur, d’autres objets','','Il pèse les deux objets, et vous les rend. « Et alors ? »'),
  ('Erreur, question 2','','« Non, dit la voix. Sterne n’a prévenu personne. On allumait bien ces lampes, et jusqu’au printemps, personne n’y a touché. »'),
  ('Erreur, question 3','','Un long silence. Vous n’avez pas encore compris qui vous écoute.'),
  ('Erreur, question 3, mais le bon nom','','« Vous savez qui je suis, dit la voix. Mais vous n’avez pas compris pourquoi. »')],
 hints=['L’homme derrière la porte sait ce qu’il a dessiné. Que ne sait-il pas ?','Il faut deux objets, côte à côte : la pièce qui était dans les lampes, et celle qui aurait dû y être. Retournez-les.','Donnez-lui le plateau de valves et la première valve : elles portent la même couronne, celle de Sterne. Le zinc tient plus longtemps dans une maison calme. Et l’homme derrière la porte est M. Croft : il savait la numéro 1 sûre, mais n’osait pas se montrer à sa fille.'],
 draw='Rien à changer : la même porte qu’en D5, à peine ouverte, avec la chaîne.')

st('F4',71,'La fin',['fin'],
 flow=['S’affiche quand le rapport est juste.','Dernière image : le salon, et la lampe numéro 1 près de la fenêtre.'],
 end=['Vous glissez les deux objets dans la fente. Pendant un long moment, il ne se passe rien. Puis vous entendez le petit bruit d’une valve en laiton que l’on retourne, encore et encore. « La même couronne… dit la voix. Celle de Sterne ! Et ils avaient approuvé la mienne. Elle est revenue de leur bureau le jour où je t’ai donné la lampe, Ada. J’étais si fier que je n’ai même pas regardé sous le pied. »',
  'La chaîne tombe. « Dix ans, papa ! dit Mlle Croft. Tu aurais pu frapper. » Il avait disparu pour qu’on la laisse tranquille. La nuit dernière, il n’a pas osé la réveiller, mais il a laissé dans sa lampe de quoi le retrouver. Et le tournevis, il l’a oublié exprès. Ce soir, quand il l’a vue descendre l’escalier, il a eu peur, et il s’est enfermé.',
  'Au printemps, Elias Croft a ouvert une de ses vieilles lampes. Sterne lui avait promis du laiton. Sous la dorure, il a trouvé du zinc, gris et mince comme du papier, et il a compté les années sur ses doigts. Alors il est sorti, nuit après nuit, remettre une vraie valve dans chaque lampe. Ned Webb, qui n’a jamais cessé de le croire, a loué la boutique, monté la garde à sa fenêtre, apporté la soupe, et gardé la lettre que M. Croft n’osait pas poster.',
  'Le lendemain, le journal imprime deux valves en première page, côte à côte. M. Sterne quitte Londres si vite qu’il en oublie son chapeau.',
  'Ce soir-là, près de la fenêtre du salon, un père et sa fille allument la lampe numéro 1, et Ned Webb apporte trois bols. C’est une bien vieille lampe, et elle donne une lumière merveilleuse.'],
 draw='La lampe numéro 1 doit être allumée, et on doit voir son socle rouge : c’est la dernière phrase de l’histoire.')

# ---------------------------------------------------------------- red cards: id, try, old card or None, picture, old text, new text
R=[
('R1','Tournevis sur un papier (B1, B7, C2, C3)',22,'k22','Un trou dans le papier',None,'Un tournevis, sur du papier ? Maintenant, il y a un trou dedans. Ce n’est pas le bon outil.'),
('R2','Tournevis sur l’enseigne (B3)',None,'k28','Pas une vis','Pas une vis sur l’enseigne : il a mis des chevilles. Et le trou carré ne veut pas d’une lame.','L’enseigne tient par des chevilles de bois : il n’y a pas une seule vis. Et le trou carré ne veut pas d’une lame.'),
('R3','Tournevis sur la dernière porte (D5)',None,'k56','Des rivets','','La porte tient par des rivets, et il n’y a pas une seule vis. De l’autre côté, vous entendez une chaise qui recule un peu.'),
('R4','Tournevis sur la lampe de l’institutrice (F1)',None,'k63','Pas les mains vides','','Vous pourriez ouvrir cette lampe. Mais vous n’avez rien pour remplacer la vieille valve, et la flamme monte toujours.'),
('R5','Vitre rouge sur la lampe réparée (A5)',None,'k21','Une lampe rouge','À travers la vitre rouge, la lampe 38 est une lampe rouge. Les barres de laiton ne bougent pas pour une couleur.','À travers la vitre rouge, la lampe 38 est une lampe rouge. Il en faut plus pour faire bouger des barres de laiton.'),
('R6','Vitre rouge sur la lampe numéro 1 (A8)',None,'k34','Regarder, seulement','« Regarder, vous pouvez », dit Mlle Croft, les yeux sur vos mains. Vous regardez. C’est une lampe, en rouge.','« Vous pouvez regarder, mais pas toucher », dit Mlle Croft. À travers la vitre, sa lampe devient toute rouge, et rien d’autre ne change.'),
('R7','Vitre rouge ou bleue sur l’enseigne (B3)',None,'k28','Une autre couleur','Vous regardez l’enseigne à travers la vitre rouge. Bois rouge, poussière rouge, et toujours le même trou carré. / À travers la vitre bleue, l’enseigne n’a pas tourné d’un pouce.','À travers la vitre, le bois change de couleur, et la poussière aussi. Mais l’enseigne n’a pas tourné d’un pouce.'),
('R8','Vitre rouge ou bleue sur la bande, la lettre ou le plan (B1, B7, C3)',None,'k17','Rien ne disparaît','','À travers la vitre, le papier change de couleur, mais rien ne disparaît. Ce n’est pas le bon papier.'),
('R9','Vitre bleue sur la lampe numéro 1 (A8)',42,'k42','La lampe en bleu','Vous regardez la lampe de Mlle Croft à travers la vitre bleue. C’est une lampe bleue. Rien de plus.','À travers la vitre, la lampe numéro 1 devient toute bleue. Elle a l’air d’avoir froid, et c’est tout.'),
('R10','Manivelle sur la lampe numéro 1 (A8)',30,'k30','Trop fort','Une manivelle, sur une lampe ? Le verre fait un petit crac. Vous remettez tout en place, l’air de rien. / Une manivelle, sur une lampe. Mlle Croft vous la prend sans un mot, et vous la rend quand vous vous êtes excusés.','Vous essayez la manivelle sur la lampe, et le verre fait un petit crac. Mlle Croft vous la prend sans un mot, et vous la rend quand vous vous êtes excusés.'),
('R11','Manivelle sur un papier (B7, C2, C3)',None,'dk35','Un papier froissé','','La manivelle froisse un peu le papier. Mlle Croft le lisse du plat de la main, et vous regarde de travers.'),
('R12','Manivelle sur la dernière porte (D5)',None,'k56','Dans le vide','Vous essayez la manivelle dans le creux. Elle tourne, et rien n’accroche. Le creux a neuf encoches.','La manivelle tourne dans le creux, mais rien n’accroche. Le creux a neuf encoches.'),
('R13','Manivelle sur la lampe de l’institutrice (F1)',None,'k63','Ce n’est pas une pendule','','« C’est une lampe, pas une pendule ! » dit l’institutrice. La flamme monte toujours.'),
('R14','Première valve sur la lampe de l’institutrice (F1)',74,'k11','Pas celle-ci',None,'La première valve refuse d’entrer. C’était un modèle, et elle est trop large d’un cheveu pour cette lampe-là.'),
('R15','Un numéro qui ne mène à rien (57, ou un autre)',57,'k57','La mauvaise maison',None,'Un monsieur très endormi vous ouvre, en très longue chemise de nuit. Il ne voit pas du tout de quoi vous parlez.'),
('R16','Le 33, depuis D4',33,'k33','Une lampe pour décorer',None,'La lampe est dans la vitrine, astiquée comme une pomme, et aussi froide que la vitre. Personne n’en a jamais approché une allumette. Elle peut attendre.'),
('R17','Le 41, depuis D4',41,'k41','La lampe du boulanger',None,'La lampe est à côté du four depuis onze ans, et elle brûle comme au premier jour. Le boulanger vous donne un petit pain chaud, et un drôle de regard : il est quatre heures du matin.'),
('R18','Le 58, depuis D4',58,'k58','Orchard Street',None,'Un dentiste est installé ici depuis 1886. Les voisins racontent encore l’incendie de la chapellerie, avec un peu plus de chapeaux chaque année.'),
('R19','Le 73, depuis C3',73,'k74','Un entrepôt vide',None,'Le voleur a bien travaillé dans cet entrepôt, une nuit. Il n’y reste qu’une brique tiède et beaucoup de courants d’air.'),
('R20','Une autre porte que la 72, depuis C5',None,'k56','La mauvaise cave','','Vous trouvez du charbon, un vélo sans roues, et encore du charbon. Ce n’est pas la bonne cave.'),
('R21','Une des huit maisons du plan, depuis C3 ou D4',None,'k57','Déjà raconté','','Ici, on a déjà tout raconté à Mlle Croft. La lampe est à sa place, et tout le monde voudrait dormir.'),
('R22','Tout autre essai sans rapport',None,'k5','Rien ne bouge','','Vous essayez, pour voir. Il ne se passe rien.'),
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
