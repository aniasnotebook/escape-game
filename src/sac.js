/* A trial, on the manor only: objects live in a bag and are shown to people, sentences are confronted, a key opens its door. No sum left. */
{const M=STORIES.m,c=M.cards,F=(a,f)=>[a[0],a[1]].map((h,i)=>i?h.map(f):h);
 M.sac={tile:{2:[50,34,1.12,'Cuillère'],4:[52,57,1.12,'Menu'],5:[48,28,1.75,'Écrin'],7:[50,53,1.2,'Enveloppe'],8:[50,53,1.1,'Télégrammes']},
  what:{2:'la cuillère',4:'le menu',5:'l’écrin',7:'l’enveloppe',8:'les télégrammes'},to:{20:'au docteur',30:'à Mlle Duvernay',40:'au major',50:'à Mme Rousseau',60:'à maître Corbel',80:'à la baronne'},
  show:{'4,20':24,'7,50':57,'5,60':65,'2,40':42,'8,60':68},pairs:{'33,56':89,'34,59':93,'38,58':96,'32,66':98},keys:{3:75,6:78,7:79,9:81},
  proof:{'5,60':{k:2,a:[16,19],ask:'« Un écrin vide… Et pourquoi me le montrer à moi, je vous prie ? » <i>Maître Corbel attend votre explication.</i>',q:'Quelles sont les deux cartes qui lui répondent ?',
    no:(v,s)=>v.includes(16)&&!s.done.includes(16)?'« Votre plan de table est plein de chaises vides. Revenez quand il sera fini. »':v.includes(19)?'« Le docteur a répété son voisin de droite, soit. Et qui était-ce, d’après vous ? »':v.includes(16)?'« J’étais assis là, en effet. Et alors ? »':'<i>Il lit sans se presser.</i> « Je ne vois pas le rapport. »'},
   '8,60':{k:1,a:[77],ask:'« Trois télégrammes. N’importe qui a pu les apporter ! » <i>Il se lève déjà.</i>',q:'Que posez-vous à côté des télégrammes pour le retenir ?',
    no:v=>v.includes(60)?'« On me reproche ma façon de parler, maintenant ? Tous les notaires disent « à savoir ». »':'<i>Il y jette un œil, et reprend sa mallette.</i> « Je ne vois pas le rapport. »'}},
  wait:{'5,60':'« Un écrin vide… Et pourquoi me le montrer à moi, je vous prie ? »<br><i>Maître Corbel attend une explication, et vous ne l’avez pas encore.</i>','8,60':'« Trois télégrammes. N’importe qui a pu les apporter ! »<br><i>Il vous manque encore de quoi le retenir.</i>','2,40':'<i>Le major reconnaît la cuillère, et rougit.</i> « Demandez-moi autre chose, je vous prie. »<br><i>Tant qu’il cache ce qu’il a fait ce soir, il ne dira rien.</i>'},
  more:{'7,40':'« Je ne lis jamais le courrier des autres. » <i>Le major vous rend l’enveloppe bien vite.</i>'}};
 M.sac.off=new Set([...Object.values(M.sac.show),...Object.values(M.sac.pairs),...Object.values(M.sac.keys),25,35,45,64,82,85,87,74]);
 c[5].need=[10];for(const n in c){const k=c[n];if(k.h){k.h0=k.h;k.h=F(k.h,t=>t.replace(/72 \+ 9 = 81\. Prenez la carte 81\./,'prenez-la.').replace(/(\d\d) \+ (\d\d) = \d\d\. Prenez la carte \d\d\./g,(_,a,b)=>M.says[a]?`Confrontez les phrases ${a} et ${b}.`:_).replace(/ ?: \d \+ \d\d = \d\d\. Prenez la carte \d\d\./g,'.').replace(/ ?: \d \+ \d\d = \d\d\./g,'.').replace('Ensuite.','Montrez-lui ensuite les télégrammes.').replace(/, avec la phrase 56 de la carte 98 : Confrontez les phrases 33 et 56\./,' : confrontez-la à la phrase 56, carte 98.').replace(/\s: Confrontez/g,' : confrontez').replace('se contredisent : confrontez les phrases 58 et 38.','se contredisent : confrontez-les.'))}}
 c[14].lay=[c[14].lay[0],'<h4>Règle du jeu</h4><h6>Comment faire parler les invités</h6><h5>1. Montrez un objet</h5><p>Fouillez les pièces : ce que vous y trouvez va dans votre sac. Allez ensuite voir un invité, et montrez-lui un objet.</p><div class="ex"><p>Montrez tout à tout le monde, si vous voulez : cela ne coûte rien. Le bon invité, lui, aura quelque chose à cacher.</p></div><h5>2. Relevez une contradiction</h5><p>Certaines phrases portent un numéro rouge. Touchez-le, puis choisissez la phrase qui ne peut pas être vraie en même temps.</p><div class="ex"><p>Exemple :</p><p><i class="sn">11</i>Anne : « Je n’ai pas quitté la cuisine. »</p><p><i class="sn">12</i>Paul : « J’ai vu Anne au jardin. »</p></div><p>Trois erreurs en deux minutes vous font perdre une minute. Le Carnet garde les phrases numérotées.</p><p class="maxime">Un menteur n’est pas toujours un voleur.</p>'];
 const r=RULES[1].find(x=>x[0]=='Additionner');r[0]='Le sac';r[1]='Fouillez les pièces : ce que vous trouvez va dans votre sac. Ouvrez-le, ou allez voir un invité, pour lui montrer un objet.';
 for(const k in STORIES)if(k!='m')delete STORIES[k]}
