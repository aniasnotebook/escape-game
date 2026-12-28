/* The screens of Escapade. The game itself (stories, rules, machines, saving) lives in ../../src/app.js: it calls render()
   whenever something changes, and buttons speak to it through data-act and the other data- attributes. */
import {createRoot,type Root} from 'react-dom/client';import {flushSync,createPortal} from 'react-dom';import './index.css';import * as React from 'react';
import {PauseIcon as Pause,PlayIcon as Play,LightbulbIcon as Hint,NotebookIcon as Note,GearSixIcon as Mach,CardsIcon as Deck,SlidersHorizontalIcon as Sliders,XIcon as Close,ArrowLeftIcon as Back,CaretRightIcon as Next,CaretLeftIcon as Prev,ArrowsClockwiseIcon as Turn,BackspaceIcon as Del,CheckIcon as Ok,SquaresFourIcon as Tidy,TrayArrowDownIcon as Bin,BriefcaseIcon as Bag,EyeglassesIcon as Glass,ArrowRightIcon as Go,DownloadSimpleIcon as Inst} from '@phosphor-icons/react';
import {Button} from '@/components/ui/button';import {Switch} from '@/components/ui/switch';import {ToggleGroup,ToggleGroupItem} from '@/components/ui/toggle-group';
import {Dialog,DialogContent,DialogTitle,DialogDescription} from '@/components/ui/dialog';

let E:any,root:Root,rev=0;                       /* E: what the game shares; rev: how many times it asked for a new picture */
const ov=()=>document.getElementById('ov')!;
const amp=(v:number,a=0,b=1)=>Math.min(b,Math.max(a,v)),calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
const EASE='cubic-bezier(.2,.8,.3,1)',R=1340/800;
/* pieces of page written by the game: cards, machines, texts */
const Raw=({html,r,...p}:any)=>{const el=React.useRef<HTMLDivElement>(null);React.useLayoutEffect(()=>{el.current!.innerHTML=html},[html,r]);return<div ref={el} {...p}/>};
const Thumb=React.memo(({n,html}:{n:number,html:string})=><Raw html={html} className="thumb" data-n={n}/>);
const small=(n:number)=>E.card(n,{thumb:1});
const Rich=({html,...p}:any)=><p {...p} dangerouslySetInnerHTML={{__html:html}}/>;

const Mark=()=><h1 className="wm" aria-label="Escapade">escapa<svg viewBox="0 0 104 150" aria-hidden="true"><path d="M70 8q0-6 6-6h16q6 0 6 6v134q0 6-6 6H44a40 40 0 0 1-38-40V88a40 40 0 0 1 38-40h26z" fill="var(--foreground)"/><path d="M76 60H46A29 29 0 0 0 18 88v20a29 29 0 0 0 28 28h30z" fill="var(--background)"/><path d="M82 55q0-4-4-3L43 62q-5 1.500-5 7v58q0 5 5 6l35 11q4 1 4-3z" fill="#8b6cf6" stroke="#0b0b0b" strokeWidth="6" strokeLinejoin="round"/><circle cx="49" cy="99" r="5.500" fill="#0b0b0b"/><path d="M72 76v-9l-10 3" fill="none" stroke="#fffbea" strokeWidth="5" strokeLinecap="round" strokeLinejoin="round"/></svg>e</h1>;
const Stars=({n}:{n:number})=><span className="stars" role="img" aria-label={n+'/5'} dangerouslySetInnerHTML={{__html:E.stars(n)}}/>;

