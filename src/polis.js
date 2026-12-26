/* ===== FÖLJDER: vittnen, kolhögar, polis ===== */
/* Kedjan: elden (slakt.js) ropar på vittnen() -> kön flyr, ett vittne ringer -> polis() -> forhor() -> klarat: polisen åker.
   Misslyckat: jakt() -> göm dig (GOM) -> håll andan. Tagen: gripen() -> handklovar, polisbil, kvällen är slut.
   G.lag är läget ("forhor", "jakt", "gripen"). Medan det är satt står kön, tålamodet och klockan stilla. lagTick() körs varje bildruta */
const GOM=[{X:-330,Z:-72,n:"containern"},{X:-850,Z:-78,n:"bajamajan"},{X:900,Z:-72,n:"containern"},{X:130,Z:398,n:"ekan"}].map(s=>Object.assign(s,{x:WX+s.X,y:cl(412+s.Z/2.2,426,592)}));
const FLY=["AAAAAH!","SPRING!","Han brinner!","Jag tar bussen!","Det här står inte på Tripadvisor!","Mamma!"];
/* en figur springer sin väg */
function*fly(a,brinner){const i=G.queue.indexOf(a);if(i>=0)G.queue.splice(i,1);a.gone=true;if(G.order?.c===a)G.order.done="ut";const d=a.x<WX+40?-1:1;a.tx=a.x+d*1300;a.ty=rnd(455,520);a.sd=brinner?285:rnd(225,265);a.arm=a.arm2="up";a.item=a.item2=null;say(a,brinner?"SLÄCK MIG!":pick(FLY),{lv:4,d:2});if(brinner){a.brand=1;a.glod=1;a.hop=4}yield 6;kill(a)}
/* alla som såg det flyr. grov=1 när någon blivit uppäten. En av dem kan ringa polisen */
function vittnen(grov){const off=G.slakt&&G.slakt.c,ko=G.queue.filter(a=>a!==off&&TY[a.id]&&!a.gone),gata=G.actors.filter(a=>a.amb&&TY[a.id]&&!a.gone&&dist(a.x,WX)<480);if(!ko.length&&!gata.length)return;
 let r=null;if(!G.vittne&&!G.pvag&&!G.lag&&!G.closing&&Math.random()<(grov?1:.6)){r=ko.pop();if(!r){const a=gata.pop();kill(a);r=act(a.id,a.x,a.y)}run(ringer(r))}
 ko.forEach((a,i)=>run((function*(){yield i*.18;yield*fly(a)})()));S.rep-=ko.length;
 for(const a of gata){a.sd=240;a.tx=cl(a.x+(a.x<WX?-1:1)*700,40,W-40);a.arm="up";a.arm2="up";say(a,pick(FLY),{lv:3,d:1.6});run((function*(){yield 4;a.arm=a.sp.phone?"phone":"down";a.arm2=undefined;a.sd=70})())}}
const RING=["Hej, är det polisen?","Han sprutar eld. Ja, med munnen.","Nej, jag har inte druckit. Mycket.","Korvvagnen. Den där det brinner folk."];
function*ringer(a,rad=RING){const i=G.queue.indexOf(a);if(i>=0)G.queue.splice(i,1);a.gone=true;if(G.order?.c===a)G.order.done="ut";G.pvag=1;const V=G.vittne={a,t:0};a.arm=a.arm2="up";a.item=null;a.item2=null;a.sd=250;say(a,pick(FLY),{lv:4,d:1.6});yield*go(a,WX+(a.x<WX+60?-420:430),478);a.arm="ear";a.arm2="cross";a.item="phone";a.dir=a.x<WX?1:-1;yield()=>!G.slakt;
 toast("Ett vittne ringer polisen. Hinner du ut kan du muta personen.");chat("polis",2);
 for(const s of rad){yield say(a,s)+.6;if(V.mutad)break}G.vittne=null;a.item=null;a.arm="down";a.arm2="down";
 if(V.mutad){G.pvag=0;yield say(a,"Hundra kronor? Jag såg ingenting. Jag har aldrig sett något.")}else{say(a,"De är på väg. Hej då.");toast("Polisen är på väg.");run(polis())}yield*bye(a)}
