const fs=require('fs'),path=require('path'),R=path.join(__dirname,'..');
exports.shots=path.join(__dirname,'shots')+'/';fs.mkdirSync(exports.shots,{recursive:true});
const TYPES={'.html':'text/html','.js':'text/javascript','.css':'text/css','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2','.webmanifest':'application/manifest+json'};
exports.serve=async(port=0)=>{const s=require('http').createServer((q,r)=>{let f=path.join(R,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':TYPES[path.extname(f)]||'application/octet-stream'});r.end(d)})});await new Promise(k=>s.listen(port,k));return s};
/* the source of all stories, ready to run: ends with the object STORIES */
exports.stories=()=>[path.join(R,'src/helpers.js'),...fs.readdirSync(path.join(R,'src/stories')).sort().map(f=>path.join(R,'src/stories',f))].map(f=>fs.readFileSync(f,'utf8')).join('\n');
exports.load=()=>{const v=require('vm'),x={};v.createContext(x);v.runInContext(exports.stories()+';this.X=STORIES',x);return x.X};