/* home: what Escapade is, then one poster for each adventure. The posters are the only drawings and the only way in: no other button */
const under=(k:string)=>{const g=E.G.s[k];return g&&g.seen.length>1&&!g.end?g:null};
const poster=(k:string)=>{const s=E.STORIES[k],p=s.poster||{};return{s,bg:p.bg||s.theme.d,ink:p.ink||'#fff',at:p.at||'50% 50%'}};
const says=(t:string)=>(t.match(/[^.?!]+[.?!]*/g)||[t]).map((x,i)=><React.Fragment key={i}>{i>0&&' '}<i>{x.trim()}</i></React.Fragment>);   /* a sentence stays on one line when it can */
/* the manor and the train share a night sky: another poster stands between them */
const ORDER=['p','m','l','t'],rank=(k:string)=>(ORDER.indexOf(k)+99)%99;
function Home(){const{T,L,G,STORIES}=E,ks=Object.keys(STORIES).sort((a,b)=>rank(a)-rank(b)),begun=ks.some(k=>G.s[k]?.seen.length>1||G.best[k]),o=begun?[...ks.filter(k=>k!='p'),'p']:['p',...ks.filter(k=>k!='p')];
 return<div className="home"><header className="hello-"><Mark/><h2>{T('homeT')}</h2><p>{says(T('homeP'))}</p><Button size="icon" variant="ghost" aria-label={T('settings')} className="rb" data-act="settings"><Sliders weight="bold"/></Button></header>
 <main className="wall">{o.map(k=>{const{s,bg,ink,at}=poster(k),on=under(k),b=G.best[k];return<button key={k} data-pg={k} className="po-" style={{background:bg,color:ink}} aria-label={L(s.name)}><span className="art-" style={{backgroundImage:`url(img/${s.cover}.jpg)`,backgroundPosition:at}}/><span className="tt-">{L(s.name)}</span><span className="hd-">{says(L(s.tagline))}</span><span className="cr-">{on?<><b>{T('cont')}</b><span>{on.free?'':E.left(on)}</span></>:b?<><Stars n={b}/><span>{T('solved')}</span></>:<><span>{L(s.when)}</span><span>{Object.keys(s.cards).length} {T('cardsN')}</span></>}</span></button>})}</main></div>}
function Case(){const{T,L,G,PG:k}=E,{s,at}=poster(k),g=G.s[k],on=under(k),end=g&&g.end;
 return<div className="case-"><div className="pic-" style={{backgroundImage:`url(img/${s.cover}.jpg)`,backgroundPosition:at}}/><Button size="icon" variant="ghost" aria-label={T('backH')} className="rb bk" data-act="home"><Back weight="bold"/></Button><section><p className="wh-">{L(s.when)}</p><h2>{L(s.name)}</h2><p className="bl">{L(s.pitch)}</p><p className="fx">{on&&!on.free?<span>{E.left(on)} {T('leftT')}</span>:<><span>{Object.keys(s.cards).length} {T('cardsN')}</span>{k!='p'&&!on&&<span>{T(G.mode)}</span>}</>}</p>
 <div className="go-"><Button className={'main- '+k} data-go={k}><Play weight="fill"/>{T(end?'see':on?'cont':'playB')}</Button>{(on||end)&&<Button variant="secondary" className="wide-" data-re={k}>{T(end?'replay':'again')}</Button>}</div></section></div>}

