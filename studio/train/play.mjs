// SPOILERS. The night train, playable as text by people or agents who do not know it.
// node play.mjs <port> <log folder>. Then: curl -s localhost:PORT/NAME --data-binary 'aide'. Each NAME is its own game.
import http from 'http';import fs from 'fs';
import {C,R,H,TENUES,MAINS} from './histoire.mjs';
const strip=x=>x.replace(/<\/?[ib]>/g,''),num={};Object.keys(C).forEach((i,k)=>num[i]=k);
const norm=x=>String(x).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,' ').replace(/[^a-z0-9: ]/g,' ').replace(/\s+/g,' ').trim();
const find=(l,q)=>{const n=norm(q);let k=l.findIndex(x=>norm(x)==n);if(k<0){const m=l.map((x,i)=>[x,i]).filter(([x])=>norm(x).includes(n)||n&&n.includes(norm(x)));if(m.length==1)k=m[0][1]}return k};
const has=(g,k)=>k.split('&').every(x=>x.endsWith('!')?g.done.includes(x.slice(0,-1)):g.seen.includes(x));
const nom=i=>C[i].nom,bag=i=>['tenue','main'].includes(C[i].t);
const AIDE=`COMMANDES (remplacez CARTE par le nom d'une carte, ou son début s'il suffit)
 etat                      le tableau, le sac, et ce qu'on peut faire maintenant
 lire CARTE                relire une carte, son image et son dos
 fouiller CARTE : CHOSE    regarder une chose dans un lieu à fouiller
 aller TEXTE               suivre une des sorties que propose "etat"
 repondre CARTE : REPONSE  répondre à une énigme ; sa carte dit comment écrire la réponse
 indice CARTE              un indice sur cette carte : 1 une question, 2 une piste, 3 la réponse`;
function comment(i){const c=C[i],p=c.pres;
 const tn=g=>Object.values(TENUES).join(' / ');
 if(p)return g=>`${p.q} Écrivez : TENUE / DANS LES MAINS${p.dits?' / CE QUE VOUS DITES':''}\n   Tenues : ${tenues(g).map(t=>TENUES[t]).join(' ; ')}\n   Dans les mains : ${mains(g,i).map(m=>MAINS[m]||m).join(' ; ')}${p.dits?'\n   Paroles : '+p.dits.join(' ; '):''}`;
 if(c.tun)return g=>`${c.tun.q} Écrivez : HEURE (22:00 à 22:30) / TENUE / CHOSE PRISE SUR LES TABLES\n   Tenues : ${tenues(g).map(t=>TENUES[t]).join(' ; ')}\n   Choses : ${c.tun.choses.join(' ; ')}`;
 return()=>({quai:`${c.q} Écrivez un chiffre, de 1 à 8.`,six:`${c.q} Écrivez : NUMÉRO / DÉTAIL / DÉTAIL. Détails : ${(c.dets||[]).join(' ; ')}`,mot:`${c.q} Écrivez : QUI / OÙ.\n   Qui : ${(c.qui||[]).join(' ; ')}\n   Où : ${(c.ou||[]).join(' ; ')}`,aiguilleur:`${c.q} Écrivez : MINUTES / CAUSE. Causes : ${(c.causes||[]).join(' ; ')}`,retour:`${c.q} Écrivez un numéro, de 61 à 68.`,chambre:`${c.q} ${(c.bag||[]).join(' ; ')}`,cacher:`${c.q} Écrivez la liste, séparée par des /. Choses en vue : ${(c.choses||[]).join(' ; ')}`,
  delmas:'Écrivez trois lettres, une par question, par exemple a/b/c.\n'+(c.qs||[]).map(([q,a])=>'   '+q+'\n'+a.map((x,k)=>'      '+'abcd'[k]+') '+x).join('\n')).join('\n'),
  neuf:`${c.q} Écrivez neuf lettres, dans l'ordre, séparées par des /.\n`+(c.geste||[]).map(([p,t],k)=>'   '+'abcdefghijk'[k]+') '+t+' ('+['locomotive','fourgon','cuisine','restaurant'][p]+')').join('\n'),
  lettre:'Complétez la lettre. Écrivez six lettres, une par blanc, séparées par des /.\n'+(c.trous||[]).map(([t,a])=>'   '+t+(a?' ['+a.map((x,k)=>'abcd'[k]+') '+x).join(' | ')+']':'')).join('\n')})[i]}
