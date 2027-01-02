/* ===== VAD FOLK HÅLLER PÅ MED INNAN BILEN KOMMER =====
   I finalen i slut A lever landet som vanligt när DeSoton dyker upp: de pratar, kramas, hänger tvätt, sopar, plockar potatis, väntar på bussen och dricker en öl. Först när bilen är nära släpper de allt och springer.
   SYS.A är sysslorna, alltid två personer (i 0 och 1): dx och dz från mitten (dz bort från vägen), ry åt vilket håll (1 är mot den andre, 0 mot vägen, 2 bort från vägen), och armar, saker och rörelser som funktioner av tiden. sak är det som står där: byggs i SYSG() och flyttas dit det behövs med SYS.till().
   Används av filmerna (SALVA och LIV i fard.js) och när spelaren kör (fly() i slutA.js) */
const SYS=(()=>{const s=Math.sin,PI=Math.PI,pool={},nr={},
 A=[
  /* pratar */{p:[{dx:-23,ry:1,arm:t=>s(t*1.3)>.1?"palm":"hips",arm2:"hips",nick:t=>.07*s(t*3.1)},{dx:23,ry:1,arm:"cross",arm2:"cross2",nick:t=>.06*s(t*2.3+1)}]},
  /* kramas */{p:[{dx:-12.5,ry:1,arm:"kram",arm2:"kram",lean:.09,nick:.12,rock:t=>.05*s(t*1.7)},{dx:12.5,ry:1,arm:"kram",arm2:"kram",lean:.09,nick:.12,rock:t=>-.05*s(t*1.7)}]},
  /* hänger tvätt */{sak:"tvatt",p:[{dx:-30,ry:2,arm:t=>s(t*1.9)>-.3?"up":"offer",arm2:t=>s(t*1.9+.5)>-.3?"up":"offer",nick:-.12},{dx:44,ry:1,arm:"bara",arm2:"bara",item:"tkorg"}]},
  /* sopar, och en som bär vatten */{p:[{dx:-28,ry:0,arm:"down",arm2:"down",item:"kvast"},{dx:36,ry:1,arm:"down",arm2:"hips",item:"vhink",nick:.1}]},
  /* väntar på bussen */{sak:"buss",p:[{dx:-26,ry:0,arm:"ficka",arm2:t=>s(t*.9)>0?"klocka":"ficka",nick:t=>s(t*.9)>0?.22:0},{dx:20,ry:0,arm:"phone",arm2:"ficka",item:"phone",rock:t=>.03*s(t*1.1)}]},
  /* plockar potatis */{sak:"korg",p:[{dx:-38,ry:1,kna:1,lean:t=>.3+.12*s(t*2.2),arm:"offer",arm2:"offer",nick:.3},{dx:50,ry:1,arm:"down",arm2:"hips",item:"vhink",nick:.16}]},
  /* en öl över gärdsgården */{p:[{dx:-22,ry:1,arm:t=>s(t*1.1)>.5?"drick":"hold",arm2:"ficka",item:"ol"},{dx:22,ry:1,arm:t=>s(t*1.1+2)>.4?"drick":"hold",arm2:"hips",item:"ol",nick:t=>.05*s(t*2.9)}]},
  /* röker mot väggen, och en som pratar i telefon */{p:[{dx:-34,ry:2,arm:t=>s(t*.8)>.3?"rok":"down",arm2:"ficka",item:"cigg",nick:t=>s(t*.8)>.3?-.05:.1},{dx:38,ry:0,arm:"ear",arm2:t=>s(t*1.4)>.2?"palm":"hips",item:"phone",nick:t=>.08*s(t*2.6)}]},
  /* dansar till musiken från bilen, de tror att det är fest */{p:[{dx:-25,ry:1,arm:t=>s(t*5.9)>0?"cheer":"fist",arm2:t=>s(t*5.9)>0?"fist":"cheer",rock:t=>.13*s(t*5.9),nick:t=>.12*s(t*11.8)},{dx:25,ry:1,arm:"hips",arm2:"up",rock:t=>-.12*s(t*5.9+.6),nick:t=>.1*s(t*11.8+1)}]}],
 v=(q,t)=>typeof q==="function"?q(t):q,F=["arm","arm2","nick","lean","rock","kna"];
 return{A,pool,F,v,/* vart person i vänder sig. sd är sidan av vägen: 1 är plus z */ry:(k,i,sd)=>{const r=A[k].p[i].ry;return r===1?k===1?i?-1.57:1.57:i?-1.45:1.45:r===0?sd>0?PI:0:sd>0?0:PI},
  /* ställ dit det som hör till sysslan */till(k,X,Z,sd=1){const n=A[k].sak,L=n&&pool[n];if(!L||!L.length)return;const g=L[nr[n]=((nr[n]||0)+1)%L.length];g.position.set(X,markH(X,Z),Z+sd*(n==="korg"?0:26));/* bänken och skylten är vända mot vägen */g.rotation.y=(sd>0)!==(n==="buss")?PI:0;g.visible=true},
  bort(){for(const n in pool)for(const g of pool[n])g.visible=false},
  /* för den som står i världen: a.sy är {k,i,sd} */pose(a,T_){const q=A[a.sy.k].p[a.sy.i],t=T_+a.sy.i*1.7;a.arm=v(q.arm,t);a.arm2=v(q.arm2,t);a.item=q.item||null;a.hdx=v(q.nick,t)||0;a.lean=v(q.lean,t)||0;a.rock=v(q.rock,t)||0;a.kna=q.kna||0;a.ry3=this.ry(a.sy.k,a.sy.i,a.sy.sd);a.mood="glad";a.mov=false},
  slapp(a){a.sy=null;a.item=null;a.hdx=a.lean=a.rock=a.kna=0;a.ry3=null;a.mood="ledsen"}}})();
