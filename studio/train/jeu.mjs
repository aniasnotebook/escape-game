// SPOILERS. Writes src/stories/2-train.js from histoire.mjs, the one place where the words live. English comes once the French is settled; until then both languages say the same thing.
import fs from 'fs';import {C,R,H,ORDRE,AFF,TENUES,MAINS} from './histoire.mjs';import {IM,ZONES} from './images.mjs';
const two=x=>[x,x],html=x=>'<p>'+x.replace(/<i>/g,'<i class="nn">')+'</p>';
const ids=Object.keys(C),nb={debut:1,c67:10,lettre:70};let k=20;for(const i of ids)if(!nb[i]){while([70].includes(k))k++;nb[i]=k++}Object.keys(R).forEach((r,j)=>nb[r]=201+j);
const PAP={carte:'mot',plan:'rail',demandes:'carnet',consignes:'rail',service:'rail',deposition:'proces',journal:'presse',page:'presse',mot:'mot',ordre:'rail',rapport:'proces',commandes:'carnet',neuf:'mot'};
function papier(i){const c=C[i],[t,s,l]=c.doc,p=PAP[i];return`${t?`<h3>${t}</h3>`:''}${s?`<h6>${s}</h6>`:''}<div class="co">${l.map(x=>{const m=x.match(/^([A-ZÉÈÀ’. 0-9-]{5,}?)( :|\.) (.*)$/s);return m&&p!='mot'?`<p><b>${m[1]}</b> ${m[3]}</p>`:`<p>${x}</p>`}).join('')}</div>`+(c.txt?`<div class="pb">${c.txt.map(html).join('')}</div>`:'')}
const cards={};
/* clocks are laid over the pictures: a riddle depends on them. [hours, minutes, x, y, width in % of the card] */
const CLOCK={resto:[22,7,51,28.4,17],cuisine:[22,21,50,19,20]};
const horloge=(h,m,x,y,w)=>{const a=(t,r)=>`${(50+r*Math.sin(t)).toFixed(1)} ${(50-r*Math.cos(t)).toFixed(1)}`,T=2*Math.PI;return`<svg class="tr-pend" viewBox="0 0 100 100" style="left:${x-w/2}%;top:${y}%;width:${w}%" role="img" aria-label="La pendule marque ${h} h ${String(m).padStart(2,'0')}"><circle cx="50" cy="50" r="46" fill="#8a5a30" stroke="#1c1b1a" stroke-width="3"/><circle cx="50" cy="50" r="37" fill="#f8f0da" stroke="#1c1b1a" stroke-width="2.4"/>${[...Array(12)].map((_,i)=>`<path d="M${a(i*T/12,35)}L${a(i*T/12,i%3?31:27)}" stroke="#1c1b1a" stroke-width="${i%3?1.6:3}"/>`).join('')}<path d="M50 50L${a((h%12+m/60)*T/12,19)}" stroke="#1c1b1a" stroke-width="5" stroke-linecap="round"/><path d="M50 50L${a(m*T/60,30)}" stroke="#1c1b1a" stroke-width="3" stroke-linecap="round"/><circle cx="50" cy="50" r="3.4" fill="#1c1b1a"/></svg>`};
for(const i of ids){const c=C[i],o={t:c.t=='debut'?'start':c.t=='fin'?'end':['tenue','main'].includes(c.t)?'obj':'place',img:IM[i],n:two(c.nom)};
 if(c.doc){o.pap='tp '+PAP[i]+(i=='neuf'?' serre':'');o.doc=two(papier(i))}else o.lay=two(`<h4>${c.nom}</h4>`+(c.sous?`<h6>${c.sous}</h6>`:'')+(c.txt||[]).map(html).join('')+(c.mission?`<h5>Votre mission</h5><p>${c.mission}</p>`:''));
 if(c.dos)o.back=two([c.dos].flat().join('<br>').replace(/\n/g,'<br>'));
 if(H[i])o.h=two(H[i][0][1]);if(c.bouton)o.mach={k:'train',win:two((c.reussi||'').replace(/\n/g,'<br><br>'))};if(c.t=='fin'){o.q=[];o.endpic=IM.fin;o.end=two(c.fin.join('<br>'))}
 if(CLOCK[i])o.raw=horloge(...CLOCK[i]);cards[nb[i]]=o}
