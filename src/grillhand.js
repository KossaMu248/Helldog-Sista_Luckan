/* ===== HANDEN VID GRILLEN =====
   Verktygets spets får en punkt i världen (köttbiten), och handen, armen och kroppen räknas ut därifrån. Maten och verktyget läser samma kurvor här,
   så att de aldrig glider isär. Ingen pose här har fasta mått från kroppen: då hamnar handen i gallret eller bredvid maten.
   P.mal är målet för det han gör: {i plats på grillen, k korv eller burgare, upp:1 tar av, lagg:1 lägger på} eller {p:[x,y,z]} för brödet, såserna och det färdiga */
const GRH={vand:.8,upp:.66,lagg:.46,/* sekunder */hojd:14,/* så högt lyfts biten */griff:.38,/* här är greppet taget, del av rörelsen */slapp:.84,/* här släpper han efter en vändning */kast:.62,/* här släpper han biten mot varmhållaren */
 galler:102.6,/* gallrets ovansida */luft:7.5,/* så långt ovanför biten vilar spetsen */vila:-64,/* z för handen när den hämtar något */ sida:14,/* så långt bredvid biten ställer han sig */ fart:210};
/* hur högt biten är lyft, och hur långt den vänts, när v går från 0 till 1 */
const grLyft=v=>GRH.hojd*Math.sin(Math.PI*cl((v-GRH.griff)/(GRH.slapp-GRH.griff),0,1)),grVand=v=>mjuk((v-GRH.griff-.06)/(GRH.slapp-GRH.griff-.12)),
 grHem=()=>[CK[0]+12,116,GRH.vila];
/* biten på väg upp från grillen: l = {s biten, k, i, n antal platser, t sekunder, till: plats i varmhållaren eller -1 för brickan}. Ger läget, eller null när den är framme */
function grUpp(l,gp){const a=gp(l.i,l.n),v=l.t/GRH.upp,h=mjuk((v-GRH.griff)/(GRH.kast-GRH.griff)),p=[a[0],a[1]+GRH.hojd*h,a[2]-5*h];if(v<GRH.kast)return p;
 if(l.till<0){if(v>=1)return null;const e=mjuk((v-GRH.kast)/(1-GRH.kast)),b=grHem();return p.map((c,j)=>c+(b[j]-c)*e)}
 const b=varmPos(LA,l.till),d=cl(Math.abs(b[0]-p[0])/330,.28,.55),u=(l.t-GRH.kast*GRH.upp)/d;if(u>=1)return null;return[p[0]+(b[0]-p[0])*u,p[1]+(b[1]-p[1])*u+Math.sin(u*3.1416)*(10+Math.abs(b[0]-p[0])*.14),p[2]+(b[2]-p[2])*u]}
