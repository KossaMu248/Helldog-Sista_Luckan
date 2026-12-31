/* ===== STADENS MUSIK (STADM) =====
   En lång låt i F-dur som ska gå att servera korv till hela natten: elpiano, varm bas och vibrafon. Pubens, kyrkans, gårdens, skogens och stugans musik ligger någon annanstans och är orörda.
   Samma låt alltid, men färgen följer dygnet och vädret: natt (sväng: gående bas, korta ackord mellan slagen, mjuka trummor och ett eget riff, ägaren tyckte att den gamla var för sömnig), dag (snabbast: stan är vaken, studsande bas, korta ackord och ett eget riff, ägaren tyckte att den gamla var för långsam), regnig dag (eget arrangemang i moll: halva trummorna, droppar i jämna åttondelar, pianot tar melodin), regnig natt (dovare, små droppar), snö (klockspel och lång efterklang).
   farg() ger [dag, regn, snö] 0 till 1. Den läses av en gång per takt. Byter dygnet eller vädret så att det behövs ett annat arrangemang (vilken()) börjar det vid nästa takt, annars märks det inte. Tonerna läggs ut efter ljudklockan (AC), aldrig efter bildrutorna: annars hackar takten.
   Trummorna är toner, aldrig brus. Regler: aldrig brus, aldrig fyrkant eller sågtand, aldrig en ton utanför ackordet eller F-durs fem toner. FORM är ordningen på delarna. Delar utan melodi är med flit: örat ska få vila */
