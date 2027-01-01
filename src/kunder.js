/* ===== KUNDERNAS PSYKE, IRRITATION OCH KONFLIKTER ===== */
/* Varje vanlig kund (cust() i main.js) får en personlighet: c.psy. Alla värden 0–100 och dolda för spelaren.
   Irritationen (c.irr) ändras bara av reta() vid händelser, aldrig slumpvis varje bildruta. Ändra balansen här */
const PSY={
 mod:{snabb:-25,ratt:-12,ursakt:-15,proffs:-11,snall:-8,ater:-20,framat:-5,laga:-10,/* lugnar */
  vanta:4.5,ignorera:10,fel:15,dalig:12,sark:[10,25],konf:[20,40],finger:[20,40],forbi:25,neka:30,skam:20,ingenmat:8,smuts:7,harakiri:35},/* retar. [lägst, högst] efter temperament */
 tr:{otalig:30,irriterad:50,gral:70,kritisk:88,lugn:45},/* gränser för c.irr */
 vantT:8,/* sekunder mellan att väntan räknas */ matT:35,/* så länge väntar den som beställt innan det märks */
 paus:35,/* minst så många sekunder mellan två gräl */ rundor:3,
 kast:{irr:90,agg:58,fran:2,perDag:1},/* fysisk konfrontation: minsta irritation och aggressivitet, första arbetsdag, högst per dag (delas med att välta saker) */
 vikt:{gar:3,recension:1.6,fortsatter:1.4,skams:1.5,lugnar:1.3,forolampa:1.7,ater:2.5,stor:.9,kast:1.7},
 borta:[2,4],/* så många dagar håller sig den borta som lovat att aldrig komma tillbaka */
 hagkomst:3/* minst så många dagar mellan två likadana återblickar per person */};
/* --- typer: [lägst, högst] för tal(amod), tem(perament), ber(usning), sjalv(förtroende), agg(ressivitet), hum(or) --- */
const ARK={
 vanlig:{tal:[65,95],tem:[5,30],ber:[0,15],sjalv:[40,75],agg:[0,12],hum:[45,85]},
 otalig:{tal:[8,30],tem:[45,75],ber:[0,15],sjalv:[45,75],agg:[10,40],hum:[15,50]},
 full:{tal:[30,75],tem:[25,65],ber:[60,95],sjalv:[60,95],agg:[5,45],hum:[50,95]},
 gralsjuk:{tal:[35,60],tem:[55,80],ber:[0,25],sjalv:[65,95],agg:[15,50],hum:[10,40]},
 krav:{tal:[20,50],tem:[45,75],ber:[0,30],sjalv:[70,98],agg:[10,45],hum:[15,50]},
 lattroad:{tal:[50,85],tem:[5,35],ber:[5,45],sjalv:[45,80],agg:[0,15],hum:[80,100]},
 passiv:{tal:[45,75],tem:[40,65],ber:[0,15],sjalv:[8,35],agg:[0,15],hum:[15,45]},
 konfront:{tal:[15,45],tem:[70,95],ber:[10,60],sjalv:[75,100],agg:[60,95],hum:[5,40]},
 turist:{tal:[60,90],tem:[5,30],ber:[0,25],sjalv:[30,60],agg:[0,8],hum:[40,85]},
 missnojd:{tal:[20,45],tem:[55,80],ber:[0,25],sjalv:[50,80],agg:[15,55],hum:[10,35]}};
/* vem som kan vara vad. Bara de här har ett psyke: Rosa Pantern, Börje och andra med egna scener ska aldrig stå här */
const PSYK={meny:["passiv","vanlig","otalig"],simon:["krav","lattroad"],bengt:["lattroad","gralsjuk"],sture:["krav","konfront"],viktor:["otalig"],isab:["krav","passiv"],trev:["vanlig"],radd:["passiv"],goran:["konfront","gralsjuk"],jurist:["gralsjuk"],fred:["full"],turist:["turist"],krister:["krav","konfront"]};
const DRAG=["tal","tem","ber","sjalv","agg","hum"];
/* ===== MINNET: S.km[id] ===== */
const kmin=id=>S.km[id]||(S.km[id]={n:0,rel:0,nojd:0,brak:0,ater:0,neka:0,lov:0,borta:0,arg:0,sist:0,cb:{}});
const relat=(id,n)=>{const m=kmin(id);m.rel=cl(m.rel+n,-100,100)};
/* personligheten är samma från dag till dag, med dagsform. Den som har något otalt med Roffe kommer som "missnojd" */
function nyPsy(c){const r=nyPsy_(c);if(c.psy&&!c.rd)RUS.koppla(c);/* den som har hört något bra har lite mer tålamod, och tvärtom */if(c.psy&&!c.mT&&/^f\d+$/.test(c.id)){c.mT=1;c.irr=cl(c.irr-MINNS.lust(FOLK.person(+c.id.slice(1)))*36,0,35)}return r}
function nyPsy_(c){const id=c.id;if(!PSYK[id]||c.psy)return c;const B=S.psy[id]||(S.psy[id]=(()=>{const a=pick(PSYK[id]),o={a};for(const k of DRAG)o[k]=Math.round(rnd(...ARK[a][k]));return o})()),m=kmin(id),o={a:B.a};
 for(const k of DRAG)o[k]=cl(Math.round(B[k]+rnd(-9,9)),0,100);
 if(m.rel<=-30&&m.sist<S.night){o.a="missnojd";for(const k of DRAG)o[k]=Math.round((o[k]*2+rnd(...ARK.missnojd[k]))/3)}
 c.psy=o;c.irr=cl(4+o.tem*.12-m.rel*.2+rnd(-3,3),0,35);c.st="ENTERING";c.hist=[];c.vT=PSY.vantT;c.arm0=c.arm;c.serv0=G.sN;c.sago=0;return c}
