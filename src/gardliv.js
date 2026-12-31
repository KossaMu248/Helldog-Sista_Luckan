/* ===== DET MAN GÖR PÅ GÅRDEN: fiska, sitta vid elden, basta och gräva potatis =====
   P.gor är det Roffe håller på med: k vad (fiska, eld, bastu, grav, salj), fas var i det han är, t sekunder i fasen. GOR.start() börjar, GOR.tick() driver, GOR.nara() är vad E gör
   under tiden, GOR.pose() kroppen. GARDLIVG() bygger spöet, flötet, fångsten, bastudörren, ångan, blasten, spaden och hinken. Sakerna läggs efter var händerna faktiskt är, varje bild.
   Klockan och kön går som vanligt under tiden. Blir Roffe avbruten (polis, fall, hund) släpper han allt direkt */
const LIVT={vanta:[3.5,9],napp:[1.05,1.35],abborrar:5,eld:4,bastu:4.5,het:.9,varna:12,nog:16,ut:26,botten:14,PLANTOR:[[-1030,550],[-1000,660],[-930,704],[-840,572],[-820,682],[-775,616]]};
let LIV=null;
const GOR=(()=>{
 const X_=()=>P.x-WX,Z_=()=>Z0(P.y),satt=(X,Z)=>{P.x=WX+X;P.y=412+Z/KZ},fas=(f,q=P.gor)=>{q.fas=f;q.t=0},mj=u=>{u=cl(u,0,1);return u*u*(3-2*u)},
  touch=()=>document.body.classList.contains("touch"),styr=()=>K.left||K.right||K.up||K.down||K.ax||K.ay,plask=(v=.3)=>{noise(.22,900,v);noise(.14,2200,v*.4,.05)};
 /* går rakt mot en punkt, sant när han är framme */
 const ga=(p,dt,v=110)=>{const dx=p[0]-X_(),dz=p[1]-Z_(),l=Math.hypot(dx,dz);if(l<2){P.mov=false;return true}const s=Math.min(l,v*dt);satt(X_()+dx/l*s,Z_()+dz/l*s);P.mov=true;P.ph+=dt*12;return false};
 function start(k,o={}){if(P.gor||P.in||P.lock||P.beast>0)return false;P.gor=Object.assign({k,t:0,fas:"ga",fr:[X_(),Z_()]},o);P.mov=false;for(const q in K)K[q]=false;if(P.item==="ol")P.item=null;return true}
 function slut(ut){const q=P.gor;if(!q)return;P.gor=null;P.dold=0;P.mov=false;if(ut&&q.ut&&!P.in)satt(...q.ut)}
 const planta=(X,Z)=>{const D=S.dag.grav||[];let b=null,m=42;LIVT.PLANTOR.forEach((p,i)=>{if(D.includes(i))return;const d=Math.hypot(X-p[0],Z-p[1]);if(d<m){m=d;b=i}});return b};
 const FLOT=()=>[SYD.brygga.X-62,1074];
 /* vad som sitter på kroken avgörs när det nappar */
 function fangst(){const D=S.dag,r=Math.random();if(r<.5&&(D.fisk||0)<LIVT.abborrar)return"abborre";if(r<.7)return"stovel";if(r<.8&&!(D.flaska>1))return"flaska";return"mort"}
 function fick(s){const D=S.dag;if(s==="abborre"){const n=Math.round(rnd(15,45));D.fisk=(D.fisk||0)+1;bokfor("ovrigt",n);kassa();pat(12);P.glad=2;tone(880,.1,"triangle",.08);tone(1320,.16,"triangle",.06,undefined,.09);toast(`En abborre. Arne betalar ${n} kr för den.`);roffe(pick(["Han kämpade emot. Respekt.","Titta. Middag med ögon.","Där satt den. Inga frågor, ingen sås."]))}
  else if(s==="stovel"){pat(4);toast("En stövel. Vänster.");roffe(pick(["Den är min storlek. Oroande.","Var är resten av honom?","Den har bättre grepp än mina."]))}
  else if(s==="flaska"){D.flaska=(D.flaska||0)+1;const k=pick(["ketchup","senap"]);S.sas[k][1]++;kassa();pat(8);toast(`En oöppnad flaska ${k}. Du ställer inga frågor.`);roffe("Sjön förstår mig.")}
  else{pat(8);toast("En mört. För liten. Den får simma hem.");roffe(pick(["Väx till dig. Kom tillbaka arg.","För liten. Precis som dricksen."]))}}
 const T_={fiska(q,dt){const B=SYD.brygga;q.ut=null;
   if(q.fas==="ga"){if(ga([B.X+2,966],dt)){fas("kast");noise(.3,1500,.12)}return}
   if(/vanta|napp|klar/.test(q.fas)&&q.t>.25&&styr())return slut();
   if(q.fas==="kast"){if(q.t>.95){fas("vanta");q.n=rnd(...LIVT.vanta);q.ryck=rnd(1.2,2.6);plask(.22);q.ring=T}}
   else if(q.fas==="vanta"){if(q.t>q.ryck&&q.ryck<q.n-1.2){q.ryck=q.t+rnd(1.4,3);q.sm=T;tone(300,.06,"sine",.025)}if(q.t>q.n){fas("napp");q.s=fangst();q.ring=T;plask(.34);tone(520,.1,"square",.05);tone(700,.12,"square",.05,undefined,.1);try{navigator.vibrate&&navigator.vibrate(70)}catch(e){}}}
   else if(q.fas==="napp"){if(q.t>LIVT.napp[touch()?1:0]){fas("klar");q.s=null;plask(.15);roffe(pick(["Den släppte. Feg.","Borta. Den tog masken och gick.","Försent. Som alltid."]))}}
   else if(q.fas==="tidig"){if(q.t>.7)fas("klar")}
   else if(q.fas==="dra"){if(q.t>.8){fas("visa");fick(q.s)}}
   else if(q.fas==="visa"){if(q.t>2.4){fas("klar");if(q.s==="mort"){plask(.2)}q.s=null}}},
  eld(q,dt){const p=[SYD.eld.X-91,SYD.eld.Z+27];q.ut=[p[0]+34,p[1]+30];
   if(q.fas==="ga"){if(ga(p,dt)){fas("sitt");q.u=0;q.nl=5;q.sp=0;noise(.25,500,.18)}return}
   if(q.fas==="res"){q.u-=dt/.45;if(q.u<=0)slut(1);return}
   q.u=Math.min(1,q.u+dt/.7);if(q.u<1)return;pat(LIVT.eld*dt);P.glad=Math.max(P.glad||0,.3);q.sp-=dt;if(q.sp<0){q.sp=rnd(.3,1.5);noise(rnd(.03,.1),rnd(1500,3200),rnd(.03,.09))}
   if(G.pat>=100&&!q.full&&q.t>3){q.full=1;q.nl=q.t+12;roffe("Så. Nu orkar jag en kund till. En.")}else if(q.t>q.nl){q.nl=q.t+rnd(9,14);roffe(pick(["Eld som ingen har beställt. Skönt.","Här är det jag som är tyst. Elden pratar.","Man kan grilla utan kunder. Tänk på det.","Om någon frågar om det är vegetariskt går jag i sjön.","Fem minuter till. Sedan ska jag vara arg igen."]))}
   if(styr())fas("res")},
  bastu(q,dt){const d=[SYD.bastu.X+14,SYD.bastu.Z+80],in_=[d[0],SYD.bastu.Z+14];q.ut=d;
   if(q.fas==="ga"){if(ga(d,dt)){fas("byt");P.rock=1}}
   else if(q.fas==="byt"){if(q.t>.9){fas("opp");noise(.35,320,.22)}}
   else if(q.fas==="opp"){if(q.t>.4)fas("in")}
   else if(q.fas==="in"){if(ga(in_,dt,95)){P.dold=1;fas("inne");noise(.18,260,.4);noise(1.7,2800,.22,.6);q.p0=G.pat;q.h0=G.heat||0;toast("Klockan går fortare härinne. Gå ut medan det är skönt.")}}
   else if(q.fas==="inne"){G.time+=dt*.8;q.lo=(q.lo??6)-dt;if(q.lo<0){q.lo=rnd(5,8);noise(1.5,2800,.18)}
    if(q.t<LIVT.nog){pat(LIVT.bastu*dt);G.heat=Math.max(G.heat||0,Math.min(95,(G.heat||0)+LIVT.het*dt))}else if(G.pat>LIVT.botten)G.pat=Math.max(LIVT.botten,G.pat-7*dt);
    if(q.t>LIVT.varna&&!q.v){q.v=1;toast("Det svider i öronen. Snart har du suttit för länge.")}if(q.t>LIVT.nog&&!q.v2){q.v2=1;tone(180,.4,"sawtooth",.06,90);toast("För varmt. Tålamodet rinner ur honom. Gå ut!")}
    if(q.t>LIVT.ut){q.kokt=1;ut_(q)}}
   else if(q.fas==="oppUt"){if(q.t>.35){P.dold=0;fas("ut")}}
   else if(q.fas==="ut"&&ga(d,dt,q.kokt?170:95)){const k=q.kokt,v=q.v2;G.vila.bastu=T+80;P.anga=18;slut();if(k){G.pat=Math.min(G.pat,LIVT.botten);G.shake=5;P.sad=0;roffe("LUFT! JAG ÄR GENOMSTEKT!");toast("Han satt för länge. Ett enda ord till och det kokar över.")}else{P.glad=v?0:3;roffe(pick(v?["Det där var på gränsen.","Jag hörde färger."]:["Aaah. Som att vara korven.","Ingen tröja, inga frågor. Bara ett badlakan.","Äntligen någonstans där det är varmare än i vagnen."]))}}},
  grav(q,dt){const p=LIVT.PLANTOR[q.i];
   if(q.fas==="ga"){if(ga([p[0]-13,p[1]-27],dt)){fas("grav");q.lj=0}return}
   if(q.fas==="grav"){const n=q.t>.45?q.t>1.25?2:1:0;if(n>q.lj){q.lj=n;noise(.2,340,.4);noise(.14,1100,.12,.08);q.jord=T}if(q.t>1.9){fas("upp");q.jord=T;noise(.3,420,.4);S.dag.grav=[...(S.dag.grav||[]),q.i];S.dag.pot=(S.dag.pot||0)+1}}
   else if(q.fas==="upp"){if(q.t>1.25){fas("lagg");const n=S.dag.pot;if(n===1)roffe("Potatis. Den växer utan att klaga.");else if(n===6)roffe("Det var den sista. Ryggen också.");toast(`${n} av ${LIVT.PLANTOR.length} potatisar i hinken i dag. Arne köper dem vid sitt stånd.`)}}
   else if(q.t>.55){noise(.07,500,.3);slut()}},
  /* stolen, pallen och bänken hos Styggen */stol(q,dt){const s=STIG.sits[q.s],a=STIG.ut(...s.fr),b=STIG.ut(s.x,s.z);q.ut=a;
   if(q.fas==="ga"){if(ga(a,dt)){fas("sitt");q.u=0;/* oftast säger han ingenting */q.nl=Math.random()<.4?rnd(5,14):1e9;noise(.3,240,.14)}return}
   if(q.fas==="res"){q.u-=dt/.5;if(q.u<=0)return slut(1)}else q.u=Math.min(1,q.u+dt/.8);const e=mj(q.u);satt(a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e);if(q.fas==="res"||q.u<1)return;
   pat(LIVT.eld*dt);P.glad=Math.max(P.glad||0,.3);if(q.t>q.nl){const r=q.sen||pick(STYGGPRAT[s.bord?"bord":"stol"]);q.sen=null;if(Array.isArray(r)){roffe(r[0]);q.sen=r[1];q.nl=q.t+5.5}else{roffe(r);q.nl=q.t+rnd(70,140)}}if(styr())fas("res")},
  /* jakttornets stege, och risen över grinden (tornet.js) */torn(q,dt){const f=[STIG.torn[0],STIG.torn[1]+TORNK.fot];q.ut=[f[0],f[1]+18];if(q.fas==="ga"){/* står han vid sidan eller bakom går han runt benen, inte igenom */if(!q.vag){const s=X_()<f[0]?-1:1,x=f[0]+s*94;q.vag=Z_()<STIG.torn[1]+76?[...(Math.abs(X_()-f[0])<90?[[x,Z_()]]:[]),[x,f[1]+4],f]:[f]}if(ga(q.vag[0],dt)&&!(q.vag.shift(),q.vag.length))fas("upp");return}TORNET.steg(q,dt,fas,()=>slut(1))},laga(q,dt){const f=[STIG.torn[0],STIG.torn[1]+TORNK.fot+14];q.ut=[f[0],f[1]+10];if(q.fas==="ga"){if(ga(f,dt)){fas("sla");q.n=0;toast("Slå i spiken med jämna slag. För fort, så träffar du tummen.")}return}TORNET.laga(q,dt,fas,()=>slut(1));if(q.t>.4&&q.fas==="sla"&&styr())slut(1)},ris(q,dt){const f=[STIG.risN[0],STIG.risN[1]+54];q.ut=f;if(q.fas==="ga"){if(ga(f,dt))fas("dra");return}TORNET.risT(q,dt,fas,()=>slut(1))},
  /* stenen framför källarboden hos Styggen */sten(q,dt){q.gick=p=>ga(p,dt);KAL.tick(q,dt,fas,()=>slut(1))},
  /* svampen på rejvet */svamp(q,dt){q.gick=p=>ga(p,dt);SVAMP.steg(q,dt,fas,()=>slut(1))},
  /* dansa på rejvet */rejv(q,dt){REJV.dans(q,dt);if(q.fas==="ga")fas("dans");else if(q.t>.4&&styr()||!REJV.pa()||q.trott)slut()},
  /* det han gör innan dagen börjar, i stan (dagstart.js) */start(q,dt){DAGS.tick(q,dt)},
  salj(q){if(q.fas==="ga")fas("ge");if(q.t>1.2)slut()}};
 const ut_=q=>{fas("oppUt",q);noise(.35,320,.22);noise(.9,2400,.16)};
 return{start,slut,planta,FLOT,mj,
  tick(dt){if(P.anga>0)P.anga-=dt;const q=P.gor;/* handduken är på tills han slutat ryka, eller ska göra något annat */if(P.rock&&!(q&&q.k==="bastu")&&(q||!(P.anga>0)||P.in||P.beast>0||G.lag||!iSkog()))P.rock=0;if(!q)return;if(P.in||P.lock||P.beast>0||P.fall>0||P.gomd||P.boja||G.slakt||G.kl||G.kok||G.lag||G.over||G.supt||iSkog()===(q.k==="start"))return slut(1);q.t+=dt;T_[q.k](q,dt)},
  nara(){const q=P.gor;if(!q)return;const f=q.fas;
   if(q.k==="start")return f==="sitt"?{n:q.p.sitt?"Res dig":"Klar",f:DAGS.res}:null;
   if(q.k==="fiska")return f==="vanta"?{n:"Vänta tills flötet dyker",f(){if(q.t<.3)return;fas("tidig");plask(.12);roffe(pick(["För tidigt. Den tittade på mig.","Tålamod. Det är just det jag inte har."]))}}:f==="napp"?{n:"DRA UPP!",f(){fas("dra");plask(.4);tone(300,.25,"sawtooth",.05,700)}}:f==="klar"?{n:"Kasta igen",f(){fas("kast");noise(.3,1500,.12)}}:null;
   if(q.k==="stol")return f==="sitt"&&q.u>=1?STIG.sits[q.s].bord?{n:"Titta på bordet",f:bordet}:{n:"Res dig",f(){fas("res")}}:null;
   if(q.k==="laga")return f==="sla"?{n:`Slå (pinne ${Math.min(TORNK.pin,S.by.pin+1)} av ${TORNK.pin}, slag ${q.n+1} av ${TORNK.slag})`,f:TORNET.sla}:null;
   if(q.k==="svamp")return f==="dans"&&q.t>4?{n:"Sluta dansa",f(){if(!(P.sayT>0))roffe(pick(["Jag försöker. Det är benen.","Det går inte. Knappen är inte min längre.","Sluta? Vi har knappt börjat."]));G.shake=2}}:null;
   if(q.k==="rejv")return q.t>.4?{n:"Sluta dansa",f(){slut()}}:null;
   if(q.k==="eld")return f==="sitt"?{n:"Res dig",f(){fas("res")}}:null;
   if(q.k==="bastu")return f==="inne"&&q.t>.6?{n:q.v2?"GÅ UT!":"Gå ut",f(){ut_(q)}}:null;return null},
  /* null: han går, och ritas som vanligt */
  pose(){const q=P.gor;if(!q||P.mov||q.fas==="ga")return null;const t=q.t,f=q.fas,o={arm:"skaft",arm2:"skaft"};
   if(q.k==="start")return DAGS.pose(q);if(q.k==="torn"||q.k==="ris"||q.k==="laga")return TORNET.pose(q);
   if(q.k==="fiska"){const F=FLOT();o.ry=Math.atan2(F[0]-X_(),F[1]-Z_());let a=.62+Math.sin(T*1.3)*.02;if(f==="kast")a=t<.42?.62+mj(t/.42)*1.5:t<.6?2.12-mj((t-.42)/.18)*1.85:.27+mj((t-.6)/.35)*.35;else if(f==="napp")a=.5+Math.sin(T*34)*.05;else if(f==="dra")a=.5+mj(t/.4)*.95;else if(f==="tidig")a=.62+Math.sin(cl(t/.7,0,1)*3.14)*.6;
    if(f==="visa"){o.arm="offer";o.arm2="hips";o.lean=-.04;o.mood=q.s==="abborre"||q.s==="flaska"?"glad":"irr"}else{q.a=a;o.sk=[5,-19,22,a,11];o.lean=f==="dra"?-.16*mj(t/.3):f==="kast"&&t<.42?-.08:.04;if(f==="napp")o.mood="arg"}return o}
   if(q.k==="sten")return KAL.pose(q);if(q.k==="svamp")return SVAMP.pose(q);if(q.k==="rejv")return REJV.pose({},1,AZ);
   if(q.k==="stol"){const e=mj(q.u||0);return Object.assign(o,{arm:"belly",arm2:"belly",ry:STIG.stuga.ry+STIG.sits[q.s].ry,sitt:e,mood:"lugn",look3:Math.sin(T*.4)*.25,sigh:Math.max(0,Math.sin(T*.4)-.88)*8})}
   if(q.k==="eld"){const e=mj(q.u||0),b=q.t%13>9;return Object.assign(o,{arm:b?"belly":"varm",arm2:b?"belly":"varm",ry:Math.atan2(SYD.eld.X-X_(),SYD.eld.Z-Z_()),sitt:e,mood:"lugn",look3:Math.sin(T*.4)*.25,sigh:Math.max(0,Math.sin(T*.4)-.88)*8})}
   if(q.k==="bastu")return{arm:"down",arm2:"down",ry:f==="opp"?Math.PI:f==="byt"?AZ:0,mood:f==="byt"?"glad":"lugn"};
   if(q.k==="salj")return{arm:"offer",arm2:"hink",ry:Math.PI,mood:"glad",lean:.12*Math.sin(cl(t/1.2,0,1)*3.14)};
   const p=LIVT.PLANTOR[q.i];o.ry=Math.atan2(p[0]-X_(),p[1]-Z_());if(f==="grav"){const u=t<.95?t/.95:(t-.95)/.95,n=u<.4?mj(u/.4):1,b=u<.45?0:mj((u-.45)/.4);o.sk=[4,-8-n*9,27+b*-3,1.95+b*.55,21];o.lean=.12+n*.24-b*.12;o.dj=n;return o}
   if(f==="upp"){const u=mj(t/.55);o.arm="offer";o.arm2="hips";o.lean=.5*(1-u);o.mood="glad";return o}o.arm="hold";o.arm2="hips";o.lean=.42*Math.sin(cl(t/.55,0,1)*3.14);return o},
  bar(){const D=S&&S.dag;return D&&!P.in&&iSkog()&&!P.item&&!P.gomd&&!P.boja&&!P.dold&&!(P.beast>0)&&!(P.dans>0)&&!G.lag&&!G.dopp?(D.pot||0)-(D.potS||0):0}}})();

