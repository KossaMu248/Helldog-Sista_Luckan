/* ===== RÖSTERNA: så låter folk när de pratar, och när en viktig person presenteras =====
   Alla mumlar påhittade stavelser medan texten skrivs, som i gamla plattformsspel (ägarens önskan: som Banjo-Kazooie). Ingen säger riktiga ord. Lugnt, mjukt och lite dystert.
   STAMK, en rad per person: s: stavelserna (mellanslag mellan), f: tonhöjd i Hz, k: kroppens storlek (1 vanlig man, högre är mindre och ljusare), g: sekunder mellan stavelserna, v: styrka,
     luft: viskande andning 0-1, skrov: hes och knarrig 0-1, mork: hur dov 0-1, mel: hur mycket tonen vandrar 0-1, nas: pratar i näsan 0-1, hej: det man hör under namnskylten.
   Stavelserna skrivs med bokstäverna i VOK och KON nedan. Dubbel vokal är en lång. Den som inte står i STAMK får en av rösterna i FOLKR efter sin sp.v.
   Ny viktig person: en rad i STAMK med hej, mer behövs inte */
const STAMK={
 roffe:{s:"guh muh doh böh nuh hmm",f:98,k:.97,g:.15,v:1,luft:.12,skrov:.35,mork:.35,mel:.35},
 satan:{s:"loh mah voh sah noo mmo",f:76,k:.9,g:.2,v:1,luft:.3,skrov:.12,mork:.45,mel:.2,hej:"mmm haa haa"},
 maggan:{s:"rah neh vah meh dah höh",f:158,k:1.1,g:.155,v:.9,luft:.3,skrov:.55,mork:.3,mel:.4,hej:"höh höh"},
 grossen:{s:"boh bröh moh goh duh bom",f:70,k:.84,g:.18,v:1.05,luft:.15,skrov:.3,mork:.45,mel:.3,hej:"bohh boh"},
 benny:{s:"da la ba je ma na ha",f:132,k:1.03,g:.118,v:.85,luft:.1,skrov:.1,mork:.2,mel:.8,hej:"ha laa"},
 borje:{s:"jaa haa",f:104,k:.95,g:.3,v:.9,luft:.2,skrov:.2,mork:.4,mel:.1,hej:"jaa haa"},
 kent:{s:"neh ni me ne nä mi",f:142,k:1.07,g:.13,v:.8,luft:.08,skrov:.1,mork:.15,mel:.15,nas:.8,hej:"mhmm nä"},
 pant:{s:"wä nä möö äh wöh ä",f:128,k:1.05,g:.17,v:.85,luft:.15,skrov:.2,mork:.25,mel:.9,nas:.4,hej:"ää äh"},
 polis:{s:"bah dah goh mah jo doh",f:108,k:.94,g:.145,v:.9,luft:.08,skrov:.2,mork:.25,mel:.15,hej:"hmm hmm"},
 polis2:{s:"deh ja ne mah le doh",f:176,k:1.13,g:.14,v:.8,luft:.15,skrov:.1,mork:.3,mel:.2},
 arne:{s:"jöh röh äh dö vöh nöö",f:112,k:.98,g:.175,v:.9,luft:.18,skrov:.5,mork:.3,mel:.6,hej:"nöö jöh"},
 hund:{s:"grr raoh gröh rrö",f:54,k:.74,g:.24,v:1.1,luft:.3,skrov:1,mork:.3,mel:.3,hej:"grrr raaoh"},
 gubben:{s:"hah loh hoo nah höh",f:92,k:.96,g:.24,v:.8,luft:.9,skrov:.4,mork:.35,mel:.2},
 prast:{s:"aah moo loh noo ah",f:96,k:.92,g:.23,v:.85,luft:.25,skrov:.05,mork:.45,mel:.5},
 bettan:{s:"veh la meh näh ro deh",f:182,k:1.14,g:.145,v:.85,luft:.2,skrov:.35,mork:.3,mel:.4},
 micke:{s:"möh eh böh nöh öh",f:110,k:.98,g:.19,v:.85,luft:.2,skrov:.4,mork:.4,mel:.25},
 uffe:{s:"buh gah duh roh ho",f:92,k:.9,g:.15,v:.9,luft:.12,skrov:.35,mork:.3,mel:.4},
 lasse:{s:"eh löh juh deh suh",f:116,k:1,g:.17,v:.8,luft:.2,skrov:.55,mork:.35,mel:.5},
 kada:{s:"la ne do li ma re",f:196,k:1.15,g:.13,v:.75,luft:.15,skrov:.05,mork:.3,mel:.7},
 siv:{s:"ne me ja nu le je",f:204,k:1.17,g:.14,v:.75,luft:.25,skrov:.2,mork:.3,mel:.4}},
