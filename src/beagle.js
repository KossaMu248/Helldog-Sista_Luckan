/* ===== BEAGLARNA: ägarens tre hundar, efter ägarens bilder ===== */
/* Formen och pälsens färger. Körs i byggtrådarna, så filen får inte röra sidan. Beteende och utseende i spelet ligger i hundar.js.
   Mått: z framåt, y upp, marken är y 0. b kroppens bredd, el/eb örats längd och bredd, sv svansen, hu huvudets storlek */
const BGL=[
 /* 1: kraftig, sadeln tonar ut i brunt bakåt, tjock svans som är vit till hälften */{bgl:1,i:0,n:"Beaglen",tan:"#b5784a",ora:"#a26a45",vit:"#ece5da",sva:"#28211f",sil:"#7a5033",sk:1.15,ls:1,lb:1.16,b:1.12,el:.98,eb:.93,hu:1,hb:1.02,nl:-.4,nb:1.08,sv:{l:14.5,up:-.12,vit:.48,r:1.22}},
 /* 2: svart från nacken till höften med grå strån, tunn bläs ända upp, breda öron, kort svans */{bgl:1,i:1,n:"Beaglen",tan:"#bb8759",ora:"#9b6d51",vit:"#efede8",sva:"#1e1d1f",sil:"#77695d",sk:1.12,ls:.98,lb:1.1,b:1.08,el:1.06,eb:1.07,hu:1,hb:.99,nl:.5,nb:.98,sv:{l:7.6,up:.8,vit:.62,r:.85}},
 /* 3: högst, rynkad panna, bläsen slutar mellan ögonen, ren svart sadel, hög mörk svans */{bgl:1,i:2,n:"Beaglen",tan:"#b98350",ora:"#94684c",vit:"#eeebe5",sva:"#18181a",sil:"#6b5540",sk:1.16,ls:1.1,lb:1.12,b:1.02,el:1.12,eb:1,hu:1.02,hb:1.03,nl:0,nb:1.08,sv:{l:15.5,up:1,vit:.3,r:1.08}}];
