/* the trial: search a room, pick up, show, prove, confront, open, at three sizes; pictures in $OUT */
const {chromium}=require('playwright'),{serve}=require('./lib'),O=process.env.OUT;
(async()=>{const s=await serve(),b=await chromium.launch(),U=`http://localhost:${s.address().port}/`;
await Promise.all([[390,844,'p'],[1280,800,'d'],[844,390,'l']].map(async([w,h,k])=>{const p=await b.newPage({viewport:{width:w,height:h},hasTouch:k!='d'}),E=[];p.on('pageerror',e=>E.push(e.message));p.setDefaultTimeout(5000);let i=0;const shot=(n,t=650)=>p.waitForTimeout(t).then(()=>p.screenshot({path:`${O}/${k}-${String(i++).padStart(2,'0')}${n}.png`})),ok=(c,m)=>{if(!c)E.push('FAIL '+m)},name=async()=>(await p.locator('.view').getAttribute('aria-label')).split('.')[0];
 try{await p.goto(U);await shot('start');await p.click('[data-act=essai][data-sc="1"]');await shot('msg');await p.click('.pop .main-');await shot('room');ok(await p.locator('.zo-').count()==4,'zones');
 await p.getByText('Où chercher').click();await shot('lit',400);await p.waitForTimeout(500);await p.locator('.zo-:not([data-tag2])').first().click();await p.waitForTimeout(500);await shot('plate',0);await p.waitForTimeout(1300);
 await p.click('[data-tag2="4"]');await shot('menu',1100);ok(await name()=='4','menu');await p.click('.pa- .main-');await shot('back',900);ok(await name()=='10','back in the room');ok(await p.locator('.bar-s em').innerText()=='1','one in the bag');
 await p.click('[data-tag2="5"]');await shot('case',1100);await p.click('.pa- .main-');await shot('all',900);
 await p.click('.inn- [data-tag="20"]');await shot('doctor');await p.click('[data-prend="5"]');await shot('no');await p.click('.pa- .main-');await p.click('[data-prend="4"]');await shot('confess',900);ok(await name()=='24','24');
 await p.click('.pa- .main-');await shot('table');await p.click('.inn- [data-tag="19"]');await p.click('.view .cx');await p.waitForTimeout(400);await shot('floor');
 await p.click('.hud [data-act=sac]');await shot('bag');await p.click('[data-obj="5"]');await shot('see');await p.click('.pa- .main-');await shot('who');await p.click('[data-prend="5"][data-u="60"]');await shot('proof');
 await p.click('[data-pf2="19"]');await p.click('[data-pf2="30"]');await p.click('[data-act=juge]');await shot('wrong');await p.click('[data-pf2="19"]');await p.click('[data-pf2="16"]');await p.click('[data-act=juge]');await shot('w65');ok(await name()=='65','65');
 await p.click('.pa- [data-sn="66"]');await p.click('[data-cs="32"]');await shot('w98');ok(await name()=='98','98');await p.click('.view .cx');await p.waitForTimeout(400);
 await p.click('.table [data-card="47"]',{position:{x:16,y:14}});await p.click('[data-cle="9"]');await p.click('[data-act=ouvre]');await shot('attic');await p.click('.pa- .main-');await p.click('[data-tag2="2"]');await shot('spoon',1100);await p.click('.pa- .main-');await p.waitForTimeout(900);await p.click('.view .cx');await p.waitForTimeout(300);
 await p.click('.table [data-card="40"]',{position:{x:16,y:14}});await shot('major');await p.click('[data-prend="2"]');await shot('wait');await p.click('.pa- .main-');await p.click('.view .cx');await p.waitForTimeout(300);await p.click('.hud [data-act=sac]');await shot('bag2')
 }catch(e){E.push(e.message.split('\n').slice(0,4).join(' '));await shot('zfail')}
 console.log(k,E.length?E:'ok')}));await b.close();s.close()})();
