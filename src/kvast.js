/* ===== KVASTEN =====
   Alla som sopar: Roffe, gatstädaren, Benny och Micke. Formen ligger i kvastmodell.js (KVDEL), gjord i Blender med verktyg/blender/kvast.py: borstens spetsar på 0 och skaftet lutar KVLUT bakåt.
   Kvasten styr kroppen, inte tvärtom: först läggs borsten på marken (spets()), sedan dras skaftet till bröstet, och händerna får sina platser på skaftet. Förr satt den fast i händerna, och då svävade den över marken och ryckte.
   Går figuren skjuts den framför, står den still vilar den, och sopar den går borsten åt sidan längs marken och lyfts tillbaka. a.svep (0 till 1) är var i draget den är, annars går den av sig själv när figuren lutar eller vrider sig.
   Dammet: KVAST.damm(X,Z,{n,mork,vx,stor}). Aska flyger i flagor också. Ritas av rita() */
const KVLUT=Math.PI/6,KVK={drag:.8,/* sekunder per drag */drag_n:4,/* drag för en hög */};
const KVAST={moln:[],flagor:[],
 damm(X,Z,o={}){const n=o.n||2;for(let i=0;i<n;i++){if(this.moln.length>25)this.moln.shift();this.moln.push({X:X+rnd(-11,11),Z:Z+rnd(-7,7),y:rnd(1,5),t:0,d:rnd(.9,1.7),vx:(o.vx||0)*rnd(.5,1.1),vz:rnd(-7,7),vy:rnd(7,16),s:rnd(13,22)*(o.stor||1),m:o.mork?1:0,a:(o.a||.5)*rnd(.7,1)})}
  if(o.mork)for(let i=0;i<n*2;i++){if(this.flagor.length>23)this.flagor.shift();this.flagor.push({X:X+rnd(-9,9),Z:Z+rnd(-6,6),y:rnd(2,7),vx:(o.vx||0)*rnd(.7,1.8)+rnd(-14,14),vz:rnd(-22,22),vy:rnd(35,80),r:rnd(0,6),s:rnd(.8,2.3),t:0})}}};
