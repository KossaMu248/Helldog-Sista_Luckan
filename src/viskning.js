/* ===== VISKNINGEN ===== Hans röst utan honom: ord på en riven bläckremsa. Aldrig namn, tecken eller förklaring. viska() i satan.js räknar och lägger in raden här, resten är hur den syns och hörs.
   En i taget, aldrig samtidigt med ett annat meddelande: den väntar högst vanta sekunder och faller sedan bort */
const VISK={vanta:6,in:.7,ut:.6,stanna:3,fri:30,per:.05,tak:6.5,/* var mitten ligger, del av höjden: dator, stående och liggande telefon */y:{dator:.76,staende:.64,liggande:.62},topp:.12,steg:.02,luft:8,/* hur mycket annat ljud är kvar medan han viskar */ljud:.6,/* har så här stor del synts räknas den som läst */last:.6,
 rutor:["talk","cook","rad","klart","order","act","keys","map","spak","fbt","tbt","danb","stang","fh","mission","stat","bStat","hK","sand","chat","ladd","toast","ort","pip"]},
VSK=(()=>{let K=null,nu=null,kT=0,LV=null,AV=null;
 const el=()=>$("visk"),syns=id=>{const e=$(id);if(!e||e.closest("[hidden]"))return null;const r=e.getBoundingClientRect();if(r.width<3||r.height<3)return null;const s=getComputedStyle(e);return s.visibility==="hidden"||s.display==="none"?null:r},
  /* läget passar inte längre: han är tyst hos Styggen, på kyrkbacken och när något stort händer */
  stopp=()=>mode!=="spel"||HOS.inne()||iKB()||!!FILM||!!G.lag||!!G.slakt||!!G.strid||!!G.combo||!!G.kok||!!G.bscen||!!G.over||!!G.final||!!G.supt||G.hell>0||P.beast>0,
  upptaget=()=>!!G.ask||!$("toast").hidden||!!syns("ort")||!!syns("pip"),
  tid=t=>Math.min(VISK.tak,VISK.stanna+Math.max(0,t.length-VISK.fri)*VISK.per)+VISK.in+VISK.ut;
 /* kön som rutor på skärmen, så att ingen kund får orden över sig */
 const folk=s=>{const L=[];if(R3&&R3.proj)for(const c of G.queue){/* bara de som står där */if(c.gone||!at(c))continue;const a=R3.proj(c.x,150,Z0(c.y)),b=R3.proj(c.x,0,Z0(c.y)),h=(b[1]-a[1])*s.height,x=s.left+a[0]*s.width,y=s.top+a[1]*s.height;if(h>5)L.push({left:x-h*.17,right:x+h*.17,top:y,bottom:y+h})}return L};
 const over=(a,b,m)=>Math.max(0,Math.min(a.right,b.right+m)-Math.max(a.left,b.left-m))*Math.max(0,Math.min(a.bottom,b.bottom+m)-Math.max(a.top,b.top-m));
 /* platsen är fast: strax under kön, ovanför knapparna. Ligger något där flyttas den uppåt, aldrig nedåt. kon: ta även hänsyn till kön, bara när den börjar */
 function plats(kon){const e=el(),s=$("stage").getBoundingClientRect();if(kon){/* remsan är inte bredare än orden */e.style.width="";e.style.left=s.left+s.width/2+"px";const r=document.createRange();r.selectNodeContents(e);e.style.width=Math.ceil(r.getBoundingClientRect().width+2*parseFloat(getComputedStyle(e).paddingLeft))+3+"px"}const w=e.offsetWidth,h=e.offsetHeight,pk=document.body.classList.contains("touch"),y0=VISK.y[!pk?"dator":s.height>s.width?"staende":"liggande"],R=[...VISK.rutor.map(syns),/* orden vid köttet på grillen */...[...$("slots").children].map(q=>q.getBoundingClientRect())].filter(q=>q&&q.width>2),F=kon?folk(s):[],m=s.left+s.width/2;let bast=null;
  for(let y=nu&&!kon?nu.y:y0;y>=VISK.topp;y-=VISK.steg){const c=s.top+y*s.height,r={left:m-w/2,right:m+w/2,top:c-h/2,bottom:c+h/2},k=R.reduce((n,q)=>n+over(r,q,VISK.luft)*50,0)+F.reduce((n,q)=>n+over(r,q,2),0);if(!bast||k<bast.k-1)bast={k,y,c};if(k<=0)break}
  if(!bast)return;if(nu){nu.y=bast.y;nu.s=innerWidth+"x"+innerHeight}e.style.left=m+"px";e.style.top=bast.c+"px"}
 /* allt annat ljud sänks. Viskningen har en egen väg förbi */
 function ljud(){if(!AC)return;if(AV!==AC){AV=AC;LV=AC.createGain();LV.connect(LJF)}LV.gain.value=S.vol;dov(1);const m=MG;MG=LV;try{noise(.9,1500,.05);tone(74,1.1,"sine",.045,62)}finally{MG=m}}
 const dov=p=>{if(AC&&DUCK)DUCK.gain.setTargetAtTime(p?VISK.ljud:1,AC.currentTime,p?.22:.45)};
 const ljus=p=>{el().classList.toggle("pa",!!p);$("viskV").classList.toggle("pa",!!p)};
 function visa(k){const e=el();nu={k,t:0,d:tid(k.t),y:1};e.textContent=k.t;e.hidden=false;plats(1);void e.offsetWidth;ljus(1);ljud();G.viskT=nu.d}
 /* bort direkt: orden får inte ligga kvar över något annat */
 function bort(){K=null;if(nu){nu=null;dov(0)}ljus(0);el().hidden=true;G.viskT=0}
 function ny(t,kan){const k={t,kan,v:VISK.vanta};if(nu||stopp()||upptaget())K=k;else visa(k)}
 /* ett annat meddelande kommer: det går före. Har orden inte hunnit läsas kommer de tillbaka */
 function vik(){if(!nu)return;const k=nu.k,l=nu.t>=nu.d*VISK.last,q=K;bort();K=q||(l?null:Object.assign(k,{v:VISK.vanta}))}
 function tick(dt){if(nu){nu.t+=dt;G.viskT=Math.max(0,nu.d-nu.t);if(stopp()||nu.t>=nu.d)return void(stopp()?bort():(el().hidden=true,ljus(0),nu=null,G.viskT=0));if(G.viskT<VISK.ut&&el().classList.contains("pa")){ljus(0);dov(0)}else if((kT-=dt)<0){kT=.15;plats(nu.s!==innerWidth+"x"+innerHeight)}return}
  if(!K)return;if(stopp()||(K.v-=dt)<0||K.kan&&!K.kan())return void(K=null);if(!upptaget()){const k=K;K=null;visa(k)}}
 return{ny,tick,bort,vik,/* en fråga väntar tills han har viskat klart */har:()=>!!(nu||K),get nu(){return nu&&nu.k.t},get vantar(){return K&&K.t},plats}})();
