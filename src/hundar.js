/* ===== ÄGARENS TRE BEAGLAR I SPELET: vad de gör, ansiktena och hur de rör sig. Formen och pälsen finns i beagle.js =====
   De bor på gården i skogen och följer aldrig med till stan: där är L tom. De är aldrig i G.actors, står aldrig i vägen och kan aldrig skadas. HUNDT är hur de beter sig */
const HUNDK={gang:62,spring:175,nara:46,folj:620,glad:7,klapp:8,korv:14,vila:20,hem:[[112,74],[172,128],[88,158]]};
const HUNDAR=(()=>{let L=[],zT=0;
 const plats=i=>{const h=HUNDK.hem[i],X=LA.x1+h[0],Z=h[1];for(let r=0;r<200;r+=20)for(let a=0;a<6.2;a+=.8){const x=X+Math.cos(a)*r,z=Z+Math.sin(a)*r;if(NEM.fri(x,z,18)&&z>30)return[x,z]}return[X,Z]};
 const ny=i=>{const[X,Z]=plats(i);return{i,X,Z,ry:[-.5,-.9,.3][i],st:["ligg","sitt","sitt"][i],t:4+i*5,ph:0,fart:0,sitt:i?1:0,ligg:i?0:1,mal:null,glad:0,mat:0,vt:-99,skall:0,skak:0,nos:0,blink:2+i,fast:0}};
 const antal=()=>iSkog()?BGL.length:0,reset=()=>{L=antal()?BGL.map((_,i)=>ny(i)):[];zT=0},lage=(h,st,t)=>{h.st=st;h.t=t},till=(h,X,Z,v,sen)=>{h.mal={X,Z,v,sen};h.st="ga";h.t=14;h.fast=0};
 const skall=(h,n=1)=>{h.skall=n*.32;for(let j=0;j<n;j++){const f=[330,410,280][h.i];tone(f,.13,"sawtooth",.045,f*.55,j*.3);noise(.09,900,.05,j*.3)}},fara=()=>P.sp.dog||!!G.strid||!!G.slakt||G.hell>0||G.lag==="jakt";
 function steg(h,X,Z,v,dt){const dx=X-h.X,dz=Z-h.Z,d=Math.hypot(dx,dz);if(d<4)return d;const w=NEM.vag({x:h.X+WX,y:412+h.Z/KZ},{x:X+WX,y:412+Z/KZ}),wx=w.x-WX-h.X,wz=(w.y-412)*KZ-h.Z,l=Math.hypot(wx,wz)||1,s=Math.min(d,v*dt),x0=h.X,z0=h.Z;let nx=h.X+wx/l*s,nz=h.Z+wz/l*s;if(!NEM.fri(nx,nz,9)&&NEM.fri(h.X,h.Z,9)){if(NEM.fri(nx,h.Z,9))nz=h.Z;else if(NEM.fri(h.X,nz,9))nx=h.X;else{nx=h.X;nz=h.Z}}h.X=nx;h.Z=nz;const g=Math.hypot(nx-x0,nz-z0);if(g<s*.3)h.fast+=dt;else{h.fast=0;h.vill=Math.atan2(nx-x0,nz-z0)}h.fart=g/Math.max(dt,.001);return d}
 function tick(dt){if(L.length!==antal())reset();if(!L.length)return;if(zT>0)zT-=dt;const px=P.x-WX,pz=P.in?0:Z0(P.y),ute=!P.in&&!P.gomd&&!P.dold,far=fara();
  for(const h of L){h.fart=0;h.t-=dt;for(const k of["glad","mat","skall","skak","nos"])if(h[k]>0)h[k]-=dt;const d=Math.hypot(px-h.X,pz-h.Z);
   if(far){/* de går undan och lägger sig platt tills det är över */if(h.st!=="radd"){lage(h,"radd",3);h.glad=h.mat=0;const s=ute&&px>LA.x1?1:1;h.mal={X:Math.min(LA.x1+430+h.i*52,900),Z:80+h.i*56,v:HUNDK.spring*s}}if(h.mal&&(steg(h,h.mal.X,h.mal.Z,h.mal.v,dt)<14||h.fast>1.5))h.mal=null}
   else if(h.st==="radd"){if(h.t<0){const q=plats(h.i);till(h,...q,HUNDK.gang,"sitt")}}
   else if(h.st==="ga"){const m=h.mal;if(!m||steg(h,m.X,m.Z,m.v,dt)<8||h.t<0||h.fast>1.2){h.mal=null;lage(h,m&&m.sen||"sta",3+Math.random()*6);if(h.st==="nosa")h.nos=h.t}}
   else if(h.st==="folj"){const a=h.i*2.1+.6,tx=px+Math.cos(a)*62,tz=pz+Math.sin(a)*46;if(!ute||h.t<0||d>HUNDK.folj)till(h,...plats(h.i),HUNDK.gang,"sitt");else if(d>105||h.gar&&d>72){h.gar=1;steg(h,tx,tz,d>190?HUNDK.spring:d>120?125:HUNDK.gang+20,dt)}else{h.gar=0;h.vill=Math.atan2(px-h.X,pz-h.Z)}/* på promenad i skogen går de med hela vägen */if(iSkogen(px,pz))h.t=Math.max(h.t,8)}
   else if(ute&&iSkogen(px,pz)&&d<520&&h.st!=="ga")lage(h,"folj",12);else if(h.t<0){/* välj något nytt. Hund 1 ligger helst, hund 2 nosar och följer efter, hund 3 sitter och vaktar */const r=Math.random(),V=[[.5,.16,.7],[.75,.14,.12],[.45,.62,.1]][h.i],bl=VAD.nu.regn>.6;if(ute&&d<190&&h.i!==(S.night%3)&&Math.random()<V[0])lage(h,"folj",18+Math.random()*16);else if(r<V[1])lage(h,"sitt",7+Math.random()*9);else if(r<V[1]+V[2])lage(h,"ligg",12+Math.random()*16);else if(Math.random()<.2&&bl){lage(h,"sta",2);h.skak=1.1}else{const q=plats(h.i),a=Math.random()*6.28,X=q[0]+Math.cos(a)*60,Z=Math.max(36,q[1]+Math.sin(a)*46);if(NEM.fri(X,Z,16))till(h,X,Z,HUNDK.gang,h.i<2?"nosa":"sta");else lage(h,"sta",2)}}
   /* någon kommer för nära: flytta på sig */
   if(!far&&!(h.glad>0)&&h.st!=="ga")for(const a of[ute?P:null,...G.actors]){if(!a||a.dold)continue;const ax=a.x-WX,az=Z0(a.y),q=Math.hypot(h.X-ax,h.Z-az);if(q<(a===P?25:38)&&(a!==P||P.mov)){const l=q||1,s=60*dt,X=h.X+(h.X-ax)/l*s,Z=h.Z+(h.Z-az)/l*s;if(NEM.fri(X,Z,9)){h.X=X;h.Z=Z;h.fart=60}if(a!==P)h.t=Math.min(h.t,.5)}}
   for(const o of L)if(o!==h){const q=Math.hypot(h.X-o.X,h.Z-o.Z);if(q<42){const l=q||1,s=30*dt,X=h.X+(q?(h.X-o.X)/l:1)*s,Z=h.Z+(q?(h.Z-o.Z)/l:0)*s;if(NEM.fri(X,Z,9)){h.X=X;h.Z=Z}}}
   /* Rosa på språng: skäll */if(G.nem&&/ESCAP|STEAL/.test(G.nem.st)&&Math.hypot(G.nem.X-h.X,G.nem.Z-h.Z)<330&&T-(h.skT||-99)>2.6+h.i){h.skT=T;skall(h,2);h.vill=Math.atan2(G.nem.X-h.X,G.nem.Z-h.Z);if(h.st==="ligg")lage(h,"sta",4)}
   if(h.glad>0&&ute)h.vill=Math.atan2(px-h.X,pz-h.Z);
   if(h.fart<8&&h.st!=="ga"&&h.st!=="radd"&&ute&&d<240&&h.st==="sitt")h.vill=Math.atan2(px-h.X,pz-h.Z)*.8;
   rorelse(h,dt)}}
 function rorelse(h,dt){if(h.vill!=null){let q=h.vill-h.ry;while(q>Math.PI)q-=Math.PI*2;while(q<-Math.PI)q+=Math.PI*2;h.ry+=q*Math.min(1,dt*(h.fart>8?9:4))}const g=h.fart>8,m=(k,v)=>h[k]+=(v-h[k])*Math.min(1,dt*6);m("sitt",!g&&(h.st==="sitt"||h.mat>0||h.st==="folj"&&!h.gar)?1:0);m("ligg",!g&&(h.st==="ligg"||h.st==="radd")?1:0);if(h.sitt+h.ligg>1)h.ligg=1-h.sitt;h.ph+=h.fart*dt*.155;h.blink-=dt;if(h.blink<-.13)h.blink=2+Math.random()*4}
 /* E */
 function nara(){if(P.in||P.sp.dog||fara()||window.TEST&&!window.HUNDTEST)return null;const X=P.x-WX,Z=Z0(P.y),h=L.map(h=>[Math.hypot(h.X-X,h.Z-Z),h]).filter(q=>q[0]<HUNDK.nara+14&&T-q[1].vt>1.6).sort((a,b)=>a[0]-b[0])[0];if(!h)return null;const v=h[1],k=!v.atit&&G.warm.findIndex(w=>w.k==="korv"&&!w.hk);
  if(k!==false&&k>=0)return{n:"Ge hunden en korv",f(){if(G.warm[k]?.k!=="korv")return;G.warm.splice(k,1);v.atit=1;v.mat=3.2;v.glad=HUNDK.glad+4;v.vt=T;lage(v,"folj",40);v.vill=Math.atan2(X-v.X,Z-v.Z);vand(v);pact("grab",.6);zT=3;P.glad=3.5;if(T-(v.kT||-99)>HUNDK.vila){pat(HUNDK.korv);v.kT=T}noise(.12,500,.12,.4);noise(.12,420,.12,.75);renderCook();toast(["Borta på en tugga. Ingen recension.","Den enda kunden som aldrig frågar om glutenfritt.","Svansen betalar."][v.i])}};
  return{n:"Klappa hunden",f(){v.vt=T;v.glad=HUNDK.glad;vand(v);pact("grab",.8);zT=2.6;P.glad=3;v.vill=Math.atan2(X-v.X,Z-v.Z);if(v.st==="ligg"||v.st==="sta"||v.st==="nosa")lage(v,"sitt",8);if(T-(v.kT||-99)>HUNDK.vila){pat(HUNDK.klapp);v.kT=T;if(Math.random()<.5)roffe(pick(["Du är den enda som inte vill ha växel.","Duktig hund.","Du får stå i kön när du vill.","Ja, ja. Jag ser dig.","Bättre sällskap än alla kunder ihop."]))}if(Math.random()<.35)skall(v)}}}
 const vand=v=>{const X=P.x-WX,Z=Z0(P.y),d=Math.hypot(v.X-X,v.Z-Z)||1;P.dir=v.X>X?1:-1;/* huvudet ska synas, inte hamna bakom magen */if(d<50){const x=X+(v.X-X)/d*50,z=Z+(v.Z-Z)/d*50;if(NEM.fri(x,z,9)){v.X=x;v.Z=z}}};
 /* ---- testmenyn ---- */const samla=()=>{const X=P.x-WX,Z=Z0(P.y);L.forEach((h,i)=>{h.X=X-60+i*60;h.Z=Z+(i===1?46:34);h.vill=h.ry=0;lage(h,"sitt",15)})};
 return{get L(){return L},reset,tick,nara,samla,zoom:()=>zT>0&&!P.in,/* åt vilket håll Roffe böjer sig medan han klappar */bojd(){const h=zT>.5&&!P.in&&L.find(h=>T-h.vt<2.2);return h?Math.atan2(h.X-(P.x-WX),h.Z-Z0(P.y)):null},lage,till,skall,rorelse,ny}})();
