/* ===== TOALETTEN PÅ SISTA UTVÄGEN (PUBWC): allt där inne går att använda på riktigt =====
   P.wc är det Roffe gör: k "bas" (det lediga båset), "pis" (pissoaren) eller "tvatt" (handfatet eller tvättrännan). Han går dit själv, och spelaren kan avbryta med styrningen eller E.
   På toalettstolen sitter han med P.sitt (p.wc), så att figuren ritas som när han sitter annars. Han är alltid klädd, och dörren är stängd.
   Det går att göra hur många gånger som helst, men det hjälper bara en gång i WCK.vila sekunder. PUBWC.dorr() är 0 till 1 för båsdörren (pubgfx.js) */
const WCK={vila:90,sitt:9,pis:5.2,tvatt:3.4,kliv:120/* enheter i sekunden */};
const WCP={bas:{X:226-WCX,Z:WCM.bas[1],ry:Math.PI/2,v:[[WCM.xb+30,WCM.bas[1]],[256-WCX,WCM.bas[1]]]},pis:Z=>({X:229-WCX,Z,ry:-Math.PI/2,v:[[262-WCX,Z]]}),tvatt:X=>({X,Z:-1256,ry:Math.PI,v:[[X,-1236]]}),/* tvättrännan vid västra väggen: samma sak som handfatet */ranna:Z=>({X:243-WCX,Z,ry:-Math.PI/2,v:[[264-WCX,Z]]})};
const PUBWC=(()=>{
 const SUCK=["Äntligen ett rum utan kunder.","Lyset blinkar i takt med mitt liv.","Någon har ristat in ett klockslag. Jag vill inte veta.","Pappret är slut. Kvittot får duga.","Det drar. Från en vägg utan fönster."],KLAR=["Så. Ny människa. Nästan.","Lättare. Spolningen lät som en färja.","Det där blev kvällens lugnaste stund."],PISS=["Sikta. Stå still. Det är som att lägga senap.","Kakelplattan har en spricka. Jag brukar följa den.","Någon har skrivit ”du skulle ha gått hem”. I ögonhöjd."],TVATT=["Kallt vatten. Det finns bara kallt.","Spegeln är sprucken på rätt ställe.","Handdukarna är slut. Byxorna är inte det."],BANK=[["Är det någon där?","Nej."],["Skynda dig!","Jag har betalat för hela kvällen."],["Upptaget?","Vad tror du, Sherlock?"]];
 let d=0,dm=0;const px=()=>P.x-WX,pz=()=>Z0(P.y),satt=(X,Z)=>{P.x=WX+X;P.y=412+Z/KZ},fri=()=>!P.wc&&!P.lock&&!G.ask&&!P.dorr&&!(P.fall>0);
 const strila=v=>noise(.34,rnd(2300,3000),v),plask=()=>{noise(.5,1700,.06);tone(rnd(500,700),.12,"sine",.02,320)};
 function borja(k,q){if(!fri())return;for(const n in K)K[n]=false;const p=k==="bas"?WCP.bas:WCP[k](q);P.wc={k:k==="ranna"?"tvatt":k,p,fas:"ga",v:p.v.map(w=>w.slice()),t:0,u:0,r:0,hj:!((G.vila.wc||0)>T)};P.sitt=null;if(P.item==="ol")P.item=null}
 /* avbryter eller blir klar i förtid */function klar(){const w=P.wc;if(!w)return;if(w.fas==="gor"&&w.t>.8)w.fas="klar",w.t=0;else if(w.fas==="ga")slut()}
 function slut(){const w=P.wc;P.wc=null;if(w){P.sitt=null;const v=w.p.v[0];if(w.k!=="tvatt"||w.fas!=="ga")satt(v[0],v[1])}}
 function hjalp(w){if(!w.hj)return;G.vila.wc=T+WCK.vila;pat(w.k==="tvatt"?5:12);/* magen: hellre här än på gatan */const R=RUS.R;if(w.k==="bas"&&R.ill>.25){RUS.ulk(.8);R.ill=.08;R.ig=RUSK.ater;R.p*=.5;toast("Magen är tom. Det snurrar mindre nu.")}}
 function tick(dt){dm=Math.max(0,dm-dt);const w=P.wc;d=cl(d+cl((dm>0?1:0)-d,-dt*2.6,dt*3),0,1);if(!w)return;if(P.in||P.lock||P.fall>0||P.beast>0||G.lag||G.slakt||mode!=="spel"||!PUB.inne(P))return slut();w.t+=dt;const styr=K.left||K.right||K.up||K.down||K.ax||K.ay;P.mov=false;
  if(w.fas==="ga"||w.fas==="ut"){const q=w.v[0],X=px(),Z=pz();if(w.k==="bas"){if(Math.hypot(X-WCM.xb-30,Z-WCM.bas[1])<30||w.fas==="ut"||w.v.length<2)dm=.4;if(d<.75&&w.v.length<2)return}if(!q){if(w.fas==="ut")return slut();if(w.k==="bas"){P.sitt={p:{X:w.p.X,Z:w.p.Z,ry:w.p.ry,fr:[w.p.v[1]],wc:1},u:0,fr:[X,Z]};noise(.14,300,.1)}w.fas="gor";w.t=0;return}
   const l=Math.hypot(q[0]-X,q[1]-Z)||1,s=Math.min(l,WCK.kliv*dt);satt(X+(q[0]-X)/l*s,Z+(q[1]-Z)/l*s);P.mov=l>4;P.ph+=dt*12;if(l<4)w.v.shift();return}
  if(w.fas==="gor"){if(styr&&w.t>.9)return klar();
   if(w.k==="bas"){if(!w.a&&w.t>1.4){w.a=1;roffe(pick(SUCK))}if(!w.b&&w.t>3.2){w.b=1;plask()}if(!w.c&&w.t>4.6){w.c=1;if(Math.random()<.4){noise(.06,900,.3);noise(.06,900,.3,.18);RUS.samtal([[P,"Upptaget."]])}else plask()}if(w.t>WCK.sitt)klar();return}
   satt(w.p.X,w.p.Z);if(w.k==="pis"){if((w.r-=dt)<0&&w.t>.7&&w.t<WCK.pis-.7){w.r=.17;strila(.022)}if(!w.a&&w.t>1.2){w.a=1;if(Math.random()<.7)roffe(pick(PISS))}if(w.t>WCK.pis)klar()}
   else{if((w.r-=dt)<0&&w.t<WCK.tvatt-.4){w.r=.2;strila(.05)}if(!w.a&&w.t>1){w.a=1;toast(pick(TVATT))}if(w.t>WCK.tvatt)klar()}return}
  /* klar: spola, res sig, ut */if(w.t<.1&&!w.s){w.s=1;if(w.k!=="tvatt")PUB.spol();hjalp(w)}if(w.k==="bas"){if(w.t<.8)return;if(P.sitt){const q=P.sitt;P.sitt=null;satt(w.p.v[1][0],w.p.v[1][1]);void q}w.fas="ut";w.v=[w.p.v[0].slice()];w.t=0;if(!BIO.wc()&&Math.random()<.8)roffe(pick(KLAR));return}
  if(w.k==="pis"){if(w.t<.5)return;const Z=w.p.Z;P.wc=null;satt(258-WCX,Z);/* han glömmer händerna */if(!G.wcH){G.wcH=1;toast("Handfaten står längst in.")}return}P.wc=null}
 function pose(){const w=P.wc;if(!w||P.sitt)return null;if(P.mov)return null;const g=w.fas==="gor",p=w.p;if(w.k==="pis")return{ry:p.ry,arm:"knappt",arm2:"knappt",lean:-.05,rock:RM?0:Math.sin(T*1.3)*.03,hdx:g?.16:0};if(w.k==="tvatt")return{ry:p.ry,arm:"tend",arm2:"tend",tend:[Math.sin(T*9)*3,28],lean:.2,hdx:.2,twist:RM?0:Math.sin(T*9)*.03};return{ry:p.ry}}
 const nara=()=>{const w=P.wc;return w?w.fas==="gor"?{n:"Klar",f:klar}:null:undefined};
 return{borja,klar,slut,tick,pose,nara,dorr:()=>d,BANK}})();
