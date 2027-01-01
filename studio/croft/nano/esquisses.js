// node esquisses.js <enigmes.html> <out folder>: sketches for the pictures whose content is new, taken from the playable puzzles so that shapes and counts are right
const {chromium}=require('playwright');(async()=>{const[,,src,out]=process.argv,b=await chromium.launch(),p=await b.newPage({viewport:{width:1180,height:900}});
await p.goto('file://'+src+'#traces');await p.waitForTimeout(400);
const g=await p.evaluate(()=>{const q=s=>document.querySelector(s),r=q('#ring').cloneNode(true);r.querySelectorAll('text,.ring').forEach(e=>e.remove());const marked=r.innerHTML;
 const c=r.cloneNode(true);c.querySelectorAll(':scope>g:not(.pick)').forEach(e=>e.remove());c.querySelectorAll('.pick').forEach(e=>{const k=e.querySelector('g'),keep=[...k.children].filter(x=>x.tagName=='circle').slice(0,2).concat(k.querySelector('image').parentNode);k.replaceChildren(...keep)});
 const s=q('#street').cloneNode(true);s.querySelectorAll('.ring').forEach(e=>e.remove());s.querySelectorAll('text').forEach(e=>e.remove());
 const o={};document.querySelectorAll('#room [data-o]').forEach(e=>{const c=e.cloneNode(true);c.querySelectorAll('rect').forEach(x=>x.classList.contains('ring')||x.getAttribute('fill')=='#fff0'?x.remove():0);c.querySelectorAll('text').forEach(e=>e.remove());c.removeAttribute('transform');o[e.dataset.o]=c.innerHTML});
 const m=q('#room').cloneNode(true);m.querySelectorAll('.ring,text').forEach(e=>e.remove());return{marked,clean:c.innerHTML,street:s.innerHTML,o,room:m.innerHTML}});
const shot=async(n,w,h,svg)=>{await p.setViewportSize({width:w,height:h});await p.setContent(`<style>body{margin:0}svg{display:block}</style><svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${svg}</svg>`);await p.waitForTimeout(150);await p.screenshot({path:`${out}/${n}.png`})};
const planks=(c,d,n=8)=>`<path d="M0 0h1100v1842H0z" fill="${c}"/>`+[...Array(n)].map((_,i)=>`<path d="M0 ${i*1842/n}h1100" stroke="${d}" stroke-width="5"/>`).join('');
const cloth=c=>`<path d="M60 90L1040 70L1070 1180L30 1200z" fill="${c}" stroke="#1c1b1a" stroke-width="7"/><path d="M95 125L1005 106L1032 1144L68 1163z" fill="none" stroke="#e6cf8a" stroke-width="6"/>`;
const top=(r,foot,num)=>planks('#a06c3c','#5c3a1c')+cloth(foot)+`<g transform="translate(115 190) scale(1.45)">${r}</g>`;
await shot('A10',1100,1842,top(g.clean,'#2f7d5b'));await shot('E1',1100,1842,top(g.clean,'#b9473a'));
await shot('C3',1600,900,`<path d="M0 0h1600v900H0z" fill="#22365a"/><g transform="translate(0 130) scale(1.6)">${g.street}</g><path d="M0 725h1600v175H0z" fill="#4a4f55"/>`);
await shot('B6-objets',1000,560,g.room);
const pl=(k,x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${g.o[k]}</g>`;
await shot('B8',1100,1842,`<path d="M0 0h1100v1842H0z" fill="#e9dfc6"/><path d="M0 1320h1100v522H0z" fill="#9a6a38" stroke="#4b2d10" stroke-width="8"/>`+pl('coat',290,470,3)+pl('keys',790,330,2.7)+pl('ham',760,930,2.3).replace(/<path d="M-130 10h260v20[^>]*\/>/,''));
// the merchant's lantern, opened
const I='stroke="#1c1b1a" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"',sg={t:'<path d="M0 -26L26 20H-26z"/>',o:'<circle r="24"/>',x:'',c:'<path d="M-21 -21h42v42h-42z"/>'};
await shot('B5',1100,1842,`<path d="M0 0h1100v1842H0z" fill="#8d4a36"/><path d="M0 1260h1100v582H0z" fill="#9a6a38" ${I}/><path d="M250 230L550 90L850 230z" fill="#3a8f78" ${I}/><path d="M270 230h560l-50 560H320z" fill="#3a8f78" ${I}/><path d="M330 290h440l-34 440H364z" fill="#1d1a14" ${I}/><path d="M380 340h340v340H380z" fill="#c9973a" ${I}/><path d="M380 400h340M380 620h340" stroke="#8f6420" stroke-width="6"/><path d="M395 484h310v52H395z" fill="#17140f" ${I}/><path d="M540 498l22 24" stroke="#ffd378" stroke-width="9" stroke-linecap="round"/><path d="M190 800h720v300H190z" fill="#9a5f32" ${I}/>`+['c','x','o','t'].map((k,i)=>`<g transform="translate(${310+i*160} 950)"><circle r="62" fill="#8f6420" ${I}/><circle r="50" fill="#dcab4c"/></g>`).join('')+`<path d="M910 950h70v-130h80" fill="none" stroke="#5f666d" stroke-width="30" stroke-linejoin="round"/><path d="M1050 785h40v70h-40z" fill="#b5793a" ${I}/>`);
await b.close()})()