const tenues=g=>['veston',...g.seen.filter(i=>C[i].t=='tenue'&&!(i=='manteau'&&g.done.includes('aiguilleur'))).map(i=>C[i].cle)];
const mains=(g,i)=>i=='salon'?C.salon.pres.mains:['rien',...g.seen.filter(x=>C[x].t=='main'&&!(x=='poincon'&&g.done.includes('aiguilleur'))).map(x=>C[x].cle)];
function texte(g,i){const c=C[i],o=['== '+c.nom+(bag(i)?' (dans le sac)':'')+' =='];if(c.sous)o.push(c.sous);
 if(c.doc)o.push('[papier] '+c.doc[0]+(c.doc[1]?' | '+c.doc[1]:''),...c.doc[2].map(x=>'  '+x));
 if(c.txt)o.push(...c.txt.map(strip));if(c.mission)o.push('VOTRE MISSION : '+c.mission);if(c.vue)o.push('[image] '+c.vue);
 if(c.val)o.push(...c.val.map((v,k)=>`[image] Valise ${k+1}. Étiquette : ${v[0]}. ${v.slice(1).join(' ')}`));
 if(c.dos)o.push('[au dos] '+(Array.isArray(c.dos)?'Vos notes :\n  '+c.dos.join('\n  '):c.dos));return o.join('\n')}
function sorties(g){const o=[];for(const i of g.table){const c=C[i];if(c.apres)for(const k in c.apres)if(!g.seen.includes(k)&&(k!='couloir'||g.seen.includes('armoire')))o.push([c.apres[k],k]);
  if(c.suite&&!g.seen.includes(c.suite[0]))o.push([c.suite[1],c.suite[0]])}return o}
const prends=(g,i)=>{if(!g.seen.includes(i)){g.seen.push(i);if(!bag(i))g.table.push(i)}return texte(g,i)+(C[i].avec||[]).filter(x=>!g.seen.includes(x)).map(x=>'\n\nAvec cette carte :\n'+prends(g,x)).join('')};
function agir(g,i){const c=C[i],o=[];if(c.fouille){const l=Object.entries(c.fouille).filter(([,v])=>v[0]=='-'||!g.seen.includes(v)).map(x=>x[0]);if(l.length)o.push('fouiller : '+l.join(' ; '))}
 if(c.bouton&&!g.done.includes(i))o.push(`énigme « ${c.bouton} » : `+comment(i)(g));return o}
function etat(g){return['AU TABLEAU : '+g.table.map(nom).join(' | '),'DANS LE SAC : '+(g.seen.filter(i=>bag(i)&&!(['manteau','poincon'].includes(i)&&g.done.includes('aiguilleur'))).map(nom).join(' | ')||'rien'),'À FAIRE :',...g.table.flatMap(i=>agir(g,i).map(x=>'- '+nom(i)+' > '+x)),...sorties(g).map(([t])=>'- aller '+t)].join('\n')}
function rouge(g,r){g.err++;return`CARTE ROUGE : ${R[r][0]}\n${R[r][1]}\n(Vous revenez à l'étape précédente.)`}
function juge(g,i,a){const c=C[i],p=c.pres,L='abcdefghijk';const s=a.split('/').map(x=>x.trim()).filter(Boolean);let r;const mal=t=>{throw Error(t)};
 const ix=(l,q,t)=>{const k=find(l,q);if(k<0)mal('Je ne comprends pas « '+q+' ». Choix : '+l.join(' ; '));return k},let_=(x,n)=>{const k=L.indexOf(x.toLowerCase());if(k<0||k>=n||x.length>1)mal('Lettre inconnue : '+x);return k};
 if(c.besoin&&!c.besoin.every(x=>g.done.includes(x.slice(1))))return c.tot;
 if(p){if(s.length<(p.dits?3:2))mal('Il manque une partie de la réponse.');const T=tenues(g),M=mains(g,i),t=T[ix(T.map(x=>TENUES[x]),s[0])],m=M[ix(M.map(x=>MAINS[x]||x),s[1])],d=p.dits?ix(p.dits,s.slice(2).join(' ')):0;r=t==p.ok[0]&&m==p.ok[1]&&(!p.dits||d==p.ok[2])?0:p.faux([t,m,d])}
 else if(c.tun){if(s.length<3)mal('Il faut trois parties.');const T=tenues(g);r=c.tun.juge([s[0].replace(/\s*h\s*/i,':').trim(),T[ix(T.map(x=>TENUES[x]),s[1])],ix(c.tun.choses,s[2])])}
 else if(i=='quai'||i=='retour')r=c.juge(+s[0]);else if(i=='six')r=c.juge([+s[0],s.slice(1).map(x=>ix(c.dets,x))]);
 else if(i=='mot')r=c.juge([ix(c.qui,s[0]),ix(c.ou,s[1]||'')]);else if(i=='aiguilleur')r=c.juge([parseInt(s[0]),ix(c.causes,s[1]||'')]);
 else if(i=='chambre')r=c.juge(ix(c.bag,s[0]));else if(i=='cacher')r=c.juge(s.map(x=>ix(c.choses,x)));
 else if(i=='delmas'){if(s.length!=3)mal('Trois lettres.');r=c.juge(s.map((x,k)=>let_(x,c.qs[k][1].length)))}
 else if(i=='neuf')r=c.juge(s.map(x=>let_(x,11)));
 else if(i=='lettre'){const t=c.trous.filter(x=>x[1]);if(s.length!=t.length)mal('Six lettres.');const k=s.filter((x,j)=>let_(x,t[j][1].length)!=t[j][2]).length;r=k?c.faux(k):0}
 if(r)return r.startsWith('r_')?rouge(g,r):(g.err++,'NON. '+r);
 g.done.push(i);if(i=='lettre'){g.fin=1;return'LA LETTRE EST PRÊTE.\n\n'+c.fin.join('\n')+`\n\nFIN. Erreurs : ${g.err}. Indices : ${g.ind}.`}
 return'JUSTE.'+(c.reussi?'\n'+c.reussi:'')+(c.va?'\n\n'+prends(g,c.va):'')}