const SC=()=>G.at&&st().sac,onFloor=(s=S())=>SC()?s.table.filter(n=>C(n).t!='obj'):s.table,inBag=(s=S())=>SC()?s.seen.filter(n=>C(n).t=='obj'):[];
/* an object has done its work once the one person it concerns has answered: it stays in the bag, ticked, and can only be read */
const answer=n=>+Object.entries(SC().show).find(([k])=>k.split(',')[0]==n)[1],used=n=>S().seen.includes(answer(n)),toShow=()=>inBag().filter(n=>!used(n));
/* a room fills the screen and is searched. crop: how much of the picture's height is shown; fx: where to look first; z: places that answer a tap [x,y,w,h in %, an object or a word] */
const ROOMS={10:{crop:.68,fx:50,p:{14:[61,15.5],16:[49.5,22.5],30:[37,30],40:[63,30],20:[29,37],80:[50,37],60:[71,37]},z:[[49.5,10.8,20,10,5],[77,56,30,19,4],[25,51.5,32,16,'Une assiette cassée. Personne ne l’a ramassée.'],[95,12,14,24,'Il fait nuit noire dehors.']]},
 36:{crop:.68,fx:50,z:[[33,21,50,17,'Des pots bien alignés, sur deux étagères.'],[50,54,20,18,'Un tabouret. Rien dessous.'],[76,43,14,22,'Un balai. Le sol est impeccable.']]},
 81:{crop:.92,fx:52,z:[[49,56.5,36,13,2],[84,55,26,20,'La boîte à couture de Lucie. Elle est vide.'],[13,32,24,30,'Une petite fenêtre, et la lune.']]},
 57:{crop:.88,fx:55,z:[[49,30,34,24,8],[70,18,18,24,'Un torchon propre.'],[87,68,26,18,'Du linge plié. Rien entre les plis.'],[8,52,16,50,'Un balai.']]},
 24:{crop:.76,fx:48,z:[[70,44,42,26,'La loupe du docteur.'],[85,22,16,16,'Un verre d’eau.']]},
 42:{crop:.8,fx:55,z:[[66,33,42,18,'La casquette du major.'],[79,50,18,14,'La cuillère de Lucie.']]},
 65:{crop:.9,fx:50,z:[[50,26,30,12,'L’écrin de l’Étoile, refermé.'],[79,26,16,14,'Une pendule.'],[21,25,16,14,'Un petit tableau du manoir.'],[50,62,40,28,'Un bon feu.']]},
 68:{crop:.6,fx:60,z:[[66,25,56,32,'La mallette de maître Corbel.']]},
 98:{crop:.85,fx:50,z:[]},89:{crop:.92,fx:50,z:[]},93:{crop:.68,fx:50,z:[]},77:{crop:.72,fx:50,z:[]},
 20:{crop:.72,fx:35},30:{crop:.8,fx:45},40:{crop:.72,fx:55},50:{crop:.84,fx:50},60:{crop:.8,fx:45},80:{crop:.72,fx:45},
 2:{crop:.76,fx:50},4:{crop:.8,fx:55},5:{crop:.8,fx:50},7:{crop:.84,fx:50},8:{crop:1,fx:50,fit:1}},
 NAMES={14:'Règle du jeu',16:'Plan de table',20:'Docteur Lemoine',30:'Mlle Duvernay',40:'Major Fairfax',50:'Mme Rousseau',60:'Maître Corbel',80:'La baronne',47:'Quatre clés',19:'Les témoignages',13:'Une lettre',29:'Une lettre'},
 HX={13:['la carte 7','l’enveloppe'],24:['Prenez les cartes 5 et 19','Prenez la carte 19, et l’écrin, sur le buffet de la salle à manger, carte 10'],57:['Prenez la carte 8','Prenez les papiers qui dépassent de la poche du tablier'],81:['Prenez la carte 2','Prenez la cuillère, devant l’oreiller'],10:['et le menu, carte cachée 4','puis ramassez le menu, par terre']},
 aide=n=>{const h=L(C(n).h),r=SC()&&HX[n];return r?h.map(t=>t.replace(r[0],r[1])):h},
 /* what is still to be picked up in room n */
 reste=n=>(ROOMS[n]?.z||[]).filter(z=>typeof z[4]=='number'&&!S().seen.includes(z[4])).length;
