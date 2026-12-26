// Solves every machine and every sum of the night train by program, and counts the answers: node tests/machines.js
const fs=require('fs'),PT=require('../src/patrol.js'),src=fs.readFileSync(__dirname+'/../src/moves.js','utf8');
const LV=exports.LV=eval('('+src.slice(src.indexOf('{',src.indexOf('const LV=')),src.indexOf(';\nconst U='))+')'),CAP=[2,4,2,2];
if(require.main===module){let bad=0;const say=(n,ok,t)=>{if(!ok)bad++;console.log(ok?'ok  ':'BAD ',n,t)},C=require('./lib').load().t.cards;
 for(const k in LV){const r=PT.solve(LV[k]);say('round '+k,!!r,r?r.p.length+' steps: '+r.p:'no way out')}
 {const m=C[35].mach,q=[[m.s,0]],seen=new Set([m.s.join()]);let n=0;for(const[s,d]of q){if(s[1]==m.g){n=d;break}for(const t of[1,2,3]){for(const c of[0,1]){const z=[...s];if(c){if(!s[0]||s[t].length>=CAP[t])continue;z[t]+=z[0].at(-1);z[0]=z[0].slice(0,-1)}else{if(!s[t]||s[0].length>1)continue;z[0]+=z[t].at(-1);z[t]=z[t].slice(0,-1)}if(!seen.has(z.join())){seen.add(z.join());q.push([z,d+1])}}}}say('yard',n>0,n+' moves at least')}
 {const m=C[88].mach,D=m.at.length;let n=0,f='';const go=v=>{if(v.length==D){if(!m.chk(v,m)){n++;f=v.join()}return}for(let i=0;i<m.o.length;i++)if(!v.includes(i)){const e=m.chk([...v,i],m);if(!e||!/^\d/.test(e[0]))go([...v,i])}};go([]);say('plan',n==1&&f==m.a.join(),n+' answer(s) '+f)}
 {const at=km=>km<=60?80+km-60:80+(km-60)*2,TU=[[52,55],[64,65],[68,70]],L=TU.filter(([a,b])=>at(b)-at(a)>=4);say('tunnel',L.length==1&&at(L[0][0])-60==36,TU.map(([a,b])=>`21:${at(a)-60} for ${at(b)-at(a)} min`).join(', '))}
 {let s=[1,2,3,4,5,6],p=72;const up=x=>x==76?71:x+1,sw=(a,b)=>x=>x==a?b:x==b?a:x,mv=[up,sw(73,76),sw(74,76),sw(74,75),x=>x==71?76:x-1];const w=[p];for(const f of mv)w.push(p=f(p));say('shelves',p==74,w.join(' > '))}
 {const R=[81,82,83,84,85,84,83,82],post=t=>{let w=0;for(let m=0;m<t;m++)if(!(m>=42&&m<50)&&!(m>=80&&m<87))w++;return R[Math.floor(w/5)%8]};say('round of the friend',post(120)==84&&post(70)==85&&post(5)==82,`21:05 ${post(5)}, 22:10 ${post(70)}, 23:00 ${post(120)}; forgetting the stops: ${R[24%8]}`)}
 process.exitCode=bad?1:0}