/* vem som kommer härnäst. Den som gått arg ikväll eller lovat hålla sig borta kommer inte */
function valjKund(l){/* bara den vars figur är byggd, annars står en osynlig kund i luckan */if(R3){const b=l.filter(k=>R3.har(TY[k].sp));if(b.length)l=b}const f=l.filter(k=>{const m=S.km[k];return!m||m.arg!==S.night&&!(m.borta>S.night)}),L=f.length>2?f:l;const ater=L.filter(k=>S.km[k]&&S.km[k].lov&&S.km[k].lov<S.night&&S.km[k].sist<S.night);return ater.length&&Math.random()<.35?pick(ater):pick(L)}
/* ===== LÄGEN ===== */
const KST=["ENTERING","QUEUEING","ORDERING","WAITING","IMPATIENT","IRRITATED","ARGUING","DEMANDING_REFUND","ESCALATING","AGGRESSIVE","CALMING_DOWN","LEAVING","REMOVED"];
/* ingen blir aggressiv utan förvarning: AGGRESSIVE nås bara från ESCALATING, som bara nås från ett gräl */
const KFRAN={AGGRESSIVE:["ESCALATING"],ESCALATING:["ARGUING","DEMANDING_REFUND"]};
function kst(c,s){if(!c.psy||c.st===s||c.st==="REMOVED"||c.st==="LEAVING"&&s!=="REMOVED")return false;if(KFRAN[s]&&!KFRAN[s].includes(c.st)){console.warn("kst",c.st,"till",s);return false}c.st=s;c.stT=T;return true}
const vantar=c=>["QUEUEING","WAITING","IMPATIENT","IRRITATED","CALMING_DOWN"].includes(c.st);
const niva=c=>{const t=PSY.tr;return c.irr>=t.gral?3:c.irr>=t.irriterad?2:c.irr>=t.otalig?1:0};
/* ===== IRRITATIONEN ===== */
/* gillar kunden ironi just nu? Humor mot temperament och hur arg kunden redan är */
const road=c=>c.psy.hum-c.psy.tem*.45-c.irr*.35+c.psy.ber*.1>22;
/* enda vägen att ändra c.irr. Ger tillbaka ändringen */
function reta(c,sak,k=1){const p=c&&c.psy;if(!p||c.gone)return 0;const M=PSY.mod[sak],h=p.tem/100;let d=Array.isArray(M)?M[0]+(M[1]-M[0])*h:M;
 if(sak==="sark"&&road(c))d=-(4+p.hum*.09);
 else if(d>0){if(sak==="vanta")d*=1.7-p.tal/100*1.2;else if(sak==="ignorera")d*=.5+h*.7+(100-p.tal)/250;else if(sak==="skam")d*=1.3-p.sjalv/100;else if(!Array.isArray(M))d*=.65+h*.7;if(sak==="konf"||sak==="finger")d*=1.15-p.hum/330}
 else{d*=1.3-h*.6;if(sak==="ursakt"){d*=Math.pow(.5,c.forl||0);c.forl=(c.forl||0)+1;if(p.a==="krav")d*=.8}if(sak==="proffs"&&p.a==="full")d*=.6}
 if(p.ber>50&&sak!=="vanta")d+=rnd(-1,1)*p.ber*.06;
 if(d>0)d*=SAT.retlig(p);d*=k;const f=niva(c);c.irr=cl(c.irr+d,0,100);if(!["sark","vanta","framat"].includes(sak)||Math.abs(d)>6)c.hist.push([sak,Math.round(d)]);if(c.hist.length>14)c.hist.shift();
 if(vantar(c)){const n=niva(c);if(c.irr>=PSY.tr.gral)grals(c);else{kst(c,["","IMPATIENT","IRRITATED","IRRITATED"][n]||(f?"CALMING_DOWN":c.st));if(n>f)muttra(c,n)}}return d}
/* någon säger något när det går upp ett steg. Aldrig två samtidigt */
function muttra(c,n){if(G.ask||G.gral||(G.muT||0)>T||c.sayT>0||!at(c))return;G.muT=T+5;c.suck=1.3;if(n<2&&Math.random()<.45){noise(.5,700,.07);return}
 const forsta=G.queue[0]===c;say(c,nyRep("mu"+n+(forsta?"f":""),n>1?MUT.irr:forsta?MUT.vantar:MUT.ko),{lv:n>1?2:1})}
/* samma replik kommer inte igen förrän de andra har sagts */
function nyRep(k,L){const m=G.rep||(G.rep={}),u=m[k]||(m[k]=[]);let f=L.filter(s=>!u.includes(s));if(!f.length){u.length=0;f=L}const s=pick(f);u.push(s);return s}
const rep=(L,c)=>nyRep((L===SVAR.arg?"a_":L===SVAR.road?"r_":"l_")+c.psy.a,L[c.psy.a]||L.vanlig);
const MUT={
 ko:["Rör sig den här kön?","Jaha.","Jag har varit med om kortare begravningar.","Är det en kö eller ett samtal?","Klockan går. Kön gör det inte."],
 vantar:["Är den på väg?","Jag kan vänta. Lite.","Grillar du den eller uppfostrar du den?","Hallå?"],
 irr:["Alltså, hur lång tid ska det ta?","Det här är faktiskt inte okej.","Jag har stått här sedan jag var yngre.","Är det någon som jobbar här?","Vi är flera som väntar."]};