const plain=t=>t.replace(/<i class="nn">/g,'<i>').replace(/<p>/g,'').replace(/<\/p>/g,'<br>').replace(/<br>$/,'').replace(/<br>[^<]*Ce n’est pas le bon témoin\.$/,'').replace(/<i class="sn">\d+<\/i>/g,'');
/* show object o to person u */
function montre(o,u){const X=SC(),s=S(),k=o+','+u,go=X.show[k],dit=x=>{D={k:'rep',o,u,t:nb(x)};return overlay()};V={n:u};if(!go){const n=o+u,r=X.more[k]||(st().replies.find(r=>r[0]==o&&r[1]==u)||[])[2]?.[1]||plain(L(C(n).lay||C(n).x));sfx.no();save();return dit(r)}
 if(s.seen.includes(go)){sfx.click();return dit(`<i>Vous avez déjà montré ${X.what[o]} ${X.to[u]}. Sa réponse est sur la carte ${go}.</i>`)}
 if(X.proof[k]&&s.pf){D={k:'proof',o,u,sel:[]};sfx.lay();return overlay()}
 if(!can(go)){sfx.no();return dit(X.wait[k])}
 turn(go)}
const haut=()=>{const e=$('.pa-',ov)||$('.dlg',ov);if(e)e.scrollTop=0};
const turn=n=>{D=null;take(n);sfx.good()};
function juge(){const{o,u,sel}=D,p=SC().proof[o+','+u],s=S();if(p.a.every(n=>sel.includes(n))&&can(SC().show[o+','+u]))return turn(SC().show[o+','+u]);const b=blind();D.err=nb(p.no(sel,s))+(b?` <b>${T('lose')} ${T('min1')}.</b>`:'');D.sel=[];sfx.bad();save();overlay();haut()}
function confronte(b){const a=D.a,s=S(),go=SC().pairs[[a,b].sort((x,y)=>x-y).join()];if(go&&s.seen.includes(go)){D.err='Vous avez déjà relevé cette contradiction.';sfx.click();return overlay()}if(go&&can(go))return turn(go);const l=blind();D.err='Ces deux phrases peuvent être vraies ensemble.'+(l?` <b>${T('lose')} ${T('min1')}.</b>`:'');D.no=b;sfx.no();save();overlay();haut()}
const dites=()=>Object.entries(st().says).filter(([,q])=>S().seen.includes(q.c)).map(([k,q])=>({n:+k,c:q.c,who:L(q.who||C(q.c).n),t:L(q.t).replace(/^./,x=>x.toUpperCase())})).sort((a,b)=>S().seen.indexOf(a.c)-S().seen.indexOf(b.c));
function essai(pf,scene){G.at='m';G.s.m=fresh();const s=S();s.pf=pf;s.seen=[1];s.table=[1];V={n:1};D=null;
 if(scene){Object.assign(s,{seen:[1,10,14,16,17,20,30,40,60,80,36,50,47],table:[10,14,16,17,20,30,40,60,80,36,50,47],out:[1],done:[16],t:900,run:true,btn:['deck','hint','machine','notes'],log:[1,10,14,16,36,47].map(n=>({t:0,n})),offered:false,tip:1,tip2:1});s.m[16]=[...C(16).mach.a];V={n:10};
  D={k:'msg',h:'La salle à manger',t:nb('Vous avez interrogé tout le monde. Le docteur vous a même récité le menu du dîner… Dit-il la vérité ?<br><br>Fouillez la pièce : il y a <b>deux objets à prendre</b>. Montrez-les ensuite aux invités.')};awake()}
 save();draw()}
Object.assign(acts2,{essai(b){essai(+b.dataset.pf,+b.dataset.sc)},qui(b){D={k:'qui',o:+b.dataset.n};sfx.lay();overlay()},sac(){D={k:'sac'};sfx.lay();overlay()},range(){const f=V.from;V=f?{n:f}:null;sfx.good();draw()},juge,confr(b){const n=+b.dataset.n,m=dites().filter(q=>q.c==n);D={k:'conf',a:m.length==1?m[0].n:0,c:n};sfx.click();overlay()},ouvre(){const n=SC().keys[D.key];D=null;V=null;take(n)}});