/* the floor: cards lie side by side until somebody moves them; a moved card keeps its place when the screen turns */
const pile=()=>document.querySelector('.bin');
const onPile=(x:number,y:number)=>{const b=pile()?.getBoundingClientRect();return!!b&&x>b.left-16&&x<b.right+16&&y>b.top-16&&y<b.bottom+16};
function Floor(){const s=E.S(),cards:number[]=s.table,pos=s.pos||{},top:number[]=s.top||[],el=React.useRef<HTMLElement>(null),[box,sbox]=React.useState([0,0]),drag=React.useRef<any>(null),moved=React.useRef(false);
 React.useLayoutEffect(()=>{const e=el.current!,f=()=>sbox([e.clientWidth,e.clientHeight]),o=new ResizeObserver(f);o.observe(e);f();return()=>o.disconnect()},[]);
 React.useEffect(()=>{const h=el.current!,f=(e:TouchEvent)=>{if(drag.current&&e.cancelable)e.preventDefault()};h.addEventListener('touchmove',f,{passive:false});return()=>h.removeEventListener('touchmove',f)},[]);
 /* side by side while the cards stay large enough to be told apart; after that the rows overlap, as on a real table: a number and its picture always show */
 const[W,H]=box,n=Math.max(cards.length,W<H?4:3),g=Math.min(28,Math.max(8,W*.02)),good=Math.min(126,W/3.9);let cols=1,cw=0,lap=1;
 for(const o of[1,.85,.7,.58,.46,.36]){cols=1;cw=0;for(let c=1;c<=n;c++){const q=Math.ceil(n/c),w=Math.min((W-g*(c+1))/c,(H-g*(o<1?2:q+1))/((1+(q-1)*o)*R),420);if(w>cw+1){cw=w;cols=c}}lap=o;if(cw>=good)break}
 cw=Math.floor(cw);const ch=cw*R,fw=Math.max(1,W-cw),fh=Math.max(1,H-ch),rows=Math.ceil(cards.length/cols),sx=cw+g,sy=Math.min(ch+g,(H-2*g-ch)/Math.max(1,rows-1));
 const place=(c:number)=>{if(pos[c])return pos[c];const i=cards.indexOf(c),y=Math.floor(i/cols),k=lap<1?cols:Math.min(cols,cards.length-y*cols);return[amp((fw/2+(i%cols-(k-1)/2)*sx)/fw),amp((fh/2+(y-(rows-1)/2)*sy)/fh)]};
 const mv=(x:number,y:number)=>`translate(${x}px,${y}px)`;
 /* while a card is held it is moved directly, without redrawing the page: that is what keeps it under the finger */
 const over=(d:any,v:boolean)=>{if(d.over==v)return;d.over=v;d.el.classList.toggle('over-',v);pile()?.classList.toggle('on',v)};
 const end=(e?:any)=>{const d=drag.current;if(!d)return;drag.current=null;d.el.classList.remove('held','over-');pile()?.classList.remove('ready','on');el.current?.closest('.game-')?.classList.remove('moving');if(!moved.current)return;setTimeout(()=>{moved.current=false},0);
  if(e&&onPile(e.clientX,e.clientY))return E.discard(d.c);
  const on=e&&document.elementsFromPoint(e.clientX,e.clientY).map(q=>q.closest<HTMLElement>('.slot')).find(q=>q&&q!=d.el);if(on&&E.join(d.c,+on.dataset.card!)){d.el.style.transform=mv(d.px,d.py);return}
  const x=amp(d.nx/fw),y=amp(d.ny/fh);d.el.style.transform=mv(x*fw,y*fh);E.move(d.c,[x,y])};
 return<main ref={el} className="table lay">{W>0&&cards.map(c=>{const[x,y]=place(c);return<button key={c} className="slot" data-card={c} aria-label={`${c}. ${E.L(E.C(c).n)}`} style={{width:cw,height:ch,transform:mv(x*fw,y*fh),zIndex:top.indexOf(c)+2}}
  onPointerDown={e=>{if(e.button||drag.current)return;moved.current=false;drag.current={id:e.pointerId,c,el:e.currentTarget,x:e.clientX,y:e.clientY,px:x*fw,py:y*fh,nx:x*fw,ny:y*fh,over:false}}}
  onPointerMove={e=>{const d=drag.current;if(!d||d.id!=e.pointerId)return;const dx=e.clientX-d.x,dy=e.clientY-d.y;if(!moved.current){if(Math.hypot(dx,dy)<7)return;moved.current=true;try{d.el.setPointerCapture(e.pointerId)}catch{}d.el.classList.add('held');pile()?.classList.add('ready');el.current?.closest('.game-')?.classList.add('moving')}d.nx=d.px+dx;d.ny=d.py+dy;d.el.style.transform=mv(d.nx,d.ny);over(d,onPile(e.clientX,e.clientY))}}
  onPointerUp={end} onPointerCancel={()=>end()} onLostPointerCapture={()=>end()}
  onClickCapture={e=>{if(moved.current){moved.current=false;e.stopPropagation()}}}
  onKeyDown={e=>{const k=({ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]} as any)[e.key];if(!k)return;e.preventDefault();E.move(c,[amp(x+k[0]*24/fw),amp(y+k[1]*24/fh)])}}><Thumb n={c} html={small(c)}/></button>})}{!s.tip&&!E.st().guide&&cards.length>0&&cards.length<5&&<p className="tip">{E.T('tipX')}</p>}</main>}