/* biten på väg ner på grillen */
const grNer=(a,v)=>{const b=grHem(),e=mjuk(v/.68);return[b[0]+(a[0]-b[0])*e,b[1]+(a[1]-b[1])*e+Math.sin(e*3.1416)*7,b[2]+(a[2]-b[2])*e]};
/* var han vill stå för att nå. null om det inte spelar någon roll */
function grStall(gp){const M=P.mal;if(!(P.actT>0)||!M||M.i===undefined)return null;const x=gp(M.i,M.n)[0];return Math.abs(CK[0]+GRH.sida-x)<12?null:cl(x-GRH.sida,Math.max(LA.r0,ST.grill[1]),LA.r1)}
function GRIPH(K_){const{gp}=K_,st={M:null,fr:null,tip:null,val:-1,byt:0,verk:"tong"};
 const verk=k=>NEM.verktyg(k)?k==="burgare"?"spad":"tong":"hand",inn=(a,b,e)=>a.map((c,i)=>c+(b[i]-c)*e),
  /* var på biten verktyget tar: tången runt änden närmast honom, spaden under, fingrarna ovanpå */pa=(p,w)=>[p[0],p[1]+(w==="spad"?-2.7:w==="hand"?4.4:1.9),p[2]-(w==="spad"?2:5.5)];
 /* vad handen gör just nu. vg: han står vid grillen. ledig: han får pyssla med köttet */
 function nu(dt,vg,ledig){const A=P.actT>0?P.act:null,M=P.mal;let o=null;
  if(A&&M){const v=cl(1-P.actT/P.act0,0,1);if(st.M!==M){st.M=M;st.fr=st.tip||grHem()}
   if(M.i!==undefined){const a=gp(M.i,M.n),w=verk(M.k),c=pa(a,w),grepp=w==="tong"?mjuk((v-GRH.griff+.1)/.1):0;
    if(M.lagg){const b=pa(grNer(a,v),w),ut=mjuk((v-.72)/.28);o={p:[b[0],b[1]+ut*GRH.luft,b[2]-ut*3],klo:v<.68?4.1:4.1+3*mjuk((v-.68)/.1),rull:0,verk:w,v:Math.min(1,v*5)}}
    else if(v<GRH.griff-.08){const e=mjuk(v/(GRH.griff-.08)),b=inn(st.fr,c,e);b[1]+=Math.sin(e*3.1416)*5;/* spaden kommer in bakifrån, längs gallret */if(w==="spad"){const q=mjuk((v/(GRH.griff-.08)-.45)/.55);b[2]-=(1-q)*9;b[1]=Math.max(b[1],GRH.galler+.3)}o={p:b,klo:7.4,rull:0,verk:w,v}}
    else if(M.upp){const b=grUpp({i:M.i,n:M.n,t:v*GRH.upp,till:M.till},gp),f=M.till>=0&&v>GRH.kast,e=f?mjuk((v-GRH.kast)/(1-GRH.kast)):0,q=f?pa([a[0],a[1]+GRH.hojd,a[2]-5],w):pa(b||grHem(),w);/* ett ryck åt sidan när den slängs */if(f){q[0]-=Math.sin(e*3.1416)*9;q[1]+=Math.sin(e*3.1416)*7}o={p:q,klo:7.4-3.3*grepp+(f?3*mjuk(e*4):0),rull:0,verk:w,v}}
    else{const ut=mjuk((v-GRH.slapp)/(1-GRH.slapp)),r=grVand(v);o={p:[c[0],c[1]+grLyft(v)+ut*GRH.luft,c[2]-(w==="spad"?Math.sin(ut*3.1416)*6:0)],klo:7.4-3.3*grepp+3*ut,rull:w==="spad"?Math.sin(r*3.1416)*.85:w==="tong"?Math.sin(r*3.1416)*1.2:0,verk:w,v}}}
   else if(M.p){const b=grHem(),e=Math.sin(Math.min(1,v*1.02)*3.1416);o={p:[b[0]+(M.p[0]-b[0])*e,b[1]+(M.p[1]-b[1])*e+Math.sin(e*3.1416)*4,b[2]+(M.p[2]-b[2])*e],klo:0,rull:0,verk:"hand",v}}}
  else if(!A&&vg&&ledig){/* pysslar: väljer den bit som snart behöver honom, svävar ovanför och petar till den ibland */const n=G.slots.length;if(st.val<0||!G.slots[st.val]||(st.byt-=dt)<0){let b=-1,bp=-9;G.slots.forEach((s,i)=>{if(!s)return;const x=gp(i,n)[0]-CK[0]-GRH.sida,v=(s.f?s.b:s.a)-Math.abs(x)/38-Math.max(0,-x-6)/24/* inte tvärs över magen */+(i===st.val?-.35:0);if(v>bp){bp=v;b=i}});st.val=b;st.byt=2.2+(T*7%1)*1.6}
   if(st.val>=0){const s=G.slots[st.val],w=verk(s.k),c=pa(gp(st.val,n),w==="spad"?"hand":w),x=RM?0:Math.sin(T*.9),pet=w==="hand"?0:Math.pow(Math.max(0,Math.sin(T*1.25)),8);/* fingrarna hålls högre: det är varmt */o={p:[c[0]+Math.sin(T*1.7)*1.4,c[1]+(GRH.luft+x*1.4)*(1-pet*(w==="spad"?.72:.88))+(w==="hand"?7:0),c[2]-1],klo:6.4-1.6*pet,rull:Math.sin(T*.7)*.14,verk:w,v:.5,lugn:1}}}
  if(!o){st.tip=null;st.M=null;st.verk=null;return null}
  /* mjuk mellan två saker han gör, exakt när han väl rör vid maten */if(o.lugn&&st.tip){const k=Math.min(1,dt*6.5);st.tip=inn(st.tip,o.p,k);o.p=st.tip}else st.tip=o.p;st.verk=o.verk;return o}
 return{nu,st}}
