/* ===== HELLDOG TAR EN KUND ===== */
/* slakt(c): vrål, grepp, in över disken, huvudet av, resten blir korv och hamburgare i lagret. Ingen eld. slakt(c,1): bara elden, slakt(c,1,1): elden för fullt från platsen där han står (kaststriden), sedan avgör brannKund().
   Hunden stannar i vagnen hela tiden. G.slakt är läget medan det pågår, slaktTick() flyttar hund och kund, R3 ritar eld och blod (slaktRita) och
   När och hur ofta avgörs av tarKund(). Köttet räknas i S.mk (lagret) och hk på varje bit */
const NASTA=["Är det min tur nu?","Den före mig fick visst gå in.","Jag tar en korv. Vad är det i dem?","Har ni kortbetalning?"],MATT=["Närproducerat.","Hundra procent kött. Äntligen.","Lagret är påfyllt.","Nästa."];
const SLUMP=.18;/* hur ofta Helldog äter kunden i stället för att spruta eld. Aldrig två kvällar i rad */
function blod(n,x,y,z,v,upp){const s=G.blod;for(let i=0;i<n;i++){if(s.length>=150)s.shift();const a=Math.random()*6.28,r=Math.random()*v;s.push({x,y,z,vx:Math.cos(a)*r,vy:upp*(.55+Math.random()*.6),vz:Math.sin(a)*r,r:.7+Math.random()*1.7,t:0})}}
function slutSlakt(){const s=G.slakt;if(!s)return;if(s.ute)return slutUte(s);G.slakt=null;P.lock=false;P.in=true;CK[0]=cl(s.x,LA.r0+4,LA.r1-18);P.goal=null;P.beast=Math.min(P.beast,.4);const c=s.c;c.ry3=c.pos3=null;c.lut=c.shake=c.hop=c.brand=0;if(!s.bara){const i=G.queue.indexOf(c);if(i>=0)G.queue.splice(i,1);kill(c)}else{c.arm=s.arm;c.arm2=s.arm2}for(const a of G.queue)a.sd=82;renderCook()}
/* en bit nytt kött: till varmhållaren om det finns plats, annars till lagret */
function nyttKott(k){if(G.warm.length<WMAX)G.warm.push({k,a:1,b:1,f:true,hk:1});else{S.stock[k]++;S.mk=(S.mk||0)+1}tone(k==="korv"?420:330,.09,"triangle",.1,k==="korv"?620:480);renderCook()}
function*slakt(c,bara,direkt){if(G.slakt||c.gone||!P.in)return;bara=bara||!TY[c.id];const s=G.slakt={c,bara,full:direkt?1:0,f:"ladd",t:0,x:CK[0],y:CK[1],z:CK[2],ry:.2,kaft:0,arm:c.arm,arm2:c.arm2,ut:[]};P.lock=true;P.goal=null;P.fuck=0;P.sayT=0;for(const k in K)K[k]=false;P.beast=Math.max(P.beast,3);
 if(!bara){G.sedd.slakt=1;c.gone=true;if(G.order?.c===c)G.order.done="ut"}renderCook();const steg=function*(f,d){s.f=f;s.t=0;s.d=d;yield d;return G.slakt!==s};
 yield()=>P.sp.dog;tone(70,.9,"sawtooth",.13,190);noise(.8,240,.3);const skrik=()=>{for(let i=0;i<7;i++)tone(620-i*25,.17,"sawtooth",.05,430,.1+i*.19)};
 if(bara){if(yield*steg("ladd",direkt?1.1:.7))return;G.shake=8;tone(48,1.6,"sawtooth",.2,38);say(c,"AAAAAAAAH!",{lv:5,d:1.4});skrik();chat("slakt",2);vittnen(0);if(yield*steg("eld",direkt?2.1:1.5))return;noise(.5,3500,.08);slutSlakt();return}
 /* äter: direkt i vredet, utan eld */
 G.shake=10;tone(95,.8,"sawtooth",.2,40);say(c,"AAAAAAAAH!",{lv:5,d:.8});skrik();chat("slakt",2);vittnen(1);if(yield*steg("vral",.6))return;
 c.sayT=0;tone(80,.5,"sawtooth",.18,150);noise(.3,300,.3);if(yield*steg("grepp",.5))return;
 say(c,"Det här är inte självservering!",{lv:4,d:.9});noise(.5,420,.4);tone(140,.5,"sawtooth",.12,240);if(yield*steg("drag",.65))return;G.shake=9;noise(.2,140,.6);
 tone(60,.4,"sawtooth",.2,120);if(yield*steg("bett",.32))return;
 MORAL.handla("atit",{c,ctx:{oskyldig:MORAL.oskyldig(c)}});c.hl=1;c.sayT=0;G.shake=14;for(let i=0;i<4;i++)noise(.09,1100-i*180,.5,i*.045);tone(95,.25,"square",.2,35);blod(40,c.x-WX,122,-40,46,70);G.pol={x:c.x-WX,z:36,r:3,m:24,t:20};chat("slakt",4);for(const a of G.queue)if(a!==c)a.jump=1.2;
 for(let i=0;i<3;i++)noise(.13,700,.22,.25+i*.3);if(yield*steg("tugga",1.05))return;
 noise(.4,260,.4);if(yield*steg("ner",.7))return;
 /* köttkvarnen */
 s.f="mal";s.t=0;s.d=1.9;for(let i=0;i<9;i++){noise(.18,260+i%3*120,.34,i*.2);tone(58+i%2*9,.2,"sawtooth",.1,50,i*.2)}
 yield .35;for(const k of["korv","korv","burgare","korv","korv","burgare"]){if(G.slakt!==s)return;s.ut.push({k,t:0});yield .24}yield()=>G.slakt!==s||!s.ut.length;if(G.slakt!==s)return;
 S.huv=(S.huv||0)+1;toast("Lagret fylldes på: 4 korvar, 2 burgare");if(yield*steg("klart",.5))return;slutSlakt();roffe(pick(MATT));
 run((function*(){yield 2.5;yield()=>G.queue[0]&&at(G.queue[0])&&!G.ask;if(!(G.queue[0].sayT>0))say(G.queue[0],pick(NASTA))})())}
