/* ===== BÄNKARNA PÅ KYRKBACKEN =====
   Man kan sitta på varje ledig plats: i kyrkan, vid långborden i soppköket, i väntrummet, på kyrkogården och vid hållplatsen. BNK.L är bänkarna, i rummets egna mått:
   k rummet, x0/x1 längden, z mitten av sitsen, ry åt vilket håll man sitter, y sitsens ovansida, b hur långt bakom mitten ryggstödet börjar (null: inget ryggstöd).
   Går bänken åt andra hållet (längs väggen i väster) är det x som är mitten och z0/z1 längden: då är lg satt.
   Ingen hamnar i luften eller genom ryggen: figuren mäts (sittM i gfx.js) och ställs så att baken är på sitsen och ryggen mot ryggstödet. En som sitter har a.bank, Roffe P.sitt.p.bank.
   Inställningar i BNKK. Prövas av tests/banksits.py */
const BNKK={glest:48/* minsta avstånd mellan två som sitter */,kant:25,r:36,tid:.5,ro:[2.4,14]/* tålamod per sekund, i så många sekunder per kväll */};
const BNKR={kyrka:["Tyst. Kallt. Ingen kö. De borde ta entré.","Alla sitter åt samma håll och ingen beställer.","Hårda bänkar. Man ska inte trivas. Bra affärsidé.","Träet minns min rygg. Den vill inte prata om det."],hem:["Man får en plats här utan att köpa något. Märkligt system.","Bordet vickar. Det gör jag också.","Ingen frågar vad jag vill ha. Det är riktigt skönt."],
 sjuk:["Nummer fjorton. Jag har ett tusen nio hundra sex.","Stolen är fastskruvad. Det är jag också, känns det som.","Alla här har ont någonstans. Ingen säger var.","Tidningen är från nittonhundranittiosju. Horoskopet stämmer."],ute:["En bänk. Utan disk framför. Man vet inte var man ska ha händerna.","Härifrån ser man allt som inte händer.","Kallt under. Varmt ingenstans."]};
