/* Helpers shared by the stories. The fields of a story are explained in .claude/skills/escape-game-story/references/story-format.md */
const row=(a)=>`<table>${a.map(r=>`<tr>${r.map(c=>`<td>${c}</td>`).join('')}</tr>`).join('')}</table>`;
/* one line of a cast list: portrait number i of the strip img/<k>.jpg that holds N pictures; '#5' prints the number 5 instead; '' prints no picture */
const who=(k,N,i,n,t)=>k[0]=='#'?`<div class="who nb"><i>${k.slice(1)}</i><p><b>${n}</b> ${t}</p></div>`:!k?`<div class="who np"><p><b>${n}</b> ${t}</p></div>`:`<div class="who"><i class="pf" style="background-image:url(img/${k}.jpg);background-size:${N*100}% 100%;background-position:${i*100/(N-1)}% 0"></i><p><b>${n}</b> ${t}</p></div>`;
const dial=(h,m)=>{const a=(h%12+m/60)*Math.PI/6,b=m*Math.PI/30,p=(t,r)=>`${(25+r*Math.sin(t)).toFixed(1)} ${(25-r*Math.cos(t)).toFixed(1)}`;return`<svg viewBox="0 0 50 50" role="img" aria-label="${h}:${String(m).padStart(2,'0')}"><circle cx="25" cy="25" r="22"/>${[...Array(12)].map((_,i)=>`<path d="M${p(i*Math.PI/6,i%3?18.5:16)}L${p(i*Math.PI/6,21)}"/>`).join('')}<path class="hh" d="M25 25L${p(a,10.5)}"/><path class="mm" d="M25 25L${p(b,16.5)}"/></svg>`};
const DIALS=t=>`<span class="dials3">${dial(10,47)}${dial(3,20)}${dial(7,5)}</span>${t}`;
const STORIES={};
