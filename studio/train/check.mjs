// SPOILERS. One answer per riddle, every card reachable, every hint chain complete, red cards all used.
import {C,R,H,ORDRE,TENUES} from './histoire.mjs';
let bad=0;const no=t=>{bad++;console.log('!!',t)};
const ids=Object.keys(C),used=new Set(),red=new Set();
for(const i in C){const c=C[i];for(const x of[c.va,c.suite?.[0],...(c.avec||[]),...Object.keys(c.apres||{}),...Object.values(c.fouille||{}).filter(x=>x[0]!='-')])if(x){used.add(x);if(!C[x])no(i+' -> '+x)}if(!H[i]&&!['debut','valise'].includes(i)&&!['tenue','main'].includes(c.t))no('no hint: '+i)}
ids.filter(i=>!used.has(i)&&!['debut','c67'].includes(i)).forEach(i=>no('never given: '+i));
const r=x=>{if(typeof x=='string'&&x.startsWith('r_')){red.add(x);if(!R[x])no('no red '+x)}return x};
for(const i of ids){const p=C[i].pres;if(!p)continue;let n=0;for(const t in TENUES)for(const m of p.mains)for(const d of(p.dits||[0]).keys()){if(t==p.ok[0]&&m==p.ok[1]&&(!p.dits||d==p.ok[2]))n++;else r(p.faux([t,m,d]))}console.log(i,n)}
const all=(n,k)=>k?all(n,k-1).flatMap(a=>[...Array(n).keys()].map(x=>[...a,x])):[[]];
console.log('quai',[1,2,3,4,5,6,7,8].filter(v=>!r(C.quai.juge(v))));
{const o=[];for(let m=0;m<31;m++)for(const t in TENUES)for(let x=0;x<4;x++){const h='22:'+String(m).padStart(2,'0');if(!r(C.resto.tun.juge([h,t,x])))o.push([h,t,x])}console.log('resto',o)}
{const o=[];for(let k=1;k<7;k++)for(let s=0;s<16;s++){const a=[0,1,2,3].filter(i=>s>>i&1);if(!r(C.six.juge([k,a])))o.push([k,a])}console.log('six',JSON.stringify(o))}
console.log('mot',all(5,2).filter(v=>!C.mot.juge(v)),'aig',[...Array(20).keys()].flatMap(m=>[0,1,2,3].map(a=>[m,a])).filter(v=>!C.aiguilleur.juge(v)));
console.log('retour',[61,62,63,64,65,66,67,68].filter(v=>!r(C.retour.juge(v))),'chambre',[0,1,2,3,4].filter(v=>!r(C.chambre.juge(v))));
console.log('cacher',[...Array(512).keys()].map(s=>[...Array(9).keys()].filter(i=>s>>i&1)).filter(v=>!r(C.cacher.juge(v))).length);
console.log('delmas',all(4,3).filter(v=>v[0]<3&&v[2]<3&&!C.delmas.juge(v)));
{let o=[],go=v=>{if(v.length==9){if(!C.neuf.juge(v))o.push(v.join());return}for(let x=0;x<11;x++)if(!v.includes(x)){const w=[...v,x],e=C.neuf.juge(w);if(!e||e=='Il manque des gestes.'||w.length==9)go(w)}};go([]);console.log('neuf',o)}
Object.keys(R).filter(x=>!red.has(x)).forEach(x=>no('red never used '+x));
for(const[a,b]of ORDRE){if(!C[b])no(b);for(const x of a.split('&'))if(!C[x.replace('!','')])no(x)}
// forbidden things and long lines
const T=JSON.stringify([C,R,H]);for(const w of['vin ','bière','cognac','tabac','cigare','pipe','jambon','lard','musique','piano','violon','valse','magie','magique','sorci','crâne','pari ','dés ','—'])if(T.includes(w))no('word '+w);
for(const i in C)for(const t of[(C[i].txt||[]).join(' ').replace(/<\/?i>/g,'')])if(t.length>520)console.log('long',i,t.length);
console.log(bad?bad+' faults':'clean',ids.length,'cards',Object.keys(R).length,'red');