/* Helldog är lös och kunden står framme: äts direkt, eller eld */
function*tarKund(c){if(c.gone||!TY[c.id])return;
 if(!G.sedd.slakt&&S.night-(S.slN||-9)>1&&Math.random()<SLUMP){S.slN=S.night;head(pick(["Kund försvann in genom luckan. Kom ut som dagens rätt.","Korvgubbe: jag vet inte vad ni pratar om.","Polisen söker person. Sågs senast hungrig."]));rev(1,"De drog in mannen framför mig över disken. Kön gick fortare. Korven var varm.");S.rep-=8;komm(1.2);viral(20,"slakt");yield*slakt(c);return}
 yield*slakt(c,1);yield*brannKund(c)}
function beslag(){let n=S.mk||0;S.mk=0;for(let i=0;i<n;i++){const k=i%3===2?"burgare":"korv";if(S.stock[k]>0)S.stock[k]--}const w=G.warm.length;G.warm=G.warm.filter(b=>!b.hk);n+=w-G.warm.length;G.slots=G.slots.map(b=>b&&b.hk?(n++,null):b);renderCook();return n}
function slaktTick(dt){for(const b of G.blod){if(!b.l){b.vy-=260*dt;b.x+=b.vx*dt;const y0=b.y;b.y+=b.vy*dt;b.z+=b.vz*dt;const golv=Math.abs(b.x)<138&&b.z>-60&&b.z<8&&y0>=101?101:.5;if(b.y<=golv&&b.vy<0){b.y=golv;b.l=1}}else b.t+=dt}G.blod=G.blod.filter(b=>b.t<7);
 if(G.pol){const p=G.pol;p.t-=dt;p.r+=(p.m-p.r)*Math.min(1,dt*.7);if(p.t<0)G.pol=null}
 const s=G.slakt;if(!s)return;if(s.ute)return uteTick(s,dt);const c=s.c,cX=c.x-WX,cZ=Z0(c.y),u=cl((s.t+=dt)/(s.d||1),0,1),e=u*u*(3-2*u),q=Math.min(1,dt*7),mot=()=>{s.ry=Math.atan2(cX-s.x,cZ-s.z)},till=x=>{s.x+=(x-s.x)*q;CK[0]=s.x};P.beast=Math.max(P.beast,2);P.mov=false;c.jump=0;P.x=WX+18;
 s.lean=0;s.hdx=0;s.a1=s.a2="down";s.eld=0;s.stomp=0;let kf=0;
 if(s.f==="ladd"){/* i kaststriden står han kvar där han är */if(!s.full)till(cl(cX+38,LA.r0+4,LA.r1-18));else s.a1=s.a2="fists";mot();s.lean=-.16*e;s.hdx=-.3*e;kf=.12;s.glod=e;c.arm=c.arm2="up"}
 else if(s.f==="eld"){mot();s.lean=.22;s.hdx=.16;kf=.62;s.eld=1;s.a1=s.a2="fists";c.sot=Math.min(.1,(c.sot||0)+dt*.08);/* brinner, men är inte kol än: det sköter kolna() */c.glod=1;c.brand=1;c.arm=c.arm2="up";c.shake=Math.sin(T*38)*.3;c.hop=5;G.shake=Math.max(G.shake,2);if((T*12|0)!==s.n){s.n=T*12|0;noise(.16,420+Math.random()*500,.28)}}
 else if(s.f==="vral"){till(cl(cX+8,LA.r0+4,LA.r1-18));mot();s.lean=.12+.15*e;s.a1=s.a2="fists";kf=.75;c.arm=c.arm2="up";c.shake=Math.sin(T*34)*.12;c.jump=0}
 else if(s.f==="grepp"){till(cl(cX+8,LA.r0+4,LA.r1-18));mot();s.lean=.85*e;s.hdx=-.45*e;s.a1=s.a2="hugg";kf=.35;c.ry3=Math.PI;c.arm=c.arm2="shrug";c.shake=Math.sin(T*30)*.08;c.pos3=[cX,0,cZ-14*e]}
 else if(s.f==="drag"){mot();s.lean=.85-.5*e;s.hdx=-.45+.35*e;s.a1=s.a2="hugg";kf=.35;c.arm=c.arm2="up";c.lut=1.5*e;c.pos3=[cX+(s.x-cX)*e,116*Math.sin(Math.min(1,u*1.15)*1.57)+16*Math.sin(u*3.14),cZ-14+14*e]}
 else if(s.f==="bett"){mot();s.a1=s.a2="hugg";s.lean=.35-.15*u+(u>.6?(u-.6)*.6:0);s.hdx=-.1+(u>.55?(u-.55)*1.1:-.3*u);kf=u<.6?1:1-(u-.6)*2;c.arm=c.arm2="up";c.shake=Math.sin(T*34)*.1;c.lut=1.5;c.pos3=[s.x,116,cZ]}
 else if(s.f==="tugga"){mot();kf=.08+Math.abs(Math.sin(s.t*9))*.3;s.a1=s.a2="fists";s.lean=.02;c.arm=c.arm2="limp";c.shake=0;c.lut=1.5;c.pos3=[s.x,116,cZ];const p=Math.pow(.5+.5*Math.sin(s.t*9),2);if(Math.random()<dt*60*p)blod(3,s.x,120,-38,16,60+p*50);if(Math.random()<dt*22)blod(1,s.x,150,-58,10,5)}
 else if(s.f==="ner"){mot();s.a1=s.a2="hugg";s.lean=.3*Math.sin(u*3.14);kf=.05;c.lut=1.5+1.64*e;c.pos3=[s.x+14*e,116+30*Math.sin(e*1.57),cZ+(-60-cZ)*e]}
 else if(s.f==="mal"){s.ry=.5;s.lean=.35+Math.sin(T*22)*.05;s.hdx=.25;s.a1=s.a2="tend";kf=.1;c.lut=3.14;c.shake=0;c.pos3=[s.x+14,146-118*cl((u-.14)*1.35+Math.sin(T*22)*.02,0,1),-60];c.dold=u>.8?1:0;G.shake=Math.max(G.shake,1.4);if(Math.random()<dt*26)blod(3,s.x+12,104,-56,26,95)}
 else if(s.f==="klart"){s.ry=.2;s.a1=s.a2="hips";s.lean=-.08;c.dold=1}
 for(const m of s.ut){m.t+=dt/.55;if(m.t>=1)nyttKott(m.k)}s.ut=s.ut.filter(m=>m.t<1);
 s.kaft+=(kf-s.kaft)*Math.min(1,dt*(s.f==="bett"||s.f==="tugga"?26:12));if(s.f!=="ladd")s.glod=s.eld}
