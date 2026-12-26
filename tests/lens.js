// Cards opened large, plain or with the viewing glass spread over the whole card, to check that prints and numbers sit on the right objects:
// node tests/lens.js [p|m|t|l] [en|fr] CARD CARD:lens ...  ->  tests/shots/lens-t.png
const {chromium}=require('playwright'),L=require('./lib');const [,,k='t',l='en',...cs]=process.argv;
(async()=>{const s=await L.serve(),b=await chromium.launch(),cards=L.load()[k].cards,ns=Object.keys(cards).map(Number),shots=[];
await Promise.all(cs.map(async(x,i)=>{const[n,lens]=x.split(':'),p=await b.newPage({viewport:{width:430,height:860},serviceWorkers:'block'});await p.goto('http://localhost:'+s.address().port+'/');
await p.evaluate(([k,l,ns])=>localStorage.setItem('enquetes-1',JSON.stringify({lang:l=='fr'?1:0,snd:false,at:k,mode:'free',best:{},s:{[k]:{t:0,pen:0,wrong:0,seen:ns,table:ns.filter(n=>n!=1),out:[],bag:['on',...ns],done:[],m:{},hints:{},log:[],btn:['deck','bag','machine','hint','notes'],nw:[],run:true,over:false}}})),[k,l,ns]);
await p.reload();await p.waitForTimeout(900);await p.addStyleTag({content:'.lens{clip-path:none!important}.rim,#coach{display:none!important}'});
await p.evaluate(n=>[...document.querySelectorAll('.table [data-n],.table [data-card],.lay button')].find(e=>(e.dataset.n||e.dataset.card)==n)?.click(),n);await p.waitForTimeout(900);
if(lens){await p.evaluate(()=>document.querySelector('[data-act=lens]')?.click());await p.waitForTimeout(500)}
const e=await p.$('#big');shots[i]=e?(await e.screenshot()).toString('base64'):null;if(!e)console.log('no card',n)}));
const q=await b.newPage({viewport:{width:shots.length*400,height:680}});await q.setContent('<body style="margin:0;display:flex;gap:6px;background:#111">'+shots.map(x=>`<img style="height:670px" src="data:image/png;base64,${x}">`).join(''));await q.waitForTimeout(300);await q.screenshot({path:L.shots+'lens-'+k+'.png'});await b.close();s.close()})();
