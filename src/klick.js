/* ===== KLICKA PÅ FOLK: tryck på någon så går Roffe dit och börjar prata =====
   KLICK.a är den han är på väg till. KLICK.tryck(e) kommer från scenen, KLICK.steg() ger riktningen till rörelsen i update(), KLICK.vill(a) säger åt nara() i de andra systemen vem som menas.
   Styr man själv släpper han målet. Allt går genom samma nara() som E, så inget samtal kan börja två gånger */
const KLICK=(()=>{const nog=62,/* så nära går han */lang=16;/* sekunder innan han ger upp */
 let a=null,h=null,t=0,st=0,stod=null,V=null,vT=0;
 const X=()=>P.x-WX,Z=()=>Z0(P.y),pos=o=>h?[h.X,h.Z]:o.pos3?[o.pos3[0],o.pos3[2]]:[o.x-WX,Z0(o.y)],av=o=>{const[x,z]=pos(o);return Math.hypot(x-X(),z-Z())};
 const kan=()=>mode==="spel"&&!P.in&&!P.lock&&!P.gomd&&!P.dorr&&!P.gor&&!P.wc&&!P.tvatt&&!P.mag&&!P.sp.dog&&!(P.beast>0)&&!(P.fall>0)&&!(P.dans>0)&&!G.ask&&!G.lag&&!G.strid&&!G.slakt&&!G.kl&&!G.vild&&!G.kok&&!G.final&&!FILM&&!!R3;
 function slapp(){a=h=null}
 /* närmast trycket vinner: en rak linje från fötter till huvud, så att man kan trycka var som helst på figuren */
 function tryck(e){if(!kan()||e.target.closest("button,#order,#klart,#talk,#spak,#map,#sheet"))return false;const r=$("stage").getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top,gr=Math.max(26,r.height*.04);let bd=gr,b=null,bh=null;
  const prov=(x,y,z,o,hu,hojd)=>{const p=R3.proj(x+WX,y+4,z),q=R3.proj(x+WX,y+hojd,z),ax=p[0]*r.width,ay=p[1]*r.height,dx=q[0]*r.width-ax,dy=q[1]*r.height-ay,u=cl(((mx-ax)*dx+(my-ay)*dy)/(dx*dx+dy*dy||1),0,1),d=Math.hypot(ax+dx*u-mx,ay+dy*u-my);if(d<bd){bd=d;b=o;bh=hu}};
  for(const o of G.actors){if(o.gone||o.dold||o.dod||o.osynlig||o.id==="pant"||!redoSp(o))continue;const x=o.pos3?o.pos3[0]:o.x-WX,z=o.pos3?o.pos3[2]:Z0(o.y);if(Math.hypot(x-X(),z-Z())>900||PUB.inne({x:x+WX,y:412+z/KZ})!==PUB.inne(P))continue;prov(x,o.pos3?o.pos3[1]:markH(x,z),z,o,null,o.pos3?95:125)}
  if(iSkog()&&!(window.TEST&&!window.HUNDTEST))for(const o of HUNDAR.L)prov(o.X,markH(o.X,o.Z),o.Z,o,o,34);
  /* inne på puben går också dörrar, stolar, toaletten, baren och jukeboxen att trycka på */if(PUB.inne(P)&&!P.sitt){if(b)bd=Math.max(3,bd-9);/* folk går lite före sakerna */for(const s of PUB.saker())prov(s.X,PB.golv,s.Z,{sak:s,sp:P.sp},s,s.y)}
  if(!b)return false;if(P.sitt&&av(b)>nog+42)return false;a=b;h=bh;t=st=0;stod=V=null;tone(620,.05,"sine",.03);if(P.sitt||av(a)<(a.sak?Math.min(nog,a.sak.r-4):nog))prata();return true}
 const PR=/^(Prata|Hjälp|Stötta|Ring 112|Stanna hos|Ge tillbaka|Bjud|Sätt dig bredvid|Klappa|Ge |Fråga|Köp|Handla|Säg|Lyssna)/;
 function prata(){if(a.sak){const s=a.sak,X0=X(),Z0_=Z();slapp();P.mov=false;const L=PUB.saker(),q=L.filter(q=>q.n===s.n).sort((p,q)=>Math.hypot(p.X-s.X,p.Z-s.Z)-Math.hypot(q.X-s.X,q.Z-s.Z))[0];if(q&&Math.hypot(q.X-X0,q.Z-Z0_)<q.r+8)q.f();return}const o=a,n=near(),f=n&&PR.test(n.n)?n:iKB()||iSkog()?n&&!/vagnen|bilen|burk/i.test(n.n)?n:null:FOLK.nara()||PUB.nara();P.mov=false;if(!h){const[x,z]=pos(o);if(Math.abs(x-X())>3)P.dir=x>X()?1:-1}slapp();if(f&&(f===n||PR.test(f.n)))f.f();else if(G.queue.includes(o))roffe(pick(["Jag kommer. Stå kvar.","Ett ögonblick. Kön rör sig inte utan mig.","Du är på tur. Snart."]))}
 /* riktningen i världen, eller null när han är framme eller styr själv */
 function steg(dt){if(!a)return null;if(K.left||K.right||K.up||K.down||K.ax||K.ay||!kan()||!h&&(a.gone||a.dold||!G.actors.includes(a))||(t+=dt)>lang){slapp();return null}
  /* den man har tryckt på märker att Roffe kommer och väntar in honom */if(a.folk&&!a.folk.han&&!a.folk.cyk&&a.folk.st==="ga"&&av(a)<240)a.folk.vanta=Math.max(a.folk.vanta||0,.3);
  const d=av(a);if(d<(a.sak?Math.min(nog,a.sak.r-4):nog)){prata();return null}
  /* den som sitter vid ett bord: gå till den fria platsen bredvid, inte in i bänken */const q_=!h&&a.pos3&&a.folk&&a.folk.nu&&a.folk.nu.sitt,[x,z]=q_&&q_.Zf!=null?[q_.Xf??q_.X,q_.Zf]:pos(a),f={X:X(),Z:Z()};
  /* vägen gäller en stund, som för alla andra: räknas den om i varje bild kan han vela mellan två lika långa vägar runt en lyktstolpe */
  if(!V||(vT-=dt)<0||Math.hypot(V[V.length-1].X-x,V[V.length-1].Z-z)>40){V=iKB()?[{X:x,Z:z}]:NEM.hitta(f,{X:x,Z:z});if(!V.length)V=[{X:x,Z:z}];vT=1.2}
  while(V.length>1&&Math.hypot(V[0].X-f.X,V[0].Z-f.Z)<14)V.shift();
  /* står han still kommer han inte närmare: prata härifrån om det går, annars låt bli. Det är hans egna steg som räknas: den andre kan gå undan, och runt Bennys staket blir det längre innan det blir kortare */
  if(!stod||Math.hypot(f.X-stod.X,f.Z-stod.Z)>22){stod=f;st=0}else if((st+=dt)>1.4){d<(a.sak?a.sak.r+8:104)?prata():slapp();return null}
  const w=V[0],l=Math.hypot(w.X-X(),w.Z-Z())||1;/* fast mot ett hörn eller en person: ta ett steg åt sidan, först åt ena hållet och sedan åt det andra */
  if(st>.3&&!iKB()){const r=Math.atan2(w.Z-f.Z,w.X-f.X),s=st>.85?-1:1;for(const v of[.8,-.8,1.5,-1.5]){const x=Math.cos(r+v*s),z=Math.sin(r+v*s),[gx,gz]=NEM.ga2(f.X,f.Z,f.X+x*30,f.Z+z*30);if(Math.hypot(gx-f.X,gz-f.Z)>24)return[x,z]}}
  return[(w.X-X())/l,(w.Z-Z())/l]}
 const redoSp=o=>!R3||R3.har(o.sp);
 return{tryck,steg,slapp,vill:o=>!!a&&a===o,get a(){return a},pos:()=>a&&pos(a)}})();