/* ===== ansiktena: tuschade som människornas, efter bilderna. Rutan är huvudets framsida, FHR=[x,y,bredd,höjd] ===== */
const FHR=[-6.4,-6.4,12.8,15];
function malaNos(i,bl){const cv=document.createElement("canvas");cv.width=512;cv.height=600;const x=cv.getContext("2d"),U=512/FHR[2];x.setTransform(U,0,0,-U,-FHR[0]*U,(FHR[1]+FHR[3])*U);const sp=BGL[i],tu="#0d0908",t=hx3(sp.tan),mo=RG(mulc(t,.7),.7),lj=RG(mixc(t,[1,.86,.62],.45),.8),v=sp.vit,D=(c,w,...p)=>drag(x,c,w,...p,.6),yta=(c,...p)=>{x.fillStyle=c;x.beginPath();for(let j=0;j<p.length;j+=2)x.lineTo(p[j],p[j+1]);x.closePath();x.fill()};
 const q=sr(i*31+5);
 /* blåsen med ojämna kanter */
 {const A=[],B=[];for(let y=.1;y<8.2;y+=.35){const b=blas(i,y);if(b>8||b<=0)continue;A.push([-b-(q()-.5)*.22,y]);B.push([b+(q()-.5)*.22,y])}x.fillStyle=v;x.beginPath();[...A,...B.reverse()].forEach((p,j)=>j?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.fill()}
 for(const k of[-1,1]){/* ljus fläck över ögat, skugga längs nosen och under kinden */yta(lj,k*1.8,4.3,k*2.9,5.1,k*4.3,4.5,k*3.5,4);yta(mo,k*4.9,2.2,k*5.5,.8,k*4.8,-1.8,k*4,-2.8,k*4.5,0);
  if(i===0){D(mo,.3,k*1.7,4.1,k*3.1,4.8,k*4.4,3.8)}if(i===1)D(mo,.24,k*1.9,4.1,k*3.1,4.6,k*4.2,3.8);
  if(i===2){/* rynkorna i pannan */D(mo,.3,k*.7,3.3,k*1,4.8,k*.5,6.4);D(mo,.22,k*1.6,4.9,k*1.9,5.8,k*1.4,6.7);D(mo,.3,k*1.6,4,k*3,5.5,k*4.4,4.1);}
  /* ögat: mörkbrunt, tunga lock och svart kant */x.save();x.translate(k*3,2.5);x.scale(k*.86,.88);x.rotate(i===0?-.12:i===1?-.06:.02);const h=i===2?.98:i===1?.84:.8;
  x.fillStyle=tu;x.beginPath();x.moveTo(-1.75,-.42);x.quadraticCurveTo(-.4,h*1.95,1.62,.1);x.quadraticCurveTo(.4,-h*1.95,-1.75,-.42);x.fill();
  if(bl){D(RG(mulc(t,.8)),1.2,-1.1,.05,.1,.5,1.15,.15);D(tu,.3,-1.5,-.35,.1,-.55,1.4,-.05)}else{x.save();x.beginPath();x.ellipse(-.03,0,1.08,h*.86,0,0,7);x.clip();x.fillStyle="#241108";x.fillRect(-2,-2,4,4);x.fillStyle="#452413";x.beginPath();x.ellipse(0,-.38,.75,.42,0,0,7);x.fill();x.fillStyle="#070303";x.beginPath();x.arc(0,.02,.5,0,7);x.fill();x.fillStyle="#fffaf0";x.beginPath();x.arc(k*-.32,.32,.23,0,7);x.fill();x.restore();/* övre locket */D(RG(mulc(t,.72)),.34,-1.3,.28,.05,h*1.75+.12,1.4,.4)}
  D(tu,.26,-1.1,-.4,-1.5,-.4,-1.65,-.7);x.restore();
  /* läpparna */const my=i===2?-3.5:-3.35;D(tu,.38,0,-2.75,k*.6,my-.3,k*1.8,my-.05);D(tu,.44,k*1.6,my-.07,k*2.7,my,k*3.5,i===1?-2.7:-3.6);
  /* prickar där morrhåren sitter. Hund tre har fräknig nos */x.fillStyle="#6d5a50";for(let a=0;a<3;a++)for(let b=0;b<4;b++){x.beginPath();x.arc(k*(1+b*.44+a*.1),-1.5-a*.5+b*.05,.085,0,7);x.fill()}
  if(i===2){x.fillStyle=RG(mulc(t,.75),.8);for(let a=0;a<26;a++){const X=.4+q()*2.4,Y=q()*3.6-1.8,R=.05+q()*.09;if(X<2.1&&Y>-1.6&&Y<1.4)continue;x.beginPath();x.arc(k*X,Y,R,0,7);x.fill()}}
  /* tunna morrhår */x.strokeStyle="#f3eee6aa";x.lineWidth=.06;for(let a=0;a<4;a++){x.beginPath();x.moveTo(k*(1.5+a*.25),-1.6-a*.35);x.quadraticCurveTo(k*3.4,-1.7-a*.5,k*4.6,-2.3-a*.7);x.stroke()}}
 D(tu,.3,0,-1.2,.04,-2,0,-2.8);/* nosen är svart i formen, här bara glans och näsborrar */x.fillStyle="#5b524d";x.beginPath();x.ellipse(-.35,1.02,.75,.16,0,0,7);x.fill();x.fillStyle="#000";for(const k of[-1,1]){x.beginPath();x.ellipse(k*.95,.18,.38,.27,k*.5,0,7);x.fill()}
 yta(RG([.35,.3,.28],.3),-1.5,-3.8,1.5,-3.8,1,-4.8,-1,-4.8);return cv}
/* ===== utseendet i scenen. Anropas från init3() ===== */
function BEAGLG(K){const{sc,mk,parts,built,pSc}=K,F=[];
 const yta=(t,nl=0)=>{const m=new THREE.MeshPhongMaterial({vertexColors:true,shininess:10,specular:0x111111});m.onBeforeCompile=s=>{s.uniforms.fm={value:t||K.tom};s.uniforms.fr={value:new THREE.Vector4(...FHR)};s.uniforms.fk={value:t?1:0};s.uniforms.nl={value:nl};m.U=s.uniforms;
  s.vertexShader=s.vertexShader.replace("#include <common>","#include <common>\nvarying vec3 vP,vO;").replace("#include <begin_vertex>","#include <begin_vertex>\nvP=position;vO=normal;");
  s.fragmentShader=s.fragmentShader.replace("#include <common>","#include <common>\nvarying vec3 vP,vO;uniform sampler2D fm;uniform vec4 fr;uniform float fk,nl;"+NOISE).replace("#include <color_fragment>",`#include <color_fragment>
  {/* några få tuschade hårstrån */float a=vn(vP*vec3(2.6,.9,.55)+4.);float lu=dot(diffuseColor.rgb,vec3(.33));/* spelets färgton gör det bruna grått, det tas igen här */diffuseColor.rgb=max(mix(vec3(lu),diffuseColor.rgb,1.28),0.);float b=vn(vP*vec3(7.5,6.5,1.7)+9.),nr=1.-smoothstep(.25,.9,fwidth(vP.z)+fwidth(vP.y)*.6);
  diffuseColor.rgb*=mix(lu>.55?.96:.88,1.,smoothstep(.2,.27,a));/* mellan brunt och svart syns ljusa strån på mörk botten */float me=smoothstep(.09,.2,lu)*(1.-smoothstep(.3,.4,lu));diffuseColor.rgb*=1.+nr*((b-.5)*(lu>.55?.1:.24)+me*(smoothstep(.3,.75,b)*.42-.2));
  vec2 q=(vP.xy-fr.xy)/fr.zw;if(fk>.5&&vP.z>1.){vec4 t=texture2D(fm,q);float f=t.a*smoothstep(.06,.2,vO.z)*step(0.,q.x)*step(q.x,1.)*step(0.,q.y)*step(q.y,1.)*(1.-smoothstep(7.,7.4,vP.z)*step(vP.z,11.+nl)*step(.8,vP.y)*step(1.2,abs(vP.x)));diffuseColor.rgb=diffuseColor.rgb*(1.-f)+t.rgb*(f/max(t.a,.01));}}`)
  .replace("#include <envmap_fragment>",`{const vec3 LU=vec3(.3,.59,.11);vec3 lj=reflectedLight.directDiffuse+reflectedLight.indirectDiffuse;float al=max(dot(diffuseColor.rgb,LU),.003),li=dot(lj,LU)/al,x=sqrt(max(li,0.))*3.3,f=fwidth(x)*.8+.02,b=floor(x)+smoothstep(.5-f,.5+f,fract(x)),n=(b+.32)*(b+.32)/10.9;vec3 lc=lj/max(diffuseColor.rgb,vec3(.003));lc/=max(dot(lc,LU),.003);lc=mix(vec3(1.),lc,.8);outgoingLight=(diffuseColor.rgb*lc*n+diffuseColor.rgb*.045)*1.28+totalEmissiveRadiance;}`)};return m};
 const pals=yta(null),nosar=BGL.map(()=>null);
 function bygg(i){const sp=BGL[i],R=parts(sp),g=new THREE.Group(),bod=new THREE.Group(),hd=new THREE.Group(),sv=new THREE.Group(),o={g,bod,hd,sv,sp,i};g.add(bod);g.scale.setScalar(sp.sk);
  /* kroppen vrids kring höften */const kr=mk(R.torso,pals,bod,0,-18,11.3);kr.castShadow=true;hd.position.set(0,34.6-18,12.4+11.3);bod.add(hd);hd.scale.set(sp.hu*sp.hb,sp.hu,sp.hu);
  nosar[i]=nosar[i]||[0,1].map(b=>{const t=new THREE.CanvasTexture(malaNos(i,b));t.premultiplyAlpha=true;t.anisotropy=8;return yta(t,sp.nl)});o.hu=mk(R.head,nosar[i][0],hd);
  o.or=[-1,1].map((k,j)=>{const q=new THREE.Group();q.position.set(k*4.6,5.5,-.2);hd.add(q);mk(R.ora[j],pals,q);return q});
  sv.position.set(0,23.6-18,-15.4+11.3);bod.add(sv);mk(R.svans,pals,sv);
  o.ben=[0,1,2,3].map(j=>{const k=j%2?1:-1,fr=j<2,Q=fr?R.fram:R.bak,n=(j%2)*2,a=new THREE.Group(),b=new THREE.Group();g.add(a);mk(Q[n],pals,a,0,0,0,sp.lb,sp.ls,sp.lb);b.position.set(fr?0:k*.2,-6.2*sp.ls,fr?-.4:2.3);a.add(b);mk(Q[n+1],pals,b,0,0,0,sp.lb,sp.ls,sp.lb);return{a,b,k,fr,x:k*(fr?4:4.1)*sp.b}});
  return o}
 /* h: ställningen från HUNDAR. sitt och ligg går från 0 till 1 */
 function pose(o,h){const s=mjuk(cl(h.sitt||0,0,1)),l=mjuk(cl(h.ligg||0,0,1)),st=1-s-l,gl=h.glad>0?1:0,g=(h.fart||0)>8,run=(h.fart||0)>110,ph=h.ph||0,andas=Math.sin(T*(g?6:2.1)+o.i*2),am=g?(run?.95:.55):0,sk=h.skak>0?Math.sin(T*46)*.17*Math.min(1,h.skak*2):0,sl=(h.nos>0?1:0)*st,ge=h.skall>0?Math.abs(Math.sin(h.skall/.32*Math.PI)):0;
  const ls=o.sp.ls,hy=18*ls*st+7.7*ls*s+6.6*(.5+.5*ls)*l+(g?Math.abs(Math.sin(ph))*(run?2.6:.9):0)+andas*.12,p=(-.6-(ls-1)*.6)*s+.02*l+.2*sl+(run?Math.sin(ph*2)*.09:0),c=Math.cos(p),n=Math.sin(p);
  o.bod.position.set(0,hy,-11.3+s*-1);o.bod.rotation.set(p,0,sk);
  /* huvudet hålls vågrätt, tittar runt, nosar och äter */const look=(h.look??Math.sin(T*.43+o.i*2.4)*.32*(gl?.3:1)*(g?.3:1)),ner=.7*sl+(h.mat>0?.55+Math.sin(T*15)*.12:0)+(h.radd?.25:0)+(l&&!(h.vaken)?.1:0)*l,upp=(gl?-.22:0)-ge*.3;
  o.hd.rotation.set(-p+ner+upp+(g?Math.sin(ph*2)*.05:0),look,(gl?Math.sin(T*1.3+o.i)*.16:0)+sk*2.2);o.hd.position.set(0,16.6-sl*2.6,23.7+sl*1.4);
  o.or.forEach((q,j)=>{const k=j?1:-1;q.rotation.set((g?Math.sin(ph*2+.6)*.2:0)+p*.1,-k*.55,k*(.15+(run?.35:0)+Math.abs(sk)*3+(h.skall>0?.18:0)))});
  /* svansen */const vf=h.radd?0:gl?17:g?9:3.2,va=h.radd?0:gl?.75:g?.3:.16;o.sv.rotation.set((h.radd?-.7:o.sp.sv.up)*(1-.3*l)-p*.7*s,Math.sin(T*vf+o.i)*va,0);
  for(const b of o.ben){const fas=ph+((b.fr?b.k:-b.k)>0?0:Math.PI)+(run&&!b.fr?1:0),sv=Math.sin(fas)*am,bo=Math.max(0,Math.cos(fas))*am;if(b.fr){const Y=-1,Z=19.3;b.a.position.set(b.x,hy+Y*c-Z*n,-11.3-s+Y*n+Z*c);b.a.rotation.set(-sv+.35*l,0,-sk*.3);b.b.rotation.set(bo*1.1-1.86*l,0,0)}
   else{const ut=l*.35+s*.3;b.a.position.set(b.x,hy,-11.3-s);b.a.rotation.set(-sv-1.22*(s+l),b.k*ut,0);b.b.rotation.set(bo*.9+1.82*(s+l),0,0)}}
  const m=nosar[o.i][h.blink<0||h.klappad?1:0];if(o.hu.material!==m)o.hu.material=m}
 return{bygg,pose,rita(dt,dold){const vis=!dold;for(let i=0;i<3;i++){if(!F[i]){if(!built.has(BGL[i]))continue;F[i]=bygg(i);sc.add(F[i].g)}const h=HUNDAR.L[i],o=F[i];o.g.visible=vis&&!!h;if(!o.g.visible)continue;h.radd=h.st==="radd";o.g.position.set(h.X,markH(h.X,h.Z),h.Z);o.g.rotation.y=h.ry;pose(o,h)}}}}