function indice(g,i){const st=(H[i]||[]).find(([k])=>!has(g,k));if(!st)return'Cette carte a dit tout ce qu’elle pouvait dire pour le moment.';const k=i+st[0],n=g.h[k]=Math.min(3,(g.h[k]||0)+1);g.ind++;return`INDICE ${n} sur 3 : ${st[1][n-1]}`}
function joue(g,q){q=q.trim();const m=q.match(/^(\S+)\s*(.*)$/s)||['','',''],v=norm(m[1]),a=m[2];
 const carte=(x,l=g.seen)=>{const k=find(l.map(nom),x);if(k<0)throw Error('Aucune carte ne répond à ce nom (ou plusieurs) : '+x);return l[k]};
 if(!g.seen.length)return AIDE+'\n\n'+prends(g,'debut')+'\n\n'+prends(g,'c67')+'\n\n'+etat(g);
 if(v=='aide')return AIDE;if(v=='etat')return etat(g);if(v=='lire')return texte(g,carte(a))+'\n'+agir(g,carte(a)).join('\n');if(v=='indice')return indice(g,carte(a));
 if(v=='aller'){const s=sorties(g),k=find(s.map(x=>x[0]),a);if(k<0)throw Error('Sorties : '+(s.map(x=>x[0]).join(' ; ')||'aucune'));return prends(g,s[k][1])}
 if(v=='fouiller'||v=='repondre'){const k=a.indexOf(':');if(k<0)throw Error('Il manque les deux-points.');const i=carte(a.slice(0,k).trim(),g.table),b=a.slice(k+1).trim();
  if(v=='fouiller'){const f=C[i].fouille;if(!f)throw Error('On ne fouille pas ici.');const l=Object.keys(f),j=find(l,b);if(j<0)throw Error('Choses : '+l.join(' ; '));const x=f[l[j]];return x[0]=='-'?x.slice(1):prends(g,x)}
  if(!C[i].bouton)throw Error('Cette carte n’est pas une énigme.');if(g.done.includes(i))return'C’est déjà fait.';return juge(g,i,b)}
 throw Error('Commande inconnue. Tapez : aide')}
const G={},[,,port,dir]=process.argv;fs.mkdirSync(dir,{recursive:true});
http.createServer((q,r)=>{let b='';q.on('data',d=>b+=d).on('end',()=>{const n=q.url.slice(1).replace(/\W/g,'')||'x',g=G[n]=G[n]||{seen:[],table:[],done:[],h:{},err:0,ind:0};let o;try{o=joue(g,b)}catch(e){o='? '+e.message}fs.appendFileSync(`${dir}/${n}.log`,`> ${b}\n${o}\n\n`);r.end(o+'\n')})}).listen(+port);
