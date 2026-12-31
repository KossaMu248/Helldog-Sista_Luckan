/* ===== GUBBEN: den äldre mannen med tidningen (session 14A) =====
   En vanlig gammal man som bor ute. Han dyker upp sällan, gör sitt och går igen. Ingenting i spelet säger att han är något annat.
   GUBK inställningar, GREP replikerna, GUBBE allt annat: minnet (S.gubben), kvällens plan, var han håller till, samtalen, det som är lite konstigt (anomalier),
   hunden, Satans obehag och Runes historia. Han är en person i FOLK.L med typ "gubbe" och i:-9: aldrig kund, aldrig byte, aldrig i kön.
   Han ger aldrig moral, pengar, tålamod eller mål. GUBBG() sist i filen ritar hans saker på marken. Beskrivs i GUBBEN_SYSTEM.md */
const GUBK={
 chans:[0,0,.3,.55,.8],/* kvällar sedan sist: 0, 1, 2, 3, 4 eller fler */forsta:[.45,.7,1],/* chansen att han syns första gången, per kväll */
 efter:.25,/* extra när kapitlet inte har haft sitt möte */mal:[0,1,2,3,3,4],/* så många gånger ska han ha synts per kapitel */tak:6,/* så många riktiga möten, sedan är han nästan bara i bakgrunden */over:.35,
 bak:.12,/* chansen att han bara går förbi en annan kväll */tid:[21.5,24.2],stanna:[130,200],/* sekunder han är kvar */varning:250,
 satan:950,/* så nära får Satan inte vara samtidigt */av:.4,/* chansen att något är lite konstigt */reak:[22,45]};
const GREP={
 forsta:[["r","Tjena."],["g","God kväll."],1.6,["r","Du letar efter nåt?"],["g","Det gör väl alla."],.8],
 vader:[["r","Jävla väder."],["g","Jo."],3,["r","Det regnar ju för fan jämt."],["g","Det går över."],["r","Regnet?"],"blick",.9,["g","Det också."],"drick",2.4],
 faglar:[["r","Du vet att de där skiter överallt va?"],["g","Jo."],["r","Varför matar du dem då?"],"duva",1.4,["g","De måste väl äta ändå."],1.8,["r","Det finns andra ställen."],["g","Det säger alla."],.8],
 stangning:[["g","Har det varit mycket folk ikväll?"],["r","För mycket."],["g","Det låter väl bra?"],["r","Du har inte träffat dem."],"le",1.2,["g","Jo."],1],
 namn:[["g","Ta hand om dig, Roffe."],"ga",1.5,["r","Du."],"stanna",.9,["r","Hur fan vet du vad jag heter?"],"vagnen",1.2,["g","Folk pratar."],["r","Jaha."],"ga"],
 namnK:[["g","Ta hand om dig, Roffe."],"ga",1.5,["r","Du."],"stanna",.9,["r","Har du också sett de där jävla filmerna?"],["g","Nej."],["r","Hur vet du då vem jag är?"],"vik",1.6,["g","Jag har sett dig."],1,"ga"],
 mat:[["r","Vill du ha en korv?"],["g","Nej tack."],["r","Gratis."],["g","Jag hörde det."],1.6,["g","Jag gillar inte kokt."],1.2,["r","Du kan väl åtminstone vara lite hungrig?"],"le",2],
 tidning:[["r","Är det nåt intressant?"],["g","Det händer en del."],["r","I tidningen?"],"blick",1,["g","Ja."],.8],
 bank:[["g","Du ser trött ut."],["r","Jag jobbar med människor."],["g","Det gör jag också."],2,["r","Jaså?"],"drick",2.2,["g","På sätt och vis."],.6],
 stuga:["blick",["g","Sov du gott?"],["r","Va?"],["g","Du såg trött ut sist."],1.8,["r","När då?"],"las",1.2,["g","Det var ett tag sen."],.8],
 stuga2:[["r","Du har väl aldrig varit uppe i skogen?"],"blick",1.4,["g","Jo."],["r","Vid stugan?"],"las",1.8,["g","Det finns mycket skog."],1],
 gava:[["r","Hittat nåt?"],["g","En tia."],["r","Jaha."],1.2,["g","Det är fint när folk lämnar något efter sig."],.6,"fickan",1.6,"las",1],
 gava20:[["r","Hittat nåt?"],["g","En tia."],["r","Jaha."],1.2,["g","Det behövs inte alltid så mycket."],["r","För vadå?"],1,["g","För att någon ska märka det."],.6,"fickan",1.6,"las",1],
 varning:[["r","Vad är det?"],["g","Du börjar få bråttom, Roffe."],["r","Till vadå?"],"blick",1.2,["g","Att bestämma dig."],4.5,"vik",1.8,"ga"],
 hjalpt:[["g","Tack för sist."],["r","Vadå för sist?"],["g","Du vet."],.8],
 ignorerad:[["r","Du igen?"],["g","Ja. Vi verkar ha ungefär samma arbetstider."],.8],
 illa:[["r","Du är inte förbannad?"],["g","Det är du tillräckligt bra på själv."],1],
 snall:[["g","Det var fint gjort."],["r","Vadå?"],1.2,["g","Det där du gjorde när ingen såg."],.8]};
/* sparas i S.gubben. tidn: vilka händelser ur S.moral.history han har antecknat (bara id, texten finns där) */
function gubbNy_(){return{v:1,sedd:0,talat:0,nS:0,nT:0,nM:0,plats:null,sistDag:0,sagt:[],hist:[],fick:{mat:0,pengar:0,jacka:0},ign:0,hj:0,illa:0,vittne:{hund:0,god:0,ond:0},kyrka:0,varnat:0,stuga:0,sov:0,kaffe:0,tidn:[],av:[],satan:[],rune:0,svar:{},hund:0,sand:0,bok:{},plan:null}}
/* äldre sparfiler: inget hittas på. Har han vaknat hos Styggen vet vi det bara om det syns i dagens läge */
function gubbFlytta(g,s){const N=gubbNy_();if(!g||typeof g!=="object"){if(s&&s.dag&&s.dag.ljusUt&&s.saga)N.sov=s.night;const k=s&&s.bio&&s.bio.sedda&&s.bio.sedda.SATAN_CHURCH_ENCOUNTER;if(k)N.kyrka=k.dag||1;return N}
 for(const k in N){const a=N[k],b=g[k];if(b==null)continue;if(Array.isArray(a)?Array.isArray(b):typeof a==="number"?Number.isFinite(b):typeof b===(a===null?typeof b:typeof a))N[k]=a&&typeof a==="object"&&!Array.isArray(a)?Object.assign(a,b):b}
 N.hist=N.hist.filter(Array.isArray).slice(-60);N.sagt=N.sagt.filter(x=>typeof x==="string");N.tidn=N.tidn.filter(x=>typeof x==="string").slice(-90);if(N.plan&&(typeof N.plan!=="object"||typeof N.plan.id!=="string"))N.plan=null;return N}
