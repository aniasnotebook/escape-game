/* the bag trial: drag, tap, proof, confrontation, key, at three sizes; pictures in $OUT */
const {chromium}=require('playwright'),{serve}=require('./lib'),O=process.env.OUT;
(async()=>{const s=await serve(),b=await chromium.launch(),U=`http://localhost:${s.address().port}/`;
await Promise.all([[390,844,'p'],[1280,800,'d'],[844,390,'l']].map(async([w,h,k])=>{const p=await b.newPage({viewport:{width:w,height:h},hasTouch:k!='d'}),E=[];p.on('pageerror',e=>E.push(e.message));p.setDefaultTimeout(6000);let i=0;const shot=n=>p.waitForTimeout(450).then(()=>p.screenshot({path:`${O}/${k}-${n}.png`})),ok=(c,m)=>{if(!c)E.push('FAIL '+m)};
 try{await p.goto(U);await shot('0start');await p.click('[data-act=essai][data-sc="1"]');await shot('1where');await p.click('.pop [data-act=closeD]');await shot('2floor');
 const drag=async(o,u,mid)=>{const a=await p.locator(`[data-obj="${o}"]`).boundingBox(),c=await p.locator(`[data-card="${u}"]`).boundingBox();await p.mouse.move(a.x+20,a.y+20);await p.mouse.down();await p.mouse.move(a.x+30,a.y-30,{steps:4});await p.mouse.move(c.x+c.width/2,c.y+c.height*.12+20,{steps:8});if(mid)await shot(mid);await p.mouse.up();await p.waitForTimeout(200)};
 await drag(5,20,'3drag');await shot('4wrong');ok(await p.locator('.rep-').count(),'reply');await p.click('.pop .main-');
 await drag(5,60);await shot('5proof');ok(await p.locator('.proof-').count(),'proof');
 await p.click('[data-pf2="19"]');await p.click('[data-pf2="30"]');await p.click('[data-act=juge]');await shot('6proofno');
 await p.click('[data-pf2="19"]');await p.click('[data-pf2="16"]');await shot("6sel");await p.click('[data-act=juge]');await shot('7card65');ok(await p.locator('.view .big').count(),'card 65');
 await p.click('[data-sn="66"]');await shot('8conf');await p.click('[data-cs="21"]');await shot('9confno');await p.click('[data-cs="32"]');await shot('a98');ok((await p.locator('.view').getAttribute('aria-label')).startsWith('98'),'98');
 await p.click('.view .cx');await p.waitForTimeout(400);ok(await p.locator('.us-[data-obj="5"]').count(),'case ticked in the bag');await shot('atick');await p.click('[data-obj="5"]');await shot('atick2');ok(!await p.locator('[data-act=montrer]').count(),'cannot be shown');await p.click('.view .cx');await p.waitForTimeout(400);
 await p.click('[data-card="47"]',{position:{x:16,y:14}});await shot('bkeys');await p.click('[data-cle="9"]');await shot('ckey');await p.click('[data-act=ouvre]');await shot('d81');await p.click('[data-tag="2"]');await shot('espoon');await p.click('.view .main-');await p.waitForTimeout(400);
 await p.click('[data-obj="2"]');await p.waitForTimeout(400);await shot('fobj');await p.click('[data-act=montrer]');await shot('ghand');await p.click('[data-card="40"]',{position:{x:16,y:14}});await shot('hwait');ok(await p.locator('.rep-').count(),'not yet');await p.click('.pop .main-');
 await p.click('[data-card="40"]',{position:{x:16,y:14}});await shot('iguest');await p.click('[data-act=objets]');await shot('jobjs');await p.click('[data-prend="2"]');await p.click('.pop .main-');
 await p.click('.dock [data-act=deck]');await shot('kdeck');ok(!await p.locator('[data-peek="42"],[data-peek="25"]').count(),'deck without sums');
 /* a full bag, and an empty one */
 const sv=await p.evaluate(()=>localStorage.getItem('escapade-essai-sac'));await p.goto(U+'img/bm.jpg');await p.evaluate(v=>{const g=JSON.parse(v);g.s.m.seen.push(7,57,8);localStorage.setItem('escapade-essai-sac',JSON.stringify(g))},sv);await p.goto(U);await p.waitForTimeout(500);await p.locator('.pop [data-act=closeD]').first().click();await shot('lfull');
 ok(await p.evaluate(()=>{const b=document.querySelector('.sac-').getBoundingClientRect();return[...document.querySelectorAll('.sac- [data-obj]')].every(e=>{const r=e.getBoundingClientRect();return r.left>=b.left&&r.right<=b.right+1&&r.bottom<=b.bottom+1})}),'five objects fit');ok(await p.locator('.sac- [data-obj]').count()==5,'five objects');
 await p.click('.dock [data-act=pause]');await p.click('[data-act=home]');await p.click('[data-act=essai][data-sc="0"]');await p.click('[data-act=begin]');await p.click('.view .cx');await p.waitForTimeout(400);await shot('mempty');ok(await p.getByText('Rien dans le sac').count(),'empty bag seen');
 }catch(e){E.push(e.message.split('\n').slice(0,4).join(' '));await shot('zfail')}
 console.log(k,E.length?E:'ok')}));await b.close();s.close()})();