/* armen: a.gr = {p spetsen i världen (eller lok i bålens mått), klo, rull, verk}. Väljer hur brant verktyget hålls så att armen räcker och handen går fri från magen och gallret */
function GRIPA(H_){const{reach,handled,item,TL,SL}=H_,inv=new THREE.Matrix4(),tip=new THREE.Vector3(),up=new THREE.Vector3(),in_=new THREE.Vector3(),d=new THREE.Vector3(),W=new THREE.Vector3(),B=new THREE.Vector3(),of=new THREE.Vector3(),X=new THREE.Vector3(),Y=new THREE.Vector3(),Z=new THREE.Vector3(),M=new THREE.Matrix4(),Q=new THREE.Quaternion();
 return(m,r,g,dt)=>{const S_=r.s.position,q=r.ha.scale.x,w=g.verk,hand=w==="hand",L=hand?7.2*q:w==="spad"?SL:TL;
  if(g.p){m.g.updateMatrix();m.bod.updateMatrix();inv.multiplyMatrices(m.g.matrix,m.bod.matrix).invert();tip.set(...g.p).applyMatrix4(inv);up.set(0,1,0).transformDirection(inv)}else{tip.set(...g.lok);up.set(0,1,0)}
  /* utslaget från handleden till skaftet, från förra bilden: handen vrids mjukt */if(r.off)of.copy(r.off);else of.set(0,-3,5.5);if(hand)of.set(0,0,0);
  in_.copy(S_).sub(tip);in_.addScaledVector(up,-in_.dot(up));{/* bitar nära magen tas från sidan, annars hamnar näven framför ansiktet */const n=cl((60-in_.length())/16,0,1);in_.x+=r.k*(26*n-4)}const ho=in_.length()||1;in_.divideScalar(ho);/* spadens häl är sex enheter närmare magen än bladets mitt */if(w==="spad")tip.addScaledVector(in_,6);const mx=(m.L1+m.L2)*.985;let bp=1e9,bf=.6;
  for(let f=.22;f<1.3;f+=.06){d.copy(in_).multiplyScalar(Math.cos(f)).addScaledVector(up,Math.sin(f));W.copy(tip).addScaledVector(d,L).sub(of);const l=W.distanceTo(S_),fri=Math.hypot(W.x,W.z),s=Math.abs(f-(hand?.9:g.lugn?.46:.62))+Math.max(0,l-mx)*1.2+Math.max(0,(m.sp.short?27:21)-fri)*.11+Math.max(0,13-l)*.2+Math.max(0,W.y-S_.y+8)*.16+Math.max(0,(hand?6:14)-X.copy(W).sub(tip).dot(up))*.3;if(s<bp){bp=s;bf=f}}
  r.fi_=r.fi_===undefined?bf:r.fi_+(bf-r.fi_)*Math.min(1,dt*12);d.copy(in_).multiplyScalar(Math.cos(r.fi_)).addScaledVector(up,Math.sin(r.fi_));W.copy(tip).addScaledVector(d,L).sub(of);B.copy(W).sub(S_);if(B.length()>mx)W.copy(S_).addScaledVector(B.normalize(),mx);
  r.ut=r.upp=r.ora=r.kors=false;r.vr=r.vn=0;if(!r.t)r.t=W.clone();/* in i posen mjukt, sedan utan eftersläpning */r.gt=Math.min(1,(r.gt||0)+dt*5);r.t.lerp(W,Math.min(1,dt*14+r.gt*r.gt));reach(m,r,r.t);item(r,hand?null:w==="spad"?"spad":"tong");
  if(r.fi){r.fi.visible=r.kn.visible=r.pe.visible=false;r.gr.visible=!hand;r.ha.visible=hand}
  /* handflatan nedåt, fingrarna runt skaftet */Y.copy(d).negate();if(hand)handled(r,[[-.25*r.k,-1,-.35],[Y.x*r.k,Y.y,Y.z]],dt*1.6);else{X.crossVectors(up,d).normalize();handled(r,[[-.3,-.9,.25],[(-.62*X.x*r.k+Y.x*.7)*r.k,Y.y*.7-.1,Y.z*.7]],dt*1.6)}
  if(hand){r.off=null;return}const o=r.it[w==="spad"?"spad":"tong"];if(!r.off)r.off=new THREE.Vector3();r.off.set(0,-5,2.4).multiplyScalar(q).applyQuaternion(r.hq);o.position.copy(r.off);
  /* skaftet pekar alltid exakt mot spetsens punkt */Y.copy(r.t).add(r.off).sub(tip).normalize();Z.copy(up).addScaledVector(Y,-up.dot(Y)).normalize();X.crossVectors(Y,Z);M.makeBasis(X,Y,Z);o.quaternion.setFromRotationMatrix(M);if(g.rull)o.quaternion.multiply(Q.setFromAxisAngle(B.set(0,1,0),g.rull));if(o.klo)o.klo(g.klo);/* bladet ligger platt mot gallret hur brant skaftet än är */if(o.blad)o.blad.rotation.x=-Math.asin(cl(-Y.dot(up)*-1,-.99,.99))}}