/* ===== HELLDOG UTANFÖR VAGNEN ===== */
/* vild(): hunden är lös på gatan eller i en gränd. Spelaren styr, men kommer någon inom räckhåll går hunden på direkt (overfall).
   I skuggan (gränd eller bakgata) ser bara de som står i närheten vad som händer */
/* torget är öppet: där syns allt */const iSkugga=a=>Z0(a.y)<HUSF&&!iTorg(a.x-WX,Z0(a.y)),NARA=330,HUNDT=26;/* HUNDT: så många sekunder letar hunden om han inte har fått tag i någon */
function byte_(){let b=null,bd=NARA;const p={X:P.x-WX,Z:Z0(P.y)};for(const a of G.actors){/* folket på gatan flyr (FOLK.fly), de är aldrig byte */if(!TY[a.id]||a.folk||a.gone||a.dold||PUB.inne(a)||Math.hypot(a.x-P.x,Z0(a.y)-p.Z)>bd)continue;let d=0,q=p;for(const w of NEM.hitta(p,{X:a.x-WX,Z:Z0(a.y)})){d+=Math.hypot(w.X-q.X,w.Z-q.Z);q=w}if(d<bd){bd=d;b=a}}return b}
function*vild(t,sk){G.vild=1;if(sk)toast("Ingen ser dig här. Håll dig undan folk tills det går över.");else toast("Hunden är lös. Han slutar inte förrän han hittar någon.");for(;t>0&&!P.in&&!G.over&&!G.lag;t-=.1){if(G.gubH){t+=.1;yield .1;continue}const c=byte_();if(c){G.vild=0;yield*overfall(c,sk);return 1}yield .1}G.vild=0;return 0}
function*overfall(c,sk){const ater=sk?Math.random()<.5:S.night-(S.slN||-9)>1&&Math.random()<SLUMP,s=G.slakt={c,ute:1,sk,bara:!ater,f:"jaga",t:0,d:1,x:P.x-WX,y:0,z:Z0(P.y),ry:P.ry||0,kaft:0,arm:c.arm,arm2:c.arm2,ut:[],vt:0};
 P.lock=true;P.mov=false;P.fuck=0;for(const k in K)K[k]=false;c.gone=true;c.tx=c.x;c.ty=c.y;if(G.order?.c===c)G.order.done="ut";if(G.ask&&G.queue[0]===c)G.ask.res=-1;renderCook();
 const steg=function*(f,d){s.f=f;s.t=0;s.d=d;yield d;return G.slakt!==s};
 say(c,pick(["Fin hund?","Oj. Vems är den där?","Sitt. SITT!"]),{lv:3,d:1.2});tone(70,.8,"sawtooth",.16,190);noise(.5,240,.3);for(let t=0;t<3&&!s.framme;t+=.05)yield .05;if(G.slakt!==s)return;
 G.shake=9;say(c,"AAAAAAAAH!",{lv:5,d:1});for(let i=0;i<5;i++)tone(620-i*25,.17,"sawtooth",.05,430,.1+i*.19);if(sk)vittnaGrand(c);else vittnen(ater?1:0);
 if(!ater){tone(48,1.4,"sawtooth",.2,38);if(yield*steg("eld",1.3))return;slutSlakt();yield*brannKund(c);return}
 if(!sk){S.slN=S.night;S.rep-=8;komm(1.2);viral(20,"hund");head("Lös hund på Kornhamnstorg. Ägaren säljer korv.")}
 if(yield*steg("grepp",.35))return;MORAL.handla("atit",{c,ctx:{ute:true,skugga:!!sk,oskyldig:MORAL.oskyldig(c)}});G.shake=14;c.hl=1;c.sayT=0;for(let i=0;i<4;i++)noise(.09,1100-i*180,.5,i*.045);tone(95,.25,"square",.2,35);blod(36,s.x,70,s.z,46,70);G.pol={x:s.x,z:s.z+20,r:3,m:22,t:20};
 for(let i=0;i<3;i++)noise(.13,700,.22,.2+i*.3);if(yield*steg("tugga",1.2))return;S.stock.korv+=2;S.stock.burgare++;S.mk=(S.mk||0)+3;S.huv=(S.huv||0)+1;slutSlakt();toast("Lagret fylldes på: 2 korvar, 1 burgare");roffe(pick(MATT))}
