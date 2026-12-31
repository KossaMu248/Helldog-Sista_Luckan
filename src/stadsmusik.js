/* ===== STADENS MUSIK (STADM) =====
   En lång, lugn låt i F-dur som ska gå att servera korv till hela natten: elpiano, varm bas och vibrafon. Pubens, kyrkans, gårdens, skogens och stugans musik ligger någon annanstans och är orörda.
   Samma låt alltid, men färgen följer dygnet och vädret: natt (långsam, mörk, sväng), dag (piggare, ljusare, plockade ackord), regn (dovare, glesare, små droppar), snö (klockspel och lång efterklang).
   farg() ger [dag, regn, snö] 0 till 1. Den läses av en gång per takt och glider, så inget byts tvärt. Tonerna läggs ut efter ljudklockan (AC), aldrig efter bildrutorna: annars hackar takten.
   Regler: aldrig brus, aldrig fyrkant eller sågtand, aldrig en ton utanför ackordet eller F-durs fem toner. FORM är ordningen på delarna. Delar utan melodi är med flit: örat ska få vila */
const STADMK={bpm:[74,86],regn:-6,sno:-8,sving:[.6,.54],vol:.95,meny:.8,paus:.45,film:.55,nara:.14/* så svag blir den bredvid gatumusikanten */};
const STADM=(()=>{
 const m2=m=>440*Math.pow(2,(m-69)/12);
 /* ackorden: bas, sedan fyra toner i mellanläget */
 const ACK={F:[41,57,60,64,67],Dm:[38,57,60,64,65],Gm:[43,58,62,65,69],C:[36,58,62,64,67],Cs:[36,58,62,65,67],Am:[45,55,60,64,67],Bb:[46,57,60,62,65],Bm:[46,55,58,61,65],CE:[40,55,60,62,67]};
 /* fyra delar om åtta takter. Två melodier till varje, åtta åttondelar i takten, 0 är paus */
 const DEL={
  A:{a:["F","Dm","Gm","C","Am","Dm","Gm","C"],m:[
   [[72,0,0,69,0,0,67,0],[69,0,0,0,0,65,0,0],[70,0,0,69,0,0,65,0],[67,0,0,0,0,0,0,0],[72,0,0,76,0,0,74,0],[72,0,0,69,0,0,0,0],[70,0,69,0,65,0,62,0],[64,0,0,0,0,0,0,0]],
   [[0,0,69,0,72,0,76,0],[74,0,0,72,0,0,0,0],[0,0,70,0,74,0,77,0],[76,0,0,74,0,0,0,0],[72,0,0,0,67,0,64,0],[65,0,0,0,0,0,0,0],[0,0,65,0,70,0,69,0],[67,0,0,0,0,0,0,0]]]},
  B:{a:["Bb","Am","Gm","F","Bb","Bm","Am","Cs"],m:[
   [[74,0,0,72,0,0,69,0],[72,0,0,0,67,0,0,0],[70,0,0,69,0,0,65,0],[69,0,0,0,0,0,0,0],[74,0,0,77,0,0,76,0],[73,0,0,0,70,0,0,0],[72,0,0,67,0,0,64,0],[67,0,0,0,65,0,0,0]],
   [[0,0,65,0,69,0,74,0],[72,0,0,0,0,0,0,0],[0,0,70,0,69,0,65,0],[67,0,0,0,0,0,0,0],[0,0,74,0,72,0,69,0],[70,0,0,0,0,0,0,0],[67,0,0,72,0,0,76,0],[74,0,0,0,72,0,0,0]]]},
  C:{a:["Dm","Bb","F","CE","Dm","Bb","Gm","Cs"],m:[
   [[77,0,0,0,76,0,72,0],[74,0,0,0,0,0,0,0],[72,0,0,0,69,0,67,0],[67,0,0,0,0,0,0,0],[65,0,0,69,0,0,72,0],[74,0,0,0,72,0,0,0],[70,0,69,0,65,0,0,0],[67,0,0,0,0,0,0,0]],
   [[69,0,0,72,0,0,0,0],[74,0,0,72,0,0,0,0],[69,0,0,67,0,0,0,0],[72,0,0,0,0,0,0,0],[69,0,0,72,0,0,77,0],[74,0,0,0,0,0,0,0],[70,0,0,74,0,0,69,0],[67,0,0,0,0,0,0,0]]]},
  D:{a:["Bb","Cs","Am","Dm","Gm","Cs","F","F"],m:[
   [[65,0,69,0,74,0,0,0],[72,0,0,0,70,0,67,0],[72,0,0,0,0,0,0,0],[69,0,0,65,0,0,0,0],[70,0,74,0,77,0,0,0],[74,0,0,0,72,0,67,0],[69,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0]],
   [[77,0,0,74,0,0,0,0],[72,0,0,70,0,0,0,0],[67,0,0,72,0,0,0,0],[69,0,0,0,0,0,0,0],[70,0,0,69,0,0,0,0],[67,0,0,65,0,0,0,0],[69,0,72,0,76,0,0,0],[72,0,0,0,0,0,0,0]]]}};
 /* [del, melodi]: -1 är bara komp. Natten börjar i moll och har mer luft, dagen är öppnare */
 const FORM={natt:["C0","A0","C-","B0","A1","D-","C1","B1","A-","D0"],dag:["A0","B0","A1","D0","C0","A-","B1","D1","A0","C1","B-"]};
 const PENT=[65,67,69,72,74,77];
 let B=null,mal=0,naraT=0,naraV=0,F=[0,0,0],i=0,takt=0,form="natt",nasta=0,melPa=1;
 const farg=()=>{if(!S||mode==="meny")return[0,.5,0];const n=VAD.nu;return[iDag()?cl((sol().d-.2)/.5,.25,1):0,cl(n.regn/.75,0,1),cl(n.sno/.5,0,1)]};
 function bygg(){const g=AC.createGain(),lp=AC.createBiquadFilter(),i=AC.createGain(),e=AC.createGain(),d=AC.createDelay(1),dl=AC.createBiquadFilter(),fb=AC.createGain(),ut=AC.createGain();lp.type=dl.type="lowpass";lp.frequency.value=2600;lp.Q.value=.3;dl.frequency.value=1500;dl.Q.value=.2;d.delayTime.value=.41;fb.gain.value=.34;ut.gain.value=.5;g.gain.value=0;
  i.connect(lp).connect(g).connect(MG);e.connect(d).connect(dl).connect(ut).connect(lp);dl.connect(fb).connect(d);return B={ac:AC,g,lp,i,e,fb}}
 /* en ton med mjuk början och lång svans. ek är hur mycket som går till efterklangen */
 function ton(f,t,d,v,att,ek=0,ty="sine"){const o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+att);/* klingar länge och dör sedan mjukt, annars blir det hål mellan takterna */if(d>.6)g.gain.exponentialRampToValueAtTime(v*.38,t+Math.max(att+.05,d*.6));g.gain.exponentialRampToValueAtTime(.0004,t+d);o.connect(g).connect(B.i);if(ek){const q=AC.createGain();q.gain.value=ek;g.connect(q).connect(B.e)}o.start(t);o.stop(t+d+.03)}
 const piano=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v,.012,.25);ton(f*2.001,t,d*.55,v*.2,.01);if(!window.GROV)ton(f*4,t,.22,v*.05,.004)},
  bas=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v,.02);ton(f*2,t,d*.7,v*.34,.02,0,"triangle")},
  vib=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v*.9,.014,.5);ton(f*4,t,d*.22,v*.09,.004,.2);if(!window.GROV)ton(f*1.0025,t,d*.9,v*.35,.02,.2)},
  klocka=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v*.7,.004,.7);ton(f*2.76,t,d*.3,v*.1,.003,.3)};
 /* längden på en åttondel nu, och hur sent de udda kommer */
 const slag=()=>60/(STADMK.bpm[0]+(STADMK.bpm[1]-STADMK.bpm[0])*F[0]+STADMK.regn*F[1]+STADMK.sno*F[2])/2;
 function steg(t,st){const L=FORM[form],del=L[(takt/8|0)%L.length],D=DEL[del[0]],b=takt%8,s=i%8,A=ACK[D.a[b]],[dag,regn,sno]=F,M=del[1]==="-"?null:D.m[+del[1]][b],h=rnd(.9,1.08);
  if(s%2)t+=st*2*(STADMK.sving[0]+(STADMK.sving[1]-STADMK.sving[0])*dag-.5);t+=rnd(0,.012);
  /* basen */if(!s)bas(A[0]<40?A[0]+12:A[0],t,st*5.5,.1);else if(s===5&&(dag>.4||b%2))bas((A[0]<40?A[0]+12:A[0])+(b%4===3?0:D.a[b]==="CE"?3:7),t,st*2.6,.055*h);
  /* mattan: ackordet som en svag andning under allt, överlappar nästa takt */if(!s)for(const k of[1,3,4])ton(m2(A[k]),t,st*11.5,.0085,st*2.2,.15,"triangle");
  /* ackorden: på natten ett mjukt anslag och ett svar, på dagen plockade ton för ton */
  if(dag>.55&&b%4!==3){const p=[1,0,3,2,0,4,0,2][s];if(p)piano(A[p],t,st*3.4,.034*h)}
  else if(!s||s===5&&b%2===0){const v=(s?.016:.026)*h;for(let k=1;k<5;k++)piano(A[k],t+k*(s?.004:.016),st*(s?3:7.6),v)}
  /* melodin. I regn och snö faller någon ton bort, aldrig den första i frasen */
  if(M){if(!s)melPa=b%4===0||Math.random()>.1+.16*regn+.1*sno;const m=M[s];if(m&&melPa){const d=st*(s?4.4:6);if(sno<.6)vib(m-(dag<.3&&m>74?12:0),t,d,.046*h*(1-sno*.6));if(sno>.3)klocka(m+12,t,d*1.2,.03*sno*h)}}
  /* i vilan: någon enstaka svarston ur de fem som alltid passar */else if((s===2||s===6)&&D.a[b]!=="Bm"&&Math.random()<.2)(sno>.5?klocka:vib)(pick(PENT)+(sno>.5?12:0),t,st*5,.022*h);
  /* regnet spelar med: höga små droppar ur ackordet */if(regn>.3&&s%2&&Math.random()<.2*regn)ton(m2(A[1+(Math.random()*4|0)]+24),t,.5,.009*h,.004,.8);
  /* snön: ett svagt skimmer högt upp i början av varannan takt */if(sno>.3&&!s&&b%2===0)for(const k of[2,4])ton(m2(A[k]+12),t,st*14,.008*sno,1.2,.3);
  i++;if(s===7){takt++;if(takt%8===0&&form!==(form=dag>.4?"dag":"natt"))takt=0}}
 function glid(){const m=farg();F=F.map((v,k)=>v+(m[k]-v)*.34);const f=2500+1500*F[0]-900*F[1]+300*F[2];B.lp.frequency.setTargetAtTime(f,AC.currentTime,1.5);B.fb.gain.setTargetAtTime(.3+.1*F[1]+.2*F[2],AC.currentTime,1)}
 /* varje bildruta. pa är 0 när något annat spelar: då tonas den ut, och tar vid i samma takt när den kommer tillbaka */
 function tick(dt,pa){if(!AC)return;if(!B||B.ac!==AC){if(!pa)return;bygg();nasta=0;F=farg()}
  naraT-=dt;if(naraT<0)naraV+=(0-naraV)*Math.min(1,dt*1.2);
  mal=pa*LJB.volM()*STADMK.vol*(mode==="meny"?STADMK.meny:mode==="scen"?STADMK.film:mode==="spel"?1:STADMK.paus)*(1-(1-STADMK.nara)*cl(naraV,0,1));const g=B.g.gain;g.value+=(mal-g.value)*(1-Math.exp(-dt*(mal>g.value?.9:2.4)));if(!mal&&g.value<.004){g.value=0;nasta=0;return}if(AC.state!=="running"&&!window.OFFTEST)return;
  const nu=AC.currentTime;if(nasta<nu-.05)nasta=nu+.06;while(nasta<nu+.14){if(i%8===0)glid();const st=slag();steg(nasta,st);nasta+=st}}
 return{tick,farg,/* gatumusikanten spelar så här nära, 0 till 1 */nara(v){naraT=.6;naraV=Math.max(naraV,cl(v*4,0,1))},DEL,ACK,FORM,PENT,om(){i=takt=0;nasta=0},get F(){return F},set F(v){F=v},get mal(){return mal},get form(){return form},set form(v){form=v},/* för provet: lägger ut n sekunder på en gång */skriv(n){bygg();B.g.gain.value=STADMK.vol;i=takt=0;let t=.05;B.lp.frequency.value=2500+1500*F[0]-900*F[1]+300*F[2];B.fb.gain.value=.3+.1*F[1]+.2*F[2];while(t<n){const st=slag();steg(t,st);t+=st}B=null}}})();