/* bränd kund: springer brinnande därifrån och blir aldrig kol, eller blir stående: brinner, förkolnar sakta, stelnar och rasar till en kolhög */
function*brannKund(c){if(G.order?.c===c)G.order.done="ut";S.rep-=3;komm(.4);if(Math.random()<.5)return yield*kolna(c);S.cash=Math.max(0,S.cash-50);kassa();toast("Ersättning för bränd jacka: −50 kr");rev(1,"Bad om en korv. Blev själv grillad. Bara på ena sidan.");head("Kund bränd i korvkö. Beställde faktiskt stark sås.");run(fly(c,1));yield 1}
function*kolna(c){const i=G.queue.indexOf(c);if(i>=0)G.queue.splice(i,1);c.gone=true;c.tx=c.x;c.ty=c.y;c.arm=c.arm2="up";c.sot=Math.min(c.sot||0,.1);c.glod=1;c.brand=1;c.hop=4;say(c,pick(["Det är lite varmt här.","SLÄCK! SLÄCK!","Är det här normalt?"]),{lv:3,d:1.5});noise(1.6,700,.2);
 /* brinner */for(let t=0;t<1.6;t+=.05){c.shake=Math.sin(T*32)*.22;yield .05}
 /* förkolnar */noise(2.6,420,.22);for(let u=0;u<1;u+=.02){c.sot=.1+.9*u;c.brand=1-.45*u;c.hop=4*(1-u);c.shake=Math.sin(T*32)*.22*(1-u);if(u>.55)c.arm=c.arm2="limp";yield .05}
 /* stelnar */c.sot=1;c.hop=c.shake=0;say(c,pick(["Jag känner mig lite torr.","Kan jag få ett glas vatten?","Jag tror jag är klar nu."]),{d:1.5});for(let u=0;u<1;u+=.05){c.brand=.55*(1-u);c.glod=1-.4*u;yield .08}c.brand=0;
 noise(.9,900,.35);noise(1.1,300,.3,.15);tone(120,.8,"triangle",.1,40);for(let u=0;u<1;u+=.06){c.smul=u;yield .03}kill(c);G.kol.push({x:c.x,y:c.y,m:1,t:0,k:0,r:Math.random()*6});if(G.kol.length>4)G.kol.shift();head("Kund lämnade kön som pulver");rev(1,"Min man gick för att köpa korv. Jag fick hem en skål.");toast("En hög kol på gatan. Gå ut och sopa bort den.")}
function sopa(k){if(P.sop>0)return;P.sop=.62;P.sopK=k;noise(.32,1800,.3);noise(.25,900,.2,.2);k.m-=.25;if(k.m<.05)run((function*(){yield .6;G.kol.splice(G.kol.indexOf(k),1);P.sop=0;S.rep++;S.xp+=15;tone(520,.1,"triangle",.1);toast("Bortsopat. Ingen har stått här.");roffe(pick(["Rent och snyggt.","Vila i pås.","Det var en torr typ."]))})())}
/* vad E gör just nu när något av det här pågår. undefined = vanlig gata */
function nara(){if(G.lag==="gripen"||G.lag==="forhor")return null;if(P.gomd)return{n:"Kliv ut",f(){P.gomd=null;noise(.2,400,.3)}};
 if(G.lag==="jakt"){const s=GOM.find(s=>Math.hypot(s.x-P.x,(s.y-P.y)*1.5)<85);return s?{n:(ser()?"Han ser dig! Göm dig i ":"Göm dig i ")+s.n,f(){gomdig(s)}}:null}
 const V=G.vittne;if(V&&!V.mutad&&V.a.item==="phone"&&Math.hypot(V.a.x-P.x,V.a.y-P.y)<85)return{n:"Muta vittnet, 100 kr",f(){if(S.cash<100)return toast("Du har inte 100 kronor.");S.cash-=100;V.mutad=1;kassa();roffe("Du såg ingenting.");V.a.sayT=.2}};
 const k=G.kol.find(k=>Math.hypot(k.x-P.x,k.y-P.y)<62&&k.m>.05);if(k)return{n:"Sopa upp kolhögen",f(){sopa(k)}}}