/* one card, large: pinch or double tap to go closer, swipe for the next one, swipe down to close */
function Big({c,back,peek,lens,fresh,main,step,shut}:any){const el=React.useRef<HTMLDivElement>(null),v=React.useRef({k:1,x:0,y:0}),p=React.useRef(new Map<number,number[]>()),g=React.useRef<any>({}),last=React.useRef(0);
 const put=(soft=false)=>{const e=el.current!,{k,x,y}=v.current;e.style.transition=soft&&!calm()?'transform .2s':'none';e.style.transform=k==1&&!x&&!y?'':`translate(${x}px,${y}px) scale(${k})`;e.classList.toggle('near',k>1);if(main)E.near(k>1.2);if(k>1){const i=e.querySelector<HTMLImageElement>('.front>img'),u=i?.getAttribute('src')?.match(/^img\/(\w+)\.jpg$/)?.[1];if(i&&u&&E.HI.includes(u)){const w=new Image();w.onload=()=>{if(i.isConnected)i.src=w.src};w.src=`img/${u}_x.jpg`}}};
 const hold=()=>{const e=el.current!,q=v.current,mx=e.offsetWidth*(q.k-1)/2,my=e.offsetHeight*(q.k-1)/2;q.x=amp(q.x,-mx,mx);q.y=amp(q.y,-my,my)};
 const near=(k:number,cx:number,cy:number)=>{const b=el.current!.parentElement!.getBoundingClientRect(),q=v.current,ox=cx-b.left-b.width/2,oy=cy-b.top-b.height/2,f=k/q.k;q.x=ox-(ox-q.x)*f;q.y=oy-(oy-q.y)*f;q.k=k};
 React.useLayoutEffect(()=>{v.current={k:1,x:0,y:0};put();if(calm())return;const e=el.current!;
  if(peek||fresh)e.animate([{transform:'translateY(45vh) scale(.4)',opacity:.4},{transform:'none',opacity:1}],{duration:320,easing:EASE});
  else{const a=document.querySelector(`.table [data-card="${c}"]`)?.getBoundingClientRect(),b=e.getBoundingClientRect();if(a&&!g.current.seen)e.animate([{transform:`translate(${a.x+a.width/2-b.x-b.width/2}px,${a.y+a.height/2-b.y-b.height/2}px) scale(${a.width/b.width})`},{transform:'none'}],{duration:220,easing:EASE});else e.animate([{opacity:0},{opacity:1}],{duration:130})}g.current.seen=true},[c]);
 /* the browser must not take a finished swipe for a scroll still running: it would swallow the next tap */
 React.useEffect(()=>{const h=el.current!.parentElement!,f=(e:TouchEvent)=>{if(e.cancelable)e.preventDefault()};h.addEventListener('touchmove',f,{passive:false});return()=>h.removeEventListener('touchmove',f)},[]);
 React.useLayoutEffect(()=>{if((back||lens)&&v.current.k>1){v.current={k:1,x:0,y:0};put()}},[back,lens]);
 const mid=()=>{const a=[...p.current.values()];return[(a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2,Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1])]},still=peek||lens||back;
 /* a mouse wheel goes closer to the point under the arrow */
 React.useEffect(()=>{const h=el.current!.parentElement!,f=(e:WheelEvent)=>{if(still)return;e.preventDefault();const q=v.current,k=amp(q.k*Math.exp(-e.deltaY*(e.deltaMode?.05:.0018)),1,3.2);near(k,e.clientX,e.clientY);if(k<1.03)v.current={k:1,x:0,y:0};hold();put()};h.addEventListener('wheel',f,{passive:false});return()=>h.removeEventListener('wheel',f)},[still]);
 const n=c;return<div className="hold" onClick={e=>{if(g.current.slid){g.current.slid=false;e.stopPropagation()}}}
  onPointerDown={e=>{if(e.button||lens)return;p.current.set(e.pointerId,[e.clientX,e.clientY]);g.current={...g.current,slid:false,x:e.clientX,y:e.clientY,vx:v.current.x,vy:v.current.y,two:p.current.size>1,d:p.current.size==2?mid()[2]:0,k:v.current.k,tag:(e.target as Element).closest('[data-tag],[data-lab],[data-spot]')}}}
  onPointerMove={e=>{if(!p.current.has(e.pointerId))return;p.current.set(e.pointerId,[e.clientX,e.clientY]);const q=v.current,o=g.current,dx=e.clientX-o.x,dy=e.clientY-o.y;if(!o.slid){if(Math.hypot(dx,dy)<7)return;o.slid=true;try{e.currentTarget.setPointerCapture(e.pointerId)}catch{}}
   if(p.current.size==2){if(still)return;const m=mid();near(amp(o.k*m[2]/Math.max(1,o.d),1,4),m[0],m[1]);hold();put();return}if(o.two)return;if(q.k>1){q.x=o.vx+dx;q.y=o.vy+dy;hold()}else if(Math.abs(dx)>Math.abs(dy)){q.x=step?dx:0;q.y=0}else{q.x=0;q.y=shut?Math.max(0,dy):0}put()}}
  onPointerUp={e=>{if(!p.current.delete(e.pointerId))return;const q=v.current,o=g.current;if(p.current.size)return;if(o.two){g.current.two=false;if(q.k<1.05)v.current={k:1,x:0,y:0};put(true);return}
   if(!o.slid){if(o.tag||still)return;if(e.timeStamp-last.current<320){last.current=0;if(q.k>1)v.current={k:1,x:0,y:0};else{q.x=q.y=0;near(2.5,e.clientX,e.clientY);hold()}put(true)}else last.current=e.timeStamp;return}
   if(q.k>1)return;const sw=q.x,dn=q.y;v.current={k:1,x:0,y:0};if(Math.abs(sw)>60&&step){put();step(sw<0?1:-1)}else if(dn>90&&shut)shut();else put(true)}}
  onPointerCancel={e=>{p.current.delete(e.pointerId);if(v.current.k==1)v.current={k:1,x:0,y:0};put(true)}}><div className="mover" ref={el}><div className={`card big ${E.C(n).t}${back||peek?' turned':''}`} id={main?'big':undefined}><Raw className="front" html={peek?'':E.front(n,lens)} r={lens?1:0}/><Raw className="rear" html={E.backOf(n)}/></div></div></div>}

