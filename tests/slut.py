"""Sluten (sluten.js, slutA.js, slutB.js, slutfilm.js): vilket som väljs, att A och B går att spela från början till slut på båda kartorna med vanliga tangenter, att läget sparas och går att ta upp igen, att Styggens tomt är fredad och att visaren i testmenyn aldrig rör det riktiga spelet.
T regler, sparning och C, D, E · A och B hela genomspelningar · V alla förhandsvisningar"""
from common import *
# det som alla delar använder. spelaren styr med samma tangenter som en människa och går dit pilen visar
H='''const fel=[],ok=(v,t)=>{if(!v&&fel.length<25)fel.push(t)};window.SLUTTEST=1;
 const dag=(o={})=>{FILM=null;filmStang();$("sheet").hidden=true;$("menu").hidden=true;document.body.classList.remove("bokslut");S=Object.assign(S0(),{night:9,kap:4,cash:300,bil:1},o);S.kommun.sist=S.night;start();G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;for(let i=0;i<4;i++)update(.05)};
 const DP=[700,-965],tan=c=>SLUT.ner({code:c,preventDefault(){}}),dit=(x,z)=>{const l=Math.hypot(x,z)||1;x/=l;z/=l;K.ax=x*Math.cos(AZ)-z*Math.sin(AZ);K.ay=x*Math.sin(AZ)+z*Math.cos(AZ)};
 /* spelar vidare tills klar är sann. val: svaret på frågorna. o.lat: rör ingenting, o.steg(F,E) körs varje steg */
 const kor=(klar,val=0,o={})=>{const L=[],fas=new Set();let n=0,ft=0,si=null,R={},gx=0,gz=0,still=0,fri=0,fr=0,v=null,vt=0;while(!klar()&&n++<(o.max||60000)){
  if(FILM){const F=FILM,s=F.L[F.i];if(s&&s!==si){si=s;s.klar=true;if(s.t)L.push(s.t);if(s.r)L.push(s.r)}if(s&&s.val&&F.t>.4){L.push("? "+s.val.map(v=>v[0]).join(" | "));filmVal(Math.min(val,s.val.length-1));continue}filmTick(.15);continue}
  const F=G.final,E=SLUT.E;if(!F)break;fas.add(F.k+":"+E.endingPhase);ft+=.05;K.ax=K.ay=0;K.shift=true;
  if(!o.lat&&F.lage==="varld"&&!F.las){const X=P.x-WX,Z=Z0(P.y);
   if(F.boss){const b=F.boss;if(b.ph==="folj"){if(b.t>1)tan("Space");else dit(0,b.r%2?1:-1)}else if(b.ph==="sikte"||b.ph==="svar")dit(0,b.r%2?-1:1);else if(b.ph==="lucka")tan("Space")}
   else if(F.kor){dit(Math.cos(0),0);K.ax=.9;K.ay=0;if(n%30===0)tan("Space");if((fri+=.05)>4){fri=0;tan("KeyE")}}
   else{if(SLUT.frid()&&F.k==="A"&&X){const u=SLA.uppdrag(F,E)}const u=(F.k==="A"?SLA:SLB).uppdrag(F,E);if(u){const d=Math.hypot(u.X-X,u.Z-Z);
     if(d>(F.k==="A"?64:60)){if(fr>0){fr-=.05;dit(R.x,R.z)}else{if((vt-=.05)<0||!v||Math.hypot(v[0]-X,v[1]-Z)<16){vt=.5;const mi=PUB.inne({x:u.X+WX,y:412+u.Z/KZ}),in_=PUB.inne(P);if(mi!==in_&&(in_||Z<-880)){/* genom pubens dörr */v=Math.abs(X-DP[0])<14?[DP[0],in_?DP[1]+90:DP[1]-90]:[DP[0],in_?DP[1]-50:DP[1]+50]}else{const w=NEM.vag(P,{x:u.X+WX,y:412+u.Z/KZ});v=[w.x-WX,Z0(w.y)]}}dit(v[0]-X,v[1]-Z)}}
     if(n%12===0){if(F.k==="A"){if(d<340&&/Kebab|Kommunen|Utvägen/.test(u.n))tan("Space");if(d<150&&/Bilen/.test(u.n))tan("KeyE")}else if(d<150)tan(n%24?"KeyE":"Space")}
     if(Math.hypot(X-gx,Z-gz)>30){gx=X;gz=Z;still=0}else if((still+=.05)>4){still=0;fr=.4+Math.random()*2.2;const a=Math.random()*6.28;R={x:Math.cos(a),z:Math.sin(a)}}}}}
  SLUT.tick(.05);if(o.steg)o.steg(F,E);if(o.rita&&n%o.rita===0)render()}
  K.ax=K.ay=0;K.shift=false;ok(n<(o.max||60000),"tar aldrig slut "+[...fas]+JSON.stringify(SLUT.E&&[SLUT.E.currentEndingMap,SLUT.E.happinessProgress,G.final&&G.final.lage,(SLUT.E.currentEndingMap==="land"?1:0),G.final&&G.final.k&&(G.final.k==="A"?SLA:SLB).uppdrag(G.final,SLUT.E),P.x-WX|0,Z0(P.y)|0,G.final&&[G.final.las,G.final.kor,G.final.nere,!!P.gor,!!G.final.dlg,v]]));return{L,fas,ft}};
 const rent=t=>{ok(!FILM&&!G.final&&$("slH").hidden&&$("slP").hidden&&!document.body.classList.contains("final")&&!document.body.classList.contains("film"),"rester efter "+t);ok(P.sp===SP.roffe&&!P.sp.dog,"fel figur efter "+t)};
 const slut_=f=>{f=f||1;window.SLUTTEST=0;return JSON.stringify({fel:fel.length?fel:"inga"})};'''
