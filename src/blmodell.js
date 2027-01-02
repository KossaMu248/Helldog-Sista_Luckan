/* ===== FIGURER GJORDA I BLENDER =====
   Formerna ligger packade i roffemodell.js (ROFDEL) och hundmodell.js (HELDEL), skrivna av verktyg/blender/bygg.py. BLMOD(L) ger en funktion som packar upp en del och minns den.
   ROFM(sp,R,D) lägger Roffes delar i stället för de skulpterade: allt för SP.roffe, huvud och händer för badroffe och sjukroffe. HELM(D) ger hela helveteshunden.
   D (avståndet till ytan) är kvar från den skulpterade formen i sculpt.js och räknas fram först när någon frågar.
   mt: hela tal är som i figur.js. Decimaler betyder att stycket har egna färger och form, så att shadern inte lägger brus på det: .3 tyg, 2.4 tofsar, 3.3 läder och horn, 4.3 byxtyg. 1.2 är Roffes öron, 3.1 sömmar */
/* packar upp deflate (samma kod som i folkmodell.js): formerna blir nästan hälften så stora */
const BLUPP=(()=>{const LB=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258],LX=[0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0],DB=[1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577],DX=DB.map((_,i)=>i<2?0:(i>>1)-1),OR=[16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15];
 const trad=l=>{const c=new Uint16Array(16),o=new Uint16Array(16),s=new Uint16Array(l.length);for(const v of l)c[v]++;c[0]=0;for(let i=1;i<16;i++)o[i]=o[i-1]+c[i-1];l.forEach((v,i)=>{if(v)s[o[v]++]=i});return{c,s}};
 function packaUpp(b64){const S=atob(b64),B=new Uint8Array(S.length);for(let i=0;i<B.length;i++)B[i]=S.charCodeAt(i);let U=new Uint8Array(B.length*4),n=0,p=0,bb=0,bn=0,sist=0;
  const bit=k=>{while(bn<k){bb|=B[p++]<<bn;bn+=8}const v=bb&(1<<k)-1;bb>>>=k;bn-=k;return v},sym=t=>{let c=0,f=0,i=0;for(let l=1;l<16;l++){c|=bit(1);const k=t.c[l];if(c-k<f)return t.s[i+c-f];i+=k;f=f+k<<1;c<<=1}throw new Error("trasig form")},ny=k=>{if(n+k>U.length){const V=new Uint8Array(Math.max(U.length*2,n+k));V.set(U);U=V}};
  while(!sist){sist=bit(1);const t=bit(2);if(!t){bb=bn=0;const l=B[p]|B[p+1]<<8;p+=4;ny(l);U.set(B.subarray(p,p+l),n);n+=l;p+=l;continue}let a,d;
   if(t===1){a=trad(Array.from({length:288},(_,i)=>i<144?8:i<256?9:i<280?7:8));d=trad(Array(30).fill(5))}else{const hl=bit(5)+257,hd=bit(5)+1,hc=bit(4)+4,c=Array(19).fill(0),l=[];for(let i=0;i<hc;i++)c[OR[i]]=bit(3);const q=trad(c);while(l.length<hl+hd){const s=sym(q);if(s<16)l.push(s);else{const v=s===16?l[l.length-1]:0;for(let k=s===16?3+bit(2):s===17?3+bit(3):11+bit(7);k--;)l.push(v)}}a=trad(l.slice(0,hl));d=trad(l.slice(hl))}
   for(;;){const s=sym(a);if(s===256)break;if(s<256){ny(1);U[n++]=s;continue}const l=LB[s-257]+bit(LX[s-257]),e=sym(d),o=DB[e]+bit(DX[e]);ny(l);for(let i=0;i<l;i++,n++)U[n]=U[n-o]}}
  return U.subarray(0,n)}
 return packaUpp})();