/* blåsens halva bredd i pannan på höjden y (huvudets mått) */
const blas=(i,y)=>{const L=(a,b,p,q)=>p+(q-p)*(y-a)/(b-a);return y<.5?9:i===0?(y>7.5?0:y<2.6?L(.5,2.6,2.9,1.45):y<4?L(2.6,4,1.45,.72):L(4,7.5,.72,.3)):i===1?(y>7.6?0:y<2.6?L(.5,2.6,2.8,1.05):y<4?L(2.6,4,1.05,.48):L(4,7.6,.48,.34)):y>5?0:y<2.5?L(.5,2.5,2.7,.4):L(2.5,5,.3,.1)};
function beagleParts(sp){const i=sp.i,B=sp.b,T_=hx3(sp.tan),O_=hx3(sp.ora),V_=hx3(sp.vit),S_=hx3(sp.sva),G_=hx3(sp.sil),R={};
 const kant=(x,y,z,s=1)=>((n3(x*.42+i*9,y*.42,z*.42)-.5)*3.2+(n3(x*1.5,y*.7,z*1.5+i*5)-.5)*1.5)*s,/* hårstrån i kanten mellan två färger */stra=(x,y,z)=>n3(x*2.1+3,y*1.1,z*.75+i*7);
 /* kroppens färg på stående hund. Mörkt och brunt tonas i varandra, vitt har en luddig men tydlig kant. Hårstråna ritas i shadern */
 const kropp=(x,y,z,nx,ny,nz)=>{const k=Math.abs(x),e=kant(x,y,z),mj=(d,w=1.1)=>sm(-w,w,d),g=n3(x*.6+i*5,y*.55,z*.3);
  if(z>8&&nz>(i===1?.1:.3)+e*.05&&k<(i===1?5.4:4.8)+e*.25&&y<34&&!(i===1&&y>24&&k>3.7+e*.2))return V_;
  if(i===0){const mk_=Math.min(mj(y-17.6-e*.5-Math.max(0,-4-z)*.95,1.3),mj(4.1+e*.5-z,.9)),bak=sm(-2.5,-10.5,z);
   if(y<17+e*.45-(z>4?1.5:0)&&z<8)return y<16&&z<-3&&z>-10&&n3(x*.55,y*.4,z*.55)>.63?mulc(S_,1.8):V_;
   /* ryggen: svart fram, brunmelerad mot svansen */const ry=mj(y-25.2-e*.4,1.6)*sm(-17,-13,z)*sm(10.5,6,z),d=Math.max(mk_*(1-bak*.75),ry*(z>4?.55:.72-bak*.12+g*.2));return mixc(T_,S_,cl(d,0,1))}
  if(i===1){if(y<15.8+e*.4&&z<6)return V_;
   const hals=mj(z-8.4-e*.4)*mj(y-22.4-e*.4),man=mj(y-26-e*.4)*sm(-16,-12.5,z),kro=mj(2.4+e*.5-z)*mj(z+11.4-(y<20?3:0)-e*.6),d=Math.max(hals,man,kro),gr=sm(1,-6,z)*sm(17,24,y)*(.28+g*.5)+hals*.18;
   return mixc(T_,mixc(S_,G_,cl(gr*.75,0,.45)),d)}
  if(y<15.9+e*.3&&z<5)return V_;
  const sa=mj(y-17.2-e*.3-(z<-3?(-3-z)*.95:0),.8)*mj(4.4+e*.3-(y<22?(22-y)*.3:0)-z,.7)*mj(z+11.2-e*.3,1.2),na=mj(y-26.6)*sm(3,5,z)*(z<12?.75:.6),bo=.5*mj(2.3+e*.4-hyp(z-7.6,y-23.2),.9),hk=k>2.6?.6*mj(z-9)*mj(y-24.5):0;return mixc(T_,S_,Math.max(sa,na,bo,hk))};
 const P_=(dx,dy,dz)=>(x,y,z,c,nx,ny,nz)=>kropp(x+dx,y+dy,z+dz,nx,ny,nz);
 /* bål och hals */
 {const t=[];t.push([EL_(0,21.6,4.6,5.7*B,7.1,8.6),.01,T_],[CP(0,22,0,0,22.9,-9.5,5.5*B,5.1*B),3,T_],[EL_(0,22.6,-11.4,5.3*B,5.7,5.6),3,T_],[CP(0,24.4,8.2,0,33.4,12.6,5.5,4.7),3.4,T_],[EL_(0,19.4,10.6,3.9*B,5.1,3.9),2.6,V_]);
  for(const k of[-1,1])t.push([EL_(k*3.9*B,20.6,7.8,2.5,6,4.4),2.2,T_],[EL_(k*3.5*B,20.4,-11.3,2.8,5.4,5),2.2,T_]);
  R.torso=sculpt(t,{cell:.5,paint:P_(0,0,0)})}
 /* huvudet: skalle, panna, nos och läppar. Origo är där nacken fäster */
 {const h=[],hj=(x,y,z,c,nx,ny,nz)=>{const k=Math.abs(x),e=kant(x*1.3,y*1.3,z*1.3,.3);if(c===NOS)return c;
   if(z<-1.2+e*.4&&y<(i===1?.6:-1.2)+e)return i===1?S_:T_;/* nacken */
   if(z>5.6&&z<10.6&&Math.abs(y+3.3-(z-9)*.08)<.24&&k>1.6)return LAP;if(y<-3+e&&z<7.5)return i===2&&k>2.6+e||z<.6+e?T_:V_;/* haka och strupe */
   if(z>(i===2?7.6:7.1)+e+k*.1)return V_;
   const b=blas(i,y);if(z>0&&b<8&&b>0&&k<b+e*.35)return V_;if(i<2&&y>6.4&&k<.42+e*.2&&z>-1.5)return V_;if(y<.6&&z>5.7&&k<3+e)return V_;
   return n3(x*1.2,y*.5,z*1.2)>.7?mulc(T_,.88):T_},NOS=hx3("#17130f"),LAP=hx3("#2a1d19");
  /* ögonen sitter en tredjedel ner, nosen hänger tydligt lägre, som på bilderna */
  h.push([EL_(0,2.7,.5,5.5,5,5.8),.01,T_],[EL_(0,-.4,2,4.7,4.4,5),2.4,T_],[EL_(0,-1.2,-1.5,4.3,4.4,3.8),2.4,T_],[BX(0,-1.6,8.4,2.85,2.55,4,2),1.6,V_],[CP(0,1.5,5.6,0,.1,10.6,1.9,1.75),1.1,T_],[EL_(0,-3.7,8.5,2.1,1.3,3.1),.7,V_]);
  for(const k of[-1,1])h.push([EL_(k*3.4,-.7,4.2,2.2,3,3),1.6,T_],[EL_(k*1.6,-2.4,9.8,1.75,2.05,2.6),.8,V_],[EL_(k*3,4.35,4.9,2,1.2,1.75),.9,T_],[EL_(k*3,2.5,6.3,1.3,1,1.25),.35,T_,"sub"]);
  h.push([EL_(0,.35,12.1,1.75,1.1,1.15),.2,NOS],[EL_(0,-.75,12.3,.75,.7,.7),.35,NOS]);for(const k of[-1,1])h.push([EL_(k*.95,.2,13.1,.42,.32,.5),.15,NOS,"sub"]);
  R.head=sculpt(h,{cell:.36,paint:hj});/* nosens längd och bredd */const q=R.head.attributes?R.head.attributes.position:R.head.a.position,A=q.array||q.v;for(let n=0;n<A.length;n+=3){const t=sm(6,10.5,A[n+2]);A[n]*=1+(sp.nb-1)*t;A[n+2]+=sp.nl*t}}
 /* öronen: långa, breda och tunna. Origo i fästet */
 {const l=sp.el,b=sp.eb,o=[[CP(-.5,.1,0,1,-2.6*l,.2,1.15,1.05),.01,O_],[EL_(1.25,-4.7*l,.3,.95,5.1*l,3.6*b),1.4,O_],[EL_(1.3,-7.3*l,.7,.85,3.1*l,3.3*b),1.2,O_],[EL_(1.2,-3.4*l,2.3*b,.8,3.4*l,1.2),.8,O_]];
  R.ora=sculpt(o,{cell:.42,par:1,paint:(x,y,z)=>mixc(mulc(O_,.92+n3(x*.8,y*.3,z*.8)*.16),T_,sm(1.4*b,3*b,z)*.7+sm(-3,0,y)*.4)});R.ora.reverse()}
 /* benen. Sidorna är inte lika på alla hundar, så de byggs var för sig */
 const ben=(k,fram)=>{const X=k*(fram?4*B:4.1*B),Y=fram?17:18,Z=fram?8:-11.3,ox=fram?0:0;
  const f=(dy,dz)=>(x,y,z,c,nx,ny,nz)=>{const w=y+dy,e=kant(x+X,w,z+dz+Z),ut=(x*k+ox);
   if(fram){const g=i===0?14.2+e*.5:i===1?13.4+e*.5:(k>0?12.2:9.6)+e*.4;if(w>g&&(i!==1||ut>-1.4+e*.3)&&!(i===2&&ut<-1.6&&w<13))return T_;if(i===1&&k<0&&w<2.4&&n3(x*1.7,w*1.5,z*1.7)>.66)return mulc(S_,2.6);return V_}
   if(i===0)return w>14.8+e*.5?T_:V_;if(i===1)return w>13.4+e*.5&&!(z+dz>.6+e*.4&&w<20&&z+dz<3.4)?T_:V_;return w>7+e*.4&&(z+dz<1.3+e*.4||w>15.5+e*.3&&ut>0)&&ut>-1.2?T_:V_};
  if(fram)return[sculpt([[CP(0,1.5,0,0,-6.4,-.4,3.1,2.25),.01,T_]],{cell:.5,paint:f(Y,0)}),sculpt([[CP(0,.3,0,0,-8.2,.1,2.15,1.75),.01,V_],[EL_(0,-9.7,1.1,2.4,1.4,3),1.1,V_],...[-1.25,-.4,.45,1.25].map(q=>[EL_(q,-9.95,3.2-Math.abs(q)*.35,.62,1,1.05),.28,V_])],{cell:.42,paint:f(Y-6.2,-.4)})];
  return[sculpt([[CP(0,1,0,k*.2,-6.2,2.3,4,2.5),.01,T_]],{cell:.5,paint:f(Y,0)}),sculpt([[CP(0,.2,0,0,-4.4,-3.9,2.3,1.6),.01,V_],[CP(0,-4.4,-3.9,0,-10,-2.9,1.6,1.5),.8,V_],[EL_(0,-11,-1.7,2.1,1.2,2.8),1,V_],...[-1.2,-.4,.4,1.2].map(q=>[EL_(q,-11.2,.35-Math.abs(q)*.35,.6,.95,1),.28,V_])],{cell:.42,paint:f(Y-6.2,2.3)})]};
 R.fram=[];R.bak=[];for(const k of[-1,1]){R.fram.push(...ben(k,1));R.bak.push(...ben(k,0))}
 /* svansen, längs z bakåt från fästet, böjd uppåt */
 {const L=sp.sv.l,q=sp.sv,N=6,p=[];for(let j=0;j<N;j++){const a=j/N,b=(j+1)/N,r=t=>(1.75-.35*t+.5*Math.sin(t*3.1))*q.r,h=t=>L*.16*t*t;p.push([CP(0,h(a),-a*L,0,h(b),-b*L,r(a)*(j?1:.95),b===1?.75:r(b)),.5,T_])}
  R.svans=sculpt(p,{cell:.42,paint(x,y,z){const t=-z/L,e=kant(x,y,z,.05);if(t>1-q.vit+e)return V_;const o=sm(-1.4,1.2,y-L*.16*t*t);return mixc(T_,S_,i===0?.25+o*.4:i===1?.8:.45+o*.45)}})}
 return R}