/* hunden i vagnen utan kund: han vaktar luckan tills någon kommer fram, eller går ut och letar. Ger 1 om han tog någon */
function*lurar(t){roffe("GRRRAAAH!");G.shake=12;toast("Hunden väntar på nästa kund.");let m=0;for(;t>0&&!G.over&&!G.lag&&!G.closing;t-=.1){P.beast=Math.max(P.beast,1);if(!P.in)return yield*vild(t,iSkugga(P));const c=G.queue[0];if(c&&TY[c.id]&&at(c)&&!c.gone){if(G.ask)G.ask.res=-1;yield*tarKund(c);return 1}if((m-=.1)<0){m=rnd(4,7);G.shake=5;tone(60,.5,"sawtooth",.12,42)}yield .1}return 0}
/* de som står i närheten i gränden flyr ut på gatan, och en av dem kan ringa */
function vittnaGrand(c){const V=G.actors.filter(a=>a!==c&&TY[a.id]&&!a.gone&&!PUB.inne(a)&&iSkugga(a)&&Math.hypot(a.x-c.x,Z0(a.y)-Z0(c.y))<420);if(!V.length)return;if(!G.vittne&&!G.pvag&&!G.lag&&!G.closing&&Math.random()<.6)run(ringer(V.pop()));for(const a of V)run(fly(a))}
function slutUte(s){const c=s.c;G.slakt=null;P.lock=false;P.beast=Math.min(P.beast,.4);c.ry3=c.pos3=null;c.lut=c.shake=c.hop=c.brand=0;if(!s.bara){const i=G.queue.indexOf(c);if(i>=0)G.queue.splice(i,1);kill(c)}else{c.arm=s.arm;c.arm2=s.arm2}renderCook()}
function uteTick(s,dt){const c=s.c,cX=c.x-WX,cZ=Z0(c.y),u=cl((s.t+=dt)/(s.d||1),0,1),dx=cX-s.x,dz=cZ-s.z,d=Math.hypot(dx,dz)||1;P.beast=Math.max(P.beast,2);P.mov=s.mov=false;c.jump=0;s.lean=s.hdx=s.eld=s.stomp=0;s.a1=s.a2="down";let kf=.15;
 if(s.f==="jaga"){s.lean=.3;kf=.5;s.vt-=dt;if(s.vt<=0){s.vt=.2;s.vag=NEM.hitta({X:s.x,Z:s.z},{X:cX,Z:cZ})}const w=s.vag.find(w=>Math.hypot(w.X-s.x,w.Z-s.z)>12)||{X:cX,Z:cZ},a=w.X-s.x,b=w.Z-s.z,l=Math.hypot(a,b)||1,v=Math.min(420*dt,Math.max(0,d-46));if(d<50)s.framme=1;else{s.x+=a/l*v;s.z+=b/l*v;s.mov=true}s.ry=Math.atan2(a,b);c.shake=Math.sin(T*34)*.08}
 else{s.ry=Math.atan2(dx,dz);c.arm=c.arm2="up";
  if(s.f==="eld"){s.lean=.22;s.hdx=.16;kf=.62;s.eld=1;s.a1=s.a2="fists";c.sot=Math.min(.1,(c.sot||0)+dt*.08);c.glod=c.brand=1;c.shake=Math.sin(T*38)*.3;c.hop=5;G.shake=Math.max(G.shake,2);if((T*12|0)!==s.n){s.n=T*12|0;noise(.16,420+Math.random()*500,.28)}}
  else if(s.f==="grepp"){s.lean=.5*u;s.a1=s.a2="hugg";kf=.9;c.shake=Math.sin(T*30)*.12}
  else{kf=.08+Math.abs(Math.sin(s.t*9))*.35;s.lean=.35;s.a1=s.a2="hugg";c.arm=c.arm2="limp";c.shake=0;c.lut=1.5;c.pos3=[s.x+dx/d*30,62*Math.min(1,u*6),s.z+dz/d*30];if(Math.random()<dt*40)blod(2,s.x+dx/d*24,75,s.z+dz/d*24,16,60)}}
 P.x=s.x+WX;P.y=412+s.z/KZ;s.kaft+=(kf-s.kaft)*Math.min(1,dt*12);s.glod=s.eld}
/* ut ur gränden den vägen som finns, innan någon går vidare på gatan */
function*urGrand(a){if(!iSkugga(a)||iSkog())return;if(Z0(a.y)<BAK[0])/* från pubens uteservering eller bakgården: runt hindren till bakgatan först */yield*gaRunt(a,cl(a.x,WX+690,WX+1320),412-700/KZ,12,9);const m=GRAND.map(g=>(g[0]+g[1])/2),x=m.sort((p,q)=>dist(p,a.x)-dist(q,a.x))[0];if(Z0(a.y)<BAK[1])yield*go(a,x,412-640/KZ);yield*go(a,x,412-150/KZ)}