T='''()=>{'''+H+'''
 try{
 /* vad man gjort avgör, och bara i kapitel 4 */
 const val=(ond,god,o)=>{dag();S.moral.corruption=ond;S.moral.compassion=god;o&&o();return MORAL.borjaSista()};
 ok(val(0,0)==="E","vanlig");ok(val(300,0)==="A","ond");ok(val(300,300)==="A","trehundra låser");ok(val(0,300)==="B","god");ok(val(150,150)==="D"||val(260,260)==="D","blandad");ok(val(0,0,()=>{S.satan.hasPurchasedSoul=true;S.satan.soul.state="SOLD";S.moral.flags.hasSoldSoul=true})==="C","såld själ");dag({kap:3});ok(MORAL.borjaSista()===null,"före kapitel 4");
 ok(["A","B","C","D","E"].every(SLUT.finns)&&!SLUT.finns("F"),"vilka som är byggda");
 /* C, D och E som efter sista kunden */
 const m={C:[0,0],D:[260,260],E:[0,0]};
 for(const id in m)for(const v of[0,1]){dag({epilog:1});S.moral.corruption=m[id][0];S.moral.compassion=m[id][1];if(id==="C"){S.satan.hasPurchasedSoul=true;S.satan.soul.state="SOLD";S.moral.flags.hasSoldSoul=true}let k=0;const c0=S.cash;spelaSlut(()=>{k++;mode="slut"});const R=kor(()=>k>0,v),txt=R.L.join("|");
  ok(k===1&&S.flagg[SLUT_KLAR]===1&&S.moral.flags.endingCompleted&&S.moral.ending===id,id+" klart "+k+S.moral.ending);ok(R.L.length>8&&!/undefined|NaN|\\[object|null/.test(txt),id+" text");ok(S.cash===c0,id+" ändrar kassan");ok(!R.fas.size,id+" är inte film");rent(id+v)}
 /* öppningen är en och samma fram till att det vänder */
 {const t=k=>SLUTS[k].bild().map(s=>s.t||"").filter(Boolean),a=t("A1"),b=t("B1");ok(a[0]===b[0]&&a[1]===b[1],"öppningarna börjar olika");ok(a.filter(s=>/lugna dig/i.test(s)).length>=5,"hopen säger inte åt honom");ok(!b.some(s=>/JÄTTE/.test(s)),"skott i B")}
 /* blodbadet: hopen ligger kvar, folk går att skjuta, djur aldrig, bilen kommer fram */
 {dag();SLUT.prov("A",{fas:"world"});kor(()=>G.final&&G.final.lage==="varld",0,{max:3000});const F=G.final,E=SLUT.E,n=SLHOP.L().length,hop=()=>G.actors.filter(a=>a.hv).length;ok(n>=9&&hop()===n,"kropparna på gatan "+hop());
  SLUT.res("land");kor(()=>G.final.lage==="varld",0,{max:3000});ok(hop()===0,"kroppar på gården");const far=G.actors.filter(a=>a.sp&&a.sp.dog&&a!==P).length;SLUT.satt(P,900,-600);for(let i=0;i<60;i++){G.final.cd=0;G.final.pat=5;SLUT.tryck();SLUT.tick(.05)}ok(!G.actors.some(a=>a.dod),"något på gården dog");SLUT.res("stad");kor(()=>G.final.lage==="varld",0,{max:3000});ok(hop()===n,"kropparna är borta efter resan "+hop());
  const nytt=(x,z,o)=>{for(const a of[...G.actors])if(a.fl||a.sar)kill(a);const p=FOLK.person(3);return act(p.id,WX+x,412+z/KZ,{sp:p.sp,fl:1,...o})};SLUT.satt(P,-600,120);F.boss=null;for(const d of[60,160,300]){for(let v=0;v<6;v++){const a=nytt(-600+d,120);G.final.cd=0;G.final.pat=5;G.final.flT=99;G.final.mus=[-600+d,120];SLUT.tryck();G.final.mus=null;ok(a.dod||a.sar,"träffar inte på "+d);for(let i=0;i<40;i++)SLUT.tick(.05)}}
  const s=nytt(-540,120,{fl:0,sar:{t:0,T:3}});for(let i=0;i<90;i++)SLUT.tick(.05);ok(s.dod,"den sårade ligger kvar för alltid");ok(G.actors.filter(a=>a.dod&&!a.lik).length<=BBK.lik+1&&BB.d.length<=BBK.saker&&BB.s.length<=BBK.flack&&G.blod.length<=BBK.drop,"taken i blodbadet");
  SLUT.satt(P,-600,120);const x=nytt(-540,120,{fl:0,sar:{t:0,T:99}});G.final.avN=0;G.final.cd=0;G.final.pat=5;SLUT.tryck();ok(!!FILM,"ingen avrättningsfilm");kor(()=>!FILM&&G.final.lage==="varld",0,{max:3000});SLA.bilIn(G.final,E);let i=0;while(G.final.bil&&i++<900){if(i%9===0)SLUT.tryck();SLUT.tick(.05)}ok(i<900&&!G.actors.some(a=>!isFinite(a.x)||!isFinite(a.y)),"bilen kommer aldrig fram");kor(()=>G.final.lage==="varld",0,{max:3000});ok(SLUT.E.currentEndingMap==="land","bilen kör fel");
  SLUT.till("credits");kor(()=>!G.final,0,{max:9000});ok(!BB.d.length&&!BB.s.length,"blod kvar efter slutet")}
 /* inga kolfigurer, ingen egen kropp åt det goda slutet */
 ok(!SP.hevhund&&!Object.keys(SP).some(k=>/^kol|skugg/.test(k)),"gamla slutfigurer finns kvar");
 for(const k of["A2","B2"]){const L=SLUTS[k].bild(),t=L.map(s=>[s.t,...(s.r_||[])].join(" ")).join("|");ok(L[0].stopp===1&&/PSYKIATRISKA AVDELNINGEN 7B/.test(t)&&/Tre veckor senare/.test(t),k+" skylten");ok(!/schizo|psykos|diagnos/i.test(t),k+" ställer diagnos")}
 {const a=JSON.stringify(SLUTS.A2.bild()),b=JSON.stringify(SLUTS.B2.bild());ok(/tidning/.test(a)&&!/tidning/.test(b),"tidningen");ok(/servett/.test(b)&&!/servett/.test(a),"servetterna");ok(/"teck":1/.test(b)&&/"teck":0/.test(a),"teckningen")}
 /* läget: eget fack, går att ta upp igen, och vägen tillbaka till före slutet */
 const NY="sistaluckan.slut",sp0=localStorage.getItem("sistaluckan");
 for(const id of["A","B"]){dag({epilog:1});S.moral.corruption=id==="A"?300:0;S.moral.compassion=id==="A"?0:300;S.cash=1234;const c=S.cash,avt=()=>JSON.stringify([S.satan.contracts,S.satan.soul,S.kommun]).replace(/"met":\\d/,""),sk=avt(),m0=JSON.stringify([S.moral.corruption,S.moral.compassion]);let k=0;spelaSlut(()=>{k++;mode="slut"});kor(()=>G.final&&G.final.lage==="varld",0,{max:9000});
  ok(G.final&&SLUT.E&&SLUT.riktig,id+" kommer inte in i världen");ok(SLUT.foreFinns(),id+" ingen punkt före slutet");
  const E=SLUT.E;if(id==="A"){E.environmentDamage.kebab=100;SLUT.ny(E.destroyedBuildingIds,"kebab")}else{SLUT.ny(E.happyNpcIds,"s1");SLUT.ny(E.transformedLocationIds,"kebab")}SLUT.cp();const l=JSON.parse(localStorage.getItem(NY)||"null");ok(l,id+" sparas inte");ok(localStorage.getItem("sistaluckan")===sp0||JSON.parse(localStorage.getItem("sistaluckan")).cash!=null,"spelet skrivs över");
  ok(avt()===sk&&S.cash===c&&JSON.stringify([S.moral.corruption,S.moral.compassion])===m0,id+" rör avtal, skulder, kassa eller moral");
  /* som efter en omladdning */SLUT.res("land",id==="B");kor(()=>G.final&&G.final.lage==="varld",0,{max:3000});ok(SLUT.E.currentEndingMap==="land"&&iSkog(),id+" resan ut");SLUT.res("stad",id==="B");kor(()=>G.final&&G.final.lage==="varld",0,{max:3000});ok(SLUT.E.currentEndingMap==="stad"&&!iSkog(),id+" resan hem");
  ok(id==="A"?SLUT.E.environmentDamage.kebab===100:SLUT.E.happyNpcIds.includes("s1")&&SLUT.E.transformedLocationIds.includes("kebab"),id+" minns inte vad som hänt");
  if(id==="A"){SLA.rasa("kebab");ok(!NEM.fri(SLA.RAS.kebab[0],SLA.RAS.kebab[1],8),"rasmassorna är inget hinder")}
  SLUT.hem&&0;SLUT.till("credits");kor(()=>k>0||!G.final,0,{max:9000});rent("spara "+id);ok(k===1,id+" slutar inte")}
 /* lyckan: samma sak räknas en gång, och den rör aldrig moralen */
 dag();{SLUT.prov("B",{fas:"world"});kor(()=>G.final&&G.final.lage==="varld",0,{max:3000});const F=G.final,E=SLUT.E,m0=JSON.stringify(S.moral);for(let i=0;i<30;i++){SLUT.ny(E.happyNpcIds,"s1");SLB.rakna(F,E)}const a=E.happinessProgress;ok(a>0&&a<=3,"går att mjölka "+a);for(const g of SLB.GAST)if(g[1]==="stad")SLUT.ny(E.happyNpcIds,g[0]);for(const p of SLB.PLAT)if(SLP.find(q=>q.id===p).omr==="stad")SLUT.ny(E.transformedLocationIds,p);for(const q of SLB.MOTE)if(q[1]==="stad")SLUT.ny(E.completedCharacterEncounters,q[0]);SLB.rakna(F,E);ok(E.happinessProgress<100&&E.happinessProgress<=SLK.B.tak[0],"staden räcker ensam "+E.happinessProgress);ok(JSON.stringify(S.moral)===m0,"lyckan ändrar moralen");
  /* blommorna: tak, och aldrig hos Styggen */const gl=STIG.gl;for(let i=0;i<3000;i++)SLB.blom(-800+(i*37%1600),20+(i*13%300));ok(E.flowerTrailState.stad.length<=SLK.B.blom/2&&E.flowerTrailState.stad.length>50,"blommornas tak "+E.flowerTrailState.stad.length);E.currentEndingMap="land";S.omr="skog";for(let i=0;i<400;i++)SLB.blom(gl[0]+20+(i*31%(gl[2]-40)),gl[1]+10+(i*17%(gl[3]-20)));{const L=E.flowerTrailState.land;ok(!L.some(b=>STIG.iTomt(b[0],b[1],0)),"blommor hos Styggen");const n=L.length;SLB.blom(-300,150);ok(L.length===n+1,"inga blommor på gården")};E.currentEndingMap="stad";S.omr="stad";SLUT.till("credits");kor(()=>!G.final,0,{max:9000})}
 /* paus, tangenter och hoppa över */
 dag();SLUT.prov("A",{fas:"world"});kor(()=>G.final&&G.final.lage==="varld",0,{max:3000});{const t=G.time;tan("Escape");ok(G.final.paus&&!$("slP").hidden,"paus");const x=P.x;K.right=true;for(let i=0;i<20;i++)SLUT.tick(.05);ok(P.x===x,"går under paus");K.right=false;$("slF").click();ok(!G.final.paus,"fortsätt");ok(G.time===t,"klockan går");SLUT.hoppa();ok(G.final&&(G.final.boss||FILM),"hoppa över till slutstriden");SLUT.hoppa();kor(()=>mode==="spel"&&!FILM,0,{max:9000});rent("hoppa")}
 ok(TEST().filter(g=>/^Slut/.test(g[0])).length>=3,"flikarna i testmenyn");
 }catch(e){fel.push(String(e.stack).slice(0,700))}return slut_()}'''