const wide=()=>innerWidth>=900&&innerWidth>innerHeight;
const Tool=({i:I,t,act,...p}:any)=><Button variant="ghost" className="tool" data-act={act} {...p}><span><I weight="fill"/></span>{t}</Button>;
function Look(){const{V,T,L}=E,s=E.S(),n=V.n,c=E.C(n),[w,sw]=React.useState(wide),onT=s.table.includes(n),two=w&&s.table.includes(V.two)&&V.two!=n?V.two:0,solid=c.t=='start'||c.t=='no'||V.peek,done=s.done.includes(n);
 React.useEffect(()=>{const f=()=>sw(wide());addEventListener('resize',f);return()=>removeEventListener('resize',f)},[]);
 const many=onT&&s.table.length>1&&!solid,step=many?(d:number)=>E.acts[d>0?'next':'prev']():null;
 const shut=()=>{if(solid&&!V.peek)return;const a=document.querySelector<HTMLElement>(`.table [data-card="${n}"]`),e=document.querySelector<HTMLElement>('.view .mover'),bg=document.querySelector<HTMLElement>('.view');if(V.peek||!a||!e||!bg||calm()){E.acts.closeV();a?.focus({preventScroll:true});return}if(bg.classList.contains('bye'))return;const A=a.getBoundingClientRect();e.style.transition='none';const B=e.getBoundingClientRect();bg.classList.add('bye');e.style.transform='';const m=e.animate([{transform:'none'},{transform:`translate(${A.x+A.width/2-B.x-B.width/2}px,${A.y+A.height/2-B.y-B.height/2}px) scale(${A.width/B.width})`}],{duration:190,easing:'ease-in',fill:'forwards'});m.onfinish=()=>{if(E.V===V)E.acts.closeV();a.focus({preventScroll:true})}};E.shut=shut;
 const main=c.t=='start'?<Button className="main-" data-act="begin" data-focus><Play weight="fill"/>{T('start')}</Button>:V.peek?<><Button className="main-" data-act="reveal" data-focus><Turn weight="bold"/>{T('turn')}</Button><Button variant="secondary" className="wide-" data-act="closeV">{T('back')}</Button></>:c.t=='no'?<Button className="main- bad" data-act="closeV" data-focus>{T('goOn')}</Button>:c.t=='end'&&!s.end?<Button className="main-" data-act={c.q?'quiz':'finish'}>{T(c.q?'answer':'jump')}</Button>:c.mach&&!done?<Button className="main-" data-act="openM" data-n={n}><Mach weight="fill"/>{c.act?L(c.act):T('use')}</Button>:null;
 const bar=(k:number,m:boolean)=><footer>{m&&many&&!two&&<Button variant="ghost" className="arw" data-act="prev" aria-label={T('prev')}><Prev weight="bold"/></Button>}<Tool i={Turn} t={T('turnS')} act="flip" data-n={k}/>{E.C(k).h&&<Tool i={Hint} t={T('hint')} act="hintN" data-n={k}/>}{m&&E.hasLens()&&<Tool i={Glass} t={L(E.st().glass)} act="lens" aria-pressed={!!V.lens} disabled={!!V.flip}/>}{s.table.includes(k)&&<Tool i={Bin} t={T('discard')} act="put" data-n={k}/>}{m&&many&&!two&&<Button variant="ghost" className="arw" data-act="next" aria-label={T('next')}><Next weight="bold"/></Button>}</footer>;
 const others=s.table.filter((x:number)=>x!=n&&x!=two);
 return<div className={'view'+(two?' n2':'')+(main?' hasm':'')} role="dialog" aria-modal="true" aria-label={V.peek?''+n:`${n}. ${L(c.n)}`} onClick={e=>{if((e.target as Element).matches('.view,.view>section')&&!solid)shut()}}>
  {!solid&&<Button variant="secondary" size="icon" className="x cx" aria-label={T('close')} onClick={shut}><Close weight="bold"/></Button>}
  {w&&!solid&&!V.lens&&others.length>0&&<aside><p>{T('compare')}</p><div>{others.map((k:number)=><button key={k} data-two={k} aria-label={T('compare')+' '+k}><Thumb n={k} html={small(k)}/></button>)}</div></aside>}
  <section><Big c={n} main peek={V.peek} back={V.flip} lens={V.lens} fresh={V.fresh} step={two?null:step} shut={solid&&!V.peek?null:shut}/><div className="under">{main&&<div className="ma">{main}</div>}{!solid&&bar(n,true)}</div></section>
  {two>0&&<section><Big c={two} back={V.flip2} fresh={false}/><div className="under">{bar(two,false)}</div></section>}</div>}

