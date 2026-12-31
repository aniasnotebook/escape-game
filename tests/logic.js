// Checks a story on paper, before any picture exists: node tests/logic.js [story]
// - every card can be reached, in an order the "need" lists allow, and the end can be reached
// - no sum of an object and a blue square lands on a real card by accident
// - no two number circles on a card touch each other, so a finger can always hit the right one
// - every card has a name, a text and three hints in both languages; texts are short enough to fit
const X=require('./lib').load(),pos=JSON.parse(require('fs').readFileSync(__dirname+'/../src/positions.json'));let bad=0;const say=(k,t)=>{bad++;console.log('BAD ',k,t)};
for(const[k,s]of Object.entries(X)){if(process.argv[2]&&process.argv[2]!=k)continue;const C=s.cards,N=Object.keys(C).map(Number),bag=s.bag.items.filter(i=>i.n);
 const own=new Set(),done=new Set(),seen=new Set([1]),why={},order=[];const ok=n=>(C[n].need||[]).every(q=>typeof q=='number'?seen.has(q)||own.has(q):q=='bag'?own.has('bag'):done.has(+q.slice(4)));
 const found=s.found||{};let go=true;const take=(n,w)=>{if(seen.has(n)||!C[n]||C[n].t=='no'||!ok(n))return;seen.add(n);why[n]=w;order.push(n);go=true;if(C[n].bag){own.add('bag');bag.filter(i=>!i.later).forEach(i=>own.add(i.n))}const m=C[n].mach;if(m)done.add(n),m.bag&&own.add(m.bag),m.go&&take(m.go,'machine '+n)};
 take(10,'start');while(go){go=false;for(const n of[...seen]){const c=C[n];(c.tags||[]).forEach(q=>take(q,'seen on '+n));(c.hid||[]).forEach(q=>take(q,'hidden on '+n));if(c.t=='use')for(const o of[...own,...[...seen].filter(q=>C[q].t=='obj')])if(typeof o=='number')take(o+n,o+' + '+n)}
  for(const[n,f]of Object.entries(found))if([].concat(f).every(q=>seen.has(q)))take(+n,'worked out from '+f);if(ok(70))take(70,'all proof found')}
 for(const n of N)if(!seen.has(n)&&C[n].t!='no')say(k,n+' can never be reached (add it to "found" if players work the number out)');
 for(const n of order)for(const o of C[n].out||[])if(o!=1&&!C[o])say(k,`${n} discards ${o}, which does not exist`);
 const things=[...bag.map(i=>i.n),...N.filter(n=>C[n].t=='obj')],uses=N.filter(n=>C[n].t=='use');
 /* harmless when the card is in plain sight anyway, or already taken when the second of the two is found, or when the two are never on the table at the same time */
 const shown=new Set(N.flatMap(n=>[...C[n].tags||[],...C[n].hid||[]])),at=n=>C[n]?order.indexOf(n):0,gone=n=>{const i=order.findIndex(q=>(C[q].out||[]).includes(n));return i<0?1e9:i},got=o=>{const f=N.find(n=>C[n].mach?.bag==o);return f?order.indexOf(f):bag.some(i=>i.n==o)?order.findIndex(n=>C[n].bag):at(o)},together=(o,u)=>got(o)<gone(u)&&(bag.some(i=>i.n==o)||at(u)<gone(o));
 for(const o of things)for(const u of uses){const t=o+u;if(C[t]&&C[t].t!='no'&&!shown.has(t)&&!(order.indexOf(t)>=0&&order.indexOf(t)<=Math.max(got(o),at(u)))&&together(o,u)&&!(why[t]||'').includes(`${o} + ${u}`)&&!((C[t].need||[]).includes(u)))say(k,`${o} + ${u} = ${t} by accident`)}
 for(const n of N){const c=C[n],two=(a,w)=>{if(!a||a.length!=2||!a[0]||!a[1])say(k,`${n}: ${w} missing in one language`)};two(c.n,'name');if(!c.doc)two(c.lay||c.x,'text');if(!['start','no'].includes(c.t)){two(c.h,'hints');(c.h||[]).forEach(h=>h.length!=3&&say(k,n+': needs three hints'))}
  (c.x||[]).forEach(t=>t.length>330&&say(k,`${n}: text of ${t.length} characters, keep it under 330`));(c.back||[]).forEach(t=>!/</.test(t)&&t.length>120&&say(k,n+': back note too long'));
  const Q=[...c.tags||[],...c.hid||[]].filter(q=>typeof q!='object').map(q=>[q,(c.pos||{})[q]||(pos[c.img]||{})[q]]).filter(q=>q[1]);Q.forEach(([a,p],i)=>Q.slice(i+1).forEach(([b,r])=>{const d=Math.hypot(p[0]-r[0],(p[1]-r[1])*1.675);d<13.5&&say(k,`${n}: circles ${a} and ${b} are too close (${d.toFixed(1)}, needs 13.5)`)}));
  for(const q of[...c.tags||[],...c.hid||[]])if(!(c.pos||{})[q]&&!(pos[c.img]||{})[q])say(k,`${n}: no position for the number ${q} on ${c.img}`)}
 const w=N.filter(n=>C[n].t=='no');console.log(k,`${N.length} cards, ${w.length} traps, ${N.filter(n=>C[n].mach).length} machines. Order found: ${order.map(n=>`${n} (${why[n]})`).join(', ')}`)}
process.exitCode=bad?1:0;console.log(bad?bad+' problems':'all stories hold together');
