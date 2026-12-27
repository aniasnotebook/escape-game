// Every card picture must have been compared, in its final version, with the drawings the family approved.
// node tests/compared.js              lists the pictures still to compare
// node tests/compared.js pass a b c   records that a, b and c were compared by eye and passed
const fs=require('fs'),c=require('crypto'),p=require('path'),R=p.join(__dirname,'..'),F=p.join(R,'studio/compared.json');
const sum=n=>c.createHash('sha1').update(fs.readFileSync(p.join(R,'img',n+'.jpg'))).digest('hex').slice(0,12);
const rec=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{};
if(process.argv[2]==='pass'){for(const n of process.argv.slice(3))rec[n]=sum(n);fs.writeFileSync(F,JSON.stringify(rec,Object.keys(rec).sort(),1)+'\n')}
const all=fs.readdirSync(p.join(R,'img')).filter(f=>f.endsWith('.jpg')).map(f=>f.slice(0,-4)),todo=all.filter(n=>rec[n]!==sum(n));
console.log(all.length-todo.length+' compared and passed; still to compare: '+(todo.join(' ')||'none'));process.exitCode=todo.length?1:0;