const ser=()=>G.jakt&&Math.hypot(G.jakt.k.x-P.x,G.jakt.k.y-P.y)<210;
function gomdig(s){G.jakt.sett=ser();P.gomd=s;P.x=s.x;P.y=s.y;P.mov=false;for(const k in K)K[k]=false;s.lock=1;noise(.3,260,.5);tone(90,.2,"square",.08,60)}
/* ===== POLISBILEN: kör in från höger, backar ut samma väg ===== */
function*bilIn(X){G.bil={X:1700,mal:X,Z:84};chat("polis",3);for(let i=0;i<6;i++)tone(i%2?620:830,.36,"triangle",.07,undefined,i*.38);yield()=>!G.bil||Math.abs(G.bil.X-G.bil.mal)<4;noise(.2,300,.3)}
function*bilUt(){if(!G.bil)return;G.bil.mal=1900;for(let i=0;i<5;i++)tone(980,.22,"square",.03,undefined,.3+i*.5);yield()=>!G.bil||G.bil.X>1650;G.bil=null}
function*polis(nu){G.pvag=1;if(!nu)yield rnd(7,14);const ok=()=>mode==="spel"&&!G.hold&&!G.ask&&!G.combo&&!G.kok&&!G.slakt&&!(G.hell>0)&&!G.lag&&!G.meter&&(G.open||!P.in);yield()=>G.over||G.closing||ok();if(G.over||G.closing){G.pvag=0;return}
 G.hold++;yield*bilIn(370);const k=act("polis",WX+300,446,{sd:120});noise(.12,500,.4);
 const vid=()=>P.in?[WX+128,438]:[P.x+(k.x>P.x?64:-64),P.y];for(let i=0;i<600;i++){const m=vid();k.tx=m[0];k.ty=m[1];if(at(k)&&!P.sop)break;yield .1}k.tx=k.x;k.ty=k.y;k.dir=k.x>P.x?-1:1;k.arm=k.arm2="hips";
 yield()=>!G.ask&&!G.combo&&!G.kok&&!G.slakt&&!(G.hell>0);const klar=yield*forhor(k);
 if(klar){S.xp+=40;S.rep+=2;ach("forhor");head("Polisen besökte korvvagn. Hittade inget. Åt inget.");say(k,"Då så. Ha en trevlig kväll. Och släck grillen när du går.");yield 1.6;G.lag=null;P.lock=false;chat("sark",2);yield*hem(k);toast("Polisen åkte. Den här gången.")}
 else yield*jakt(k)}
/* polisen går till bilen och åker */
function*hem(k){k.arm=k.arm2="down";k.sd=120;if(G.bil)yield*go(k,WX+G.bil.X-60,446);kill(k);noise(.12,500,.4);yield .5;yield*bilUt();G.hold--;G.pvag=0}
/* ===== FÖRHÖRET: svara snabbt och håll nålen i mitten med A och D ===== */
const FQ=[["När såg du kunden senast?","På väg mot kebaben.","Mellan två bröd.","Vilken halva?"],["Varför är disken röd?","Ketchup.","Den var kvar från Bengt.","Det torkar snart."],["Vad är det som luktar bränt?","Grillen. Det är en korvvagn.","En missnöjd kund.","Hans jacka, tror jag."],["Var var du klockan elva?","Här. Fråga kön.","I köttkvarnen.","Vem har sagt elva?"],["Har du hund?","Nej, jag är allergisk.","Bara när jag blir arg.","Vov."],["Vad är det i korven?","Gris och nöt.","Mest Bengt.","Definiera vad."],["Känner du igen den här skon?","Nej, fel storlek.","Den satt på honom i alla fall.","Den andra är i kvarnen."],["Vem var det som skrek?","Någon såg priset.","Det slutade ju ganska fort.","Vilken av gångerna?"],["Varför svettas du?","Jag står vid en grill.","Det är samvetet.","Det är inte mitt svett."],["Vad har du i kylen?","Korv, burgare och bröd.","Tre av fyra delar.","Titta inte där."],["Sprutade du eld?","Fettet på grillen flammade upp.","Bara lite.","Han började."]];
function*forhor(k){G.lag="forhor";P.lock=true;P.mov=false;P.goal=null;P.act=null;for(const q in K)K[q]=false;const bevis=(S.mk>0||G.warm.some(b=>b.hk)?12:0)+(G.kol.length?15:0),F=G.fh={m:22+bevis,x:0,v:0,on:0,t:0,n:"Polisen frågar"};fhVisa(1);
 yield say(k,G.kol.length?"Polisen. Vad är det för hög där ute?":"Polisen. Vi har fått ett samtal om dig.")*.9;toast("Håll nålen i mitten med A och D. Svara med 1 till 3.");F.on=1;
 const Q=[...FQ].sort(()=>Math.random()-.5).slice(0,5);let i=0;for(const q of Q){const o=[1,2,3].sort(()=>Math.random()-.5);F.v+=pick([-1,1])*.55;const p=ask("Polisen",q[0],o.map(j=>q[j]),i++?6.5:9);say(k,q[0]);const r=yield*p;if(F.m>=100)break;
  if(r<0){F.m+=18;say(k,"Tystnad. Det brukar betyda köttkvarn.")}else{roffe(q[o[r]]);if(o[r]===1){F.m=Math.max(0,F.m-10);tone(520,.1,"triangle",.08)}else{F.m+=24;F.v+=pick([-1,1])*.6;tone(130,.25,"square",.08,80)}yield 1.1;say(k,o[r]===1?pick(["Mm.","Det låter rimligt.","Jag noterar det."]):pick(["Kan du upprepa det? Långsamt.","Intressant.","Det där skriver jag ner ordagrant."]))}if(F.m>=100)break;yield 1.1}
 const klar=F.m<100;F.on=0;G.fh=null;fhVisa(0);return klar}
