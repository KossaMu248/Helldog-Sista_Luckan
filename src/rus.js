/* ===== BERUSNINGEN: en och samma modell för pubens gäster, folket på gatan och Roffe (session 9) =====
   Varje person har en egen del, `rus`: v nivån (0-1, alltså 0-100 internt, visas aldrig), p det som är drucket men inte känns än, ill illamåendet (eget värde), tr trötthet, tal vad man tål,
   kans hur lätt man blir illamående, prof två drag ur PROFIL, glas det glas man håller i. Ett urdrucket glas är en händelse (drick()), aldrig mer. Att hålla i ett glas gör ingen fullare.
   Mat, vatten, kaffe och att må illa gör ingen nykter direkt: bara tiden gör det.
   f.fyll (pubens gäster) och G.full (Roffe) är broar till v. Det som händer kroppen (faller, snubblar, stöder sig, mår illa) ligger i personens nl, samma för alla.
   G.spy är det som blir kvar på marken, som riktiga poster. Beskrivs i INTOXICATION_SYSTEM.md */
const RUSK={
 grans:[.16,.36,.56,.76,.91],/* från lite glad till behöver hjälp */
 styrka:.125,glasTid:[40,70],nytt:[9,24],/* per glas, sekunder för att dricka ur, paus före nästa */
 in:[.055,.0022],ur:.00055,/* så fort det slår till (andel, minst), så fort det går ur, per sekund */
 nekar:.76,/* härifrån serverar Maggan inte mer */
 tak:{snubbel:2,fall:1,stod:3,spy:1,hjalp:1,dans:3},vila:{fall:[16,34],spy:[48,100],hjalp:[80,140],stod:[3,7]},spyNatt:6,
 snubbel:.03,fall:.17,/* risk per sekund vid full obalans, och hur många snubblingar som blir fall */stodT:[4.5,9],
 lagen:[.2,.45,.7],/* olustig, illamående, bråttom */forvarning:2.6,ater:26,
 flackar:6,regnTar:110,torkar:320,farskt:75,/* sekunder */
 stad:{spola:1.5,blota:1.3,sopa:1.7}};
