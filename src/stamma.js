/* ===== RÖSTERNA: så låter folk när de pratar, och de särskilda tillfällena =====
   Alla pratar alltid med samma korta pip i sin egen tonhöjd (sp.v). Det är spelets röst och ska inte bytas: instrument, nynnande och mumlande stavelser är prövade och bortvalda av ägaren.
   Bara vid särskilda tillfällen låter det annorlunda, så att man lyssnar till. De är gjorda av samma pip, fast djupare, långsammare och med eko, så att de hör hemma i spelet:
     namnskylten: en duns och personens egna toner (STAMK, hej: [halvtoner från sp.v, när i sekunder]) · SARSK: de som alltid låter särskilt i film · val(): när man måste välja eller skriva under · vrål (lv över 3): en duns under
   Lägg inte till fler tillfällen i onödan: hörs det ofta märks det inte */
const STAMK={satan:{hej:[[0,0],[1,.2],[-5,.42]]},maggan:{hej:[[3,0],[0,.17],[-4,.36]]},grossen:{hej:[[0,0],[0,.16],[-7,.34]]},benny:{hej:[[0,0],[7,.11],[3,.24]]},borje:{hej:[[0,0],[0,.32]]},kent:{hej:[[0,0],[0,.13],[0,.26],[-2,.42]]},
 pant:{hej:[[0,0],[1,.12],[6,.3]]},polis:{hej:[[5,0],[0,.24],[5,.46]]},arne:{hej:[[0,0],[-2,.2],[-5,.4]]},hund:{hej:[[0,0],[-1,.14],[-6,.3]]}},
/* f: gånger den vanliga tonhöjden, takt: sekunder mellan pipen, d: hur länge de klingar, eko: styrkan på ekot */
SARSK={satan:{f:1,takt:.115,d:.19,eko:.42},gubben:{f:.8,takt:.15,d:.26,eko:.6},hund:{f:.9,takt:.1,d:.2,eko:.3}};
const STAM=(()=>{let kAC=null,EKO_=null,film_=null;
 const ekot=()=>{if(kAC===AC)return EKO_;kAC=AC;film_=null;const g=AC.createGain(),d=AC.createDelay(1),f=AC.createBiquadFilter(),b=AC.createGain();d.delayTime.value=.27;f.type="lowpass";f.frequency.value=900;b.gain.value=.42;g.connect(d).connect(f).connect(MG);f.connect(b).connect(d);return EKO_=g},
 buss=eko=>{const e=ekot(),g=AC.createGain();g.connect(MG);if(eko){const s=AC.createGain();s.gain.value=eko;g.connect(s).connect(e)}return g},
 pip=(B,f,d,ty,v,at,f2)=>{const t=AC.currentTime+at,o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.008);g.gain.exponentialRampToValueAtTime(.0006,t+d);o.connect(g).connect(B);o.start(t);o.stop(t+d+.02)},
 vem=sp=>Object.keys(SARSK).find(k=>SP[k]===sp)||(sp.n==="Ferm"||sp.n==="Satan"?"satan":"");
 function prata(sp,txt,lv=1,film=0){if(!AC||!txt)return;const s=film&&SARSK[vem(sp)],B=buss(s?s.eko:0),f=(sp.v||170)*(1+(lv>1?lv*.07:0)),v=Math.min(.2,.045+lv*.025),vral=lv>3;if(vral&&film)pip(B,72,.7,"sine",.3,0,36);
  /* särskilt: färre och längre pip, med en svag ton en oktav över så att de hörs även i en telefon */const n=s?Math.min(15,Math.ceil(txt.length*.3)):Math.min(26,txt.length*.55|0),st=s?s.takt:.072,hopp=s?txt.length/n:2;
  for(let i=0;i<n;i++){if(txt[i*hopp|0]===" ")continue;const h=f*(s?s.f*rnd(.95,1.06)*(1-.1*i/n):rnd(.9,1.14));pip(B,h,s?s.d:.075,vral?"sawtooth":"triangle",s?v*1.25:v,i*st);if(s)pip(B,h*2,s.d*.6,"sine",v*.35,i*st)}return B}
 /* repliker i film: nästa bild tystar den förra, så att den som hoppar framåt inte har pip på kö */
 const tyst=(s=.08)=>{if(film_&&kAC===AC)for(const b of film_){const t=AC.currentTime;b.gain.setValueAtTime(b.gain.value,t);b.gain.linearRampToValueAtTime(0,t+s)}film_=null},replik=(sp,t,lv)=>{const b=prata(sp,t,lv,1);if(b)(film_=film_||[]).push(b)};
 /* namnskylten */
 function skylt(w){const c=STAMK[w];if(!AC||!c)return false;const B=buss(.5),f=SP[w].v||170;pip(B,66,.8,"sine",.34,0,34);c.hej.forEach(([h,t],i,A)=>{const q=f*Math.pow(2,h/12),d=i===A.length-1?.6:.26;pip(B,q,d,w==="hund"?"sawtooth":"triangle",w==="hund"?.1:.15,.06+t);pip(B,q*2,d*.6,"sine",.045,.06+t)});return true}
 /* ett val eller ett papper att skriva under: två låga toner, den andra hänger kvar */
 function val(){if(!AC)return;const B=buss(.5);for(const[h,t,d]of[[147,0,.3],[110,.19,.8]]){pip(B,h,d,"triangle",.13,t);pip(B,h*2,d*.6,"sine",.04,t)}}
 /* sköterskan ropar på Roffe när han vaknar i båda sluten: en riktig röst med eko (skoterskaljud.js). i: vilket ord. Den som klickar sig fram hoppar till rätt ord, annars går inspelningen bara vidare */
 let RO=null,roB=null,roA=null;const roTyst=(s=.4)=>{if(RO&&RO.ac===AC){const t=AC.currentTime;RO.g.gain.setValueAtTime(RO.g.gain.value,t);RO.g.gain.linearRampToValueAtTime(0,t+s);RO.s.stop(t+s+.05)}RO=null};
 function ropa(i){if(!AC||!AC.decodeAudioData)return;const ac=AC,nar=i?SKOTLJ.ord[i][1]-.25:0,kor=()=>{if(AC!==ac)return;if(RO&&RO.ac===AC){const p=AC.currentTime-RO.t;if(Math.abs(p-nar)<.45)return;roTyst(.15)}const s=AC.createBufferSource(),g=AC.createGain();s.buffer=roB;g.gain.value=.95;s.connect(g).connect(MG);s.start(0,nar);RO={s,g,ac,t:AC.currentTime-nar}};
  if(roB&&roA===ac)return kor();const b=atob(SKOTLJ.mp3),u=new Uint8Array(b.length);for(let j=0;j<u.length;j++)u[j]=b.charCodeAt(j);ac.decodeAudioData(u.buffer,B=>{roB=B;roA=ac;if(FILM)kor()},()=>{})}
 return{prata,replik,tyst,skylt,val,vem,ropa,roTyst}})();
/* sekunder som namnet står ensamt innan personen börjar prata */const SKYLTV=.75;