const STADMK={bpm:[104,116],/* natt och dag */regn:[-6,-18],sno:-14,sving:[.62,.56],vol:.95,meny:.8,paus:.45,film:.55,nara:.14/* så svag blir den bredvid gatumusikanten */};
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
 /* nattens riff: bara på natten */
 DEL.E={a:["Dm","Dm","Gm","Gm","Bb","Am","Gm","C"],m:[
   [[74,0,0,74,0,72,69,0],[0,72,0,74,0,0,77,0],[74,0,0,74,0,72,70,0],[0,70,0,74,0,0,69,0],[77,0,0,77,0,74,72,0],[76,0,0,72,0,69,67,0],[70,0,69,0,67,0,65,0],[67,0,0,0,0,0,0,0]],
   [[69,72,0,74,0,0,72,0],[69,0,0,0,0,0,67,0],[70,74,0,77,0,0,74,0],[70,0,0,0,0,0,69,0],[74,0,77,0,0,74,0,72],[72,0,0,76,0,0,0,0],[74,0,0,70,0,67,0,65],[64,0,0,67,0,0,0,0]]]};
 /* dagens riff och brygga: bara på dagen */
 DEL.G={a:["F","Dm","Gm","C","F","Am","Bb","Cs"],m:[
   [[72,0,69,72,0,74,0,72],[69,0,0,67,69,0,0,0],[70,0,69,70,0,74,0,72],[67,0,0,64,67,0,0,0],[72,0,69,72,0,76,0,74],[72,0,0,76,0,0,72,0],[74,0,72,74,0,77,0,74],[72,0,70,0,67,0,0,0]],
   [[0,77,0,76,0,72,0,69],[74,0,0,72,0,69,0,0],[0,74,0,72,0,70,0,69],[67,0,70,0,72,0,0,0],[0,69,72,0,77,0,76,0],[76,0,72,0,67,0,0,0],[0,74,0,77,0,74,72,0],[74,0,0,70,0,67,0,0]]]};
 DEL.H={a:["Bb","Cs","Am","Dm","Gm","C","F","F"],m:[
   [[77,0,77,0,74,0,72,0],[74,0,0,72,0,0,70,0],[76,0,76,0,72,0,69,0],[74,0,0,69,0,0,72,0],[70,0,72,0,74,0,77,0],[76,0,74,0,72,0,67,0],[69,0,72,0,0,69,0,67],[65,0,0,0,0,0,0,0]],
   [[65,69,0,74,0,0,72,0],[70,0,0,67,0,0,0,0],[64,67,0,72,0,0,69,0],[69,0,0,65,0,0,0,0],[65,70,0,74,0,0,72,0],[70,0,0,67,0,64,0,0],[72,0,0,69,0,72,0,0],[77,0,0,0,0,0,0,0]]]};
 /* den regniga dagen */
 DEL.R={a:["Dm","Bb","Gm","Am","Dm","Bb","Gm","Cs"],m:[
   [[69,0,0,0,65,0,0,64],[62,0,0,0,0,0,65,0],[67,0,0,0,65,0,0,62],[64,0,0,0,0,0,67,0],[69,0,0,72,0,0,74,0],[72,0,0,0,69,0,0,0],[70,0,0,69,0,0,65,0],[67,0,0,0,0,0,0,0]],
   [[74,0,0,0,72,0,0,69],[70,0,0,0,0,0,69,0],[70,0,0,0,69,0,0,65],[67,0,0,0,0,0,64,0],[65,0,0,69,0,0,72,0],[74,0,0,0,72,0,0,0],[69,0,0,70,0,0,74,0],[72,0,0,0,0,0,0,0]]]};
 /* [del, melodi]: - är bara komp. Natten går på sitt riff, dagen på sitt, regnig dag i moll */
 const FORM={natt:["E-","E0","A0","B0","E1","A1","D0","C1","E0","B1","A-","D1"],dag:["G0","G1","H0","G0","A1","B0","G-","H1","G1","C0"],dagregn:["R0","R1","C0","R0","B1","R-","D1","R1"],dagsno:["A0","B0","R-","D0","C1","A1"]};
 const PENT=[65,67,69,72,74,77];
 let B=null,mal=0,naraT=0,naraV=0,F=[0,0,0],i=0,takt=0,form="natt",nasta=0,melPa=1;
 /* hur ljust det låter och hur mycket efterklang. Natten är lite öppnare och torrare, så att svänget hörs */const nt=()=>1-cl(F[0]/.4,0,1),LPF=()=>2500+1500*F[0]+700*nt()-900*F[1]+300*F[2],EKO_=()=>.3-.1*nt()+.1*F[1]+.2*F[2];
 const farg=()=>{if(!S||mode==="meny")return[0,.5,0];const n=VAD.nu;return[iDag()?cl((sol().d-.2)/.5,.25,1):0,cl(n.regn/.75,0,1),cl(n.sno/.5,0,1)]};
 const vilken=([d,r,s])=>d<=.4?"natt":s>.5?"dagsno":r>.45?"dagregn":"dag";
 function bygg(){const g=AC.createGain(),lp=AC.createBiquadFilter(),i=AC.createGain(),e=AC.createGain(),d=AC.createDelay(1),dl=AC.createBiquadFilter(),fb=AC.createGain(),ut=AC.createGain();lp.type=dl.type="lowpass";lp.frequency.value=2600;lp.Q.value=.3;dl.frequency.value=1500;dl.Q.value=.2;d.delayTime.value=.41;fb.gain.value=.34;ut.gain.value=.5;g.gain.value=0;
  i.connect(lp).connect(g).connect(MG);e.connect(d).connect(dl).connect(ut).connect(lp);dl.connect(fb).connect(d);return B={ac:AC,g,lp,i,e,fb}}
 /* en ton med mjuk början och lång svans. ek är hur mycket som går till efterklangen */
 function ton(f,t,d,v,att,ek=0,ty="sine"){const o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+att);/* klingar länge och dör sedan mjukt, annars blir det hål mellan takterna */if(d>.6)g.gain.exponentialRampToValueAtTime(v*.38,t+Math.max(att+.05,d*.6));g.gain.exponentialRampToValueAtTime(.0004,t+d);o.connect(g).connect(B.i);if(ek){const q=AC.createGain();q.gain.value=ek;g.connect(q).connect(B.e)}o.start(t);o.stop(t+d+.03)}
 const piano=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v,.012,.25);ton(f*2.001,t,d*.55,v*.2,.01);if(!window.GROV)ton(f*4,t,.22,v*.05,.004)},
  bas=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v,.02);ton(f*2,t,d*.7,v*.34,.02,0,"triangle")},
  vib=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v*.9,.014,.5);ton(f*4,t,d*.22,v*.09,.004,.2);if(!window.GROV)ton(f*1.0025,t,d*.9,v*.35,.02,.2)},
  klocka=(m,t,d,v)=>{const f=m2(m);ton(f,t,d,v*.7,.004,.7);ton(f*2.76,t,d*.3,v*.1,.003,.3)};
 /* nattens trummor: en mjuk duns som faller i tonhöjd, och ett litet trätick */
 const duns=(t,v)=>{const o=AC.createOscillator(),g=AC.createGain();o.frequency.setValueAtTime(118,t);o.frequency.exponentialRampToValueAtTime(48,t+.09);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.005);g.gain.exponentialRampToValueAtTime(.0004,t+.2);o.connect(g).connect(B.i);o.start(t);o.stop(t+.23)},
  tra=(f,t,v,d=.05)=>ton(f,t,d,v,.003,0,"triangle");
 /* basens fyra steg i takten: grundton, upp genom ackordet, och till sist den ackordton som ligger närmast nästa grundton */
 const grund=A=>A[0]<40?A[0]+12:A[0],gang=(A,N,q)=>{const r=grund(A);if(!q)return r;const L=[];for(let m=r-5;m<=r+12;m++)if(m!==r&&A.some(k=>(k-m)%12===0))L.push(m);const mal=q===1?r+4:q===2?r+7:grund(N)+(grund(N)>r?-2:2);return L.reduce((a,m)=>Math.abs(m-mal)<Math.abs(a-mal)?m:a)};
 /* längden på en åttondel nu, och hur sent de udda kommer */
 const slag=()=>60/(STADMK.bpm[0]+(STADMK.bpm[1]-STADMK.bpm[0])*F[0]+(STADMK.regn[0]+(STADMK.regn[1]-STADMK.regn[0])*F[0])*F[1]+STADMK.sno*F[2])/2;
 function steg(t,st){const L=FORM[form],del=L[(takt/8|0)%L.length],D=DEL[del[0]],b=takt%8,s=i%8,A=ACK[D.a[b]],[dag,regn,sno]=F,natt=1-cl(dag/.4,0,1),M=del[1]==="-"?null:D.m[+del[1]][b],h=rnd(.9,1.08);
  if(s%2)t+=st*2*(STADMK.sving[0]+(STADMK.sving[1]-STADMK.sving[0])*dag-.5);t+=rnd(0,.012);
  /* nattens sväng. I regn lite dovare, i snö nästan utan trummor */if(natt>.5){const N=ACK[D.a[(b+1)%8]],tr=(1-.3*regn)*(1-.75*sno)*h;if(s%2===0)bas(gang(A,N,s/2),t,st*2.1,(s?.074:.09)*h);if(s===0||s===4||s===7&&b%4===3)duns(t,(s===7?.05:.085)*tr);if(s===2||s===6)tra(392,t,.03*tr,.07);if(s===3||s===7||s===2||s===6)tra(1480,t,(s%2?.0045:.008)*tr,.035)}
  /* dagens puls: basen studsar, dunsen på ett och tre, trätick på två och fyra och ett lätt tickande som steg på trottoaren */else if(form==="dag"){const r=grund(A),N=ACK[D.a[(b+1)%8]];if(s===0)bas(r,t,st*2.3,.092*h);if(s===3)bas(r,t,st*.9,.06*h);if(s===4)bas(gang(A,N,2),t,st*1.7,.075*h);if(s===6)bas(gang(A,N,1),t,st*.9,.055*h);if(s===7)bas(gang(A,N,3),t,st*.9,.06*h);
   if(s===0||s===4||s===7&&b%2)duns(t,(s===7?.045:.08)*h);if(s===2||s===6){tra(440,t,.034*h,.07);tra(1480,t,.009*h,.035)}tra(2350,t,(s%2?.0036:.0022)*h,.022)}
  /* regnig dag: halva trummorna och en bas som ligger kvar */else if(form==="dagregn"){if(!s)bas(grund(A),t,st*4.6,.095*h);if(s===5)bas(gang(A,A,2),t,st*2.6,.06*h);if(!s)duns(t,.075*h);if(s===4){tra(330,t,.034*h,.09);tra(1250,t,.006*h,.04)}if(s===7&&b%2)duns(t,.04*h)}
  /* basen */else if(!s)bas(A[0]<40?A[0]+12:A[0],t,st*5.5,.1);else if(s===5&&(dag>.4||b%2))bas((A[0]<40?A[0]+12:A[0])+(b%4===3?0:D.a[b]==="CE"?3:7),t,st*2.6,.055*h);
  /* mattan: ackordet som en svag andning under allt, överlappar nästa takt */if(!s)for(const k of[1,3,4])ton(m2(A[k]),t,st*11.5,.0085*(1-.35*natt),st*2.2,.15,"triangle");
  /* ackorden: på natten ett mjukt anslag och ett svar, på dagen plockade ton för ton */
  if(form==="dag"){const P=[[0,3,5],[1,4],[0,3,6],[1,3,5]][b%4];if(P.includes(s))for(let k=1;k<5;k++)piano(A[k],t+k*.003,st*1.3,.021*h);if(s%2&&b%2)ton(m2(A[1+(s>>1)%4]+12),t,st*1.1,.011*h,.004,.2,"triangle")}
  else if(form==="dagregn"){/* dropparna: jämna åttondelar, uppifrån och ner genom ackordet */ton(m2(A[[4,3,2,1,3,2,4,2][s]]+(s===4?24:12)),t,.42,(s%4?.015:.02)*h,.004,.7);if(!s)for(let k=1;k<5;k++)piano(A[k],t+k*.02,st*7.4,.022*h)}
  else if(dag>.55&&b%4!==3){const p=[1,0,3,2,0,4,0,2][s];if(p)piano(A[p],t,st*3.4,.034*h)}
  else if(natt>.5){/* korta ackord mellan slagen */const P=[[0,3],[3,6],[0,3],[1,5]][b%4];if(P.includes(s))for(let k=1;k<5;k++)piano(A[k],t+k*.003,st*(s?1.7:2.4),(s?.024:.028)*h)}
  else if(!s||s===5&&b%2===0){const v=(s?.016:.026)*h;for(let k=1;k<5;k++)piano(A[k],t+k*(s?.004:.016),st*(s?3:7.6),v)}
  /* melodin. I regn och snö faller någon ton bort, aldrig den första i frasen */
  if(M){if(!s)melPa=b%4===0||Math.random()>.1*(1-natt)+.16*regn+.1*sno;const m=M[s];if(m&&melPa){const d=st*(s?4.4:6)*(1-.25*natt);if(form==="dagregn"){/* pianot sjunger i regnet */piano(m,t,d*1.1,.05*h);ton(m2(m),t+st*3,d*.8,.012*h,.02,.6)}else if(sno<.6)vib(m,t,d,(.046+.006*natt)*h*(1-sno*.6));if(sno>.3)klocka(m+12,t,d*1.2,.03*sno*h)}}
  /* i vilan: någon enstaka svarston ur de fem som alltid passar */else if((s===2||s===6)&&D.a[b]!=="Bm"&&Math.random()<.2+.2*natt)(sno>.5?klocka:vib)(pick(PENT)+(sno>.5?12:0),t,st*5,.022*h);
  /* regnet spelar med: höga små droppar ur ackordet */if(regn>.3&&form!=="dagregn"&&s%2&&Math.random()<.2*regn)ton(m2(A[1+(Math.random()*4|0)]+24),t,.5,.009*h,.004,.8);
  /* snön: ett svagt skimmer högt upp i början av varannan takt */if(sno>.3&&!s&&b%2===0)for(const k of[2,4])ton(m2(A[k]+12),t,st*14,.008*sno,1.2,.3);
   i++;if(s===7)takt++}
 function glid(){const m=farg(),ny=vilken(m);if(ny!==form){form=ny;takt=0;F=m}else F=F.map((v,k)=>v+(m[k]-v)*.34);const f=LPF();B.lp.frequency.setTargetAtTime(f,AC.currentTime,1.5);B.fb.gain.setTargetAtTime(EKO_(),AC.currentTime,1)}
 /* varje bildruta. pa är 0 när något annat spelar: då tonas den ut, och tar vid i samma takt när den kommer tillbaka */
 function tick(dt,pa){if(!AC)return;if(!B||B.ac!==AC){if(!pa)return;bygg();nasta=0;F=farg()}
  naraT-=dt;if(naraT<0)naraV+=(0-naraV)*Math.min(1,dt*1.2);
  mal=pa*LJB.volM()*STADMK.vol*(mode==="meny"?STADMK.meny:mode==="scen"?STADMK.film:mode==="spel"?1:STADMK.paus)*(1-(1-STADMK.nara)*cl(naraV,0,1));const g=B.g.gain;g.value+=(mal-g.value)*(1-Math.exp(-dt*(mal>g.value?.9:2.4)));if(!mal&&g.value<.004){g.value=0;nasta=0;return}if(AC.state!=="running"&&!window.OFFTEST)return;
  const nu=AC.currentTime;if(nasta<nu-.05)nasta=nu+.06;while(nasta<nu+.14){if(i%8===0)glid();const st=slag();steg(nasta,st);nasta+=st}}
 return{tick,farg,/* gatumusikanten spelar så här nära, 0 till 1 */nara(v){naraT=.6;naraV=Math.max(naraV,cl(v*4,0,1))},DEL,ACK,FORM,PENT,vilken,slag,get del(){return FORM[form][(takt/8|0)%FORM[form].length]},om(){i=takt=0;nasta=0},get F(){return F},set F(v){F=v},get mal(){return mal},get form(){return form},set form(v){form=v},/* för provet: lägger ut n sekunder på en gång */skriv(n){bygg();B.g.gain.value=STADMK.vol;i=takt=0;let t=.05;B.lp.frequency.value=LPF();B.fb.gain.value=EKO_();while(t<n){const st=slag();steg(t,st);t+=st}B=null}}})();