/* utseendet. Anropas från GARDMARK() */
function GARDLIVG(K_,g,h_){const{mk,tm,tmN,tex,G3}=K_,{bx,cy}=h_,G_=(p=g)=>{const o=new THREE.Group();p.add(o);return o},V=()=>new THREE.Vector3(),q=sr(4711),v0=V(),v1=V(),v2=V(),v3=V(),UP=new THREE.Vector3(0,1,0),NER=new THREE.Vector3(0,-1,0),mj=GOR.mj,B=SYD.brygga,VY=-51;
 /* handens mitt i världen */
 const hand=(m,i,ut)=>{const a=m.arms[i];ut.set(0,-5.7,1.7).multiplyScalar(a.ha.scale.x);if(a.hq)ut.applyQuaternion(a.hq);return a.h.localToWorld(ut)};
 const mellan=(o,a,b)=>{v3.copy(b).sub(a);const l=v3.length()||1;o.position.copy(a).addScaledVector(v3,.5);o.scale.y=l;o.quaternion.setFromUnitVectors(UP,v3.divideScalar(l))};
 /* spöet, och det som ligger framme när ingen fiskar */
 const spo=()=>{const o=G_();cy(o,"#2a211a",0,-4,0,1.5,20);cy(o,"#8a6a3c",0,28,0,1,46);cy(o,"#a07c48",0,70,0,.65,42);mk(G3.CYL,"#6d757a",o,2.4,4,0,2.6,2,2.6).rotation.z=Math.PI/2;return o},SP_L=91;
 const s0=spo(),s1=spo();s0.position.set(B.X+22,-31.5,B.z1-62);s0.rotation.set(1.52,.12,0);s1.visible=false;
 const fl=G_();mk(G3.SPH,"#c22a1c",fl,0,2,0,3.6,3.6,3.6);mk(G3.SPH,"#e8e2d0",fl,0,-.6,0,3.3,3,3.3);cy(fl,"#c22a1c",0,8,0,.6,9);const lina=mk(G3.CYL,new THREE.MeshBasicMaterial({color:"#c9cec8"}),g,0,0,0,.32,1,.32);lina.castShadow=false;
 const ringM=new THREE.MeshBasicMaterial({color:"#b9c9cc",transparent:true,depthWrite:false,side:2}),ring=mk(new THREE.RingGeometry(.86,1,26),ringM,g,B.X,VY+1,1064);ring.rotation.x=-Math.PI/2;ring.castShadow=false;ring.layers.set(1);
 const utT=tex(64,64,1,c=>{c.font="900 58px sans-serif";c.textAlign="center";c.textBaseline="middle";c.lineWidth=12;c.lineJoin="round";c.strokeStyle="#14100c";c.strokeText("!",32,34);c.fillStyle="#f0b93a";c.fillText("!",32,34)}),utr=new THREE.Sprite(new THREE.SpriteMaterial({map:utT,transparent:true,depthTest:false}));utr.layers.set(1);g.add(utr);
 /* fångsten hänger med munnen uppåt */
 const F={abborre:G_(),mort:G_(),stovel:G_(),flaska:G_()};{const fisk=(o,c,c2,fe,s)=>{mk(G3.SPH,c,o,0,-15*s,0,3.4*s,14*s,6.2*s);mk(G3.SPH,c2,o,0,-14*s,3*s,3*s,11*s,3.8*s);for(const k of[-1,1])mk(G3.SPH,"#f0e6c0",o,k*2.6*s,-5.6*s,-.8*s,1.3*s),mk(G3.SPH,"#0d0d0d",o,k*3.4*s,-5.6*s,-.8*s,.7*s);const st=mk(G3.CONE,fe,o,0,-31*s,0,1.4*s,9*s,6*s);st.castShadow=false;const ry=mk(G3.CONE,fe,o,0,-13*s,-6*s,.9*s,9*s,5*s);ry.rotation.x=-.5;mk(G3.CONE,fe,o,0,-19*s,6*s,.8*s,6*s,3.4*s).rotation.x=2.6};fisk(F.abborre,"#5d6b34","#c9bd7a","#b9401f",1);F.abborre.scale.setScalar(1.25);for(let i=0;i<4;i++)mk(G3.BOX,"#23291a",F.abborre,0,-9-i*4.6,-1.6,6.9-Math.abs(i-1.2)*.7,1.5,7);fisk(F.mort,"#8d9aa0","#c3cbcc","#a8502c",.62)}
 {const o=F.stovel;mk(G3.CYL,"#2f3d2c",o,0,-11,0,6,20,6);mk(G3.CYL,"#59684a",o,0,-1.6,0,6.5,2.4,6.5);mk(G3.SPH,"#2f3d2c",o,0,-22,5,6,5,11);mk(G3.BOX,"#17120f",o,0,-26,5,11,2,21);for(const[x,y]of[[-5,-8],[4,-15]])mk(G3.SPH,"#59652c",o,x,y,3,2.4,5,1.6)}
 {const o=F.flaska;mk(G3.CYL,"#a82c20",o,0,-15,0,5,18,5);mk(G3.CONE,"#e8dcc0",o,0,-3,0,3,7,3);mk(G3.CYL,"#e8dcc0",o,0,-15,0,5.2,7,5.2);mk(G3.SPH,"#59652c",o,4,-20,2,2,4,2)}
 const krok=mk(new THREE.TorusGeometry(1.3,.4,5,10),"#c9cec8",g,0,0,0);
 /* bastudörren på gångjärn, och ångan */const S_=SYD.bastu,by=skM(S_.X,S_.Z),dorr=G_();dorr.position.set(S_.X-3,by+46,S_.Z+44+8);dorr.position.x=S_.X-8;bx(dorr,"#6d4a30",22,0,0,44,86,2.4);for(const x of[8,17,27,36])bx(dorr,"#4a301e",x,0,1.4,1,86,.6);for(const y of[-30,30])bx(dorr,"#2a2320",15,y,1.6,28,3.4,.8);bx(dorr,"#2a2320",38,1,2,2.4,12,2);let dU=0;
 /* hans vanliga kläder hänger på väggen så länge */const kl=G_();kl.position.set(S_.X+53,by+52,S_.Z+44+11);kl.visible=false;mk(G3.BOX,"#1c1d23",kl,0,0,0,21,27,4);for(const k of[-1,1])mk(G3.CYL,"#1c1d23",kl,k*12.4,-1,0,3,25,3).rotation.z=k*.16;mk(G3.BOX,"#a87a2c",kl,0,3,2.3,10,3,.6);mk(G3.BOX,"#8d2f26",kl,0,7,2.3,12,2,.6);mk(G3.BOX,"#2d3038",kl,0,-22,-.6,17,22,3);
 const aT=tex(48,48,1,c=>{c.fillStyle="#c9cccb";for(const[x,y,r]of[[24,26,15],[14,28,10],[34,27,11],[22,16,11],[32,18,9]]){c.beginPath();c.arc(x,y,r,0,7);c.fill()}}),anga=[];for(let i=0;i<8;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:aT,transparent:true,depthWrite:false,opacity:0}));s.layers.set(1);g.add(s);anga.push(s)}
 const HAM=G_();cy(HAM,"#8a6f4a",0,8,0,1.6,44);bx(HAM,"#5d666a",0,31,0,7,8,20);bx(HAM,"#3d4448",0,31,11,8.4,9.4,5);HAM.visible=false;
 /* blasten, hålen, jorden, spaden, potatisen och hinken */const PL_=LIVT.PLANTOR.map(([x,z])=>{const y=skM(x,z),b=G_(),h=G_();b.position.set(x,y+7,z);h.position.set(x,y+7,z);for(let i=0;i<7;i++){const a=i*.9+q(),l=9+q()*6,o=mk(G3.CONE,["#5f7038","#6d7d3c","#4f6032"][i%3],b,Math.cos(a)*6,5+q()*3,Math.sin(a)*6,3.4,l*1.5,1.5);o.rotation.set(Math.sin(a)*.8,-a,-Math.cos(a)*.8)}mk(G3.SPH,"#d8d2b8",b,2,14,1,1.8);mk(G3.SPH,"#c9a94a",b,2,14.6,2,.9);
   mk(G3.SPH,"#120c08",h,0,-1,0,11,3.4,8).castShadow=false;for(let i=0;i<8;i++){const a=i*.785;mk(G3.SPH,["#3b2d20","#2c2219","#4a3828"][i%3],h,Math.cos(a)*13,0,Math.sin(a)*10,4+q()*2.6,3+q()*1.8,3.6+q()*2)}h.visible=false;return{b,h,x,y,z}});
 const jord=[];for(let i=0;i<7;i++){const o=mk(G3.SPH,["#3b2d20","#2c2219","#4a3828"][i%3],g,0,0,0,2.6-i*.2);jord.push(o)}
 const spa=G_(),skaft=cy(spa,"#8a6f4a",0,0,0,1.5,1),blad=G_(spa);bx(spa,"#8a6f4a",0,1,0,13,3,3);mk(G3.BOX,"#6d757a",blad,0,-9,0,13,18,2);mk(G3.CYL,"#4d5559",blad,0,2,0,2.2,7,2.2);
 const pt=(p,x,y,z,s=1)=>{mk(G3.SPH,"#b08a58",p,x,y,z,6.2*s,4.8*s,5*s);mk(G3.SPH,"#8a6a40",p,x+3.4*s,y+1.6*s,z+3*s,1.1*s);mk(G3.SPH,"#8a6a40",p,x-2.6*s,y+2.4*s,z+3*s,.9*s)},pot=G_();pt(pot,0,0,0,1.15);mk(G3.CONE,"#5f7038",pot,0,8,0,1.6,9,1.6);mk(G3.SPH,"#3b2d20",pot,-3,-3.6,3,2.4,1.6,2);
 const hink=G_(),hp=[];mk(G3.TAP,"#6d757a",hink,0,-20,0,10.5,-19,10.5);mk(G3.CYL,"#4d5559",hink,0,-11,0,10.9,1.8,10.9);mk(G3.CYL,"#17120f",hink,0,-12,0,9.6,1.4,9.6);{const b=mk(new THREE.TorusGeometry(10.2,.7,5,16,Math.PI),"#4d5559",hink,0,-11,0)}for(let i=0;i<6;i++){const o=G_(hink);pt(o,0,0,0,.72);o.position.set([-4,4,0,-3,4,0][i],[-11,-11,-10.4,-8,-7.6,-5.4][i],[-2,-3,4,3,2,0][i]);o.rotation.y=i;hp.push(o)}
 let m_=null;const dit=o=>{for(const k in F)F[k].visible=F[k]===o};
 return{hand:m=>{m_=m},
  /* körs en gång per bild, efter att figurerna fått sina lägen */
  rita(dt){const a=P.gor,m=m_;m_=null;const f=a&&a.fas,t=a?a.t:0,D=S&&S.dag||{},gr=D.grav||[];
   PL_.forEach((p,i)=>{const u=gr.includes(i);p.b.visible=!u;p.h.visible=u;const r=a&&a.k==="grav"&&a.i===i&&f==="grav";p.b.rotation.z=r?Math.sin(T*23)*.09*(t>.4?1:0):Math.sin(T*1.1+i)*.03;p.b.position.y=p.y+7+(r?Math.max(0,t-1.4)*7:0)});
   const fi=!!(a&&a.k==="fiska"&&f!=="ga"&&m),haller=fi&&f!=="visa";s0.visible=!haller;s1.visible=haller;fl.visible=lina.visible=ring.visible=utr.visible=krok.visible=false;let sak=null;if(m&&(a||GOR.bar()))m.g.updateMatrixWorld(true);
   if(fi){const[fx,fz]=GOR.FLOT();hand(m,0,v0);
    if(haller){/* spöet pekar alltid mot flötet, i den lutning kroppen har */{const r_=m.ry,k=a.a;v2.set(Math.sin(r_)*Math.cos(k),Math.sin(k),Math.cos(r_)*Math.cos(k))}s1.quaternion.setFromUnitVectors(UP,v2);s1.position.copy(v0).addScaledVector(v2,-9);v2.multiplyScalar(SP_L-9).add(v0);const tip=v2;lina.visible=true;let mal=v1;
     if(f==="kast"&&t<.5)mal.copy(tip).add(v3.set(Math.sin(T*9)*2,-22,0));else if(f==="kast"){const u=cl((t-.5)/.45,0,1);mal.set(tip.x+(fx-tip.x)*u,tip.y+(VY-tip.y)*u*u+Math.sin(u*3.14)*24,tip.z+(fz-tip.z)*u)}
     else if(f==="vanta"){const s=T-(a.sm||-9);mal.set(fx+Math.sin(T*.7)*2,VY+1+Math.sin(T*2.1)*1.1-(s<.35?Math.sin(s/.35*3.14)*4:0),fz)}
     else if(f==="napp")mal.set(fx+Math.sin(T*21)*3,VY-5+Math.sin(T*15)*4,fz+Math.cos(T*17)*3);
     else if(f==="dra"){const u=mj(t/.75);mal.set(fx+(tip.x-fx)*u,VY+(tip.y-30-VY)*u+Math.sin(u*3.14)*26,fz+(tip.z-fz)*u);sak=F[a.s]}
     else if(f==="tidig"){const u=mj(t/.6);mal.set(fx+(tip.x-fx)*u,VY+(tip.y-24-VY)*u,fz+(tip.z-fz)*u)}else mal.copy(tip).add(v3.set(Math.sin(T*2)*2,-24,0));
     if(sak){sak.position.copy(mal);sak.rotation.set(Math.sin(T*13)*.3,T*2,Math.sin(T*17)*.45)}else{fl.visible=true;fl.position.copy(mal);fl.rotation.z=f==="napp"?.5:0}mellan(lina,tip,v0.copy(mal).add(v3.set(0,sak?0:6,0)));
     utr.visible=f==="napp";if(utr.visible){const z=46+Math.sin(T*18)*5;utr.scale.set(z,z,1);utr.position.set(fx,VY+58,fz)}
    }else{sak=F[a.s];if(sak){sak.position.copy(v0);sak.position.y+=3;const l=a.s==="abborre"||a.s==="mort"?1:0;sak.rotation.set(0,(P.ry||0)+1.1+Math.sin(T*2)*.15,l?Math.sin(T*(t<1.2?26:6))*.22*Math.max(.2,1-t/2):Math.sin(T*2)*.05);krok.visible=true;krok.position.copy(sak.position)}}
    const r=T-(a.ring||-9);if(r<1.1){ring.visible=true;ring.position.set(fx,VY+1.5,fz);const z=6+r*34;ring.scale.set(z,z*.8,1);ringM.opacity=.75*(1-r/1.1)}}
   dit(sak);
   /* bastun */const ba=a&&a.k==="bastu"?a:null,op=ba&&/^(opp|in|oppUt|ut)$/.test(f)?1:0;dU+=(op-dU)*Math.min(1,dt*7);dorr.rotation.y=-1.75*dU;kl.visible=!!(P.rock&&P.sp===SP.badroffe);
   {const ur=ba&&/^(oppUt|ut)$/.test(f),kr=P.anga>0&&!P.in&&!P.dold&&iSkog();anga.forEach((s,i)=>{const on=ur||kr||ba&&f==="inne"||dU>.3;s.visible=!!on;if(!on)return;const u=(T*(ur?.9:.42)+i/8)%1,z=(kr&&!ur?9:15)+u*(ur?44:24);if(kr&&!ur)s.position.set(P.x-WX+Math.sin(i*2.4+T*.6)*15,markH(P.x-WX,Z0(P.y))+66+u*66,Z0(P.y)+Math.cos(i*2.4)*8);else if(f==="inne"&&dU<.3)s.position.set(S_.X+14+Math.sin(i*2.1)*17,by+88+u*34,S_.Z+54+u*8);else s.position.set(S_.X+14+Math.sin(i*2.1)*18,by+30+u*62+i*3,S_.Z+52+u*42);s.scale.set(z,z,1);s.material.opacity=(kr&&!ur?.42*Math.min(1,P.anga/3):f==="inne"?.26:.5)*Math.sin(Math.min(1,u*2)*1.57)*(1-u)})}
   /* potatisen */const gv=a&&a.k==="grav"&&f!=="ga"?a:null;spa.visible=pot.visible=false;/* hammaren till stegen */HAM.visible=!!(m&&a&&a.k==="laga"&&f!=="ga");if(HAM.visible){hand(m,0,v0);hand(m,1,v1);v2.copy(v0).sub(v1);if(v2.length()<3)v2.set(0,1,-.3);v2.normalize();if(v2.y<-.2)v2.negate();HAM.position.copy(v0).add(v1).multiplyScalar(.5);HAM.quaternion.setFromUnitVectors(UP,v2)}if(gv&&m){const p=PL_[gv.i];hand(m,0,v0);if(f==="grav"){/* bladet sitter i jorden vid plantan, skaftet går upp till handen */const u=t<.95?t/.95:(t-.95)/.95,dj=u<.4?mj(u/.4):1;v1.set(p.x,p.y+14-dj*15,p.z);v2.copy(v0).sub(v1);const L=Math.max(24,v2.length());v2.normalize();spa.visible=true;spa.position.copy(v0);spa.quaternion.setFromUnitVectors(UP,v2);skaft.scale.y=L-14;skaft.position.y=-(L-14)/2;blad.position.y=-(L-18)}
    else{pot.visible=true;const u=f==="upp"?mj((t-.05)/.6):1;if(f==="upp"){pot.position.set(p.x+(v0.x-p.x)*u,p.y+6+(v0.y+5-p.y-6)*u+Math.sin(u*3.14)*10,p.z+(v0.z-p.z)*u);pot.rotation.set(0,T*1.5,0)}else{const w=mj(t/.5);pot.position.set(v0.x+(P.x-WX-30-v0.x)*w,v0.y+5+(p.y+18-v0.y)*w,v0.z+(Z0(P.y)+10-v0.z)*w)}}}
   {const r=gv?T-(gv.jord||-9):9,p=gv&&PL_[gv.i];jord.forEach((o,i)=>{o.visible=r<.6;if(r<.6){const a_=i*.9;o.position.set(p.x+Math.cos(a_)*r*(26+i*5),p.y+8+r*(95+i*9)-r*r*260,p.z+Math.sin(a_)*r*22)}})}
   /* hinken: på marken när han gräver, i vänster hand när han går */const n=(D.pot||0)-(D.potS||0),sa=a&&a.k==="salj"?a:null,nB=sa?t<.6?sa.n:0:n-(gv&&(f==="upp"||f==="lagg")?1:0);hink.visible=!!(m&&(gv||sa||GOR.bar()>0&&(!a||a.k!=="grav")));if(hink.visible){if(gv||a&&(a.k==="fiska"||a.k==="eld")){const X=P.x-WX-30,Z=Z0(P.y)+10;hink.position.set(X,markH(X,Z)+(gv?28:21),Z);hink.rotation.set(0,.4,0)}else{hand(m,1,v0);const r_=m.g.rotation.y;hink.position.set(v0.x-Math.cos(r_)*5,v0.y+1,v0.z+Math.sin(r_)*5);hink.rotation.set(Math.sin(m.ph)*m.wk*.14,r_,0)}hp.forEach((o,i)=>o.visible=i<nB)}}}}
