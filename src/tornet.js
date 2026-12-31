/* ===== JAKTTORNET och stigen till Kyrkbyn =====
   Man klättrar upp på riktigt (P.gor med k:"torn", rörelsen i steg()), och där uppe ser man sig om själv: läget mode==="torn", där spelet står stilla och bara TORNET.tick() går.
   Det man ser är den riktiga gården, den riktiga stugan och den riktiga byn: bara träden är lägre (TORNU() i torngfx.js), och byn ställs norr om skogen medan man tittar (BYPL).
   SIKT är det som går att få syn på, med det Roffe säger (t) och det han ser när han kisar (k). Får han syn på byn följer blicken stigen hem, och S.by.stig blir 1.
   Vid stigens slut ligger ris över en grind. Först när stigen är sedd går det att dra undan det (S.by.stig 2). Då går man till fots mellan gården och byn: fots() och hemFots() i kyrkliv.js */
const TORNK={/* golvets höjd, ögonens höjd */hojd:575,oga:704,/* stegens fot, från tornets mitt */fot:104,upp:5.4,ner:3.2,/* grader i sekunden, och kamerans plats bakom Roffe */fart:64,bak:172,sid:62,fov:[45,15],/* så många minuter tar stigen, och så sent får man gå */stig:12,sent:55};
STIG.grindN=[-282,-2278];
/* var byn ligger sedd från tornet. Läggs till byns riktiga plats i världen */const BYPL=[-7900,70,-3700],byP=(x,z)=>[KYB.X+x+BYPL[0],z+BYPL[2]];
const SIKT=[
 {id:"vagn",n:"Vagnen",p:[10,-20],y:60,w:7,t:"Där är vagnen. Härifrån ser den ut som ett misstag. Där nere också.",k:"Ingen kö. Skylten lutar. Det har ingen sagt till mig."},
 {id:"gard",n:"Gården",p:[1000,-620],y:40,w:11,t:"Fem får. Jag räknar dem varje gång. Så somnar man inte.",k:"Fem. Jag räknade om. Fortfarande fem."},
 {id:"stan",n:"Stan",a:112,h:-1,w:9,t:"Stan. På det här avståndet är den nästan vacker.",k:"Någon kastar något på någon. Hemma."},
 {id:"rejv",n:"Österut",a:91,h:-36,w:17,t:()=>REJV.pa()?"Rosa ljus mellan granarna. Marken dunkar ända hit upp.":"En presenning mitt i skogen. Någon har glömt en hel fest.",k:()=>REJV.pa()?"Någon dansar tryckare med en tall. Tallen för.":"Femton sladdar. Ingen av dem går någonstans."},
 {id:"kyrka",n:"Kyrkan",p:byP(980,-560),y:640,w:9,t:()=>S.tak&&S.tak.upp?"Kyrkan. Huset på taket. Där har jag sovit.":"Kyrkan. Och ett hus ovanpå. Det brukar vara tvärtom.",k:()=>iDag()?"Det hänger tvätt på taket. På en kyrka.":S.tak&&S.tak.upp?"Det lyser i fönstret. Jag släckte när jag gick.":"Det lyser i fönstret. Någon är vaken där uppe."},
 {id:"by",n:"Kyrkbyn",p:byP(-1560,120),y:60,w:15,t:"Kyrkbyn. Röda hus, en brunn och en tupp som inte kan klockan.",k:"De har en butik med markis. Och ingen kö."},
 {id:"alg",n:"En älg",p:[-1174,-2602],y:90,w:6,t:"En älg. Den har sett mig hela tiden.",k:"Den kisar tillbaka."},
 {id:"stuga",n:"Styggens",p:[STIG.stuga.X,STIG.stuga.Z],y:110,w:9,t:"Röken från Styggens. Den går rakt upp, hur det än blåser.",k:"Fönstret lyser. Stolen står kvar i det. Jag tittar inte mer."},
 {id:"sjo",n:"Sjön",p:[-760,1250],y:-50,w:9,t:"Sjön. Helt stilla. Den har inget att bevisa.",k:"En eka utan någon i. Klok eka."}];
