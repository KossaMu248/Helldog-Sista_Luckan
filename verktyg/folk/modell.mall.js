/* ===== FOLKETS FORMER, GJORDA I BLENDER =====
   Filen skrivs av verktyg/folk/folk.py: ändra där och gör om den, aldrig här.
   En form per plagg (bal_, up_, fo_), byxa (th_, sh_), sko och hand, som delas av alla, och ett eget huvud (hv_) för den som har bl:1 i data.js.
   FOLKM(sp,R,D) lägger delarna i R. Färgerna kommer ur figurens egna (PA, FARG_), och bålen töjs efter figurens mått: profilen mäts ur den skulpterade formen (D), som också är det armarna och sakerna mäts mot.
   Delarna är packade (deflate) och packas upp först när någon behöver dem. Ligger efter figur.js så att byggtrådarna slipper filen.
   Varje stycke: två färger ur PA och blandningen mellan dem, ljusstyrka, mt (2.4 hår med egen färg per lock, 1.2 öron, 3.1 sömmar) och tagg (1 dubbelknäppt, 2 enkelknäppt, 3 lappar på armbågen, 4 helt blixtlås) */
const FOLKM=(()=>{const L={
/*DATA*/},PA=/*PAL*/;
 /* deflate: litet och långsamt nog att skriva själv, snabbt nog för några kB. Webbläsarens egen går bara att vänta på */
 const LB=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258],LX=[0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0],DB=[1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577],DX=DB.map((_,i)=>i<2?0:(i>>1)-1),OR=[16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15];
 const trad=l=>{const c=new Uint16Array(16),o=new Uint16Array(16),s=new Uint16Array(l.length);for(const v of l)c[v]++;c[0]=0;for(let i=1;i<16;i++)o[i]=o[i-1]+c[i-1];l.forEach((v,i)=>{if(v)s[o[v]++]=i});return{c,s}};
 function packaUpp(b64){const S=atob(b64),B=new Uint8Array(S.length);for(let i=0;i<B.length;i++)B[i]=S.charCodeAt(i);let U=new Uint8Array(B.length*4),n=0,p=0,bb=0,bn=0,sist=0;
  const bit=k=>{while(bn<k){bb|=B[p++]<<bn;bn+=8}const v=bb&(1<<k)-1;bb>>>=k;bn-=k;return v},sym=t=>{let c=0,f=0,i=0;for(let l=1;l<16;l++){c|=bit(1);const k=t.c[l];if(c-k<f)return t.s[i+c-f];i+=k;f=f+k<<1;c<<=1}throw new Error("trasig form")},ny=k=>{if(n+k>U.length){const V=new Uint8Array(Math.max(U.length*2,n+k));V.set(U);U=V}};
  while(!sist){sist=bit(1);const t=bit(2);if(!t){bb=bn=0;const l=B[p]|B[p+1]<<8;p+=4;ny(l);U.set(B.subarray(p,p+l),n);n+=l;p+=l;continue}let a,d;
   if(t===1){a=trad(Array.from({length:288},(_,i)=>i<144?8:i<256?9:i<280?7:8));d=trad(Array(30).fill(5))}else{const hl=bit(5)+257,hd=bit(5)+1,hc=bit(4)+4,c=Array(19).fill(0),l=[];for(let i=0;i<hc;i++)c[OR[i]]=bit(3);const q=trad(c);while(l.length<hl+hd){const s=sym(q);if(s<16)l.push(s);else{const v=s===16?l[l.length-1]:0;for(let k=s===16?3+bit(2):s===17?3+bit(3):11+bit(7);k--;)l.push(v)}}a=trad(l.slice(0,hl));d=trad(l.slice(hl))}
   for(;;){const s=sym(a);if(s===256)break;if(s<256){ny(1);U[n++]=s;continue}const l=LB[s-257]+bit(LX[s-257]),e=sym(d),o=DB[e]+bit(DX[e]);ny(l);for(let i=0;i<l;i++,n++)U[n]=U[n-o]}}
  return U.subarray(0,n)}
 const K={};function las(d){if(K[d])return K[d];const B=packaUpp(L[d]);let o=0;const v=()=>{let r=0,k=0,c;do{c=B[o++];r|=(c&127)<<k;k+=7}while(c>127);return r>>>1^-(r&1)},sk=1/v(),m=v(),st=[];let n=0,f=0;
  for(let i=0;i<m;i++){const q={n:v(),f:v(),a:v(),b:v(),mt:v()/10,tg:v(),n0:n,f0:f};n+=q.n;f+=q.f;st.push(q)}
  const I=new Uint16Array(f*3),P=new Float32Array(n*3),T_=new Float32Array(n),S_=new Float32Array(n);for(const q of st){let h=0;for(let i=q.f0*3;i<(q.f0+q.f)*3;i++){const j=h-v();I[i]=j;if(j>=h)h=j+1}}
  for(let a=0;a<3;a++){let l=0;for(let i=a;i<n*3;i+=3){l+=v();P[i]=l*sk}}for(let i=0;i<n;i++)T_[i]=B[o++]/255;let l=0;for(let i=0;i<n;i++){l=l+B[o++]&255;S_[i]=l/120}
  return K[d]={st,I,P,T_,S_}}
 /* färgerna: figurens egna, och det som är samma på alla */
 const FARG_=sp=>{const g=sp.goat||sp.skagg||[],v=sp.vest||["#b07c38","#55331a"],sk=sko(sp),f={coat:sp.coat,skin:sp.skin,leg:sp.leg,hair:sp.hair||"#2a1c14",hc:sp.hc||"#333333",must:sp.must||sp.hair||"#2a1c14",g0:g[0]||"#888888",g1:g[1]||"#aaaaaa",sko:sk[1],vest:v[0],vest2:v[1],lapp:sp.lapp||"#4a3626"},c={};for(const k in f)c[k]=hx3(f[k]);c.slips=sp.slips||[[.42,.13,.12],[.13,.24,.38],[.2,.32,.2],[.45,.32,.12]][(sp.v||0)%4];return n=>{const[b,k]=n.split("*"),q=b[0]==="#"?hx3(b):c[b];if(!k)return q;const m=k.split(",").map(Number);return q.map((x,i)=>x*(m[i]??m[0]))}};
 /* samma val av sko som i humanParts */
 const sko=sp=>{const k=sp.sk||(sp.kind==="zip"?"gympa":sp.kind==="suit"?"fin":"kanga");return[k,sp.skf||{gympa:["#3a4350","#6e2f2a","#d0c8ba","#4b4f45"][(sp.v||0)/5%4|0],fin:"#2b1c16",kanga:"#3b2f28"}[k]]};
 function geo(d,sp,o={}){const q=las(d),F=FARG_(sp),st=q.st.filter(s=>o.tg?o.tg(s.tg):!s.tg);let n=0,f=0;for(const s of st){n+=s.n;f+=s.f}
  const P=new Float32Array(n*3),N=new Float32Array(n*3),C=new Float32Array(n*3),M=new Float32Array(n),I=n>65535?new Uint32Array(f*3):new Uint16Array(f*3);let a=0,b=0;
  for(const s of st){const A=F(PA[s.a]),B=F(PA[s.b]);P.set(q.P.subarray(s.n0*3,(s.n0+s.n)*3),a*3);M.fill(s.mt,a,a+s.n);for(let i=0;i<s.n;i++){const t=q.T_[s.n0+i],l=q.S_[s.n0+i];for(let k=0;k<3;k++)C[(a+i)*3+k]=Math.min(1,(A[k]+(B[k]-A[k])*t)*l)}for(let i=0;i<s.f*3;i++)I[b+i]=q.I[s.f0*3+i]+a;a+=s.n;b+=s.f*3}
  if(o.toj)o.toj(P);if(o.farg)o.farg(P,C);
  if(o.sp){for(let i=0;i<n*3;i+=3)P[i]=-P[i];for(let i=0;i<I.length;i+=3){const t=I[i];I[i]=I[i+1];I[i+1]=t}}
  /* normalerna räknas här: varje stycke är för sig, så att kanterna mellan dem blir skarpa */
  for(let i=0;i<I.length;i+=3){const a=I[i]*3,c=I[i+1]*3,e=I[i+2]*3,x=P[c]-P[a],y=P[c+1]-P[a+1],z=P[c+2]-P[a+2],u=P[e]-P[a],w=P[e+1]-P[a+1],r=P[e+2]-P[a+2],X=y*r-z*w,Y=z*u-x*r,Z=x*w-y*u;for(const k of[a,c,e]){N[k]+=X;N[k+1]+=Y;N[k+2]+=Z}}
  for(let i=0;i<n*3;i+=3){const l=Math.sqrt(N[i]**2+N[i+1]**2+N[i+2]**2);if(l>1e-9){N[i]/=l;N[i+1]/=l;N[i+2]/=l}else N[i+1]=1}
  const g=new THREE.BufferGeometry();for(const[k,v,m]of[["position",P,3],["normal",N,3],["color",C,3],["mt",M,1]])g.setAttribute(k,new THREE.BufferAttribute(v,m));g.setIndex(new THREE.BufferAttribute(I,1));return g}
 /* bålens profil: halva bredden, fram och bak på olika höjd, mätt ur den skulpterade formen */
 const Y0=-7,DY=2.5,NY=19,profil=(D,lng)=>{const mot=(x,y,z,dx,dz)=>{let s=0;for(let i=0;i<60;i++){const d=D(x+dx*s,y,z+dz*s);if(d<.04||s>46)break;s+=Math.max(.05,d*.8)}return 46-s},U=[];for(let i=-(lng?8:0);i<NY;i++){const y=Y0+i*DY,f=mot(0,y,46,0,-1),b=mot(0,y,-46,0,1),c=(f-b)/2;U.push([mot(46,y,c,-1,0),f,-b])}return{U,y0:Y0-(lng?8:0)*DY}};
 const RP={};/* töjningen från förebilden till figuren. Mitt fram följer formen bredden (där sitter slag och fickor, som är målade efter den), ute i sidan följer den kroppen */
 const tojB=(sp,ty,D,Dr)=>{const lng=ty==="long",r=RP[ty]||(RP[ty]=profil(Dr(),lng)),q=profil(D,lng),n=r.U.length,w=sp.w||1,hn=1+((sp.b||0)-2)*.03;return P=>{for(let i=0;i<P.length;i+=3){const x=P[i],y=P[i+1],z=P[i+2],t=cl((Math.min(Math.max(y,ty==="suit"?6:-99),39)-r.y0)/DY,0,n-1.001),j=t|0,u=t-j,g=(U,k)=>U[j][k]+(U[j+1][k]-U[j][k])*u,a=[g(r.U,0),g(r.U,1),g(r.U,2)],b=[g(q.U,0),g(q.U,1),g(q.U,2)],ut=Math.min(1,Math.abs(x)/a[0]),sx=w+(b[0]/a[0]-w)*ut*ut,c0=(a[1]+a[2])/2,c1=(b[1]+b[2])/2,zn=z>c0?c1+(z-c0)*(b[1]-c1)/(a[1]-c0):c1+(z-c0)*(b[2]-c1)/(a[2]-c0),h=sm(40,45.5,y),/* skörten går fri från låren även på den smale */fr=y<6&&z>c0&&/suit|shirt|tee|vest/.test(ty)?(Math.max(1,12.6/b[1])-1)*sm(6,-5,y)*zn:0;P[i]=x*(sx+(hn-sx)*h);P[i+2]=zn+fr+((z+.6)*hn-.6-zn)*h}}};
 const skala=(a,b=a)=>P=>{for(let i=0;i<P.length;i+=3){P[i]*=a;P[i+2]*=b}},PC={},spara=(k,f)=>PC[k]||(PC[k]=f()),par=(d,sp,o)=>[geo(d,sp,o),geo(d,sp,{...o,sp:1})];
 return(sp,R,D)=>{const w=sp.w||1,b=sp.b||0,pt=plaggTyp(sp),ty={quilt:"blixt"}[pt]||(("bal_"+pt)in L?pt:"blixt"),gm=/sweat|tee|vest/.test(sp.kind),W=Math.min(w,1.12),aw=(gm?5.8:ty==="dun"?6.2:ty==="long"?5.7:ty==="suit"?5.3:5.6)*W+b*.12,a0=(gm?5.8:ty==="dun"?6.2:ty==="long"?5.7:ty==="suit"?5.3:5.6)+.24,dub=(sp.v||0)%20<10;
  const t=R.torso=geo("bal_"+ty,sp,{tg:g=>!g||g===1&&dub||g===2&&!dub||g===4&&!sp.slit,toj:tojB(sp,ty,D(sp),()=>D(KITREF[ty]))});let f;Object.defineProperty(t,"D",{get:()=>f||(f=D(sp)),set:v=>{f=v},configurable:true});
  const A_={tg:g=>!g||g===3&&!!sp.lapp,toj:skala(aw/a0)},kA=ty+aw+sp.coat+sp.skin+(sp.lapp||"");R.up=spara("u"+kA,()=>par("up_"+ty,sp,A_));R.fo=spara("f"+kA,()=>par("fo_"+ty,sp,A_));
  /* vantar utan fingrar: ylle över handflata och knogar, fingrarna bara */const vt=sp.vante&&hx3(sp.vante),va=g=>vt&&((P,C)=>{for(let i=0;i<P.length;i+=3){const x=P[i],y=P[i+1];if(y<=g||Math.abs(x)>3.75&&y<-4.4)continue;const r=.72+(Math.sin(x*4.2)*.5+.5)*.16+(y<g+.7?0:.14);for(let k=0;k<3;k++)C[i+k]=vt[k]*r}});
  for(const k of["ha","fi","pe","kn"])R[k]=spara(k+sp.skin+(sp.vante||""),()=>par(k,sp,{farg:va(k==="ha"?-7.2:-5.6)}));
  const lw=Math.min(1.2,w)+b*.03,bx=sp.kind==="suit"&&!sp.bx?"fin":("th_"+sp.bx)in L?sp.bx:"fin",kL=bx+lw+sp.leg,T_={toj:skala(lw/1.06)};R.th=spara("t"+kL,()=>geo("th_"+bx,sp,T_));R.sh=spara("s"+kL,()=>geo("sh_"+bx,sp,T_));
  const s=sko(sp);R.bo=spara("o"+s,()=>geo({gympa:"gympa",fin:"finsko",kanga:"kanga"}[s[0]],sp));
  if(sp.bl&&("hv_"+sp.bl)in L)R.head=geo("hv_"+sp.bl,sp);return R}})();