const RUSN=["nykter","lite glad","salongsberusad","ordentligt packad","redlös","behöver hjälp"],ILLN=["COMFORTABLE","UNEASY","NAUSEOUS","URGENT","VOMITING","RECOVERING"];
/* dragen: går att kombinera. Inget av dem gör någon aggressiv */
const PROFIL={karleksfull:"kärleksfull",hog:"högljudd",filosof:"filosof",lattkrankt:"lättkränkt",generos:"generös",forvirrad:"förvirrad",trott:"trött",sjalvsaker:"självsäker",grat:"gråtmild",social:"social",tyst:"tyst",osynlig:"osynlig"};
/* mjuk slump som inte upprepar sig, -1 till 1. Används i stället för sinusvågor när någon svajar */
const brus=(t,s=0)=>{const i=Math.floor(t),f=t-i,h=n=>{const x=Math.sin((n+s*57.31)*127.1)*43758.5453;return x-Math.floor(x)},u=f*f*(3-2*f);return(h(i)*(1-u)+h(i+1)*u)*2-1};
const RUS=(()=>{
 const X_=a=>a.x-WX,Z_=a=>Z0(a.y),av=(a,X,Z)=>Math.hypot(X_(a)-X,Z_(a)-Z),n_=o=>o.nl||(o.nl={}),HV_=Math.PI;
 let cd={},spyN=0,nr=0,ogT=0;
 /* --- delen --- */
 const ny=(v=0,o={})=>{const P_=Object.keys(PROFIL),a=pick(P_);let b=pick(P_);if(b===a)b=null;return{v,p:0,ill:0,ig:0,tr:Math.random()*.4,tal:rnd(.7,1.5),kans:Math.random()<.45?0:rnd(.35,1.25),prof:[a,b],glas:null,n:0,sen:0,sd:Math.random()*99,...o}};
 const bro=f=>Object.defineProperty(f,"fyll",{get:()=>f.rus.v,set:v=>{f.rus.v=cl(+v||0,0,1)},configurable:true,enumerable:true});
 const steg_=v=>{let i=0;while(i<5&&v>=RUSK.grans[i])i++;return i},lage=r=>RUSN[steg_(r.v)],illa=r=>r.nu||(r.ig>0?5:r.ill>=RUSK.lagen[2]?3:r.ill>=RUSK.lagen[1]?2:r.ill>=RUSK.lagen[0]?1:0);
 /* hur mycket det syns i kroppen, 0 till 1, mjukt */const gang=v=>{const u=cl((v-.17)/.72,0,1);return u*u*(3-2*u)*.55+u*.45};
 const har=(o,p)=>!!o.rus&&o.rus.prof.includes(p);
 /* EN händelse per urdrucket glas */
 function drick(r,m=1){r.p+=RUSK.styrka*m/r.tal;r.n++;r.sen=G.time;if(r.v>.5)r.ill=Math.min(1,r.ill+.05*r.kans);return r}
 function tid(r,dt,ur=RUSK.ur){if(r.p>0){const d=Math.min(r.p,(r.p*RUSK.in[0]+RUSK.in[1])*dt);r.p-=d;r.v=Math.min(1,r.v+d)}else r.v=Math.max(0,r.v-ur*dt);
  if(r.ig>0)r.ig-=dt;/* illamåendet är sitt eget: det beror på nivån, magen och tiden, och många mår aldrig illa */const m=cl((r.v-.54)*2.6*r.kans+(r.oro||0),0,1);if(r.oro>0)r.oro=Math.max(0,r.oro-dt*.02);r.ill+=cl(m-r.ill,-dt*.02,dt*(.012+.02*r.kans));r.ill=cl(r.ill,0,1);
  r.tr=cl(r.tr+dt*(.0004+.0009*r.v),0,1);return r}
 /* folket på gatan: de flesta är nyktra tidigt, fler har druckit ju senare det blir. Barn av kvällen: nivån följer med tills personen går hem */
 function folk(p,typ){if(p.rus&&p.rusN===S.night)return p.rus;p.rusN=S.night;p.nl=null;const t=FOLK.tid();let v=0;if(!iDag()&&/^(gast|par)$/.test(typ)&&!iSkog()){const h=/fredag|lördag/i.test(veckodag(S.night))?1.35:1;if(Math.random()<h*(.05+.5*cl((t-21.4)/4.6,0,1)))v=.17+Math.pow(Math.random(),1.7)*(.18+.5*cl((t-21.6)/4,0,1))}return p.rus=ny(v)}
 /* puben: så många glas som hann drickas ur medan man var inne */const urPub=(p,s)=>{if(!p.rus)return;const n=Math.min(4,(s||0)/26|0);for(let i=0;i<n;i++)if(p.rus.v+p.rus.p<RUSK.nekar)drick(p.rus)};
 const kan=k=>!(cd[k]>T)&&antal(k)<RUSK.tak[k];
 const alla=()=>[...PUB.folk,...FOLK.L].filter(o=>o.a&&o.rus),antal=k=>alla().reduce((n,o)=>{const q=o.nl;return n+(q&&(k==="fall"?q.ner>0:k==="snubbel"?q.snub:k==="stod"?q.stod:k==="spy"?q.vom:k==="dans"?q.dans:k==="hjalp"?q.assist:0)?1:0)},0);
 const sag=(o,s,x={})=>{const a=o.a;if(!a||!s)return 0;if(o.i!==undefined&&FOLK.L.includes(o))return FOLK.sag(o,s,x);if(a.sayT>0&&!x.han)return 0;return say(a,s,{d:2.8,...x})};
 const nara=(X,Z)=>P.in?0:cl(1.15-Math.hypot(P.x-WX-X,Z0(P.y)-Z)/520,0,1),namn=o=>o.namn||o.a.sp.n;
 const ulk=h=>{noise(.42,260,.16*h);tone(120,.4,"sawtooth",.022*h,70);noise(.5,900,.1*h,.32)};
 const klar=o=>{const a=o.a,n=n_(o);if(a){a.lean=0;a.rock=0;a.stodP=null;a.hdx=0;if(a.arm==="stod"||a.arm==="mun")a.arm="down";if(a.arm2==="stod"||a.arm2==="mun")a.arm2="down";a.ry3=null;a.kna=0}o.dd=1e9;o.fast=o.fnr=0;if(n.sd0&&a){a.sd=n.sd0;n.sd0=0}};
 /* ===== STÖDET ===== ställen man verkligen kan luta sig mot: var man står, åt vilket håll, och punkten där handen ligger. Aldrig en dörr och aldrig tom luft */
 let ST_=null;function stallen(){if(ST_)return ST_;const L=[];for(const x of LAMPS)for(const s of[-1,1])L.push({k:"lykta",X:x-WX+s*31,Z:-163,ry:-s*.75,P:[x-WX+s*3,99,-160]});
  for(const[X,Z]of[[-1080,-206],[-760,-206],[-560,-206],[-250,-206],[430,-206],[1112,-206],[430,-548],[1085,-548]])for(const s of[-1,1])L.push({k:"vagg",X,Z:Z+2,ry:s*1.25,P:[X+s*20,97,Z-17]});
  for(const[X,Z,w]of[[268,-318,290],[268,-545,290],[172,-250,150],[1248,-330,1270],[1132,-500,1110]])L.push({k:"vagg",X,Z,ry:X<w?.35:-.35,P:[w,97,Z+16]});
  for(const X of[470,560])L.push({k:"racke",X,Z:-782,ry:1.2,P:[X+18,52,-805]});return ST_=L}
 /* står punkten verkligen intill något, och är det ingen dörr? */const stodOk=s=>!PORTAR.some(d=>Math.abs(d.X-s.P[0])<34&&Math.abs(d.Z-s.P[2])<40)&&NEM.fri(s.X,s.Z,9)&&!NEM.fri(s.P[0]+(s.P[0]-s.X)*.25,s.P[2]+(s.P[2]-s.Z)*.25,2);
 const stodVid=(X,Z,r=52)=>{let b=null,bd=r;for(const s of stallen()){const d=Math.hypot(s.X-X,s.Z-Z);if(d<bd&&!(s.av&&s.av.a&&s.av.nl&&s.av.nl.stod&&s.av.nl.stod.s===s)&&stodOk(s)){bd=d;b=s}}return b};
 function stod(o,s,d){const n=n_(o);n.stod={s,t:0,d:d||rnd(...RUSK.stodT),fr:0};s.av=o;o.a.rock=0;return true}
 const LYKT=["Du står jävligt stadigt ändå.","Du ska ha tack. Du är den enda som lyssnar.","Vi två. Vi håller ihop."],VAGG=["Jag vilar bara väggen.","Det är huset som lutar.","En minut. Två."];
 function stodTick(o,n,dt){const a=o.a,q=n.stod,s=q.s;q.t+=dt;if(!q.fr){a.tx=WX+s.X;a.ty=412+s.Z/KZ;a.sd=44;a.ry3=null;if(av(a,s.X,s.Z)<7||q.t>4){if(av(a,s.X,s.Z)>16){n.stod=null;klar(o);return true}q.fr=1;q.t=0}return true}
  a.tx=a.x;a.ty=a.y;a.ry3=s.ry;a.stodP=s.P;a.arm=a.arm2="stod";a.item=a.item2=null;a.hdx=.16+.1*brus(T*.5,o.rus.sd);if(!q.sa&&q.t>1.4){q.sa=1;if(Math.random()<.5)sag(o,pick(s.k==="lykta"?LYKT:VAGG))}
  if(q.t>q.d){n.stod=null;s.av=null;n.stT=T+rnd(26,60);klar(o);bar(o)}return true}
 const bar=o=>{if(o.i!==undefined&&o.a&&FOLK.L.includes(o))FOLK.bar(o)};
 /* ===== SNUBBLA OCH FALLA ===== */
 const SNUB=["Vem lade gatan där?","Jag såg den.","Det var meningen."],LIGG=["Marken är jätteskön.","Jag ligger här frivilligt.","Kan någon stänga av gatan?","Säg inget. Jag tänker."],UPP=["Så. Uppe. Ingen såg.","Jag hade kontroll hela tiden.","Var var jag?"],VAN=["Upp med dig. Vi går hem.","Så ja. En fot i taget.","Jag har dig. Tyvärr."];
 function snubbla(o){const n=n_(o);if(n.snub||n.ner>0||!o.a)return false;n.snub={t:0,d:rnd(.75,1.15),s:Math.random()<.5?-1:1,typ:Math.random()*3|0};const h=nara(X_(o.a),Z_(o.a));if(h>0)noise(.07,240,.3*h);return true}
 function fall(o,d){const a=o.a,n=n_(o);if(n.ner>0||!a||a.pos3)return false;const vx=(a.tx-a.x),vz=(a.ty-a.y)*KZ,l=Math.hypot(vx,vz)||1;n.F=NEM.fallplan(X_(a),Z_(a),Math.atan2(vx,vz),vx/l*60,vz/l*60,a);n.F.pre=.5;n.F.Tf*=1.3;n.ner=n.ner0=d||rnd(...NATK.ligg);n.hj=n.sa=0;n.snub=n.stod=null;a.stodP=null;a.rock=a.lean=0;cd.fall=T+n.ner+rnd(...RUSK.vila.fall);
  /* det han höll i hamnar på marken */if(a.item==="ol"){spill(o)}a.item=a.item2=null;a.ry3=n.F.ry;const h=nara(X_(a),Z_(a)),s_=n.F.pre+n.F.Tf*.95;if(h>0){tone(95,.22,"square",.1*h,40,s_);noise(.16,190,.5*h,s_)}BUSS.ut("NPC_FELL",{id:o.id,a});return true}
 function nerTick(o,n,dt){const a=o.a;n.ner-=dt;a.tx=a.x;a.ty=a.y;a.ry3=n.F.ry;n.F.X=X_(a);n.F.Z=Z_(a);NEM.fallpos(a,n.F,n.ner0-n.ner,n.ner,a.sp);if(!n.sa&&n.ner0-n.ner>1.6){n.sa=1;sag(o,pick(LIGG))}
  /* vännen intill hjälper till */const g=o.foljs&&o.foljs[0]||o.led;if(g&&g.a&&!g.han){if(o.led)o.led.vanta=.5;if(av(g.a,X_(a),Z_(a))<86&&n.ner>1.3&&!(g.nl&&g.nl.ner>0)){g.a.arm="offer";g.a.lean=.3;n.hT=(n.hT||0)+dt;if(!n.vs){n.vs=1;sag(g,pick(VAN))}if(n.hT>2.2){n.ner=1.3;n.hT=0}}else if(g.a.arm==="offer"){g.a.arm="down";g.a.lean=0}}
  if(n.ner<=0){NEM.fallslut(a);a.ry3=null;a.arm=a.arm2="down";n.vs=n.hT=0;if(g&&g.a){g.a.lean=0;bar(g)}klar(o);bar(o);n.snT=T+rnd(24,50);if(Math.random()<.35)sag(o,pick(UPP))}return true}
 /* ===== ILLAMÅENDET ===== [sort, X, Z, håll, hur gärna]. Toaletten sköts av puben (gaTill) */
 const STALL=[["korg",-126,-172,-1.57,2],["korg",KORG-50,-172,1.57,2],["korg",764,-812,2.1,2],["brunn",222,-385,-1.35,3],["grand",126,-452,-1.57,4],["grand",262,-196,3.14,4],["grand",1188,-420,1.57,4],["horn",-1080,-196,2.8,6],["horn",430,-538,2.8,6],["horn",1085,-538,2.8,6]],LANGT={korg:230,brunn:200,grand:300,kant:170,horn:170};
 function valjStalle(o){const a=o.a,X=X_(a),Z=Z_(a),L=[];if(!iP(X,Z))for(const s of[...STALL,...(Z>-215&&Z<-20?[["kant",cl(X,-1300,1450+OST),-152,0,5]]:[])]){const d=Math.hypot(s[1]-X,s[2]-Z);if(d<LANGT[s[0]]&&NEM.fri(s[1],s[2],10)&&!(!P.in&&Math.hypot(P.x-WX-s[1],Z0(P.y)-s[2])<26)&&!(Math.abs(s[1])<LA.x1+20&&s[2]>-150&&s[2]<90))L.push([s[4]*70+d,s])}
  L.sort((p,q)=>p[0]-q[0]);for(const[,s]of L.slice(0,4)){const v=NEM.hitta({X,Z},{X:s[1],Z:s[2]});if(v.length===1&&!NEM.sikt({X,Z},{X:s[1],Z:s[2]}))continue;let l=0,q={X,Z};for(const w of v){l+=Math.hypot(w.X-q.X,w.Z-q.Z);q=w}if(l<LANGT[s[0]]*1.5)return{typ:s[0],s:[s[1],s[2],s[3]],v}}
  /* det hann inte bli någonstans */let ry=a.ry3??Math.atan2(a.tx-a.x,(a.ty-a.y)*KZ)??0;for(const d of[0,.8,-.8,1.6,-1.6,2.6]){const u=ry+d;if(NEM.fri(X+Math.sin(u)*34,Z+Math.cos(u)*30,8)&&!(Math.abs(X+Math.sin(u)*34)<LA.x1+10&&Z>-20&&Z<70)){ry=u;break}}return{typ:"nod",s:[X,Z,ry],v:[]}}
 const VARN=[["Vänta lite...","Vadå?","Jag ska bara..."],["Stanna. Stanna.","Vad är det?","Inget. Snart."],["Jag mår jättebra.","Säkert?","Nej."]],ILLA=["Inte skorna. Inte skorna.","Det var nog korven. Det var inte korven.","Ingen såg det där.","Så. Nu tar vi en till. Nej."];
 function borjaSpy(o,s){const n=n_(o),a=o.a;if(n.vom||!a||n.ner>0||a.pos3)return false;const q=s?{typ:"valt",s,v:[]}:valjStalle(o);n.vom={...q,t:0,g:0,vag:q.v.length?q.v.slice():[{X:q.s[0],Z:q.s[1]}]};n.stod=n.snub=null;a.stodP=null;a.rock=a.lean=0;o.rus.nu=4;spyN++;cd.spy=T+rnd(...RUSK.vila.spy)+12;const g=o.foljs&&o.foljs[0]||o.led||o.rus&&PUB.folk.find(f=>f.nl&&f.nl.led===o),L=pick(VARN);sag(o,L[0]);if(g&&g.a)run((function*(){yield 1.2;if(n.vom)sag(g,L[1]);yield 1.3;if(n.vom&&o.a)sag(o,L[2],{han:1})})()).amb=1;return true}
 /* går dit, vänder sig, böjer sig fram, det kommer, blir stående, rätar på sig */
 function spyTick(o,n,dt){const a=o.a,q=n.vom,[X,Z,ry]=q.s;q.t+=dt;if(o.led)o.led.vanta=.6;a.item=a.item2=null;
  if(!q.fr){a.arm="mun";a.arm2="belly";a.lean=.16;a.ry3=null;const w=q.vag[0]||{X,Z};a.tx=WX+w.X;a.ty=412+w.Z/KZ;a.sd=q.t<.5?20:112;if(av(a,w.X,w.Z)<(q.vag.length>1?16:9))q.vag.shift();if(!q.vag.length){q.fr=1;q.t=0}else if(q.t>9){q.s=[X_(a),Z_(a),Math.atan2(a.tx-a.x,(a.ty-a.y)*KZ)];q.typ="nod";q.fr=1;q.t=0}return true}
  a.tx=a.x;a.ty=a.y;a.ry3=ry;const t=q.t,st=u=>{const s=t-u;return s>0&&s<.75?Math.sin(s/.75*HV_):0},s=Math.max(st(1.2),st(2.5)*.8,st(3.6)*.45);a.arm=t<.6?"mun":"kna_";a.arm2=t<.4?"belly":"kna_";a.lean=.62*cl(t/1.1,0,1)*(1-cl((t-5.2)/1.2,0,1))+s*.13;a.hdx=.12+s*.16;a.kna=0;a.mood="ledsen";
  /* droppar, få och små, från munnen ner på marken */if(s>.25&&(q.d=(q.d||0)-dt)<0){q.d=.045;stank(o,ry)}
  if(q.g<3&&t>[1.35,2.65,3.75][q.g]){if(!/wc|korg/.test(q.typ)){if(!q.g)q.f=flack(X_(a)+Math.sin(ry)*38,Z_(a)+Math.cos(ry)*32,{npc:o.id,grad:q.typ==="brunn"?1:2,liten:q.typ==="brunn"});else if(q.f)q.f.s=Math.min(q.f.max,q.f.s+.13)}q.g++;const h=nara(X_(a),Z_(a));if(h>0)ulk(h);if(q.g===1){BUSS.ut("NPC_SICK",{id:o.id,a,typ:q.typ});if(FOLK.tittare&&h>0)FOLK.tittare(X_(a),Z_(a),.25,["Usch.","Ja, då går vi här i stället."],{k:"spy"})}}
  if(t>6.6){n.vom=null;const r=o.rus;r.nu=0;r.ill=.16;r.ig=RUSK.ater;r.kans*=.6;a.mood=null;n.hj=0;klar(o);bar(o);sag(o,pick(ILLA));/* hämtar sig: helst mot något */const sp=stodVid(X_(a),Z_(a),80);if(sp&&!(o.mal==="plats"))stod(o,sp,rnd(5,8))}return true}
 /* dropparna: en fast mängd, återanvänds */const DR=Array.from({length:28},()=>({t:0}));
 function stank(o,ry,f=0){const a=o.a,d=DR.find(d=>d.t<=0);if(!d)return;const h=markH(X_(a),Z_(a)),l=(a.sp.sc||1);d.t=.55;d.f=f;d.x=X_(a)+Math.sin(ry)*30*l+rnd(-1.5,1.5);d.z=Z_(a)+Math.cos(ry)*27*l+rnd(-1.5,1.5);d.y=h+(f?62:86)*l;d.g=h+1;d.vx=Math.sin(ry)*rnd(8,26);d.vz=Math.cos(ry)*rnd(8,22);d.vy=rnd(-18,8);d.r=rnd(.7,1.9)}
 function dropTick(dt){for(const d of DR)if(d.t>0){d.t-=dt;d.vy-=420*dt;d.x+=d.vx*dt;d.y+=d.vy*dt;d.z+=d.vz*dt;if(d.y<d.g)d.t=0}}
 /* ett tappat glas: skräll och en liten blöt fläck. Ingen avgift, det är öl */
 function spill(o){const a=o.a;for(let i=0;i<9;i++)stank(o,(a.ry3||0)+rnd(-.6,.6),1);const h=nara(X_(a),Z_(a));if(h>0||PUB.inne(P)){noise(.18,3600,.22*Math.max(h,.3));tone(2100,.12,"sine",.04)}if(a.item==="ol")a.item=null;if(o.rus)o.rus.glas=null;/* det som inte dracks räknas inte */flack(X_(a)+14,Z_(a)+16,{npc:o.id,typ:"ol",grad:0,liten:1})}
 /* ===== FLÄCKARNA ===== en post per händelse */
 const RNG=()=>520,iP=(X,Z)=>PUB.inne({x:WX+X,y:412+Z/KZ}),ytan=(X,Z)=>iP(X,Z)?"inne":GRAND.some(g=>X+WX>g[0]&&X+WX<g[1])&&Z<-160?"grand":Z<-142&&Z>-236?"trottoar":"gata";
 function flack(X,Z,o={}){const y=ytan(X,Z),near_=y!=="inne"&&Math.abs(X)<RNG()&&Z>-240,s={X,Z,s:o.liten?.2:.35,max:o.liten?.34:.66,t:0,r:Math.random()*6.28,id:"F"+S.night+"-"+(++nr),npc:o.npc??null,typ:o.typ||"spy",yta:y,tid:G.time,grad:o.grad??2,yta2:o.liten?14:30,stad:"NY",ansvar:y==="inne"?"PUB":near_?"ROFFE":"KOMMUN",kent:near_&&o.typ!=="ol",vader:y!=="inne",slut:0,sedd:0};
  G.spy.push(s);while(G.spy.length>RUSK.flackar){const i=G.spy.findIndex(q=>q!==P.tvattK);G.spy.splice(Math.max(0,i),1)}BUSS.ut("CONTAMINATION",{id:s.id,yta:y});return s}
 function flackTick(dt){for(const s of G.spy){s.t+=dt;/* regnet når bara det som ligger ute */const reg=s.vader&&VAD.nu.regn>.2,liv=s.typ==="ol"?.4:1;if(s.vader&&s.t>(reg?RUSK.regnTar:RUSK.torkar)*liv||s.typ==="ol"&&s.t>70)s.s-=dt*.03;if(s.stad==="STADAS"&&s.av)s.s-=dt*.16;
   /* inne tar personalen hand om det */if(s.yta==="inne"&&!s.av&&s.t>9){const M=PUB.F.micke;if(PUB.oppet()&&M&&M.a&&!M.hem&&!M.jobb&&!NL.br){M.jobb="mopp";M.fl=s;const m=PUB.F.maggan;if(m&&m.a&&PUB.inne(P))say(m.a,pick(["Micke. Moppen.","Micke! Hink och mopp. Igen."]),{d:2.6})}else if(s.t>80)s.s=0}}
  if(G.spy.some(s=>s.s<=.05))G.spy=G.spy.filter(s=>s.s>.05)}
 /* går runt den i stället för rakt över: svarar med en punkt vid sidan */
 function runt(X,Z,w){for(const s of G.spy||[]){if(s.typ==="ol"||s.yta==="inne")continue;const dx=w.X-X,dz=w.Z-Z,l=Math.hypot(dx,dz);if(l<20)continue;const u=((s.X-X)*dx+(s.Z-Z)*dz)/l;if(u<14||u>84||u>l)continue;const v=((s.X-X)*dz-(s.Z-Z)*dx)/l;if(Math.abs(v)>25)continue;for(const k of[v>0?-1:1,v>0?1:-1]){const x=s.X+dz/l*40*k,z=s.Z-dx/l*40*k;if(NEM.fri(x,z,12))return{X:x,Z:z,s}}}return null}
 /* luckan: folk drar sig för att ställa sig bredvid */const vidVagn=()=>(G.spy||[]).filter(s=>s.typ!=="ol"&&s.yta!=="inne"&&Math.abs(s.X)<330&&s.Z>-150&&s.Z<230).length;
 /* ===== ROFFE STÄDAR ===== spolar nära tunnan, annars blöta ner och sopa. P.tvatt: {s, t, d, k} */
 function flackE(){const X=P.x-WX,Z=Z0(P.y),s=(G.spy||[]).filter(s=>s.stad!=="STADAS").sort((a,b)=>Math.hypot(a.X-X,a.Z-Z)-Math.hypot(b.X-X,b.Z-Z))[0];if(!s||Math.hypot(s.X-X,s.Z-Z)>50||P.tvatt)return null;
  if(s.yta==="inne")return s.bett?null:{n:"Hämta rengöring",f(){s.bett=1;s.t=Math.max(s.t,9.1);roffe("Maggan. Har du en mopp?")}};
  const o=alla().find(o=>o.a&&!PUB.inne(o.a)&&!(o.nl&&(o.nl.vom||o.nl.ner>0))&&!o.a.mov&&av(o.a,s.X,s.Z)<42);if(o&&!s.flytt)return{n:"Be personen flytta på sig",f(){s.flytt=1;roffe(pick(["Ett steg åt sidan, tack.","Flytta dig. Jag ska städa."]));if(o.nl&&o.nl.stod){o.nl.stod.t=99}else if(o.i!==undefined&&!o.han){FOLK.lamna(o);FOLK.nasta(o)}}};
  const vatten=Math.hypot(s.X-TUNNA.X,s.Z-TUNNA.Z)<330||VAD.nu.regn>.35,k=s.stad==="BLOT"?"sopa":vatten?"spola":"blota";
  return{n:{spola:s.typ==="ol"?"Torka upp ölen":"Spola av",blota:"Blöt ner området",sopa:"Städa upp"}[k],f(){P.tvatt={s,t:0,d:RUSK.stad[k],k};P.mov=false;P.goal=null;if(k==="sopa"){noise(.32,1800,.24);noise(.3,1500,.2,.6)}else{noise(1.1,1900,.22);noise(.8,700,.16,.3)}}}}
 function tvattTick(dt){const q=P.tvatt;if(!q)return;if(P.in||P.lock||G.slakt||P.beast>0||P.fall>0||P.mag||!G.spy.includes(q.s)){P.tvatt=null;return}q.t+=dt;P.mov=false;if(q.k!=="blota")q.s.s=Math.max(.06,q.s.s-dt*.3);if(q.t<q.d)return;P.tvatt=null;const s=q.s;if(q.k==="blota"){s.stad="BLOT";return}
  G.spy.splice(G.spy.indexOf(s),1);s.stad="KLAR";BUSS.ut("CONTAMINATION_CLEANED",{id:s.id,av:"roffe"});if(s.typ!=="ol"){if(s.ansvar==="ROFFE")S.rep++;roffe(pick(["Borta. Det har aldrig hänt.","Tio års erfarenhet av sås. Det här är samma sak.","Någon måste. Det är alltid jag."]))}}
 const tvattPose=()=>{const q=P.tvatt;if(!q)return null;const k=q.k==="blota"||q.k==="spola"&&q.t<.7;return{ry:Math.atan2(q.s.X-(P.x-WX),q.s.Z-Z0(P.y)),arm:"hold",arm2:"hold",item:k?"vhink":"kvast",lean:k?.34:.22,twist:k?.25*Math.sin(q.t*4):Math.sin(q.t*9)*.4}};
 /* ===== ATT BÄRA VARANDRA ===== de går tätt, i den fullas takt. Den friskas hand ligger på den andras bortre axel */
 function stotta(g,o){if(!g.a||!o.a||g.a===o.a)return false;const d=av(g.a,X_(o.a),Z_(o.a));if(d>58||d<14)return false;const h=markH(X_(o.a),Z_(o.a)),dx=(X_(o.a)-X_(g.a))/d,dz=(Z_(o.a)-Z_(g.a))/d,l=o.a.sp.sc||1,l2=g.a.sp.sc||1;g.a.stodP=[X_(o.a)-dx*2,h+101*l,Z_(o.a)-dz*2-3];o.a.stodP=[X_(g.a)-dx*-4,h+103*l2,Z_(g.a)+dz*4];
  if(!g.a.item2&&!g.a.item){g.a.arm=g.a.arm2="stod"}if(!o.a.item&&!o.a.item2){o.a.arm=o.a.arm2="stod"}o.nl.bars=g.a.nu_=T;return true}
 /* ===== DEN SOM BEHÖVER HJÄLP ===== högsta steget är inget skämt: någon stannar, och personen får hjälp hem */
 function assist(o){const n=n_(o);if(n.assist||!o.a||o.a.pos3)return false;n.assist={t:0,fas:0};n.stod=n.snub=null;cd.hjalp=T+rnd(...RUSK.vila.hjalp);return true}
 function assistTick(o,n,dt){const a=o.a,q=n.assist;q.t+=dt;a.tx=a.x;a.ty=a.y;a.item=a.item2=null;a.stodP=null;const u=cl(q.t/1.2,0,1)*(1-cl((q.ut||0)/1.4,0,1));a.golv=u*u*(3-2*u);a.arm=a.arm2="belly";a.hdx=.3*u;a.sover=q.t%7>1.6&&u>.5?1:0;a.lean=-.05*u;a.ry3=a.ry3??a.dir*.4;
  if(!q.g&&q.t>2.4&&!q.sokt){q.sokt=1;const g=o.foljs&&o.foljs[0]||o.led||FOLK.L.filter(p=>p.a&&p!==o&&!p.han&&!p.led&&!p.foljs&&p.typ==="gast"&&!p.nu?.sitt&&p.rus&&p.rus.v<.4&&av(p.a,X_(a),Z_(a))<620).sort((p,r)=>av(p.a,X_(a),Z_(a))-av(r.a,X_(a),Z_(a)))[0];if(g){q.g=g;if(g.i!==undefined&&!g.han){g.han=q;FOLK.uppdrag(g,{k:"hjälper",X:X_(a)+38,Z:Z_(a)+10,t:1e9,sd:1.3})}}}
  const g=q.g;if(g&&(!g.a||g.han&&g.han!==q))q.g=null;else if(g&&av(g.a,X_(a),Z_(a))<54){g.a.ry3=Math.atan2(X_(a)-X_(g.a),Z_(a)-Z_(g.a));if(!q.sa){q.sa=1;q.v=0;sag(g,pick(["Hallå? Hör du mig?","Hej. Sitt kvar. Jag ringer."]),{han:1});g.a.arm="offer";g.a.lean=.3}q.v+=dt;if(q.v>3&&!q.r){q.r=1;g.a.arm="ear";g.a.item="phone";g.a.lean=0;sag(g,"Det är en person här som behöver skjuts hem.",{han:1})}}
  if((q.t>(q.ring?12:26)||q.v>9)&&!q.ut)q.ut=.01;if(q.ut){q.ut+=dt;if(q.ut>1.5){n.assist=null;a.golv=0;a.sover=0;a.hdx=0;o.rus.nek=1;klar(o);if(g){g.han=null;g.a&&(g.a.item=null)}if(FOLK.L.includes(o)){if(g&&FOLK.L.includes(g)&&!g.led&&!g.foljs&&!o.led&&!o.foljs){FOLK.lamna(g);g.led=o;g.sida=1;o.foljs=[g];o.eskort=1;FOLK.folj(g)}FOLK.lamna(o);FOLK.hem(o)}else if(o.mal!==undefined)PUB.v.hemUte(o)}}return true}
 const slappA=q=>{if(q&&q.g&&q.g.han===q){q.g.han=null;if(q.g.a)q.g.a.item=null}};
 /* ===== VARJE PERSON, VARJE BILDRUTA ===== gar: är till fots ute. Svarar sant när ingen annan ska röra figuren */
 function steg(o,dt,gar){const r=o.rus,a=o.a;if(!r)return false;tid(r,dt);if(!a){if(o.nl&&(o.nl.ner>0||o.nl.vom||o.nl.stod||o.nl.assist)){slappA(o.nl.assist);o.nl.ner=0;o.nl.vom=o.nl.stod=o.nl.assist=o.nl.snub=null;r.nu=0}return false}
  const n=n_(o),k=gang(r.v);a.rus=a.sitt?k*.5:k;if(n.bars&&T-n.bars>.25){n.bars=0;if(a.arm==="stod"){a.arm=a.arm2="down";a.stodP=null}}if(a.nu_&&T-a.nu_>.25){a.nu_=0;if(a.arm==="stod"){a.arm=a.arm2="down";a.stodP=null;bar(o)}}
  if(n.ner>0)return nerTick(o,n,dt);if(n.assist)return assistTick(o,n,dt);if(n.vom)return spyTick(o,n,dt);if(n.stod)return stodTick(o,n,dt);
  if(n.snub){const q=n.snub;q.t+=dt;const u=q.t/q.d,s=Math.sin(cl(u*1.6,0,1)*HV_);a.lean=(q.typ===1?-.2:.42)*s;a.rock=q.s*.16*s;a.hdx=.2*s;if(u>1){n.snub=null;a.lean=a.rock=a.hdx=0;n.snT=T+rnd(12,30);if(!o.han&&Math.random()<(n.fall||0)&&kan("fall")&&fall(o))return true;if(Math.random()<.28)sag(o,pick(SNUB));if(Math.random()<.5&&k>.5){const s=stodVid(X_(a),Z_(a),70);if(s&&kan("stod")&&!o.led&&!(o.mal==="vagn"))return stod(o,s)}}}
  if(!gar||o.han||P.sp.dog)return false;const vag_=o.mal==="vagn"||o.nu&&o.nu.k==="till luckan";
  /* går inte rakt: glider åt sidan i ojämn takt */if(k>.06&&a.mov){const dx=a.tx-a.x,dz=(a.ty-a.y)*KZ,l=Math.hypot(dx,dz);if(l>44){const s=brus(T*.55,r.sd)*44*k*dt,X=X_(a)-dz/l*s,Z=Z_(a)+dx/l*s;if(NEM.fri(X,Z,13)){a.x=WX+X;a.y=412+Z/KZ}}}
  if(vag_||o.radd)return false;
  /* bråttom: en i taget i hela stan */const il=illa(r);if(il>=3&&il<4&&kan("spy")&&spyN<RUSK.spyNatt&&!viktigt()){return borjaSpy(o)}if(il>=2&&il<4&&a.arm==="down"&&!a.item){a.arm="mun";n.mun=1}else if(n.mun&&il<2){n.mun=0;if(a.arm==="mun")a.arm="down"}
  if(steg_(r.v)===5&&kan("hjalp")&&!o.eskort&&!viktigt()&&(!o.mal||!PUB.folk.some(g=>g.nl&&g.nl.led===o)))return assist(o);
  if(k>.22&&!n.snub&&!(n.snT>T)&&Math.random()<RUSK.snubbel*k*k*dt*(o.nl.bars?.2:1)&&kan("snubbel")){n.fall=RUSK.fall*k*(n.bars?0:1);snubbla(o)}
  if(k>.42&&!(n.stT>T)&&!o.led&&!n.bars&&kan("stod")&&Math.random()<dt*1.4){const s=stodVid(X_(a),Z_(a),46);if(s){n.stT=T+rnd(20,44);if(Math.random()<.45)return stod(o,s)}}
  return false}
 const viktigt=()=>FOLK.viktigt()||G.hell>0||!!G.slakt||!!P.sp.dog;
 /* så fort man går: långsammare, och ojämnt */const fart=o=>{if(!o.rus)return 1;const k=gang(o.rus.v);return k<.03?1:(1-.36*k)*(1+.3*k*brus(T*.9,o.rus.sd+7))*(o.nl&&o.nl.snub?1.25:1)};
 /* ===== PUBEN: glasen ===== */
 function dricker(f,dt){if(f.id==="lasse"&&LASSE.nykter())return;const a=f.a,r=f.rus,n=n_(f),p=f.plats;if(!a||f.mal!=="plats"||!p||f.vag.length||f.res||p.sitt&&!(f.sit>=1)||/TOILET|ALLEY/.test(p.kat)){r.glas=null;return}
  if(a.item==="ol"){if(!r.glas)r.glas={u:0,d:rnd(...RUSK.glasTid)};r.glas.u+=dt/r.glas.d;if(r.glas.u>=1){r.glas=null;drick(r);BUSS.ut("DRINK_CONSUMED",{id:f.id});a.item=null;a.arm=p.sitt?"belly":"down";a.arm2="belly";a.hdx=0;n.nyT=rnd(...RUSK.nytt)}}
  else{r.glas=null;if(n.nyT==null)n.nyT=rnd(...RUSK.nytt)*(p.inne?1:2.5);if(!n.dans&&(n.nyT-=dt)<0){n.nyT=null;if(PUB.oppet())bestall(f)}}}
 const NEJ=[["Nu räcker det för dig.","Jag har bara tagit två.","Du har beställt av mig i fyra timmar."],["Du får ett glas vatten.","Är det starkt?","Det är blött."],["Inte en till.","Fråga honom bredvid. Jag är nykter.","Det står ingen bredvid dig."]];
 function samtal(L){run((function*(){for(const[a,s,o]of L){if(!a||a!==P&&(!G.actors.includes(a)||a.gone&&!a.gone0))return;yield say(a,s,{d:cl(1.3+s.length*.055,1.8,4),...o})+.25}})()).amb=1}
 function bestall(f){const r=f.rus,n=f.nl,M=PUB.F.maggan;if(r.nek||r.v+r.p>=RUSK.nekar){if(!r.nek){r.nek=1;BUSS.ut("SERVICE_REFUSED",{id:f.id});if(PUB.inne(P)&&M&&M.a&&!M.a.sayT&&!G.ask){const q=pick(NEJ);samtal([[M.a,q[0]],[f.a,q[1]],[M.a,q[2]]])}/* en vän får veta, eller Micke */const g=PUB.folk.find(g=>g!==f&&g.grupp===f.grupp&&g.a&&g.mal==="plats");if(g)g.nl.vet=f.id}f.t=Math.min(f.t,rnd(12,30));n.nyT=60;return false}f.a.item="ol";f.a.arm="hold";return true}
 /* ===== DANSEN ===== sex sätt, ingen dansar likadant, och de slutar när man tittar för länge */
 const DANS=["axlar","pekar","saker","harmar","taktlos","glas","pump","disco","klapp","crawl"];
 const DARM={pump:"d_pump",disco:"d_disco",klapp:"klapp",crawl:"d_swim"};
 function borjaDans(f,stil,golv){const n=n_(f);if(!f.a||f.a.sitt||f.a.pos3)return false;n.dans={t:0,d:golv?999:rnd(9,16),s:stil??(Math.random()*DANS.length|0),f:rnd(.9,1.1),golv:golv?1:0};/* dansar någon byter musiken också. Inte varje gång: de lugna låtarna ska hinna höras */if(!golv&&PUB.oppet()&&f.a&&PUB.inne(f.a)&&!PUBL.pa()&&T>(borjaDans.v||0)){borjaDans.v=T+110;PUBL.starta(26)}return true}
 function dansTick(f,dt){const a=f.a,n=f.nl,q=n.dans,k=RM?.35:1;q.t+=dt;a.tx=a.x;a.ty=a.y;if(q.golv){/* på dansgolvet: så länge låten går, och ny stil ibland */if(!PUBL.pa()){q.d=0;f.t=rnd(1,4)}else if(q.t>(q.by||0)){q.by=q.t+rnd(6,11);q.s=Math.random()*DANS.length|0}}const s=DANS[q.s],B=(PUBL.pa()?PUBL.takt():T*1.87)*(s==="taktlos"?.8+.35*brus(T*.4,f.rus.sd):PUBL.pa()?1:q.f),w=Math.sin(B*HV_),glas=a.item==="ol";a.B=B;
  /* någon tittar */if(!q.golv&&!(P.dans>0)&&!P.in&&!q.sedd&&q.t>3&&av(a,P.x-WX,Z0(P.y))<92&&Math.random()<dt*.5){q.sedd=1;q.d=q.t+1.1;sag(f,pick(["Vad?","Jag stretchade.","Ingen musik här. Inget att se."]))}
  if(q.sedd){a.twist=a.rock=a.dy=0;a.arm=glas?"hold":"down";a.arm2="down"}else{a.twist=w*(s==="saker"?.34:.18)*k;a.rock=w*(s==="axlar"?.1:.07)*k;a.dy=Math.abs(w)*(s==="saker"?5:2.4)*k;a.hdx=Math.cos(B*HV_*2)*.09*k;const u=(B/4|0)%2;a.arm=glas?"hold":s==="pekar"?u?"peka":"point":s==="saker"?u?"cheer":"hips":s==="harmar"?["cheer","shrug","hips"][(B/5|0)%3]:s==="taktlos"?"shrug":DARM[s]||"belly";a.arm2=DARM[s]||(s==="saker"?u?"hips":"cheer":s==="taktlos"?u?"shrug":"down":s==="axlar"?"belly":"down");if(glas&&DARM[s])a.arm="hold";if(q.golv)a.dy*=1.5;a.mood="glad"}
  if(s==="taktlos"&&!q.sn&&q.t>4){q.sn=1;snubbla(f)}if(glas&&s!=="axlar"&&!q.sp&&q.t>5&&Math.random()<dt*.05){q.sp=1;spill(f)}
  if(q.t>q.d){n.dans=null;n.daT=T+rnd(40,90);a.twist=a.rock=a.dy=a.hdx=0;a.mood=null;a.arm=glas?"hold":"hips";a.arm2="belly"}return true}
 /* ===== KUNDEN ===== samma del följer med från puben eller gatan till luckan. Andra får den efter sin personlighet. psy.ber hålls lika */
 /* ju senare det blir, desto fler av dem som kommer till luckan har druckit: ungefär var fjärde vid elva, hälften efter ett. De är aldrig så fulla att de behöver hjälp för det, och de blir inte argare. Hälften har något kvar i handen */
 const KVF=[[21.5,.05],[22.5,.15],[23.5,.26],[25,.4],[30,.42]];
 function kvall(c){if(iDag()||iSkog()||iKB()||G.final||window.TEST&&!window.KOMPTEST)return;const t=FOLK.tid();let i=0;while(i<KVF.length-2&&t>KVF[i+1][0])i++;const u=cl((t-KVF[i][0])/(KVF[i+1][0]-KVF[i][0]),0,1),h=(KVF[i][1]+(KVF[i+1][1]-KVF[i][1])*u)*(/fredag|lördag/i.test(veckodag(S.night))?1.25:1);const F=c.sp.full;if(F){if(!iDag())c.rd.v=Math.max(c.rd.v,F*rnd(.9,1.12))}else if(c.rd.v<.36&&Math.random()<h)c.rd.v=.37+Math.pow(Math.random(),1.3)*.36;if(steg_(c.rd.v)>=2&&!c.item2&&Math.random()<.5){c.item2=pick(["burk","burk","ol"]);c.arm2="hold"}}
 function koppla(c,o){const p=c.psy;c.rd=o&&o.rus||ny(cl((p&&p.ber||0)/100,0,.9)*(p&&p.a==="full"?1:.7));kvall(c);if(p)p.ber=o?Math.round(c.rd.v*100):p.ber;c.rus=gang(c.rd.v);if(steg_(c.rd.v)===5&&p)p.agg=0;return c}
 /* ===== SÖMNEN ===== */
 const sover=o=>{const r=o.rus;return!!r&&r.v>.42&&r.tr>.62&&steg_(r.v)<5};
 /* ===== SPARA ===== bara det som behövs: nivå, det på väg, magen, nekad */
 const rad=r=>[+r.v.toFixed(3),+r.p.toFixed(3),+r.ill.toFixed(2),r.nek?1:0,r.n],las=(r,q)=>{if(!r||!Array.isArray(q)||!q.every(Number.isFinite))return;r.v=cl(q[0],0,1);r.p=cl(q[1],0,.6);r.ill=cl(q[2],0,1);r.nek=q[3]?1:0;r.n=q[4]|0};let vantar=null;
 const ut=()=>({R:rad(ROF),pub:Object.fromEntries(PUB.folk.filter(f=>f.rus).map(f=>[f.id,rad(f.rus)])),folk:FOLK.L.filter(p=>p.i>=0&&p.rus&&p.rus.v>.1).slice(0,40).map(p=>[p.i,...rad(p.rus)]),spy:(G.spy||[]).map(s=>[s.X|0,s.Z|0,+s.s.toFixed(2),s.t|0,s.typ,s.id,s.tid|0,s.stad==="BLOT"?1:0,s.npc]),n:spyN,ex:ROFFE_RUS.ut(),ku:RUSKU.ut(),lv:RUSLIV.ut()});
 function in_(d){if(!d||typeof d!=="object")return;las(ROF,d.R);vantar=d;spyN=d.n|0;for(const q of Array.isArray(d.folk)?d.folk:[]){const p=q[0]>=0&&q[0]<FOLKT.antal?FOLK.person(q[0]):null;if(!p)continue;p.rusN=S.night;p.rus=ny();las(p.rus,q.slice(1))}G.spy=[];for(const q of Array.isArray(d.spy)?d.spy:[]){if(!Number.isFinite(q[0]+q[1]+q[2]))continue;const s=flack(q[0],q[1],{typ:q[4]==="ol"?"ol":"spy",npc:q[8]});s.s=cl(q[2],.1,.7);s.t=+q[3]||0;s.id=String(q[5]);s.tid=+q[6]||G.time;if(q[7])s.stad="BLOT"}ROFFE_RUS.in_(d.ex);RUSKU.in_(d.ku);RUSLIV.in_(d.lv);for(const f of PUB.folk)atergast(f)}
 const atergast=f=>{const q=vantar&&vantar.pub&&vantar.pub[f.id];if(q&&f.rus){las(f.rus,q);delete vantar.pub[f.id]}};
 function reset(){RUSKU.reset();cd={};spyN=0;vantar=null;G.spy=[];P.tvatt=null;for(const d of DR)d.t=0;for(const s of ST_||[])s.av=null;Object.assign(ROF,ny(0,{kans:rnd(.4,1),tal:1,nek:0,nu:0}));for(const p of FOLK.alla())if(p){p.nl=null;if(p.rusN!==S.night)p.rus=null}}
 /* Roffes egen del. Skild från alla andras */const ROF=ny(0,{tal:1});Object.defineProperty(G,"full",{get:()=>ROF.v,set:v=>{ROF.v=cl(+v||0,0,1);if(!ROF.v)ROF.p=0},enumerable:true,configurable:true});
 function tick(dt){if(!G.spy)G.spy=[];flackTick(dt);dropTick(dt);tvattTick(dt);
  /* de som passerar rynkar på näsan ibland */if((ogT-=dt)<0){ogT=rnd(5,11);const s=(G.spy||[]).find(s=>s.typ!=="ol"&&s.yta!=="inne"),p=s&&FOLK.L.find(p=>p.a&&!p.han&&!p.nu?.sitt&&p.st==="ga"&&av(p.a,s.X,s.Z)<95&&p.id!==s.npc);if(p&&p.sagt!==s.id){p.sagt=s.id;FOLK.sag(p,pick(["Usch.","Nej, vi går på andra sidan.","Det där var någons kväll."]))}}}
 return{ny,bro,steg_,lage,illa,gang,har,drick,tid,folk,urPub,kan,alla,antal,sag,snubbla,fall,stod,stodVid,stallen,stodOk,borjaSpy,valjStalle,STALL,flack,runt,vidVagn,flackE,tvattPose,stotta,assist,steg,fart,dricker,bestall,borjaDans,dansTick,DANS,sover,spill,stank,DR,ut,in_,atergast,reset,tick,samtal,ulk,klar,koppla,viktigt,get R(){return ROF},get spyN(){return spyN},cdNoll(){cd={};spyN=0},namn}})();
