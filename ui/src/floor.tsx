/* The floor: a table without edges. Cards lie side by side until somebody moves one; from then on every card keeps its place, the
   players can slide and zoom the floor, and put cards together in groups they name themselves. The app never makes a group.
   Places are kept in s.fl, in units (a card is 100 wide): xy, the view cam=[x,y,px per unit], auto (nobody has moved the view), hand (somebody has moved a card), g (groups). */
import * as React from 'react';import {createPortal} from 'react-dom';
import {SelectionPlusIcon as Join,CornersOutIcon as All,SquaresFourIcon as Tidy,ArrowUpIcon as Up,ArrowDownIcon as Down,ArrowLeftIcon as Left,ArrowRightIcon as Right,PlusIcon as Plus,MinusIcon as Minus,CheckIcon as Ok,MagnifyingGlassIcon as Glass,PuzzlePieceIcon as Puzzle} from '@phosphor-icons/react';
import {Button} from '@/components/ui/button';
type P=[number,number];type Box=[number,number,number,number];                          /* left, top, right, bottom */
export type Group={id:number,n:string,c:number[]};type Fl={xy:Record<number,P>,cam:[number,number,number],auto:boolean,hand?:boolean,g:Group[],box:P,sl?:Slate};type Slate={x:number,y:number,z:number,o:string};
const R=1340/800,CW=100,CH=CW*R,PAD=12,GAP=12,TAB=34;                                    /* TAB: the name of a group, in pixels */
const amp=(v:number,a=0,b=1)=>Math.min(b,Math.max(a,v)),hit=(a:Box,b:Box)=>a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1];
const around=(bs:Box[]):Box=>[Math.min(...bs.map(b=>b[0])),Math.min(...bs.map(b=>b[1])),Math.max(...bs.map(b=>b[2])),Math.max(...bs.map(b=>b[3]))],grow=(b:Box,p:number,t=p):Box=>[b[0]-p,b[1]-t,b[2]+p,b[3]+p];
const cardBox=([x,y]:P):Box=>[x,y,x+CW,y+CH],same=(a:any,b:any)=>a&&b&&a[0]==b[0]&&a[1]==b[1];
const frame=(f:Fl,g:Group)=>grow(around(g.c.map(c=>cardBox(f.xy[c]))),PAD);
/* A drawn room with a slate in it, for the games that have one. The room, the slate and the cards are one thing: the view slides and
   zooms over all of it together. w h: the size of the drawing; s: the writing surface of the slate in it (left, top, right, bottom).
   sl: where the slate is among the cards: x y its centre, z units per pixel of the drawing. */
const MANOIR:any={large:{w:2880,h:1620,s:[490,170,2390,1170]},haut:{w:1400,h:2100,s:[202,156,1200,1660]}};
/* the wall of the story on the screen: its picture, and the part where cards can be fixed */
let ROOM:any=MANOIR;const F=(fr:string,en:string)=>E.G.lang?fr:en;
let rim4=[0,0,0,0];                                                                       /* what the screen shows around the table: left, top, right, bottom */
const kind=([W,H]:P)=>W+rim4[0]+rim4[2]>1.12*(H+rim4[1]+rim4[3])?'large':'haut';
/* at rest the slate fills the whole screen, behind the dock too: of the room, at most its frame shows. The rest appears when zooming out or sliding.
   ox oy: from the middle of the table to the middle of the slate; ax ay w h: the part of it where cards can be seen, its middle and its size */
const rest0=(box:P)=>{const o=kind(box),q=ROOM[o],sw=q.s[2]-q.s[0],sh=q.s[3]-q.s[1],[W,H]=box,[l,t,r,b]=rim4,GW=W+l+r,GH=H+t+b,z=Math.max(GW/q.w,GH/q.h,GW/(sw+70),GH/(sh+60));
 const mx=(q.s[0]+q.s[2])/2*z,my=(q.s[1]+q.s[3])/2*z,X=sw*z/2,Y=sh*z/2;   /* the walls always reach the edges of the screen */
 const ox=amp((r-l)/2,W/2+r-q.w*z+mx,mx-W/2-l),oy=amp(2*Y>GH-26?(b-t)/2:Y-H/2-t+26,H/2+b-q.h*z+my,my-H/2-t);
 const x0=Math.max(-W/2,ox-X)+6,x1=Math.min(W/2,ox+X)-6,y0=Math.max(-H/2,oy-Y)+5,y1=Math.min(H/2,oy+Y)-3;
 return{o,z,sw,sh,ox,oy,ax:(x0+x1)/2,ay:(y0+y1)/2,w:x1-x0,h:y1-y0}};
/* the view that shows the slate whole */
const home=(f:Fl,box:P):Fl['cam']=>{const r=rest0(box),k=r.z/f.sl!.z;return inRoom([f.sl!.x-r.ox/k,f.sl!.y-r.oy/k,k],f.sl!,box)};
/* never past the walls of the room */
const inRoom=(c:Fl['cam'],sl:Slate,[W,H]:P):Fl['cam']=>{const q=ROOM[sl.o],z=sl.z,k=Math.max(c[2],(W+rim4[0]+rim4[2])/q.w/z,(H+rim4[1]+rim4[3])/q.h/z),x0=sl.x-(q.s[0]+q.s[2])/2*z,y0=sl.y-(q.s[1]+q.s[3])/2*z;
 return[amp(c[0],x0+(W/2+rim4[0])/k,x0+q.w*z-(W/2+rim4[2])/k),amp(c[1],y0+(H/2+rim4[1])/k,y0+q.h*z-(H/2+rim4[3])/k),k]};
