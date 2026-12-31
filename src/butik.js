/* ===== GROSSEN: butiken man går in i (Benny ligger i benny.js) =====
   Måtten ligger i draw.js (GROR rummet, GROH hinder, DORRAR.gro), bilden i pubgfx.js (GROSC). Man plockar varorna själv, betalar i kassan och går ut.
   GRO.korg är det han bär. Inget är köpt förrän det är betalt */
const GRO=(()=>{
 const VARA={korv:{n:"5 korvar",p:60,k:5,b:"korv"},burgare:{n:"4 burgare",p:110,k:4,b:"burgare"},brod:{n:"8 bröd",p:30,k:8,b:"bröd"}},MAX=8;
 /* hyllorna: vara, var man står, räckvidd */
 const HYLLA=[["korv",650,-468],["burgare",742,-468],["brod",834,-468],["ketchup",640,-432],["senap",640,-374],["stark",640,-316]];
 let u=0,korg=[],var_=0,F=null,ut=0,sur=0;
 const inne=a=>!!a&&!(a===P&&P.in)&&iGro(a.x-WX,Z0(a.y)),pris=v=>VARA[v]?Math.round(VARA[v].p*SAT.ravaror()):SAS[v]?Math.round(SAS[v].p*SAT.ravaror()):NEM.SAK[v].p,namn=v=>VARA[v]?VARA[v].n:SAS[v]?`en flaska ${SAS[v].n.toLowerCase()}`:NEM.SAK[v].n,har=v=>VARA[v]?`har ${S.stock[v]}`:sasKvar(v)?`${sasKvar(v)} portioner kvar`:"slut",sum=()=>korg.reduce((s,v)=>s+pris(v),0);
 function visa(){P.item=korg.length?"lada":null}
 function ta(v){if(korg.length>=MAX)return toast("Famnen är full. Betala först.");korg.push(v);visa();noise(.12,500,.2);tone(300,.06,"triangle",.05);toast(`${korg.length} av ${MAX} i famnen. Summa ${sum()} kr.`)}
 function lagg(){korg=[];visa();noise(.2,350,.3);toast("Du ställde tillbaka allt. Nästan på rätt plats.")}
 const sag=(L,o)=>F&&F.a&&say(F.a,pick(L),o||{d:2.6});
 /* betalar allt i famnen. Finns inte pengarna händer ingenting */
 function betala_(){const s=sum();if(!korg.length)return sag(["Betala, bär, gå. I den ordningen.","Titta får du göra gratis. En stund.","Korven är färsk. Fråga inte hur färsk.","Sista kunden i går var också du."]);if(S.cash<s){sag(["Det där räcker inte. Ställ tillbaka något."]);return toast(`Det kostar ${s} kr. Du har ${S.cash} kr.`)}
  for(const v of korg){const p=pris(v);if(VARA[v]){bokfor("ravaror",-p);S.dag.kopt+=p;S.stock[v]+=VARA[v].k}else if(SAS[v]){bokfor("ravaror",-p);S.sas[v][1]++;if(S.sas[v][0]<1&&NEM.finns(v))sasByt(v)}else if(NEM.kop().some(e=>e.k===v)){bokfor("utrustning",-p);NEM.ersatt(v);BUSS.ut("EQUIPMENT_PURCHASED",{id:v,kr:p});if(S.sas[v])S.sas[v][0]=sasMax(v)}}
  const n=korg.length;korg=[];visa();ut=1;kassa();tone(1250,.07,"square",.04);tone(1680,.18,"square",.04,undefined,.08);toast(`Betalt: ${s} kr. Varorna står i vagnen.`);sag(n>4?["Där rök veckans lager. Tack."]:["Tack. Bär. Gå.","Kvitto? Du får minnas det."]);BUSS.ut("GROSSEN_KOP",{kr:s,n})}
 function gaUt(){if(korg.length){sur++;sag(["Hallå! Betala, bär, gå.","Den vägen går man när man har betalat.","Jag ser dig. Jag ser alltid dig."],{lv:2});return toast("Betala i kassan eller ställ tillbaka varorna.")}PUB.gaIn("gro",1)}
 function nara(){if(iSkog())return;const X=P.x-WX-GDX,Z=Z0(P.y);if(P.dorr)return null;if(!inne(P)){if(Math.hypot(X-723,Z+200)<52)return{n:"Gå in till Grossen",f(){const h=G.kok||P.beast>0||G.lag||P.boja?"Grossen: Inte i det där skicket.":P.bar.length?"Grossen: Det där är inte min pall.":FYL.f()>.75?"Grossen: Kom tillbaka när du står rakt.":null;h?toast(h):PUB.gaIn("gro")}};return}
  const L=[],lg=(n,f,x,z,r,v=0)=>{const d=Math.hypot(X-x,Z-z);if(d<r)L.push([d-v,{n,f}])};
  lg("Gå ut",gaUt,723,-272,34,6);lg(korg.length?`Betala ${sum()} kr`:"Prata med Grossen",betala_,776,-325,40,6);if(korg.length)lg("Ställ tillbaka allt",lagg,650,-275,38);
  for(const[v,x,z]of HYLLA)lg(`Ta ${namn(v)}, ${pris(v)} kr (${har(v)})`,()=>ta(v),x,z,44);const e=NEM.kop().find(e=>!korg.includes(e.k));lg(e?`Ta ny ${e.n}, ${e.p} kr (den gamla är stulen)`:"Titta på pallen",()=>e?ta(e.k):toast("Reservdelar. Du behöver inget. Än."),722,-372,30,-6);
  if(!INGEN.jacka()&&!korg.length)lg(`Köp en arbetsjacka, ${INGK.jacka} kr`,()=>{if(!betala(INGK.jacka))return;INGEN.nyJacka();toast("Du har en jacka igen.");sag(["Den är varm. Den är ful. Tack.","Samma som förra. Tappa inte bort den."]);save()},776,-325,40,12);L.sort((a,b)=>a[0]-b[0]);return L.length?L[0][1]:null}
 function reset(){u=0;korg=[];F=null;ut=0;var_=0;if(P.item==="lada")P.item=null}
 function tick(dt){if(iSkog())return;const i=inne(P);if(!F){const a=act("grossen",WX+846+GDX,412-325/KZ,{amb:true,pub:1,sd:50});a.pos3=[846+GDX,0,-325];a.ry3=-Math.PI/2;F={a,t:4}}
  u=cl(u+cl((i?1:0)-u,-dt*3,dt*3),0,1);if(i!==!!var_){var_=i;if(i){tone(1900,.3,"sine",.05);tone(1500,.5,"sine",.05,undefined,.16);ut=0;S.gro=S.gro||0;sag(S.gro++?["Du igen. Vad är slut?","Välkommen. Rör inget du inte ska köpa.","Snabbt nu. Jag har stängt sedan sex."]:["Betala, bär, gå. Svårare är det inte."])}else if(korg.length){korg=[];visa()}}
  if((P.in||G.slakt||P.beast>0)&&korg.length){korg=[];visa()}
  if(F.a&&!F.a.gone){const a=F.a;a.arm=a.arm2=korg.length?"hips":"cross";a.look3=i?cl(Math.atan2(P.y*KZ-a.y*KZ,P.x-a.x)*-.2,-.5,.5):0}}
 return{nara,naraB:()=>BENNY.nara(),tick,reset,inne,inU:()=>u,slutLage(dt,op){u=cl(u+cl((op&&inne(P)?1:0)-u,-dt*2.6,dt*3),0,1)},drag:()=>BENNY.drag(),ta,betala:betala_,lagg,gaUt,get korg(){return korg},get F(){return F},get B(){return BENNY.B},benny:()=>BENNY.benny(),sum,MAX,HYLLA}})();