function KVASTG({sc,mk,mat,FF,smT,G3}){const del=BLMOD(KVDEL),V=()=>new THREE.Vector3(),G=V(),H=V(),A=V(),U=V(),f=V(),n=V(),mi=new THREE.Matrix4(),qy=new THREE.Quaternion(),qx=new THREE.Quaternion(),YX=V().set(0,1,0),XX=V().set(1,0,0),ut=[0,1].map(()=>({t:V(),n:[0,0,0],f:[0,0,0]})),mjuk=u=>u*u*(3-2*u);
 const askM=mat({color:"#1b1714"}),sp=Array.from({length:26},()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:smT,color:"#9a8f80",transparent:true,depthWrite:false,opacity:0}));s.layers.set(1);s.visible=false;sc.add(s);return s}),fl=Array.from({length:24},()=>{const o=mk(G3.BOX,askM,sc,0,0,0,1,1,1);o.visible=false;o.castShadow=false;return o});
 /* var i draget: null när figuren inte sopar */
 const fas=(m,a,t)=>a.svep!=null?a.svep:(m.wk||0)<.35&&(Math.abs(a.twist||0)>.001||(a.lean||0)>.1)?(t/KVK.drag)%1:null;
 function spets(m,s){const d=(m.sp.b||0)*1.1,k=m.sp.short?.86:1;if(s==null){const w=m.wk||0;return G.set(15-12*w,0,(21+d)*(1-w)+w*(37+d+Math.sin(m.ph*2)*2.5))}
  if(s<.58){const e=mjuk(s/.58);return G.set((25-47*e)*k,0,(31+d)*k+7*Math.sin(Math.PI*e))}const e=mjuk((s-.58)/.42);return G.set((-22+47*e)*k,7*Math.sin(Math.PI*e),(31+d)*k)}
 /* före kroppen: hur mycket den vrider sig med draget */
 function kropp(m,a,t,dt){const s=m.kvS=fas(m,a,t),g=spets(m,s),K=m.kvP||(m.kvP=g.clone());K.lerp(g,Math.min(1,dt*(s==null?7:20)));return s==null?0:K.x/24*.3}
 /* efter kroppen: kvasten på plats, och var händerna tar */
 function satt(m){const s_=m.sp.short?.84:1;let o=m.kvast;if(!o){o=m.kvast=mk(del("kvast"),FF,m.g);o.scale.setScalar(s_)}o.visible=true;m.bod.updateMatrix();mi.copy(m.bod.matrix).invert();
  const g=m.kvP,sov=m.kvS;H.set(sov==null?4-4*(m.wk||0):g.x*.12-2,m.sy-(m.sp.short?9:12),(m.sp.short?21:15)+(m.sp.b||0)*.9).applyMatrix4(m.bod.matrix);G.set(g.x,g.y+15.5*s_,g.z);A.copy(H).sub(G);const l=A.length();A.divideScalar(l);
  const th=Math.acos(cl(A.y,-1,1)),y=Math.atan2(-A.x,-A.z);o.quaternion.copy(qy.setFromAxisAngle(YX,y)).multiply(qx.setFromAxisAngle(XX,KVLUT-th));o.position.set(g.x,g.y,g.z);
  U.copy(A).transformDirection(mi);m.arms.forEach((r,i)=>{const u=ut[i],k=r.k;u.t.copy(G).addScaledVector(A,l-(k>0?(m.sp.short?19:27):0)).applyMatrix4(mi);n.set(U.x*k,U.y,U.z);f.set(-.72,.05,.68);f.addScaledVector(n,-f.dot(n)).normalize();u.f[0]=f.x;u.f[1]=f.y;u.f[2]=f.z;f.cross(n);u.n[0]=f.x;u.n[1]=f.y;u.n[2]=f.z;if(r.hq){const q=r.ha.scale.x;u.t.sub(f.set(0,-5.7,2.2).multiplyScalar(q).applyQuaternion(r.hq))}});
  /* mitt i draget dammar det */if(sov!=null&&m.kvF!=null&&m.kvF<.22&&sov>=.22&&sov<.6){const roff=m.sp===P.sp&&P.sop>0;f.set(g.x,0,g.z);m.g.localToWorld(f);const r=m.ry||0;if(roff)KVAST.damm(f.x,f.z,{n:5,mork:1,vx:-46*Math.cos(r),stor:1.7,a:.95});else if(VAD.nu.vat<.35||f.x>PB.x0-180&&f.z<-960)KVAST.damm(f.x,f.z,{n:2,vx:-26*Math.cos(r),a:.32})}m.kvF=sov;return ut}
 function rita(dt,me){const M=KVAST.moln,F=KVAST.flagor;for(let i=M.length;i--;){const p=M[i];p.t+=dt;if(p.t>p.d)M.splice(i,1);else{p.X+=p.vx*dt;p.Z+=p.vz*dt;p.y+=p.vy*dt;p.vx*=Math.exp(-2.4*dt);p.vy*=Math.exp(-1.3*dt)}}for(let i=F.length;i--;){const p=F[i];p.t+=dt;p.vy-=190*dt;p.X+=p.vx*dt;p.Z+=p.vz*dt;p.y+=p.vy*dt;if(p.y<0){p.y=0;p.vy=0;p.vx*=.2;p.vz*=.2}if(p.t>1.5)F.splice(i,1)}
  sp.forEach((s,i)=>{const p=me?null:M[i];s.visible=!!p;if(!p)return;const u=p.t/p.d;s.position.set(p.X,markH(p.X,p.Z)+p.y+4,p.Z);const z=p.s*(.55+u*1.5);s.scale.set(z,z*.82,1);s.material.color.set(p.m?"#8d857b":"#9a8f80");s.material.opacity=p.a*Math.min(1,p.t*9)*(1-u)*(1-u*.3);s.material.rotation=p.X+u*.8});
  fl.forEach((o,i)=>{const p=me?null:F[i];o.visible=!!p;if(!p)return;o.position.set(p.X,markH(p.X,p.Z)+p.y+.6,p.Z);o.scale.set(p.s*1.4,p.s*.5,p.s);o.rotation.set(p.r+p.t*5*(p.y>0?1:0),p.r*2,p.r)})}
 return{kropp,satt,rita,bort(m){if(m.kvast)m.kvast.visible=false;m.kvP=null;m.kvF=null}}}
