"""Kaststriden: banor, träffar, hopp, duckning, temp, Helldog, senap, fläckar, mat, stängning, minne, inga låsningar."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},H=.033;const EV_={},av=[];for(const k of["ENCOUNTER_STARTED","ENCOUNTER_COMPLETED","OBJECT_THROWN","OBJECT_DODGED","PLAYER_SPLASHED","EQUIPMENT_CONTAMINATED","HATCH_CLOSED","EARLY_CLOSURE","WORKDAY_ENDED"])av.push(BUSS.on(k,d=>(EV_[k]=EV_[k]||[]).push(d)));const n=k=>(EV_[k]||[]).length;
 const steg=(f,max=4000)=>{let i=0;for(;i<max&&!f();i++){update(H);G.spawnT=1e9;if(G.ask&&G.ask.res===null)G.ask.res=0}return f()};
 const dag=()=>{S=S0();S.night=3;S.film.kast1=1;start();G.tl=[];G.spawnT=1e9;G.iz=1;P.in=true;if(!G.open)hatch()};
 const borja=(sak,agg=60)=>{testStrid(sak,agg);ok(steg(()=>G.strid&&G.strid.fas==="kamp"),"striden börjar");const D=G.strid;D.fas="prov";D.hand=null;D.c.item=null;return D};/* "prov": kunden kastar inte själv */
 /* ett kast för hand mot Roffe. svar(D,b) körs varje steg */
 const skott=(D,k,m,svar)=>{D.fas="kamp";const b={k,p:[34,150,90],v:0,g:KAST[k].g,rot:[0,0,0],spin:[0,0,0],r:KAST[k].r,akt:1,t:0,spr:0};b.v=bana(b.p,m,.9,b.g);D.lost.push(b);const x0=b.p[2];let syns=0;for(let i=0;i<60&&b.akt;i++){const z=b.p[2];svar&&svar(D,b);for(const r of[1]){rorelse(D,H);for(let j=0;j<3;j++){if(D.lost.includes(b))flygSteg(D,b,H/3);droppTick(D,H/3)}}if(b.p[2]<z)syns++}D.lage=null;D.cd=0;D.nd=0;D.temp=Math.min(D.temp,50);for(let i=0;i<30;i++){rorelse(D,H);droppTick(D,H)}D.lost=D.lost.filter(o=>o!==b);return syns};
 dag();let D=borja("stor");const X=CK[0],huvud=[X,140,-88],nar=(t,k)=>{let g=0;return(D,b)=>{if(!g&&b.t>=t){g=1;stridNer(D,k)}}};
 ok(smu().stor===1,"flaskan borta från disken");
 const te0=D.temp;ok(skott(D,"stor",huvud)>8,"saken flyger genom luften");ok(D.traff===1&&n("PLAYER_SPLASHED")===1,"träffar den som står still");ok(D.temp===te0+STRID.temp.tung,"tempen stiger");ok(smu().troja>0,"senap på tröjan");ok(smu().fl.length>5&&n("EQUIPMENT_CONTAMINATED")===1,"senap på disken");
 for(const[k,s]of[["a","vänster"],["d","höger"]]){const t=D.traff,u=D.undvek;skott(D,"ketchup",huvud,nar(.6,k));ok(D.traff===t&&D.undvek===u+1,"hopp "+s)}
 {const t=D.traff;skott(D,"korv",huvud,nar(.55,"s"));ok(D.traff===t,"duckning")}
 {D.dx=0;const t=D.traff;skott(D,"korv",[X-44,140,-88],nar(.5,"a"));ok(D.traff===t+1,"hopp in i ett kast som går bredvid")}
 {const u=D.utr;skott(D,"stor",[52,100,-40],nar(.4,"a"));ok(D.utr===u+1&&smu().grill===1&&S.dag.skador===1,"grillen skadas en gång")}
 {/* maten: smutsas, skyddas */G.warm.forEach(s=>s.kl=0);skott(D,"ketchup",[LA.klart[0],100,-34]);ok(G.warm.some(s=>s.kl),"maten smutsas")}
 for(const k of[" ","e","r"]){D.lage=null;stridNer(D,k);ok(!D.lage,"bara tre val")}
 /* sikten: alltid mot där han är när saken lämnar handen. Står han still där blir han träffad, även duckad */
 for(const[dx,du]of[[-50,0],[0,0],[50,0],[0,1]])for(const k of["korv","choklad","servett","ketchup"]){D.fas="kamp";D.lost=[];D.dx=dx;D.duck=du;malpunkt(D);D.hand=k;D.antal[k]=9;const t=D.traff,b=kasta(D);ok(Math.abs(b.m[0]-CK[0]-dx)<=3,"siktar där han står "+dx);ok((b.m[2]-b.p[2])/b.v[2]<.7,"kastet är för långsamt");for(let i=0;i<300&&b.akt;i++)flygSteg(D,b,.005);ok(D.traff===t+1,"står still och klarar sig "+[k,dx,du]);D.temp=20}D.fas="prov";D.lost=[];D.mal=null;D.dx=D.duck=0;D.kast=0;D.mat=0;
 ok(!window.siktRita&&typeof siktRuta==="undefined","inget sikte");
 /* kastade saker finns bara på ett ställe */
 {const w=G.warm.filter(s=>s.k==="korv").length;const sv=S.dag.svinn.korv;taKast(D,"korv");ok(G.warm.filter(s=>s.k==="korv").length===w-1&&S.dag.svinn.korv===sv+1&&D.hand==="korv"&&D.c.item==="dogN","korven flyttas, kopieras inte");D.hand=null;D.c.item=null;G.ket=8;NEM.sk("ketchup").st="AVAILABLE";taKast(D,"ketchup");ok(!NEM.finns("ketchup"),"ketchupen är i handen");D.hand=null;D.c.item=null;landat(D,{k:"ketchup",p:[30,2,90],rot:[0,0,0]});ok(NEM.sk("ketchup").st==="DROPPED","ketchupen ligger på gatan")}
 /* fläckarna finns kvar efteråt och i sparfilen */
 const fl=smu().fl.length;stridSlut();G.hold=0;G.gral=null;G.tasks=G.tasks.filter(t=>t.amb);G.actors=G.actors.filter(a=>a.amb);G.queue=[];ok(smu().fl.length===fl,"fläckarna ligger kvar");ok(!document.body.classList.contains("strid")&&$("lk").hidden,"vanliga spelet tillbaka");save();ok(load().dag.smuts.fl.length===fl,"fläckarna sparas");
 {const t=G.time;renderCook();stada();ok(steg(()=>!P.stad,300)&&!vagnFl().length&&!P.lock&&G.time>t+3,"städning")}
 /* många strider med slumpade knappar: rimlig längd, rätt antal kast, inget låser sig */
 const tider=[],ut={},kast=[];for(let i=0;i<24;i++){dag();const e0=n("ENCOUNTER_COMPLETED"),sp=i%3;testStrid(null,40+i*2.4);G.pat=[100,60,30][i>>3];G.spawnT=1e9;let q=0;const slut=steg(()=>{const D=G.strid;if(D&&D.fas==="kamp"){const b=D.lost.find(b=>b.akt&&!b.ret);if(sp===0&&Math.random()<.1)stridNer(D,pick(["a","d","s"]));if(sp===1)for(const b of D.lost)if(b.akt&&!b.sett&&b.t>.2){b.sett=1;D.cd=0;const o=b.m[0]-CK[0];if(Math.abs(o-D.dx)<36)stridNer(D,Math.abs(o)<25?pick(["a","d"]):o>0?"a":"d");D.nd=1}if(sp===0&&D.nd&&Math.random()<.1)D.nd=0}return n("ENCOUNTER_COMPLETED")>e0&&!G.strid&&!G.gral&&G.hold===0},4500);if(!slut){fel.push("låst "+i+" "+JSON.stringify([G.strid&&G.strid.fas,G.hold,!!G.gral]));break}
  const d=EV_.ENCOUNTER_COMPLETED[e0];tider.push(d.sek);kast.push(d.kast);{const g=["slump","vaken","still"][sp]+":"+d.ut;ut[g]=(ut[g]||0)+1;if(d.ut!=="helldog"&&sp===1)ut.klarar=(ut.klarar||0)+1}ok(!P.lock&&P.in&&G.open&&mode==="spel","fritt efteråt");ok(G.ket>=0&&S.stock.brod>=0&&["AVAILABLE","DROPPED","RETURNED","REPLACED"].includes(NEM.sk("ketchup").st),"lagret helt");ok(!G.warm.some(s=>s.kl),"smutsig mat slängd")}
 /* full temp: hunden direkt, kunden blir kol, inget att lugna sig med */
 {dag();G.pat=80;testStrid("stor",90);steg(()=>G.strid&&G.strid.fas==="kamp");const D=G.strid,c=D.c,e0=n("ENCOUNTER_COMPLETED"),r0=S.rep;let lugn=0;D.fas="kamp";D.dx=0;D.lage=null;varmare(D,100-D.temp);const t0=T,x0=CK[0];ok(steg(()=>{if(G.combo||G.kok)lugn=1;return G.slakt&&G.slakt.eld>0},300),"elden kommer");ok(T-t0>3&&T-t0<9,"han svär först "+(T-t0));ok(Math.abs(G.slakt.x-x0)<1,"hunden står kvar "+[G.slakt.x,x0]);ok(steg(()=>{if(G.combo||G.kok)lugn=1;return G.kol.length>0},1200),"kunden blir kol");ok(!lugn,"går att lugna sig");ok(S.rep<r0&&n("ENCOUNTER_COMPLETED")===e0+1&&EV_.ENCOUNTER_COMPLETED[e0].ut==="helldog","följder");ok(steg(()=>P.beast<=0&&!P.lock&&G.hold===0&&!G.gral&&!G.strid,900)&&!G.actors.includes(c),"fritt efter hunden")}
 ok(Object.keys(ut).some(k=>k.endsWith("helldog")),"står man still blir det hunden "+JSON.stringify(ut));
 ok(Math.max(...kast)<=36&&Math.min(...kast)>=1,"antal kast "+kast);ok(Math.max(...tider)<=70,"längd "+tider);
 /* den som reagerar i tid klarar sig oftast */ok(ut.klarar>4,"går inte att försvara sig "+JSON.stringify(ut));
 /* luckan stängs mitt i */
 dag();testStrid("stor",80);steg(()=>G.strid&&G.strid.fas==="kamp");const w0=n("WORKDAY_ENDED"),e0=n("EARLY_CLOSURE");fNer();steg(()=>G.slutar,80);ok(G.slutar==="konflikt"&&n("HATCH_CLOSED")===1&&n("EARLY_CLOSURE")===e0+1,"stängt i strid");steg(()=>S.dag.n!==3||S.sista,600);ok(n("WORKDAY_ENDED")===w0+1&&!G.strid,"en avräkning");{const R=S.sista,s=Object.values(R.bok).reduce((a,b)=>a+b,0);ok(R.typ==="konflikt"&&R.res===s,"summan stämmer")}ok(!S.dag.smuts,"ny dag är ren");
 av.forEach(f=>f());return JSON.stringify({fel:fel.length?fel:"inga",ut,tider,kast})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