/* namnet: innan de har pratat är han bara en äldre man */
Object.defineProperty(SP.gubben,"n",{enumerable:true,configurable:true,get(){try{return S&&S.gubben&&S.gubben.talat?"Gubben":"Äldre man"}catch(e){return"Äldre man"}}});
const GUBBE=(()=>{
 const g_=()=>S.gubben,PI_=Math.PI,px=()=>P.in?0:P.x-WX,pz=()=>P.in?-60:Z0(P.y),av=p=>Math.hypot(p.X-px(),p.Z-pz()),tim=()=>G.time/60,W=()=>VAD.nu.regn,V2=(X,Z,x,z)=>Math.hypot(X-x,Z-z);
 const PERS=()=>({i:-9,id:"gubben",namn:"Gubben",sp:INGEN.gubSp(),sd:36,bsd:36,gang:"forsiktig",nyf:0,mod:0,pris:1,paraply:false,ficka:0,sak0:"gpase"});
 let D=null,prov=null,cd=0,spar=null,tomT=0,lampa=null,H=null,sT=0;
 const pa=()=>!!prov||!window.TEST||!!window.GUBBTEST,last_=()=>MORAL.last(),fanns=id=>g_().sagt.includes(id);
 /* ===== KVÄLLENS PLAN: om han kommer, vad som händer och när. Sparas, så att en omladdning ger samma kväll ===== */
 const nr=()=>S.night,sen=()=>nr()-(g_().sistDag||nr());
 /* m:1 är ett riktigt möte, annars en stund som går förbi. pl: var */
 const ENC={
  forsta:{pl:["bank","golv"],vikt:()=>0},
  vader:{m:1,pl:["dorr"],vikt:()=>W()>.35?6:0},
  faglar:{pl:["bank"],vikt:()=>W()<.3?3:0},
  tidning:{pl:["bank","golv"],vikt:()=>2},
  mat:{pl:["golv","bank"],vikt:()=>g_().talat?2.4:0},
  planbok:{pl:["golv","bank"],vikt:()=>1.6},
  stangning:{m:1,pl:["vagn"],tid:()=>EKO.stanger/60-rnd(.9,1.3),vikt:()=>g_().talat?2.4:0},
  namn:{m:1,pl:["golv","bank"],kap:2,vikt:()=>g_().talat?4:0},
  kaffe:{m:1,pl:["bank","golv"],kap:2,tid:()=>rnd(22.8,24.6),vikt:()=>g_().talat&&W()<.5?3.4:0},
  bank:{m:1,pl:["bank"],kap:2,vikt:()=>g_().talat&&W()<.5?3.4:0},
  hund:{m:1,pl:["bank","golv"],kap:2,vikt:()=>W()<.6?2:0},
  minne:{m:1,pl:["bank","golv"],kap:2,vikt:()=>minnen().length?10:0},
  stuga:{m:1,pl:["bank","golv"],vikt:()=>g_().sov&&nr()>g_().sov&&g_().talat&&HOS.luft()?60:0},
  /* det som rör stugan i skogen: högst två av de här tre i ett spel, aldrig tätt (stugminne.js) */
  stuga2:{m:1,pl:["bank","golv"],vikt:()=>g_().talat&&HOS.gub.stuga2()?8:0},filt:{m:1,pl:["bank","golv"],vikt:()=>g_().talat&&HOS.gub.filt()?8:0},gava:{m:1,pl:["bank"],vikt:()=>g_().talat&&HOS.gub.gava()?10:0},rad:{m:1,pl:["bank","golv"],kap:2,vikt:()=>g_().talat&&HOS.gub.rad()?8:0},
  varning:{m:1,pl:["vagn"],tid:()=>rnd(23.4,24.8),vikt:()=>0},
  forbi:{bak:1,pl:["ga"],vikt:()=>0},burkar:{bak:1,pl:["ga"],vikt:()=>0},sitter:{bak:1,pl:["golv","bank"],vikt:()=>0}};
 /* det han kan minnas: bara sådant som verkligen har hänt */
 const goda=()=>MORAL.lista(e=>e.compassionChange>0&&e.category!=="kontrakt");
 const minnen=()=>{const s=g_(),L=[];if(s.hj&&!fanns("hjalpt"))L.push("hjalpt");if(s.illa&&!fanns("illa"))L.push("illa");if(s.ign&&!s.hj&&!fanns("ignorerad"))L.push("ignorerad");if(s.talat&&S.kap>=3&&goda().length>=4&&S.moral.compassion>S.moral.corruption&&!fanns("snall"))L.push("snall");return L};
 const varnaNu=()=>!last_()&&!g_().varnat&&S.moral.corruption>=GUBK.varning&&S.moral.corruption<300;
 const kan=id=>{const e=ENC[id];return!!e&&(!fanns(id)||id==="minne")&&S.kap>=(e.kap||1)&&e.vikt()>0};
 function valj(slump=Math.random){const L=Object.keys(ENC).filter(kan),v=id=>ENC[id].vikt()*(ENC[id].m&&g_().nS<GUBK.mal[S.kap]?3:1);let r=slump()*L.reduce((a,k)=>a+v(k),0);for(const k of L)if((r-=v(k))<=0)return k;return null}
 function planera(slump=Math.random){const s=g_(),p={dag:nr(),id:"",t:0,st:"ingen",n:0};s.plan=p;if(last_())return p;let id=null;
  if(varnaNu())id="varning";
  else if(!s.sedd){const n=nr()-(S.moral.from&&S.moral.from.migrated?S.moral.from.day:1);if(slump()<GUBK.forsta[cl(n,0,GUBK.forsta.length-1)])id="forsta"}
  else{const d=sen(),mer=s.nS<GUBK.mal[S.kap]?GUBK.efter:0;let c=GUBK.chans[Math.min(d,GUBK.chans.length-1)];if(d>1)c+=mer;if(s.nM>=GUBK.tak)c*=GUBK.over;if(slump()<c)id=valj(slump);if(!id&&d>0&&slump()<GUBK.bak)id=pick(["forbi","burkar","sitter","sover","automat"])}
  if(!id)return p;const e=ENC[id];p.id=id;p.st="vantar";p.t=60*(e.tid?e.tid():GUBK.tid[0]+slump()*(GUBK.tid[1]-GUBK.tid[0]));if(id==="forsta"&&nr()>2)p.t=60*rnd(21.5,22.6);return p}
 const plan=()=>{const s=g_();return s.plan&&s.plan.dag===nr()?s.plan:planera()};
 /* ===== VAR HAN HÅLLER TILL ===== */
 const nyckel=q=>q.k+":"+(q.X/90|0),upptagen=(X,Z,r)=>G.actors.some(a=>!a.gone&&a!==(D&&D.p.a)&&V2(X,Z,a.x-WX,Z0(a.y))<r)||!P.in&&V2(X,Z,px(),pz())<150;
 function platser(k){const L=[],a=P.in?230:210,b=P.in?820:900,ok=(X,Z)=>{const d=V2(X,Z,px(),pz());return d>a&&d<b};
  if(k==="bank"){for(const q of FOLK.PLA)if(q.k==="bank"&&!q.av&&ok(q.X,q.Zf)&&NEM.fri(q.X,q.Zf,10)&&FOLK.PLA.filter(e=>e.k==="bank"&&e.Z===q.Z&&Math.abs(e.X-q.X)===44).every(e=>!e.av))L.push({k,X:q.X,Z:q.Zf,ry:q.ry,q})}
  else if(k==="dorr"){for(const d of FOLK.portar())if(!d.butik&&ok(d.X,-203)&&!LAMPS.some(l=>Math.abs(l-WX-d.X)<48))L.push({k,X:d.X+6,Z:-203,ry:0})}
  else if(k==="golv"){/* hörnet vid gränden: syns från luckan */if(P.in&&LA.x1<140&&NEM.fri(100,-198,14)&&NEM.fri(100,-172,8))L.push({k,X:100,Z:-203,ry:0,syns:1});/* de stora vagnarna skymmer hörnet: mot containern i stället */if(P.in&&LA.x1>=140&&NEM.fri(-352,-62,12))L.push({k,X:-352,Z:-68,ry:0,syns:1});for(let X=Math.round((px()-b)/15)*15;X<px()+b;X+=15)if(X>-1290&&X<3200&&Math.abs(X-440)>95&&ok(X,-201)&&NEM.fri(X,-198,16)&&NEM.fri(X-26,-196,12)&&NEM.fri(X+26,-196,12)&&!NEM.fri(X,-240,4)&&(X>1500?[-150,-105,-60]:[-150,-105]).every(z=>NEM.fri(X,z,18)&&NEM.fri(X+34,z+20,8))&&!PORTAR.some(d=>Math.abs(d.X-X)<40)&&!LAMPS.some(l=>Math.abs(l-WX-X)<34)&&!FOLK.PLA.some(e=>e.k==="vagg"&&Math.abs(e.X-X)<26)&&!(Math.abs(X-700)<70))L.push({k,X,Z:-203,ry:0})}
  else if(k==="vagn"){for(const[X,Z]of[[-262,66],[272,96],[-300,104]])if(NEM.fri(X,Z,16))L.push({k,X,Z,ry:Math.atan2(-X,-60-Z)})}
  else if(k==="ga"){const s=Math.random()<.5?1:-1;for(const X of P.in?[s*rnd(190,265),-s*rnd(190,265)]:[px()+s*rnd(120,300),px()-s*rnd(120,300)])for(const Z of P.in?[rnd(40,100)]:[-188,rnd(190,280)])if(NEM.fri(X,Z,16)&&Math.abs(X)>170)L.push({k,X,Z,ry:s*PI_/2})}
  return L.filter(q=>!upptagen(q.X,q.Z,q.k==="golv"?95:60))}
 function platsFor(id){const pl=ENC[id].pl;for(const k of P.in&&pl.includes("golv")?["golv",...pl]:pl){const L=platser(k),V=L.find(q=>q.syns);if(V&&Math.random()<.85)return V;const N=L.filter(q=>nyckel(q)!==g_().plats);if(L.length)return pick(N.length?N:L)}return null}
 /* är han verkligen i bild? */const iBild=p=>{if(PUB.inne(P)||GRO.inne(P))return false;if(!R3)return av(p)<430;const v=R3.proj(WX+p.X,70,p.Z);return v[0]>.03&&v[0]<.97&&v[1]>.06&&v[1]<.94},baraUte=id=>!["golv","ga","vagn"].some(k=>ENC[id].pl.includes(k));
 /* in och ut utom synhåll */
 const UTE=()=>[[vX(-1560),-186],[vX(-1560),240],[oX(1000,1700),-180],[oX(1000,1700),240],[-780,-690],[190,-690],[1200,-690],[vX(-1540),-690]];
 const kant=(X,Z)=>UTE().filter(e=>V2(e[0],e[1],px(),pz())>FOLKT.nara+30).sort((a,b)=>V2(a[0],a[1],X,Z)-V2(b[0],b[1],X,Z))[0]||UTE()[0];
 /* ===== NÄR FÅR HAN KOMMA? Satan och han är aldrig på samma ställe. Den som väntar väntar, inget stryks ===== */
 const satanNara=()=>{const a=SAT.fig();return!!a&&!a.gone&&V2(a.x-WX,Z0(a.y),px(),pz())<GUBK.satan||!!SAT.prat()},viktigt=()=>!!(G.strid||G.lag||G.pvag||G.slakt||G.combo||G.kok||G.vild||G.bscen||G.slutar||G.hush||G.over||G.hell>0||G.kl||G.borjeEv||P.sp.dog||G.supt||last());
 const lugntHar=()=>mode==="spel"&&!viktigt()&&!G.ask&&!G.gral,kanKomma=()=>!D&&!iSkog()&&!G.closing&&!G.final&&lugntHar()&&!satanNara()&&!PUB.inne(P)&&!GRO.inne(P)&&(!R3||R3.har(SP.gubben))&&!last_();
 /* ===== HAN KOMMER ===== */
 function kom(id,o={}){if(D)return null;const q=o.plats||platsFor(id);if(!q)return null;const e=o.fran||kant(q.X,q.Z),p=FOLK.ny("gubbe",{p:PERS(),X:e[0],Z:e[1]});if(!p)return null;
  D={id,q,p,L:[p],t:0,st:"kommer",akt:"ga",at:0,ny:1,syn:0,nar:0,kvar:rnd(...GUBK.stanna),sak:{},rT:rnd(12,24),av:null,g:0,wT:0};p.han=D;p.sak="gpase";p.verk=id==="burkar"||id==="forsta"?null:"tidnv";p.ut=1e9;p.st="gor";p.nu={k:"gubbe",X:p.X,Z:p.Z,t:1e9};if(!p.a)FOLK.kropp(p);
  D.gen=liv(D);D.w=0;valjAv(D);return D}
 /* något lite konstigt, högst en sak per besök, aldrig första gången, och var sak bara en gång */
 const AV={regn:()=>W()>.4,lampa:()=>!!D&&D.q.k!=="vagn"&&D.q.Z<0,rubrik:()=>!!D&&/bank|golv/.test(D.q.k)&&!/kaffe|faglar/.test(D.id),tom:()=>!!D&&D.q.k==="bank",skugga:()=>!iDag()&&!!D&&/dorr|vagn/.test(D.q.k)};
 function valjAv(D){const s=g_();if(prov?!prov.av:!s.talat||Math.random()>GUBK.av)return;const L=prov?[prov.av]:Object.keys(AV).filter(k=>!s.av.includes(k)&&AV[k]());if(!L.length)return;D.av=pick(L);if(D.av==="lampa"){const x=D.q.X;lampa={i:LAMPS.map((l,i)=>[Math.abs(l-WX-x),i]).sort((a,b)=>a[0]-b[0])[0][1],dag:nr()}}}
 const avSedd=()=>{const s=g_();if(D&&D.av&&!s.av.includes(D.av)&&av(D.p)<430)s.av.push(D.av)};
 /* ===== KROPPEN: vad han gör just nu. Läggs på efter folk.js varje bildruta ===== */
 const AKT_={
  ga:null,sta:()=>({arm:"ficka",arm2:"down",item:null,item2:null}),vantar:()=>({arm:"ficka",arm2:"ficka"}),
  las:t=>({arm:"hold",arm2:"hold",item:D&&D.av==="rubrik"?"tidning2":"tidning",hdx:.34+.04*Math.sin(t*.5),look3:Math.sin(t*.42)*.16,lean:.06}),
  skriv:t=>({arm:"skriv",arm2:"skriv",item:"korsord",item2:"penna",hdx:.42,look3:-.05,lean:.14}),
  drick:t=>{const u=t%3.4;return{arm:u>.7&&u<2.4?"phone":"hold",arm2:"knappt",item:"kopp",hdx:u>.8&&u<2.3?-.14:.06}},
  hall:()=>({arm:"hold",arm2:"down",item:"kopp",hdx:.05}),termos:t=>({arm:"hold",arm2:"hold",item:"termos",item2:"kopp",hdx:.36,lean:.1}),
  vila:t=>({arm:"knappt",arm2:"knappt",lean:.16,hdx:.1,look3:Math.sin(t*.3)*.5}),titta:t=>({arm:"belly",arm2:"belly",look3:Math.sin(t*.23)*.75,hdx:-.02}),
  gnid:t=>({arm:"klapp",arm2:"klapp",lean:.1,hdx:.14,rock:Math.sin(t*5)*.008}),jacka:t=>({arm:"slips",arm2:"down",hdx:.24}),
  duvor:t=>({arm:t%4<1.4?"offer":"hold",arm2:"knappt",lean:.2,hdx:.3,look3:Math.sin(t*.6)*.25}),
  plocka:()=>({arm:"offer",arm2:"down",lean:.72,hdx:.3,kna:0}),slata:t=>({arm:"hold",arm2:"hold",item:"tidnv",hdx:.4,rock:Math.sin(t*7)*.01}),hallt:()=>({arm:"hold",arm2:"down",item:"tidnv"}),mynt:t=>({arm:"hold",arm2:"knappt",item:"mynt",hdx:.3+.03*Math.sin(t*.8)}),ge:()=>({arm:"offer",arm2:"down",lean:.12}),filt:t=>({arm:"hold",arm2:"hold",lean:.3,hdx:.36}),ater:t=>({arm:t%2.6<1.1?"phone":"hold",arm2:"knappt",item:"korv",hdx:t%2.6<1.1?.02:.12}),racker:()=>({arm:"offer",arm2:"knappt",lean:.24,hdx:-.05}),sover:t=>({arm:"belly",arm2:"belly",lean:.1,hdx:.42,look3:.3,rock:Math.sin(t*1.1)*.006})};
 function gor(k){if(D&&D.akt!==k){D.akt=k;D.at=0}}
 function kropp(dt){const p=D.p,a=p.a;if(!a)return;a.skugg=D.av==="skugga"&&D.pr?1:0;D.at+=dt;if(p.st==="ga"){a.golv=0;a.hdx=.06;a.mood="lugn";if(D.pr)a.look3=0;/* golvet är hoptryckt på djupet: utan det här går han dubbelt så fort in i bilden */const dx=a.tx-a.x,dy=a.ty-a.y,l=Math.hypot(dx,dy);if(l>1){const v=p.sd*(p.nu&&p.nu.sd||1);a.sd=v/Math.hypot(dx/l,dy/l*KZ);a.ph+=dt*.105*(v-a.sd)}return}
  const f=AKT_[D.akt];if(!f)return;const o={arm:"down",arm2:"down",item:null,item2:null,lean:0,hdx:0,look3:0,rock:0,nod:0,mood:"lugn",...f(D.at)};
  if(D.sitter){D.g=Math.min(1,D.g+dt*1.5)}else D.g=Math.max(0,D.g-dt*1.5);if(D.q.k==="golv"){const u=D.g*D.g*(3-2*D.g);a.golv=u;if(D.g>0){o.arm=o.arm==="down"?"belly":o.arm;o.arm2=o.arm2==="down"?"belly":o.arm2}}
  /* samtal: han vänder på huvudet, inte på hela sig, och tittar inte jämt */if(D.pr||D.blick>0){D.blick=Math.max(0,(D.blick||0)-dt);const ry=a.ry3??0;let d=Math.atan2(px()-p.X,pz()-p.Z)-ry;d=Math.atan2(Math.sin(d),Math.cos(d));o.look3=D.titta===0?o.look3:cl(d,-1.15,1.15);if(D.titta!==0)o.hdx=Math.min(o.hdx,.06)}
  if(D.le>0){D.le-=dt;o.mood="glad"}if(D.vand!=null){o.look3=D.vand;o.hdx=0}Object.assign(a,o);if(!D.sitter&&D.st!=="kommer"&&(D.q.k!=="golv"||D.st==="gick"||D.ry!=null))a.ry3=D.ry??D.q.ry}
 /* ===== VAD HAN GÖR ===== */
 const p_=()=>D.p,framme=p=>()=>p.st==="gor"&&!(p.v&&p.v.length)||!p.a;
 const ga=(p,X,Z,o={})=>{FOLK.uppdrag(p,{k:"gubbe",X,Z,ry:o.ry,t:1e9,sd:o.sd,pose:o.pose});return framme(p)};
 function*satt(D){const p=D.p,q=D.q;D.st="har";if(q.k==="bank"){if(!FOLK.sitt(p,q.q,1e9,{han_:1})){q.k="sta";gor("vantar");return}yield framme(p);D.sitter=1;D.sak.pase=[q.X+(q.X<bankX(q)?-34:34),0,q.q.Z+4,.3];D.sak.termos=[bankX(q),33,q.q.Z+3,0];p.sak=null;gor("vila");yield 1.4}
  else if(q.k==="golv"){yield ga(p,q.X,q.Z+8,{ry:0});gor("filt");D.sak.kartong=[q.X,0,q.Z+14,0];lj(500,.09);yield 1.8;D.sitter=1;D.sak.filt=[q.X,0,q.Z+8,0];D.sak.pase=[q.X-29,0,q.Z+2,.4];D.sak.termos=[q.X+25,0,q.Z+8,0];p.sak=null;gor("vila");yield 1.4}
  else{yield ga(p,q.X,q.Z,{ry:q.ry});gor("vantar")}}
 const bankX=q=>{const b=BANKAR.find(b=>b[1]===q.q.Z&&Math.abs(b[0]-q.X)<30);return b?b[0]:q.X};
 function*res(D){const p=D.p;if(!D.sitter)return;gor("vila");if(D.q.k==="bank"){p.nu.t=.78;yield .8;D.sitter=0;D.sak={};FOLK.lamna(p);p.nu={k:"gubbe",X:p.X,Z:p.Z,t:1e9};p.st="gor"}else{D.sitter=0;yield 1;gor("filt");yield 1.2;D.sak={}}p.sak="gpase";p.verk="tidnv";if(p.a)FOLK.bar(p)}
 const lj=(f,v)=>{const d=D?av(D.p):0;if(d<420)noise(.16,f,v*(1-d/480))};
 /* det vanliga: läser, skriver, dricker, tittar. Byter ibland, stirrar aldrig */
 const VANOR=()=>D.id==="gava"&&!D.klar?[["mynt",16],["mynt",12]]:D.id==="faglar"?[["duvor",14],["duvor",12],["titta",6],["drick",7]]:D.q.k==="dorr"?[["vantar",9],["gnid",4],["termosen",3],["drick",7],["jacka",3],["titta",7]]:[["las",16],["las",13],["skriv",9],["termosen",3],["drick",7],["titta",7],["vila",6],["gnid",3]];
 function*vana(D){const L=VANOR().filter(v=>v[0]!==D.sistV),[k,t]=pick(L);D.sistV=k;if(k==="termosen"||k==="drick"&&!D.kopp){gor("termos");D.sak.termos_=D.sak.termos;delete D.sak.termos;lj(1800,.03);yield 2.2;if(D.sak.termos_){D.sak.termos=D.sak.termos_;delete D.sak.termos_}D.kopp=1;gor("drick");yield 6;return}gor(k);if(k==="las")lj(2600,.05);if(D.sak.kartong||D.q.k==="bank")D.sak.tidn=/las|skriv/.test(k)?null:D.q.k==="bank"?[D.q.X+(D.q.X<bankX(D.q)?-14:14),33,D.q.q.Z-2,.2]:[D.q.X+19,1,D.q.Z+30,.3];yield t*rnd(.7,1.2)}
 function*liv(D){const p=D.p,q=D.q,id=D.id;/* mötena i ingen.js har egna förlopp */if(ENC[id].liv){yield*ENC[id].liv(D);return}
  if(id==="forbi"){yield ga(p,q.X,q.Z,{ry:0});D.st="har";gor("sta");yield 2.5;gor("jacka");yield 2;return}
  if(id==="burkar"||id==="forsta"){const s=Math.sign(q.X-p.X)||1;for(let i=0;i<2;i++){let X=q.X-s*(210-i*95),Z=q.k==="bank"?q.Z+36:q.Z+44;if(!NEM.fri(X,Z,14)){X=q.X-s*60;Z=q.Z+30}if(!NEM.fri(X,Z,12))continue;const c={x:WX+X+8*s,y:412+(Z+5)/KZ,res:D};G.cans.push(c);yield ga(p,X,Z);gor("plocka");yield 1;const j=G.cans.indexOf(c);if(j>=0)G.cans.splice(j,1);lj(1700,.05);D.st="har";gor("hallt");yield .5;FOLK.bar(p)}
   if(id==="burkar"){gor("sta");yield 1.6;return}
   /* tidningen någon har slängt */const X=q.X-s*46,Z=q.Z+(q.k==="bank"?20:36),w={k:"papper",X:X+9*s,Z:Z+4,t:G.time,r:1,src:-1,res:D};if(NEM.fri(X,Z,10)){G.skr.push(w);yield ga(p,X,Z);gor("plocka");yield 1;const j=G.skr.indexOf(w);if(j>=0)G.skr.splice(j,1);p.verk="tidnv";gor("slata");lj(2600,.06);yield 2.8;gor("hallt");yield .8}
   yield*satt(D);gor("termos");yield 2;D.kopp=1;gor("drick");yield 3.4;D.blick=2;yield 2.2;gor("las");yield 10}
  else yield*satt(D);
  D.klarI=1;if(id==="stangning"||id==="varning"){gor(id==="varning"?"hallt":"vantar");yield()=>D.klar||D.t>D.kvar+60;return}
  if(id==="planbok"){yield 6;yield*planbok(D)}if(id==="hund"){yield 5;yield*hunden(D)}
  while((D.t<D.kvar||D.pr||av(p)<130&&D.t<D.kvar+60)&&!G.closing){if((D.rT-=1)<0&&!D.pr&&!D.klar){D.rT=99;if(Math.random()<.75)yield*folk(D)}yield*vana(D)}}
 /* går härifrån: packar ihop, och försvinner först när ingen ser */
 function*lamna(D){const p=D.p;D.st="lamnar";if(D.av==="tom"&&D.sitter&&D.syn>2){/* sätet är tomt när man tittar igen. Tidningen ligger kvar en stund */for(let i=0;i<90;i++){if(D.pr){yield 1;continue}if(av(p)>FOLKT.nara+20){avMark("tom");spar={tidn:[D.q.X,33,D.q.q?D.q.q.Z+2:D.q.Z,.2],t:70};FOLK.bort(p);return}yield 1}}
  yield*res(D);const e=kant(p.X,p.Z);yield ga(p,e[0],e[1]);if(av(p)<FOLKT.nara)yield()=>av(p)>FOLKT.nara||D.t>1e4;FOLK.bort(p)}
 const avMark=k=>{const s=g_();if(!s.av.includes(k))s.av.push(k)};
 /* ===== ANDRA MÄNNISKOR: de ser honom, som man ser en gammal man på en bänk ===== */
 /* stannar där han står, även mitt i ett steg */const still=(p,k)=>{FOLK.lamna(p);p.nu={k,X:p.X,Z:p.Z,t:1e9};p.st="gor";if(p.a){p.a.tx=p.a.x;p.a.ty=p.a.y}};
 const lana=(k,d=430)=>{const p=D.p,L=FOLK.L.filter(q=>q.a&&!q.han&&!q.pr&&!q.radd&&!q.led&&!q.foljs&&!q.hund&&!q.cyk&&/^(gast|morgon|turist)$/.test(q.typ)&&!/in|inne|pubin/.test(q.st)&&!(q.nu&&q.nu.sitt)&&V2(q.X,q.Z,p.X,p.Z)<d&&(!k||k(q)));const q=pick(L);if(!q)return null;q.han=D;D.L.push(q);return q};
 const slapp=(D,q)=>{const i=D.L.indexOf(q);if(i>0)D.L.splice(i,1);if(q.han===D)q.han=null;if(!FOLK.L.includes(q)||q.radd)return;if(q.a){FOLK.lamna(q);FOLK.nasta(q)}},sag=(p,s)=>FOLK.sag(p,s,{han:1}),ok=q=>q.a&&!q.radd&&FOLK.L.includes(q)&&q.han;
 const mot=(q,p)=>{if(q.a)q.a.ry3=Math.atan2(p.X-q.X,p.Z-q.Z)};
 const FK={
  hej:{f:function*(D,q){yield ga(q,...intill(D,56));if(!ok(q))return;mot(q,D.p);yield sag(q,"Kväll.")+.3;D.titta=0;if(q.a)q.a.nod=1;yield sag(D.p,"Kväll.")+.4}},
  burk:{f:function*(D,q){if(q.a){q.a.item="ol";q.a.arm="hold"}yield ga(q,...intill(D,40));if(!ok(q))return;mot(q,D.p);Object.assign(q.a,{arm:"offer",item:"burk",lean:.35});yield sag(q,"Vill du ha den?")+.3;if(q.a){q.a.item=null;q.a.lean=0;q.a.arm="down"}lj(1700,.05);yield sag(D.p,"Tack.")+.5}},
  kaffe:{f:function*(D,q){if(q.a){q.a.item="cup";q.a.arm="hold"}yield ga(q,...intill(D,40));if(!ok(q))return;mot(q,D.p);yield sag(q,"Jag fick en för mycket. Den är varm.")+.3;Object.assign(q.a,{arm:"offer",lean:.3});yield 1;if(q.a){q.a.item=null;q.a.lean=0;q.a.arm="down"}gor("drick");yield sag(D.p,"Det var snällt.")+.6}},
  mat:{f:function*(D,q){if(q.a){q.a.item="matpase";q.a.arm="bara"}yield ga(q,...intill(D,40));if(!ok(q))return;mot(q,D.p);yield sag(q,"Jag orkar inte mer. Vill du ha?")+.3;yield sag(D.p,"Vad är det?")+.3;yield sag(q,"Kebab.")+.3;yield sag(D.p,"Nej, men tack.")+.5}},
  flytta:{kan:D=>D.q.k==="golv",f:function*(D,q){yield ga(q,...intill(D,50));if(!ok(q))return;mot(q,D.p);yield sag(q,"Du kan inte sitta där.")+.4;D.blick=2;yield sag(D.p,"Nej. Det brukar gå bra ändå.")+.4;if(q.a)q.a.arm="shrug";yield 1.2}},
  blick:{f:function*(D,q){const s=q.X<D.p.X?1:-1;yield ga(q,D.p.X+s*200,Math.max(-150,D.p.Z+46));if(ok(q)&&q.a)q.a.look3=0},und:D=>D},
  satt:{kan:D=>D.q.k==="bank",f:function*(D,q){const e=granne(D);if(!e||e.av)return;if(!FOLK.sitt(q,e,1e9,{han_:1}))return;yield framme(q);if(q.a)q.a.arm=q.a.arm2="knappt";yield 8;if(!ok(q)||D.pr)return;yield sag(q,"Kallt.")+.6;yield sag(D.p,"Ja.")+4;q.nu&&(q.nu.t=.8);yield .9}}};
 const granne=D=>D.q.q&&FOLK.PLA.find(e=>e.k==="bank"&&e.Z===D.q.q.Z&&Math.abs(e.X-D.q.q.X)===44),intill=(D,r)=>{const p=D.p;for(const a of[-1.2,1.2,-.95,.95,-.6,.6]/* bredvid, så att han inte skyms */){const X=p.X+Math.sin(a)*r,Z=(D.q.q?D.q.Z:p.Z+(D.q.k==="golv"?22:0))+Math.cos(a)*r*.8;if(NEM.fri(X,Z,12)&&!upptagen(X,Z,24))return[X,Z]}return[p.X+r,p.Z+r*.6]};
 function*folk(D,k){const L=Object.keys(FK).filter(k=>!FK[k].kan||FK[k].kan(D));k=k||pick(L);const q=lana();if(!q)return;try{if(k==="blick")q.vander=D.p;yield*FK[k].f(D,q)}finally{q.vander=null;slapp(D,q)}}
 /* han plockar upp det någon tappade, går efter och lämnar tillbaka det. Ingen moral för Roffe */
 function*planbok(D){const p=D.p,q=lana(q=>V2(q.X,q.Z,p.X,p.Z)>90);if(!q)return;const w={k:pick(["planbok","handske","nycklar"]),X:0,Z:0,t:G.time,r:1,src:-1,res:D};try{const s=q.X<p.X?1:-1,Z=(D.q.k==="bank"?D.q.Z:p.Z)+62,x0=p.X-s*20,Zs=NEM.fri(x0,Z,14)?Z:Z-22;yield ga(q,x0,Zs);if(!ok(q))return;w.X=q.X-s*4;w.Z=q.Z+6;G.skr.push(w);lj(700,.08);ga(q,p.X+s*210,Zs,{sd:.7});yield .8;D.vand=0;D.blick=1.5;yield*res(D);yield ga(p,w.X-10,w.Z);gor("plocka");yield 1;const i=G.skr.indexOf(w);if(i<0)return;G.skr.splice(i,1);gor("ge");yield .3;if(!ok(q))return;FOLK.sag(p,"Ursäkta.",{han:1});still(q,"han");const s2=q.X>p.X?1:-1;yield ga(p,q.X-s2*32,q.Z,{sd:1.5});if(!ok(q))return;mot(q,p);D.ry=Math.atan2(q.X-p.X,q.Z-p.Z);gor("ge");yield sag(p,"Du tappade den här.")+.3;if(q.a)q.a.arm="offer";yield .5;if(q.a)q.a.arm="hold";gor("sta");yield sag(q,"Oj. Tack!")+.4;D.klart="planbok"}finally{const i=G.skr.indexOf(w);if(i>=0)G.skr.splice(i,1);D.vand=null;D.ry=null;slapp(D,q)}
  if(D.klart&&av(p)<520)notera(D,"planbok","sag");if(D.q.q&&D.q.q.av)return;yield*satt(D);D.t=Math.min(D.t,D.kvar-40)}
 /* hunden som vägrar gå vidare. Lånar en hundägare som redan är ute */
 function*hunden(D){const p=D.p;let h=FOLK.L.find(q=>q.hund&&q.a&&!q.han&&!q.radd&&!q.pr);if(!h){const e=kant(p.X,p.Z);h=FOLK.skapa("hund",{X:e[0],Z:e[1]});if(h&&!h.a&&!/inne/.test(h.st))FOLK.kropp(h)}if(!h||!h.hund)return;h.han=D;D.L.push(h);const u=h.hund;try{const s=h.X<p.X?-1:1,fz=(D.q.k==="bank"?D.q.Z:p.Z+30)+16;yield ga(h,p.X+s*108,fz);if(!ok(h))return;ga(h,p.X-s*18,fz,{sd:.5});yield 1.2;if(!ok(h))return;/* hunden stannar */still(h,"han");D.hundM=[p.X+s*24,p.Z+(D.q.k==="bank"?28:32),h];u.st="gar";u.t=60;if(h.a)h.a.arm="offer";yield 2.6;D.hundM[3]=1;u.st="sitter";u.t=60;D.blick=0;D.titta=0;gor("klappa");yield 2;mot(h,p);yield sag(h,"Han brukar inte tycka om främlingar.")+.5;yield sag(p,"Nej, det förstår jag.")+3.4;D.klart="hund"}finally{D.hundM=null;D.titta=null;if(u){u.t=2;u.st="gar"}slapp(D,h)}if(D.klart&&av(p)<520){notera(D,"hund","sag");avMark("hund")}gor("titta")}
 AKT_.klappa=t=>({arm:"offer",arm2:"knappt",lean:.3,hdx:.34,look3:D&&D.hundM&&D.hundM[0]>D.p.X?.35:-.35,rock:Math.sin(t*3)*.012});
 /* ===== SAMTALEN ===== */
 const borta=D=>!D||D!==GUBBE.nu||!D.p.a||!FOLK.L.includes(D.p)||G.over||mode!=="spel"&&mode!=="paus"&&mode!=="scen"||P.sp.dog||!!G.slakt||!!G.lag||!!G.combo||av(D.p)>(P.in?520:290);
 function*rep(D,L){for(const q of L){if(borta(D))return false;const a=D.p.a;if(typeof q==="number"){for(let t=q;t>0;t-=.25){if(borta(D))return false;yield Math.min(t,.25)}continue}
   if(typeof q==="string"){if(q==="blick")D.titta=1;else if(q==="le")D.le=3;else if(q==="drick"){D.titta=0;gor("drick");yield 1.2;D.titta=1}else if(q==="duva")D.titta=0;else if(q==="las"){D.titta=0;gor("las")}else if(q==="fickan"){D.titta=0;gor("jacka");lj(900,.04)}else if(q==="skriv_"){D.titta=0;gor("skriv")}else if(q==="vila_")gor("vila");else if(q==="vagnen")D.vand=vinkel(D,0,-60);else if(q==="vik"){gor("slata");lj(2600,.06);D.titta=1}else if(q==="ga"){D.vand=null;yield*reser(D)}else if(q==="stanna"){const p=D.p;still(p,"gubbe");D.ry=Math.atan2(px()-p.X,pz()-p.Z);gor("hallt")}continue}
   const d=q[0]==="g"?say(a,q[1],{d:q[2]}):roffe(q[1]);yield d*.92+.35;D.n_=(D.n_||0)+1;if(q[0]==="g"&&D.vand!=null)D.vand=null}return!borta(D)}
 const vinkel=(D,X,Z)=>{let d=Math.atan2(X-D.p.X,Z-D.p.Z)-(D.ry??D.q.ry??0);d=Math.atan2(Math.sin(d),Math.cos(d));return cl(d,-1.2,1.2)};
 function*reser(D){yield*res(D);if(borta(D))return;const e=kant(D.p.X,D.p.Z);D.st="gick";ga(D.p,e[0],e[1])}
 /* det som sparas när de verkligen har pratat */
 function notera(D,id,val=null,sagt=id){const s=g_(),e=ENC[id]||{};s.nT+=val==="sag"?0:1;if(e.m)s.nM++;if(!s.sagt.includes(sagt))s.sagt.push(sagt);if(sagt!==id&&!s.sagt.includes(id)&&id!=="minne")s.sagt.push(id);s.hist.push([sagt,S.night,D.q.k,val]);if(s.hist.length>60)s.hist.shift();if(val!=="sag"&&!s.talat){s.talat=S.night;S.flagg.gubben=1}s.sistDag=S.night;if(s.plan&&s.plan.dag===S.night)s.plan.st="klar";D.klar=1;BUSS.ut("GUBBEN_MET",{id:sagt})}
 function prata(D,id,o={}){if(!D||D.pr)return;D.pr=1;D.titta=1;D.n_=0;const q0=D.akt;const t=run((function*(){let r=false;try{yield*o.fore?o.fore(D):[];const L=typeof o.L==="function"?o.L():o.L||GREP[id];r=yield*rep(D,L);if(r&&o.sedan)yield*o.sedan(D);if(r)notera(D,o.id||id,o.val?o.val():null,o.sagt||id);avSedd()}finally{D.pr=0;D.titta=null;D.vand=null;if(D.st==="gick"){D.ry=null}else if(D===GUBBE.nu&&r&&!/duvor|vantar/.test(q0))gor(D.q.k==="vagn"?"vantar":D.q.k==="dorr"?"vantar":"las")}})());t.amb=1;return t}
 function*kaffet(D){const s=g_();let v=yield*ask(SP.gubben.n,"Kaffe.",["Ja, varför inte.","Nej tack.","Hur gammalt är det där?"],14,D.p.a);if(v===2){roffe("Hur gammalt är det där?");yield 2;yield say(D.p.a,"Det går att dricka.");v=yield*ask(SP.gubben.n,"Det går att dricka.",["Ja, varför inte.","Nej tack."],12,D.p.a)}if(v!==0){if(v===1){roffe("Nej tack.");yield 1.6;yield say(D.p.a,"Säg till.")}D.val="nej";return}
  roffe("Ja, varför inte.");yield 1.4;gor("termos");lj(1800,.04);yield 2.2;gor("ge");yield .8;if(borta(D))return;P.item="cup";gor("titta");yield 2.4;D.val="ja";s.kaffe=S.night;try{yield*rep(D,[["r","Det är ju varmt."],["g","Ja."],["r","Har du precis köpt det?"],["g","Nej."],1.2]);avMark("termos")}finally{if(P.item==="cup")P.item=null}gor("termos")}
 /* det Roffe kan göra när han står där. Han går fram själv, inget pekar ut det */
 const NAMN_=()=>g_().talat?"Prata med gubben":"Prata med mannen";
 function nara(){if(!D||!D.p.a||D.pr||P.in||P.sp.dog||D.st==="kommer"&&!D.sitter&&D.id!=="forbi")return null;const p=D.p,id=D.id;if(P.sitt)return null;if(ENC[id].nara){const n=ENC[id].nara(D);if(n)return n;if(id==="spill")return null}if((id==="bank"||id==="sista"||ENC[id].sitt)&&!D.klar&&D.sitter){const e=granne(D);if(e&&(!e.av||e.av===D)&&V2(e.X,e.Zf,px(),pz())<48)return{n:"Sätt dig bredvid",f(){satter(D,e)}}}
  if(V2(p.X,p.Z+(D.q.k==="golv"?14:0),px(),pz())>(KLICK.vill(p.a)?100:D.q.k==="bank"?76:72)||p.a.sayT>1.6)return null;const mx=INGEN.mer(D);if(mx)return mx;const m=vad(D);if(!m)return{n:NAMN_(),f(){D.blick=1.6;D.nar=1;yieldTom(D)}};return{n:m.n||NAMN_(),f(){m.f()}}}
 /* ibland har han inget att säga */const yieldTom=D=>{D.n_=1;const s=g_();roffe(pick(["Kväll.","Tja."]));const t=run((function*(){D.pr=1;try{yield 1.5;if(!borta(D))yield say(D.p.a,pick(["Kväll.","Mm.","Jo."]));}finally{D.pr=0}})());t.amb=1;if(!s.talat){s.talat=S.night;S.flagg.gubben=1;s.nT++;s.hist.push(["halsade",S.night,D.q.k,null]);s.sistDag=S.night}};
 function vad(D){if(D.klar||!D.klarI)return null;const id=D.id;if(id==="minne"){const k=minnen()[0];return k?{f:()=>prata(D,"minne",{L:GREP[k],id:"minne",sagt:k})}:null}if(id==="namn"||id==="kaffe"||id==="stuga"||id==="varning"||id==="stangning"||id==="bank"||id==="sista"||ENC[id].sjalv||ENC[id].sitt)return null;if(HOS.gub[id])return kan(id)||prov?{f:()=>prata(D,id,{L:HOS.gubL(id),sedan:function*(){HOS.sagt(id)}})}:null;if(id==="mat")return{n:"Bjud på en korv",f:()=>prata(D,"mat")};if(GREP[id])return{f:()=>prata(D,id)};if(!fanns("tidning")&&/bank|golv/.test(D.q.k))return{f:()=>prata(D,"tidning")};return null}
 /* mötena med val (ingen.js): f är hela samtalet och ger det som ska antecknas, eller null om det inte blev klart */
 function spel(D,id,f){if(!D||D.pr)return;D.pr=1;D.titta=1;const t=run((function*(){let r=null;try{r=yield*f(D)}finally{D.pr=0;D.titta=null;D.vand=null;if(D===GUBBE.nu&&D.st!=="gick"&&!D.mat)gor(D.sitter?"las":"vantar")}if(r!=null&&!D.klar)notera(D,id,String(r))})());t.amb=1;return t}
 /* bänken: Roffe sätter sig, och ingen säger något på en stund */
 function satter(D,e){e.av=D;P.sitt={p:{X:e.X,Z:e.Z,ry:e.ry,fr:[[e.X,e.Zf]],gub:1},u:0,fr:[px(),pz()]};P.mov=false;for(const q in K)K[q]=false;const t=run((function*(){for(let w=0;w<(D.id==="sista"?6:8);w+=.25){if(!P.sitt||borta(D))return;yield .25}if(!P.sitt||D.pr||D.klar)return;D.id==="sista"?spel(D,"sista",INGEN.sista):ENC[D.id].sitt?spel(D,D.id,ENC[D.id].sitt):prata(D,"bank")})());t.amb=1}
 /* de som börjar av sig själva när Roffe är nära */
 function sjalv(D,dt){if(D.pr||D.klar||!D.klarI||!lugntHar()||P.sayT>0)return;if(ENC[D.id].sjalv)return void ENC[D.id].sjalv(D,dt);const d=av(D.p),id=D.id;
  if(id==="kaffe"&&d<95&&!P.in)return void prata(D,"kaffe",{L:[["g","Vill du ha?"],["r","Vadå?"]],sedan:kaffet,val:()=>D.val,fore:function*(D){gor("termos");lj(1800,.04);yield 1.6;gor("hall")}});
  if(id==="stuga"&&d<100&&!P.in)return void prata(D,"stuga",{sedan:function*(){g_().stuga=S.night}});
  if(id==="namn"&&(d<130&&!P.in&&D.t>14))return void prata(D,"namn",{L:()=>S.live.folj>=NAMN_K?GREP.namnK:GREP.namn});
  if(id==="stangning"||id==="varning"){const tyst=P.in?!G.order&&!G.queue.some(c=>at(c))&&!(G.tray&&G.tray.it):d<210;D.tys=tyst?(D.tys||0)+dt:0;if(D.tys>(P.in?1.6:.8))prata(D,id,{sedan:id==="varning"?function*(){g_().varnat=S.night}:function*(D){yield*reser(D)}})}}
 const NAMN_K=2500;
 /* ===== HUNDEN: en gång per spel. Helldog går mot honom och stannar. Ingen skada, ingen moral, ingen tid att vinna ===== */
 function hund(dt){const s=g_();if(!H){if(!D||s.hund||!P.sp.dog||P.in||G.slakt||!D.p.a||D.p.st==="ga"&&D.st==="lamnar"||av(D.p)>135||G.lag||P.lock)return;s.hund=S.night;s.vittne.hund=1;H={t:0,x:P.x,y:P.y,sagt:0};G.gubH=1;P.lock=true;P.mov=false;for(const q in K)K[q]=false;D.vand=null;D.titta=1;D.pr=1;if(MG)MG.gain.setTargetAtTime(S.vol*.22,AC.currentTime,.25);return}
  H.t+=dt;P.beast+=dt;P.mov=false;const t=H.t,p=D&&D.p;if(!p||!p.a||t>9.5||!P.sp.dog){slutHund();return}
  if(t>1.9&&!H.sagt){H.sagt=1;say(p.a,"Nej, Roffe.",{d:3})}if(t>3.6&&t<5){/* ett litet steg bakåt */const dx=P.x-WX-p.X,dz=Z0(P.y)-p.Z,l=Math.hypot(dx,dz)||1,X=P.x-WX+dx/l*20*dt,Z=Z0(P.y)+dz/l*20*dt;if(NEM.fri(X,Z,15)){P.x=WX+X;P.y=412+Z/KZ;P.mov=true;P.bak_=1}}if(t>6.2)D.titta=0}
 function slutHund(){H=null;G.gubH=0;P.lock=false;P.bak_=0;if(D){D.pr=0;D.titta=null}if(MG)MG.gain.setTargetAtTime(S.vol,AC.currentTime,.6)}
 const hundPose=g=>{const t=H?H.t:0,u=cl(t/1.2,0,1)*cl((9.5-t)/1.2,0,1);g.arm=g.arm2="down";g.lean=.2*u;g.hdx=.3*u*(t>2.4?1:.2);g.look3=t>4?.75*cl((t-4)/1,0,1)*u:0;g.shake=0;g.kaft=0;g.stomp=0;const p=D&&D.p;return p?Math.atan2(p.X-(P.x-WX),p.Z-Z0(P.y)):null};
 /* ===== SATANS OBEHAG. Fyra saker Roffe kan säga, en gång var, bara om det har hänt ===== */
 const SATL=[
  {k:"gubbe",kan:()=>1,f:function*(a){yield*r_("Har du sett den där gamla gubben som brukar sitta här?");yield say(a,"Vilken gubbe?")+.2;yield*r_("Han med den gröna jackan.");a.mood="lugn";a.look3=.7;yield 1.8;yield say(a,"Nej.")+1.8;a.look3=0;SAT.gest(a,"slips",2);yield say(a,"Ska vi prata om din ekonomi?")}},
  {k:"trevlig",kan:()=>1,f:function*(a){yield*r_("Han verkar ganska trevlig ändå.");a.mood="lugn";yield say(a,"Jaha.")+.4;yield*r_("Känner du honom?");SAT.gest(a,"klocka",2.2);yield 1.4;yield say(a,"Jag känner många.")}},
  {k:"hand",kan:()=>fanns("namn"),f:function*(a){yield*r_("Han sa att jag skulle ta hand om mig.");a.mood="lugn";yield say(a,"Så omtänksamt.")+.3;SAT.gest(a,"slips",2.4);yield 1.8;yield say(a,"Ska vi prata om något annat?")}},
  {k:"kaffe",kan:()=>!!g_().kaffe,f:function*(a){yield*r_("Han bjöd mig på kaffe.");a.mood="lugn";a.look3=0;yield 1.8;yield say(a,"Drack du det?")+.2;yield*r_("Ja.");yield 3.4;yield say(a,"Jaha.")}}];
 function*r_(t){roffe(t);yield 1.4+t.length*.045}
 /* session 14B: bara det som verkligen har hänt. Han säger aldrig vem Gubben är */
 const mm=id=>S.ingen&&S.ingen.m[id],sen_=(e,n=1)=>!!e&&S.night>e.dag+n;SATL.push(
  {k:"umgas",fri:1,kan:()=>INGEN.moten()>=1&&g_().nT>1,f:function*(a){a.mood="lugn";yield say(a,"Du har börjat umgås med lite märkligt folk.")+.2;yield*r_("Jag umgås ju med dig.");SAT.gest(a,"slips",2);yield 1.4;yield say(a,"Ja, men jag har åtminstone ett jobb.")}},
  {k:"jacka",fri:1,kan:()=>!INGEN.jacka()&&Object.values(S.ingen.m).some(e=>e.val==="jacka"&&sen_(e)),f:function*(a){yield say(a,"Du ser kall ut.")+.2;yield*r_("Det är december.");yield say(a,"Du hade ju en fullt fungerande jacka.")+1.6;yield*r_("Hur vet du det?");SAT.gest(a,"klocka",2.2);yield 1.2;yield say(a,"Jag är observant.")}},
  {k:"tvahundra",fri:1,kan:()=>{const e=mm("GUBBEN_BLACKOUT_ALLEY");return!!e&&e.kr>=200&&sen_(e)},f:function*(a){a.mood="lugn";yield say(a,"Tvåhundra spänn, Roffe.")+.3;yield*r_("Vadå?");yield 1.2;yield say(a,"Det är ganska många korvar.")}},
  {k:"bevisa",fri:1,kan:()=>INGEN.goda()>=3,f:function*(a){a.mood="lugn";yield say(a,"Du vet att du inte behöver bevisa nånting för honom?")+.2;yield*r_("För vem?");a.look3=.7;yield 2.8;a.look3=0;yield say(a,"Precis.")+1.4;SAT.gest(a,"slips",2);yield say(a,"Hur går det med hyran?")}});
 const satanKan=()=>{const s=g_();if(!s.talat||!S.satan.presented)return null;return SATL.find((q,i)=>!s.satan.includes(q.k)&&q.kan()&&(q.fri||i<2||s.satan.length>0)&&(i!==1||s.satan.includes("gubbe")))};
 function*satan(a,k){const q=k?SATL.find(e=>e.k===k):satanKan();if(!q||!k&&(satanDag===S.night||Math.random()>.55))return false;satanDag=S.night;g_().satan.push(q.k);const m=a.mood;yield*q.f(a);a.mood=m;/* han går tidigare än vanligt */yield 1;if(!a.gone&&a.sat)SAT.ut(a);return true}
 let satanDag=0;
 /* ===== RUNE, MICKE OCH LENA. Alla vet lite, ingen vet samma sak ===== */
 const runeKan=()=>g_().talat>0&&!g_().rune&&S.night>g_().talat,runeKort=()=>g_().talat>0&&!g_().svar.lasse;
 /* det sista svaret när man pratar med Rune: frivilligt */const runeVal=()=>runeKort()?"Vet du vem gubben där ute är?":runeKan()&&g_().svar.lasse!==S.night?"Du som känner alla.":null;
 function*rune(a){const s=g_();if(runeKort()){s.svar.lasse=S.night;yield*r_("Vet du vem gubben där ute är?");yield say(a,"Jag har känt honom sen åttiotalet.")+.3;yield*r_("Vad heter han då?");yield 1.2;yield say(a,"Ja...")+.6;a.look3=.9;yield 1.4;yield say(a,"Du, jag ska bara hämta en kaffe.")+.4;a.look3=0;return}
  s.rune=S.night;yield*r_("Du som känner alla.");yield say(a,"Ja?")+.2;yield*r_("Vem är gubben där ute egentligen?");a.look3=-.9;yield 1.4;yield say(a,"Han har suttit där så länge jag kan minnas.")+.3;yield*r_("Sedan när då?");yield say(a,"Jag satt där med farsan när jag var liten.")+1.8;a.look3=0;yield*r_("Hur gammal är du?");yield say(a,"Det hör väl inte hit.")+1;yield say(a,"De har bytt kaffesort, förresten.")}
 const SVAR={lena:"Han har väl varit här i några år.",micke:"Han satt här redan när jag började."};
 /* frågar Micke eller Lena, en gång var */
 function fraga(id,a){const s=g_();if(!s||!s.talat||!SVAR[id]||s.svar[id]||G.ask||!prov&&Math.random()>.4)return false;s.svar[id]=S.night;run((function*(){yield*r_("Den gamla gubben där ute. Vem är han?");if(!a.gone)yield say(a,SVAR[id])})()).amb=1;return true}
 /* ===== SÄNDNINGEN: bara när Roffe verkligen sänder ===== */
 function sand(D){if(!LIVE.sands()||D.sand||D.syn<6||av(D.p)>420)return;D.sand=1;const s=g_();if(!prov&&Math.random()>.55)return;s.sand++;LIVE.skriv(s.sand>1?"gubben2":"gubben",s.sand>1?2:1);if(s.sand>1&&Math.random()<.4)setTimeout(()=>LIVE.sands()&&LIVE.skriv("gubbenMod",1,"Mod_Pelle"),2600)}
 function kamera(dt){/* någon såg honom i kameran fast han inte är där */const s=g_();if(D||!s.sand||s.av.includes("kamera")||!LIVE.sands()||!pa())return;if((sT-=dt)>0)return;sT=rnd(50,90);if(s.sistDag===S.night||Math.random()>.25)return;avMark("kamera");LIVE.skriv("gubbenKam",2)}
 /* ===== VARJE BILDRUTA ===== */
 function tick(dt){if(!S.gubben)return;if(spar&&(spar.t-=dt)<0&&av({X:spar.tidn[0],Z:spar.tidn[2]})>200)spar=null;kamera(dt);
  if(D){const p=D.p;if(!FOLK.L.includes(p)||!p.a||p.radd||iSkog()){stang();return}hund(dt);if(H){kropp(dt);return}
   D.t+=dt;if(iBild(p)){D.syn+=dt;if(D.syn>2&&!D.sedd){D.sedd=1;sedd(D)}if(!P.in&&av(p)<105)D.nar+=dt}
   if(D.hundM&&D.hundM[2].hund){const h=D.hundM[2].hund,[X,Z]=D.hundM,d=V2(h.X,h.Z,X,Z);if(d>3&&!D.hundM[3]){h.X+=(X-h.X)/d*34*dt;h.Z+=(Z-h.Z)/d*34*dt;h.ry=Math.atan2(X-h.X,Z-h.Z);h.v=34;h.ph=(h.ph||0)+dt*8}else{h.v=0;h.X=X;h.Z=Z;if(D.hundM[3])h.ry=Math.atan2(p.X-X,p.Z+60-Z)}}
   for(const q of D.L)if(q.vander&&q.a&&q.a.mov){const d=V2(q.X,q.Z,p.X,p.Z);q.a.look3=d<150?(p.X>q.X?1:-1)*(q.a.x<q.a.tx?-1:1)*.8:0}
   sand(D);sjalv(D,dt);
   /* rutinen vilar medan de pratar */if(!D.pr&&D.st!=="gick"){let w=D.w;if(typeof w==="function"?w()||(D.wT+=dt)>110:(D.w-=dt)<=0){D.wT=0;let r;try{r=D.gen.next()}catch(e){console.error("gubben",e);stang();return}if(D!==GUBBE.nu)return;if(r.done){if(D.st==="lamnar"){if(FOLK.L.includes(p))FOLK.bort(p);stang();return}D.gen=lamna(D);D.w=0}else D.w=r.value||.02}}
   else if(D.st==="gick"&&!D.pr&&(p.st==="gor"||av(p)>FOLKT.bort)){if(av(p)>FOLKT.nara||UTE().some(e=>V2(e[0],e[1],p.X,p.Z)<30)){FOLK.bort(p);stang();return}const e=kant(p.X,p.Z);ga(p,e[0],e[1])}
   kropp(dt);return}
  if(!pa()||prov||(cd-=dt)>0)return;cd=1;if(iSkog()||G.final)return;const q=plan();if(q.st!=="vantar"&&q.st!=="pagar")return;if(varnaNu()&&q.id!=="varning"&&q.st==="vantar"){q.id="varning";q.t=Math.max(q.t,60*23.2)}if(G.time<q.t||!kanKomma())return;
  if(!P.in&&/vagn/.test(ENC[q.id].pl[0])&&Math.hypot(px(),pz()+60)>600)return;if(q.n>2){q.st="slut";return}/* bänkarna och portarna syns inte från vagnen: vänta tills Roffe går ut, sedan något annat */if(P.in&&baraUte(q.id)){if(G.time<q.t+50)return;q.id=["namn","kaffe","minne","mat","tidning","planbok"].find(k=>kan(k))||"sitter"}/* det som inte går just nu: något annat i stället */if(q.id!=="varning"&&q.id!=="forsta"&&!ENC[q.id].bak&&!kan(q.id)){q.id=valj()||"sitter"}
  if(kom(q.id)){q.st="pagar";q.n++}else{cd=6;if((q.f=(q.f||0)+1)>12&&!ENC[q.id].bak&&q.id!=="varning"){q.id=q.id==="forsta"?"forsta":"sitter";q.f=0;q.t+=8}}}
 function sedd(D){const s=g_();s.nS++;if(!s.sedd)s.sedd=S.night;s.sistDag=S.night;s.plats=nyckel(D.q);s.hist.push([ENC[D.id].bak?"syntes":"sedd:"+D.id,S.night,D.q.k,null]);if(s.hist.length>60)s.hist.shift();if(s.plan&&s.plan.dag===S.night&&s.plan.st==="pagar"&&(ENC[D.id].bak))s.plan.st="klar";BUSS.ut("GUBBEN_SEEN",{id:D.id})}
 /* han är borta. Allt som var lånat släpps */
 function stang(){const d=D;if(!d)return;D=null;if(H)slutHund();const s=g_();for(const q of d.L.slice(1)){if(q.han===d)q.han=null;q.vander=null;if(FOLK.L.includes(q)&&!q.radd&&q.a){FOLK.lamna(q);FOLK.nasta(q)}}for(const e of FOLK.PLA)if(e.av===d||e.av===d.p)e.av=null;G.cans=G.cans.filter(c=>c.res!==d);if(G.skr)G.skr=G.skr.filter(w=>w.res!==d);
  /* gick Roffe förbi utan att säga något? */if(d.sedd&&!d.klar&&d.nar>1.5&&!d.n_&&!ENC[d.id].bak)s.ign++;if(s.plan&&s.plan.dag===S.night&&s.plan.st==="pagar")s.plan.st=d.sedd?"klar":"vantar";cd=10}
 function reset(){if(D){const p=D.p;stang();if(FOLK.L.includes(p))FOLK.bort(p)}D=null;H=null;G.gubH=0;spar=null;cd=3;lampa=null;const q=S.gubben&&S.gubben.plan;/* laddat mitt i ett besök: han kommer tillbaka, men det som sagts är sagt */if(q&&q.dag===S.night&&q.st==="pagar"){q.st="vantar";q.t=Math.max(q.t,G.time+3)}}
 /* ===== DET HAN SER OCH ANTECKNAR: bara id i den riktiga historiken ===== */
 BUSS.on("MORAL_EVENT_RECORDED",e=>{const s=S.gubben;if(!s||!e||!e.id)return;const c=e.corruptionChange||0,k=e.compassionChange||0;if(k>0||c>=10){if(!s.tidn.includes(e.id))s.tidn.push(e.id);if(s.tidn.length>90)s.tidn.shift()}if(D&&D.sedd&&av(D.p)<520){if(k>0)s.vittne.god=1;if(c>0)s.vittne.ond=1;if(e.actionType==="forvandling")s.vittne.hund=1}});
 BUSS.on("CINEMATIC_DONE",e=>{if(e&&e.id==="SATAN_CHURCH_ENCOUNTER"&&S.gubben&&!S.gubben.kyrka)S.gubben.kyrka=S.night});
 /* ===== MÖTENA FRÅN SESSION 14B, för testmenyn. Själva mötena ligger i ingen.js */
 const vanlig=()=>!iSkog()&&!last_(),BOK={
  GUBBEN_BLACKOUT_ALLEY:{plats:[190,-470],kan:()=>INGEN.kanLucka(),moral:["hjalptFull"],kam:"MIN.GUB.kam"},
  GUBBEN_HUNGRY_STRANGER:{plats:"vagn",kan:()=>vanlig()&&g_().talat>0,moral:["mottHemlos","gavMat"],fick:"mat"},
  GUBBEN_SPILLED_CANS:{plats:"gata",kan:()=>vanlig(),moral:["hjalpt"]},
  GUBBEN_COLD_NIGHT:{plats:"golv",kan:()=>vanlig()&&g_().nT>1&&W()>.5,moral:["gavJacka"],fick:"jacka"},
  GUBBEN_LOST_WALLET:{plats:"bank",kan:()=>vanlig()&&g_().talat>0,moral:["planbok"]},
  GUBBEN_STOLEN_JACKET:{plats:"gata",kan:()=>vanlig()&&g_().fick.jacka>0,moral:[]},
  GUBBEN_PUBLIC_HUMILIATION:{plats:"gata",kan:()=>vanlig()&&S.kap>=3,moral:[]},
  GUBBEN_LAST_CONVERSATION:{plats:"bank",kan:()=>vanlig()&&S.kap>=SISTAKAP&&g_().nT>2,moral:[],film:1}};
 const bokning=id=>({id,session:"14B",klar:INGEN.klar(id)?1:0,lage:INGEN.klar(id)?"KLAR: "+S.ingen.m[id].val:"FINNS",...BOK[id],kan:!!BOK[id].kan()});
 /* Satans stora scener efter kvällen hålls undan när Gubben har varnat samma kväll. Kyrkan är undantaget */BIO.bokat.push(()=>g_().varnat===S.night);
 /* kyrkan i bio.js */const kyrkaKan=()=>S.satan.presented&&g_().talat>0&&!last_()&&!g_().kyrka&&S.kap>=2&&g_().nT>1&&S.night>g_().talat;
 /* ===== FÖR BILDEN: regnet, lampan, klockan ===== */
 const torr=()=>D&&D.av==="regn"&&D.p.a&&!D.p.pos3&&av(D.p)<330&&D.p.st!=="ga"?D.p.a:null,flimmer=i=>{if(!lampa||lampa.dag!==S.night||lampa.i!==i||iSkog())return 1;if(D&&D.sitter)return 1;const u=Math.sin(T*13)+Math.sin(T*31.7)+Math.sin(T*2.3)*1.4;return RM?.75:u>1.5?.25:u<-1.9?.5:.94};
 return{H_:{satt,ga,gor,sag,lana,slapp,ok,mot,still,av,lj,borta,rep,res,reser,framme,spel},ENC,GREP,FK,SATL,BOK,AV,plan,planera,valj,kan,minnen,kom,nara,tick,reset,stang,satan,satanKan,rune,runeVal,runeKan,fraga,hundPose,varnaNu,kyrkaKan,bokning,prata,rep,torr,flimmer,platsFor,platser,kanKomma,satanNara,notera,folk,gor,sedd,
  /* Satan får vänta medan han är här */har:()=>!!D&&V2(D.p.X,D.p.Z,px(),pz())<GUBK.satan,get nu(){return D},get H(){return H},get spar(){return spar},get prov(){return prov},set prov(v){prov=v},lampa(i){lampa={i,dag:S.night}}}})();
