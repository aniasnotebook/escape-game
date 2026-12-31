/* The practice case. "guide" watches what the players do and says what to touch next:
   it returns [what to point at (CSS), text], or nothing. g holds what has been tried already. */
STORIES.p={
 poster:{bg:'#e9a23b',ink:'#1c130a',at:'35% 42%'},tagline:['He left you a trunk. Now open it.','Il vous a légué une malle. À vous de l’ouvrir.'],
 name:['The attic trunk','La malle du grenier'],when:['First time? Start here','Première fois ? Par ici'],
 pitch:['An old detective left you a trunk. Open it, and learn how to play on the way.','Un vieux détective vous a légué une malle. Ouvrez-la, et apprenez à jouer en chemin.'],
 theme:{e:'#b9792c',d:'#3b2619',d2:'#573a26'},back:'bp',table:'zp',cover:'p1',ink:'#e0a63a',glass:['Red filter','Filtre rouge'],lens:'red',bagName:['The detective’s bag','Le sac du détective'],
 bag:{img:()=>'pbag',items:[{lens:1,tag:'lens',name:['Red filter','Filtre rouge']}]},
 found:{11:[3,8]},
 cards:{
 1:{t:'start',img:'p1',n:['The attic trunk','La malle du grenier'],x:['Your uncle, the old detective, wrote on the lid: “To whoever climbs up here with a lamp and a good pair of eyes: this trunk is yours, if you can open it.” Press Start.','Votre oncle, le vieux détective, a écrit sur le couvercle : « À qui montera ici avec une lampe et de bons yeux : cette malle est à vous, si vous savez l’ouvrir. » Appuyez sur Départ.']},
 10:{t:'place',img:'p10',n:['The attic','Le grenier'],out:[1],x:['Dust, an armchair, a great many books, and the famous trunk. Somebody has dropped something on the rug.','De la poussière, un fauteuil, beaucoup de livres, et la fameuse malle. Quelqu’un a laissé tomber quelque chose sur le tapis.'],tags:[8],hid:[3],
  h:[['Look at the rug.','A small pale number is hidden beside the key.','Take card 8, the trunk, and card 3, the key.'],['Regardez le tapis.','Un petit numéro pâle est caché près de la clé.','Prenez la carte 8, la malle, et la carte 3, la clé.']]},
 8:{t:'use',img:'p8',need:[10],n:['The trunk','La malle'],x:['Eleven cities, one lock. It needs a key.','Onze villes, une serrure. Il lui faut une clé.'],
  h:[['A blue square is a place where an object can be used.','You need a key, in the attic.','3 + 8 = 11. Take card 11.'],['Un carré bleu est un endroit où utiliser un objet.','Il vous faut une clé, dans le grenier.','3 + 8 = 11. Prenez la carte 11.']]},
 3:{t:'obj',img:'p3',need:[10],n:['A golden key','Une clé dorée'],x:['Cold, rather heavy, and very well polished.','Froide, un peu lourde, et très bien astiquée.'],
  h:[['A gold circle is an object. Where could it be used?','Add its number to the number of the trunk.','3 + 8 = 11. Take card 11.'],['Un rond doré est un objet. Où l’utiliser ?','Ajoutez son numéro à celui de la malle.','3 + 8 = 11. Prenez la carte 11.']]},
 11:{t:'place',img:'p11',need:[3,8],out:[3,8],bag:1,n:['Inside the trunk','Dans la malle'],x:['A letter, a small chest, and a red filter. The filter goes straight into your bag.','Une lettre, un petit coffre, et un filtre rouge. Le filtre file droit dans votre sac.'],tags:[15,20],
  h:[['Two numbers are waiting in the picture.','The letter and the small chest go together.','Take cards 15 and 20.'],['Deux numéros attendent dans l’image.','La lettre et le petit coffre vont ensemble.','Prenez les cartes 15 et 20.']]},
 15:{t:'doc',img:'dp15',cls:'bill',need:[11],n:['The letter','La lettre'],doc:['<h3>My dear successor</h3><p>I spilt my red ink, but a detective is never stopped by a stain.</p><div class="ed">The number of my chest<b>4 1 7 2</b><i class="redx"></i></div><p class="cta">Or is it? The back of the chest has the last word.</p>','<h3>Cher successeur</h3><p>J’ai renversé mon encre rouge, mais une tache n’arrête pas un détective.</p><div class="ed">Le numéro de mon coffre<b>4 1 7 2</b><i class="redx"></i></div><p class="cta">Vraiment ? Le dos du coffre a le dernier mot.</p>'],
  h:[['Red ink hides something.','Slide the red filter over the stain.','Under the ink: 4 1 7 2.'],['L’encre rouge cache quelque chose.','Promenez le filtre rouge sur la tache.','Sous l’encre : 4 1 7 2.']]},
 20:{t:'gear',act:['Turn the wheels','Tourner les molettes'],img:'p20',need:[11],n:['The small chest','Le petit coffre'],x:['Four wheels, and not a scratch on them. Somebody took good care of it.','Quatre molettes, sans une rayure. Quelqu’un en a pris grand soin.'],back:['I always read from right to left.','Je lis toujours de droite à gauche.'],mach:{k:'code',a:'2714',win:['Click! A spring lifts the lid.','Clic ! Un ressort soulève le couvercle.'],go:70},
  h:[['The letter gives four figures. The back of this card tells you how to read them.','4 1 7 2, read from right to left.','The code is 2714.'],['La lettre donne quatre chiffres. Le dos de cette carte dit comment les lire.','4 1 7 2, lu de droite à gauche.','Le code est 2714.']]},
 30:{t:'no',img:'p30',n:['A broken key','Une clé cassée'],x:['Crack. That was not the right idea. In a real case, three of these in a short time cost you a minute.','Crac. Mauvaise idée. Dans une vraie enquête, trois cartes comme celle-ci en peu de temps coûtent une minute.']},
 70:{t:'end',img:'p70',need:['done20'],out:[],n:['The badge','L’insigne'],x:['His badge. It is yours now. There is just one question left.','Son insigne. Il est à vous. Il ne reste qu’une question.'],
  h:[['Who does the badge belong to now?','Look around the table.','You.'],['À qui est l’insigne, désormais ?','Regardez autour de la table.','À vous.']],
  q:[{q:['Who is the detective now?','Qui est le détective, maintenant ?'],o:[['The armchair','Le fauteuil'],['Nobody: the uncle has retired','Personne : l’oncle a pris sa retraite'],['All of us','Nous tous']],a:2}],
  /* said only to those who had the guide */cut:[': there, nobody will tell you what to touch',' : là, personne ne vous dira quoi toucher'],
  end:['On the back of the badge, a few words in his hand: “I always worked better with company.” You know everything you need. And if one day a card shows no number at all, read it again: the number is in the words, in a sum, or in a machine. And touch the drawings: not everything you can pick up wears a number. Three real cases are waiting: there, nobody will tell you what to touch.','Au dos de l’insigne, quelques mots de sa main : « J’ai toujours mieux travaillé en compagnie. » Vous savez tout. Et si un jour une carte ne montre aucun numéro, relisez-la : il est dans les mots, dans un calcul, ou dans une machine. Et touchez les dessins : tout ce qui se ramasse ne porte pas un numéro. Trois vraies enquêtes vous attendent : là, personne ne vous dira quoi toucher.']}},
 /* without the guide: one push in the right direction, never the answer */
 nudge(s){const has=n=>s.seen.includes(n);
  if(!has(8))return['Look at the picture on card 10. A number drawn in it is another card, and you can touch it.','Regardez l’image de la carte 10. Un numéro dessiné dedans est une autre carte, et vous pouvez le toucher.'];
  if(!has(3))return['Somebody dropped something on the rug of card 10. Go closer: pinch, double tap or turn the mouse wheel.','Quelqu’un a laissé tomber quelque chose sur le tapis de la carte 10. Approchez-vous : pincez, touchez deux fois ou tournez la molette de la souris.'];
  if(!has(11))return['One card has a gold circle: it is an object. Another has a blue square: it is a place to use one. Numbers can be added together, and the Deck button gives you a card.','Une carte porte un rond doré : c’est un objet. Une autre porte un carré bleu : c’est un endroit où l’utiliser. Les numéros s’additionnent, et le bouton Cartes vous donne une carte.'];
  if(!has(15)||!has(20))return['You have not taken everything out of the trunk yet. Look at card 11 again.','Vous n’avez pas encore tout sorti de la malle. Regardez encore la carte 11.'];
  if(!s.done.includes(20))return['The letter hides something, and so does the chest. Think of what is in your bag, and remember that a card has two sides.','La lettre cache quelque chose, et le coffre aussi. Pensez à ce que contient votre sac, et souvenez-vous qu’une carte a deux côtés.'];
  return['There is one card left to take, and one question to answer.','Il vous reste une carte à prendre, et une question à laquelle répondre.']},
 guide(s,V,D,g){const has=n=>s.seen.includes(n),x='.view .x',act=a=>`#ov [data-act="${a}"]`,dock=a=>`.dock [data-act="${a}"]`,slot=n=>`.slot[data-card="${n}"]`;
  if(D){
   if(D.k=='end')return;
   if(D.k=='quiz')return['.quiz fieldset',['Choose your answer, then press Accuse. In some cases you also show two cards as proof.','Choisissez votre réponse, puis Accuser. Dans certaines enquêtes, vous montrez aussi deux cartes comme preuves.']];
   if(D.k=='bag'){g.bag=1;return['.dlg .x',['Here is what you own. Objects with a number are added to a blue square. Close the bag with the cross.','Voici ce que vous possédez. Un objet avec un numéro s’ajoute à un carré bleu. Fermez le sac avec la croix.']]}
   if(D.k=='notes'){g.notes=1;return['.dlg .x',['Handy when you stop and come back another day. Close it.','Pratique quand on reprend un autre jour. Fermez.']]}
   if(D.k=='hint'&&D.n==20){if(!D.l)return['[data-lv="1"]',['Two hints, then the solution. They cost no time, only a little of your score at the end. Try the first one.','Deux indices, puis la solution. Ils ne coûtent pas de temps, seulement un peu de votre score à la fin. Essayez le premier.']];g.hint=1;return['.dlg .x',['Every card has its hints. The Hint button opens them for any card. Close.','Chaque carte a ses indices. Le bouton Indice les ouvre pour n’importe quelle carte. Fermez.']]}
   if(D.k=='mach')return['.wheels',['Your turn! Set the four wheels with the arrows, then press Open. The letter gives the figures, the back of the card tells how to read them.','À vous ! Réglez les quatre molettes avec les flèches, puis Ouvrir. La lettre donne les chiffres, le dos de la carte dit comment les lire.']];
   if(D.k=='deck')return has(11)?null:['.dlg [data-peek="11"]',['The cards still to be found, face down. Take number 11, or type it.','Les cartes encore à découvrir, face cachée. Prenez le numéro 11, ou tapez-le.']];
   if(D.k=='grp'){const b='#ov [data-act="closeD"]';if(D.fresh)return['.gname',['Give the group a name if you like, for example “The lock”. Then press Okay.','Donnez un nom au groupe si vous voulez, par exemple « La serrure ». Puis touchez D’accord.']];g.opened=1;return['.fam- [data-gc="20"]',['The cards of the group, side by side. Open the chest: its arrows go from one card of the group to the other.','Les cartes du groupe, côte à côte. Ouvrez le coffre : ses flèches passent d’une carte du groupe à l’autre.']]}
   if(D.go)return['[data-act=goto]',['A machine that is solved often gives you the next card.','Une machine résolue donne souvent la carte suivante.']];
   return}
  if(V){const n=V.n;
   if(n==1)return[act('begin'),['This is a card. Touch the button to begin.','Voici une carte. Touchez le bouton pour commencer.']];
   if(V.peek)return[act('reveal'),n==11?(has(3)&&has(8)?['3 + 8 = 11. Turn it over!','3 + 8 = 11. Retournez-la !']:['Not yet: put it back. First find two cards to add together.','Pas encore : remettez-la. Trouvez d’abord deux cartes à additionner.']):['Are you sure? Three wrong cards in a short time cost a minute. You can put it back.','En êtes-vous sûrs ? Trois mauvaises cartes en peu de temps coûtent une minute. Vous pouvez la remettre.']];
   if(n==30)return[act('closeV'),['A trap card. Here it costs nothing.','Une carte piège. Ici, elle ne coûte rien.']];
   if(n==10){
    if(!has(8))return['#big [data-tag="8"]',['A number in the picture is another card. Touch 8.','Un numéro dans l’image est une autre carte. Touchez 8.']];
    if(!g.nav)return[act('next'),['These arrows go from card to card without closing. Try one.','Ces flèches passent d’une carte à l’autre sans fermer. Essayez.']];
    if(V.near)g.zoom=1;
    if(!has(3))return g.zoom?['#big [data-tag="3"]',['A small pale number: a hidden card. Touch it.','Un petit numéro pâle : une carte cachée. Touchez-le.']]:['#big [data-tag="3"]',['Something is lying on the rug. Pinch, double tap or turn the mouse wheel to go closer; a small pale number shows. Touch it.','Quelque chose est posé sur le tapis. Pincez, touchez deux fois ou tournez la molette de la souris pour vous approcher ; un petit numéro pâle apparaît. Touchez-le.'],1]}
   if(n==8&&g.tab&&!g.nav2&&!has(3)){g.nav=1;return[act('prev'),['And back to card 10.','Et retour à la carte 10.']]}
   if(n==3&&!has(11))return[x,['A gold circle is an object. A blue square, like the trunk, is a place to use one. Add them: 3 + 8. Close this card.','Un rond doré est un objet. Un carré bleu, comme la malle, est un endroit où l’utiliser. Additionnez : 3 + 8. Fermez la carte.']];
   if(n==11){if(!has(15))return['#big [data-tag="15"]',['The crossed-out cards 3 and 8 are finished with: they go to the discard. Now take the letter, 15.','Les cartes barrées, 3 et 8, ne servent plus : elles vont à la défausse. Prenez la lettre, 15.']];if(!has(20))return['#big [data-tag="20"]',['Now the small chest: 20.','Maintenant le petit coffre : 20.']]}
   if(n==15&&V.flip)return[act('flip'),['Nothing here. Turn the card again.','Rien ici. Retournez la carte.']];
   if(n==15&&!g.slid){if(!V.lens)return[act('lens'),['A new button: your red filter. Touch it.','Un nouveau bouton : votre filtre rouge. Touchez-le.']];
    if(Math.hypot(V.lens.x-50,(V.lens.y-42)*1.6)<20){g.slid=1;return[x,['There, under the ink. Remember it, and close the card.','Voilà, sous l’encre. Retenez-le, et fermez la carte.']]}return['#rim',['Drag the filter over the red ink.','Faites glisser le filtre sur l’encre rouge.']]}
   if(n==15)return[x,['Remember the four figures, then touch the cross to close the card.','Retenez les quatre chiffres, puis touchez la croix pour fermer la carte.']];
   if(n==20&&!s.done.includes(20)&&!g.opened&&!g.flip&&!V.flip)return[x,['A chest with a code. Before you try it, close the card: the floor has a few things to show you.','Un coffre à code. Avant de l’essayer, fermez la carte : le plancher a deux ou trois choses à vous montrer.']];
   if(n==20&&!s.done.includes(20)){if(V.flip){g.flip=1;return[act('flip'),['Read it, then turn the card again.','Lisez, puis retournez la carte.']]}
    if(!g.flip)return[act('flip'),['The green cog means a machine. But first look at the back: some cards have a word there.','L’engrenage vert signale une machine. Mais regardez d’abord le dos : certaines cartes y cachent un mot.']];
    if(!g.hint)return[act('hintN'),['Stuck? The hints are here. Try them once.','Coincés ? Les indices sont ici. Essayez une fois.']];
    return[act('openM'),['Ready? Use the machine.','Prêts ? Utilisez la machine.']]}
   if(n==70)return[act('quiz'),['This one ends with a question: give your answer.','Celle-ci finit par une question : donnez votre réponse.']];
   return[x,['Close the card with the cross to go back to the table.','Fermez la carte avec la croix pour revenir à la table.']]}
  g.tab=1;
  if(!has(3))return[slot(10),['This is your table. Your cards stay here. Touch one to open it: card 10.','Voici votre table. Vos cartes y restent. Touchez-en une pour l’ouvrir : la carte 10.']];
  if(!has(11)&&!s.fl&&!Object.keys(s.pos||{}).length&&!g.drag)return[slot(8),['Drag this card somewhere else: the table is yours.','Faites glisser cette carte ailleurs : la table est à vous.']];g.drag=1;
  if(!has(11))return[dock('deck'),['3 + 8 = 11. Ask for card 11.','3 + 8 = 11. Demandez la carte 11.']];
  if(!has(15))return[slot(11),['Open card 11 again.','Rouvrez la carte 11.']];
  if(!g.slid)return[slot(15),['Open the letter again.','Rouvrez la lettre.']];
  if(!g.bag)return['.hud [data-act=bag]',['A dot on a button means something new. Open your bag.','Un point sur un bouton annonce une nouveauté. Ouvrez votre sac.']];
  if(!g.notes&&s.btn.includes('notes'))return[dock('notes'),['The notebook remembers every card and every find, in order. Have a look.','Le carnet retient chaque carte et chaque trouvaille, dans l’ordre. Jetez un œil.']];
  if(!has(20))return[slot(11),['Something else was waiting in the trunk. Open card 11.','Autre chose attendait dans la malle. Ouvrez la carte 11.']];
  /* the open floor: slide, zoom, an arrow, everything back, then a group */
  if(!s.done.includes(20)&&!g.opened){g.floor=1;const f=s.fl,mouse=matchMedia('(pointer:fine)').matches,see=q=>document.querySelector(q),G=f&&f.g.find(q=>q.c.includes(20));
   if(!g.pan){if(f&&!f.auto){g.pan=1;g.k0=f.cam[2]}else return['.table',['The floor has no edges. Drag it, beside the cards, to move around.','Le plancher n’a pas de bords. Faites-le glisser, à côté des cartes, pour vous déplacer.']]}
   if(!g.zoomed){if(f&&f.cam[2]>g.k0*1.15&&see('.far-')){g.zoomed=1;s.flew=0}else return['.table',mouse?['Now go closer: turn the mouse wheel, or press +, until a card leaves the screen.','Approchez-vous : tournez la molette, ou touchez +, jusqu’à ce qu’une carte sorte de l’écran.']:['Now go closer: spread two fingers until a card leaves the screen.','Approchez-vous : écartez deux doigts jusqu’à ce qu’une carte sorte de l’écran.']]}
   if(!g.flew){if(s.flew||!see('.far-'))g.flew=1;else return['.far-',['Some cards are out of sight. This arrow says how many, and where. Touch it to go there.','Des cartes sont hors de vue. Cette flèche dit combien, et où. Touchez-la pour y aller.']]}
   if(!g.all){if(!f||f.auto)g.all=1;else return['.alls',['See all brings every card back on the screen.','« Tout voir » ramène toutes les cartes à l’écran.']]}
   if(!G){if(!see('.table.picking'))return['.grpb',['You can put cards together yourselves. Here, the letter and the chest. Touch Group.','Vous pouvez réunir des cartes vous-mêmes. Ici, la lettre et le coffre. Touchez Grouper.']];
    for(const n of[15,20])if(!see(slot(n)+'.sel-'))return[slot(n),n==15?['Touch the letter.','Touchez la lettre.']:['And the chest.','Et le coffre.']];
    return['.yes-',['Press Group to put them together.','Touchez Grouper pour les réunir.']]}
   return[`.gn-[data-grp="${G.id}"]`,['Drag the frame, and the whole group moves. Drag a card in or out to change it. Now touch its name to open it.','Glissez le cadre, et tout le groupe se déplace. Glissez une carte dedans ou dehors pour le modifier. Touchez maintenant son nom pour l’ouvrir.']]}
  if(!s.done.includes(20))return[slot(20),['Back to the chest, card 20.','Retour au coffre, carte 20.']];
  if(!has(70))return;return s.end?null:[slot(70),['Open card 70 to finish.','Ouvrez la carte 70 pour finir.']]}
};