/* pop-up windows */
const Panel=({title,children,cls='',x=true,sub}:any)=>{const el=React.useRef<HTMLDivElement>(null);React.useLayoutEffect(()=>{const e=el.current;if(e&&!e.contains(document.activeElement))(e.querySelector<HTMLElement>('[data-focus]')||e.querySelector<HTMLElement>('.x')||e).focus({preventScroll:true})});
 return<Dialog open><DialogContent ref={el} container={ov()} showCloseButton={false} className={'pop dlg '+cls} onOpenAutoFocus={e=>e.preventDefault()} onCloseAutoFocus={e=>e.preventDefault()} onEscapeKeyDown={e=>e.preventDefault()} onInteractOutside={e=>{e.preventDefault();if(x&&e.type=='dismissableLayer.pointerDownOutside')setTimeout(()=>E.acts.closeD(),0)}}><DialogTitle className={title?'':'sr-only'}>{title||'Escapade'}{sub&&<small>{sub}</small>}</DialogTitle><DialogDescription className="sr-only">{title||'Escapade'}</DialogDescription>{x&&<Button size="icon" variant="ghost" aria-label={E.T('close')} className="rb x" data-act="closeD"><Close weight="bold"/></Button>}{children}</DialogContent></Dialog>};
const Rows=()=>{const{T,G}=E,g=E.at&&E.S();return<div className="rows"><label><span>{T('snd')}</span><Switch checked={G.snd} data-act="snd"/></label><label><span>{T('langs')}</span><ToggleGroup type="single" value={''+G.lang} className="seg-">{['English','Français'].map((x,i)=><ToggleGroupItem key={i} value={''+i} data-lng={i} lang={i?'fr':'en'}>{x}</ToggleGroupItem>)}</ToggleGroup></label>{!E.st()?.guide&&<label><span>{T('timeL')}</span><Switch checked={g?!g.free:G.mode=='timed'} data-act="limit"/></label>}</div>};
const Pick=({ns,at}:{ns:number[],at?:number})=><div className="pick">{ns.map(n=><button key={n} className={n==at?'on':''} data-pick={n} aria-label={''+n} aria-pressed={n==at}><Thumb n={n} html={small(n)}/></button>)}</div>;
function DeckP(){const{D,T}=E,left:number[]=E.deckLeft().sort((a:number,b:number)=>a-b),v=D.v||'',row=React.useRef<HTMLDivElement>(null);
 React.useLayoutEffect(()=>{const r=row.current!,i=v?left.findIndex(n=>v.length>1?n>=+v:(''+n).startsWith(v)):-1,e=r.children[i<0?0:i] as HTMLElement;if(e&&v)r.scrollTo({left:e.offsetLeft-r.clientWidth/2+e.offsetWidth/2,top:e.offsetTop-20,behavior:calm()?'auto':'smooth'})},[v]);
 return<Panel title={T('deckT')} cls="deckp"><p className="say-" aria-live="polite">{D.err||T('deckX')}</p><div className="backs" ref={row}>{left.map(n=><button key={n} data-peek={n} className={v==''+n?'on':''} aria-label={''+n}><span className="bk-"><Raw className="rear" html={E.backOf(n)}/></span><b>{n}</b></button>)}</div>
 <div className="pad-"><output>{v||'\u00a0'}</output>{[1,2,3,4,5,6,7,8,9].map(k=><Button key={k} variant="secondary" data-key={k}>{k}</Button>)}<Button variant="secondary" data-key="C" aria-label={T('wipe')}><Del weight="fill"/></Button><Button variant="secondary" data-key="0">0</Button><Button className="ok-" data-key="OK" disabled={!v} aria-label="OK"><Ok weight="bold"/></Button></div></Panel>}