# en hel genomspelning: riktig start, båda kartorna, sjukhuset, eftertexterna
G_='''()=>{const ID="ID_";'''+H+'''
 try{dag({epilog:1});S.moral.corruption=ID==="A"?300:0;S.moral.compassion=ID==="A"?0:300;let k=0;const kart=new Set(),skott={t:0},E_={};let sista=null,tomt=0,blMax=0,akt=0,gnMax=0;spelaSlut(()=>{k++;mode="slut"});
 const R=kor(()=>k>0,0,{max:90000,steg(F,E){if(!E)return;kart.add(E.currentEndingMap);akt=Math.max(akt,G.actors.length);if(F.gn)gnMax=Math.max(gnMax,F.gn.length);if(F.lage==="varld")sista=JSON.parse(JSON.stringify(E));if(ID==="B")for(const o of["stad","land"]){const L=E.flowerTrailState[o];blMax=Math.max(blMax,L.length);if(o==="land")for(const b of L)if(STIG.iTomt(b[0],b[1],0))tomt++}for(const a of G.actors)if(E.currentEndingMap==="land"&&STIG.iTomt(a.x-WX,Z0(a.y),0))tomt++;if(F.boss&&(F.boss.a.sp!==SP.roffe))fel.push("fel motståndare")}});
 const t=R.L.join("|");ok(k===1&&S.moral.ending===ID&&S.flagg[SLUT_KLAR],"inte klart");ok(kart.size===2,"kartor "+[...kart]);ok(!/undefined|NaN|\\[object|null/.test(t),"text "+(t.match(/.{20}(undefined|NaN|object|null).{10}/)||""));ok(!tomt,"något inne på Styggens tomt "+tomt);ok(ID==="B"||sista.cabinBoundaryVisited,"aldrig hos Styggen");ok(!STIG.slack,"ljuset är släckt");ok(akt<78&&blMax<=SLK.B.blom/2&&gnMax<=90,"för mycket på en gång "+[akt,blMax,gnMax]);
 for(const p of["opening","world","resolution","hospital","credits"])ok(R.fas.has(ID+":"+p)||/Rolf/.test(t),"fas "+p);
 if(ID==="A"){ok(["kebab","kommunen","puben"].every(q=>sista.destroyedBuildingIds.includes(q)),"hus kvar "+sista.destroyedBuildingIds);ok(["AMrosa","AMkent","AMlena","AMmicke","AMborje","AS1","AS2","AS3","AB"].every(q=>sista.completedCinematics.includes(q)),"möten "+sista.completedCinematics);ok(sista.finalBossStarted&&/Blev det bättre nu, Roffe/.test(t)&&/Vem fan är du/.test(t),"slutstriden");ok(/Jävligt lugn/.test(t),"sjukhuset")}
 else{ok(sista.happinessProgress===100,"lyckan "+sista.happinessProgress);ok(/Vi har pratat|vi har pratat om det här/.test(t)&&/servetter/.test(t),"sjukhuset");ok(sista.completedCharacterEncounters.length>=3,"möten")}
 rent(ID);window.GEN_={ft:R.ft|0,rader:R.L.length,akt,blMax,gnMax,sista};
 }catch(e){fel.push(String(e.stack).slice(0,700))}return slut_()}'''
