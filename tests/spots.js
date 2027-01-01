// Things in a picture that answer when tapped, and a machine opened while two cards lie side by side: node tests/spots.js
const {chromium}=require('playwright'),L=require('./lib');
(async()=>{const s=await L.serve(),b=await chromium.launch();let bad=0;const ok=(n,x)=>{console.log(x?'ok  ':'BAD ',n);if(!x)bad++};
for(const[w,h]of[[390,844],[1280,800]]){const c=await b.newContext({viewport:{width:w,height:h},hasTouch:w<900,locale:'en-GB',serviceWorkers:'block'}),p=await c.newPage(),u='http://localhost:'+s.address().port+'/';p.setDefaultTimeout(6000);
await p.goto(u);await p.evaluate(()=>localStorage.setItem('escapade-essai-sac',JSON.stringify({lang:0,snd:false,at:'m',mode:'timed',best:{},s:{m:{t:60,pen:0,wrong:0,seen:[1,10,14,16,17],table:[10,14,16,17],out:[],bag:[],done:[],m:{},hints:{},log:[],btn:['deck','bag','machine','hint','notes'],nw:[],run:true}}})));await p.reload();await p.waitForTimeout(500);
const q=p.locator('.pop [data-act=resume],.main-');if(await q.count())await q.first().click().catch(()=>{});await p.waitForTimeout(300);
await p.locator('.table [data-card="10"]').click({position:{x:12,y:12}});await p.waitForTimeout(500);
for(const i of[0,1]){await p.locator(`[data-spot="10,${i}"]`).click();await p.waitForTimeout(250);ok(`${w}: spot ${i} answers`,await p.locator('.dlg').count());if(!i)await p.screenshot({path:`tests/shots/spot-${w}.png`});await p.locator('.dlg button').last().click();await p.waitForTimeout(350);ok(`${w}: the card is still open`,await p.locator('.view .big').count())}
if(w>900){await p.keyboard.press('Escape');await p.waitForTimeout(400);await p.locator('.table [data-card="16"]').click({position:{x:12,y:12}});await p.waitForTimeout(400);await p.locator('[data-two="17"]').click();await p.waitForTimeout(400);await p.screenshot({path:'tests/shots/two.png'});await p.locator('.view [data-act=openM]').click();await p.waitForTimeout(300);ok('the machine opens from two cards side by side',await p.locator('.dlg.mach,.mach').count())}
await c.close()}
await b.close();s.close();process.exitCode=bad?1:0})().catch(e=>{console.log('FAIL',e.message.split('\n').slice(0,3).join(' '));process.exit(1)});