/* svar på samma replik, beroende på vem som får den */
const SVAR={
 arg:{vanlig:["Det där var onödigt.","Oj. Okej."],otalig:["Jag har inte tid med sånt där.","Kan du prata och grilla samtidigt?"],full:["Va? Vad sa du? VA?","Du är… du är en sån där."],gralsjuk:["Det där stämmer inte. Rent formellt.","Kan du upprepa det? Långsamt?"],krav:["Pratar du så till betalande kunder?","Det där kommer du att få höra av."],lattroad:["Den var lite hård.","Haha. Aj."],passiv:["Nej men det är lugnt. Verkligen.","Jag säger inget. Jag bara noterar."],konfront:["Säg det där en gång till.","Vill du komma ut och säga det?"],turist:["I do not think that was nice.","Is this the famous Swedish service?"],missnojd:["Precis som förra gången.","Du har inte lärt dig någonting."]},
 road:{vanlig:["Ha! Den tar jag med mig."],otalig:["…Okej. Den var bra."],full:["HAHAHA! Han är ju BÄST!"],gralsjuk:["Den poängen får du."],krav:["Haha. Fine."],lattroad:["Haha! En till!","Jag dör. Skriv ner den!"],passiv:["Hihi. Förlåt."],konfront:["Heh. Du har stake."],turist:["Haha! So direct!"],missnojd:["…Det där var faktiskt roligt. Tyvärr."]},
 lugn:{vanlig:["Då säger vi så. Tack."],otalig:["Bra. Då slutar jag titta på klockan."],full:["Du är en fin människa. Vi glömmer det."],gralsjuk:["Jag noterar en förlikning."],krav:["Det var väl inte så svårt."],lattroad:["Äh, det är lugnt!"],passiv:["Nej men gud, jag var inte ens arg."],konfront:["Bra. Vi förstår varandra."],turist:["Okay! Thank you. Peace."],missnojd:["Jaha. Det var bättre än sist."]}};
/* ===== GRÄLET ===== */
/* [när, kunden, Roffes ironi]. steg: Roffe går två steg åt sidan först */
const GRAL=[
 {id:"fore",nar:c=>G.sN-c.serv0>2&&!c.fick,q:"Du har ju serverat tre personer före mig.",s:"Ja, dom beställde mat."},
 {id:"forbi",nar:c=>c.forbi,q:"Den där gick före. Jag såg det. Alla såg det.",s:"Bra. Då har vi vittnen."},
 {id:"betalt",nar:c=>har_betalt(c)>0,q:"Jag har faktiskt betalat för den där korven.",s:"Ja, och jag har faktiskt betalat skatt. Vi har alla våra problem."},
 {id:"fel",nar:c=>G.order?.c===c&&G.order.wrong>0,q:"Jag beställde en sak. Du gav mig en annan sak.",s:"Då har du fått två saker. Varsågod."},
 {id:"dalig",nar:c=>c.dalig,q:"Kallar du det här mat?",s:"Nej. Jag kallar det korv."},
 {id:"vanta",nar:c=>!c.fick,q:"Hur länge ska man behöva stå här egentligen?",s:"Tills du får mat. Det är hela idén."},
 {id:"chef",nar:()=>1,q:"Jag vill prata med din chef.",s:"Hej.",steg:1},
 {id:"bemot",nar:c=>c.irr>62,q:"Vad fan är det för jävla bemötande?",s:"Det ingår i priset."},
 {id:"folk",nar:()=>1,q:"Du kan ju inte behandla folk så här.",s:"Ändå står vi här."},
 {id:"vem",nar:c=>c.psy.sjalv>60,q:"Vet du vem jag är?",s:"Du sa ditt namn för tre minuter sen. Jag har redan återhämtat mig."},
 {id:"nekad",nar:c=>c.nekad,q:"Kan du bara vägra så där?",s:"Ja. Titta. Nu gjorde jag det igen."}];
const REP={proffs:["Jag förstår. Jag löser det nu.","Det ska inte behöva ta så lång tid. Jag gör det direkt.","Tack för att du säger till. Vad behöver du?"],ursakt:["Förlåt. Det blev fel.","Jag ber om ursäkt. På riktigt.","Förlåt. Det har varit en lång kväll."],konf:["Sluta tjafsa eller gå hem.","Du är inte viktig. Du är hungrig.","Lägg ner. Du är vuxen."],ignorera:["…"],laga:["Den ligger på grillen. Titta.","Jag lagar mat nu. Prata med korven."],neka:["Du får ingen mat. Hej då.","Nästa. Inte du."],ater:["Här. Dina pengar. Alla.","Ta pengarna. Ät någon annanstans."]};
const VAL_={proffs:"Proffsigt",ursakt:"Ursäkt",sark:"Ironi",konf:"Rakt på",ater:"Ge pengarna tillbaka",laga:"Fortsätt laga",ignorera:"Ignorera",neka:"Neka servering",slag:"Slå till"};
/* vad kunden har betalat och kan få tillbaka: förskottet eller maten som redan serverats */
const har_betalt=c=>(G.order?.c===c&&G.order.bet>0?G.order.bet:0)||c.betalt||0;
function aterKund(c){if(G.order?.c===c&&G.order.bet>0)return aterbetala(G.order,"klagomål");if(!(c.betalt>0))return 0;const b=-bokfor("aterbet",-c.betalt);c.betalt=0;if(b){BUSS.ut("ORDER_REFUNDED",{id:c.id,kr:b,skal:"klagomål"});toast(`Återbetalt: −${b} kr`)}return b}
/* får ett gräl börja nu? Ett per kund och besök, och med paus emellan */
const kanGrala=c=>!c.gralat&&!c.gone&&!c.slutar&&!G.gral&&!G.ask&&!G.hold&&!G.closing&&!G.over&&!G.slutar&&!G.lag&&!G.slakt&&!G.combo&&!G.kok&&!(G.hell>0)&&!G.meter&&!G.ring&&!P.lock&&!(P.beast>0)&&P.in&&G.open&&at(c)&&T-(G.gralT??-99)>PSY.paus*(NERV.lugn()?NERK.lugn.paus:1);
function grals(c){if(!vantar(c)||!kanGrala(c))return false;run(grala(c));return true}
/* hela grälet. o.amne: första ämnet, o.sist: kunden ska gå efteråt oavsett. Ger tillbaka utfallet */
function*grala(c,o={}){if(c.gralat&&!o.om||c.gone||G.gral)return null;c.gralat=1;G.gral=c;G.hold++;G.gralT=T;konflikt(c);kst(c,"ARGUING");BUSS.ut("CONFLICT_STARTED",{id:c.id,irr:Math.round(c.irr)});
 const topp0=c.irr;let ut=null,amne=o.amne;const sagt=[];
 for(let i=0;i<PSY.rundor&&!ut;i++){if(c.gone||G.over)break;const A=amne?GRAL.find(g=>g.id===amne):pick(GRAL.filter(g=>!sagt.includes(g.id)&&g.nar(c)&&(i||g.id!=="folk")));amne=null;sagt.push(A.id);
  const ar=yield*fraga(c,A,i);if(c.gone||G.over)break;c.hist.push([ar,A.id]);
  if(ar==="ater"){ut="ater";break}if(ar==="neka"){ut="nekad";break}if(ar==="slag"){ut="slagen";break}
  if(c.irr<PSY.tr.lugn){ut="lugn";break}
  if(c.irr>=PSY.tr.kritisk&&i>0||c.irr>=99){ut=utfall(c,i);if(ut==="fortsatter")ut=null}}
 if(!c.gone&&!G.over){if(!ut)ut=c.irr<PSY.tr.gral?"lugn":utfall(c,9);yield*verkstall(c,ut,o)}
 G.hold=Math.max(0,G.hold-1);G.gral=null;G.gralT=T;BUSS.ut("CONFLICT_RESOLVED",{id:c.id,ut:c.utf||ut||"avbrutet",irr:Math.round(c.irr),topp:Math.round(topp0)});return c.utf||ut}
