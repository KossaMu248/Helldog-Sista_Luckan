/* ===== HELLDOG TAR EN KUND ===== */
/* slakt(c): eld, grepp, in över disken, huvudet av, resten blir korv och hamburgare i lagret. slakt(c,1): bara elden, kunden överlever sotig.
   Hunden stannar i vagnen hela tiden. G.slakt är läget medan det pågår, slaktTick() flyttar hund och kund, R3 ritar eld och blod (slaktRita) och
   När och hur ofta avgörs av tarKund(). Köttet räknas i S.mk (lagret) och hk på varje bit */
const SVEDD=["Jag bad om lagom grillad.","Var det där den starka såsen?","Får jag rabatt nu?","Jag tar den utan lök.","Det där stod inte på menyn."],NASTA=["Är det min tur nu?","Den före mig fick visst gå in.","Jag tar en korv. Vad är det i dem?","Har ni kortbetalning?"],MATT=["Närproducerat.","Hundra procent kött. Äntligen.","Lagret är påfyllt.","Nästa."];
const SLUMP=.18;/* hur ofta ett fullträffat utbrott, eller tålamod noll, slutar med att kunden äts. Aldrig två kvällar i rad */
function blod(n,x,y,z,v,upp){const s=G.blod;for(let i=0;i<n;i++){if(s.length>=150)s.shift();const a=Math.random()*6.28,r=Math.random()*v;s.push({x,y,z,vx:Math.cos(a)*r,vy:upp*(.55+Math.random()*.6),vz:Math.sin(a)*r,r:.7+Math.random()*1.7,t:0})}}
function slutSlakt(){const s=G.slakt;if(!s)return;G.slakt=null;P.lock=false;P.in=true;CK[0]=cl(s.x,-98,78);P.goal=null;P.beast=Math.min(P.beast,.4);const c=s.c;c.ry3=c.pos3=null;c.lut=c.shake=c.hop=c.brand=0;if(!s.bara){const i=G.queue.indexOf(c);if(i>=0)G.queue.splice(i,1);kill(c)}else{c.arm=s.arm;c.arm2=s.arm2}for(const a of G.queue)a.sd=82;renderCook()}
/* en bit nytt kött: till varmhållaren om det finns plats, annars till lagret */
function nyttKott(k){if(G.warm.length<WMAX)G.warm.push({k,a:1,b:1,f:true,hk:1});else{S.stock[k]++;S.mk=(S.mk||0)+1}tone(k==="korv"?420:330,.09,"triangle",.1,k==="korv"?620:480);renderCook()}
function*slakt(c,bara){if(G.slakt||c.gone||!P.in)return;bara=bara||!TY[c.id];const s=G.slakt={c,bara,f:"ladd",t:0,x:CK[0],y:CK[1],z:CK[2],ry:.2,kaft:0,arm:c.arm,arm2:c.arm2,ut:[]};P.lock=true;P.goal=null;P.fuck=0;P.sayT=0;for(const k in K)K[k]=false;P.beast=Math.max(P.beast,3);
 if(!bara){G.sedd.slakt=1;c.gone=true;if(G.order?.c===c)G.order.done="ut"}renderCook();const steg=function*(f,d){s.f=f;s.t=0;s.d=d;yield d;return G.slakt!==s};
 yield()=>P.sp.dog;tone(70,.9,"sawtooth",.13,190);noise(.8,240,.3);if(yield*steg("ladd",.7))return;
 G.shake=8;tone(48,1.6,"sawtooth",.2,38);say(c,"AAAAAAAAH!",{lv:5,d:1.4});for(let i=0;i<7;i++)tone(620-i*25,.17,"sawtooth",.05,430,.1+i*.19);chat("slakt",2);vittnen(!bara);if(yield*steg("eld",1.5))return;
 noise(.5,3500,.08);if(yield*steg("paus",.3))return;say(c,pick(SVEDD),{d:1.5});if(yield*steg("paus",1.4))return;
 if(bara){slutSlakt();return}
 c.sayT=0;tone(80,.5,"sawtooth",.18,150);noise(.3,300,.3);if(yield*steg("grepp",.5))return;
 say(c,"Det här är inte självservering!",{lv:4,d:.9});noise(.5,420,.4);tone(140,.5,"sawtooth",.12,240);if(yield*steg("drag",.65))return;G.shake=9;noise(.2,140,.6);
 tone(60,.4,"sawtooth",.2,120);if(yield*steg("bett",.32))return;
 c.hl=1;c.sayT=0;G.shake=14;for(let i=0;i<4;i++)noise(.09,1100-i*180,.5,i*.045);tone(95,.25,"square",.2,35);blod(40,c.x-WX,122,-40,46,70);G.pol={x:c.x-WX,z:36,r:3,m:24,t:20};chat("slakt",4);for(const a of G.queue)if(a!==c)a.jump=1.2;
 for(let i=0;i<3;i++)noise(.13,700,.22,.25+i*.3);if(yield*steg("tugga",1.05))return;
 noise(.4,260,.4);if(yield*steg("ner",.7))return;
 /* köttkvarnen */
 s.f="mal";s.t=0;s.d=1.9;for(let i=0;i<9;i++){noise(.18,260+i%3*120,.34,i*.2);tone(58+i%2*9,.2,"sawtooth",.1,50,i*.2)}
 yield .35;for(const k of["korv","korv","burgare","korv","korv","burgare"]){if(G.slakt!==s)return;s.ut.push({k,t:0});yield .24}yield()=>G.slakt!==s||!s.ut.length;if(G.slakt!==s)return;
 S.huv=(S.huv||0)+1;toast("Lagret fylldes på: 4 korvar, 2 burgare");if(yield*steg("klart",.5))return;slutSlakt();roffe(pick(MATT));
 run((function*(){yield 2.5;yield()=>G.queue[0]&&at(G.queue[0])&&!G.ask;if(!(G.queue[0].sayT>0))say(G.queue[0],pick(NASTA))})())}
