// Contact sheet of a story as the players see it: node tests/sheet.js [p|m|t|l] [en|fr]  ->  tests/shots/sheet-m.png
const {chromium}=require('playwright'),L=require('./lib');const [,,k='m',l='en']=process.argv;
(async()=>{const s=await L.serve(),b=await chromium.launch(),p=await b.newPage({viewport:{width:1900,height:1000},serviceWorkers:'block'}),u='http://localhost:'+s.address().port+'/';await p.goto(u);
const ns=Object.keys(L.load()[k].cards).map(Number);
await p.evaluate(([k,l,ns])=>localStorage.setItem('enquetes-1',JSON.stringify({lang:l=='fr'?1:0,snd:false,at:k,mode:'free',best:{},s:{[k]:{t:0,pen:0,wrong:0,seen:ns,table:ns.filter(n=>n!=1),out:[],bag:['on'],done:[],m:{},hints:{},log:[],btn:['deck','bag','machine','hint','notes'],nw:[],run:true,over:false,offered:true,end:false,free:true}}})),[k,l,ns]);
await p.reload();await p.waitForTimeout(1500);await p.addStyleTag({content:'html,body,#app,.table{height:auto!important;overflow:visible!important;max-height:none!important}#coach,.dock{display:none!important}.lay{display:grid!important;grid-template-columns:repeat(8,215px)!important;gap:14px!important;width:auto!important;padding:14px!important}.slot{width:215px!important;transform:none!important;margin:0!important;position:static!important}'});
await p.waitForTimeout(500);await p.locator('.lay').screenshot({path:L.shots+'sheet-'+k+'.png'});await b.close();s.close()})();
