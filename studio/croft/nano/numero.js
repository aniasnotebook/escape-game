// node numero.js <picture.jpg> <out.jpg> <text,x,y,size,angle> …: engraves numbers on the plates left blank in a received picture (the page on localhost:8790 gives the font)
// the text "poincons" strikes the two marks of the first valve instead (card E2)
// R10: 1,382,1092,58,2
// R16: 33,562,769,38,0   R17: 41,911,881,38,0
// F1: 63,579,959,50,3   F2: 63,740,766,50,-13
// A1: 38,561,100,54,-2   A11: 38,394,622,52,2   E2: 1,170,577,50,-9 poincons,351,785,1,0
const {chromium}=require('playwright'),fs=require('fs'),[,,i,o,...L]=process.argv;
const P=`<g transform="rotate(-24) scale(.62 1.55)"><defs><path id="h" d="M-72 0A72 72 0 0 1 72 0"/><path id="b" d="M-88 0A88 88 0 0 0 88 0"/></defs>`+[['#f9dc8f',1.6],['#3a1f08',0]].map(([c,d])=>`<g transform="translate(${d} ${d})" fill="${c}"><text style="font:800 27px 'Playfair Display',serif;font-variant-numeric:lining-nums"><textPath href="#h" startOffset="50%" text-anchor="middle">E. C. 1884</textPath></text><path d="M-15 64l-4-15 9 6 10-10 10 10 9-6-4 15z M-15 66h30v5h-30z"/><text style="font:800 12px 'Playfair Display',serif"><textPath href="#b" startOffset="50%" text-anchor="middle">VU ET APPROUVÉ · STERNE &amp; CIE</textPath></text></g>`).join('')+'</g>';
const g=L.map(l=>{const[t,x,y,s,a]=l.split(',');return`<g transform="translate(${x} ${y}) rotate(${a||0})" style="font:800 ${s}px 'Playfair Display',serif;font-variant-numeric:lining-nums" text-anchor="middle">${t=='poincons'?P:`<text y="${s*.36+1.5}" fill="#f6e2a2">${t}</text><text y="${s*.36}" fill="#2a1a10">${t}</text>`}</g>`}).join('');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1842}});await p.goto('http://localhost:8790/index.html');
await p.evaluate(async([d,g])=>{await document.fonts.load(`800 40px "Playfair Display"`);document.body.innerHTML=`<svg style="position:fixed;inset:0;z-index:9" width="1100" height="1842"><image href="${d}" width="1100" height="1842"/>${g}</svg>`},['data:image/jpeg;base64,'+fs.readFileSync(i).toString('base64'),g]);
await p.waitForTimeout(300);await p.screenshot({path:o,type:'jpeg',quality:92});await b.close()})()
