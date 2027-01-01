// the four table tops with cards on them:  node tests/tables.js [en|fr]  ->  tests/shots/tables.png
const {chromium}=require('playwright'),L=require('./lib');const l=process.argv[2]||'en';
(async()=>{const s=await L.serve(),b=await chromium.launch(),shots=await Promise.all(['p','m','t','l'].map(async k=>{const c=L.load()[k].cards,ns=Object.keys(c).map(Number),docs=ns.filter(n=>c[n].t=='doc'||/^d/.test(c[n].img||'')),on=[10,...docs].slice(0,6);
const p=await b.newPage({viewport:{width:390,height:844},serviceWorkers:'block'});await p.goto('http://localhost:'+s.address().port+'/');
await p.evaluate(([k,l,ns,on])=>localStorage.setItem('escapade-essai-sac',JSON.stringify({lang:l=='fr'?1:0,snd:false,at:k,mode:'free',best:{},s:{[k]:{t:0,pen:0,wrong:0,seen:ns,table:on,out:[],bag:['on'],done:[],m:{},hints:{},log:[],btn:['deck','bag','machine','hint','notes'],nw:[],run:true,over:false}}})),[k,l,ns,on]);
await p.reload();await p.waitForTimeout(1200);return(await p.screenshot()).toString('base64')}));
const q=await b.newPage({viewport:{width:1584,height:844}});await q.setContent('<body style="margin:0;display:flex;gap:8px">'+shots.map(x=>`<img src="data:image/png;base64,${x}">`).join(''));await q.waitForTimeout(300);await q.screenshot({path:L.shots+'tables.png'});await b.close();s.close()})();
