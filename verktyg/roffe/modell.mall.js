/* ===== ROFFES FORM, GJORD I BLENDER =====
   Filen skrivs av verktyg/roffe/roffe.py: ändra där och gör om den, aldrig här.
   ROFM(sp,R) lägger de färdiga delarna i stället för de skulpterade (humanParts i sculpt.js): allt för SP.roffe, huvud och händer för badroffe och sjukroffe.
   D (avståndet till ytan) är kvar från den skulpterade formen och räknas fram först när någon frågar. mt 2.4 är skägg med egen färg per tofs, 3.1 sömmar */
const ROFM=(()=>{const L={
/*DATA*/};
 const K={},SK=1/64;
 function las(d){const s=atob(L[d]),b=s.length,at=i=>s.charCodeAt(i);let o=0;const v=()=>{let r=0,k=0,c;do{c=at(o++);r|=(c&127)<<k;k+=7}while(c>127);return r>>>1^-(r&1)};
  const n=v(),f=v(),I=new Uint16Array(f*3),P=new Float32Array(n*3),C=new Float32Array(n*3),M=new Float32Array(n),N=new Float32Array(n*3);let h=0;
  for(let i=0;i<f*3;i++){const j=h-v();I[i]=j;if(j>=h)h=j+1}
  for(const[X,k]of[[P,SK],[C,1/255]])for(let a=0;a<3;a++){let l=0;for(let i=a;i<n*3;i+=3){l+=v();X[i]=l*k}}
  for(let i=0;i<n&&o<b;){const m=at(o++)/10,j=v();M.fill(m,i,i+j);i+=j}
  /* normalerna räknas här: varje stycke är för sig, så att kanterna mellan dem blir skarpa */
  for(let i=0;i<f*3;i+=3){const a=I[i]*3,c=I[i+1]*3,e=I[i+2]*3,x=P[c]-P[a],y=P[c+1]-P[a+1],z=P[c+2]-P[a+2],u=P[e]-P[a],w=P[e+1]-P[a+1],q=P[e+2]-P[a+2],X=y*q-z*w,Y=z*u-x*q,Z=x*w-y*u;for(const k of[a,c,e]){N[k]+=X;N[k+1]+=Y;N[k+2]+=Z}}
  for(let i=0;i<n*3;i+=3){const l=Math.sqrt(N[i]**2+N[i+1]**2+N[i+2]**2)||1;N[i]/=l;N[i+1]/=l;N[i+2]/=l}
  return{I,P,C,M,N}}
 const geo=(q,sp)=>{const g=new THREE.BufferGeometry(),x=a=>sp?a.map((v,i)=>i%3?v:-v):a,I=sp?q.I.slice():q.I;if(sp)for(let i=0;i<I.length;i+=3){const t=I[i];I[i]=I[i+1];I[i+1]=t}for(const[k,a,n]of[["position",x(q.P),3],["normal",x(q.N),3],["color",q.C,3],["mt",q.M,1]])g.setAttribute(k,new THREE.BufferAttribute(a,n));g.setIndex(new THREE.BufferAttribute(I,1));return g};
 const par={up:1,fo:1,ha:1,fi:1,pe:1,kn:1},del=d=>K[d]||(K[d]=(q=>par[d]?[geo(q),geo(q,1)]:geo(q))(las(d)));
 return(sp,R,D)=>{for(const d of sp===SP.roffe?Object.keys(L):["head","ha","fi","pe","kn"]){const g=del(d);if(sp===SP.roffe)for(const e of[].concat(g))if(!("D"in e)){let f;Object.defineProperty(e,"D",{get:()=>f||(f=[].concat(D(d))[0]),set:v=>{f=v},configurable:true})}R[d]=g}return R}})();
