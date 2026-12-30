/* ===== LJUDBILDEN: regnet, vinden och musiken på varje plats =====
   LJB.plats() är "stad", "gard", "skog" eller "stuga". Stadens låt ligger kvar i music() i main.js, de andra spelas här och tonar in och ut.
   Regnet: niva() ger volymen [regn, vind, hur ljust det låter]. Det hörs när det börjar, sedan vänjer man sig (vana) och det drar sig undan. Uppehåll är tyst. Under tak är det dovt.
   Spelaren väljer själv styrkan i pausmenyn: S.volR för regn och vind, S.volM för musiken */
const LJBK={regn:.05,vind:.07,vana:.32,vantid:14,vagn:.45,inne:.1,meny:.3,paus:.25};
const LJB=(()=>{let buss={},vindG=null,va=1,forra="",pT={gard:0,skog:0,stuga:0,kyrka:0},pI={gard:0,skog:0,stuga:0,kyrka:0},spr=2,fagel=5;
 const m2=m=>440*Math.pow(2,(m-69)/12),volM=()=>S&&S.volM!=null?S.volM:1,volR=()=>S&&S.volR!=null?S.volR:1;
 const plats=()=>{if(S&&mode!=="meny"&&iKB())return"kyrka";if(!S||mode==="meny"||!iSkog()||G.final&&!SLUT.frid())return"stad";if(P.in)return"gard";const X=P.x-WX,Z=Z0(P.y);return iStuga(X,Z)?"stuga":iSkogen(X,Z)?"skog":"gard"};
 function niva(dt=0){const n=VAD.nu,meny=mode==="meny",key=(meny?"":VAD.k)+(S&&S.omr);if(key!==forra){forra=key;va=1}va+=(LJBK.vana-va)*(1-Math.exp(-dt/LJBK.vantid));
  if(!meny&&(G.slutscen||G.final&&G.final.k==="A"))return[0,0,500];/* slut A har sin egen musik, och inget brus under den */const inne=!meny&&(plats()==="stuga"||P.dold)?1:meny?0:PUB.dov(),tak=(1-inne*(1-(!meny&&PUB.inU()>.5?0:LJBK.inne)))*(P.in&&!meny?LJBK.vagn:1),k=(meny?LJBK.meny:mode==="spel"?1:LJBK.paus)*volR(),by=.5+.5*Math.sin(T*.37)*Math.sin(T*.113+1);
  return[LJBK.regn*(meny?.75:n.regn)*va*tak*k*(.8+.2*by),meny?0:LJBK.vind*Math.max(0,n.vind-.3)*by*by*tak*k*(.5+va*.5),inne>.5?320:P.in?520:850]}
 function regn(dt){const[r,v,f]=niva(dt),k=1-Math.exp(-dt*2.2);rainG.gain.value+=(r-rainG.gain.value)*k;rainG.fl.frequency.value+=(f-rainG.fl.frequency.value)*k;if(!vindG){vindG=slinga(300,1.4,"bandpass")}vindG.gain.value+=(v-vindG.gain.value)*k;vindG.fl.frequency.value=260+90*Math.sin(T*.21)}
 const bus=k=>{if(buss[k])return buss[k];const g=AC.createGain(),f=AC.createBiquadFilter();f.type="lowpass";f.frequency.value={gard:1500,skog:1500,stuga:3200,rejv:900,kyrka:1300}[k];g.gain.value=0;f.connect(g).connect(MG);g.in=f;return buss[k]=g};
 /* en ton med mjuk början */
 function ton(k,f,d,ty,v,att=.012,at=0,vib=0){const t=AC.currentTime+at,o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,t);if(vib){const l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=5.2;lg.gain.value=f*vib;l.connect(lg).connect(o.frequency);l.start(t);l.stop(t+d+.05)}g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+att);g.gain.setValueAtTime(v,t+Math.max(att,d*.3));g.gain.exponentialRampToValueAtTime(.0005,t+d);o.connect(g).connect(bus(k).in);o.start(t);o.stop(t+d+.03)}
 function brus(k,d,f,v){const t=AC.currentTime,s=AC.createBufferSource(),b=AC.createBiquadFilter(),g=AC.createGain();s.buffer=NB;b.type="bandpass";b.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0005,t+d);s.connect(b).connect(g).connect(bus(k).in);s.start(t,Math.random());s.stop(t+d)}
 /* valsen: speldosan hos Styggen, och det som ligger kvar på gården i slut A. Sex åttondelar i takten, 0 är paus */
 const VALS=[[69,0,74,0,72,69],[70,69,67,0,65,0],[67,0,64,0,67,0],[65,64,62,0,0,0],[69,0,72,0,77,0],[76,74,72,0,67,0],[74,72,70,69,65,0],[64,0,69,0,0,0],[74,0,77,76,74,0],[70,0,74,0,70,67],[72,0,76,74,72,0],[69,0,65,0,0,0],[67,70,74,0,70,0],[69,0,65,0,62,0],[64,65,64,61,57,0],[62,0,0,0,0,0]],
  ACK=["dm","dm","c","dm","f","c","dm","am","dm","gm","c","f","gm","dm","a","dm"],TON_={dm:[50,57,62,65],c:[48,55,60,64],f:[53,57,60,65],am:[45,57,60,64],gm:[43,58,62,67],a:[45,57,61,64]};
 /* gården: mjukt knäppta ackord i F-dur, sex åttondelar i takten, och en lugn melodi med luft emellan. Åtta takter med melodi, åtta utan, åtta med och sedan tystnad. Inga vassa klanger */
 const GACK=[[41,53,57,60,65],[40,52,55,60,64],[38,50,57,62,65],[46,53,58,62,65],[41,53,57,60,65],[45,52,57,60,64],[46,53,58,62,65],[36,52,55,60,64]],GMEL=[[72,0,0,69,0,0],[67,0,0,0,0,0],[65,0,0,69,0,67],[65,0,0,0,0,0],[72,0,0,74,0,72],[69,0,0,0,0,0],[70,0,69,0,65,0],[67,0,0,0,0,0]],GHAND=[0,2,3,4,3,2];
 function gard(){const i=pI.gard++%(6*32),t=i/6|0,s=i%6;if(t>=26)return.36;const A=GACK[t%8],tyst_=t>=24;if(tyst_&&s)return.36;const h=(1+((i*7)%5-2)*.05);
  if(!s)ton("gard",m2(A[0]),2.6,"sine",.075,.02);ton("gard",m2(A[GHAND[s]]),1.5,"triangle",(s?.02:.026)*h,.012);ton("gard",m2(A[GHAND[s]]+12),.5,"sine",.004*h,.006);
  if(!tyst_&&(t<8||t>=16)){const m=GMEL[t%8][s];if(m){ton("gard",m2(m),2.2,"sine",.034,.05,.02,.0025);ton("gard",m2(m-12),1.8,"triangle",.012,.05,.02)}}return.36}
 /* skogen: långa mörka toner, en kulning långt bort med eko, och en uggla på natten */
 const DRON=[[45,52],[43,50],[41,48],[43,52]],KUL=[[[76,1.2],[79,.5],[76,1.7]],[[81,.8],[79,.4],[76,.4],[74,2]],[[69,.6],[74,.6],[76,2.2]],[[74,.5],[76,.5],[81,1.9],[79,1.2]]];
 function skog(){const i=pI.skog++,s=i%11;if(s===0){const D=DRON[(i/11|0)%4];for(const n of D)ton("skog",m2(n+12),13,"triangle",.03,4);ton("skog",m2(D[0]+24),12,"sine",.012,5,1,.003)}if(s===5&&Math.random()<.55){let at=0;for(const[m,d]of pick(KUL)){for(const[e,v]of[[0,.034],[.5,.013],[1,.006]])ton("skog",m2(m),d,"sine",v,.08,at+e,.006);at+=d*.86}}return 1}
 function djur(dt){if((fagel-=dt)>0)return;fagel=rnd(14,34);if(iDag()){const b=rnd(2300,3100);for(let i=0;i<4;i++)ton("skog",b*(1+i%2*.16),.09,"sine",.011,.01,i*.15)}else for(const[a,d]of[[0,.42],[.85,.16],[1.1,.16],[1.35,.62]])ton("skog",m2(66),d,"sine",.026,.05,a,.01)}
 /* stugan: gårdens vals som speldosa, och brasan */
 function stuga(){const i=pI.stuga++%(6*22),t=i/6|0,s=i%6;if(t<16){const m=VALS[t][s];if(m)ton("stuga",m2(m+12),1.7,"sine",.026,.004),ton("stuga",m2(m+24),.5,"sine",.006,.004);if(s===0)ton("stuga",m2(TON_[ACK[t]][0]+12),2,"sine",.026,.01)}return.4}
 /* kyrkbacken: ett harmonium långt bort, två toner i taget med mycket luft emellan. Tyst medan det sjungs */
 const KTON=[[45,57,64],[41,57,60],[43,55,62],[40,56,59],[45,57,60],[38,53,57],[40,52,59],[45,52,57]];
 function kyrka(){const i=pI.kyrka++%64,s=i%8;if(KYBL.M&&KYBL.M.k==="massa")return 1;if(s===0){const K=KTON[(i/8|0)%8];K.forEach((n,j)=>ton("kyrka",m2(n+(j?12:0)),6.4,"triangle",j?.016:.03,1.2,j*.12,.0015))}if(s===5&&i%24<16)ton("kyrka",m2(KTON[(i/8|0)%8][2]+(i%16<8?12:19)),3.2,"sine",.012,.5,0,.003);return.9}
 const SP_={gard,skog,stuga,kyrka};
 /* sant när platsen har egen musik, då är stadens låt tyst */
 function tick(dt){const p=plats(),tyst=G.hush||G.slutscen||G.combo||G.hell>0||hellUt()&&hellUt()<2.8,k=1-Math.exp(-dt*1.1);for(const q in SP_){const mal=q===p&&!tyst?(q==="skog"?1-.9*REJV.niva():1)*volM()*(mode==="spel"?1:.45):0,b=buss[q];if(!b&&!mal)continue;const g=bus(q);g.gain.value+=(mal-g.gain.value)*k;if(!mal){if(g.gain.value<.004)pI[q]=0;continue}pT[q]-=dt;if(pT[q]<-1)pT[q]=0;if(pT[q]<=0)pT[q]+=SP_[q]()}
  if(p==="skog"&&!tyst&&mode==="spel")djur(dt);if(p==="stuga"&&mode==="spel"&&(spr-=dt)<0){spr=rnd(.12,.9);brus("stuga",rnd(.02,.07),rnd(1300,2900),rnd(.03,.1))}/* rejvet hörs genom skogen: bara basen på håll, allt när man är framme */REJV.musik(dt,tyst?0:volM()*(mode==="spel"?1:.45),bus("rejv"));return p!=="stad"&&!G.combo}
 return{VALS,plats,niva,regn,tick,volM,volR,get va(){return va},buss:()=>buss,vana:()=>{va=LJBK.vana}}})();