FOLKR=[{s:"moh duh bah noh",f:96,k:.92,skrov:.35},{s:"neh muh da öh",f:118,k:1,skrov:.2},{s:"bäh vo nuh je",f:136,k:1.04,skrov:.15},{s:"na leh mu dö",f:172,k:1.12,skrov:.2},{s:"me la noh je",f:198,k:1.16,skrov:.1},{s:"ni ma he lo",f:222,k:1.2,skrov:.05}].map(o=>({g:.15,v:.5,luft:.2,mork:.4,mel:.35,...o})),
/* ute i spelet: max är högst antal stavelser i en replik, folk det samma för vanligt folk, paus sekunder mellan två vanliga, film högst antal i film. niva: hela styrkan */
PRATV={max:9,folk:4,paus:3.5,film:15,niva:.3};
const STAM=(()=>{let kAC=null,UT=null,BUF=new Map(),film_=null,nyss=new Map(),folkT=-99;const SR=22050,brus=()=>Math.random()*2-1,
 /* munnens former: tre resonanser i Hz. KON har också styrka, längd och sort (b: stängd och släpper, s: väser, h: bara luft, r: rullar) */
 VOK={a:[700,1150,2450],o:[430,760,2350],u:[330,900,2250],e:[500,1750,2500],i:[300,2150,2900],"ä":[640,1600,2450],"ö":[450,1330,2250]},
 KON={m:[250,900,2150,.42,.075],n:[260,1350,2400,.42,.07],b:[220,760,2150,.1,.05,"b"],d:[230,1650,2550,.1,.045,"b"],g:[230,1450,1950,.1,.055,"b"],w:[300,640,2200,.6,.06],l:[350,1150,2600,.6,.06],r:[430,1200,1650,.62,.075,"r"],j:[290,2050,2800,.6,.055],v:[270,1000,2150,.4,.055],h:[0,0,0,.34,.06,"h"],s:[300,1600,2500,.16,.07,"s"]};
 /* en stavelse: stämbanden ger pulser, munnen formar dem genom fyra resonanser som glider mellan bokstäverna */
 function mun(ord,c,lang=1){const L=[];for(let i=0;i<ord.length;i++){const q=ord[i],V=VOK[q],nu=L[L.length-1];if(V){if(nu&&nu.q===q){nu.d+=.1;continue}L.push({q,F:V,a:1,d:.088*lang})}else if(KON[q]){const K=KON[q];if(nu&&nu.q===q){nu.d+=.075;continue}/* h sist är bara ett mjukt slut */if(q==="h"&&i===ord.length-1){if(nu){nu.d+=.02;nu.slut=1}continue}L.push({q,F:K[0]?K:null,a:K[3],d:K[4],s:K[5]})}}
  L.forEach((o,i)=>{if(!o.F)o.F=(L[i+1]||L[i-1]||{F:VOK.a}).F||VOK.a});let T=0;for(const o of L){o.t=T;T+=o.d}T+=.05;const n=T*SR|0,ut=new Float32Array(n),R=[0,1,2,3].map(()=>({a:0,b:0,c:0,y:0,z:0}));let j=0,fas=0,puls=0,jit=0,sk=1,A=0,l=0,m=0,tr=0,fo=0,B=[...L[0].F.slice(0,3)];const oq=.52+.3*c.luft+.1*c.mork,tilt=.9-.6*c.mork;let pk=0;
  for(let i=0;i<n;i++){const t=i/SR;while(j<L.length-1&&t>=L[j+1].t)j++;const o=L[j],br=t>T-.05;
   if(i%24===0){const g=1-Math.exp(-24/SR/(o.s==="b"?.008:.02));for(let q=0;q<3;q++)B[q]+=(o.F[q]-B[q])*g;for(let q=0;q<4;q++){const f=(q<3?B[q]:3350)*c.k*(c.nas&&q===0?1-.16*c.nas:1),bw=[70,95,150,260][q]*(1+.7*c.luft+(c.nas||0)*.7),r=Math.exp(-Math.PI*bw/SR),w=R[q];w.c=-r*r;w.b=2*r*Math.cos(2*Math.PI*f/SR);w.a=1-w.b-w.c}}
   /* stämbanden. skrov: pulserna är ojämna, och varannan är svagare */const f0=c.f*(1.05-.13*t/T)*(1+jit);fas+=f0/SR;if(fas>=1){fas-=1;puls++;jit=brus()*(.008+.035*c.skrov);sk=1-c.skrov*(.1+.4*(puls%2)+.25*Math.random())}
   const x=fas/oq,gl=fas<oq?(2*x-3*x*x)*sk:0,b_=brus();let k=gl*(o.s==="h"?.12:o.s==="s"?.25:1)+b_*(o.s==="h"?.16:o.s==="s"?.1:.012+.085*c.luft*(fas<oq?1:.35));
   if(o.s==="b"&&t-o.t>o.d-.009)k+=b_*.3;
   if(o.s==="r"||o.q==="r"){tr+=27/SR;k*=.62+.38*Math.cos(6.2832*tr)}
   /* läpparna lyfter de ljusa tonerna, annars låter det som under en kudde. mork mjuknar i toppen */{const q=k-.86*pk;pk=k;k=q*2+k*.12}fo+=(k-fo)*tilt;k=fo;const mal=br?0:o.a*(o.slut&&t>o.t+o.d*.6?.6:1);A+=(mal-A)*(1-Math.exp(-1/SR/(br?.016:o.s==="b"?.004:.011)));let y=k*A;for(const w of R){const v=w.a*y+w.b*w.y+w.c*w.z;w.z=w.y;w.y=v;y=v}ut[i]=y}
  let e=0;for(const v of ut)e+=v*v;e=Math.sqrt(e/n);let p=0;for(const v of ut)p=Math.max(p,Math.abs(v));const g=Math.min(.9/(p||1),.2/(e||1));for(let i=0;i<n;i++)ut[i]*=g*Math.min(1,(n-i)/200);return ut}
 const buf=(c,o,lang)=>{let M=BUF.get(c);if(!M)BUF.set(c,M={});const k=o+(lang||"");if(!M[k]){const d=mun(o,c,lang),b=AC.createBuffer(1,d.length,SR);b.getChannelData(0).set(d);M[k]=b}return M[k]};
 /* gemensam utgång: mjukt filter och en liten aning rum */
 function ut(){if(kAC===AC)return UT;kAC=AC;BUF=new Map();film_=null;nyss=new Map();folkT=-99;const g=AC.createGain(),f=AC.createBiquadFilter(),h=AC.createBiquadFilter(),c=AC.createConvolver(),r=AC.createGain(),n=AC.sampleRate*.7|0,b=AC.createBuffer(1,n,AC.sampleRate),d=b.getChannelData(0);f.type="lowpass";f.frequency.value=3300;f.Q.value=.4;h.type="highpass";h.frequency.value=105;/* munnen ska höras även i en telefons högtalare */const m=AC.createBiquadFilter();m.type="highshelf";m.frequency.value=650;m.gain.value=10;let l=0;for(let i=0;i<n;i++){l+=(brus()-l)*.3;d[i]=i<AC.sampleRate*.012?0:l*Math.pow(1-i/n,3)}c.buffer=b;r.gain.value=.3;g.connect(h).connect(m).connect(f);f.connect(MG);f.connect(c).connect(r).connect(MG);
  /* rösterna räknas fram en person i taget, så att inget hackar när någon börjar prata */const ac=AC;[...Object.values(STAMK),...FOLKR].forEach((k,i)=>setTimeout(()=>{if(AC===ac)for(const o of k.s.split(" "))buf(k,o)},300+i*120));return UT=g}
 const buss=v=>{const g=AC.createGain();g.gain.value=v;g.connect(ut());return g},tona=(g,s)=>{const t=AC.currentTime;g.gain.cancelScheduledValues(t);g.gain.setValueAtTime(g.gain.value,t);g.gain.linearRampToValueAtTime(0,t+s)},
 spela=(B,b,at,r,v)=>{const s=AC.createBufferSource(),g=AC.createGain(),t=AC.currentTime+at;s.buffer=b;s.playbackRate.value=r;g.gain.value=v;s.connect(g).connect(B);s.start(t);return b.duration/r};
 /* vem är det? Ferm har flera skepnader men alltid samma röst */let VEM=null;const vem=sp=>{if(!VEM)VEM=new Map(Object.keys(STAMK).filter(k=>SP[k]).map(k=>[SP[k],STAMK[k]]));return VEM.get(sp)||VEM.get(sp.bas)||(sp===SP.badroffe||sp===SP.sjukroffe?STAMK.roffe:sp.n==="Ferm"||sp.n==="Satan"?STAMK.satan:null)},
 folkrost=v=>FOLKR[v<115?0:v<145?1:v<180?2:v<215?3:v<245?4:5];
 /* raden blir stavelser: [tid, sist i ordet?, sist i meningen?]. En per vokal, med pauser där texten har pauser */
 function takt(txt,g,max){const L=[];let t=0;for(const o of txt.split(/\s+/)){const n=(o.match(/[aeiouyåäöé]/gi)||[1]).length,s=/[.!?…]$/.test(o);for(let i=0;i<n&&L.length<max;i++){L.push([t,i===n-1,s&&i===n-1]);t+=g*(.9+.2*Math.random())}if(L.length>=max)break;t+=g*(s?1.3:/[,:;]$/.test(o)?.9:.22)}return L}
 function prata(sp,txt,lv=1,film=0){if(!AC||!txt)return;const nu=AC.currentTime,eg=vem(sp),f=nyss.get(sp);ut();if(!film&&!eg&&lv<3){if(nu-folkT<PRATV.paus)return;folkT=nu}
  const c=eg||folkrost(sp.v||170),vral=lv>3,S=c.s.split(" "),L=takt(txt,c.g*(vral?.9:lv>1?.93:1),film?PRATV.film:eg?PRATV.max:PRATV.folk);if(!L.length)return;
  /* samma person avbryter sig själv i stället för att prata i munnen på sig */if(f&&f.t>nu)tona(f.B,.05);const B=buss(PRATV.niva*c.v*(film?1:.75)*(vral?1.9:lv>2?1.4:lv>1?1.15:1)),n=L.length,fraga=/\?\s*$/.test(txt),egen=eg?1:.95+.1*(((sp.v||170)*7)%10)/10;if(nyss.size>60)nyss.clear();nyss.set(sp,{B,t:nu+L[n-1][0]+.4});
  let fo=-1,vag=Math.random()*6;L.forEach(([t,ord,men],i)=>{let j=Math.random()*S.length|0;if(j===fo)j=(j+1)%S.length;/* den som bara har två stavelser säger dem i tur och ordning */if(S.length===2)j=i%2;fo=j;const u=i/Math.max(1,n-1);let r=egen*(1.05-.1*u)*(1+c.mel*(.1*Math.sin(vag+i*1.1)+.07*brus()))*(1+.015*brus());if(men)r*=fraga?1.17:.9;if(vral)r*=1.28;else if(lv>2)r*=1.12;spela(B,buf(c,S[j],men&&!fraga?1.5:0),t,r,(ord?.9:1)*(.88+.2*Math.random()))});return B}
 /* repliker i film: nästa bild tystar den förra, så att den som hoppar framåt inte har röster på kö */
 const tyst=(s=.08)=>{if(film_&&kAC===AC)for(const b of film_)b&&tona(b,s);film_=null},replik=(sp,t,lv)=>{const b=prata(sp,t,lv,1);if(b)(film_=film_||[]).push(b)};
 /* namnskylten: en mjuk duns, och så personens eget läte */
 function skylt(w){const c=STAMK[w];if(!AC||!c||!c.hej)return false;const B=buss(PRATV.niva*1.25*c.v);tone(60,.5,"sine",.16,40);let t=.08;c.hej.split(" ").forEach((o,i,A)=>{const sist=i===A.length-1;t+=spela(B,buf(c,o,sist?1.7:1.2),t,sist?.93:1.04,1)*.92});return true}
 return{prata,replik,tyst,skylt,takt,vem,mun,varm:ut}})();
/* sekunder som namnet står ensamt innan personen börjar prata */const SKYLTV=.75;