/* en runda: kunden klagar, Roffe svarar, kunden reagerar efter sin personlighet */
function*fraga(c,A,i){const lv=c.irr>84?4:c.irr>68?3:2;say(c,A.q,{lv});const O=G.order,min=O?.c===c&&!O.done,L=["proffs","ursakt","sark","konf"];if(har_betalt(c)>0)L.push("ater");if(min)L.push("laga");L.push("ignorera");if(!c.nekad&&!c.fick)L.push("neka");/* kunden skriker och Roffe har nästan inget kvar */if(kanSla(c,lv))L.push("slag");
 const R={};for(const k of L)R[k]=k==="sark"?A.s:k==="slag"?"":nyRep("r"+k,REP[k]);const r=yield*ask(c.sp.n,A.q,L.map(k=>k==="ignorera"||k==="slag"||k==="laga"&&!R[k]?VAL_[k]:`${VAL_[k]}: ”${R[k]}”`),13,c);if(c.gone)return null;const v=r<0?"ignorera":L[r],f=c.irr;let ton="lugn",d=0;
 if(v==="sark"){if(A.steg){const x=CK[0]>(LA.r0+LA.r1)/2-16?CK[0]-52:CK[0]+52;P.goal={x:cl(x,LA.r0+4,LA.r1-18),f(){}};yield 1.1}roffe(A.s);d=reta(c,"sark");S.xp+=6;pat(2);chat("sark",2);viral(2,"sark")}
 else if(v==="konf"){roffe(R.konf);d=reta(c,"konf");S.xp+=3;S.rep-=2;pat(5);komm(.1);viral(1,"konf")}
 else if(v==="ursakt"){roffe(R.ursakt);d=reta(c,"ursakt");pat(-6);if(c.forl<2)S.rep++}
 else if(v==="proffs"){roffe(R.proffs);d=reta(c,"proffs",i?.75:1);pat(-3);S.rep++;S.xp+=3}
 else if(v==="laga"){const ok=G.tray?.it?.k===O.k||G.slots.some(s=>s&&s.k===O.k)||G.warm.some(s=>s.k===O.k);roffe(ok?R.laga:"Jag ska precis lägga på den.");d=reta(c,ok?"laga":"ingenmat")}
 else if(v==="ater"){roffe(R.ater);yield 1;aterKund(c);reta(c,"ater");kmin(c.id).ater++;relat(c.id,12);kassa();return v}
 else if(v==="neka"){roffe(R.neka);reta(c,"neka");return v}
 else if(v==="slag"){yield*slaKund(c);return v}
 else{G.hush=true;yield 1.2;G.hush=false;d=reta(c,"ignorera")}
 if((v==="sark"||v==="konf")&&d>0&&G.queue.length>2&&!c.skam){c.skam=1;d+=reta(c,"skam");if(c.gone)return v}
 yield Math.min(2.2,.9+(v==="sark"?A.s:"").length*.025);if(c.gone)return v;
 const glad=v==="sark"&&d<0;if(glad)c.gladT=T+2.5;
 if(c.irr<PSY.tr.lugn)return v;/* lugnar sig, repliken kommer i verkstall() */
 if(glad)yield say(c,rep(SVAR.road,c))*.8;else if(d>4)yield say(c,rep(SVAR.arg,c),{lv:c.irr>84?4:3})*.8;else if(d<0)yield say(c,pick(["Hm.","Ord. Det är bara ord.","Jaså. Visa det då.","Vi får väl se."]),{lv:2})*.8;return v}
