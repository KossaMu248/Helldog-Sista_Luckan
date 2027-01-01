/* ===== LÅTEN I BILEN (HOGV): hemresan från gården i slut A =====
   En inspelning med riktiga instrument (hogvagljud.js), gjord med verktyg/ljud/hogvag.py där noterna står. Rak hårdrock i A, 116 slag i minuten: gitarren ensam fyra takter, sedan vers, refräng, solo och refräng som går runt.
   Ägaren har godkänt låten och vill att den låter som riktiga instrument: byt aldrig tillbaka till uträknade toner.
   varm() packar upp den medan man är på gården. spela(M,pa) startar och stannar den i bussen M.ren, anropas varje bild av SLA.ljud() */
const HOGV=(()=>{let B=null,kAC=null,vantar=0,S_=null;
 const varm=()=>{if(!AC||kAC===AC&&(B||vantar))return;if(!AC.decodeAudioData)return;kAC=AC;B=null;vantar=1;const s=atob(HOGVLJ.mp3),u=new Uint8Array(s.length);for(let i=0;i<u.length;i++)u[i]=s.charCodeAt(i);const ac=AC;AC.decodeAudioData(u.buffer,b=>{if(kAC===ac){B=b;vantar=0}},()=>{vantar=0})};
 function spela(M,pa){if(pa&&S_)S_.av=0;/* mellan filmen och gatan är det tyst någon bild: då ska den inte börja om */if(!pa){if(S_&&!S_.av)S_.av=AC.currentTime;if(S_&&AC.currentTime-S_.av>.6){const{s,g,ac}=S_;S_=null;try{const t=ac.currentTime;g.gain.setValueAtTime(g.gain.value,t);g.gain.linearRampToValueAtTime(0,t+.8);s.stop(t+.9)}catch(e){}}return}if(S_&&S_.ac===AC)return;varm();if(!B)return;const s=AC.createBufferSource(),g=AC.createGain();s.buffer=B;s.loop=true;s.loopStart=HOGVLJ.in;s.loopEnd=HOGVLJ.ut;g.gain.value=1.15;s.connect(g).connect(M.ren);s.start();S_={s,g,ac:AC,av:0}}
 return{varm,spela,get redo(){return!!B},get pa(){return!!S_}}})();
