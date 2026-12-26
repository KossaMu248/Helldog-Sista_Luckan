"""Rosa Pantern: aldrig kund, stöld och återlämning, inga dubbletter, sabotage, kaststriden och dess drag, jakt, dragkamp, kapitelskydd, sparning."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},H=.033,ut={};const kast={...STRID.pant.vikt};
 const steg=(f,max=3000,varje)=>{for(let i=0;i<max&&!f();i++){update(H);G.spawnT=1e9;if(G.ask&&G.ask.res===null&&G.ask.t<G.ask.d-1)G.ask.res=0;varje&&varje()}return!!f()};
 const dag=(kap=4)=>{S=S0();S.live.ag=1;S.night=5;S.kap=kap;S.film={pant:1,pstrid:1,hund:1,mask:1};start();G.tl=[];G.spawnT=1e9;G.iz=1;P.in=true;if(!G.open)hatch();S.cash=Math.max(S.cash,400);G.nemCd=1e9;while(G.warm.length<5)G.warm.push({k:G.warm.length%2?"burgare":"korv",a:1,b:1,f:true})};
 const fri=()=>!P.lock&&!G.hold&&!G.gral&&!G.strid&&!G.kl&&!G.slakt&&mode==="spel";
 const alltpa=()=>{for(const k in NEM.SAK){const s=NEM.sk(k),b=(G.nem&&G.nem.sak===k?1:0)+(P.bar.includes(k)?1:0)+(s.st==="DROPPED"?1:0)+(NEM.finns(k)?1:0);if(b!==1)return k+" "+s.st+" "+b}return""};
 /* stöld och återlämning av varje sak */
 for(const k of Object.keys(NEM.SAK).filter(k=>k!=="borje")){dag();const st0=S.stock.korv,w0=G.warm.length,k0=S.cash,g0=G.ket;testRosa("titta");const n=G.nem;n.g=(function*(){yield 1e9})();ok(NEM.stjal(n,k),"stjäl "+k);ok(!NEM.finns(k)&&n.sak===k&&NEM.sk(k).st==="CARRIED",k+" bärs");ok(!NEM.stjal(n,k),k+" tas två gånger");ok(!alltpa(),"dubblett "+alltpa());
  if(k==="korv")ok(S.stock.korv===st0-5,"lagret minskar");if(k==="burgare")ok(G.warm.length===w0-1,"en burgare mindre");if(k==="kassa")ok(S.cash<k0,"pengar i fara");if(k==="ketchup"){ok(!NEM.finns("ketchup"),"ingen ketchup");G.tray=null;addT("ketchup");ok(!(G.tray&&G.tray.s.includes("ketchup")),"ketchup går att använda")}if(k==="kaffe"){G.pat=50;coffee();ok(G.pat===50,"kaffe utan kopp")}
  P.in=false;P.x=WX+220;P.y=470;NEM.slapp(n,230,150);ok(NEM.sk(k).st==="DROPPED"&&!n.sak&&NEM.lage()==="DROPPING_OBJECT","tappar "+k);NEM.plocka(k);ok(P.bar.join()===k&&!alltpa(),"bär "+k+alltpa());P.in=true;steg(()=>!P.bar.length,10);ok(NEM.finns(k)&&!alltpa(),k+" tillbaka");
  if(k==="korv")ok(S.stock.korv===st0,"korvlagret "+S.stock.korv);if(k==="burgare")ok(G.warm.length===(w0>WMAX?w0-1:w0),"burgaren "+G.warm.length);if(k==="kassa")ok(!S.dag.bok.stold,"kassan "+S.dag.bok.stold);if(k==="ketchup")ok(G.ket===g0,"ketchupen")}
 /* det som göms går att ersätta, och tillståndet sparas */
 {dag();testRosa("titta");const n=G.nem;NEM.stjal(n,"tang");NEM.slapp(n,300,200);save();ok(load().sak.tang.st==="DROPPED","sparas");ok(NEM.kop().some(o=>o.k==="tang"),"går att köpa");NEM.ersatt("tang");ok(NEM.finns("tang")&&!alltpa(),"ersatt")}
 /* han är aldrig kund */
 {dag();run(cust("trev"));let i=0,ko=0,best=0;for(const b of["forbi","titta","kom","prata","sabotage","vagnsab","stold","falsk"]){testRosa(b);steg(()=>!G.nem,5000,()=>{if(G.queue.some(a=>a.id==="pant"))ko=1;if(G.order&&G.order.c.id==="pant")best=1;if(G.nem&&G.nem.sak&&++i%400===0){P.in=true}});ok(!G.nem,"går aldrig hem: "+b);for(const k in NEM.SAK)NEM.sk(k).st="AVAILABLE"}ok(!ko&&!best,"i kön eller beställer")}
 /* sabotage vid disken går att städa */
 for(const v of["flaskor","servett"]){dag();P.in=true;CK[0]=70;P.phone=true;const f0=vagnFl().length;testRosa("vagnsab",v);P.phone=true;CK[0]=70;steg(()=>smu().valt||smu().skr.length,900,()=>{P.phone=true});ok(v==="flaskor"?smu().valt&&vagnFl().length>f0:smu().skr.length>=7,"sabotage "+v);P.phone=false;steg(()=>!G.nem,1500);stada();steg(()=>!P.stad,200);ok(!smu().valt&&!vagnFl().length&&!smu().skr.some(s=>s[3]<=5),"städat "+v)}
 /* kaststriden: en spelare som reagerar 0,2 s efter kastet, en som står still och en som trycker på måfå */
 const DR={};const strid1=(typ,drag)=>{dag();testAnfall(drag);let D=null;const b0=n_("ENCOUNTER_COMPLETED");steg(()=>{if(G.strid)D=G.strid;return D&&!G.strid&&(!G.slakt||!D)||!G.nem},4500,()=>{const d=G.strid;if(!d||d.fas!=="kamp")return;
   if(typ==="van")for(const b of d.lost)if(b.akt&&!b.sett&&b.t>.2){b.sett=1;d.cd=0;const o=b.m[0]-CK[0];if(Math.abs(o-d.dx)<36)stridNer(d,Math.abs(o)<25?pick(["a","d"]):o>0?"a":"d");d.nd=1}
   if(typ==="slump"&&Math.random()<.12){stridNer(d,pick(["a","d","s"]))}if(typ==="slump"&&d.nd&&Math.random()<.1)d.nd=0});return D};
 const rak={};const n_=k=>rak[k]||0,av=["ENCOUNTER_COMPLETED","OBJECT_STOLEN","OBJECT_RECOVERED","NEMESIS_ESCAPED","CLINCH_ENDED"].map(k=>BUSS.on(k,()=>rak[k]=n_(k)+1));
 const res={van:[],still:[],slump:[]};for(let i=0;i<21;i++){const typ=["van","still","slump"][i%3],D=strid1(typ);if(!D){fel.push("ingen strid "+i);continue}for(const m of D.drag||[])DR[m]=(DR[m]||0)+1;res[typ].push([D.kast,D.traff,Math.round(D.t),D.temp|0,D.stulen||D.skal||D.fas,D.fingrar||0].join("/"));
  if(D.stulen){ok(!alltpa(),"dubblett efter strid "+alltpa());ok(G.nem&&(G.nem.sak===D.stulen||NEM.sk(D.stulen).st!=="STOLEN"),"flyr med saken")}
  const h=steg(()=>fri()&&(!G.nem||/ESCAP|HID|RETR|RETUR|DISTR|APPR|SEARCH|RECOV|CONF/.test(G.nem.st)),1200);ok(h,"låst efter strid "+JSON.stringify([typ,P.lock,G.hold,!!G.gral,!!G.strid,!!G.slakt,G.nem&&G.nem.st]));ok(steg(()=>!G.nem,4000),"stannar kvar "+(G.nem&&G.nem.st));ok(!G.kol.length&&!G.queue.some(a=>a.id==="pant"),"Rosa dör inte");ok(P.lock===false&&G.hold===0,"fritt")}
 ok(res.van.filter(s=>s.includes("hund")).length<4,"går inte att lära sig "+res.van);
 /* låtsaskastet: den som duckar tidigt blir av med något, den som väntar slår bort handen */
 for(const tidig of[1,0]){STRID.pant.vikt={rak:0,fint:0,drojt:0,dubbel:0,kurva:0,stor:0,grepp:1};STRID.pant.grepp=0;dag();G.pat=100;testAnfall("grepp");smu().stor=1;let D=null;steg(()=>{if(G.strid)D=G.strid;return D&&(D.stulen||D.fingrar)},2500,()=>{const d=G.strid;if(d&&d.fas==="kamp"&&tidig&&d.ladd&&!d.lage){d.cd=0;stridNer(d,"s")}if(d&&d.lage==="duck")d.lt=Math.min(d.lt,.5)});ok(D&&(tidig?D.stulen&&G.nem.sak===D.stulen:D.fingrar&&!D.stulen),"låtsaskast "+tidig+JSON.stringify(D&&[D.stulen,D.fingrar,D.drag]));
  if(tidig&&D&&D.stulen){ok(steg(()=>G.nem&&G.nem.st==="ESCAPING"&&!G.strid,60),"flyr direkt");ok(fri(),"Roffe kan springa efter")}}
 STRID.pant.vikt=kast;STRID.pant.grepp=5;
 /* dubbelkastets två banor och skruven landar där siktet säger */
 {dag();testAnfall();steg(()=>G.strid&&G.strid.fas==="kamp",2000);const D=G.strid;D.fas="prov";for(const o of[{t:1.05},{kurva:52,t:.6},{kurva:-52,t:.6},{}]){D.lost=[];D.traff=0;D.mal=null;malpunkt(D);D.off=300;D.hand="korv";const b=kasta(D,o),m=b.m;let q=null;for(let i=0;i<300&&b.p[2]>-88&&b.akt;i++){q=[...b.p];flygSteg(D,b,.005)}ok(Math.abs(b.p[0]-m[0])<8,"banan "+JSON.stringify(o)+(b.p[0]-m[0]|0));ok(b.t>=STRID.minst-.05,"för snabbt "+b.t)}D.lost=[];stridSlut()}
 /* full temp: han brinner men överlever */
 {dag();testAnfall();steg(()=>G.strid&&G.strid.fas==="kamp",2000);varmare(G.strid,100);ok(steg(()=>G.nem&&G.nem.a.brand>0&&!G.slakt,1200),"brinner");ok(steg(()=>!G.nem&&fri(),1500)&&!G.kol.length,"springer hem")}
 /* luckan stängs mitt i */
 {dag();testAnfall();steg(()=>G.strid&&G.strid.fas==="kamp",2000);const e0=rak.WORKDAY||0;let slut=0;const a=BUSS.on("WORKDAY_ENDED",()=>slut++);fNer();steg(()=>G.slutar,90);ok(G.slutar==="konflikt","stängt");steg(()=>slut,700);a();ok(slut===1&&!G.strid,"en avräkning "+slut)}
 /* jakt: grillen och kön går vidare, kunderna reagerar */
 {dag();run(cust("viktor"));steg(()=>G.queue[0]&&at(G.queue[0])&&G.order,1500);G.queue[0].irr=10;G.slots[0]={k:"korv",a:0,b:0,f:false};testRosa("titta");const n=G.nem;NEM.stjal(n,"spade");n.a.x=WX+400;n.X=400;n.Z=200;n.g=(function*(){yield 1e9})();P.in=false;P.x=WX+500;P.y=500;const a0=G.slots[0].a,t0=G.time;let sagt=0;steg(()=>0,240,()=>{if(G.utS)sagt=1});ok(G.slots[0].a>a0+.5,"grillen går");ok(G.time>t0,"klockan går");ok(sagt,"kunderna reagerar")}
 /* dragkampen: går alltid att släppa, F stänger inte luckan, figurerna sitter ihop */
 for(let i=0;i<8;i++){dag();testRosa("titta");const n=G.nem;NEM.stjal(n,"ketchup");n.st="ESCAPING";n.X=250;n.Z=128;n.a.x=WX+250;n.a.y=412+128/KZ;P.in=false;P.x=WX+210;P.y=412+128/KZ;NEM.ta();ok(G.kl,"dragkamp");steg(()=>!G.kl||G.kl.t>.8,60);if(G.kl){const d=Math.hypot(P.x-n.a.x,(P.y-n.a.y)*KZ);ok(d>44&&d<64,"avstånd "+d);ok(NEM.fri(P.x-WX,(P.y-412)*KZ,6)&&NEM.fri(n.X,n.Z,6),"i en vägg")}
  if(i<3){NEM.tangent("f",{code:"KeyF"});ok(!G.kl&&!G.hf&&!G.slutar,"släpper")}else steg(()=>!G.kl,700,()=>{if(G.kl&&i>5){K.left=G.kl.F.x>.06;K.right=G.kl.F.x<-.06;if(NEM.pulsNu())NEM.ryck()}});K.left=K.right=false;ok(!G.kl,"dragkampen tar slut");ok(steg(()=>!(P.fall>0),200)&&!P.lock,"fri efter dragkamp");ok(!alltpa(),"dubblett "+alltpa())}
 /* flykten: aldrig i väggar */
 for(let i=0;i<6;i++){dag();testRosa("stold",pick(["ketchup","tang","kassa","mobil"]));const n=G.nem;let vagg=0;n.g=(function*(){})();n.X=-20;n.Z=60;NEM.stjal(n,"tang");n.g=null;NEM.slapp(n);n.g=(function*(){yield 0})();steg(()=>!G.nem,2000,()=>{if(G.nem&&!NEM.fri(G.nem.X,G.nem.Z,4)&&Math.abs(G.nem.X)<1300&&G.nem.Z>-250)vagg++});ok(vagg<6,"i vägg "+vagg)}
 /* kapitlen */
 {const L=k=>{dag(k);const s=new Set();for(let i=0;i<150;i++){S.nem=null;G.stT=-999;G.stN=0;G.anf=0;G.sedd.borjes=1;for(const q in NEM.SAK)NEM.sk(q).st="AVAILABLE";NEM.regi();s.add(G.nem.typ);G.actors=G.actors.filter(a=>a!==G.nem.a);G.nem=null}return s};const a=L(1),b=L(2),d=L(4);ok([...a].every(t=>t==="forbi"||t==="titta"),"kapitel 1: "+[...a]);ok(b.has("stold")&&b.has("sabotage")&&!b.has("anfall"),"kapitel 2: "+[...b]);ok(d.has("anfall"),"kapitel 4: "+[...d])}
 {dag(3);G.tl=[[G.time+8,"borje1"]];ok(NEM.skydd(),"skydd före");testRosa("prata");steg(()=>!G.nem,1500,()=>{G.tl=[[G.time+8,"borje1"]]});ok(!G.nem,"går undan för Börje");G.nemCd=0;steg(()=>G.nem,200,()=>{G.tl=[[G.time+8,"borje1"]]});ok(!G.nem,"dyker inte upp");ok(!NEM.kanAnf(),"ingen strid i kapitel 3")}
 av.forEach(f=>f());return JSON.stringify({massa:DR.stor>0,fel:fel.length?fel:"inga",res,DR,rak})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