A=G_.replace("ID_","A",1)
B=G_.replace("ID_","B",1)
# alla förhandsvisningar i testmenyn: startar, ritar, tar slut och lämnar spelet som det var
V='''()=>{'''+H+'''
 try{dag();S.moral.corruption=7;const f=()=>JSON.stringify([S.moral,S.satan,S.kommun,S.cash,S.flagg,S.epilog]),a=f(),l=localStorage.getItem("sistaluckan"),l2=localStorage.getItem("sistaluckan.slut"),x=P.x,g=G.time,n=G.actors.length;let antal=0;
 for(const[flik,kn]of TEST())if(/^Slut/.test(flik))for(const b of kn){if(typeof b==="string")continue;const f_=b.find&&b.find(q=>typeof q==="function");if(!f_||/före slutet/.test(b[0]))continue;const na=flik+" / "+b[0];antal++;try{f_();for(let i=0;i<6;i++){if(FILM){const s=FILM.L[FILM.i];if(s)s.klar=true;filmTick(.3)}else if(G.final)SLUT.tick(.05);render()}
  let i=0;while((G.final||FILM||mode!=="spel")&&i++<4000){if(FILM){const s=FILM.L[FILM.i];if(s){s.klar=true;if(s.val&&FILM.t>.4){filmVal(0);continue}}filmTick(.3)}else if(G.final)SLUT.till("credits");else break}
  ok(mode==="spel"&&!G.final&&!FILM,na+" tar inte slut");ok(f()===a,na+" ändrar spelet");ok(localStorage.getItem("sistaluckan")===l&&localStorage.getItem("sistaluckan.slut")===l2,na+" sparar");ok(P.x===x&&G.time===g&&G.actors.length===n,na+" flyttar något")}catch(e){fel.push(na+": "+String(e.stack).slice(0,260));FILM=null;filmStang();G.final&&SLUT.till("credits");dag();S.moral.corruption=7}}
 ok(antal>30,"antal "+antal);rent("visaren");for(let i=0;i<20;i++)update(.05);window.ANT_=antal}catch(e){fel.push(String(e.stack).slice(0,600))}return slut_()}'''
if __name__=="__main__":
  with sync_playwright() as p:
    for J in(T,A,B,V):
      b,pg=page(p,{'width':1280,'height':720},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(J));b.close()
