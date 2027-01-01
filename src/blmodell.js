/* ===== FIGURER GJORDA I BLENDER =====
   Formerna ligger packade i roffemodell.js (ROFDEL) och hundmodell.js (HELDEL), skrivna av verktyg/blender/bygg.py. BLMOD(L) ger en funktion som packar upp en del och minns den.
   ROFM(sp,R,D) lägger Roffes delar i stället för de skulpterade: allt för SP.roffe, huvud och händer för badroffe och sjukroffe. HELM(D) ger hela helveteshunden.
   D (avståndet till ytan) är kvar från den skulpterade formen i sculpt.js och räknas fram först när någon frågar.
   mt: hela tal är som i figur.js. Decimaler betyder att stycket har egna färger och form, så att shadern inte lägger brus på det: .3 tyg, 2.4 tofsar, 3.3 läder och horn, 4.3 byxtyg. 1.2 är Roffes öron, 3.1 sömmar */
/* packar upp en del till rena listor */const BLLAS=(L,d)=>{const SK=1/64,s=atob(L[d]),b=s.length,at=i=>s.charCodeAt(i);let o=0;const v=()=>{let r=0,k=0,c;do{c=at(o++);r|=(c&127)<<k;k+=7}while(c>127);return r>>>1^-(r&1)};
  const n=v(),f=v(),I=new Uint16Array(f*3),P=new Float32Array(n*3),C=new Float32Array(n*3),M=new Float32Array(n),N=new Float32Array(n*3);let h=0;
  for(let i=0;i<f*3;i++){const j=h-v();I[i]=j;if(j>=h)h=j+1}
  for(const[X,k]of[[P,SK],[C,1/255]])for(let a=0;a<3;a++){let l=0;for(let i=a;i<n*3;i+=3){l+=v();X[i]=l*k}}
  for(let i=0;i<n&&o<b;){const m=at(o++)/10,j=v();M.fill(m,i,i+j);i+=j}
  /* normalerna räknas här: varje stycke är för sig, så att kanterna mellan dem blir skarpa */
  for(let i=0;i<f*3;i+=3){const a=I[i]*3,c=I[i+1]*3,e=I[i+2]*3,x=P[c]-P[a],y=P[c+1]-P[a+1],z=P[c+2]-P[a+2],u=P[e]-P[a],w=P[e+1]-P[a+1],q=P[e+2]-P[a+2],X=y*q-z*w,Y=z*u-x*q,Z=x*w-y*u;for(const k of[a,c,e]){N[k]+=X;N[k+1]+=Y;N[k+2]+=Z}}
  for(let i=0;i<n*3;i+=3){const l=Math.sqrt(N[i]**2+N[i+1]**2+N[i+2]**2)||1;N[i]/=l;N[i+1]/=l;N[i+2]/=l}
  return{I,P,C,M,N}},
 BLMOD=L=>{const K={},las=d=>BLLAS(L,d);
 const geo=(q,sp)=>{const g=new THREE.BufferGeometry(),x=a=>sp?a.map((v,i)=>i%3?v:-v):a,I=sp?q.I.slice():q.I;if(sp)for(let i=0;i<I.length;i+=3){const t=I[i];I[i]=I[i+1];I[i+1]=t}for(const[k,a,n]of[["position",x(q.P),3],["normal",x(q.N),3],["color",q.C,3],["mt",q.M,1]])g.setAttribute(k,new THREE.BufferAttribute(a,n));g.setIndex(new THREE.BufferAttribute(I,1));return g};
 return d=>K[d]||(K[d]=(q=>/^(up|fo|ha|fi|pe|kn)$/.test(d)?[geo(q),geo(q,1)]:geo(q))(las(d)))},
 blD=(g,d,D)=>{for(const e of[].concat(g))if(!("D"in e)){let f;Object.defineProperty(e,"D",{get:()=>f||(f=[].concat(D(d))[0]),set:v=>{f=v},configurable:true})}return g};
const ROFM=(()=>{const del=BLMOD(ROFDEL);return(sp,R,D)=>{for(const d of sp===SP.roffe?Object.keys(ROFDEL).filter(k=>k!=="st"):["head","ha","fi","pe","kn"]){const g=del(d);if(sp===SP.roffe)blD(g,d,D);R[d]=g}return R}})();
const HELM=(()=>{const del=BLMOD(HELDEL);return D=>{const R={};for(const d in HELDEL)R[d]=blD(del(d),d,D);return R}})();
/* strumpan han har på foten när en sko är borta */const ROFSTR=()=>ROFSTR.g||(ROFSTR.g=BLMOD(ROFDEL)("st"));
/* Roffes känga för sig: kängorna han hittar (klader.js) är samma form i andra färger */const ROFBO=()=>BLMOD(ROFDEL)("bo");
/* ===== ALLA ANDRA MÄNNISKOR =====
   Satsen (satsmodell.js, SATDEL) är skor, byxben och ärmar i relativa färger: .5 är plaggets egen färg, mt över 6 är en färg som är sig själv. Händerna är Roffes, i personens egen hudfärg.
   KUNDEL (kundmodell.js) är de kunder som har eget huvud och egen bål. satsHar() i sculpt.js säger vad som kommer härifrån, så att byggtrådarna låter bli att skulptera det */
