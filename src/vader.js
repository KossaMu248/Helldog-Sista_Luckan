/* ===== VÄDRET OCH DAGSLJUSET =====
   Varje arbetsdag får en plan (VAD.plan) av några lägen efter varandra, samma varje gång man laddar om dagen. VAD.nu är de mjuka värdena just nu, 0 till 1.
   S.pass är "natt" (21 till 02) eller "dag" (11 till 16). Spelets klocka räknar alltid 21 till 02: dagpasset är samma timmar, men visas tio timmar tidigare (visTid()) och har ljus.
   Vädret och dagspasset låses upp första gången man kommer till gården (S.vad). Innan dess är det natt och regn, som från början.
   sol() ger dagsljuset. Allt som ritas läser VAD.nu och sol(): marken, snön, dimman, regnet, lamporna. */
const iDag=()=>typeof S!=="undefined"&&!!S&&S.pass==="dag"&&mode!=="meny",FORSK=600,visTid=(m,dag=iDag())=>dag?m-FORSK:m;
const PASS={natt:{n:"Nattpass",t:"21–06. Törstiga, trötta och talföra. Puben är öppen."},dag:{n:"Dagpass",t:"11–20. Fler och lugnare kunder, men lunchpris: 10 % lägre. Puben är stängd."}};
/* 1 när vagnen har varit på gården. lasUpp() körs i start() */const vadUpp=()=>!!S.vad,lasUpp=()=>{if(S.vad||!skogS())return false;S.vad=1;return true};
const passTakt=()=>iDag()?.85:1,passPris=()=>iDag()?.9:1,passLugn=()=>iDag()?.8:1;
/* n namnet, s symbolen, kunder hur många som kommer, ro hur fort kön tröttnar, tip extra dricks, resten är värdena i VAD.nu */
const VADER={klart:{n:"Klart",kunder:1.12,ro:.9,moln:0},mulet:{n:"Mulet",kunder:1,ro:1,moln:.75},
 dugg:{n:"Duggregn",kunder:.95,ro:1.05,moln:.8,regn:.3,vind:.1},regn:{n:"Regn",kunder:.88,ro:1.15,moln:.9,regn:.75,vind:.25,tip:1},
 aska:{n:"Åska",kunder:.7,ro:1.35,moln:1,regn:1,vind:.6,aska:1,tip:3},dimma:{n:"Dimma",kunder:.92,ro:.95,moln:.7,dimma:1},
 sno:{n:"Snöfall",kunder:.98,ro:1.1,moln:.8,sno:.6,vind:.1,tip:2},storm:{n:"Snöstorm",kunder:.68,ro:1.4,moln:1,sno:1,vind:1,dimma:.35,tip:5}};
