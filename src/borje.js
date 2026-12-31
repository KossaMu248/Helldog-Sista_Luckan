/* ===== BÖRJE: SCENEN I KAPITEL 3, SISTA KUNDEN OCH SLUTET ===== */
/* Börje löser en konflikt en enda gång i hela spelet: vasten(). Ingen annan händelse får låta honom bjuda på mat för att rädda ett läge.
   Flaggorna ligger i S.flagg och sparas */
const BORJE_KLAR="BORJE_ICONIC_INTERVENTION_COMPLETED",SLUT_KLAR="HELLDOG_FINAL_COMPLETED";
const borjeKlar=()=>!!S.flagg[BORJE_KLAR];
/* bilder över hela skärmen medan spelet och chatten går vidare. Väntar tills de är slut */
function*narbilder(L){pip(L);if(!PIP)return;const p=PIP;p.hel=1;document.body.classList.add("narb");yield()=>PIP!==p}
/* --- kapitel 3: Mannen i den rutiga västen --- */
function*vasten(){if(S.kap!==3||borjeKlar())return yield*EV.krister();if(G.time>EKO.stanger-30)return;/* för sent ikväll: målet är inte klart, så han kommer i morgon */
 G.hold++;G.borjeEv=1;const ok=yield*vastScen();G.hold=Math.max(0,G.hold-1);G.borjeEv=0;vastSlut();if(!ok)aterBorje()}
function vastSlut(){if(PIP&&PIP.hel)pipSlut();if(G.bscen){if(G.gral===G.bscen.k)G.gral=null;G.bscen=null;P.lock=false}G.hush=false}
/* avbröts scenen innan den var klar kommer den igen, samma kväll om tiden räcker, annars nästa dag (timeline() lägger ouppklarade mål först) */
function aterBorje(){const D=S.dag;if(!D||D.avr||borjeKlar())return;D.ev=D.ev.filter(e=>e!=="borje1");if(G.time<EKO.stanger-70&&!G.closing&&!G.slutar){G.tl.push([G.time+30,"borje1"]);G.tl.sort((a,b)=>a[0]-b[0])}}
/* bilderna. K är kunden till vänster, B Börje till höger */
const VBILD={
 K:o=>Object.assign({w:"krister",x:-24,ry:.9,mood:"arg",arm:"ladda",item:"st_choklad",arm2:"fist"},o),
 B:o=>Object.assign({w:"borje",x:34,ry:-1.25,arm:"offer",item:"burger",arm2:"hold",item2:"burger"},o),
 bada:(s,a,b)=>Object.assign({},a,{w2:b,bg:"gata",z:88,dy:-6,cx:4,push:.5},s)};
const vastBilder1=()=>{const{K,B,bada}=VBILD;return[
 bada({z:64,dy:0,cx:-8,d:3.2,push:0},K({t:"En sista chans. Sen kastar jag."}),B({x:t=>34+46*Math.pow(1-cl((t-1.3)/1.1,0,1),2)})),
 Object.assign(B({x:0,ry:-.55}),{z:25,dy:-35,cx:-25,bg:"gata",d:1.9,push:1}),
 Object.assign(B({x:0,ry:-.55}),{z:44,dy:-22,cx:0,bg:"gata",d:1.8,push:1}),
 Object.assign(B({x:0,ry:-.35}),{z:33,dy:1,bg:"gata",d:2.4,push:.6})]};
const vastBilder2=()=>{const{K,B,bada}=VBILD;return[
 bada({d:2.8},K({t:"Jag har faktiskt rättigheter! Jag känner folk!"}),B()),
 bada({d:1.5},K(),B()),
 bada({d:2.2},B({t:"Ta det här å ät."}),K())]};
const vastBilder3=()=>{const{K,B,bada}=VBILD;return[
 bada({d:2.8,z:62,cx:-10},K({t:"Och SEN ska jag ringa kommunen!"}),B()),
 bada({d:1.4},K(),B()),
 Object.assign(B({x:0,ry:-.6}),{z:40,dy:-1,bg:"gata",t:"TA DET HÄR Å ÄT!",lv:3,d:2.4,push:1}),
 bada({d:3.4,push:0},K(),B())]};
