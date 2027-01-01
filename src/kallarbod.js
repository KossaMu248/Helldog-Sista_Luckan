/* ===== KÄLLARBODEN hos Styggen: boden mot stenblocket, med en sten framför dörren =====
   KAL.s() är läget (S.kal): steg 0 till 3 hur långt stenen är flyttad, sett hur många gånger han har tittat in. Tre tag, sedan rullar den undan och dörren går upp av sig själv.
   Första gången han tittar in är det en film (KAL.film): mörkret, ögonen, ansiktet. Ansiktet är hans eget. Det är en spegel. Nästa gång är den borta, och ingen förklarar det.
   Det är första gången spelet antyder vad gården är. I slut A säger han det mer rakt ut (sista raderna i titta()). KALG() bygger stenen, dörren, spegeln och ögonen, i stugans egna mått */
const KALK={x:-305,z:113,r:27,x1:-398,z1:128,fram:[-284,158],dit:[0,.1,.34,1],tid:1.15};
const KAL=(()=>{
 const s=()=>S.kal&&typeof S.kal==="object"?S.kal:S.kal={v:1,steg:0,sett:0};let u=null,film_=0;
 /* var stenen är nu, 0 till 1. Den följer läget mjukt */const lage=()=>u??(S?KALK.dit[cl(s().steg|0,0,3)]:0),plats=()=>{return var_(lage())},var_=v=>[KALK.x+(KALK.x1-KALK.x)*v,KALK.z+(KALK.z1-KALK.z)*v],/* hindret är alltid där stenen ska ligga, oberoende av bilden */mal=()=>KALK.dit[cl(s().steg|0,0,3)];
 STIG.kalsten=(x,z,r)=>{if(typeof S==="undefined"||!S)return false;const[a,b]=var_(mal());return Math.hypot(x-a,z-b)<KALK.r+r-3};
 const skrap=v=>{noise(.5,190,.42*v);noise(.34,520,.16*v,.12);tone(58,.5,"sawtooth",.05*v,44)};
 function tag(){if(!GOR.start("sten"))return}
 /* ett tag i stenen. Körs av GOR (gardliv.js) */
 function tick(q,dt,fas,slut){const f=STIG.ut(...KALK.fram);q.ut=f;if(q.fas==="ga"){if(q.gick(f))fas("ta");return}
  if(q.fas==="ta"){if(q.t>.35&&!q.gj){q.gj=1;const k=s();k.steg=Math.min(3,(k.steg|0)+1);save();skrap(k.steg>2?1.2:.7);if(k.steg===1)roffe("Flytta är inte ta. Det står inget om flytta.");else if(k.steg===2)roffe(pick(["Den är tyngre än den ser ut. Precis som jag.","Vem ställer en sten framför en dörr? Utifrån?"]));else{for(let i=0;i<4;i++)noise(.2,150,.4-i*.07,.25+i*.24);G.shake=RM?0:5}}
   if(q.t>KALK.tid+(s().steg>2?.9:0)){const k=s().steg;slut();if(k>2)run((function*(){yield .5;tone(310,1.5,"sawtooth",.022,190);tone(470,1.1,"sawtooth",.012,300,.3);yield 1.3;roffe("Den öppnade sig själv. Det är artigt. Det är inte bra.")})())}}}
 const pose=q=>{const k=cl(q.t/.35,0,1),b=Math.sin(cl((q.t-.3)/.8,0,1)*3.14),m=plats(),f=STIG.lok(P.x-WX,Z0(P.y));return{arm:"strack",arm2:"strack",lean:.22*k+.24*b,ry:STIG.stuga.ry+Math.atan2(m[0]-f[0],m[1]-f[1]),mood:b>.2?"arg":"irr",dy:0}};
 const MORKER=["Tre potatisar och ett sekel.","Där stod spegeln. Nu står det inget. Det är värre.","Hallå? Nej. Bra. Stanna där."];
 function titta(){const k=s();if(G.final){/* i slut A finns ingen film här, bara det han säger */noise(.3,300,.22);if(SLUT.E.endingRoute==="A"&&SLUT.ny(SLUT.E.sagt,"kal"))return SLUT.prata([[P,"Det sitter någon där inne.",2.2],[P,"Han har min tröja.",2.4],[P,"Han skakar på huvudet. Jag gör det inte.",3.2]]);return roffe("Det är mörkt. Det var det hela tiden.")}
  if(!k.sett){k.sett=1;save();return skram()}
  if(vila("kal",40,"Mörkret har inte rört sig. Tror du."))return;k.sett++;noise(.3,300,.22);
  if(k.sett===2){save();pat(-4);return roffe("Spegeln är borta. Jag tog den inte. Skriv upp det.")}
  if(!S.dag.kalK&&Math.random()<.5){S.dag.kalK=1;for(let i=0;i<3;i++)noise(.06,230,.3,.9+i*.4);return toast("Tre knackningar. Inifrån.")}
  pat(6);roffe(pick(MORKER))}
 /* filmen. Allt i stugans mått genom u() */
 const lista=()=>{const w=q=>{const p=STIG.ut(q[0],q[2]);return[p[0],q[1],p[1]]},R=STIG.stuga.ry,
  bild=(a,b,fov,o={})=>{const A=w(a[0]),B=w(a[1]||a[0]),C=w(b[0]),D=w(b[1]||b[0]);return Object.assign({gata:1,omr:"skog",bg:"gata",tj:1.5,ps:170,fov,kd:o.d||5,kam:[[...A,...C],[...B,...D]]},o)},
  f=(id,x,y,z,ry,o={})=>{const p=STIG.ut(x,z);return Object.assign({id,w:"roffe",x:p[0],y,z:p[1],ry:R+ry},o)},lj=(x,y,z,v)=>{const p=STIG.ut(x,z);return[p[0],y,p[1],v]},
  sag=(t,lv=1)=>voice(SP.roffe,t,lv),
  spegel=o=>f("sp",KALK.x+1,-47,92,.02,o);
  return[
   /* lugnt, lugnt. Och mitt i meningen: nu. Det som skräms är att det kommer för tidigt, att det fyller hela bilden och att det är tyst precis innan */
   bild([[-215,104,236],[-226,98,216]],[[-306,72,96]],40,{d:2.3,foll:lj(-262,150,170,.8),t:"Hallå? Är det någon här?",vem:"r",fig:[f("r",-296,undefined,146,Math.PI+.12,{lean:t=>.16+.2*Math.min(1,t/2),nick:.1,arm:"hips",arm2:"huvud",mood:"irr"})],gor(){KAL.vis=0;noise(.4,300,.2);sag("Hallå? Är det någon här?")}}),
   bild([[-303,66,158],[-304,62,140]],[[-305,60,86],[-305,59,86]],38,{d:1.7,foll:lj(-300,140,240,.14),t:"Det är nog ba",vem:"r",gor(){KAL.vis=1;KAL.vT=T-.75;sag("Det är nog ba")}}),
   ...[[[[-305,46,178],[-305,46,172]],21,.14,"rasande"],[[[-313,40,170],[-310,41,166]],17,.1,"rasande"],[[[-305,44,178],[-305,47,146]],27,.85,"rasande"]].map(([k,fov,d,mood],n)=>bild(k,[[-305,46,96],[-305,49,96]],fov,{d,kd:n>1?.5:.1,/* ljuset kommer underifrån */foll:lj(-304+n*3,6,150,n===1?1.1:3),t:"AAAAAAH!",vem:"sp",fig:[spegel({mood,arm:"palm",arm2:"palm",skak:2,lean:.2,tom:1})].map(o=>(o.z=STIG.ut(KALK.x+1,94)[1],o)),gor(){KAL.vis=2;G.shake=RM?0:n>1?34:22;if(n)return;noise(1.3,1100,1);noise(.9,3400,.7);noise(.5,180,.9);for(const[h,v]of[[196,.3],[207,.28],[277,.2],[392,.16]])tone(h,1.3,"sawtooth",v,h*.34);tone(1480,.9,"square",.12,420);tone(2210,.5,"square",.08,900);tone(46,1.6,"sine",.5,30);voice(SP.roffe,"AAAAAAH!",5);try{navigator.vibrate&&navigator.vibrate([260,40,160])}catch(e){}}})),
   {svart:1,d:.7,gor(){KAL.vis=0;noise(.3,160,.5,.12);noise(.2,420,.3,.2)}},
   bild([[-244,74,304],[-250,70,292]],[[-306,50,180]],42,{d:3.4,foll:lj(-290,120,250,.9),t:"FAN! Vem är det?!",vem:"r",fig:[f("r",-312,undefined,186,.35,{golv:1,mood:"rasande",arm:"stod",arm2:"stod",vand:-.5,skak:1})],gor(){KAL.vis=2;sag("FAN! Vem är det?!",3)}}),
   bild([[-250,76,214],[-262,72,196]],[[-306,52,100]],40,{d:4.6,foll:lj(-296,110,190,1.5),t:"Det är jag. Det är en spegel.",vem:"r",fig:[spegel({mood:"radd",arm:"down",arm2:"down"})],gor(){KAL.vis=2;sag("Det är jag. Det är en spegel.")}}),
   bild([[-306,66,196],[-306,64,168]],[[-305,57,96]],38,{d:5.4,foll:lj(-296,110,190,1.3),t:"Vem ställer en spegel i en källare?",vem:"r",fig:[/* han har redan gått. Den i spegeln står kvar */spegel({mood:"glad",nick:t=>t>3.6?.18*Math.sin(Math.min(1,(t-3.6)/.8)*3.14):0,arm:"down",arm2:"down"})],gor(){KAL.vis=2;sag("Vem ställer en spegel i en källare?")}}),
   {svart:1,d:.5,gor(){KAL.vis=0}}]};
 function skram(){for(const k in K)K[k]=false;const p=STIG.ut(-300,136);film(lista(),()=>{KAL.vis=0;P.x=WX+p[0];P.y=412+p[1]/KZ;pat(-6);roffe("Jag såg ut som någon som behöver semester.");toast("Du känner dig iakttagen. Av dig.")},1)}
 {const p=STIG.ut(KALK.x+4,138);stigPL(...p,punkt(...p,9),46,"Flytta på stenen",tag,()=>s().steg>2||P.gor);const d=STIG.ut(KALK.x+2,100);stigPL(...d,punkt(...d,9),46,"Titta in i källarboden",titta,()=>s().steg<3||!!P.gor)}
 return{s,lage,plats:()=>var_(mal()),bildplats:plats,tick,pose,titta,lista,vis:0,vT:0,ritat(dt){const m=S?KALK.dit[cl(s().steg|0,0,3)]:0;u=u==null||!dt?m:u+(m-u)*Math.min(1,dt*(m>.9?2.3:5));return u}}})();
