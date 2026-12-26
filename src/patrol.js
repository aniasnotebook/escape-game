/* the conductor's round: rules shared by the generator, the tests and the game.
 map rows: '#' wall '.' floor 'a','b','c' cupboards with an outfit 'S' start 'X' exit 'o' thing to pick up
 watcher {p:[[x,y]..] closed path, w: outfit that this watcher does not mind (or 0), r: reach of the light} */
const PT={
 cell:(m,x,y)=>(m.map[y]||'')[x]||'#',
 find:(m,c)=>{for(let y=0;y<m.map.length;y++){const x=m.map[y].indexOf(c);if(x>=0)return[x,y]}},
 at:(w,t)=>w.p[t%w.p.length],
 lit:(m,w,t)=>{const a=PT.at(w,t);let b=null;for(let k=1;k<=w.p.length&&!b;k++){const q=PT.at(w,t+k);if(q[0]!=a[0]||q[1]!=a[1])b=q}const o=[a];if(b){const d=[Math.sign(b[0]-a[0]),Math.sign(b[1]-a[1])];for(let k=1;k<=w.r;k++){const q=[a[0]+d[0]*k,a[1]+d[1]*k];if(PT.cell(m,...q)=='#')break;o.push(q)}}return o},
 dark:(m,t)=>!!m.dark&&(t%m.dark[2])>=m.dark[0]&&(t%m.dark[2])<m.dark[1],
 seen:(m,x,y,o,t)=>m.w.some(w=>w.w!==o&&(PT.dark(m,t)?[PT.at(w,t)]:PT.lit(m,w,t)).some(q=>q[0]==x&&q[1]==y)),
 /* one beat: null if caught */
 go:(m,s,d)=>{const x=s.x+d[0],y=s.y+d[1],c=PT.cell(m,x,y);if(c=='#')return undefined;if(c=='X'&&m.need&&!s.i)return undefined;const t=s.t+1;let o=s.o,i=s.i;if('abc'.includes(c)&&(d[0]||d[1]))o=c;if(c=='o')i=1;
  if(m.w.some(w=>w.w!==o&&(e=>e[0]==s.x&&e[1]==s.y)(PT.at(w,t))&&(e=>e[0]==x&&e[1]==y)(PT.at(w,s.t))))return null;return PT.seen(m,x,y,o,t)?null:{x,y,t,o,i}},
 solve:m=>{const[sx,sy]=PT.find(m,'S'),L=m.w.reduce((a,w)=>{let b=w.p.length,g=(p,q)=>q?g(q,p%q):p;return a*b/g(a,b)},m.dark?m.dark[2]:1),k=s=>[s.x,s.y,s.t%L,s.o,s.i].join(),q=[[{x:sx,y:sy,t:0,o:m.o||'-',i:0},'']],seen=new Set([k(q[0][0])]);for(let j=0;j<q.length;j++){const[s,p]=q[j];if(PT.cell(m,s.x,s.y)=='X')return{p,n:q.length};for(const[c,d]of[['l',[-1,0]],['r',[1,0]],['u',[0,-1]],['d',[0,1]],['w',[0,0]]]){const z=PT.go(m,s,d);if(z&&!seen.has(k(z))){seen.add(k(z));q.push([z,p+c])}}}return null}};
if(typeof module!='undefined')module.exports=PT;
