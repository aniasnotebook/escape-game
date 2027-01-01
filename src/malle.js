/* machines of the attic trunk: the odd book on a shelf, and a room label to hang on its nail */
MA.dos={html:(d,m)=>`<p>${d.err||L(m.say)}</p><div class="dosl-">${m.b.map((t,i)=>`<button data-x="dos" data-a="${i}" aria-pressed="${d.s===i}" style="--i:${i}"><span>${L(t)}</span></button>`).join('')}</div><span class="acts"><button class="main" data-act="tryM" ${d.s==null?'disabled':''}>${L(['Take this book out','Sortir ce livre'])}</button></span>`,ok:(d,m)=>{if(d.s==m.a)return true;S().m[d.n]=d.s;d.s=null;return false}};
DO.dos=a=>{D.s=+a;D.err='';sfx.lay();overlay();$(`[data-x="dos"][data-a="${a}"]`,ov)?.focus({preventScroll:true})};
const ETQ=(n,r=0)=>`<span class="etq-" style="rotate:${r*90}deg"><b>${n}</b></span>`;
MA.clou={html:(d,m)=>{d.r=S().m[d.n]=S().m[d.n]??2;return`<p>${d.err||L(m.say)}</p><div class="clous-"><div><i></i>${ETQ(7)}</div><div><i></i>${ETQ(9,d.r)}</div></div><span class="acts"><button data-x="clou" data-a="1">${T('quarter')}</button><button class="main" data-act="tryM">${L(['Hang it up','Accrocher'])}</button></span>`},ok:d=>d.r%4==0};
DO.clou=()=>{D.r=S().m[D.n]=(D.r+1);D.err='';sfx.flip();save();overlay();$('[data-x="clou"]',ov)?.focus({preventScroll:true})};
MA.bandes=MA.strips;OV.etq=(c,done)=>`<div class="paire-">${ETQ(7)}${ETQ(9,done?0:2)}</div>`;