function HintP(){const{D,T,L}=E,s=E.S(),n=D.n,h=n&&L(E.C(n).h),l=D.l||0,ns=[...[...s.table].reverse(),...[...s.out].reverse()].filter((k:number)=>E.C(k).h);
 return<Panel title={T('hintT')} cls="hintbox"><Pick ns={ns} at={n}/>{n?<><p className="nm- ">{n}. {L(E.C(n).n)}</p>{D.look&&l==0&&<p className="say-">{T('lookY')}</p>}<ol className="hints" aria-live="polite">{h.slice(0,l).map((x:string,i:number)=><li key={i} className={i==2?'sol':''}>{x}</li>)}</ol>{l<3&&<Button className="main-" data-lv={l+1}><Hint weight="fill"/>{T(l==0?'h1':l==1?'h2':'sol')}</Button>}</>:<><p className="say-">{T(D.no?'lookN':'hintX')}</p>{!D.no&&<Button className="main-" data-act="look"><Hint weight="fill"/>{T('look')}</Button>}</>}</Panel>}
function Panels(){const{D,T,L}=E,s=E.at&&E.S();switch(D.k){
 case'deck':return<DeckP/>;case'hint':return<HintP/>;
 case'pick':return<Panel title={T('machT')}>{D.ns.length?<Pick ns={D.ns}/>:<p className="say-">{T('noMach')}</p>}</Panel>;
 case'disc':return<Panel title={T('discT')}><p className="say-">{T(s.out.length?'discX':'disc0')}</p>{s.out.length>0&&<div className="pick">{[...s.out].reverse().map((n:number)=><button key={n} data-back={n} aria-label={''+n}><Thumb n={n} html={small(n)}/></button>)}</div>}</Panel>;
 case'settings':return<Panel title={T('settings')}><Rows/>{E.canInst()&&<Button variant="secondary" className="wide-" data-act="install"><Inst weight="bold"/>{T('inst')}</Button>}<Button variant="secondary" className="wide-" data-act="rules">{T('rules')}</Button></Panel>;
 case'pause':return<Panel title={T('pause')}><Button className="main-" data-act="closeD" data-focus><Play weight="fill"/>{T('resume')}</Button><Rows/><div className="two-"><Button variant="secondary" className="wide-" data-act="rules">{T('rules')}</Button><Button variant="secondary" className="wide-" data-act="home">{T('home')}</Button></div></Panel>;
 case'restart':return<Panel title={T('restart')}><p className="say-">{T('lost')}</p><Button className="main-" data-act="closeD" data-focus>{T('keep')}</Button><Button variant="secondary" className="wide-" data-act="dore">{T('again')}</Button></Panel>;
 case'notes':return<Panel title={T('notes')} cls="notes"><div className="sheet"><Raw html={E.body()} r={D}/><label className="nt-" htmlFor="notes">{T('yours')}</label><textarea id="notes" rows={4} placeholder={T('write')} defaultValue={s.notes||''} onChange={e=>E.write(e.target.value)}/></div></Panel>;
 case'msg':return<Panel title={D.h} x={!D.go||D.go==70}><Rich className="say- msg" html={D.t}/>{D.lose&&<p className="lose-">{s.free?T('wrongT'):`${T('lose')} ${D.lose}.`}</p>}{D.go?<Button className="main-" data-act="goto" data-n={D.go} data-focus>{T('take')} {D.go}<Go weight="bold"/></Button>:<Button className="main-" data-act="closeD" data-focus>{T('goOn')}</Button>}</Panel>}
 const[cls,title,x]=E.panel();return<Panel title={title} cls={cls} x={x}><Raw className="sheet" html={E.body()} r={rev}/></Panel>}

