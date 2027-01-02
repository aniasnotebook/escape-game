// the hints follow the game: in hundreds of plays in a random order, no hint sends the players back to something they already have,
// "where to look" always leads to something that can be done now, and every sentence and card it names has been met
const {chromium}=require('playwright'),{serve}=require('./lib');
(async()=>{const s=await serve(),b=await chromium.launch(),c=await b.newContext({serviceWorkers:'block'}),p=await c.newPage();await p.route('**/game.js*',async r=>{const x=await r.fetch();r.fulfill({response:x,body:(await x.text()).trimEnd().slice(0,-1)+'\nwindow.__e=x=>eval(x);}'})});await p.goto(`http://localhost:${s.address().port}/`);
const bad=await p.evaluate(()=>__e(`(()=>{const bad={},no=(k,x)=>{bad[k]=bad[k]||x||1};let etats=0;
for(const g of ['m','p'])for(let i=0;i<150;i++){if(g=='m')essai(1,0,0);else{G.at='p';G.s.p=fresh()}G.lang=i%2;const s=S(),X=SC(),pas=[...X.ordre],give=k=>{if(typeof k=='string')s.done.push(+k.slice(4));else for(const n of g=='m'&&k==20?X.tous[10]:k==16?[16,17]:/* the two pages of the notebook come together, as in the game */X.page?.[k]?[k,X.page[k]]:[k])if(!s.seen.includes(n)){s.seen.push(n);s.table.push(n)}};
 s.seen=[1,10];s.table=[10];
 for(let t=0;t<80;t++){etats++;const reste=pas.filter(([k,h])=>!has(k)),libre=reste.filter(([k,h])=>has(h)&&(typeof k=='string'||can(k)));const w=where(),tt=g+' '+s.seen.join()+' '+s.done;
  if(!reste.length)break;if(!w){no(g+' nowhere, left '+reste.join(' / '),tt);break}
  if(!s.table.includes(w))no(g+' where: not on the board '+w,tt);if(!aide(w).length)no(g+' where: empty card '+w+' for '+libre[0],tt);
  for(const n of s.table){if(!C(n).h||n==14)continue;const e=etape(n),h=aide(n);if(h.length&&(h.length!=3||h.some(x=>typeof x!='string'||x.length<8)))no(g+' words '+n+' '+e,h);if(e&&e!='x'&&!/^a/.test(e)&&has(e))no(g+' old hint '+n+' '+e,tt);
   if(e==='x'){const m=X.ordre.filter(x=>x[1]==n);if(m.length&&m.every(([k])=>has(k)))no(g+' old hint '+n+' (x): '+h[2],tt)}
   if(g=='m')for(const q of h.join(' ').match(/(?:phrases?|sentences?) \\d\\d(?: (?:et|and) \\d\\d)?/g)||[])for(const d of q.match(/\\d\\d/g)){const y=st().says[d];if(y&&!s.seen.includes(y.c))no(g+' sentence not met '+d+' in '+n+' '+e,tt)}}
  give(libre[Math.random()*libre.length|0][0])}}
return JSON.stringify([etats,bad],null,1)})()`));
const[n,o]=JSON.parse(bad);console.log(n,'moments');for(const k in o)console.log('BAD ',k,'|',o[k]);if(!Object.keys(o).length)console.log('ok');await b.close();s.close();process.exit(Object.keys(o).length?1:0)})()