const VAD=(()=>{const K_=["regn","sno","moln","dimma","vind","aska"],nu={regn:.75,sno:0,moln:.9,dimma:0,vind:.25,aska:0,vat:1,tacke:0,blixt:0};let P_=[],i=-1,bT=9,halk=0,mork=0,muT=0;
 const dov=()=>PUB.dov(),drag=(q,L)=>{let s=L.reduce((a,b)=>a+b[1],0)*q();for(const[k,v]of L)if((s-=v)<=0)return k;return L[0][0]};
 /* n är arbetsdagens nummer. Kalla dagar har snö, milda har regn. Första dagen regnar det, som alltid */
 function plan(n){if(window.TEST&&!window.VADERTEST)return[[0,"regn"]];const q=sr(n*7349+1777);q();q();if(!vadUpp())return[[0,"regn"]];if(n===1)return[[0,"regn"],[95,"dugg"],[190,"mulet"]];const kall=q()<.42,L=kall?[["klart",2],["mulet",2],["sno",3.2],["storm",1.1],["dimma",.8]]:[["klart",2],["mulet",2],["dugg",2],["regn",2],["aska",1.1],["dimma",1.3]],ut=[];let t=0,f="";while(t<EKO.stanger-EKO.oppnar-15){let k=drag(q,L);if(k===f)k=drag(q,L.filter(x=>x[0]!==f));/* storm och åska smyger sig på */if((k==="storm"||k==="aska")&&!ut.length)k=kall?"sno":"regn";ut.push([t|0,k]);f=k;t+=62+q()*74}ut.kall=kall;return ut}
 const lage=(m,L=P_)=>{let j=0;while(j+1<L.length&&m-EKO.oppnar>=L[j+1][0])j++;return j};
 /* snötäcket och vätan byggs upp och försvinner långsamt. min är spelminuter */
 function mark(min,v){nu.tacke=cl(nu.tacke+min*((v.sno||0)*.011-(v.regn||0)*.03-(P_.kall?0:.004)),0,1);nu.vat=cl(nu.vat+min*((v.regn||0)*.03-.0035),.12,1)}
 function reset(){P_=plan(S.night);nu.tacke=P_.kall?.3:0;nu.vat=P_.kall?.25:.7;if(window.TEST&&!window.VADERTEST)nu.vat=1;for(let m=EKO.oppnar;m<G.time;m+=2)mark(2,VADER[P_[lage(m)][1]]);i=lage(G.time);satt(P_[i][1]);bT=9;nu.blixt=0}
 function satt(k){for(const x of K_)nu[x]=VADER[k][x]||0}
 const ORD={klart:["Stjärnor. Ingen bad om dem.","Uppehåll. Misstänkt."],klartD:["Sol. I december. Någon får betala för det.","Solen. Nu ser alla hur vagnen ser ut."],mulet:["Grått. Som det ska vara."],dugg:["Duggregn. Vädret kan inte ens bestämma sig."],regn:["Regn. Gratis disk.","Nu regnar det. Då tunnas de ut."],aska:["Åska. Äntligen någon som låter värre än jag."],dimma:["Dimma. Jag ser inte kunderna. Underbart."],sno:["Snö. Den lägger sig på allt. Som frågor.","Snön faller. Priserna gör det inte."],storm:["Snöstorm. Den som köar nu menar allvar."]};
 function byte(){const k=P_[i][1];muT=foV=T;BUSS.ut("WEATHER_CHANGED",{v:k});if(mode==="spel"&&!G.ask&&!G.lag&&!G.slakt&&!dov()&&!(P.sayT>0))roffe(pick(ORD[k+(iDag()?"D":"")]||ORD[k]))}
 function tick(dt){if(!P_.length)reset();const j=lage(G.time);if(j!==i){i=j;byte()}const v=VADER[P_[i][1]],h=Math.min(1,dt*.16);for(const x of K_)nu[x]+=((v[x]||0)-nu[x])*h;mark(dt*.4,nu);
  nu.blixt=Math.max(0,nu.blixt-dt*2.4);if(nu.aska>.6&&mode==="spel"){bT-=dt;if(bT<0){bT=rnd(11,26);const d=rnd(.25,2.4);if(!RM)nu.blixt=1;const g=dov()?.3:1;noise(1.9,120,.75*g*(1.25-d*.35),d);noise(2.8,62,.7*g,d+.12);if(d<.6)noise(.18,2400,.35*g,d);run((function*(){yield d;G.shake=Math.max(G.shake||0,d<.8?9:4);if(d<.8)for(const a of G.queue)a.jump=.5;if(iSkog())bra(.28)})()).amb=1}}
  /* halt när snön ligger */if(nu.tacke>.38&&P.mov&&!P.in&&P.vf>170&&!(P.fall>0)&&!dov()&&!G.kl){/* hur ofta, och skorna som hjälper: klader.js */if(KLAD.halka(dt)){NEM.ramla(P,1.5);KLAD.efterHalk();roffe(pick(["Halt.","Någon borde salta. Inte korven. Marken.","Jag tänkte ändå ligga ner en stund."]))}}}
 const v_=()=>VADER[(P_[i]||[0,"regn"])[1]],neutral=()=>window.TEST&&!window.VADERTEST;
 /* så här kommer det att bli: [klockslag, namn] för dag n */
 const prognos=(n,dag)=>plan(n).map(([t,k])=>[kl(visTid(EKO.oppnar+t,dag),":"),VADER[k].n,k]);
 return{nu,plan,prognos,reset,tick,satt,kunder:()=>neutral()?1:v_().kunder,ro:()=>neutral()?1:v_().ro,tip:()=>neutral()?0:v_().tip||0,get nam(){return v_().n},get k(){return(P_[i]||[0,"regn"])[1]},get kall(){return!!P_.kall},
  /* testmenyn: ett läge resten av dagen */tvinga(k){P_=[[0,k]];P_.kall=k==="sno"||k==="storm";i=0;satt(k);nu.tacke=P_.kall?Math.max(nu.tacke,.7):0;if(k==="regn"||k==="aska")nu.vat=1;if(k==="klart")nu.vat=.2;bT=2}}})();
/* dagsljuset 0 till 1 och hur varmt det är. Dagpasset: högt ljus mitt på dagen, solnedgång mot slutet. Nattpasset: en strimma skymning i början */
function sol(){const m=G.time-EKO.oppnar,mj=u=>{u=cl(u,0,1);return u*u*(3-2*u)},N=VAD.nu;if(!iDag())return{d:.1*(1-mj(m/50)),v:0};const ned=mj((m-(EKO.stanger-EKO.oppnar-95))/85),d=(.86+.14*mj(m/60))*(1-.6*ned);return{d:d*(1-.2*N.moln-.12*N.regn-.15*N.aska),v:ned*(1-.75*N.moln)}}
/* telefonen och dagsavslutet */
const vadSym=k=>`<svg class="vs" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${{klart:'<circle cx="12" cy="12" r="4.5"/><path d="M12 2.500v2.500M12 19v2.500M2.500 12H5M19 12h2.500M5.300 5.300l1.700 1.700M17 17l1.700 1.700M18.700 5.300 17 7M7 17l-1.700 1.700"/>',dimma:'<path d="M3 8h13M6 12h15M3 16h12M9 20h9"/>'}[k]||'<path d="M7 15a4 4 0 0 1 .3-8 5 5 0 0 1 9.400 1.200A3.500 3.500 0 0 1 17 15z"/>'+({dugg:'<path d="M9 18v1.500M14 18v1.500"/>',regn:'<path d="M8 18l-1 3M12.500 18l-1 3M17 18l-1 3"/>',aska:'<path d="M13 13l-3 4.500h3.500L11 22"/>',sno:'<path d="M8 19h.01M12 21h.01M16 19h.01"/>',storm:'<path d="M5 19h7M9 22h9M15 18.500h.01"/>'}[k]||"")}</svg>`;
const progHtml=(n,dag)=>`<ul class="prog">${VAD.prognos(n,dag).map(([t,n_,k])=>`<li>${vadSym(k)}<b>${t}</b> ${n_}</li>`).join("")}</ul>`;
const passHtml=()=>{if(!vadUpp())return"";const p=S.pass==="dag"?"dag":"natt";return`<h3>När jobbar du i morgon?</h3><div class="omr">${Object.keys(PASS).map(k=>`<button data-pass="${k}" class="${k===p?"vald":""}"><b>${PASS[k].n}</b><span>${PASS[k].t}</span></button>`).join("")}</div><h3>Prognosen</h3><div id="prog">${progHtml(S.night,p==="dag")}</div>`};
