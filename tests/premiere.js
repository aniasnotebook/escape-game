// The first card, taken back from the discard pile, is a card like the others: node tests/premiere.js
const {chromium}=require('playwright'),{serve}=require('./lib'),O=process.env.OUT;
(async()=>{const s=await serve(),b=await chromium.launch();let bad=0;
await Promise.all([['m',390,844],['m',844,390],['m',1280,800],['p',390,844]].map(async([g,w,h])=>{const p=await(await b.newContext({viewport:{width:w,height:h},locale:'fr-FR',deviceScaleFactor:2})).newPage(),k=g+w;p.setDefaultTimeout(5000);const ok=(x,m)=>{if(!x){bad++;console.log(k,'FAIL',m)}},c=async q=>{await p.locator(q).last().click();await p.waitForTimeout(450)},n=q=>p.locator(q).count(),shot=async i=>{await p.waitForTimeout(500);if(O)await p.screenshot({path:`${O}/1${k}-${i}.png`})};p.on('pageerror',e=>ok(0,e.message));
try{await p.goto(`http://localhost:${s.address().port}/`);await c(`[data-pg=${g}]`);await c(g=='m'?'[data-act=essai]':'[data-go][data-solo]');
for(let j=0;j<8;j++){const q=['.pop .main-','.view [data-act=regles]','.view [data-act=begin]','.view .x'];let t;for(const x of q)if(await n(x)){t=x;break}if(!t)break;await c(t)}
for(const fin of['croix','echap']){if(!await n('.table [data-card="1"]')){await c('.dock [data-act=disc]');await shot('a');await c('[data-back="1"]');if(await n('.pop .x'))await c('.pop .x')}
await p.click('.table [data-card="1"]',{position:{x:16,y:14}});await p.waitForTimeout(500);ok(!await n('.view [data-act=regles], .view [data-act=begin]'),'it does not start the game again');ok(await n('.view .dock [data-act=put]:not([disabled])'),'it can go back to the discard pile');await shot('b');
if(fin=='croix')await c('.view .x');else{await p.keyboard.press('Escape');await p.waitForTimeout(450)}ok(!await n('.view,.pop'),'back to the board with '+fin)}
await p.reload();await p.waitForTimeout(500);await c('.pop [data-act=closeD].main-');await p.click('.table [data-card="1"]',{position:{x:16,y:14}});await p.waitForTimeout(500);await c('.view [data-act=put]');ok(!await n('.table [data-card="1"]'),'put away again after a new visit')}catch(e){ok(0,e.message.slice(0,300));await shot('x')}}));
await b.close();s.close();console.log(bad?bad+' to fix':'ok');process.exit(bad?1:0)})()