const gubbSpring=()=>!!K.shift;
/* ===== HANS SAKER PÅ MARKEN OCH DUVORNA: byggs en gång, visas när de behövs ===== */
function GUBBG(K){const{sc,mk,ms,tm,tmN,G3}=K,HV=Math.PI/2,grp=f=>{const g=new THREE.Group();f(g);g.visible=false;sc.add(g);return g};
 const B={kartong:grp(g=>{ms(G3.BOX,"#a37c4a",g,0,1.1,2,50,1.8,40);mk(G3.BOX,tm("#8a6638"),g,0,2.1,2,1,.3,40);mk(G3.BOX,tm("#c0975f"),g,-12,2.15,-4,17,.2,2)}),
  filt:grp(g=>{const f=tm("#5a3b3a");ms(G3.BOX,f,g,-3,4,-8,40,4.6,11).rotation.y=.05;mk(G3.BOX,tm("#7c5a4c"),g,-3,6.4,-8,40.2,.3,2.4).rotation.y=.05}),
  termos:grp(g=>{ms(G3.CYL,tm("#7a2a24",50),g,0,8,0,3.3,16,3.3);ms(G3.CYL,tm("#b9b4a8",60),g,0,17.4,0,2.9,3.6,2.9);mk(G3.CYL,tm("#2b2523"),g,0,1.2,0,3.4,2,3.4);mk(G3.CYL,tm("#c9c2b2"),g,0,12.4,0,3.4,.8,3.4)}),
  pase:grp(g=>pasB(K,g,1)),
  tidn:grp(g=>{const o=ms(G3.BOX,"#cfc8b6",g,0,1,0,13,1.4,18);o.rotation.y=.1;mk(G3.BOX,tm("#4b463e"),g,0,1.8,-5,9,.12,1.6).rotation.y=.1;mk(G3.BOX,tm("#8d8679"),g,-1,1.8,1,8,.12,6).rotation.y=.1})};
 /* duvorna */const DU=Array.from({length:6},(_,i)=>{const g=new THREE.Group(),f=["#3a4048","#484e55","#30353c","#4f463e","#3e454c","#5a5d5f"][i],b=ms(G3.SPH,f,g,0,6.4,0,3.6,3.5,6);b.rotation.x=.24;ms(G3.BOX,"#23272c",g,0,6.6,-7,2.4,.8,5).rotation.x=-.2;const h=new THREE.Group();h.position.set(0,8.8,4.6);g.add(h);ms(G3.SPH,"#3d5a55",h,0,.4,.2,2,2.6,2);ms(G3.SPH,f,h,0,2.7,1,2,1.9,2.1);mk(G3.CONE,tm("#c9b48a"),h,0,2.4,3.6,.6,2.2,.6).rotation.x=HV;for(const k of[-1,1])mk(G3.CYL,tm("#a8503c"),g,k*1.5,1.6,.4,.4,3.4,.4);const v=[-1,1].map(k=>{const o=mk(G3.SPH,tm(f),g,k*2.9,7.4,-1.6,1,2.3,5.6);return o});g.visible=false;g.scale.setScalar(.86);sc.add(g);return{g,h,v,X:0,Z:0,mX:0,mZ:0,t:i*.4,u:0,ry:i,ph:i*1.7}});let duP=null,flT=0;
 const smul=grp(g=>{for(let i=0;i<9;i++)mk(G3.BOX,tm("#d8c08a"),g,Math.sin(i*2.4)*(6+i*2.6),.5,Math.cos(i*2.4)*(4+i*1.7),1.3,.7,1.1)});
 function rita(dt,{me,fs}){const D=me||fs||iSkog()?null:GUBBE.nu,s=D?D.sak:me||fs||iSkog()||!GUBBE.spar?{}:GUBBE.spar;for(const k in B){const q=s[k],g=B[k];g.visible=!!q;if(q){g.position.set(q[0],markH(q[0],q[2])+q[1]+.2,q[2]);g.rotation.y=q[3]}}
  /* fåglarna kommer när han matar, och lyfter om någon springer eller om hunden är lös */const p=D&&D.p,vill=!!p&&D.id==="faglar"&&D.sitter&&D.t>4,X0=p?p.X:0,Z0_=p&&D.q.q?D.q.q.Zf+34:p?p.Z+50:0,skr=vill&&!P.in&&(P.sp.dog||P.mov&&gubbSpring()&&Math.hypot(P.x-WX-X0,Z0(P.y)-Z0_)<90);if(skr)flT=6;flT=Math.max(0,flT-dt);const nv=vill||me||fs?null:NERV.duvor(),nere=(vill||!!nv)&&!(flT>0);if(nv&&!P.in&&P.mov&&Math.hypot(P.x-WX-nv[0],Z0(P.y)-nv[1])<46)flT=3;if(vill)duP=[X0,Z0_];if(!vill&&nv&&!(flT>0))duP=nv;smul.visible=vill;if(vill)smul.position.set(X0,markH(X0,Z0_),Z0_);
  for(const d of DU){const i=DU.indexOf(d);d.u=cl(d.u+(nere&&(nv||D.t>4+i*1.3)?dt*.7:-dt*.9),0,1);d.g.visible=d.u>.001&&d.u<=1&&!!duP&&!(me||fs);if(!d.g.visible){d.X=0;continue}if(!d.X){d.X=duP[0]+Math.sin(i*2.1)*34;d.Z=duP[1]+Math.cos(i*2.1)*20;d.mX=d.X;d.mZ=d.Z}
   d.t-=dt;if(d.t<0){d.t=rnd(1.2,3.6);d.mX=duP[0]+rnd(-40,40);d.mZ=duP[1]+rnd(-17,24)}const dx=d.mX-d.X,dz=d.mZ-d.Z,l=Math.hypot(dx,dz),ga=d.u>=1&&l>2;if(ga){d.X+=dx/l*13*dt;d.Z+=dz/l*13*dt;d.ry=Math.atan2(dx,dz)}const h=1-d.u,s_=i%2?1:-1,e=h*h;d.g.position.set(d.X+s_*e*190,markH(d.X,d.Z)+e*210,d.Z-e*80);d.g.rotation.y=h>.02?s_*HV+(nere?Math.PI:0):d.ry;d.h.position.z=4.6+(ga?Math.sin(T*11+d.ph)*1.1:0);d.h.rotation.x=!ga&&h<.02&&Math.sin(T*1.3+d.ph)>.1?.5+Math.max(0,Math.sin(T*8+d.ph))*1.1:0;d.h.position.y=8.8-(d.h.rotation.x>.4?4:0);d.v.forEach((o,j)=>{const k=j?1:-1;o.rotation.z=h>.02?k*(-1.1+Math.sin(T*24+d.ph)*.8):0;o.position.x=k*(h>.02?6:2.9);o.scale.set(h>.02?6:1,h>.02?.7:2.3,h>.02?3.6:5.6)})}}
 return{rita}}
/* den vita plastpåsen. Samma form i handen och på marken (st: står, med bucklor) */
function pasB(K,g,st){const{ms,mk,tm,G3}=K,v="#d6d3ca",y=st?9:-15;ms(G3.SPH,v,g,0,y,0,8.6,10.6,6.2);ms(G3.BOX,v,g,0,y-4.6,0,14,9,9);mk(G3.SPH,tm("#b7b4aa"),g,3.4,y-1,4.6,3.4,5,2);mk(G3.SPH,tm("#c2bfb5"),g,-3.6,y-4,4.8,3.2,3.4,1.6);if(st){ms(G3.CYL,"#8d3a30",g,3,18,0,2.4,6,2.4);ms(G3.CYL,"#9aa0a2",g,-3,17.4,.6,2.4,5.6,2.4);for(const k of[-1,1])ms(G3.BOX,v,g,k*5.6,18,0,3,4,4).rotation.z=k*.5}else for(const k of[-1,1])ms(G3.BOX,v,g,k*3,-3.4,0,1.4,8,2).rotation.z=k*.16}