/* ===== UTFALL ===== */
/* väljs en gång, med vikter efter personlighet och läge. Fysisk konfrontation är sällsynt och går bara för den som har det i sig */
function vikter(c,rund){const p=c.psy,V=PSY.vikt,K=PSY.kast,D=S.dag,lar=c.id==="krister"&&S.kap===1&&!S.film.kast1,/* spelets första strid */allv=D&&(D.allv||0)<K.perDag&&!andrum()&&(S.night>=K.fran||lar);
 return{gar:V.gar*(1.3-p.sjalv/200),recension:V.recension*(p.a==="krav"||p.a==="passiv"?2:1),fortsatter:rund<PSY.rundor-1?V.fortsatter*p.tem/50:0,skams:V.skams*(100-p.sjalv)/45,lugnar:V.lugnar*p.hum/50*(c.irr<95?1:.4),forolampa:V.forolampa*p.tem/50*(1+p.ber/150),ater:har_betalt(c)>0?V.ater:0,
  stor:allv&&p.agg>38?V.stor*p.agg/60:0,kast:allv&&p.agg>=K.agg&&c.irr>=K.irr?V.kast*p.agg/70*(lar?4:1):0}}
/* ===== SLÅ TILL ===== går när kunden skriker (röd bubbla) och Roffes tålamod är nere. I vagnen som ett val i grälet, på gatan med E intill den som skriker. Det kostar: rykte, moral, och ibland slår någon tillbaka */
const SLAG={pat:62,tillbaka:.3,rykte:-5};
const kanSla=(c,lv)=>lv>=3&&G.pat<SLAG.pat&&!P.sp.dog&&!G.slakt&&!G.lag&&!/^polis|kent|satan/.test(c.id)&&c.id!=="berit";
function*slaKund(c){if(P.in){if(!(yield*smäll(c)))return}else{/* ute: ett steg fram och en rak höger */P.lock=true;P.goal=null;P.mov=false;const s=G.slagU={c,t:0,hit:0,x:P.x,y:P.y};c.tx=c.x;c.ty=c.y;yield()=>s.t>=1.1||G.slagU!==s||c.gone;if(G.slagU===s)G.slagU=null;P.lock=false}
 if(c.gone)return;S.rep+=SLAG.rykte;pat(26);S.xp+=10;viral(12,"small");chat("small",3);MORAL.handla("slagit",{c});ach("small");head("Korvgubbe slog kund. Kunden hade fel om senapen.");rev(1,"Fick en smäll. Ingen servett.");roffe(NYRAD("slog",["Så. Nu var det tyst.","Den ingick i priset.","Jag räknade till tre. Jag kan bara till två.","Förlåt. Nej. Inte förlåt."])||"Så.")}
const SLAGNA=new Map();/* den som har fått en smäll faller på riktigt: samma fall som alla andra */
function slagTick(dt){for(const[a,f]of SLAGNA){if(a.gone||!G.actors.includes(a)||(f.k-=dt)<=0){NEM.fallslut(a);a.ry3=null;a.arm=a.arm2="down";SLAGNA.delete(a);continue}a.tx=a.x;a.ty=a.y;a.ry3=f.F.ry;f.F.X=a.x-WX;f.F.Z=Z0(a.y);NEM.fallpos(a,f.F,f.d-f.k,f.k,a.sp)}
 const s=G.slagU;if(!s)return;const c=s.c;s.t+=dt;const X=c.x-P.x,Y=(c.y-P.y)*KZ,l=Math.hypot(X,Y)||1;s.h=cl((s.t-.34)/.1,0,1)*(1-cl((s.t-.75)/.35,0,1));s.ry=Math.atan2(X,Y);if(s.t>=.42&&!s.hit){s.hit=1;G.shake=14;noise(.09,1500,.5);tone(130,.22,"square",.22,42);tone(70,.35,"sawtooth",.18,34,.02);say(c,"AJ!",{lv:4,d:1});c.item=c.item2=null;SLAGNA.set(c,{F:NEM.fallplan(c.x-WX,Z0(c.y),s.ry+Math.PI,X/l*80,Y/l*80,c),d:2.9,k:2.9})}}