const BLMOD=L=>{const K={},SK=1/64;
 function las(d){const s=BLUPP(L[d]),b=s.length,at=i=>s[i];let o=0;const v=()=>{let r=0,k=0,c;do{c=at(o++);r|=(c&127)<<k;k+=7}while(c>127);return r>>>1^-(r&1)};
  const n=v(),f=v(),I=new Uint16Array(f*3),P=new Float32Array(n*3),C=new Float32Array(n*3),M=new Float32Array(n),N=new Float32Array(n*3);let h=0;
  for(let i=0;i<f*3;i++){const j=h-v();I[i]=j;if(j>=h)h=j+1}
  for(const[X,k]of[[P,SK],[C,1/255]])for(let a=0;a<3;a++){let l=0;for(let i=a;i<n*3;i+=3){l+=v();X[i]=l*k}}
  for(let i=0;i<n&&o<b;){const m=at(o++)/10,j=v();M.fill(m,i,i+j);i+=j}
  /* normalerna räknas här: varje stycke är för sig, så att kanterna mellan dem blir skarpa */
  for(let i=0;i<f*3;i+=3){const a=I[i]*3,c=I[i+1]*3,e=I[i+2]*3,x=P[c]-P[a],y=P[c+1]-P[a+1],z=P[c+2]-P[a+2],u=P[e]-P[a],w=P[e+1]-P[a+1],q=P[e+2]-P[a+2],X=y*q-z*w,Y=z*u-x*q,Z=x*w-y*u;for(const k of[a,c,e]){N[k]+=X;N[k+1]+=Y;N[k+2]+=Z}}
  for(let i=0;i<n*3;i+=3){const l=Math.sqrt(N[i]**2+N[i+1]**2+N[i+2]**2)||1;N[i]/=l;N[i+1]/=l;N[i+2]/=l}
  return{I,P,C,M,N}}
 const geo=(q,sp)=>{const g=new THREE.BufferGeometry(),x=a=>sp?a.map((v,i)=>i%3?v:-v):a,I=sp?q.I.slice():q.I;if(sp)for(let i=0;i<I.length;i+=3){const t=I[i];I[i]=I[i+1];I[i+1]=t}for(const[k,a,n]of[["position",x(q.P),3],["normal",x(q.N),3],["color",q.C,3],["mt",q.M,1]])g.setAttribute(k,new THREE.BufferAttribute(a,n));g.setIndex(new THREE.BufferAttribute(I,1));return g};
 return d=>K[d]||(K[d]=(q=>/^(up|fo|ha|fi|pe|kn|grepp|tag_[ts])$/.test(d)?[geo(q),geo(q,1)]:geo(q))(las(d)))},
 blD=(g,d,D)=>{for(const e of[].concat(g))if(!("D"in e)){let f;Object.defineProperty(e,"D",{get:()=>f||(f=[].concat(D(d))[0]),set:v=>{f=v},configurable:true})}return g};
const ROFM=(()=>{const del=BLMOD(ROFDEL);return(sp,R,D)=>{for(const d of sp===SP.roffe?Object.keys(ROFDEL).filter(k=>k!=="st"):["head","ha","fi","pe","kn"]){const g=del(d);if(sp===SP.roffe)blD(g,d,D);R[d]=g}return R}})();
const HELM=(()=>{const del=BLMOD(HELDEL);return D=>{const R={};for(const d in HELDEL)R[d]=blD(del(d),d,D);return R}})();
/* strumpan han har på foten när en sko är borta */const ROFSTR=()=>ROFSTR.g||(ROFSTR.g=BLMOD(ROFDEL)("st"));
/* Roffes känga för sig: kängorna han hittar (klader.js) är samma form i andra färger */const ROFBO=()=>BLMOD(ROFDEL)("bo");
/* målade naglar: varje nagel är ett eget litet stycke på femton punkter */const NAGEL=(g,f)=>{const I=g.index.array,C=g.attributes.color.array,n=C.length/3,u=Int32Array.from({length:n},(_,i)=>i),r=i=>{while(u[i]!==i)i=u[i]=u[u[i]];return i},N=new Int32Array(n);for(let i=0;i<I.length;i+=3){u[r(I[i])]=r(I[i+1]);u[r(I[i+1])]=r(I[i+2])}for(let i=0;i<n;i++)N[r(i)]++;for(let i=0;i<n;i++)if(N[r(i)]===15)C.set(f,i*3)};
/* lantfolket och raggarna (lantform.js): kroppen har de av FOLKM, här läggs huvudet på, det de bär ovanpå kläderna, och stövlar i egen färg */
const LANDM=(()=>{const del=BLMOD(LANDEL),ST={};return(sp,R)=>{if(!sp.land)return R;R.head=del(sp.land+"_head");if(sp.land+"_pa"in LANDEL)R.ac=del(sp.land+"_pa");if(sp.bar){/* bar överkropp: egen bål och egna överarmar, avståndsformen är kvar från tröjan */const D=R.torso.D,g=del(sp.land+"_bal"),a=del(sp.land+"_arm");g.D=D;R.torso=g;R.up=[a,a];/* den som har egna ben, underarmar och skor också (Mona) */for(const[k,d]of[["th","lar"],["sh","smal"],["bo","sko"]])if(sp.land+"_"+d in LANDEL)R[k]=del(sp.land+"_"+d);if(sp.land+"_under"in LANDEL){const u=del(sp.land+"_under");R.fo=[u,u]}if(sp.hand)for(const k of["ha","fi","pe","kn"])R[k]=R[k].map(g=>{const c=g.clone();c.scale(sp.hand,sp.hand,sp.hand);if(sp.naglar)NAGEL(c,hx3(sp.naglar));return c})}if(sp.stovel){R.bo=ST[sp.stovel]||(ST[sp.stovel]=(()=>{const g=del("stovel").clone(),c=g.attributes.color.array,k=hx3(sp.stovel);for(let i=0;i<c.length;i++)c[i]=Math.min(1,c[i]*2*k[i%3]);return g})())}return R}})();