const vastBilder4=()=>{const{K,B,bada}=VBILD;return[
 Object.assign(B({x:0,ry:-.3}),{z:29,dy:1,bg:"gata",t:"TA DET HÄR Å ÄÄÄT!",lv:6,d:3,push:2.4}),
 bada({d:2.6,push:0},K({mood:"ledsen",arm:"limp",item:null,arm2:"down"}),B()),
 bada({d:2.2,push:0},K({mood:"lugn",arm:"hold",item:"burger",arm2:"down",t:"…Tack."}),B({arm:"down",item:null})),
 Object.assign(B({x:0,ry:-.3,arm:"down",item:null}),{z:33,dy:1,bg:"gata",d:2,push:.3})]};
function*vastScen(){const t0=T,sent=()=>T-t0>300||G.time>EKO.stanger-4,vid_=c=>{const f=front(c);return()=>f()||sent()},hem=(...L)=>{for(const c of L)if(c&&!c.gone)run(bye(c));return 0};
 /* han handlar som vanligt: två hamburgare */
 yield*engang("borje",borjeFilm);const b=borje();put(b);yield vid_(b);if(b.gone||sent())return hem(b);
 roffe("Börje. Vad ska du ha?");yield 1.8;say(b,"Två hamburgare.");const r=yield*ask("Börje","Två hamburgare.",["Är båda till dig?","Som vanligt.","Visst."],8);if(b.gone)return 0;if(r>=0)roffe(["Är båda till dig?","Som vanligt.","Visst."][r]);yield 1.4;if(r===0)yield say(b,"Mm.");
 const ok=yield*serve(b,{k:"burgare",bread:true,s:[],n:2},{t:200});if(!ok||b.gone)return hem(b);
 {const i=G.queue.indexOf(b);if(i>=0)G.queue.splice(i,1)}b.item=b.item2="burger";b.arm=b.arm2="hold";yield 1;say(b,"Bra.");yield*go(b,WX+112,476,60);b.dir=-1;b.sd=60;yield 2.5;
 /* en annan kund */
 const k=enter("krister");k.gralat=1;put(k);yield vid_(k);if(k.gone||b.gone||sent())return hem(k,b);
 yield say(k,"Sju minuter har jag stått här. Och du ska kalla dig näringsidkare?",{lv:2});const V=["Du får ingen mat.","Vuxna äter hemma vid den här tiden.","Det vill jag också."],v=yield*ask("Krister","Finns det nån vuxen jag kan prata med?",V,9);if(k.gone||b.gone)return hem(k,b);roffe(v>0?V[v]+" Du får ingen mat.":V[0]);konflikt(k);chat("sark",3);viral(3,"neka");yield 2.6;
 yield say(k,"Det här är ett övergrepp! Jag står kvar tills jag får äta!",{lv:3});if(k.gone||b.gone)return hem(k,b);roffe("Nej. Gå hem.");yield 1.8;
 /* allt ser ut som en vanlig kaststrid: kameran går nära, kunden tar något och laddar */
 G.bscen={k,b,t0:T};P.lock=true;P.goal=null;P.dir=-1;G.gral=k;G.shake=4;tone(80,.8,"sawtooth",.1,60);k.arm=k.arm2="fists";chat("kombo",3);yield say(k,"Vet du hur långt jag kan kasta?",{lv:4});
 const q=yield*ask("Krister","Vet du hur långt jag kan kasta?",["Lugnt: ”Lägg händerna på disken så pratar vi.”","Stå kvar: ”Kom igen då.”"],7);roffe(q===0?"Lägg händerna på disken så pratar vi.":"Kom igen då.");yield 1.2;if(k.gone||b.gone)return hem(k,b);
 k.item="st_choklad";k.arm="ladda";k.arm2="fist";for(let i=0;i<4;i++)tone(58,.2,"square",.1,42,i*.42);b.arm="offer";b.arm2="hold";run(go(b,k.x+74,k.y+8,85));yield 1.7;b.dir=-1;b.ry3=-1.7;G.hush=true;
 yield*narbilder(vastBilder1());chat("borje",4);viral(8,"borje");
 yield*narbilder(vastBilder2());chat("offer",3);yield 1.6;
 yield*narbilder(vastBilder3());chat("vol",3);viral(6,"borje2");
 yield*narbilder(vastBilder4());if(k.gone||b.gone)return hem(k,b);
 /* fred */
 S.flagg[BORJE_KLAR]=S.night;delmal("borje");ach("max");ach("fred");S.xp+=40;S.rep+=3;G.sparT=0;chat("fred",4);viral(14,"max");
 k.arm=k.arm2="down";k.item="burger";k.arm="hold";b.item=null;b.arm="down";b.ry3=null;G.gral=null;G.hush=false;G.bscen=null;P.lock=false;head(pick(["Man höll fram hamburgare tills det blev fred.","Man i rutig väst löste konflikt. Använde fyra ord."]));run(bye(k,-1));
 /* rättar till västen och äter sin egen */
 b.arm="belly";yield 1.6;b.arm="hips";yield 1;b.arm="down";roffe(pick(["Nu kommer alla vägra gå.","Du vet att det där lär dem fel sak?","Du betalade för den där."]));yield 2.6;b.arm2="phone";yield 3.2;b.arm2="hold";if(!b.gone)yield say(b,"Jaha.");b.item2=null;b.arm2="down";if(!b.gone)run(bye(b,1));return 1}