function*efterSlag(c){c.slutar=1;gaArg(c,-40);yield P.in?1.2:3.1;if(c.gone||G.over)return;const D=S.dag;if(P.in&&c.psy.agg>45&&Math.random()<SLAG.tillbaka&&D&&(D.allv||0)<1&&!andrum())return yield*hota(c);c.sd=130;return yield*gar(c,pick(["Min advokat är också min mamma! Hon kommer!","Alla såg! ALLA!","Jag ville bara ha lök!","Du kommer att höra från min tand!"]),{lv:4})}
/* på gatan: den närmaste som skriker */
function slaNara(){if(P.in||P.lock||P.sp.dog||G.ask||G.slagU||P.fall>0)return null;const c=G.actors.find(a=>a.psy&&!a.gone&&!a.slagen&&a.sayT>0&&a.lv>=3&&!flyg(a)&&Math.hypot(a.x-P.x,(a.y-P.y)*KZ)<64&&kanSla(a,a.lv));return c?{n:"Slå till",f(){c.slagen=1;run((function*(){yield*slaKund(c);if(G.gral===c){if(G.ask)G.ask.res=-1;c.utf="slagen"}if(!c.gone)yield*efterSlag(c)})())}}:null}
function utfall(c,rund){const W=vikter(c,rund);let r=Math.random()*Object.values(W).reduce((a,b)=>a+b,0);for(const k in W){r-=W[k];if(r<=0&&W[k])return k}return"gar"}
const ALDRIG=["Jag kommer aldrig tillbaka.","Det här var sista gången.","Du har sett mig för sista gången."];
/* gå därifrån. arg: minns det, kanske lovar kunden att aldrig komma tillbaka */
function gaArg(c,rel=-18){const m=kmin(c.id);m.brak++;m.arg=S.night;relat(c.id,rel);if(!m.lov&&!c.nekad&&Math.random()<c.psy.tem/130){m.lov=S.night;m.borta=S.night+(rnd(PSY.borta[0],PSY.borta[1]+1)|0);return pick(ALDRIG)}return null}
function*gar(c,rad,o={}){if(c.gone)return;if(rad)yield say(c,rad,{lv:o.lv||2})*.9;if(!c.gone)run(bye(c))}
function*verkstall(c,ut,o={}){if(c.utf)return;/* en gång per besök */c.utf=ut;c.slutar=1;const m=kmin(c.id);
 if(ut==="lugn"||ut==="lugnar"){kst(c,"CALMING_DOWN");c.irr=Math.min(c.irr,ut==="lugn"?40:46);c.utf="lugn";S.rep+=2;S.xp+=12;relat(c.id,4);if(ut==="lugnar"&&Math.random()<.5)yield say(c,"Nej. Vet du vad. Det är bara korv.")*.8;else yield say(c,rep(SVAR.lugn,c))*.8;if(o.sist)return yield*gar(c);c.slutar=0;return}
 if(ut==="ater"){if(har_betalt(c)>0){/* kräver pengarna */kst(c,"DEMANDING_REFUND");const q="Jag vill ha mina pengar tillbaka.";say(c,q,{lv:3});const r=yield*ask(c.sp.n,q,["Här. Dina pengar.","Nej. Du åt av den."].map((s,i)=>i&&!c.fick?"Nej. Kassan är stängd för känslor.":s),10,c);if(c.gone)return;
   if(r===0){roffe("Här. Dina pengar.");aterKund(c);reta(c,"ater");m.ater++;relat(c.id,8);kassa();yield 1.2}
   else{if(r>0)roffe(c.fick?"Nej. Du åt av den.":"Nej. Kassan är stängd för känslor.");if(r>0&&!c.fick)MORAL.handla("lurat",{c,kr:har_betalt(c),ctx:{utanMat:true}});yield 1.4;if(G.order?.c===c)G.order.bet=0;c.betalt=0;reta(c,"neka");S.rep-=4;komm(.35);rev(1,"Fick varken pengar eller förklaring. Senapen såg bra ut.");return yield*gar(c,gaArg(c,-28)||"Det här anmäler jag. Till någon.",{lv:4})}}
  return yield*gar(c,pick(["Tack. Det var det jag ville.","Korrekt. Inte trevligt, men korrekt.","Jaha. Tack."]))}
 if(ut==="nekad"){c.nekad=1;S.ban[c.id]=S.night;S.neka++;m.neka++;S.rep-=3;pat(5);if(S.neka>=3)ach("port");chat("neka",2);rev(1,`${c.sp.n}: ”Jag kommer aldrig tillbaka. När öppnar ni imorgon?”`);gaArg(c,-24);yield 1.2;if(c.gone)return;if(c.irr>=PSY.tr.kritisk){const u=utfall(c,9);if(u==="stor"||u==="kast"){c.utf=u;return yield*(u==="kast"?hota(c):valter(c))}}return yield*gar(c,pick(["Fint. Då äter jag ilska.","Jag ville ändå ha kebab.","Skriftligt! Jag vill ha det skriftligt!"]),{lv:3})}
 if(ut==="slagen")return yield*efterSlag(c);
 if(ut==="skams"){kst(c,"CALMING_DOWN");c.irr=30;relat(c.id,-4);return yield*gar(c,pick(["Förlåt. Alla tittar. Jag går.","Jag hörde precis mig själv. Hej då.","Glöm att jag var här."]),{lv:1})}
 if(ut==="recension"){S.rep-=2;rev(1,pick(["Personalen svarade på mina frågor. Det var problemet.","En stjärna. Den är för grillen.","Skriver detta från kön. Eller det som var kön."]));gaArg(c);chat("sark",1);return yield*gar(c,pick(["Det här blir en stjärna. En.","Jag skriver recensionen nu. Med stora bokstäver.","Vet du hur många följare min moster har?"]),{lv:3})}
 if(ut==="forolampa"){pat(-9);S.rep--;gaArg(c);chat("lose",1);yield say(c,pick(["Du är en korv med förkläde.","Din vagn luktar som du ser ut.","Inte ens måsarna äter här.","Du är anledningen till att folk lagar mat hemma."]),{lv:4});return yield*gar(c,null)}
 if(ut==="stor")return yield*valter(c);if(ut==="kast")return yield*hota(c);
 S.rep--;return yield*gar(c,gaArg(c)||pick(["Jag går till kebaben.","Nej. Det räcker. Hej då.","Jag är inte hungrig längre. Jag är bara arg."]),{lv:3})}
/* välter något på vägen därifrån */
function*valter(c){kst(c,"ESCALATING");S.dag.allv=(S.dag.allv||0)+1;yield say(c,"Vet du vad jag tycker om din vagn?",{lv:4});yield .8;if(c.gone)return;lamnaKo(c);const l=G.los.filter(l=>!l.ne).sort((a,b)=>Math.hypot(a.X-c.x+WX,a.Z-Z0(c.y))-Math.hypot(b.X-c.x+WX,b.Z-Z0(c.y)))[0];gaArg(c,-30);S.rep-=1;
 if(l){c.sd=120;const x=WX+l.X-26*Math.sign(l.X-c.x+WX||1),y=412+Math.max(24,l.Z+16)/KZ;yield*gaRunt(c,x,y,10,7);if(!c.gone){c.arm=c.arm2="offer";yield .4;NEM.valt(l);G.shake=5;chat("sab",2);roffe(pick(["Den där var från Ikea!","Plocka upp den!","Vad gjorde den dig?"]));yield .6}}yield*gar(c,pick(["Så. Nu är vi kvitt.","Det där kändes bra."]),{lv:2})}