const slateBox=(sl:Slate):Box=>{const q=ROOM[sl.o].s,w=(q[2]-q[0])*sl.z/2,h=(q[3]-q[1])*sl.z/2;return[sl.x-w,sl.y-h,sl.x+w,sl.y+h]};
/* the slate is always large enough: its place and its size among the cards, so that all of them lie on it */
const fit=(f:Fl,box:P,anew=false)=>{const r=rest0(box),b=around(every(f)),bw=b[2]-b[0],bh=b[3]-b[1];if(anew||!f.sl||f.sl.o!=r.o){const u=Math.max(bw/r.w,bh/r.h,CW/rows(Object.keys(f.xy).length,[r.w,r.h],true).cw);f.sl={x:(b[0]+b[2])/2+(r.ox-r.ax)*u,y:(b[1]+b[3])/2+(r.oy-r.ay)*u,o:r.o,z:u*r.z};return}
 let u=f.sl.z/r.z;const dx=r.ox-r.ax,dy=r.oy-r.ay;let x=f.sl.x-dx*u,y=f.sl.y-dy*u;  /* x y: the middle of the part of the wall that the screen shows at rest */
 if(b[0]>=x-r.w*u/2-1&&b[1]>=y-r.h*u/2-1&&b[2]<=x+r.w*u/2+1&&b[3]<=y+r.h*u/2+1)return;u=Math.max(u,bw/r.w,bh/r.h);x=amp(x,b[2]-r.w*u/2,b[0]+r.w*u/2);y=amp(y,b[3]-r.h*u/2,b[1]+r.h*u/2);f.sl={...f.sl,x:x+dx*u,y:y+dy*u,z:u*r.z}};
/* what a new card must not cover */
const taken=(f:Fl,not:number[]=[])=>[...Object.keys(f.xy).map(Number).filter(c=>!not.includes(c)).map(c=>cardBox(f.xy[c])),...f.g.map(g=>g.c.filter(c=>!not.includes(c))).filter(c=>c.length).map(c=>grow(around(c.map(k=>cardBox(f.xy[k]))),PAD,PAD+TAB/f.cam[2]))];
/* the part of the floor on the screen */
const seen=(f:Fl,[W,H]:P):Box=>{const[x,y,k]=f.cam;return[x-W/2/k,y-H/2/k,x+W/2/k,y+H/2/k]};
/* the nearest free place for something w by h, on the screen if there is one */
const spot=(f:Fl,box:P,w:number,h:number,at:P,not:number[]=[]):P=>{const busy=taken(f,not).map(b=>grow(b,GAP-1)),v=seen(f,box),ok=(x:number,y:number)=>!busy.some(b=>hit(b,[x,y,x+w,y+h])),D=18;let best:P|null=null,far=1e9;
 const S4=f.sl&&grow(slateBox(f.sl),-6);for(const inView of S4?[2,1,0]:[1,0]){for(let i=-60;i<=60;i++)for(let j=-60;j<=60;j++){const x=at[0]-w/2+i*D,y=at[1]-h/2+j*D,d=Math.hypot(i,j);if(d>=far||inView!=0&&S4&&(x<S4[0]||y<S4[1]||x+w>S4[2]||y+h>S4[3])||(inView==2||!S4&&inView)&&(x<v[0]+4||y<v[1]+4||x+w>v[2]-4||y+h>v[3]-4))continue;if(ok(x,y)){best=[x,y];far=d}}if(best)return best}
 const all=around(busy.length?busy:[[0,0,0,0]]);return[all[2]+GAP,all[1]]};
/* the view that shows these boxes */
const showing=(bs:Box[],[W,H]:P,top:number):[number,number,number]=>{const b=around(bs),k=amp(Math.min((W-20)/(b[2]-b[0]),(H-20)/(b[3]-b[1])),.12,top);return[(b[0]+b[2])/2,(b[1]+b[3])/2,k]};
const every=(f:Fl)=>[...Object.values(f.xy).map(cardBox),...f.g.map(g=>grow(frame(f,g),0,TAB/Math.max(.4,f.cam[2])))];
/* a block of cards, n across */
const block=(cs:number[])=>{const n=Math.min(cs.length,Math.ceil(Math.sqrt(cs.length*1.4))),rows=Math.ceil(cs.length/n);return{w:n*(CW+GAP)-GAP,h:rows*(CH+GAP)-GAP,at:(i:number):P=>[(i%n)*(CW+GAP),Math.floor(i/n)*(CH+GAP)]}};
/* side by side while the cards stay large enough to be told apart; after that the rows overlap, as on a real table: a number and its picture always show */
const rows=(count:number,[W,H]:P,wall=false)=>{const n=Math.max(count,W<H?4:3),g=wall?Math.min(20,Math.max(7,Math.min(W,H*1.3)*.02)):Math.min(28,Math.max(8,W*.02)),good=wall?Math.min(100,W/6.5,H/4.8):Math.min(126,W/3.9);let cols=1,cw=0,lap=1;
 for(const o of[1,.85,.7,.58,.46,.36]){cols=1;cw=0;for(let c=1;c<=n;c++){const q=Math.ceil(n/c),w=Math.min((W-g*(c+1))/c,(H-g*(o<1?2:q+1))/((1+(q-1)*o)*R),wall?Math.min(420,H*.8/R):420);if(w>cw+1){cw=w;cols=c}}lap=o;if(cw>=good)break}
 cw=Math.floor(cw);const ch=cw*R,fw=Math.max(1,W-cw),fh=Math.max(1,H-ch),r=Math.ceil(count/cols),sx=wall?Math.max(cw+g,Math.min(cw*1.34,(W-cw-g)/Math.max(1,cols-1))):cw+g,sy=Math.min(wall?ch*1.16+g:ch+g,(H-(wall?g:2*g)-ch)/Math.max(1,r-1));
 return{cw,fw,fh,at:(i:number):P=>{const y=Math.floor(i/cols),k=lap<1?cols:Math.min(cols,count-y*cols);return[amp(fw/2+(i%cols-(k-1)/2)*sx,0,fw),amp(fh/2+(y-(r-1)/2)*sy,0,fh)]}}};