/* formerna är gjorda i Blender (sysslamodell.js, verktyg/blender/syssla.py). Tyget är simulerat där. hink, lada, ol, mobil och tkorg är det man håller i (sakH i gfx.js) */
const SYSM=(()=>{let d=null;return n=>(d||(d=BLMOD(SYSDEL)))(n)})();
function SYSG(K_,S9,g){const{mk,tex,tmN,touch}=K_,M1=tmN({color:"#ffffff",vertexColors:true}),M2=tmN({color:"#ffffff",vertexColors:true,side:2}),gor=(n,antal,f)=>{SYS.pool[n]=[];for(let i=0;i<antal;i++){const o=new THREE.Group();f(o,i);o.visible=false;g.add(o);SYS.pool[n].push(o)}};
 /* tvättlinan, med två olika omgångar tvätt */gor("tvatt",touch?3:6,(o,i)=>{mk(SYSM("lina"),M1,o);mk(SYSM(i%2?"tvb":"tva"),M2,o)});
 /* hållplatsen. Skylten målas här, på båda sidor av plåten */const bT=tex(44,44,4,c=>{c.fillStyle="#1f4f8f";c.fillRect(0,0,44,44);c.strokeStyle="#e8e4d6";c.lineWidth=1.8;c.strokeRect(1.8,1.8,40.4,40.4);c.fillStyle="#efeada";c.beginPath();c.moveTo(9,11);c.lineTo(33,11);c.quadraticCurveTo(36,11,36,14);c.lineTo(36,30);c.lineTo(8,30);c.lineTo(8,12);c.fill();c.fillStyle="#1f4f8f";for(let k=0;k<3;k++)c.fillRect(10.6+k*7.4,14,6,6.4);c.fillRect(32.6,14,2,11);c.fillRect(9,23.6,22.4,1.1);for(const x of[15,29]){c.fillStyle="#1f4f8f";c.beginPath();c.arc(x,30.4,4.4,0,7);c.fill();c.fillStyle="#efeada";c.beginPath();c.arc(x,30.4,2.9,0,7);c.fill()}/* rost och väder */c.fillStyle="#6a3a1e";for(const[x,y,r]of[[4,4,1.3],[40,40,1.6],[38,5,.9]]){c.globalAlpha=.5;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.fillRect(x-.3,y,.6,r*4)}c.globalAlpha=1}),bM=tmN({map:bT});
 gor("buss",touch?2:4,o=>{mk(SYSM("buss"),M1,o);const a=mk(new THREE.PlaneGeometry(36.6,36.6),bM,o,58,118,-11.95);a.rotation.y=Math.PI;const b=mk(new THREE.PlaneGeometry(36.6,36.6),bM,o,58,118,-10.05);a.castShadow=b.castShadow=false});
 /* korgen med potatis */gor("korg",touch?3:6,o=>{mk(SYSM("korg"),M1,o)})}