const BNK=(()=>{const L=[],PI=Math.PI,ny=(k,x0,x1,z,ry,o={})=>{const b=Object.assign({k,x0,x1,z,ry,y:27,b:9,n:"Sätt dig"},o);L.push(b);return b},ligg=(k,x,z0,z1,ry,o={})=>ny(k,x-14,x+14,(z0+z1)/2,ry,Object.assign({lg:1,z0,z1,x},o));
 for(const z of KYB.bank)for(const s of[-1,1])ny("kyrka",s*130-93,s*130+93,z,PI,{n:"Sätt dig i bänken"});
 for(const s of[-1,1]){ny("hem",s*180-105,s*180+105,-224,0,{b:null,n:"Sätt dig vid bordet"});ny("hem",s*180-105,s*180+105,-156,PI,{b:null,n:"Sätt dig vid bordet"})}
 ny("ute",KYB.bankG[0]-32,KYB.bankG[0]+32,KYB.bankG[1],0,{y:22,b:7.5,n:"Sätt dig på bänken"});ny("ute",110,230,234,PI,{y:22,b:null,n:"Sätt dig och vänta",buss:1});
 const X_=b=>KYBL.ax(b.k,0),folk=b=>Object.values(KYBL.F).filter(a=>a&&!a.gone&&a.bank===b).map(a=>b.lg?Z0(a.y):a.x-WX-X_(b));
 /* närmaste lediga plats längs bänken, från v (x, eller z på en bänk som går åt andra hållet). null: fullt */
 function plats(b,v,extra=[]){const a0=(b.lg?b.z0:b.x0)+BNKK.kant,a1=(b.lg?b.z1:b.x1)-BNKK.kant,f=folk(b).concat(extra);if(b.platser){const q=b.platser.filter(p=>!f.some(o=>Math.abs(o-p)<12)).sort((p,q)=>Math.abs(p-v)-Math.abs(q-v));return q.length?q[0]:null}
  v=cl(v,a0,a1);for(let d=0;d<=a1-a0+1;d+=3)for(const s of[1,-1]){const x=v+d*s;if(x<a0-.01||x>a1+.01)continue;if(!f.some(o=>Math.abs(o-x)<BNKK.glest))return x}return null}
 const var_=(b,v)=>b.lg?[b.x,v]:[v,b.z];
 /* var han ställer sig när han reser sig: framför, annars bakom eller vid änden */
 function ut(b,v){const[x,z]=var_(b,v),s=Math.sin(b.ry),c=Math.cos(b.ry),X=X_(b);for(const d of[34,40,48,-34,-42,-50])if(friKB(X+x+s*d,z+c*d))return[X+x+s*d,z+c*d];for(let r=30;r<160;r+=10)for(let i=0;i<12;i++){const w=i*PI/6;if(friKB(X+x+Math.cos(w)*r,z+Math.sin(w)*r))return[X+x+Math.cos(w)*r,z+Math.sin(w)*r]}return[X+x,z]}
 let t=0,sagt=0;
 const p_=(b,v)=>{const[x,z]=var_(b,v);return{X:X_(b)+x,Z:z,ry:b.ry,bank:b,v,fr:[ut(b,v)],kb:1,bnk:1}};
 function sitt(b,direkt){const X=P.x-WX,Z=Z0(P.y),v=plats(b,b.lg?Z:X-X_(b));if(v==null){toast(pick(["Det är fullt här.","Ingen flyttar på sig."]));return null}P.sitt={p:p_(b,v),u:direkt?1:0,fr:[X,Z]};P.mov=false;P.goal=null;for(const q in K)K[q]=q==="ax"||q==="ay"?0:false;t=sagt=0;noise(.08,300,.06);if(direkt){P.x=WX+P.sitt.p.X;P.y=412+P.sitt.p.Z/KZ}return P.sitt}
 const sitter=()=>!!(P.sitt&&P.sitt.p.bnk);
 function res(){if(!sitter())return;const p=P.sitt.p,q=ut(p.bank,p.v);P.sitt=null;P.x=WX+q[0];P.y=412+q[1]/KZ;P.kb_=p.ry;P.ry=p.ry}
 /* en av de andra sätter sig: samma plats och samma mått */
 const ned=(id,b,v,sp,o={})=>{const[x,z]=var_(b,v);return KYBL.ny(id,b.k,x,z,sp,Object.assign({sitt:1,ry3:b.ry,bank:b,arm:"belly",arm2:"belly"},o))};
 function nara(v,X,Z){let B=null,bd=9;for(const b of L){if(b.k!==v||b.kan&&!b.kan())continue;const d=avL(b.lg?[b.x-13,b.x+13,b.z0,b.z1]:[b.x0,b.x1,b.z-13,b.z+13],X,Z);if(d<BNKK.r&&d/BNKK.r<bd){bd=d/BNKK.r;B=b}}return B?{b:B,d:bd}:null}
 function tick(dt){if(!sitter())return;const q=P.sitt;if(KYBL.M&&!q.mjuk)q.u=1;else q.u=Math.min(1,q.u+dt/BNKK.tid);const e=q.u*q.u*(3-2*q.u);P.mov=false;P.x=WX+q.fr[0]+(q.p.X-q.fr[0])*e;P.y=412+(q.fr[1]+(q.p.Z-q.fr[1])*e)/KZ;if(KYBL.M)return;
  if(q.u<1)return;t+=dt;/* en riktning räcker för att resa sig */if(t>.35&&(K.left||K.right||K.up||K.down||K.ax||K.ay))return res();
  const w=G.vila;if((w.bnk||0)<BNKK.ro[1]){w.bnk=(w.bnk||0)+dt;pat(dt*BNKK.ro[0])}if(!sagt&&t>2.6&&!(P.sayT>0)&&!G.ask){sagt=1;const r=NYRAD("bank_"+q.p.bank.k,BNKR[q.p.bank.k]||BNKR.ute);if(r)roffe(r)}}
 /* platserna i scenerna på taket (taket.js): inte i listan, för de har egna knappar. Lådan vid frukostbordet och stolen vid elden */const STOLAR={frukost:{platser:[TAKM.sits[0]],k:"tak",x0:TAKM.sits[0],x1:TAKM.sits[0],z:TAKM.sits[1],ry:PI/2,y:26,b:null},eld:{platser:[TAKM.stol[0]],k:"loft",x0:TAKM.stol[0],x1:TAKM.stol[0],z:TAKM.stol[1],ry:TAKM.stolR,y:30.5,b:16}};
 /* sätter sig i en scen: går ner från där han står, i stället för att bli sittande i luften */function scen(b){const s=sitt(b);if(s)s.mjuk=1;return s}
 return{STOLAR,scen,L,ny,ligg,plats,ut,var_,sitt,sitter,res,ned,nara,tick,folk}})();