/* stigen sedd uppifrån: från tornets fot till byns södra grind. Den första delen är den man går på i skogen (STIG.bystig) */
const TORNST=[...STIG.bystig,...STIG.bystig2.slice(1),[-460,-2555],[-552,-2650],[-588,-2712],byP(-1690,950)];
const TORNET=(()=>{
 const s_=()=>S.by||(S.by=byNy_()),[TX,TZ]=STIG.torn,G_=Math.PI/180,mj=u=>{u=cl(u,0,1);return u*u*(3-2*u)},vink=d=>{d=(d+180)%360;return d<0?d+180:d-180};
 let fas="",t=0,a=180,p=-12,va=0,vp=0,zo=0,zm=0,fa=0,txt=null,ko=[],nu=null,hall=0,dr=null,F=null,sagt=new Set(),lys=0,rorT=0,slutT=0,fr=0/* 0-1: lutad ut över räcket */;const SC={gata:1,torn:1,omr:"skog",bg:"gata",djup:9000,foll:[0,-900,0,0],tj:1.15,ps:420,smal:1};
 /* riktningen från ögonen till en punkt, i grader: 0 är norr, 90 öster */const mot=(x,y,z)=>{const dx=x-TX,dz=z-TZ;return{a:Math.atan2(dx,-dz)/G_,p:Math.atan2(y-TORNK.oga,Math.hypot(dx,dz))/G_}},mal=s=>s.p?mot(s.p[0],s.y,s.p[1]):{a:s.a,p:s.h},hamta=v=>typeof v==="function"?v():v,sett=id=>s_().sikt.includes(id);
 /* ===== STEGEN ===== */
 function steg(q,dt,fas_,klar){const H=TORNK.hojd,u=()=>q.h/H,satt=()=>{P.x=WX+TX;P.y=412+(TZ+TORNK.fot-(TORNK.fot-56)*u())/KZ};
  if(q.fas==="upp"){q.h=Math.min(H,q.h+dt*H/TORNK.upp);satt();const n=q.h/46|0;if(n!==q.n){q.n=n;noise(.07,n%2?260:210,.22);if(n%4===3)tone(150+n*4,.3,"triangle",.025,118)}if(!q.sa&&u()>.42){q.sa=1;roffe(pick(["Vem bygger en stege utan hiss?","Titta inte ner. Titta inte upp heller.","Den svajar. Det är samma sak med mig."]))}if(u()>=1){fas_("uppe");oppna()}}
  else if(q.fas==="ner"){q.h=Math.max(0,q.h-dt*H/TORNK.ner);satt();const n=q.h/46|0;if(n!==q.n){q.n=n;noise(.06,n%2?230:190,.18)}if(q.h<=0){noise(.12,140,.3);G.shake=2;klar()}}}
 const pose=q=>{if(q.k==="ris"){const u=q.t%1.1/1.1;return{ry:Math.PI,arm:"skaft",arm2:"skaft",sk:[3,-24+u*13,24-u*9,1.1-u*.5,19],lean:.34-u*.42}}const f=q.h*.068;return{ry:Math.PI,arm:"stege",arm2:"stege",kl:f,ben:[-.62-.34*Math.sin(f),.95+.42*Math.sin(f),-.62+.34*Math.sin(f),.95-.42*Math.sin(f)],lut:1e-6,hdx:q.fas==="upp"?-.3:.32,y:q.h}};
 function upp(){if(P.beast>0||G.kok)return;if(P.item)return toast("Händerna är fulla. Det är en stege.");GOR.start("torn",{h:0})}
 /* ===== UTSIKTEN ===== */
 const saga=(n,s,d)=>{txt={n,s,t:0,d:d||Math.max(2.6,1.7+s.length*.058)};voice(SP.roffe,s,1)};
 function oppna(){if(mode!=="spel")return;for(const k in K)K[k]=k==="ax"||k==="ay"?0:false;mode="torn";fas="ladda";t=0;fa=0;a=180;p=-11;va=vp=zo=zm=fr=0;txt=null;ko=[];nu=null;hall=0;F=null;lys=0;rorT=0;sagt=new Set();document.body.classList.add("utsikt");$("torn").hidden=false;$("toT").textContent=$("toN").textContent="";$("toH").textContent="";rakna();s_().torn++}
 function stang(){mode="spel";fas="";document.body.classList.remove("utsikt","kisar");$("torn").hidden=true;if(R3)R3.utsiktAv();const q=P.gor;if(q&&q.k==="torn"){q.fas="ner";q.t=0;q.n=-1}G.iz=1;save()}
 const ner=()=>{if(fas!=="vy"||F||t<.5)return;fas="ut";slutT=0;noise(.2,300,.14)},kisa=()=>{if(fas!=="vy"||F)return;zm=zm?0:1;document.body.classList.toggle("kisar",!!zm);tone(zm?300:240,.08,"triangle",.03)};
 const rakna=()=>{$("toS").textContent=`Sett ${s_().sikt.length} av ${SIKT.length}`};
 /* blicken följer stigen: först byn, sedan ner till risen vid tornets fot */
 function hitta(){const b=mal(SIKT.find(s=>s.id==="by")),k=mal(SIKT.find(s=>s.id==="kyrka")),se=!!s_().sedd,g=mot(...(q=>[q[0],20,q[1]])(TORNST[TORNST.length-1])),n=mot(STIG.grindN[0],10,STIG.grindN[1]);zm=0;document.body.classList.remove("kisar");
  F={i:-1,t:0,L:[{a:b.a,p:b.p+3,z:.42,d:3.1,s:se?"Vänta nu. Det där är Kyrkbyn.":"Vänta nu. Där bor det folk."},{a:b.a+(vink(k.a-b.a))*.62,p:b.p+7,z:.3,d:4,s:se?"Så nära. Jag har betalat för bussen. Varje gång.":"Riktiga hus. Med gardiner. Ingen har sagt något."},{a:g.a,p:g.p+1,z:.62,d:3,lys:1,s:"Och där går en stig."},{a:n.a,p:Math.max(-52,n.p+3),z:.4,d:3.8,lys:1,s:"Den slutar nästan under mig."}]};nasta()}
 function nasta(){const f=F;f.t=0;f.a0=a;f.p0=p;f.z0=zo;f.f0=fr;if(++f.i>=f.L.length){F=null;const s=s_();if(!s.stig){s.stig=1;s.stigD=S.night;save()}lys=1;[392,523,659].forEach((h,i)=>tone(h,.9,"triangle",.045,undefined,i*.16));$("toH").textContent="Stigen till Kyrkbyn. Den börjar vid rishögen strax norr om tornet.";hall=-6;return}const l=f.L[f.i];saga("",l.s,l.d+.2);if(l.lys)lys=1}
 function sikta(dt){let b=null,bd=9;for(const s of SIKT){const m=mal(s),da=Math.abs(vink(m.a-a)),w=s.w*(1-.4*zo),h=(s.id==="rejv"?17:12)*(1-.3*zo),dp=Math.abs(m.p-p);if(da<w&&dp<h){const d=da/w+dp/h*.5;if(d<bd){bd=d;b=s}}}if(b!==nu){nu=b;hall=Math.min(hall,0)}else hall+=dt;if(!b||txt||hall<.45)return;const ny=!sett(b.id);
  if(ny){s_().sikt.push(b.id);rakna();G.pat=Math.min(100,G.pat+3);tone(660,.12,"triangle",.03);if(b.id==="by"&&s_().stig===0){sagt.add("by");return hitta()}sagt.add(b.id);saga(b.n,hamta(b.t));if(s_().sikt.length===SIKT.length)ko.push(["",`${SIKT.length} saker. Ingen av dem står i kö. Vilken dag.`]);save()}
  else if(zo>.75&&!sagt.has(b.id+"k")){sagt.add(b.id+"k");saga(b.n,hamta(b.k))}else if(!sagt.has(b.id)&&hall>.8){sagt.add(b.id);saga(b.n,hamta(b.t))}}
 function tick(dt){T+=dt;t+=dt;if(fas==="ladda"){/* byn och utsikten byggs medan bilden är svart */if(t>.12){try{KYBL.bygg();if(R3)R3.utsikt()}catch(e){console.error(e);DG.felet("utsikten",e)}fas="vy";t=-.1}return}
  if(fas==="ut"){slutT+=dt;fa=1-mj(slutT/.45);if(slutT>.5)stang();return}
  fa=mj((t-.05)/.8);BYDJ.tick(dt);
  if(F){const l=F.L[F.i],u=mj(F.t/(l.d*.72));a=F.a0+vink(l.a-F.a0)*u;p=F.p0+(l.p-F.p0)*u;zo=F.z0+(l.z-F.z0)*u;fr=F.f0+((l.lys?1:0)-F.f0)*mj(F.t/(l.d*.5));va=vink(l.a-F.a0)*.2;if((F.t+=dt)>l.d)nasta()}
  else{const x=K.ax||(K.right?1:0)-(K.left?1:0),y=K.ay||(K.down?1:0)-(K.up?1:0),f=TORNK.fart*(1-.62*zo)*(K.shift?1.5:1);if(x||y)rorT+=dt;va+=(x*f-va)*Math.min(1,dt*7);vp+=(-y*f*.55-vp)*Math.min(1,dt*7);if(!dr){a+=va*dt;p+=vp*dt}p=cl(p,-42,14);a=(a%360+360)%360;zo+=cl(zm-zo,-dt*2.6,dt*2.6);fr+=cl(-fr,-dt*1.2,dt*1.2);sikta(dt)}
  if(txt){txt.t+=dt;const n=RM?txt.s.length:Math.min(txt.s.length,Math.ceil(txt.t*38));if(n!==txt.n_){txt.n_=n;const b=document.createElement("span"),c=document.createElement("span");b.textContent=txt.s.slice(0,n);c.textContent=txt.s.slice(n);c.style.opacity=0;$("toT").replaceChildren(b,c);$("toN").textContent=txt.n}if(txt.t>txt.d){txt=null;$("toT").textContent=$("toN").textContent="";if(ko.length)saga(...ko.shift())}}
  /* vinden, någon gång */if(Math.random()<dt*.05)noise(2.2,380,.035);if(!iDag()&&Math.random()<dt*.03){tone(420,.34,"sine",.02,390);tone(410,.6,"sine",.024,350,.5)}}
 /* bilden just nu, till R3.scen() */
 function scen(){const A=a*G_,Q=p*G_,f=[Math.sin(A),-Math.cos(A)],r=[Math.cos(A),Math.sin(A)],u=mj(zo),bak=TORNK.bak*(1-u)-74*u,sid=TORNK.sid*(1-u),c=Math.cos(Q),v=mj(fr),X=TX-f[0]*(bak*(1-v)-86*v)+r[0]*sid*(1-v),Z=TZ-f[1]*(bak*(1-v)-86*v)+r[1]*sid*(1-v),Y=TORNK.oga+16*(1-u)*(1-v)+8*v;
  SC.kam=[[X,Y,Z,X+f[0]*c*1000,Y+Math.sin(Q)*1000,Z+f[1]*c*1000]];SC.fov=TORNK.fov[0]+(TORNK.fov[1]-TORNK.fov[0])*u;SC.fig=u>.32||v>.2?[]:[{id:"roffe",w:"roffe",x:TX,y:TORNK.hojd+4,z:TZ,ry:Math.atan2(f[0],f[1]),arm:Math.abs(va)>14||rorT<.2?"racke":"skarm",arm2:"racke",vand:cl(va*.012,-.6,.6),nick:cl(-Q*.5,-.1,.3),lean:.1,mood:"lugn"}];return SC}
 /* ===== RISET OVER GRINDEN ===== */
 const grindN=()=>{const s=s_();return s.stig>1?"Gå stigen till Kyrkbyn":s.stig?"Dra undan riset":"Titta på rishögen"};
 function grind(){const s=s_();if(!s.stig){if(vila("ris",20,s.ris?"Fortfarande ris. Uppifrån tornet ser man nog var det leder.":"Ris."))return;s.ris++;noise(.3,1500,.1);return roffe(s.ris<2?"Ris. Upplagt. Någon vill inte ha besök. Det känner jag igen.":pick(["Det finns en grind under. Man skulle behöva se det här uppifrån.","En skylt med texten neråt. Någon har lagt den så."]))}if(s.stig===1)return void GOR.start("ris");ga()}
 function risT(q,dt,fas_,klar){const n=q.t/1.1|0;if(n!==q.n){q.n=n;noise(.5,1700,.16);noise(.3,700,.12,.2)}q.u=cl(q.t/3.3,0,1);if(q.t>3.5){const s=s_();s.stig=2;s.stigD=S.night;tone(300,.5,"sawtooth",.03,190);noise(.3,320,.2);roffe("En grind. Och en skylt. ”Kyrkbyn.” Den låg med ansiktet neråt.");save();klar()}}
 const risU=()=>{const q=P.gor;return s_().stig>1?1:q&&q.k==="ris"?q.u||0:0};
 /* ===== TILL FOTS ===== */
 const nej=()=>G.queue.length||G.order?"Ta hand om kön först.":G.time>EKO.stanger-TORNK.sent?"Det är för sent. Man hinner dit, men inte hem.":G.closing||G.slutar||G.over||incident()||P.boja||P.beast>0||G.hold>0||G.evB||G.ask||SAT.prat()||P.item?"Inte just nu.":"";
 function ga(){const h=nej();if(h)return toast(h);KYBL.fots()}
 /* från byn: stigen söderut */
 const stigN=()=>skogS()?"Gå stigen hem till gården":"Titta in på skogsstigen";
 function stigF(){if(skogS())return KYBL.hemFots();if(vila("bystig",16,"Skog. Den är kvar."))return;roffe(pick(["Den går rakt in i skogen. Där borta sticker det upp ett jakttorn över topparna.","Stigen går till gården. Vagnen står i stan. Det blir en lång natt.","Någon har krattat den. I en skog."]))}
 /* första gången: byn breder ut sig */
 const ankomst=()=>{const g=(x,y,z,a_,b,c)=>[KYB.X+x,y,z,KYB.X+a_,b,c],o={gata:1,utsikt:1,bg:"gata",djup:9000,foll:[0,-900,0,0],ps:420,smal:1,tj:1.15};return[Object.assign({},o,{fov:40,kam:[g(-2240,176,430,-760,176,-110),g(-2860,500,930,-560,170,-330)],kd:8.5,d:8.4,in_:1.2,r:"Kyrkbyn",r2:"Trettioen invånare. De andra ligger på kyrkogården.",liten:1,gor(){tone(196,4.4,"sine",.07);tone(294,4,"sine",.035,undefined,.2);tone(392,3.6,"sine",.022,undefined,.5);tone(494,3.2,"sine",.014,undefined,1.1)}}),Object.assign({},o,{fov:40,kam:[g(-1668,34,1120,-1590,58,300),g(-1668,30,1100,-1590,62,300)],kd:6,d:4.8,ut_:.5,w:"roffe",t:"Det ser ut som ett vykort. Det luktar som en ladugård.",fig:[{id:"roffe",w:"roffe",x:KYB.X-1716,z:946,y:-64,ry:Math.PI-.3,arm:"hips",arm2:"hips"}]})]};
 /* samma bild när man går ner till byn från kyrkan första gången */const visaByn=()=>{if(!R3)return;film([{svart:1,d:.2},{svart:1,d:.45,gor(){try{R3.utsikt()}catch(e){DG.felet("utsikten",e)}}},ankomst()[0]],()=>{R3.klipp()},1)};
 /* tangenter, mus och fingrar medan man tittar */
 function tangent(e){e.preventDefault();if(MAP[e.code])K[MAP[e.code]]=true;if(e.repeat)return;if(e.code==="Space"||e.code==="Enter")kisa();else if(e.code==="KeyE"||e.code==="Escape")ner()}
 {const id=n=>document.getElementById(n),e=id("torn");e.addEventListener("pointerdown",v=>{if(v.target.closest("button"))return;dr={id:v.pointerId,x:v.clientX,y:v.clientY,l:0};try{e.setPointerCapture(v.pointerId)}catch(_){}});e.addEventListener("pointermove",v=>{if(!dr||dr.id!==v.pointerId||fas!=="vy"||F)return;const k=.13*(1-.68*zo),dx=v.clientX-dr.x,dy=v.clientY-dr.y;dr.x=v.clientX;dr.y=v.clientY;dr.l+=Math.abs(dx)+Math.abs(dy);a-=dx*k;p+=dy*k;va=vp=0;rorT+=.02});const s=v=>{if(dr&&dr.id===v.pointerId)dr=null};e.addEventListener("pointerup",s);e.addEventListener("pointercancel",s);e.addEventListener("wheel",v=>{v.preventDefault();if((v.deltaY<0)!==!!zm)kisa()},{passive:false});id("toK").onclick=kisa;id("toU").onclick=ner}
 return{upp,steg,pose,oppna,stang,ner,kisa,tick,scen,tangent,grind,grindN,risT,risU,ga,nej,stigN,stigF,ankomst,visaByn,hitta,mal,get t(){return t},get fa(){return fa},get fas(){return fas},get lys(){return lys||(s_().stig>0?1:0)},get lyser(){return!!F&&!!F.L[F.i].lys},get nu(){return nu&&nu.id},get F(){return F},/* för testet */titta(v,h=-14,z=0){a=v;p=h;zo=zm=z;hall=0},get vy(){return{a,p,zo}},get txt(){return txt}}})();
stigPL(STIG.torn[0],STIG.torn[1]+TORNK.fot+10,[STIG.torn[0]-22,STIG.torn[0]+22,STIG.torn[1]+TORNK.fot-4,STIG.torn[1]+TORNK.fot+4],42,"Klättra upp i jakttornet",()=>TORNET.upp());
stigPL(STIG.grindN[0],STIG.grindN[1]+18,[STIG.grindN[0]-30,STIG.grindN[0]+30,STIG.grindN[1]+4,STIG.grindN[1]+10],46,()=>TORNET.grindN(),()=>TORNET.grind());
/* rishögen syns inte på kartan förrän stigen är sedd uppifrån */GARDPL[GARDPL.length-1].hemlig=()=>!(S.by&&S.by.stig);