for(const r in R)cards[nb[r]]={t:'no',img:IM[r],n:two(R[r][0]),lay:two(`<p>${R[r][1]}</p>`)};
/* who leaves the board when a card comes */
const OUT={c67:['debut'],quai:['couloir','armoire'],valise:['quai'],porte66:['valise'],c66:['porte66'],resto:['c66','demandes'],cuisine:['resto'],fourgon:['cuisine'],six:['fourgon'],dedans:['six'],retour:['aiguilleur','dedans','ordre'],chambre:['retour','c67'],boite:['chambre','rapport'],cacher:['boite'],delmas:['cacher'],montre:['delmas'],basile:['salon','commandes','mot','montre'],lettre:['neuf','basile']};
for(const i in OUT)cards[nb[i]].out=OUT[i].map(x=>nb[x]);
const ser=(v,c='C')=>typeof v=='function'?v.toString().replace(/\bC\.neuf\b/g,'this'):Array.isArray(v)?'['+v.map(x=>ser(x)).join(',')+']':v&&typeof v=='object'?'{'+Object.entries(v).map(([a,b])=>JSON.stringify(a)+':'+ser(b)).join(',')+'}':JSON.stringify(v);
/* only what the riddles need goes in `jeu`: the texts are already on the cards */
const jeu={};for(const i of ids){const{nom,txt,doc,dos,h,sous,mission,...r}=C[i];if(r.fin)delete r.fin;jeu[i]=r}
jeu.neuf.juge=eval('(function(v){return ('+C.neuf.juge.toString().replace('C.neuf.geste','this.geste')+').call(this,v)})');
let js=ser(jeu).replace(/\(v=>\{const G=this\.geste/,'(v=>{const G=this.geste');
const J=x=>JSON.stringify(x);
const o=`/* SPOILERS. Written by studio/train/jeu.mjs from studio/train/histoire.mjs: change the words there, never here. */
STORIES.t={poster:{bg:'#3b2833',ink:'#fff',at:'50% 30%'},look:'manor',ton:'train',tagline:${J(two(AFF.but))},name:${J(two(AFF.n))},when:['A night train, 1932','Un train de nuit, 1932'],pitch:${J(two(AFF.x))},
 theme:{e:'#a8763a',d:'#2c1d26',d2:'#47303c'},back:'bt',table:'zt',cover:'n1',ink:'#d8b25e',bag:{items:[]},judge:['Check','Vérifier'],ready:['',''],
 cards:{\n${Object.entries(cards).sort((a,b)=>a[0]-b[0]).map(([n,c])=>` ${n}:${J(c).replace(/"(img|endpic)":"(\w+)"/g,"$1:'$2'")}`).join(',\n')}},
 nb:${J(nb)},noms:${J({TENUES,MAINS})},zones:${J(ZONES)},
 ind:${J(H)},suivi:${J(ORDRE)},
 jeu:${js}};\n`;
fs.writeFileSync(new URL('../../src/stories/2-train.js',import.meta.url),o);
const A=new URL('../../src/affaires.js',import.meta.url);let a=fs.readFileSync(A,'utf8');const p=a.indexOf(' t:{no:3');a=a.slice(0,p)+` t:{no:3,back:'bt',n:${J(two(AFF.n))},ou:['A train, 1932','Un train, 1932'],but:${J(two(AFF.but))},\n  x:${J([[AFF.x],[AFF.x]])},m:${J(two(AFF.m))},d:${J(two(AFF.d))}}};\n`;fs.writeFileSync(A,a);
console.log(ids.length,'cards',Object.keys(R).length,'red');
