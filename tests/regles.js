// SPOILERS. The rules of the board (docs/app-spec.md, section 4), checked in every story that has a bag: node tests/regles.js
const L=require('./lib'),{chromium}=require('playwright');(async()=>{const srv=await L.serve(),b=await chromium.launch();let bad=0;
await Promise.all(['fr','en'].map(async l=>{const p=await(await b.newContext({viewport:{width:390,height:844},locale:l=='fr'?'fr-FR':'en-GB',hasTouch:true,serviceWorkers:'block'})).newPage();p.setDefaultTimeout(4000);const no=(k,t)=>{bad++;console.log(l,k,t)};p.on('pageerror',e=>no('error',e.message));
await p.route('**/game.js*',async r=>{const q=await r.fetch();r.fulfill({response:q,body:(await q.text()).trimEnd().slice(0,-1)+'\nwindow.__e=x=>eval(x);}'})});await p.goto('http://localhost:'+srv.address().port+'/');const e=x=>p.evaluate(x=>__e(x),x);
const board=l=='fr'?'Retour au tableau':'Back to the board',goOn=l=='fr'?'Continuer':'Go on';
const all=await e("JSON.stringify(Object.keys(STORIES).filter(k=>STORIES[k].sac).map(k=>{const c=STORIES[k].cards,X=STORIES[k].sac,ids=Object.keys(c).map(Number).filter(n=>c[n].t!='no'&&c[n].t!='end'&&n!=X.regle);return{k,ids,mach:ids.filter(n=>c[n].mach),show:X.show,rend:X.rend||{},early:!!c[70].early}}))");
for(const{k,ids,mach,show,rend,early}of JSON.parse(all)){
 const set=(seen,done,js)=>e(`(()=>{${k=='m'?'essai(1,1,0)':`start('${k}')`};const s=S();s.g={adieu:1};s.seen=${JSON.stringify(seen)};s.done=${JSON.stringify(done)};s.table=s.seen.filter(n=>n!=1);s.out=[];delete s.fl;V=null;D=null;save();draw();${js}})()`),at=()=>e("JSON.stringify({V:V&&V.n,D:D&&D.k,hand:HAND})").then(JSON.parse);
 const press=async()=>{await p.waitForTimeout(260);const q=p.locator('.tray- .main-').first(),t=(await q.innerText({timeout:1500}).catch(()=>'')).trim()||(await q.textContent()).trim(),was=await at();await q.click();await p.waitForTimeout(260);return{t,was,now:await at()}};
 /* every riddle, solved with all the other cards in hand: nothing follows but the board, or the last card */
 for(const n of mach){await set(ids,mach.filter(x=>x!=n),`V={n:${n}};winM(${n})`);const r=await press();if(r.t==board?r.now.V||r.now.D:r.now.V==n&&!r.now.D||r.t==goOn)no(k+' riddle '+n,JSON.stringify(r))}
 /* every object: used as soon as it has given everything, not before; then it shows something again */
 for(const o of new Set(Object.keys(show).map(x=>+x.split(',')[0]))){const g=Object.entries(show).filter(([x])=>x.split(',')[0]==o).map(x=>x[1]);await set(ids.filter(x=>!g.includes(x)),[],'');if(await e(`used(${o})`))no(k+' object '+o,'used too early');await set(ids,mach,'');if(!await e(`used(${o})`))no(k+' object '+o,'not marked as used');if(!ids.includes(await e(`answer(${o})`)))no(k+' object '+o,'nothing to see again');
  /* shown twice: back to the step before */const u=+Object.keys(show).find(x=>x.split(',')[0]==o).split(',')[1];await set(ids,mach,`montre(${o},${u})`);const r=await press();if(r.now.V==r.was.V&&!r.now.D)no(k+' shown twice '+o,JSON.stringify(r))}
 if(early){await set(ids.slice(0,6),[],'attempt(70)');const r=await press();if(r.t!=board||r.now.V||r.now.D)no(k+' last card too early',JSON.stringify(r))}
 /* a card needed again comes back */
 for(const n in rend)for(const c of rend[n]){await set(ids.filter(x=>x!=n),[],`s.table=s.table.filter(x=>x!=${c});s.out=[${c}];take(${n})`);if(!await e(`S().table.includes(${c})`))no(k+' card '+c,'does not come back')}
 console.log(l,k,mach.length,'riddles,',Object.keys(show).length,'objects')}}));
console.log(bad?bad+' to fix':'ok');srv.close();await b.close();process.exit(bad?1:0)})().catch(e=>{console.log(e.message);process.exit(1)})
