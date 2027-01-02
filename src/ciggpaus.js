/* ===== CIGGPAUSEN: cigg och lugn =====
   Ägarens bild: huvudet bakåt, ögonen stängda, ciggen längs sidan och andra handen i fickan. CIGG.pose(t,sitt) är kroppen vid en tid t: han tar ett bloss, sänker handen, lutar huvudet bakåt
   och blåser ut länge, och står sedan bara där. Sitter han håller han ciggen framför sig och vilar andra handen på magen. Används av startmenyn och början av dagen (dagstart.js),
   och CIGG.vila() när han blir stående ute utan att någon vill något. CIGGR() ritar röken och glöden. Inställningar i CIGK */
const CIGK={varv:13,still:7/* sekunder stilla innan han tänder */,prat:.6};
const CIGGORD=["Cigg och lugn. Mer behöver ingen människa.","Jag älskar dig. Jag pratar med ciggen.","Fred på jorden. Fem minuter av den, i alla fall.","Hör du? Ingen som beställer. Det är det vackraste som finns.","De säger att den dödar en. Det gör kunder också.","Det här är min meditation. Den har filter."];
const CIGG=(()=>{const mj=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};let t=-1,sagt=0;
 function pose(t,sitt){const u=t%CIGK.varv,bl=u>.5&&u<2.5,bak=mj(2.9,4.1,u)*(1-mj(11.4,12.6,u)),ut=mj(4,4.3,u)*(1-mj(6.6,7.6,u));
  return{arm:bl?"bloss":sitt?"rok":"rokned",arm2:sitt?"belly":"ficka",item:"cigg",mood:"lugn",hdx:-.4*bak+.06*(bl?1:0),look3:.12*bak,lean:-.07*bak,sover:bak>.35||u>1.3&&u<2.4?1:0,gap:ut>.1?.3:bak>.5?.15:undefined,sigh:mj(1.2,2.3,u)*(1-mj(4,6.8,u)),ciggl:mj(1.1,1.5,u)*(1-mj(2.2,2.7,u)),rokut:ut}}
 const fri=md=>mode==="spel"&&!P.in&&!P.mov&&!P.gor&&!P.sitt&&!P.lock&&!P.item&&!P.phone&&!(P.drink>0)&&!(P.fuck>0)&&!(P.glad>0)&&!P.boja&&!P.gomd&&!(P.beast>0)&&!P.rock&&!G.final&&!G.ask&&!G.over&&!G.lag&&!G.vild&&!G.slakt&&!(G.hell>0)&&!last()&&!/arg|rasande/.test(md)&&(P.still||0)>CIGK.still&&(t>=0||!(P.sayT>0))&&HUNDAR.bojd()==null;
 /* han står stilla ute och ingen vill något */
 function vila(dt,md){if(!fri(md)){t=-1;return null}if(t<0){t=0;sagt=Math.random()<CIGK.prat?0:1}t+=dt;if(!sagt&&t>7.8){sagt=1;const r=NYRAD("ciggpaus",CIGGORD);if(r)roffe(r)}return pose(t,0)}
 return{pose,vila,get t(){return t}}})();
/* röken ur munnen, den tunna strimman från glöden och hur den lyser när han drar. Bara bilder, inga nya lampor */
function CIGGR({sc,tex}){const map=tex(48,48,1,c=>{const g=c.createRadialGradient(24,24,2,24,24,23);g.addColorStop(0,"#d9dadb");g.addColorStop(.55,"#c4c6c899");g.addColorStop(1,"#c4c6c800");c.fillStyle=g;c.fillRect(0,0,48,48)}),V=new THREE.Vector3(),W=new THREE.Vector3(),L=Array.from({length:26},()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map,transparent:true,depthWrite:false,opacity:0}));s.layers.set(1);s.visible=false;sc.add(s);return{s,l:0,d:1,v:new THREE.Vector3(),z:1,o:1}});let n=0,a=0,b=0;
 const ny=(p,vx,vy,vz,z,d,o)=>{const q=L[n++%L.length];q.s.position.copy(p);q.v.set(vx,vy,vz);q.l=q.d=d;q.z=z;q.o=o;q.s.visible=true};
 return{fran(m,o,dt){if(o.item!=="cigg"||!m.hd)return;const r=m.arms[0],g=r.it&&r.it.cigg;if(g&&g.glod){const k=o.ciggl||0;g.glod.scale.setScalar(.55+.4*k);g.glod.material.color.setRGB(1,.34+.3*k,.1+.15*k);b-=dt;if(b<0&&g.visible){b=RM?.9:.38;g.glod.updateWorldMatrix(true,false);g.glod.getWorldPosition(V);ny(V,(Math.random()-.5)*2,11,0,2.2,2,.34)}}
   if(o.rokut>.05){a-=dt;if(a<0){a=RM?.3:.085;m.hd.updateWorldMatrix(true,false);V.set(0,-6,15);m.hd.localToWorld(V);W.set(0,-6,40);m.hd.localToWorld(W);W.sub(V).normalize();const v=16+16*o.rokut;ny(V,W.x*v+(Math.random()-.5)*5,W.y*v+6,W.z*v+(Math.random()-.5)*5,5,2.5,.5*o.rokut)}}},
  tick(dt,av){for(const q of L){if(!q.s.visible)continue;q.l-=dt;if(q.l<=0||av){q.s.visible=false;q.l=0;continue}const u=1-q.l/q.d;q.v.multiplyScalar(1-dt*.8);q.v.y+=dt*5;q.s.position.addScaledVector(q.v,dt);const z=q.z*(1+u*3.6);q.s.scale.set(z,z,1);q.s.material.opacity=q.o*Math.min(1,u*8)*(1-u)}}}}
