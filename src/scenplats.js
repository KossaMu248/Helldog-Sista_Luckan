/* ===== SCENERNA HÄNDER DÄR ROFFE ÄR =====
   En filmscen som inte behöver en särskild plats skrivs runt en egen nolla, med kameran åt +z, och flyttas hit när den spelas.
   D.har i BIOS: {o:[x,z] punkten i manuset där Roffe står, s:[[x,z]…] ställen där det måste gå att stå}. HAR.plats(D.har) letar upp ett håll där både figurerna och kameran får plats, annars null: då väntar scenen.
   HAR.kam() ger bakgrunden till närbilder (KL i film.js): den riktiga miljön runt honom, inne på puben, i gränden eller på gården. Vid vagnen används de fasta kamerorna i KAM */
const HAR=(()=>{
 const X_=()=>P.x-WX,Z_=()=>Z0(P.y),vagn=()=>P.in||!iKB()&&Math.abs(X_())<300&&Z_()>-150&&Z_()<340;
 /* öppet för kameran: gångbar mark, eller vattnet utanför kajen och sluttningen ner mot sjön */const oppet=(X,Z)=>NEM.fri(X,Z,10)||!iKBx(X)&&(iSkog()?Z>SJO(X)+20:Z>352+KAJ);
 function plats(H){const X=X_(),Z=Z_(),[ox,oz]=H.o;let b=null,bp=1e9;for(const v of[0,.4,-.4,.8,-.8,1.2,-1.2,1.57,-1.57,2,-2,2.5,-2.5,3.14]){const c=Math.cos(v),s=Math.sin(v),W=(x,z)=>[X+(x-ox)*c+(z-oz)*s,Z-(x-ox)*s+(z-oz)*c];if(!H.s.every(([x,z])=>NEM.fri(...W(x,z),13)))continue;let p=Math.abs(v)*.5;/* det som står mitt framför kameran är värst. Tätt mellan proven, annars missas en smal trädstam */for(const k of[-1,-.5,0,.5,1])for(let d=40;d<=(H.d||320);d+=18)if(!oppet(...W(ox+(H.m||0)+k*Math.min(80,d*.3),oz+d)))p+=k===0?1.6:Math.abs(k)<1?1.2:.6;/* på en slänt får kameran inte hamna i backen */const Hc=markH(...W(ox,oz+(H.d||320)*.9));if(Hc-markH(X,Z)>30)p+=9;if(p<bp){bp=p;b={X,Z,ox,oz,v}}}return bp<=(H.tak||6)?b:null}
 /* en färdig bild flyttas och vrids. Rörelserna i manuset är funktioner av tiden: de räknas om när de läses */
 function flytta(o,q){const c=Math.cos(q.v),s=Math.sin(q.v),W=(x,z)=>[q.X+(x-q.ox)*c+(z-q.oz)*s,q.Z-(x-q.ox)*s+(z-q.oz)*c],V=(f,t)=>typeof f==="function"?f(t):f||0,b0=(X,Z)=>markH(X,Z),y0=b0(q.X,q.Z);
  if(o.kam)o.kam=o.kam.map(k=>{const a=W(k[0],k[2]),b=W(k[3],k[5]);return[a[0],k[1]+y0,a[1],b[0],k[4]+y0,b[1]]});
  if(o.fig)o.fig=o.fig.map(f=>{const r=f.ry,y=f.y,g={...f,x:t=>W(V(f.x,t),V(f.z,t))[0],z:t=>W(V(f.x,t),V(f.z,t))[1],ry:typeof r==="function"?t=>r(t)+q.v:(r||0)+q.v};if(y!=null)g.y=t=>V(y,t)+b0(...W(V(f.x,t),V(f.z,t)));return g});
  if(o.foll){const a=W(o.foll[0],o.foll[2]);o.foll=[a[0],o.foll[1]+y0,a[1],o.foll[3]]}if(o.blom)o.blom=o.blom.map(b=>[...W(b[0],b[1]),...b.slice(2)]);if(q.Z<-236&&!iSkog())o.bak=1;return o}
 /* var i världen en punkt i manuset hamnar */const punkt=(q,x,z)=>{const c=Math.cos(q.v),s=Math.sin(q.v);return[q.X+(x-q.ox)*c+(z-q.oz)*s,q.Z-(x-q.ox)*s+(z-q.oz)*c]};
 /* de två håll där man ser längst. nr 0 och 1 är åt olika håll, så att klippen mellan två personer inte får samma bakgrund */
 function hall(){const X=X_(),Z=Z_(),L=[];for(let i=0;i<16;i++){const v=i*Math.PI/8;let d=0;while(d<560&&NEM.fri(X+Math.sin(v)*(d+30),Z+Math.cos(v)*(d+30),8))d+=30;L.push([d+(Math.cos(v)<-.3?70:0),v,d])}L.sort((a,b)=>b[0]-a[0]);const a=L[0],b=L.find(e=>Math.cos(e[1]-a[1])<.3)||L[1];return[a,b]}
 function kam(nr=0){const[,v,d]=hall()[nr?1:0],X=X_(),Z=Z_(),s=Math.sin(v),c=Math.cos(v),y=markH(X,Z),bak=NEM.fri(X-s*50,Z-c*50,8)?-50:0,fr=Math.max(0,Math.min(60,d-90));return[[X+s*bak,y+96,Z+c*bak,X+s*400,y+78,Z+c*400],[X+s*(bak+fr),y+92,Z+c*(bak+fr),X+s*420,y+78,Z+c*420]]}
 /* byter bakgrunderna i en film med närbilder, om han inte står vid vagnen */
 function narbilder(L){if(vagn())return L;const all=new Set(["gata","vagn","lucka","bort","kaj","tak","torg"].map(k=>KAM[k]));return L.map(s=>{if(!s.w||s.sc||s.kup||s.gata||s.rum||s.bio||s.bg==="gryning")return s;if(s.kl&&(!s.kam||all.has(s.kam)))return{...s,kam:kam(s.kl<0?1:0)};if(!s.kl&&!s.kam&&!s.torr)return{...s,bgk:kam(s.w==="roffe"?1:0)[0]};return s})}
 return{vagn,plats,flytta,punkt,hall,kam,narbilder}})();
