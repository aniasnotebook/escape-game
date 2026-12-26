// A finished case, reloading, and a wrong answer that costs time: node tests/finish.js
const {chromium}=require('playwright');
(async()=>{const srv=await require('./lib').serve();const u='http://localhost:'+srv.address().port+'/';
const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844}});p.setDefaultTimeout(5000);const er=[];p.on('pageerror',e=>er.push(e.message));let bad=0;const ok=(n,x)=>{if(!x)bad++;console.log(x?'ok  ':'BAD ',n)};
const s0={t:900,pen:0,wrong:0,out:[],bag:[],m:{},hints:{},log:[],nw:[],run:false,over:false,offered:true,free:false};
const g={lang:0,snd:false,at:null,mode:'timed',best:{m:4},s:{m:{...s0,seen:[1,10,20,70],table:[10,20,70],done:[],btn:['deck','hint'],end:true},t:{...s0,seen:[1,10,14,49,88],table:[10,14,49,88],done:[],btn:['deck','hint','machine'],run:true,offered:false,end:false}}};
await p.goto(u);await p.evaluate(g=>localStorage.setItem('enquetes-1',JSON.stringify(g)),g);await p.reload();
ok('a finished case offers to look again',/See the cards again/.test((await p.click('[data-pg=m]'),await p.textContent('[data-go=m]'))));await p.click('[data-go=m]');ok('its table is still there',await p.locator('.slot').count()==3);const t=await p.textContent('#time');
await p.click('[data-card="70"]');ok('no second ending',!await p.locator('[data-act=quiz],[data-act=finish]').count());await p.click('.view .cx');await p.waitForTimeout(1300);ok('its clock has stopped',t==await p.textContent('#time'));
await p.reload();ok('it survives a reload',await p.locator('.slot').count()==3);await p.click('[data-act=pause]');await p.click('.dlg [data-act=home]');
await p.click('[data-pg=t]');await p.click('[data-go=t]');await p.click('[data-card="88"]');await p.click('[data-act=openM]');for(const i of[8,4,2,6,1,9,3,7,0])await p.click(`[data-move="${i}"]`);await p.click('[data-act=tryM]');ok('a wrong plan says why, and costs time',/loader/.test(await p.textContent('.dlg .pt'))&&/30/.test(await p.textContent('.dlg .pt')));
for(const i of[0,1])await p.click(`.dlg .sheet [data-slot="${i}"]`);for(const[i,m]of[[0,4],[1,8]]){await p.click(`.dlg .sheet [data-slot="${i}"]`);await p.click(`[data-move="${m}"]`)}await p.click('[data-act=tryM]');ok('the right plan opens the way',/94/.test(await p.waitForFunction(()=>{const e=document.querySelector('.dlg');return e&&/94/.test(e.textContent)&&e.textContent}).then(x=>x.jsonValue()).catch(()=>'')));
console.log(er.join('\n')||'no errors');await b.close();srv.close();process.exitCode=bad||er.length?1:0})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)});