/* --- början av kapitel 2: han presenteras. Han handlar och går. Han löser ingenting och bjuder ingen --- */
function*borjeHej(){if(S.film.borje||S.kap!==2)return;const b=borje();put(b);yield front(b);if(b.gone)return;yield*engang("borje",borjeFilm);if(b.gone)return;say(b,"Två hamburgare.");const V=["Två? Är du två?","Och vem är du?","Kommer."],r=yield*ask("Börje","Två hamburgare.",V,8);if(b.gone)return;if(r>=0){roffe(V[r]);yield 1.6;yield say(b,["Nej.","Börje.","Mm."][r])}
 const ok=yield*serve(b,{k:"burgare",bread:true,s:[],n:2},{t:140});if(!ok||b.gone)return;const i=G.queue.indexOf(b);if(i>=0)G.queue.splice(i,1);b.item=b.item2="burger";b.arm=b.arm2="hold";yield 1;yield say(b,"Bra. Jag kommer tillbaka.");roffe(pick(["Det låter som ett hot. Fast mysigt.","Han sa åtta ord. Det är rekord för en kund jag gillar."]));yield*bye(b)}
/* --- vanligt besök: två hamburgare, äter tyst vid vagnen, tittar på. Han lägger sig inte i något --- */
function*borjeBesok(){if(!borjeKlar())return;const b=borje();put(b);yield front(b);if(b.gone)return;say(b,"Två hamburgare.");roffe(pick(["Jag vet, Börje.","Den här gången äter du dem själv.","Samma som sist. Bra."]));yield 1.6;const ok=yield*serve(b,{k:"burgare",bread:true,s:[],n:2},{t:140});if(!ok||b.gone)return;
 const i=G.queue.indexOf(b);if(i>=0)G.queue.splice(i,1);b.item=b.item2="burger";b.arm=b.arm2="hold";yield*go(b,WX+(Math.random()<.5?150:190),490,60);b.dir=-1;run((function*(){for(let j=0;j<7&&!b.gone;j++){yield rnd(1.6,3);b.arm=j%2?"hold":"phone";if(j===4){b.item2=null;b.arm2="down"}}if(b.gone)return;b.item=null;b.arm="belly";yield 1.4;b.arm="down";if(!G.ask&&!G.strid&&!G.gral)yield say(b,pick(["Mm.","Jaha.","Bra."]));if(!b.gone)yield*bye(b)})())}