/* ===== JAKTEN ===== */
function*jakt(k){G.lag="jakt";G.jakt={k,sett:0};say(k,"Du följer med till stationen.",{lv:3});P.beast=0;if(P.in){P.in=false;P.x=WX-190;P.y=450;P.dir=-1}P.gomd=null;P.lock=false;G.tray=null;renderCook();const mal=G.mis;G.mis="Göm dig för polisen";toast("Spring med Shift. Göm dig i en container, bajamajan eller ekan.");roffe("Nä.");noise(.4,600,.4);yield 1.2;k.arm=k.arm2="down";
 let t=0,ut=null,sag=0;while(!ut){yield .1;t+=.1;if(P.gomd){if(G.jakt.sett){k.sd=190;yield*go(k,P.gomd.x+46,P.gomd.y+8);if(P.gomd){yield say(k,"Jag såg dig kliva in.")*.7;if(P.gomd)ut="tagen"}else G.jakt.sett=0;continue}
   ut=yield*leta(k);continue}
  const d=Math.hypot(k.x-P.x,k.y-P.y);k.sd=t<3?165:192;const w_=NEM.vag(k,P);k.tx=w_.x;k.ty=w_.y;if(d<36)ut="tagen";sag-=.1;if(sag<0){sag=rnd(3,5);say(k,pick(["Stanna!","I lagens namn!","Du springer som en korv!","Stå still, vi har fikapaus!"]),{lv:3})}if((t*2.5|0)!==((t-.1)*2.5|0))tone((t*2.5|0)%2?620:830,.2,"triangle",.025);if(t>55)ut="trott"}
 if(ut==="tagen"){yield*gripen(k);return}
 G.jakt=null;k.tx=k.x;k.ty=k.y;yield say(k,ut==="trott"?"Jag… orkar inte. Vi tar det… i ett mejl.":"Här är ingen. Bara sopor.");const n=beslag();G.lag=null;G.mis=mal;S.xp+=60;komm(.5);ach("gomd");head("Korvgubbe spårlöst borta i fyra minuter");if(P.gomd)toast("Kusten är klar. Kliv ut med E.");else toast("Du kom undan.");yield*hem(k);if(n)toast(`Polisen tog ${n} bitar kött som bevis.`)}
/* han letar: först där du försvann, sedan en stund vid gömstället. Håll andan genom att hålla nålen i mitten */
function*leta(k){const s=P.gomd;k.sd=150;say(k,"Vart tog han vägen?");yield*go(k,cl(s.x+(k.x>s.x?230:-230),50,W-50),448);if(P.gomd!==s)return null;yield 1;if(P.gomd!==s)return null;k.sd=90;yield*go(k,s.x+(k.x>s.x?48:-48),s.y>560?566:436);if(P.gomd!==s)return null;k.dir=k.x>s.x?-1:1;
 const F=G.fh={m:20,x:0,v:pick([-.5,.5]),on:1,t:0,n:"Håll andan"};fhVisa(1);toast("Håll andan. Håll nålen i mitten med A och D.");say(k,pick(["Hallå? Är det någon där?","Det luktar korv här.","Den där containern andas."]));k.arm="brow";
 for(let t=0;t<6.5;t+=.1){yield .1;if(F.m>=100||P.gomd!==s)break;if(Math.abs(t-3)<.05){F.v+=pick([-1,1])*.9;noise(.12,240,.6);noise(.12,240,.6,.2)}}
 G.fh=null;fhVisa(0);k.arm="down";if(P.gomd!==s)return null;if(F.m>=100){say(k,"Där är du ju.",{lv:3});yield 1;return"tagen"}return"fri"}
