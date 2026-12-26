const fs=require('fs'),path=require('path'),R=path.join(__dirname,'..');
exports.shots=path.join(__dirname,'shots')+'/';fs.mkdirSync(exports.shots,{recursive:true});
const TYPES={'.html':'text/html','.js':'text/javascript','.css':'text/css','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2','.webmanifest':'application/manifest+json'};
exports.serve=async(port=0)=>{const s=require('http').createServer((q,r)=>{let f=path.join(R,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':TYPES[path.extname(f)]||'application/octet-stream'});r.end(d)})});await new Promise(k=>s.listen(port,k));return s};
/* the source of all stories, ready to run: ends with the object STORIES */
const files=()=>{const at={};for(const d of ['src/stories',...(process.env.DRAFT?['src/drafts']:[])])if(fs.existsSync(path.join(R,d)))for(const f of fs.readdirSync(path.join(R,d)))at[f[0]]=path.join(R,d,f);return Object.keys(at).sort().map(k=>at[k])}; // DRAFT=1: a story in src/drafts takes the place of the one with the same first number
exports.stories=()=>[path.join(R,'src/helpers.js'),...files()].map(f=>fs.readFileSync(f,'utf8')).join('\n');
exports.load=()=>{const v=require('vm'),x={};v.createContext(x);v.runInContext(exports.stories()+';this.X=STORIES',x);return x.X};
/* a game that is opened again waits on the pause screen: go on */
exports.resume=async p=>{await p.waitForTimeout(500);const b=p.locator('.pop [data-act=closeD]');if(await b.count())await b.first().click();await p.waitForTimeout(200)};
