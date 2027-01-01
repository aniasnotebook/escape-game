// The app can be installed, and opens and plays without a connection.
const {chromium}=require('playwright');
(async()=>{const srv=await require('./lib').serve();const u='http://localhost:'+srv.address().port+'/';const b=await chromium.launch(),c=await b.newContext({viewport:{width:390,height:844}}),p=await c.newPage();let bad=0;const ok=(n,x)=>{if(!x)bad++;console.log(x?'ok  ':'BAD ',n)};const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto(u);await p.evaluate(()=>navigator.serviceWorker.ready);await p.waitForFunction(async()=>{const k=await caches.keys();if(!k.length)return false;return (await (await caches.open(k[0])).keys()).length>90},null,{timeout:30000});
const s=await c.newCDPSession(p);const {installabilityErrors:e}=await s.send('Page.getInstallabilityErrors');const real=e.filter(x=>x.errorId!='in-incognito');ok('browser finds nothing missing to install it '+JSON.stringify(real.map(x=>x.errorId)),!real.length);
const m=await (await p.request.get(u+'manifest.webmanifest')).json();for(const i of m.icons)ok('icon '+i.sizes+' '+(i.purpose||'any'),(await p.request.get(u+i.src)).ok());ok('iPhone icon',(await p.request.get(u+'icons/apple-touch-icon.png')).ok());
await p.click('[data-act=settings]');ok('install button shown',await p.locator('[data-act=install]').count()==1);await p.click('[data-act=install]');ok('explains how, when the browser cannot ask',await p.locator('.dlg').count()>0);
await new Promise(r=>srv.close(r)&&srv.closeAllConnections());await c.setOffline(true);
await p.reload();ok('opens without a connection',await p.locator('.home- [data-pg]').count()>=4);await p.click('.home- [data-pg=p]');await p.click('[data-go]');await p.waitForTimeout(600);
ok('pictures are there without a connection',await p.evaluate(()=>[...document.images].filter(i=>i.src).every(i=>i.complete&&i.naturalWidth>0)));ok('no errors '+er.join(),!er.length);await b.close();process.exit(bad?1:0)})();