/* ===== GRIPEN: handklovar, till bilen, kvällen är slut ===== */
function*gripen(k){G.lag="gripen";G.jakt=null;P.lock=true;P.gomd=null;P.mov=false;P.sop=0;P.item=null;P.fuck=0;k.tx=k.x;k.ty=k.y;k.dir=P.x>k.x?1:-1;G.shake=8;P.y=Math.max(P.y,430);say(k,"Du är gripen.",{lv:3});yield 1.2;P.boja=1;for(let i=0;i<5;i++)tone(1900-i*120,.04,"square",.05,undefined,i*.05);noise(.1,4000,.3,.25);yield 1;ach("gripen");
 yield say(k,"Du har rätt att vara tyst. Kön skulle uppskatta det.");roffe(pick(["Vem vänder korven nu?","Får jag ringa Börje?","Jag hade nästan stängt ändå."]));chat("polis",3);
 const X=cl(P.x-WX+210,-900,1100);if(!G.bil)yield*bilIn(X);else{G.bil.mal=X;yield()=>Math.abs(G.bil.X-X)<4}
 const y=447;k.sd=70;P.led={x:WX+X-52,y};k.arm="hold";yield()=>{k.tx=P.x+(P.led&&P.led.x>P.x?-34:34);k.ty=P.y-5;return!P.led};k.dir=1;yield .4;P.dold=1;noise(.15,400,.5);yield .5;kill(k);noise(.15,400,.5);yield .4;run(bilUt());yield 2.6;
 const n=beslag(),b=Math.min(S.cash,Math.max(300,Math.round(S.cash*.3/10)*10));S.cash-=b;S.rep-=6;komm(1);S.gripen=(S.gripen||0)+1;G.gripen={b,n};head("Korvgubbe förd från platsen i handklovar. Korven kvar.");rev(1,"Han greps mitt i min beställning. Fick behålla senapen.");G.over=true;endNight()}
/* ===== VARJE BILDRUTA ===== */
function lagTick(dt){if(P.sop>0)P.sop-=dt;const F=G.fh;if(F&&F.on&&!F.kl){F.t+=dt;const inn=(K.right?1:0)-(K.left?1:0);F.v+=(F.x*1.5+Math.sin(F.t*1.7+1)*.5+Math.sin(F.t*3.1)*.35+inn*3.4)*dt;F.v*=Math.exp(-1.25*dt);F.x+=F.v*dt;if(Math.abs(F.x)>1){F.x=Math.sign(F.x);F.v*=-.25}F.ute=Math.abs(F.x)>.42;F.m+=dt*(F.ute?G.lag==="jakt"?26:13:-3);F.m=cl(F.m,0,100);if(F.ute&&(F.t*6|0)!==F.p){F.p=F.t*6|0;tone(180,.05,"square",.04)}if(F.m>=100&&G.ask&&G.ask.res===null)G.ask.res=-1;fhRita(F)}
 if(P.led){const l=P.led,dx=l.x-P.x,dy=l.y-P.y,d=Math.hypot(dx,dy);if(d<4){P.led=null;P.mov=false}else{const v=Math.min(d,(l.v||78)*dt);P.x+=dx/d*v;P.y+=dy/d*v;P.dir=dx>0?1:-1;P.mov=true;P.ph+=dt*8}}
 const B=G.bil;if(B){const d=B.mal-B.X,v=Math.min(620,Math.abs(d)*1.9+26)*dt;B.v=d;B.X+=Math.abs(d)<v?d:Math.sign(d)*v}
 for(const k of G.kol){k.t+=dt;k.k-=dt;const c=G.queue[0];if(k.k<=0&&k.t>12&&c&&at(c)&&!G.ask&&!G.lag&&!(c.sayT>0)&&dist(c.x,k.x)<140){k.k=28;say(c,pick(["Vad är det jag står i?","Högen har glasögon.","Är det där gratis?"]));S.rep--}
  if(k.t>60&&!k.anm&&!G.pvag&&!G.lag&&!G.closing&&!G.slakt){k.anm=1;toast("Någon har anmält kolhögen till polisen.");run(polis())}}}
function fhVisa(v){$("fh").hidden=!v;$("fh").classList.remove("nu");if(v){$("fhT").textContent=G.fh.n;$("fhL").textContent=G.fh.kl?"Grepp":"Misstanke";$("fh").classList.toggle("brott",!!G.fh.kl)}}
function fhRita(F){$("fhN").style.left=50+F.x*48+"%";$("fhI").style.width=F.m+"%";$("fh").classList.toggle("ute",!!F.ute)}
