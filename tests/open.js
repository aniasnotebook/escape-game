// How many things can the players work on at once? node tests/open.js
// Walks each story: everything lying in plain sight is taken at once, then one riddle is solved at a time. At each step it counts the riddles that could be solved now.
const X=require('./lib').load();
for(const[k,s]of Object.entries(X)){const C=s.cards,N=Object.keys(C).map(Number),bag=s.bag.items.filter(i=>i.n),found=s.found||{},seen=new Set([1,10]),done=new Set(),own=new Set(),rows=[];
 const ok=n=>(C[n].need||[]).every(q=>typeof q=='number'?seen.has(q)||own.has(q):q=='bag'?own.has('bag'):done.has(+q.slice(4)));
 const add=n=>{seen.add(n);if(C[n].bag)own.add('bag');if(own.has('bag'))bag.filter(i=>!i.later||seen.has(i.later)).forEach(i=>own.add(i.n))};
 const sight=()=>{let g=1;while(g){g=0;for(const n of[...seen])for(const q of C[n].tags||[])if(C[q]&&C[q].t!='no'&&!seen.has(q)&&ok(q)){add(q);g=1}}};
 const hidden=q=>{for(const n of seen)if((C[n].hid||[]).includes(q))return 1};
 const open=()=>{const r=new Set();for(const n of seen)if(C[n].mach&&!done.has(n)&&ok(n))r.add('m'+n);
  for(const n of N){if(seen.has(n)||C[n].t=='no'||!ok(n))continue;if(hidden(n))r.add(n);
   if(found[n]&&[].concat(found[n]).every(q=>seen.has(q)))r.add(n);
   for(const u of seen)if(C[u].t=='use')for(const o of[...seen].filter(o=>C[o].t=='obj').concat([...own].filter(x=>x!='bag')))if(o+u==n)r.add(n);
   for(const g of seen)if(C[g].mach&&done.has(g)&&C[g].mach.go==n)r.add(n)}
  return[...r]};
 sight();for(let i=0;i<80;i++){const o=open();if(!o.length)break;rows.push(o);const a=o[0];if(typeof a=='string'){const m=+a.slice(1);done.add(m)}else add(a);sight()}
 const c=rows.map(r=>r.length),two=c.filter(x=>x>1).length;console.log(k,'open at each step:',c.join(' '),'|',Math.round(two/c.length*100)+'% with two or more','| never reached:',N.filter(n=>!seen.has(n)&&C[n].t!='no').join(' ')||'none')}