const DOCK:[string,any][]=[['machine',Mach],['hint',Hint],['deck',Deck],['notes',Note],['pause',Pause]];
function Game(){const s=E.S(),{T}=E,x=E.st(),lost=E.lost,o=(s.out||[]).length;
 return<div className="game-"><i className="wood" style={{backgroundImage:`url(img/${x.table}.jpg)`}}/><header className="hud"><Button className="hb bin" variant="ghost" data-act="disc" aria-label={T('discT')+' '+o}><Bin weight="fill"/>{T('discard')}{o>0&&<em>{o}</em>}</Button><time id="time" key={lost.k} className={(lost.k?'lost ':'')+(s.free?'none':'')}><b>{E.clock()}</b>{lost.k>0&&<i>{lost.t}</i>}</time><span className="rt-">{s.btn.includes('bag')&&<Button className={'hb bag'+(s.nw.includes('bag')?' new':'')} variant="ghost" data-act="bag"><Bag weight="fill"/>{x.bagBtn?E.L(x.bagBtn):T('bag')}</Button>}{Object.keys(s.pos||{}).length>0&&<Button className="hb tidy" variant="ghost" data-act="tidy" aria-label={T('tidy')}><Tidy weight="fill"/><span>{T('tidy')}</span></Button>}</span></header>
 <div className="mid-">{x.line&&<Raw className="rail-" html={E.rail()}/>}<Floor/></div>
 <nav className="dock">{DOCK.map(([n,I])=>n=='pause'||s.btn.includes(n)?<Tool key={n} i={I} t={T(n=='pause'?'pauseB':n)} act={n} className={'tool '+n+(s.nw.includes(n)?' new':'')}/>:<i key={n}/>)}</nav></div>}

function App(){const v=E.at?'play':E.PG?'case':'home';React.useEffect(()=>{document.body.className=v},[v]);
 return<><div className="scr" key={v+(E.at||E.PG||'')}>{v=='home'?<Home/>:v=='case'?<Case/>:<Game/>}</div>{createPortal(E.V&&E.at?<Look/>:null,ov())}{E.D&&<Panels key={E.D.k+(E.D.n&&E.D.k!='hint'?E.D.n:'')}/>}</>}
export function mount(api:any){E=api;root=createRoot(document.getElementById('app')!)}
export function render(){rev++;flushSync(()=>root.render(<App/>))}