const MANM=(()=>{const R_={},K=new Map(),ra=(L,n,d)=>R_[n+d]||(R_[n+d]=BLLAS(L,d)),mem=(k,f)=>{let g=K.get(k);if(!g)K.set(k,g=f());return g},
 attr=(P,N,C,M,I)=>{const g=new THREE.BufferGeometry();for(const[k,a,n]of[["position",P,3],["normal",N,3],["color",C,3],["mt",M,1]])g.setAttribute(k,new THREE.BufferAttribute(a,n));g.setIndex(new THREE.BufferAttribute(I,1));return g},
 spegl=g=>{const a=g.attributes,I=g.index.array.slice(),x=v=>v.map((q,i)=>i%3?q:-q);for(let i=0;i<I.length;i+=3){const t=I[i];I[i]=I[i+1];I[i+1]=t}return attr(x(a.position.array),x(a.normal.array),a.color.array,a.mt.array,I)},
 /* delar: [namn, färg], skalas i sidled med k */sats=(L,k=1)=>{const A=L.map(([d,c])=>[ra(SATDEL,"s",d),c]),n=A.reduce((s,[q])=>s+q.M.length,0),m=A.reduce((s,[q])=>s+q.I.length,0),P=new Float32Array(n*3),N=new Float32Array(n*3),C=new Float32Array(n*3),M=new Float32Array(n),I=new Uint16Array(m);let o=0,p=0;
  for(const[q,c]of A){N.set(q.N,o*3);for(let i=0;i<q.M.length;i++){const f=q.M[i]>5.95,j=o+i;M[j]=f?q.M[i]-6:q.M[i];for(let a=0;a<3;a++){P[j*3+a]=q.P[i*3+a]*(a===1?1:k);C[j*3+a]=f?q.C[i*3+a]:q.C[i*3+a]*2*c[a]}}for(let i=0;i<q.I.length;i++)I[p+i]=q.I[i]+o;o+=q.M.length;p+=q.I.length}return attr(P,N,C,M,I)};
 const HUD0=[223/255,166/255,140/255],hand=(d,sk)=>{const q=ra(ROFDEL,"r",d),s=hx3(sk),C=q.C.map((v,i)=>v/HUD0[i%3]*s[i%3]);const g=attr(q.P,q.N,C,q.M,q.I);return[g,spegl(g)]};
 let egna=null;
 return(sp,R,D)=>{const H=satsHar(sp);if(!H)return R;const c=hx3(sp.coat||"#888"),l=hx3(sp.leg||"#444");
  if(H.hand)for(const d of["ha","fi","pe","kn"])R[d]=mem(d+sp.skin,()=>hand(d,sp.skin));
  if(H.ben){const[t,s]={jeans:["tj","sj"],cargo:["tc","sc"],fin:["tf","sf"]}[H.ben]||["tp","sp"];R.th=mem(t+sp.leg+H.lw+(sp.bx||""),()=>sats([[t,l],...(sp.bx==="lapp"?[["tk",l]]:[])],H.lw));R.sh=mem(s+sp.leg+H.lw,()=>sats([[s,l]],H.lw))}
  if(H.sko)R.bo=mem("bo"+H.sko+H.skf,()=>sats([[{gympa:"bg",kanga:"bk",fin:"bf"}[H.sko],hx3(H.skf)]]));
  if(H.arm){const[u,f,w]={dun:["ud","fd",6.2],kavaj:["uk","fk",5.3],lang:["ul","fl",5.7],vid:["us","fs",5.8],blixt:["ub","fb",5.6]}[H.arm],k=H.aw/w,la=sp.lapp&&hx3(sp.lapp);R.up=mem(u+sp.coat+k+(sp.lapp||""),()=>{const g=sats([[u,c],...(la?[["ua",la]]:[])],k);return[g,spegl(g)]});R.fo=mem(f+sp.coat+k,()=>{const g=sats([[f,c]],k);return[g,spegl(g)]})}
  if(H.egen){const n=H.egen;for(const d of["head","torso"])R[d]=mem(n+d,()=>{const q=ra(KUNDEL,"k",n+"_"+d);return attr(q.P,q.N,q.C,q.M,q.I)});if(D)for(const d of["head","torso"])blD(R[d],d,D)}
  return R}})();