/* the same, on the slate */
const lay=(count:number,box:P)=>{if(!E.sac)return rows(count,box);const r=rest0(box),l=rows(count,[r.w,r.h],true),dx=(box[0]-r.w)/2+r.ax,dy=(box[1]-r.h)/2+r.ay;return{...l,at:(i:number):P=>{const p=l.at(i);return[p[0]+dx,p[1]+dy]}}};
const slate0=(box:P,k:number):Slate=>{const r=rest0(box);return{x:r.ox/k,y:r.oy/k,z:r.z/k,o:r.o}};
let E:any;export const connect=(e:any)=>{E=e};
const keep=()=>E.floor();
/* every card gets a place of its own, exactly where it lies now */
const settle=(s:any,box:P):Fl=>{if(s.fl)return s.fl;const l=lay(E.onFloor(s).length,box),k=l.cw/CW,old=s.pos||{};const xy:any={};E.onFloor(s).forEach((c:number,i:number)=>{const p=old[c]?[old[c][0]*l.fw,old[c][1]*l.fh]:l.at(i);xy[c]=[(p[0]-box[0]/2)/k,(p[1]-box[1]/2)/k]});s.pos={};return s.fl={xy,cam:[0,0,k],auto:true,g:[],box,...(E.sac?{sl:slate0(box,k)}:{})}};
/* cards that have left the table leave their place and their group; new ones look for a free place; the view follows the screen */
const upkeep=(s:any,box:P)=>{if(!s.fl){if(Object.keys(s.pos||{}).length)settle(s,box);else return null}const f:Fl=s.fl,on:number[]=E.onFloor(s);let grown=false;
 for(const c of Object.keys(f.xy).map(Number))if(!on.includes(c))delete f.xy[c];f.g=f.g.map(g=>({...g,c:g.c.filter(c=>on.includes(c))})).filter(g=>g.c.length);
 if(!same(f.box,box)){grown=true;f.box=box}
 if(E.sac&&on.length&&Object.keys(f.xy).length){if(!f.sl||f.sl.o!=kind(box)){if(f.g.length&&!f.hand){tidy(s);return s.fl}fit(f,box,true);f.auto=true;grown=true}}
 if(f.g.length&&f.auto&&!f.hand&&on.some(c=>!f.xy[c])){tidy(s);return s.fl}
 for(const c of on)if(!f.xy[c]){const p=f.xy[c]=spot(f,box,CW,CH,[f.cam[0],f.cam[1]]),v=seen(f,box);if(p[0]<v[0]||p[1]<v[1]||p[0]+CW>v[2]||p[1]+CH>v[3])grown=true}
 if(E.sac&&on.length){fit(f,box);f.cam=f.auto?home(f,box):inRoom(f.cam,f.sl!,box)}else if(grown&&f.auto&&on.length)f.cam=showing(every(f),box,rows(on.length,box).cw/CW);return f};
/* tidy up: groups stay together, everything else side by side */
export const tidy=(s:any)=>{const f:Fl=s.fl;s.pos={};s.top=[];if(!f||!f.g.length){s.fl=null;return}const box=f.box,free=E.onFloor(s).filter((c:number)=>!f.g.some(g=>g.c.includes(c))),k0=Math.max(.5,Math.min(1.2,box[0]/500)),T=TAB/k0;
 const bl=[...f.g.map(g=>({cs:g.c,b:block(g.c),p:PAD})),...free.map((c:number)=>({cs:[c],b:block([c]),p:0}))].map(o=>({...o,w:o.b.w+2*o.p,h:o.b.h+2*o.p+(o.p?T:0)}));let best:any=null;
 for(let W=Math.max(...bl.map(b=>b.w));W<=bl.reduce((a,b)=>a+b.w+GAP,0)+1;W+=40){let x=0,y=0,h=0;const at:P[]=[];for(const b of bl){if(x&&x+b.w>W){x=0;y+=h+GAP;h=0}at.push([x,y]);x+=b.w+GAP;h=Math.max(h,b.h)}const A=E.sac?rest0(box):null,k=Math.min((A?A.w:box[0])/W,(A?A.h:box[1])/(y+h));if(!best||k>best.k)best={k,at}}
 bl.forEach((o,i)=>o.cs.forEach((c:number,j:number)=>{const q=o.b.at(j);f.xy[c]=[best.at[i][0]+o.p+q[0],best.at[i][1]+o.p+(o.p?T:0)+q[1]]}));f.auto=true;f.hand=false;if(E.sac){fit(f,box,true);f.cam=home(f,box);return}f.cam=showing(every(f),box,rows(E.onFloor(s).length,box).cw/CW)};
/* put these cards together, side by side, near where they were */
const gather=(s:any,box:P,cs:number[])=>{const f=settle(s,box);f.g=f.g.map(g=>({...g,c:g.c.filter(c=>!cs.includes(c))})).filter(g=>g.c.length);const b=block(cs),m=around(cs.map(c=>cardBox(f.xy[c]))),t=TAB/f.cam[2],w=b.w+2*PAD,h=b.h+2*PAD+t,p=spot(f,box,w,h,[(m[0]+m[2])/2,(m[1]+m[3])/2],cs);
 cs.forEach((c,i)=>{const q=b.at(i);f.xy[c]=[p[0]+PAD+q[0],p[1]+PAD+t+q[1]]});const id=Math.max(0,...f.g.map(g=>g.id))+1;f.g.push({id,n:'',c:cs});if(f.auto&&!f.hand){tidy(s);return id}
 const v=seen(f,box);if(p[0]<v[0]||p[1]<v[1]||p[0]+w>v[2]||p[1]+h>v[3])f.cam=f.auto?(f.sl?(fit(f,box),home(f,box)):showing(every(f),box,f.cam[2])):showing([[p[0],p[1],p[0]+w,p[1]+h]],box,f.cam[2]);return id};
export const groupOf=(id:number):Group|undefined=>E.S().fl?.g.find((g:Group)=>g.id==id);
export const nameOf=(g:Group)=>g.n.trim()||`${E.T('grpN')} ${g.id}`;
export const undo=(id:number)=>{const f=E.S().fl;f.g=f.g.filter((g:Group)=>g.id!=id);keep()};
export const goTo=(id:number)=>{const s=E.S(),f:Fl=s.fl,g=groupOf(id);if(!g)return;f.cam=showing([grow(frame(f,g),0,TAB/f.cam[2]+6)],f.box,4.2);f.auto=false;keep()};

