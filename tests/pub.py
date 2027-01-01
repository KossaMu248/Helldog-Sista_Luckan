"""Sista Utvägen: går dit och tillbaka båda vägarna med styrspaken, provar dörrar, öppettider, gäster, sparning och att vagnen lever vidare."""
from common import *
T='''()=>{const fel=[],ut={},F=(s)=>{if(fel.length<25&&!fel.includes(s))fel.push(s)};S.pub.sedd=1;G.iz=1;G.tl=[];
 const EV_=["PUB_OPENED","PUB_LAST_CALL","PUB_CLOSING","PUB_CLOSED","NPC_ENTERED_PUB","NPC_EXITED_PUB","NPC_ENTERED_ALLEY","NPC_REACHED_CART","NPC_REACHED_TAXI_AREA","PLAYER_ENTERED_PUB","PLAYER_EXITED_PUB"],n={};for(const e of EV_)BUSS.on(e,()=>n[e]=(n[e]||0)+1);
 const pos=a=>({X:a.x-WX,Z:Z0(a.y)});
 /* gå till en punkt som en spelare: bara styrspaken */
 const ga=(X,Z,max=60)=>{let t=0;while(t<max){const p=pos(P);if(Math.hypot(X-p.X,Z-p.Z)<20)break;const w=NEM.hitta(p,{X,Z})[0]||{X,Z},dx=w.X-p.X,dz=w.Z-p.Z,l=Math.hypot(dx,dz)||1;K.ax=(dx*Math.cos(AZ)-dz*Math.sin(AZ))/l;K.ay=(dx*Math.sin(AZ)+dz*Math.cos(AZ))/l;K.shift=true;update(.04);t+=.04;if(G.ask&&G.ask.res===null)choose(0)}K.ax=K.ay=0;K.shift=false;const p=pos(P);if(Math.hypot(X-p.X,Z-p.Z)>=20)F("kom inte till "+[X,Z]+" utan "+[p.X|0,p.Z|0]);return +t.toFixed(1)};
 const E=(txt)=>{const q=near();if(!q||q.n!==txt){F("väntade ["+txt+"] fick ["+(q&&q.n)+"] vid "+[pos(P).X|0,pos(P).Z|0]);return}q.f()},vant=s=>{for(let i=0;i<s/.04;i++)update(.04)};
 /* 1. öppettider, även över midnatt */
 const L=(n,t)=>PUB.lageVid(n,t),kr=(a,b,s)=>{if(a!==b)F("öppettid "+s+": "+a)};kr(L(1,17*60),"CLOSED","fre 17");kr(L(1,17*60+50),"OPENING","fre 17.50");kr(L(1,21*60),"OPEN","fre 21");for(const n of[1,4]){kr(L(n,28*60+15),"OPEN","04.15");kr(L(n,29*60+29),"OPEN","05.29");kr(L(n,29*60+31),"LAST_CALL","05.31");kr(L(n,30*60+2),"CLOSING","06.02");kr(L(n,30*60+10),"CLEARING_OUT","06.10");kr(L(n,30*60+40),"CLOSED_FOR_NIGHT","06.40")}kr(L(2,6*60+10),"CLEARING_OUT","natten efter fredag 06.10");kr(L(2,7*60),"CLOSED","lör 07");
 /* 2. gå dit medan maten ligger på */
 if(!P.in){P.in=true;renderCook()}if(!G.open)hatch();lay("korv");const s0=G.slots.find(Boolean),a0=s0?s0.a:0,t0=G.time,v0=JSON.stringify(G.warm);leave();ut.dit=ga(700,-926,60);E("Gå in");vant(2.5);if(!PUB.inne(P))F("kom inte in");
 if(G.time<=t0)F("klockan stod still");if(s0&&!(s0.a>a0||s0.b>0))F("maten slutade grillas");if(S.dag.n!==S.night||mode!=="spel")F("arbetsdagen nollades");
 /* 3. gå runt inne, sitt, prata */
 ga(655,-1066);ga(745,-1180);const stol=PUB.PLATS.find(p=>p.sitt&&p.inne&&!p.av);if(stol){const q=stol.fr[stol.fr.length-1];P.x=WX+q[0];P.y=412+q[1]/KZ;const m=near();if(m&&m.n==="Sitt ner"){m.f();vant(1);if(!P.sitt)F("satt inte");/* man reser sig genom att gå */K.right=true;update(.04);update(.04);K.right=false;if(P.sitt||!NEM.fri(pos(P).X,pos(P).Z,8))F("fastnade i stolen")}else ut.stol=m&&m.n}
 ga(620,-1160);{const q=near();ut.bar=q&&q.n}
 /* toaletten: in, använd, ut */ga(640,-1075);ga(475,-1070);ga(468,-1165);ga(440,-1225);ga(420,-1240,12);/* dörren öppnas av att man går mot den, utan fråga */const mot=d=>{{const q=near();if(q&&/toaletten$|baren$/.test(q.n)&&!/Använd/.test(q.n))F("frågar vid dörren: "+q.n)}K.ax=d*Math.cos(AZ);K.ay=d*Math.sin(AZ);for(let i=0;i<90;i++){update(.04);if(!P.dorr&&iWc(pos(P).X,pos(P).Z)===d<0&&Math.abs(pos(P).X-370)>28)break}K.ax=K.ay=0;vant(.6)};mot(-1);if(!iWc(pos(P).X,pos(P).Z)||!PUB.inne(P))F("kom inte in på toaletten");{P.x=WX+282;P.y=412-1204/KZ};{const q=near();if(!q)F("inget att göra på toaletten");else q.f()}for(let i=0;i<600&&P.wc;i++)update(.04);if(P.wc)F("toaletten tar aldrig slut");/* halvan mot bakgatan hör till rummet: han går hela vägen ut till rännan, bänken och papperskorgen, men ingen går genom ytterväggen eller väggen mot uteserveringen */for(const[X,Z]of[[262,-1000],[270,-895],[300,-855],[325,-950]]){if(!NEM.fri(X,Z,14)||!iWc(X,Z))F("toaletten är inte fri vid "+[X,Z]);ga(X,Z,14);if(Math.hypot(pos(P).X-X,pos(P).Z-Z)>26)F("kommer inte fram till "+[X,Z]+" på toaletten")}for(const[X,Z]of[[285,-828],[368,-900],[201,-950]])if(NEM.fri(X,Z,8))F("väggen går att gå igenom vid "+[X,Z]);if(NEM.hitta({X:285,Z:-760},{X:285,Z:-880}).some(w=>w.Z>-850&&w.Z<-820&&w.X<366))F("vägen går genom ytterväggen");ga(318,-1240,12);mot(1);if(iWc(pos(P).X,pos(P).Z))F("inlåst på toaletten");
 /* 4. ut på bakgården, genom passagen, taxiplatsen, tredje gränden, vagnen */
 ga(440,-1225);ga(468,-1165);ga(475,-1070);ga(640,-1075);ga(740,-1180);ga(778,-1236);E("Gå ut på bakgården");vant(2.5);if(PUB.inne(P))F("bakdörren släppte inte ut");ut.runt=ga(1150,-1088)+ga(1322,-760)+ga(1200,-690)+ga(1200,-150)+ga(250,60);
 /* 5. in igen och ut genom framdörren, tillbaka genom gränden */
 ga(700,-926,60);E("Gå in");vant(2.5);ga(700,-1010);E("Gå ut");vant(2.5);if(PUB.inne(P))F("kom inte ut");ga(-420,-690);ga(-780,-400);ga(190,-640);ut.hem=ga(150,90);
 /* nischerna i gränden går att gå in i, väggarna bredvid inte */for(const[X,Z,j]of[[88,-364,1],[258,-478,1],[84,-300,0],[300,-400,0]])if(NEM.fri(X,Z)!==!!j)F("nisch fel vid "+[X,Z]);ga(100,-370);ga(190,-420);
 /* räckvidd: allt som går att använda ska kräva att man står intill, och gå att nå */{const max={};for(let X=-1720;X<3440;X+=11)for(let Z=X>1540?-368:-214;Z<400+KAJ;Z+=11){if(!NEM.fri(X,Z))continue;P.x=WX+X;P.y=412+Z/KZ;const q=near();if(q&&q.b){const d=avL(q.b,X,Z);max[q.n]=Math.max(max[q.n]||0,d)}}for(const p of PL.filter(p=>p.omr!=="skog"&&!p.dold))if(!(p.n in max))F("når inte: "+p.n);for(const k in max)if(max[k]>53)F("för långt bort: "+k+" "+max[k]);ut.rackvidd=Object.keys(max).length}
 /* 6. stängt: går inte in, men alltid ut */
 const n0=S.night,vt0=PUBT.vardag;PUBT.vardag=[18*60,28*60];/* stängt kan bara prövas med en tidigare stängning: annars är dagen slut */S.night=4;S.dag.n=4;P.x=WX+700;P.y=412-1010/KZ;G.time=28*60+15;vant(1);E("Gå ut");vant(3);if(PUB.inne(P))F("inlåst efter stängning");ga(700,-926,60);E("Stängt");vant(1);if(PUB.inne(P))F("kom in fast det var stängt");S.night=n0;S.dag.n=n0;PUBT.vardag=vt0;
 ut.handelser=n;return JSON.stringify({fel,ut})}'''