/* går ur kön men står kvar. Uppdraget i cust() släpper kunden när c.gone sätts av bye() */
function lamnaKo(c){const i=G.queue.indexOf(c);if(i>=0)G.queue.splice(i,1);if(G.order?.c===c&&!G.order.done)G.order.done="ut";c.tx=c.x;c.ty=c.y}
/* ===== FYSISK KONFRONTATION: ANSLUTNING FÖR SESSION 3 ===== */
const MOTE={STANDARD:"STANDARD_CUSTOMER",HARDCORE:"HARDCORE_NEMESIS",BORJE:"SCRIPTED_BORJE_INTERVENTION"};
/* saker i närheten som går att ta: på disken och löst på gatan */
function kastbart(c){const X=c.x-WX,Z=Z0(c.y),L=[];for(const k of["stor","ketchup"])if(k==="stor"?!smu().stor:NEM.finns(k))L.push({sak:k,var:"disk",X:DISK[k][0],Z:DISK[k][2]});for(const b of G.cans){const d=Math.hypot(b.x-c.x,(b.y-c.y)*KZ);if(d<320)L.push({sak:"burk",var:"gata",X:b.x-WX,Z:Z0(b.y),d:Math.round(d)})}for(const l of G.los)if(!l.ne){const d=Math.hypot(l.X-X,l.Z-Z);if(d<420)L.push({sak:l.k,var:"gata",X:l.X,Z:l.Z,d:Math.round(d)})}return L}
/* skickar PROJECTILE_ENCOUNTER_REQUESTED. Lyssnaren tar över med d.ta(generator) och ansvarar då för kunden tills generatorn är klar.
   Tar ingen över körs reserven. Börjes typ går bara under händelsen borje1 i kapitel 3, och Rosa Pantern har en egen typ */
function*begarMote(typ,c,o={}){if(typ===MOTE.BORJE&&!(S.kap===3&&G.borjeEv)||typ===MOTE.STANDARD&&!c.psy||typ===MOTE.HARDCORE&&c.id!=="pant"){console.warn("möte nekat",typ,c.id);return null}
 const p=c.psy||{},d={typ,id:c.id,namn:c.sp.n,vem:c,psy:Object.assign({},p),irr:Math.round(c.irr||0),svar:o.svar||cl(Math.round(1+(p.agg||50)/30+(c.irr||50)/60+S.kap*.25-(p.ber||0)/90),1,5),foremal:kastbart(c),kap:S.kap,dag:S.night,dialog:(c.hist||[]).map(h=>h.slice()),gen:null,ta(g){if(!this.gen)this.gen=g}};
 G.mote=d;BUSS.ut("PROJECTILE_ENCOUNTER_REQUESTED",d);const r=yield*(d.gen||reserv(c,d));G.mote=null;return r||"klart"}
/* reserven när striden inte kan köras (luckan stängd, Roffe ute): kunden tar något, tittar på det och ångrar sig */
function*reserv(c,d){c.arm="hold";c.arm2="fist";yield say(c,"Du. Nu. Jag tar den här.",{lv:4});if(c.gone)return"avbrutet";c.arm="brow";c.lean=.1;chat("sark",2);yield 1.4;roffe(pick(["Den där är pantad.","Lägg ner den. Den bor här.","Tänk efter. Det är ketchup."]));yield 2;if(c.gone)return"avbrutet";c.arm="limp";yield say(c,pick(["…Vad håller jag på med.","Den var kletig.","Jag har ett möte imorgon."]),{lv:1});return"reserv"}
/* ställer sig fram, sträcker sig efter något. Sista chansen för spelaren att lugna läget */
function*hota(c){if(!kst(c,"ESCALATING"))return yield*gar(c,"Vi är inte klara, du och jag.",{lv:4});const D=S.dag;D.allv=(D.allv||0)+1;chat("kombo",3);G.shake=4;tone(80,.8,"sawtooth",.1,60);const q=pick(["Jag har händer. Du har ett ansikte.","En gång till. Säg det EN gång till.","Vet du hur långt jag kan kasta?"]);say(c,q,{lv:5});yield 1;
 const r=c.gone?-1:yield*ask(c.sp.n,q,["Backa: ”Okej. Jag gick för långt. Förlåt.”","Lugnt: ”Lägg händerna på disken så pratar vi.”","Stå kvar: ”Kom igen då.”"],8,c);if(c.gone)return;
 c.hist.push([["ursakt","proffs","konf"][r]||"ignorera","hot"]);const p=c.psy;let ok=false;
 if(r===0){roffe("Okej. Jag gick för långt. Förlåt.");pat(-10);ok=p.agg-p.hum*.3<72}else if(r===1){roffe("Lägg händerna på disken så pratar vi.");pat(-4);ok=p.agg+p.ber*.3<80}else if(r===2){roffe("Kom igen då.");pat(4);S.xp+=4}
 yield 1.6;if(c.gone)return;if(ok){kst(c,"CALMING_DOWN");c.irr=42;c.utf="avvarjt";S.rep+=2;S.xp+=20;relat(c.id,-6);kmin(c.id).arg=S.night;return yield*gar(c,pick(["…Du har rätt. Jag går en sväng.","Fan. Förlåt. Det är inte korvens fel."]),{lv:1})}
 kst(c,"AGGRESSIVE");lamnaKo(c);gaArg(c,-35);head("Hotfull stämning vid korvvagn. Senapen oskadd.");const ut=yield*begarMote(MOTE.STANDARD,c);c.utf="mote:"+ut;if(!c.gone)run(bye(c))}