/* ett utbrott med tre träffar (kombo=1) eller tålamod noll */
function*tarKund(c,kombo){if(c.gone)return;const kund=TY[c.id];if(kund&&!G.sedd.slakt&&S.night-(S.slN||-9)>1&&Math.random()<SLUMP){S.slN=S.night;head(pick(["Kund försvann in genom luckan. Kom ut som dagens rätt.","Korvgubbe: jag vet inte vad ni pratar om.","Polisen söker person. Sågs senast hungrig."]));rev(1,"De drog in mannen framför mig över disken. Kön gick fortare. Korven var varm.");S.rep-=8;komm(1.2);viral(20);yield*slakt(c);return}
 if(kombo){yield*slakt(c,1);if(!kund){yield .6;return}yield*brannKund(c);return}
 if(kund){roffe("Nästa. Nej, inte du. Nästa.");if(G.order?.c===c)G.order.done="ut";gone(c,"neka");S.rep-=3;komm(.5);viral(6);head("Korvgubbe hoppade över kund av princip")}}
function beslag(){let n=S.mk||0;S.mk=0;for(let i=0;i<n;i++){const k=i%3===2?"burgare":"korv";if(S.stock[k]>0)S.stock[k]--}const w=G.warm.length;G.warm=G.warm.filter(b=>!b.hk);n+=w-G.warm.length;G.slots=G.slots.map(b=>b&&b.hk?(n++,null):b);renderCook();return n}
function slaktTick(dt){for(const b of G.blod){if(!b.l){b.vy-=260*dt;b.x+=b.vx*dt;const y0=b.y;b.y+=b.vy*dt;b.z+=b.vz*dt;const golv=Math.abs(b.x)<138&&b.z>-60&&b.z<8&&y0>=101?101:.5;if(b.y<=golv&&b.vy<0){b.y=golv;b.l=1}}else b.t+=dt}G.blod=G.blod.filter(b=>b.t<7);
 if(G.pol){const p=G.pol;p.t-=dt;p.r+=(p.m-p.r)*Math.min(1,dt*.7);if(p.t<0)G.pol=null}
 const s=G.slakt;if(!s)return;const c=s.c,cX=c.x-WX,cZ=Z0(c.y),u=cl((s.t+=dt)/(s.d||1),0,1),e=u*u*(3-2*u),q=Math.min(1,dt*7),mot=()=>{s.ry=Math.atan2(cX-s.x,cZ-s.z)},till=x=>{s.x+=(x-s.x)*q;CK[0]=s.x};P.beast=Math.max(P.beast,2);P.mov=false;c.jump=0;P.x=WX+18;
 s.lean=0;s.hdx=0;s.a1=s.a2="down";s.eld=0;s.stomp=0;let kf=0;
 if(s.f==="ladd"){till(cl(cX+38,-98,78));mot();s.lean=-.16*e;s.hdx=-.3*e;kf=.12;s.glod=e;c.arm=c.arm2="up"}
 else if(s.f==="eld"){mot();s.lean=.22;s.hdx=.16;kf=.62;s.eld=1;s.a1=s.a2="fists";c.sot=Math.min(1,(c.sot||0)+dt/1.35);c.glod=1;c.brand=1;c.arm=c.arm2="up";c.shake=Math.sin(T*38)*.3;c.hop=5;G.shake=Math.max(G.shake,2);if((T*12|0)!==s.n){s.n=T*12|0;noise(.16,420+Math.random()*500,.28)}}
 else if(s.f==="paus"){if(!s.bara)till(cl(cX+8,-98,78));mot();c.arm=c.arm2="limp";c.shake=0;c.hop=0;c.brand=Math.max(.35,c.brand-dt*1.2);c.glod=Math.max(.35,c.glod-dt*.4);kf=.06}
 else if(s.f==="grepp"){till(cl(cX+8,-98,78));mot();s.lean=.85*e;s.hdx=-.45*e;s.a1=s.a2="hugg";kf=.35;c.ry3=Math.PI;c.arm=c.arm2="shrug";c.shake=Math.sin(T*30)*.08;c.pos3=[cX,0,cZ-14*e]}
 else if(s.f==="drag"){mot();s.lean=.85-.5*e;s.hdx=-.45+.35*e;s.a1=s.a2="hugg";kf=.35;c.arm=c.arm2="up";c.lut=1.5*e;c.pos3=[cX+(s.x-cX)*e,116*Math.sin(Math.min(1,u*1.15)*1.57)+16*Math.sin(u*3.14),cZ-14+14*e]}
 else if(s.f==="bett"){mot();s.a1=s.a2="hugg";s.lean=.35-.15*u+(u>.6?(u-.6)*.6:0);s.hdx=-.1+(u>.55?(u-.55)*1.1:-.3*u);kf=u<.6?1:1-(u-.6)*2;c.arm=c.arm2="up";c.shake=Math.sin(T*34)*.1;c.lut=1.5;c.pos3=[s.x,116,cZ]}
 else if(s.f==="tugga"){mot();kf=.08+Math.abs(Math.sin(s.t*9))*.3;s.a1=s.a2="fists";s.lean=.02;c.arm=c.arm2="limp";c.shake=0;c.lut=1.5;c.pos3=[s.x,116,cZ];const p=Math.pow(.5+.5*Math.sin(s.t*9),2);if(Math.random()<dt*60*p)blod(3,s.x,120,-38,16,60+p*50);if(Math.random()<dt*22)blod(1,s.x,150,-58,10,5)}
 else if(s.f==="ner"){mot();s.a1=s.a2="hugg";s.lean=.3*Math.sin(u*3.14);kf=.05;c.lut=1.5+1.64*e;c.pos3=[s.x+14*e,116+30*Math.sin(e*1.57),cZ+(-60-cZ)*e]}
 else if(s.f==="mal"){s.ry=.5;s.lean=.35+Math.sin(T*22)*.05;s.hdx=.25;s.a1=s.a2="tend";kf=.1;c.lut=3.14;c.shake=0;c.pos3=[s.x+14,146-118*cl((u-.14)*1.35+Math.sin(T*22)*.02,0,1),-60];c.dold=u>.8?1:0;G.shake=Math.max(G.shake,1.4);if(Math.random()<dt*26)blod(3,s.x+12,104,-56,26,95)}
 else if(s.f==="klart"){s.ry=.2;s.a1=s.a2="hips";s.lean=-.08;c.dold=1}
 for(const m of s.ut){m.t+=dt/.55;if(m.t>=1)nyttKott(m.k)}s.ut=s.ut.filter(m=>m.t<1);
 s.kaft+=(kf-s.kaft)*Math.min(1,dt*(s.f==="bett"||s.f==="tugga"?26:12));if(s.f!=="ladd")s.glod=s.eld}
