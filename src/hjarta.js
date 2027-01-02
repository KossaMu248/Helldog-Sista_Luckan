/* ===== HJÄRTAT PÅ GÅRDEN I SLUT A =====
   Ägaren: vid Roffes minnen (MINNE i slutA.js) och bordet hos Styggen står det aldrig något om E. Man hör bara hjärtat, starkare ju närmare man är, och ju mer han har förstått desto hårdare och fortare slår det.
   HJART.insikt() är hur mycket han förstått (0 till 1): varje minne och till sist boken. I filmen om boken (ABK) går det från det han redan vet upp till 1. HJART.nara() är hur nära ett minne man är (0 till 1).
   Det ligger utanför musiken och hörs även om den är avstängd. Körs av ljud() i slutA.js, i världen och i filmen */
const HJARK={hor:430/* så långt hörs ett minne */,bord:620,puls:[50,138]/* slag i minuten, från ingenting till allt */,styrka:.62};
const HJART=(()=>{let t=0,sist=null;const klar=(E,id)=>E.completedCinematics.includes(id),
 insikt=E=>{const n=SLA.MINNE.filter(m=>klar(E,m[0])).length,b=klar(E,BOKF.id),g=.08+.1*n+(b?.42:0);return BOKF.film?g+(1-g)*cl(FILM.i/(FILM.L.length-3),0,1):Math.min(1,g)},
 /* hur långt det är till minnet: till kanten av det, inte till dess mitt */avst=m=>{const b=m[5]||[m[1],m[2],0,0],X=P.x-WX,Z=Z0(P.y);return Math.hypot(Math.max(0,Math.abs(X-b[0])-b[2]),Math.max(0,Math.abs(Z-b[1])-b[3]))},
 nara=E=>{let n=0;for(const m of SLA.MINNE)if(!klar(E,m[0]))n=Math.max(n,1-avst(m)/HJARK.hor);if(!klar(E,BOKF.id)){const p=STIG.ut(85,-4);n=Math.max(n,1-Math.hypot(P.x-WX-p[0],Z0(P.y)-p[1])/HJARK.bord)}return cl(n,0,1)};
 function slag(v,h,p){const d=Math.max(.15,p*.3);tone(56,.17,"sine",v,38);tone(47,.21,"sine",v*.78,33,d);/* den ljusare delen hörs i små högtalare, och växer när det slår hårt */tone(112,.08,"triangle",v*(.12+.3*h),66);tone(94,.09,"triangle",v*(.08+.22*h),58,d);if(h>.35){noise(.045,150,v*h*.9);noise(.05,120,v*h*.7,d)}}
 return{insikt,nara,avst,get sist(){return sist},tick(dt,F,E){const film=BOKF.film,i=insikt(E),n=film?1:nara(E);if(E.currentEndingMap!=="land"||F.paus||F.lage==="film"&&!film||F.bil){t=.2;sist=null;return}
  const v=film?.3+.7*i:n*n*(.4+.6*i)+.16*i*(1-n*n);sist={i,n,v,puls:HJARK.puls[0]+(HJARK.puls[1]-HJARK.puls[0])*(film?i:i*.62+n*.16)};t-=dt;if(t>0)return;const p=60/sist.puls;t=Math.max(.05,t+p);if(v>.015)slag(HJARK.styrka*v,film?i:i*.8*n,p)}}})();
