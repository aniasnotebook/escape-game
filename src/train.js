/* SPOILERS. Monsieur Demain: how this story is played, and its riddles. Words and right answers come from src/stories/2-train.js (X.jeu), written by studio/train/jeu.mjs.
   A card is called here by its name in studio/train/histoire.mjs; N gives its number. */
{const X=STORIES.t,N=X.nb,J=X.jeu,TE=X.noms.TENUES,MM=X.noms.MAINS,nomDe=Object.fromEntries(Object.entries(N).map(([k,v])=>[v,k])),
 vu=k=>k.split('&').every(x=>x.endsWith('!')?S().done.includes(N[x.slice(0,-1)]):S().seen.includes(N[x])),two=t=>[t,t],
 sert=i=>!(['manteau','poincon'].includes(i)&&vu('aiguilleur!')),
 tenues=()=>['veston',...['blouse','gilet','veste','manteau'].filter(i=>vu(i)&&sert(i))],mains=()=>['rien',...['draps','plateau','recu','poincon'].filter(i=>vu(i)&&sert(i))],
 B=(t,f,a,c='',dis=0,x='')=>`<button data-x="${f}" data-a="${a}" class="${c}" ${dis?'disabled':''} ${x}>${nb(t)}</button>`,
 pt=(d,t)=>`<p class="tr-dit${d.err?' faux':''}" aria-live="polite">${d.err?nb(d.err):nb(t)}</p>`,
 va=i=>{D=null;if(S().seen.includes(N[i])){V={n:N[i]};sfx.flip();return overlay()}take(N[i]);pose((X.sac.avec[N[i]]||[]).filter(n=>!S().seen.includes(n)))},
 juste=i=>{const s=S();s.no=0;if(!s.done.includes(N[i])){s.done.push(N[i]);log(N[i],{m:1})}sfx.lock();save();if(J[i].reussi){winM(N[i]);if(J[i].va)D.go=N[J[i].va];return overlay()}va(J[i].va)},
 rouge=(r,i)=>{const back={V:{n:N[i]},D:{k:'mach',n:N[i]}};if(S().seen.includes(N[r])){V={n:N[r],back};D=null;sfx.no();return overlay()}rate(N[r],back)},
 rend=(i,r)=>{if(!r)return juste(i);if(r.startsWith('r_'))return rouge(r,i);D.err=r;sfx.bad();blind();save();overlay()};
 const rooms={};for(const i in X.zones){const q=X.zones[i];rooms[N[i]]={crop:q.crop,fx:50,z:Object.entries(J[i].fouille).map(([k,v])=>[...q.z[k],v[0]=='-'?two(nb(v.slice(1))):N[v]])}}
 const aller=(i,t,k)=>!vu(i)&&[nb(t),{'data-x':'tva','data-a':i}];
 Object.assign(X,{sac:{rooms,what:{},show:{},more:{},wait:{},faux:{},porte:1,cibles:()=>[],fini:Object.fromEntries(['blouse','gilet','veste','manteau','draps','plateau','recu','poincon'].map(i=>[N[i],0])),dit:{deja:two('A servi'),que:()=>two('')},aller:Object.fromEntries(Object.values(J).filter(c=>c.va).map(c=>[N[c.va],two(c.va=='retour'?'Rentrer au wagon-lits':'Continuer')])),
   /* cards that a riddle needs again come back from the discard by themselves, once the shared code knows `rend` */
   rend:Object.fromEntries(Object.entries({quai:['demandes','plan'],porte66:['demandes'],resto:['plan','consignes'],fourgon:['consignes'],aiguilleur:['valise','cuisine','deposition'],salon:['mot','service'],neuf:['plan'],lettre:['caisse','deposition','journal','page','ordre']}).map(([i,l])=>[N[i],l.map(x=>N[x])])),
   avec:Object.fromEntries(Object.entries(J).filter(([,c])=>c.avec).map(([i,c])=>[N[i],c.avec.map(x=>N[x])])),lieux:{},
   mur:{large:{w:1920,h:1080,s:[200,90,1720,960],i:'trwall'},haut:{w:1000,h:1500,s:[70,80,930,1420],i:'trwallt'}},
   servi:{[N.manteau]:()=>!sert('manteau'),[N.poincon]:()=>!sert('poincon')},
   boutons(n){const i=nomDe[n],c=J[i],o=[];if(!c)return o;
    if(rooms[n])o.push([nb(reste(n)?'Fouiller':'Regarder encore'),{'data-act':'fouille','data-n':n}]);
    if(c.bouton&&!vu(i+'!'))o.push(i=='salon'&&!vu('mot!')?['Relire le mot de la valise',{'data-x':'tmot'}]:[nb(c.bouton),{'data-act':'openM','data-n':n}]);
    if(c.apres){const a=!vu('armoire')?aller('armoire',c.apres.armoire):aller('couloir',c.apres.couloir);if(a)o.push(a)}
    if(i=='armoire'&&vu('blouse&gilet&veste&demandes')){const a=aller('couloir',J.c67.apres.couloir);if(a)o.push(a)}
    if(c.suite){const a=aller(c.suite[0],c.suite[1]);if(a)o.push(a)}return o},
   etapes(n){const q=(X.ind[nomDe[n]]||[]).find(([k])=>!vu(k));return q?[q[0],...q[1].map(nb)]:0},
   ordre:X.suivi.map(([k,h])=>[k,h])}});
 /* the next thing to do, in the order of the story */
 X.sac.ou=()=>{const x=X.suivi.find(([k,h])=>!vu(k)&&vu(h));return x?N[x[1]]:0};
 /* ---- riddles: one frame, the inside changes ---- */
 const ligne=(t,l,cle,v)=>`<fieldset class="tr-l"><legend>${nb(t)}</legend>${l.map(([k,x])=>B(x,'tc',cle+'|'+k,'',0,`aria-pressed="${v[cle]===String(k)}"`)).join('')}</fieldset>`,
  fini_=(t,ok)=>B(t||'C’est notre réponse','tok','','main',!ok),
  V_=d=>LM(d,{}),
  presenter=(d,i,c)=>{const v=V_(d),p=c.pres,M=i=='salon'?p.mains.map(m=>[m,MM[m]||m]):mains().map(m=>[m,MM[m]]),maj=x=>x[0].toUpperCase()+x.slice(1);return`${pt(d,p.q)}<div class="tr-glace">${ligne('Votre tenue',tenues().map(t=>[t,maj(TE[t])]),'t',v)}${ligne('Dans vos mains',M.map(([a,b])=>[a,maj(b)]),'m',v)}${p.dits?ligne('Ce que vous dites',p.dits.map((x,k)=>[k,x]),'d',v):''}</div>${fini_('Se présenter',v.t&&v.m&&(!p.dits||v.d))}`},
  notes=(i)=>{const b=C(N[i]).back;return b?`<details class="tr-notes" open><summary>${i=='couloir'?'Vos notes':'Au dos'}</summary><div>${L(b).split('<br>').map(x=>`<p>${nb(x)}</p>`).join('')}</div></details>`:''};
 const ECR={
  couloir:(d,c)=>notes('couloir')+presenter(d,'couloir',c),porte66:(d,c)=>presenter(d,'porte66',c),fourgon:(d,c)=>presenter(d,'fourgon',c),salon:(d,c)=>presenter(d,'salon',c),
  quai:(d,c)=>{const v=V_(d),W=[['tasse','Une tasse vide'],['bagages','Un carton à chapeau, sur une petite valise rouge'],['','Rideau tiré'],['','Rideau tiré'],['carafe','Une carafe d’eau'],['','Rideau tiré'],['couv','Deux couvertures pliées'],['reveil','Un gros réveil']];return`${pt(d,c.q.replace(', en partant de la gauche','')) }<div class="tr-wag"><div>${W.map(([k,t],j)=>`<button data-x="tc" data-a="f|${j+1}" aria-pressed="${v.f==j+1}" aria-label="${j+1}e fenêtre : ${t}"><svg viewBox="0 0 100 120">${FEN(k)}</svg></button>`).join('')}</div><p><span>vers l’arrière</span><span>vers la locomotive ▸</span></p></div>${fini_('Attendre ici',v.f)}`},
  resto:(d,c)=>{const v=V_(d),m=v.h==null?0:+v.h,maj=x=>x[0].toUpperCase()+x.slice(1);return`${pt(d,c.tun.q)}<div class="tr-heure">${B('−5','th','-5','',0,'aria-label="Cinq minutes plus tôt"')}${B('−','th','-1','',0,'aria-label="Une minute plus tôt"')}<output>22 h ${String(m).padStart(2,'0')}</output>${B('+','th','1','',0,'aria-label="Une minute plus tard"')}${B('+5','th','5','',0,'aria-label="Cinq minutes plus tard"')}</div><div class="tr-glace">${ligne('Votre tenue',tenues().map(t=>[t,maj(TE[t])]),'t',v)}${ligne('Ce que vous prenez au passage',c.tun.choses.map((x,k)=>[k,maj(x)]),'m',v)}</div>${fini_('Se lever à 22 h '+String(m).padStart(2,'0'),v.t&&v.m)}`},
  six:(d,c)=>{const v=V_(d);v.dt=v.dt||[];return`${pt(d,c.q)}<div class="tr-six">${c.val.map((x,k)=>`<button data-x="tc" data-a="k|${k+1}" aria-pressed="${v.k==k+1}" aria-label="Valise ${k+1}, étiquette ${x[0]}"><svg viewBox="0 0 160 120">${VAL(k)}</svg><b>${x[0]}</b></button>`).join('')}</div>${v.k?`<div class="tr-fiche"><svg viewBox="0 0 160 120">${VAL(v.k-1)}</svg><div><p><b>Étiquette : ${c.val[v.k-1][0]}</b></p>${c.val[v.k-1].slice(1).map(x=>`<p>${nb(x)}</p>`).join('')}</div></div>`:''}<fieldset class="tr-l"><legend>Les deux détails</legend>${c.dets.map((x,k)=>B(x[0].toUpperCase()+x.slice(1),'td',k,'',0,`aria-pressed="${v.dt.includes(k)}"`)).join('')}</fieldset>${fini_('Ouvrir cette valise',v.k&&v.dt.length==2)}`},
  mot:(d,c)=>{const v=V_(d);return`${pt(d,c.q)}<div class="tr-glace">${ligne('C’est…',c.qui.map((x,k)=>[k,x]),'a',v)}${ligne('À 22 h 51, il sera…',c.ou.map((x,k)=>[k,x]),'b',v)}</div>${fini_('',v.a&&v.b)}`},
  aiguilleur:(d,c)=>{const v=V_(d),m=+(v.mi||0);return`${pt(d,c.q)}<div class="tr-heure">${B('−','tm','-1','',m<1,'aria-label="Une minute de moins"')}<output>${m} minute${m>1?'s':''} d’avance</output>${B('+','tm','1','',m>29,'aria-label="Une minute de plus"')}</div>${ligne('La montre a été réglée sur…',c.causes.map((x,k)=>[k,x]),'a',v)}${fini_('',m&&v.a)}`},
  retour:(d,c)=>{const v=V_(d);return`${pt(d,c.q)}<div class="tr-portes">${[61,62,63,64,65,66,67,68].map(k=>B(k,'tc','p|'+k,'',0,`aria-pressed="${v.p==k}"`)).join('')}</div>${fini_('Entrer',v.p)}`},
  chambre:(d,c)=>{const v=V_(d);return`${pt(d,c.q)}<div class="tr-papier">${L(C(N.rapport).doc)}</div>${ligne('Vos bagages',c.bag.map((x,k)=>[k,x[0].toUpperCase()+x.slice(1)]),'g',v)}${fini_('L’ouvrir',v.g)}`},
  cacher:(d,c)=>{const v=V_(d);v.c=v.c||[];return`${pt(d,c.q)}<fieldset class="tr-l tr-tout"><legend>En vue, dans votre compartiment</legend>${c.choses.map((x,k)=>B(x[0].toUpperCase()+x.slice(1),'tl',k,v.c.includes(k)?'parti':'',0,`aria-pressed="${v.c.includes(k)}"`)).join('')}</fieldset>${fini_('Ouvrir la porte',1)}`},
  delmas:(d,c)=>{const v=V_(d);return`${pt(d,'Choisissez vos trois réponses.')}${c.qs.map(([q,a],j)=>ligne(q,a.map((x,k)=>[k,x]),'q'+j,v)).join('')}${fini_('Lui répondre',v.q0&&v.q1&&v.q2)}`},
  neuf:(d,c)=>{const v=V_(d);v.s=v.s||Array(9).fill(null);const P=['Locomotive','Fourgon','Cuisine','Restaurant'],lib=c.geste.map((_,k)=>k).filter(k=>!v.s.includes(k));return`${pt(d,c.q)}<div class="tr-neuf"><ol>${v.s.map((g,k)=>`<li><button data-x="ts" data-a="${k}" aria-pressed="${d.o==k}" class="${g==null?'vide':''}"><em>23 h ${String(8+k).padStart(2,'0')}</em><span>${g==null?'…':nb(c.geste[g][1])}</span>${g==null?'':`<small>${P[c.geste[g][0]]}</small>`}</button></li>`).join('')}</ol><div><p>Les gestes</p>${lib.map(k=>`<button data-x="tg" data-a="${k}"><span>${nb(c.geste[k][1])}</span><small>${P[c.geste[k][0]]}</small></button>`).join('')}</div></div><details class="tr-notes"><summary>Ce que nous savons</summary><div>${L(C(N.neuf).doc)}</div></details>${fini_('Le plan est prêt',!v.s.includes(null))}`},
  lettre:(d,c)=>{const v=V_(d);let j=-1;return`${pt(d,'Touchez un blanc de la lettre, puis choisissez les mots.')}<div class="tr-lettre"><p>${c.trous.map(([t,a])=>{let o=nb(t).replace(/^ /,' ');if(a){j++;const k=j;o+=`<button data-x="to" data-a="${k}" aria-expanded="${d.o==k}" class="${v['l'+k]==null?'vide':'plein'}">${v['l'+k]==null?'\u00a0'.repeat(18):nb(a[+v['l'+k]])}</button>`}return o}).join('')}</p>${d.o!=null?`<ul>${c.trous.filter(x=>x[1])[d.o][1].map((x,k)=>`<li>${B(x,'tc','l'+d.o+'|'+k,'',0,`aria-pressed="${v['l'+d.o]==k}"`)}</li>`).join('')}</ul>`:''}</div>${fini_('Glisser la lettre dans la valise',c.trous.filter(x=>x[1]).every((_,k)=>v['l'+k]!=null))}`}};
 MA.train={html:d=>{const i=nomDe[d.n];return`<div class="tr ec-${i}">${ECR[i](d,J[i])}</div>`}};
 const set=f=>{f(S().m[D.n]);D.err='';sfx.click();save();overlay()};
 const bascule=(l,k)=>{const j=l.indexOf(k);j<0?l.push(k):l.splice(j,1)};
 Object.assign(DO,{tva:va,tmot(){const s=S();if(s.out.includes(N.mot)){s.out=s.out.filter(x=>x!=N.mot);s.table.push(N.mot)}V={n:N.mot};D=null;sfx.flip();save();overlay()},
  tc(a){const[k,x]=a.split('|');set(v=>v[k]=x);if(k[0]=='l'&&D?.o!=null){D.o=null;overlay()}},td(a){set(v=>{bascule(v.dt,+a);if(v.dt.length>2)v.dt.shift()})},tl(a){set(v=>bascule(v.c,+a))},
  th(a){set(v=>v.h=String(Math.max(0,Math.min(30,+(v.h||0)+ +a))))},tm(a){set(v=>v.mi=String(Math.max(0,Math.min(30,+(v.mi||0)+ +a))))},
  ts(a){const d=D,v=S().m[d.n];a=+a;if(d.o!=null&&d.o!=a){[v.s[d.o],v.s[a]]=[v.s[a],v.s[d.o]];d.o=null}else if(d.o==a){v.s[a]=null;d.o=null}else d.o=a;d.err='';sfx.click();save();overlay()},
  tg(a){const d=D,v=S().m[d.n],k=d.o!=null?d.o:v.s.indexOf(null);if(k<0)return;v.s[k]=+a;d.o=null;d.err='';sfx.lay();save();overlay()},
  to(a){D.o=D.o==+a?null:+a;D.err='';sfx.click();overlay()},
  tok(){const i=nomDe[D.n],c=J[i],v=S().m[D.n],p=c.pres;let r;
   if(p){const q=[v.t,v.m,p.dits?+v.d:0];r=q[0]==p.ok[0]&&q[1]==p.ok[1]&&(!p.dits||q[2]==p.ok[2])?0:p.faux(q)}
   else if(i=='lettre'){const k=c.trous.filter(x=>x[1]).filter((x,j)=>+v['l'+j]!=x[2]).length;if(!k){S().done.push(N.lettre);return acts.finish()}r=c.faux(k)}
   else r={quai:()=>c.juge(+v.f),resto:()=>c.tun.juge(['22:'+String(+(v.h||0)).padStart(2,'0'),v.t,+v.m]),six:()=>c.juge([+v.k,v.dt]),mot:()=>c.juge([+v.a,+v.b]),aiguilleur:()=>c.juge([+v.mi,+v.a]),retour:()=>c.juge(+v.p),chambre:()=>c.juge(+v.g),cacher:()=>c.juge(v.c),delmas:()=>c.juge([+v.q0,+v.q1,+v.q2]),neuf:()=>c.juge(v.s)}[i]();
   rend(i,r)}});
 /* small drawings, until the painted ones arrive */
 const I_='stroke="#1c1b1a" stroke-width="3" stroke-linejoin="round"',
 FEN=k=>`<rect x="4" y="4" width="92" height="112" rx="5" fill="#7a4a2c" ${I_}/><rect x="13" y="13" width="74" height="94" fill="#f7d98a" ${I_}/>`+({'':`<path d="M13 13h74v94h-74z" fill="#8d3b45" ${I_}/><path d="M26 13q-4 46 2 94M44 13q5 50-1 94M62 13q-5 44 1 94M76 13q4 52-1 94" fill="none" stroke="#5f2430" stroke-width="3"/>`,
  tasse:`<path d="M34 78h28q0 20-14 20t-14-20z" fill="#fff" ${I_}/><path d="M62 82q12 0 8 9-4 5-11 2" fill="none" ${I_}/><path d="M28 101h40" ${I_}/>`,
  bagages:`<rect x="24" y="76" width="52" height="28" rx="3" fill="#b5352f" ${I_}/><path d="M42 76v-7h16v7" fill="none" ${I_}/><path d="M28 50h44v24h-44z" fill="#7fc4b4" ${I_}/><path d="M24 42h52v10h-52z" fill="#96d4c5" ${I_}/>`,
  carafe:`<path d="M42 46h16l-2 18q16 8 14 24-2 14-20 14t-20-14q-2-16 14-24z" fill="#cfe6ef" ${I_}/><path d="M32 84q18 6 36 0-1 17-18 17t-18-17z" fill="#8fc3da"/>`,
  couv:`<rect x="20" y="82" width="60" height="20" rx="6" fill="#5b7fa8" ${I_}/><rect x="23" y="62" width="54" height="20" rx="6" fill="#d9a441" ${I_}/>`,
  reveil:`<circle cx="50" cy="74" r="24" fill="#f4ead2" ${I_}/><path d="M50 74V58M50 74l11 7M34 52l-8-8M66 52l8-8M36 96l-6 8M64 96l6 8" fill="none" ${I_}/>`}[k]||''),
 VAL=k=>{const gris=[1,0,1,0,0,1][k],neige=[0,1,0,1,1,0][k];return`<path d="M62 32v-10q0-6 6-6h24q6 0 6 6v10" fill="none" stroke="${k==1?'#e8dcc0':'#5b3a20'}" stroke-width="7"/>${[3,5].includes(k)?'<path d="M74 12l-3 9M80 12l-3 9M86 12l-3 9" stroke="#f0e2c4" stroke-width="2.6"/>':''}<rect x="14" y="32" width="132" height="76" rx="6" fill="#8a5a30" ${I_}/><path d="M14 56h132" ${I_}/>${gris?'<path d="M15 33h130v22h-130z" fill="#5a5450" opacity=".62"/><path d="M26 40h3M44 46h3M63 38h3M88 47h3M108 39h3M128 46h3" stroke="#2b2724" stroke-width="3"/>':''}<rect x="72" y="52" width="16" height="12" fill="#d8b25e" ${I_}/>${k==2?'<path d="M40 32v76M46 32v76M14 84h132" stroke="#e5d3a4" stroke-width="5"/>':''}${k==4?'<path d="M36 32v76" stroke="#3a2413" stroke-width="10"/><rect x="30" y="62" width="12" height="12" fill="none" stroke="#d8b25e" stroke-width="3"/>':''}${neige?(k==4?'<path d="M50 32q8-9 18-3 9-6 17 1 12-4 20 2z" fill="#fff" stroke="#9fb4c4" stroke-width="2"/>':'<path d="M14 32q2-7 12-6 9 1 10 6zM124 32q3-7 12-6 9 1 10 6zM14 108q0-9 8-9t10 9zM128 108q1-9 9-9t9 9z" fill="#fff" stroke="#9fb4c4" stroke-width="2"/>'):''}${k==2?'<path d="M8 110q70-7 148 0-70 9-148 0z" fill="#9cc2d4" opacity=".8"/>':''}<rect x="98" y="70" width="38" height="24" fill="#f4ead2" ${I_}/>`};
}