N='''(natt)=>{S=S0();S.night=natt;S.dag=nyDag();S.pub={sedd:1};start();G.iz=1;G.tl=[];const fel=[],F=s=>{if(fel.length<15&&!fel.includes(s))fel.push(s)},n={},hall=new Map(),ansikte={};for(const e of["NPC_ENTERED_PUB","NPC_EXITED_PUB","NPC_REACHED_CART","NPC_REACHED_TAXI_AREA","PUB_CLOSED","PUB_LAST_CALL"])BUSS.on(e,()=>n[e]=(n[e]||0)+1);
 P.in=true;renderCook();hatch();let mx=0,i=0,inn=0,vid=0,dubb=0;const forr=new Map();
 while(G.time<28.7*60&&mode==="spel"&&i<60000){update(.05);i++;G.pat=90;if(G.ask&&G.ask.res===null&&G.ask.t<G.ask.d-1)choose(0);if(G.order&&!G.order.done&&G.order.t<G.order.max-12){G.order.done="ok";const c=G.order.c;run(bye(c))}
  if(G.lag||G.strid){return JSON.stringify({fel,n,avbrott:G.lag||"strid"})}
  mx=Math.max(mx,G.actors.length);if(P.in&&i%4000===2000){P.in=false;P.x=WX+700;P.y=412-880/KZ}else if(!P.in&&i%4000===3000){P.in=true}
  const id={};for(const a of G.actors){if(!Number.isFinite(a.x+a.y))F("trasig plats "+a.id);if(a.pub){const X=a.x-WX,Z=Z0(a.y),f=forr.get(a);if(id[a.id])dubb++;id[a.id]=1;/* genom väggen? */if(f&&(f[1]>-965)!==(Z>-965)&&!(X>668&&X<732)&&!a.pos3)F(a.id+" genom fasaden vid X "+(X|0));forr.set(a,[X,Z]);
    const h=hall.get(a);if(a.mov&&f&&Math.hypot(X-f[0],Z-f[1])<.05){hall.set(a,(h||0)+.05);if(h>12)F(a.id+" fast vid "+[X|0,Z|0])}else hall.set(a,0)}}
  if(PUB.lage==="OPEN"){inn+=PUB.folk.filter(f=>f.a&&f.plats&&f.plats.inne).length;vid++}}
 const kvar=PUB.folk.filter(f=>f.a).length;return JSON.stringify({fel,n,lage:PUB.lage,kvar,medel:+(inn/vid).toFixed(1),max:mx,dubb,serv:S.dag.nojda,kund:S.dag.kunder,mode})}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.wait_for_function('window.ALLA');pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0");pg.evaluate("document.getElementById('nytt').click()");pg.evaluate("()=>{for(let i=0;i<60;i++)update(.05)}")
    print(pg.evaluate(T))
    for n in(1,4,5):print('natt',n,pg.evaluate(N,n))
    # äldre sparfil utan pub, och omladdning sent på kvällen
    print(pg.evaluate("()=>{const s=S0();s.night=4;s.dag=nyDag();s.dag.n=4;s.dag.tid=25*60+30;delete s.pub;localStorage.setItem('sistaluckan',JSON.stringify(s));S=load();start();for(let i=0;i<100;i++)update(.05);return JSON.stringify({gammal:PUB.lage,ute:PUB.folk.filter(f=>f.a).length,pub:!!S.pub})}"));b.close()