/* ===== SISTA KUNDEN ===== */
/* Sista kapitlet: när allt annat är klart. Han har stått på gatan sedan kvällen började (vantare()) */
const sistaDax=()=>S.kap===SISTAKAP&&!S.epilog&&malKvar().every(m=>m[0]==="sista");
function vantare(){if(S.kap===SISTAKAP&&!S.epilog&&S.dag)act("sista",WX-352,478,{sd:70})}
function*sistaKund(){G.closing=true;G.mis="Klockan är sex. En kund är kvar.";for(const c of[...G.queue])if(!G.order||G.order.c!==c)run(bye(c));const c=G.actors.find(a=>a.id==="sista"&&!a.gone)||enter("sista");c.sd=60;yield 3;G.queue.push(c);for(const k of["korv","brod"])S.stock[k]=Math.max(1,S.stock[k]);
 const klar=()=>c.gone||G.queue[0]===c&&at(c)&&G.open&&P.in&&!G.lag;let t=0;while(!klar()){yield .5;if((t+=.5)%14===0&&at(c))toast(P.in?"En kund är kvar. Öppna luckan.":"En kund är kvar vid vagnen.")}
 if(!c.gone){yield 1;const F=[["Kan jag få en kokt med bröd nu?","Har du stått här hela tiden?","Ja."],["Ja.","Varför?","Jag är hungrig."]];for(const[q,s,sv]of F){if(q!=="Ja.")say(c,q);yield*ask("Kunden",q,[s],9);roffe(s);yield 2.4;yield say(c,sv);yield .8}
  while(!c.gone&&!(yield*serve(c,{k:"korv",bread:true,s:[],n:1,sist:1},{t:1e6})))yield .5}
 if(c.gone){/* skrämdes iväg: han kommer tillbaka i morgon */G.over=true;yield 1;return endNight("ordinarie")}
 delmal("sista");c.arm="hold";yield 1.4;yield say(c,"Tack.");c.arm="phone";yield 2.6;c.arm="hold";run(bye(c,-1));yield 1.5;G.mis="Stäng luckan. Den gröna knappen.";const t1=T;yield()=>!G.open||T-t1>45;if(G.open)hatch();G.hush=true;yield 2;G.hush=false;G.over=true;yield .6;endNight("ordinarie")}
/* ===== SLUTET ===== */
/* visas en gång, efter kvällen då sista kunden fått sin korv. Avbryts den (stängd flik) visas den nästa gång spelet öppnas */
const slutKvar=()=>!!S.epilog&&!S.flagg[SLUT_KLAR];
function spelaSlut(klar){const id=MORAL.borjaSista()||"E";save();if(id==="A"||id==="B")SLUT.foreSpara();SLUT.spela(id,()=>{S.flagg[SLUT_KLAR]=1;S.moral.flags.endingCompleted=true;BUSS.ut("ENDING_COMPLETED",{ending:id});save();klar()})}
const finalFilm=()=>{const g={bg:"gryning",torr:1},R=o=>Object.assign({w:"roffe",sitt:1,mood:"ledsen"},g,o),B=o=>Object.assign({w:"borje",arm:"offer",item:"burger"},g,o),R2=o=>Object.assign({w:"roffe",sitt:1,mood:"lugn"},o),B2=o=>Object.assign({w:"borje",x:42,ry:-1.25,dj:4,arm:"offer",item:"burger"},o);return[
 {sc:{at:[60,80,0],vh:520,el:.34},...g,d:4.4},{sc:{at:[150,58,90],vh:230,el:.26},...g,d:3.8},
 R({z:66,dy:-12,ry:-.2,arm:"belly",arm2:"belly",t:"Jag har inte ätit på hela kvällen.",d:3.4}),R({z:44,dy:-2,ry:-.2,hdx:.3,d:2.6}),
 R({z:74,dy:-10,x:-20,ry:.5,hdx:.2,d:3.6,push:0,w2:B2({x:t=>42+52*Math.pow(1-cl((t-.6)/2.4,0,1),2)})}),
 B({ry:-.55,z:38,dy:-21,cx:-21,d:2.4}),B({ry:-.55,z:44,dy:-22,d:2.2}),B({ry:-.35,z:33,dy:1,d:2.6,push:.4}),
 R({z:50,dy:-4,ry:.6,hdx:.34,mood:"lugn",d:2.4}),R({z:46,dy:-1,ry:.7,hdx:-.22,mood:"lugn",d:2.4}),
 R({z:112,dy:4,x:-20,ry:.8,mood:"lugn",d:3.6,push:0,w2:B2()}),
 B({ry:-.4,z:36,dy:0,t:"Ta det här å ät.",d:2.6}),
 R({z:112,dy:4,x:-20,ry:.8,mood:"lugn",arm:"hold",item:"burger",d:2.4,push:0,w2:B2({arm:"down",item:null})}),
 B({ry:-.4,z:40,dy:-1,arm:"down",item:null,nod:1,d:1.6}),R({z:60,dy:-8,ry:.1,arm:"phone",item:"burger",mood:"glad",d:3.4}),
 {svart:1,r:"BÖRJE WILL RETURN.",d:3.4},{svart:1,r:"HELLDOG: RETURN OF THE PINK PANTHER",r2:"VERSION 0.2",t:"Ingen kund har någonsin haft rätt.",d:6.5}]};
