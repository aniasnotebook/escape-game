// node numero.js <picture.jpg> <out.jpg> <text> <x> <y> <size> [angle]: engraves a number on a plate left blank in a received picture (the page on localhost:8790 gives the font)
const {chromium}=require('playwright'),fs=require('fs');const[,,i,o,t,x,y,s,a=0]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1842}});await p.goto('http://localhost:8790/index.html');
const d='data:image/jpeg;base64,'+fs.readFileSync(i).toString('base64');
await p.evaluate(async([d,t,x,y,s,a])=>{await document.fonts.load(`800 40px "Playfair Display"`);document.body.innerHTML=`<svg style="position:fixed;inset:0;z-index:9" width="1100" height="1842"><image href="${d}" width="1100" height="1842"/><g transform="translate(${x} ${y}) rotate(${a})" style="font:800 ${s}px 'Playfair Display',serif;font-variant-numeric:lining-nums" text-anchor="middle"><text y="${s*.36+1.5}" fill="#f6e2a2">${t}</text><text y="${s*.36}" fill="#2a1a10">${t}</text></g></svg>`;await document.querySelector('image').decode?.()},[d,t,+x,+y,+s,+a]);
await p.waitForTimeout(300);await p.screenshot({path:o,type:'jpeg',quality:92});await b.close()})()