/* nekad utanför grälet (portad i samtalet): går, eller står kvar och bråkar. Alltid utan mat, aldrig med Börje */
function*nekad(c){c.nekad=1;const m=kmin(c.id);m.neka++;relat(c.id,-24);m.arg=S.night;reta(c,"neka");if(c.irr>=PSY.tr.gral&&!G.gral&&!G.hold&&!c.gralat)return yield*grala(c,{amne:"nekad",sist:1});kst(c,"IRRITATED");run(bye(c))}
/* ===== ÅTERBLICKAR ===== */
/* hälsningen när någon med historia kommer tillbaka. Ger sant om en återblick sades */
function*aterblick(c){const m=kmin(c.id),N=S.night;if(m.sist>=N||!m.n)return false;const ok=k=>N-(m.cb[k]||-99)>=PSY.hagkomst;let k=null,q,o;
 if(m.lov&&m.lov<N){k="lov";q=pick(["Jag råkade gå förbi.","Det var stängt överallt annars.","Titta inte på mig så där. En korv."]);o=[["sark","Det var en kort evighet."],["proffs","Välkommen tillbaka."]]}
 else if(m.neka>0&&m.rel<-15&&ok("neka")){k="neka";q="Får jag mat idag? Eller ska vi göra om det där?";o=[["proffs","Idag får du mat."],["sark","Vi får se hur du sköter dig."]]}
 else if(m.brak>0&&m.rel<-10&&ok("brak")){k="brak";q=pick(["Jag hoppas att det går bättre idag.","Du minns mig. Jag ser det på dig."]);o=[["ursakt","Det blev fel sist. Förlåt."],["sark","Jag hoppas samma sak om dig."],["konf","Jag har försökt glömma."]]}
 else if(m.ater>0&&ok("ater")&&Math.random()<.6){k="ater";q="Sist fick jag pengarna tillbaka. Det var det bästa på menyn.";o=[["proffs","Idag får du mat i stället."],["sark","Det var slutsålt idag."]]}
 else if(m.nojd>2&&m.rel>25&&ok("nojd")&&Math.random()<.5){k="nojd";q=pick(["Hej Roffe. Jag tänkte på din korv i tisdags.","Jag är tillbaka. Ingen är mer förvånad än jag."]);o=[["snall","Kul att se dig."],["sark","Det säger mer om tisdagen."]]}
 if(!k)return false;m.cb[k]=N;if(k==="lov")m.lov=m.borta=0;say(c,q);const r=yield*ask(c.sp.n,q,o.map(e=>e[1]),10,c);if(c.gone)return true;const v=r<0?"ignorera":o[r][0];if(r>=0)roffe(o[r][1]);const d=reta(c,v);if(v==="sark"){S.xp+=8;viral(2,"sark");chat("sark",2)}if(v==="snall"||v==="proffs"){S.rep++;relat(c.id,5)}yield 1.7;if(c.gone)return true;
 yield say(c,d>4?rep(SVAR.arg,c):v==="sark"?rep(SVAR.road,c):pick(["Bra. Då börjar vi om.","Mm. Okej.","Det var ändå snällt."]),{lv:d>4?2:1})*.85;return true}
/* ===== VARJE BILDRUTA ===== */
/* uttrycken: suckar, stampar, tittar längs kön, trummar på disken, lutar sig fram. Ingen mätare, bara kroppen */
function uttryck(c,i,dt){if(c.suck>0)c.suck-=dt;c.sigh=c.suck>0?Math.sin(cl(c.suck/1.3,0,1)*3.14):0;const st=c.st,esc=st==="ESCALATING"||st==="AGGRESSIVE",n=esc?4:st==="ARGUING"||st==="DEMANDING_REFUND"?3:niva(c),p=c.psy,fri=!c.item||c.item==="phone";
 const s=((T+(c.sp.v||0)*.37)/2.9|0)%5,forst=i===0&&at(c);c.mood=c.gladT>T?"glad":n>3?"rasande":n>2?"arg":n>1?"irr":undefined;
 c.tap=n>0&&n<3&&!c.mov&&(s===1||s===3)?1:0;c.look=n>0&&n<3&&!c.sayT>0&&s===2?(i?.9:-.8):0;c.lean=n>3?.2:n>2?.12:0;c.shake=n>3?Math.sin(T*26)*.07:n>2&&s===2?Math.sin(T*9)*.16:0;c.hdx=n===1&&s===4?.2:0;
 if(!fri||c.arm2==="fuck"||esc&&st==="AGGRESSIVE")return;const fon=c.arm0==="phone",b=p.sjalv<35;let a=c.arm0,a2="down";
 if(n===1){if(s===1&&!fon)a=a2="hips"}else if(n===2){if(forst&&(s===0||s===3)&&!fon){a="trumma";if((T*3|0)!==c.tr){c.tr=T*3|0;noise(.03,1100,.05)}}else a2=a=b?"belly":"cross";if(fon)a="phone"}
 else if(n===3){a=b?"belly":["point","palm","fist","shrug","cross"][s];a2=b?"belly":a}else if(n>3){a=a2="fists";if(s===2)a="peka"}
 c.arm=a;c.arm2=a2;if(c.item==="phone"&&a!=="phone")c.item=null;else if(fon&&a==="phone")c.item="phone"}
function kundTick(dt){if(!S.km)return;const fryst=!!(G.gral||G.lag||G.slakt||G.combo||G.kok||G.smack||G.ring);
 for(const c of[...G.queue]){if(!c.psy||c.gone)continue;const i=G.queue.indexOf(c);if(i<0)continue;if(c.st==="ENTERING"&&at(c))kst(c,"QUEUEING");uttryck(c,i,dt);
  if(c.pos!==undefined&&i<c.pos&&c.st!=="ENTERING")reta(c,"framat");else if(c.pos!==undefined&&i>c.pos&&G.queue[i-1]&&!c.forbi){/* någon trängde sig före */c.forbi=1;if(i===1||c.pos===0)reta(c,"forbi",.6)}c.pos=i;
  if(fryst||!at(c)||!vantar(c)||!c.vanlig)continue;const mat=G.order?.c===c;if(mat){c.matT=(c.matT||0)+dt;if(c.matT<PSY.matT)continue}
  if((c.vT-=dt*SNART.fart())<=0){c.vT=PSY.vantT;reta(c,"vanta",(S.up.skylt?.7:1)*LA.ro*VAD.ro()*passLugn())}}
}