const pile=()=>document.querySelector('.bin,.pile-');
const onPile=(x:number,y:number)=>{const b=pile()?.getBoundingClientRect();return!!b&&x>b.left-16&&x<b.right+16&&y>b.top-16&&y<b.bottom+16};
const mv=(x:number,y:number)=>`translate(${x}px,${y}px)`;
export function Floor({Thumb,small,slot:dans}:any){ROOM=E.sac?.mur||MANOIR;const s=E.S(),{T,L}=E,cards:number[]=E.onFloor(s),top:number[]=s.top||[],guide=!!E.st().guide&&!s.g?.floor,el=React.useRef<HTMLElement>(null),world=React.useRef<HTMLDivElement>(null),[box,sbox]=React.useState<P>([0,0]),[sel,ssel]=React.useState<number[]|null>(null),[,srim]=React.useState(0);
 const g=React.useRef<any>({pts:new Map(),live:null}),moved=React.useRef(false),[W,H]=box;
 React.useLayoutEffect(()=>{const e=el.current!,f=()=>{const G=e.closest('.game-');if(G){const a=e.getBoundingClientRect(),b=G.getBoundingClientRect(),n=[a.left-b.left,a.top-b.top,b.right-a.right,b.bottom-a.bottom];if(n.some((v,i)=>Math.abs(v-rim4[i])>.5)){rim4=n;srim(x=>x+1)}}return sbox(b=>same(b,[e.clientWidth,e.clientHeight])?b:[e.clientWidth,e.clientHeight])},o=new ResizeObserver(f);o.observe(e);f();return()=>o.disconnect()},[]);
 React.useEffect(()=>{const h=el.current!,f=(e:TouchEvent)=>{if(e.cancelable&&g.current.pts.size)e.preventDefault()};h.addEventListener('touchmove',f,{passive:false});return()=>h.removeEventListener('touchmove',f)},[]);
 const f:Fl|null=W>0?upkeep(s,box):null,flow=f?null:lay(cards.length,W?box:[300,500]),/* while a card is being chosen, the board is shown whole, wherever the players had left it */cam=f?(E.mode&&f.sl?home(f,box):f.cam):[0,0,flow!.cw/CW] as Fl['cam'],k=cam[2],px=(p:P):P=>[(p[0]-cam[0])*k+W/2,(p[1]-cam[1])*k+H/2];
 const sl:Slate|null=E.sac&&W>0?f?.sl||slate0(box,k):null;
 const place=(c:number):P=>f?px(f.xy[c]):flow!.at(cards.indexOf(c)),cw=CW*k,ch=CH*k;
 /* while the floor moves, only one element is moved, without drawing the page again; the page follows when it stops */
 /* the ground of the table slides and grows with the cards */
 const ground=(c:Fl['cam'])=>{const e=el.current!,G=e.closest<HTMLElement>('.game-')!,a=e.getBoundingClientRect(),b=G.getBoundingClientRect();let q=44*c[2];while(q<20)q*=2;while(q>40)q/=2;G.style.setProperty('--gx',a.left-b.left+W/2-c[0]*c[2]+'px');G.style.setProperty('--gy',a.top-b.top+H/2-c[1]*c[2]+'px');G.style.setProperty('--gs',q+'px');const R0=G.querySelector<HTMLElement>('.salle-');if(R0&&sl){const o=ROOM[sl.o],z=sl.z*c[2];if(R0.dataset.o!=E.at+sl.o){R0.dataset.o=E.at+sl.o;R0.style.width=o.w+'px';R0.style.height=o.h+'px';R0.style.backgroundImage=`url(img/m/${o.i||'sc-'+sl.o}.jpg)`}
  R0.style.transform=`translate(${a.left-b.left+W/2+(sl.x-c[0])*c[2]-(o.s[0]+o.s[2])/2*z}px,${a.top-b.top+H/2+(sl.y-c[1])*c[2]-(o.s[1]+o.s[3])/2*z}px) scale(${z})`}};
 React.useLayoutEffect(()=>{if(W)ground(cam)});
 const live=(c:Fl['cam'])=>{const e=world.current!;ground(c);g.current.live=c;const z=c[2]/k;e.style.transform=`translate(${W/2*(1-z)+(cam[0]-c[0])*c[2]}px,${H/2*(1-z)+(cam[1]-c[1])*c[2]}px) scale(${z})`;el.current!.classList.add('sliding')};
 const stay=(c:Fl['cam']):Fl['cam']=>{if(sl){const lo=inRoom([0,0,0],sl,box)[2];return inRoom([c[0],c[1],amp(c[2],lo,Math.max(k,Math.min(4.2,W*.9/CW)))],sl,box)}const b=f?around(every(f)):[-W/2/k,-H/2/k,W/2/k,H/2/k],z=amp(c[2],Math.max(.12,Math.min(W/CW/9,k)),Math.max(k,Math.min(4.200,W*.9/CW)));return[amp(c[0],b[0],b[2]),amp(c[1],b[1],b[3]),z]};
 const rest=(smooth=false)=>{const c=g.current.live;g.current.live=null;const e=el.current!;e.classList.remove('sliding');if(!c)return;const fl=settle(s,box);fl.cam=c;fl.auto=false;s.tip2=1;if(!smooth)e.classList.add('still');world.current!.style.transform='';keep();if(!smooth){void e.offsetWidth;e.classList.remove('still')}};
 const zoom=(z:number,x:number,y:number,from=g.current.live||cam)=>{const wx=(x-W/2)/from[2]+from[0],wy=(y-H/2)/from[2]+from[1],q=stay([0,0,z])[2];return stay([wx-(x-W/2)/q,wy-(y-H/2)/q,q])};
 const local=(e:{clientX:number,clientY:number}):P=>{const b=el.current!.getBoundingClientRect();return[e.clientX-b.left,e.clientY-b.top]};
 const step=(d:number)=>{const fl=settle(s,box);fl.cam=zoom(k*d,W/2,H/2);fl.auto=false;s.tip2=1;keep()};
 const all=()=>{const fl=settle(s,box);fl.auto=true;fl.cam=fl.sl?home(fl,box):showing(every(fl),box,rows(cards.length,box).cw/CW);E.sfx.click();keep()};
 /* a mouse wheel or two fingers on a trackpad */
 const now=React.useRef<any>({});now.current={live,rest,zoom,stay,cam,local,step};
 React.useEffect(()=>{const h=el.current!;let t:any;const w=(e:WheelEvent)=>{e.preventDefault();if(E.hand)return;const n=now.current,G=g.current;if(G.pts.size)return;const c=G.live||n.cam,wheel=e.ctrlKey||e.deltaMode>0||!e.deltaX&&Math.abs(e.deltaY)>=50;
   if(wheel){const[x,y]=n.local(e);n.live(n.zoom(c[2]*Math.exp(-amp(e.deltaY*(e.deltaMode?30:1),-120,120)*(e.ctrlKey&&Math.abs(e.deltaY)<50?.01:.0018)),x,y))}else n.live(n.stay([c[0]+e.deltaX/c[2],c[1]+e.deltaY/c[2],c[2]]));clearTimeout(t);t=setTimeout(()=>now.current.rest(),130)};
  const key=(e:KeyboardEvent)=>{if(E.V||E.D||E.hand||(e.target as Element).matches?.('input,textarea')||e.ctrlKey||e.metaKey)return;if(e.key=='+'||e.key=='=')now.current.step(1.25);if(e.key=='-')now.current.step(.8);if(e.key=='Escape')ssel(null)};
  h.addEventListener('wheel',w,{passive:false});addEventListener('keydown',key);return()=>{clearTimeout(t);h.removeEventListener('wheel',w);removeEventListener('keydown',key)}},[]);

 /* the group a card would belong to if it were let go here: a card dropped in a frame joins it, one pulled well away from its group leaves it */
 const joins=(c:number,b:Box)=>{if(!f)return null;const m:P=[(b[0]+b[2])/2,(b[1]+b[3])/2],into=[...f.g].reverse().find(q=>!q.c.includes(c)&&((r:Box)=>m[0]>r[0]&&m[0]<r[2]&&m[1]>r[1]&&m[1]<r[3])(frame(f,q)));if(into)return into;const own=f.g.find(q=>q.c.includes(c));if(!own)return null;const r=grow(frame(f,own),30);return own.c.length<2||m[0]>r[0]&&m[0]<r[2]&&m[1]>r[1]&&m[1]<r[3]?own:null};
 const slot=(c:number)=>el.current!.querySelector<HTMLElement>(`[data-card="${c}"]`)!,rim=(id:number)=>el.current!.querySelector<HTMLElement>(`[data-g="${id}"]`);
 const where=(d:any):P=>{const c=g.current.live||cam;return[d.cx-d.x-(cam[0]-c[0])*k,d.cy-d.y-(cam[1]-c[1])*k]};               /* how far the held thing has gone, the floor's own slide included */
 const hold=(d:any)=>{const[dx,dy]=where(d);if(d.k=='card'){d.el.style.transform=mv(d.p[0]+dx,d.p[1]+dy);const o=onPile(d.cx,d.cy);if(d.over!=o){d.over=o;d.el.classList.toggle('over-',o);pile()?.classList.toggle('on',o)}
   const x=f&&f.xy[d.c],q=x&&!o?joins(d.c,cardBox([x[0]+dx/k,x[1]+dy/k])):null;if(q?.id!=d.in){if(d.in)rim(d.in)?.classList.remove('in-');if(q)rim(q.id)?.classList.add('in-');d.in=q?.id}}
  else for(const[e,p]of d.all)e.style.transform=mv(p[0]+dx,p[1]+dy)};
 /* near the edge, the floor slides under the card that is held */
 const edge=()=>{const G=g.current,d=G.d;if(!d||!moved.current||d.k=='pan')return;const b=el.current!.getBoundingClientRect(),z=34,X=d.cx,Y=d.cy;let vx=X<b.left+z?-1:X>b.right-z?1:0,vy=Y<b.top+z&&Y>b.top?-1:Y>b.bottom-z?1:0;if(onPile(X,Y)||Y<b.top)vx=vy=0;
  if(vx||vy){d.near=d.near||performance.now();if(performance.now()-d.near>280){const c=G.live||cam;live(sl?stay([c[0]+vx*7/k,c[1]+vy*7/k,k]):[c[0]+vx*7/k,c[1]+vy*7/k,k]);hold(d)}}else d.near=0;d.raf=requestAnimationFrame(edge)};
 const drop=(d:any)=>{cancelAnimationFrame(d.raf);d.el?.classList.remove('held','over-');if(d.in)rim(d.in)?.classList.remove('in-');pile()?.classList.remove('ready','on');el.current?.closest('.game-')?.classList.remove('moving');el.current?.classList.remove('grab')};
 const back=(d:any)=>{if(d.k=='card')d.el.style.transform=mv(d.p[0],d.p[1]);else if(d.all)for(const[e,p]of d.all)e.style.transform=mv(p[0],p[1])};
 /* let go while sliding: the view goes on a little and slows down */
 const glide=(vx:number,vy:number)=>{const G=g.current;let t=performance.now();const go=(n:number)=>{const dt=Math.min(40,n-t);t=n;const c=G.live||cam,q=stay([c[0]-vx*dt/k,c[1]-vy*dt/k,k]);live(q);const a=Math.exp(-dt/170);vx*=a;vy*=a;if(Math.hypot(vx,vy)<.03||same(q,c)){G.gl=0;rest()}else G.gl=requestAnimationFrame(go)};G.gl=requestAnimationFrame(go)};
 const down=(e:React.PointerEvent)=>{if(g.current.gl){cancelAnimationFrame(g.current.gl);g.current.gl=0}if(e.button||!W||E.hand)return;const G=g.current,t=e.target as Element;if(t.closest('.far-'))return;G.pts.set(e.pointerId,[e.clientX,e.clientY]);
  if(G.pts.size==2){if(G.d){drop(G.d);back(G.d)}G.d=null;moved.current=true;const[a,b]=[...G.pts.values()];G.two={d:Math.hypot(a[0]-b[0],a[1]-b[1]),cam:G.live||cam,at:local({clientX:(a[0]+b[0])/2,clientY:(a[1]+b[1])/2})};for(const i of G.pts.keys())try{el.current!.setPointerCapture(i)}catch{}return}
  if(G.pts.size>2)return;moved.current=false;const c=t.closest<HTMLElement>('.slot'),r=t.closest<HTMLElement>('.grp'),d:any=G.d={id:e.pointerId,x:e.clientX,y:e.clientY,cx:e.clientX,cy:e.clientY,k:'pan',cam:G.live||cam,tr:[]};
  if(c){d.k='card';d.c=+c.dataset.card!;d.el=c;d.p=place(d.c)}else if(r){d.k='grp';d.g=+r.dataset.g!}};
 const move=(e:React.PointerEvent)=>{const G=g.current;if(!G.pts.has(e.pointerId))return;G.pts.set(e.pointerId,[e.clientX,e.clientY]);
  if(G.two){if(G.pts.size<2)return;const[a,b]=[...G.pts.values()],m=local({clientX:(a[0]+b[0])/2,clientY:(a[1]+b[1])/2}),o=G.two,z=stay([0,0,o.cam[2]*Math.hypot(a[0]-b[0],a[1]-b[1])/Math.max(1,o.d)])[2],wx=(o.at[0]-W/2)/o.cam[2]+o.cam[0],wy=(o.at[1]-H/2)/o.cam[2]+o.cam[1];live(stay([wx-(m[0]-W/2)/z,wy-(m[1]-H/2)/z,z]));return}
  const d=G.d;if(!d||d.id!=e.pointerId)return;d.cx=e.clientX;d.cy=e.clientY;
  if(!moved.current){if(Math.hypot(d.cx-d.x,d.cy-d.y)<7)return;moved.current=true;try{el.current!.setPointerCapture(e.pointerId)}catch{}
   if(d.k=='card'){d.el.classList.add('held');pile()?.classList.add('ready');el.current?.closest('.game-')?.classList.add('moving')}else if(d.k=='grp'){const q=f!.g.find(x=>x.id==d.g)!,r=rim(d.g)!;d.all=[[r,px([frame(f!,q)[0],frame(f!,q)[1]])],...q.c.map(c=>[slot(c),place(c)])];d.el=r;r.classList.add('held');for(const[x]of d.all)x.classList.add('held')}else el.current!.classList.add('grab');
   if(d.k!='pan')d.raf=requestAnimationFrame(edge)}
  if(d.k=='pan'){d.tr.push([performance.now(),d.cx,d.cy]);if(d.tr.length>6)d.tr.shift();live(stay([d.cam[0]-(d.cx-d.x)/k,d.cam[1]-(d.cy-d.y)/k,k]))}else hold(d)};
 const up=(e:React.PointerEvent,cancel=false)=>{const G=g.current;if(!G.pts.delete(e.pointerId))return;if(G.two){if(!G.pts.size){G.two=null;rest();setTimeout(()=>{moved.current=false},0)}return}
  const d=G.d;G.d=null;if(!d||!moved.current){if(G.live)rest();return}setTimeout(()=>{moved.current=false},0);const[dx,dy]=where(d);drop(d);if(d.all)for(const[x]of d.all)x.classList.remove('held');if(d.k=='pan'){const T=d.tr,a=T[0],z=T[T.length-1],n=performance.now();if(sl&&!cancel&&T.length>2&&n-z[0]<60&&z[0]>a[0]&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const vx=(z[1]-a[1])/(z[0]-a[0]),vy=(z[2]-a[2])/(z[0]-a[0]);if(Math.hypot(vx,vy)>.12)return glide(vx,vy)}return rest()}
  if(cancel){back(d);return rest()}
  if(d.k=='card'){if(onPile(d.cx,d.cy)){rest();return E.discard(d.c)}
   const on=document.elementsFromPoint(d.cx,d.cy).map(q=>q.closest<HTMLElement>('.slot')).find(q=>q&&q!=d.el);if(on&&E.join(d.c,+on.dataset.card!)){back(d);return rest()}}
  /* let go: a card never leaves the screen by accident, and it belongs to the frame it lies in */
  const fl=settle(s,box),slid=G.live;fl.hand=true;if(slid){fl.cam=slid;fl.auto=false;G.live=null}const v=seen(fl,box),still=el.current!;still.classList.remove('sliding');
  if(d.k=='card'){const p=fl.xy[d.c],n0:P=[amp(p[0]+dx/k,v[0]-CW/2,v[2]-CW/2),amp(p[1]+dy/k,v[1]-CH/2,v[3]-CH/2)],Z=fl.sl&&slateBox(fl.sl),n:P=Z?[amp(n0[0],Z[0]+3,Z[2]-CW-3),amp(n0[1],Z[1]+3,Z[3]-CH-3)]:n0,q=joins(d.c,cardBox(n));fl.xy[d.c]=n;fl.g=fl.g.map(o=>({...o,c:[...o.c.filter(c=>c!=d.c),...(q&&o.id==q.id?[d.c]:[])]})).filter(o=>o.c.length)}
  else{const q=fl.g.find(x=>x.id==d.g)!,b=frame(fl,q),m=40/k,ax=amp(dx/k,v[0]+m-b[2],v[2]-m-b[0]),ay=amp(dy/k,v[1]+m-b[3],v[3]-m-b[1]);const Z=fl.sl&&slateBox(fl.sl),T=TAB/k,bx=Z?amp(ax,Z[0]+3-b[0],Z[2]-3-b[2]):ax,by=Z?amp(ay,Z[1]+3+T-b[1],Z[3]-3-b[3]):ay;q.c.forEach(c=>{fl.xy[c]=[fl.xy[c][0]+bx,fl.xy[c][1]+by]})}
  if(slid){still.classList.add('still');world.current!.style.transform=''}
  E.moved(d.k=='card'?[d.c]:fl.g.find(x=>x.id==d.g)!.c);if(slid){void still.offsetWidth;still.classList.remove('still')}};
 const click=(e:React.MouseEvent)=>{if(moved.current){moved.current=false;e.stopPropagation();e.preventDefault();return}const c=(e.target as Element).closest<HTMLElement>('.slot');if(sel&&c){e.stopPropagation();const n=+c.dataset.card!;E.sfx.lay();ssel(sel.includes(n)?sel.filter(x=>x!=n):[...sel,n])}};
 const arrows=(e:React.KeyboardEvent)=>{const c=(e.target as Element).closest<HTMLElement>('.slot'),q=({ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]} as any)[e.key];if(!c||!q)return;e.preventDefault();const n=+c.dataset.card!,fl=settle(s,box),p=fl.xy[n],to:P=[p[0]+q[0]*24/k,p[1]+q[1]*24/k],o=joins(n,cardBox(to));fl.xy[n]=to;fl.hand=true;fl.g=fl.g.map(x=>({...x,c:[...x.c.filter(y=>y!=n),...(o&&x.id==o.id?[n]:[])]})).filter(x=>x.c.length);E.moved([n])};
 /* a card reached with the keyboard comes into view */
 const focus=(e:React.FocusEvent)=>{const c=(e.target as Element).closest<HTMLElement>('.slot');if(!c||!f||g.current.pts.size||!c.matches(':focus-visible'))return;const p=f.xy[+c.dataset.card!],v=seen(f,box);if(!hit(grow(v,-20),cardBox(p))){f.cam=[p[0]+CW/2,p[1]+CH/2,k];f.auto=false;keep()}};

 /* cards out of sight: a signal on that edge says how many, or which group; a tap goes there */
 const away:Record<string,number[]>={};if(f)for(const c of cards){const[x,y]=place(c),m=[x+cw/2,y+ch/2],o=[-m[0],m[0]-W,-m[1],m[1]-H],i=o.indexOf(Math.max(...o));if(o[i]>-Math.min(12,cw*.2))(away['lrtb'[i]]=away['lrtb'[i]]||[]).push(c)}
 const fly=(cs:number[])=>{const bs=cs.map(c=>cardBox(f!.xy[c])),b=showing(bs,box,k);f!.cam=b;f!.auto=false;s.flew=1;E.sfx.lay();keep()};
 React.useEffect(()=>{E.coach()},[sel]);
 /* choosing a guest: when some are hidden, by another one or by the edge, the guests move apart until the choice is made; nothing is kept */
 const[bord,sbord]=React.useState([0,0,0,0]);React.useLayoutEffect(()=>{const e=el.current,g=e?.closest('.game-');if(!e||!g||!E.mode)return;const b=e.getBoundingClientRect(),r=(q:string)=>g.querySelector(q)?.getBoundingClientRect(),s=r('.sc2-'),t=r('.ques-'),l=r('.bas2-'),v=[0,0,0,0],cote=!!s&&s.width<b.width*.8;if(s)cote?v[0]=s.right-b.left:v[1]=s.bottom-b.top;if(t)v[1]=t.bottom-b.top;if(l)v[3]=b.bottom-l.top;if(!t&&!s&&b.height>540)v[1]=56;const n=v.map(x=>Math.max(0,Math.round(x)));if(n.some((x,i)=>Math.abs(x-bord[i])>1))sbord(n)});
 const fan:Record<number,number[]>={},M=E.mode;if(M&&W>0){const acc=M.k=='acc',flat=W>H&&H<500,us=cards.filter(c=>M.ok(c)),at=us.map(place),
  /* room kept for the question above and for the reply below */
B=sl&&slateBox(sl),q0=B?px([B[0],B[1]]):[0,0],q1=B?px([B[2],B[3]]):[W,H],/* and never outside the board */air=M.k!='acc'&&W>=600?Math.round(W*.04):0,lf=Math.max(bord[0],q0[0])+air,hi=Math.max(bord[1],q0[1]),rg=Math.max(bord[2],W-q1[0])+air,lo=Math.max(bord[3],H-q1[1]),HH=H-hi-lo,m=acc?W<600?14:22:W<600?9:14,cap=acc?W<600?40:28:0,
  bad=acc||M.k=='hand'||M.k=='cmp'||at.some(([x,y],i)=>x<4+lf||y<4+hi||x+cw>W-4-rg||y+ch>H-lo-4||at.some(([a,b],j)=>j!=i&&Math.max(0,cw-Math.abs(x-a))*Math.max(0,ch-Math.abs(y-b))>cw*ch*.05));
  if(bad){const n=us.length;let best=[0,1];for(let c=1;c<=n;c++){const r=Math.ceil(n/c),w=Math.min((W-lf-rg-m*(c+1))/c,(HH-(m+cap)*r-m)/r/R,190);if(w>best[0]+.5)best=[w,c]}const[w,c]=best,h=w*R,r=Math.ceil(n/c),yy=(t:number)=>t+(H-lo-t-r*(h+cap)-(r-1)*m)/2,/* in the middle of the board, unless the cross is in the way */mid=yy(Math.max(0,q0[1])),y0=bord[1]==56&&mid>=60?mid:yy(hi);us.forEach((u,i)=>{const l=i/c|0,q=Math.min(c,n-l*c);fan[u]=[lf+(W-lf-rg-q*w-(q-1)*m)/2+i%c*(w+m),y0+l*(h+m+cap),w,h]})}}
 React.useEffect(()=>{if(E.hand)ssel(null)},[E.hand]);
 const signs=Object.entries(away).map(([d,cs])=>{const mid=cs.map(place).reduce((a,p)=>[a[0]+(p[0]+cw/2)/cs.length,a[1]+(p[1]+ch/2)/cs.length],[0,0]),q=f!.g.find(x=>cs.every(c=>x.c.includes(c))),I=({l:Left,r:Right,t:Up,b:Down} as any)[d],style=d=='l'||d=='r'?{top:amp(mid[1],54,H-54)}:{left:amp(mid[0],96,W-96)};
  return<button key={d} className={'far- '+d} style={style} aria-label={`${cs.length} ${T('farN')}`} onClick={()=>fly(cs)}><I weight="bold"/><b>{cs.length}</b>{q&&<span>{nameOf(q)}</span>}</button>});
 const lost=!!f&&!f.auto,tip=!s.tip&&!guide&&cards.length>0&&cards.length<5?'tipX':!s.tip2&&!guide&&cards.length>6?(matchMedia('(pointer:fine)').matches?'tipW':'tipF'):'';
 React.useEffect(()=>{if(!tip||tip=='tipX'||E.V||E.D)return;const t0=Date.now(),t=setTimeout(()=>{s.tip2=1;keep()},7000);return()=>{clearTimeout(t);/* read once is enough */if(Date.now()-t0>2500)s.tip2=1}},[tip,!!E.V||!!E.D]);
 /* a card lies under the row of buttons: their names need a plain ground */
 const under=!!f&&cards.some(c=>{const[x,y]=place(c);return y+ch>H+40&&x+cw>W/2-330&&x<W/2+330});React.useLayoutEffect(()=>{el.current!.closest('.game-')?.classList.toggle('under-',under)});
 const group=()=>{const cs=cards.filter(c=>sel!.includes(c));ssel(null);const id=gather(s,box,cs);s.tip2=1;E.openG(id,true)};
 return<><main ref={el} className={'table lay'+(sel?' picking':'')} onPointerDown={down} onPointerMove={move} onPointerUp={e=>up(e)} onPointerCancel={e=>up(e,true)} onLostPointerCapture={e=>{if(e.target==el.current)up(e,true)}} onClickCapture={click} onKeyDown={arrows} onFocus={focus}>
  <div className="world" ref={world}>{f&&f.g.map(q=>{const b=frame(f,q),[x,y]=px([b[0],b[1]]);return<div key={'g'+q.id} className={`grp c${(q.id-1)%4}`} data-g={q.id} style={{width:(b[2]-b[0])*k,height:(b[3]-b[1])*k,transform:mv(x,y)}}><button className="gn-" data-grp={q.id} aria-label={`${nameOf(q)}, ${q.c.length} ${T('cardsN')}`}><span>{nameOf(q)}</span><b>{q.c.length}</b></button></div>})}
  {W>0&&cards.map(c=>{const[x,y,w=cw,h=ch]=fan[c]||place(c),on=sel?.includes(c);return<button key={c} className={'slot'+(on?' sel-':'')+(E.pose().includes(c)?' pose'+E.pose().indexOf(c)+'- neuf-':'')+(M?(M.ok(c)?(M.k=='proof'?' pf-':' choix-')+(M.pris.includes(c)?' pris-':''):' terne-'):'')} data-card={c} data-pf2={M?.k=='proof'&&M.ok(c)?c:undefined} data-u={E.C(c).t=='use'?1:undefined} aria-pressed={sel?!!on:undefined} aria-label={E.nom(c)} style={{width:w,height:h,transform:mv(x,y),zIndex:top.indexOf(c)+2}}><Thumb n={c} html={small(c)}/>{(on||M?.pris.includes(c))&&<i className="ok-"><Ok weight="bold"/></i>}{M?.k=='acc'&&M.ok(c)&&<b className="nom-">{M.l==E.qui?L(E.C(70).q[0].o[E.qui.indexOf(c)]):L(E.C(c).n)}</b>}{E.reste(c)>0?<i className="rs-" title={F('À fouiller','To be searched')}><Glass weight="bold"/></i>:E.sac&&E.enig(c)?<i className="rs-" title={F('Énigme à résoudre','Riddle to solve')}><Puzzle weight="fill"/></i>:null}</button>})}</div>
  {!E.hand&&signs}{!sel&&!E.hand&&tip&&<p className="tip">{T(tip)}</p>}</main>
  {dans?createPortal(sel?<div className="ask-"><p aria-live="polite">{sel.length<2?sel.length?F('Encore une carte.','One more card.'):T('grpAsk'):sel.length+F(' cartes choisies',' cards chosen')}</p><Button variant="ghost" className="no2-" onClick={()=>ssel(null)}>{T('grpNo')}</Button><Button variant="ghost" className="yes-" disabled={sel.length<2} onClick={group}>{T('grp')}</Button></div>:
   <><span>{cards.length>2&&<Button variant="ghost" className="ou- grpb" onClick={()=>{E.sfx.click();ssel([])}}><Join/>{T('grp')}</Button>}{f&&<Button variant="ghost" className="ou- tidy2-" data-act="tidy"><Tidy/>{T('tidy')}</Button>}</span>
   <span>{lost&&<Button variant="ghost" className="ou- alls" onClick={all}><All/>{T('seeAll')}</Button>}<Button variant="ghost" className="ou- z1-" aria-label={T('zOut')} onClick={()=>step(.8)}><Minus/></Button><Button variant="ghost" className="ou- z1-" aria-label={T('zIn')} onClick={()=>step(1.25)}><Plus/></Button></span></>,dans):
  <div className={'fbar'+(sel?' ask-':'')}>{sel?<><p aria-live="polite">{T('grpAsk')}</p><span><Button variant="ghost" className="hb" onClick={()=>ssel(null)}>{T('grpNo')}</Button><Button variant="ghost" className="hb yes-" disabled={sel.length<2} onClick={group}><Join weight="bold"/>{T('grp')}{sel.length>0&&<em>{sel.length}</em>}</Button></span></>:
   <><span>{!guide&&cards.length>2&&<Button variant="ghost" className="hb grpb" onClick={()=>{E.sfx.click();ssel([])}}><Join weight="bold"/>{T('grp')}</Button>}</span>
   <span>{f&&<Button variant="ghost" className="hb tidy" data-act="tidy"><Tidy weight="fill"/>{T('tidy')}</Button>}{lost&&<Button variant="ghost" className="hb alls" onClick={all}><All weight="bold"/>{T('seeAll')}</Button>}{!guide&&<i className="zm-"><Button variant="ghost" className="hb" aria-label={T('zOut')} onClick={()=>step(.8)}><Minus weight="bold"/></Button><Button variant="ghost" className="hb" aria-label={T('zIn')} onClick={()=>step(1.25)}><Plus weight="bold"/></Button></i>}</span></>}</div>}</>}