/* utseendet. o: grupp som inte slås ihop. Anropas från STYGGENG() */
function KALG(o,h_){const{mk,tm,tmN,tex,G3,bx,q,stG,sM,stolpe}=h_,G=(p=o)=>{const g=new THREE.Group();p.add(g);return g},st=G(),d=G();
 mk(stG(11,.1),sM,st,0,0,0,KALK.r+3,KALK.r+1,KALK.r-2);for(const[x,y,z,r]of[[-12,20,8,8],[10,24,-4,7],[17,12,12,6]])mk(G3.SPH,"#7d8a5a",st,x,y,z,r,2.6,r*.8);
 d.position.set(-337,0,93);for(let i=0;i<4;i++)bx(d,["#8a7862","#7a6a56","#94836c"][i%3],7+i*13,40,0,12.6,80,3);for(const y of[17,63])bx(d,"#3a2c24",22,y,2.4,44,3,2);stolpe(d,"#b0a797",[46,54,4],[43,40,5],1.4);
 /* spegeln: en tung förgylld ram med rost i kanterna. Den som syns i den är en egen figur i filmen, strax bakom */const sp=G();sp.position.set(KALK.x,0,104);const gu="#8a6a34",g2="#5f4a28";for(const s of[-1,1]){bx(sp,gu,s*27,41,0,7,76,5);bx(sp,g2,s*31,41,-1,3,80,4);bx(sp,gu,0,41+s*36,0,60,7,5);bx(sp,g2,0,41+s*40.5,-1,64,3,4)}for(const[x,y]of[[-28,77],[28,77],[-28,5],[28,5]])mk(G3.SPH,"#a8854a",sp,x,y,1.6,5.4,5.4,3.4);mk(G3.SPH,"#a8854a",sp,0,82,1,11,6,3);
 const gl=mk(G3.PL,new THREE.MeshBasicMaterial({map:tex(52,68,4,c=>{c.clearRect(0,0,52,68);const e=c.createLinearGradient(0,0,52,68);e.addColorStop(0,"#cfe0e63a");e.addColorStop(.35,"#cfe0e60a");e.addColorStop(.5,"#cfe0e62e");e.addColorStop(.56,"#cfe0e606");e.addColorStop(1,"#1a242a44");c.fillStyle=e;c.fillRect(0,0,52,68);for(let i=0;i<60;i++){const k=q()*4|0,x=k<2?k*52+(q()-.5)*9:q()*52,y=k<2?q()*68:(k-2)*68+(q()-.5)*9;c.fillStyle="#1a120caa";c.beginPath();c.arc(x,y,.8+q()*2.6,0,7);c.fill()}c.strokeStyle="#e6f0f088";c.lineWidth=.5;c.beginPath();c.moveTo(37,0);c.lineTo(31,17);c.lineTo(39,29);c.lineTo(35,42);c.moveTo(31,17);c.lineTo(22,22);c.stroke()}),transparent:true,depthWrite:false}),sp,0,41,1,50,68,1);gl.castShadow=false;gl.layers.set(1);
 /* ögonen i mörkret */const og=G(),oM=new THREE.MeshBasicMaterial({color:"#ffe9b0"});og.position.set(KALK.x,62,90);for(const s of[-1,1]){const e=mk(G3.SPH,oM,og,s*4.4,0,0,1.9,1.5,1);e.castShadow=false;mk(G3.SPH,new THREE.MeshBasicMaterial({color:"#0b0705"}),og,s*4.4,0,.8,.75,.95,.6).castShadow=false}
 let dU=null;return{rita(dt){const v=KAL.ritat(FILM?0:dt),[x,z]=KAL.bildplats(),op=S&&KAL.s().steg>2&&v>.7?1:0;st.position.set(x,KALK.r*.72,z);st.rotation.set(0,.5,v*3.2);dU=dU==null||FILM?op:dU+(op-dU)*Math.min(1,dt*1.7);d.rotation.y=-1.75*dU;sp.visible=!!FILM&&KAL.vis===2;og.visible=!!FILM&&KAL.vis===1&&T-KAL.vT>1.5;if(og.visible){const b=(T-KAL.vT)%2.1;og.scale.y=b>1.9?.1:1;og.position.x=KALK.x+Math.sin(T*.7)*1.5}}}}
