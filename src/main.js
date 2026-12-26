/* ===== TILLSTÅND ===== */
const $=i=>document.getElementById(i),cx=$("c").getContext("2d");
const S0=()=>({v:1,night:1,cash:250,xp:0,rep:0,komm:0,follow:12,up:{},ach:{},ban:{},served:0,tyst:0,odd:0,cans:0,neka:0,met:{},film:{},vol:.6,stock:{korv:14,burgare:8,brod:18}});
let S=S0(),SNAP=null,mode="meny",T=0;
const G={};
function load(){try{const r=localStorage.getItem("sistaluckan");return r?Object.assign(S0(),JSON.parse(r)):null}catch(e){return null}}
function save(){try{localStorage.setItem("sistaluckan",JSON.stringify(S));return true}catch(e){return false}}
const P={x:WX+230,y:440,dir:-1,ph:0,mov:false,in:false,sp:SP.roffe,item:null};
function reset(){Object.assign(G,{time:21*60,actors:[],queue:[],tasks:[],open:false,pat:100,order:null,ask:null,slots:Array(S.up.grill?8:6).fill(null),tray:null,ket:S.up.flaska?16:8,swap:0,ketEv:null,cups:S.up.kaffe?5:3,combo:null,hush:false,over:false,closing:false,view:S.follow*3+4,heads:[],revs:[],start:S.cash,sN:0,wN:0,spawnT:4,hold:0,tl:[],shake:0,zoom:1,log:[],cans:[],chatT:2,mis:"Gå till vagnen och öppna luckan.",ring:0,meter:null,busy:false,heat:0,slakt:null,smack:null,blod:[],pol:null,iz:1,kol:[],vittne:null,pvag:0,lag:null,jakt:null,fh:null,bil:null,gripen:null,sedd:{},kok:null,dopp:null,hell:0,hT:0,hS:0,hK:0,hN:0,hQ:0,fly:[],crew:[],bN:0,warm:[]});
 P.gomd=P.led=null;P.boja=P.dold=P.sop=0;fhVisa(0);P.lock=false;P.x=WX+250;P.y=445;P.in=false;P.dir=-1;P.item=null;P.beast=0;G.fn=0;P.fuck=P.glad=P.sad=P.fuckCd=0;P.sp=SP.roffe;CK[0]=52;P.goal=null;G.zon="";
 for(let i=0;i<5;i++)G.cans.push({x:rnd(80,W-80),y:rnd(428,window.THREE?585:515)});
 if(S.stock.korv<8)S.stock.korv=8;if(S.stock.burgare<5)S.stock.burgare=5;if(S.stock.brod<10)S.stock.brod=10;
 for(const k of["korv","korv","korv","burgare","burgare"]){S.stock[k]--;G.warm.push({k,a:1,b:1,f:true})}
 NEM.reset();ambient();G.tl=timeline(S.night)}
/* ===== LJUD ===== */
let AC,MG,rainG,sizG,NB;
function audio(){if(AC){AC.resume();return}try{AC=new(window.AudioContext||webkitAudioContext)();MG=AC.createGain();const cp=AC.createDynamicsCompressor();MG.connect(cp).connect(AC.destination);MG.gain.value=S.vol;
 NB=AC.createBuffer(1,AC.sampleRate*2,AC.sampleRate);const d=NB.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
 const loop=(f,q,ty)=>{const s=AC.createBufferSource();s.buffer=NB;s.loop=true;const fl=AC.createBiquadFilter();fl.type=ty;fl.frequency.value=f;fl.Q.value=q;const g=AC.createGain();g.gain.value=0;s.connect(fl).connect(g).connect(MG);s.start();return g};
 rainG=loop(1400,.3,"lowpass");sizG=loop(5200,.7,"highpass")}catch(e){AC=null}}
function tone(f,d,ty="sine",v=.1,f2,at=0){if(!AC)return;const t=AC.currentTime+at,o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.008);g.gain.exponentialRampToValueAtTime(.0006,t+d);o.connect(g).connect(MG);o.start(t);o.stop(t+d+.02)}
function noise(d,f,v,at=0){if(!AC)return;const t=AC.currentTime+at,s=AC.createBufferSource(),g=AC.createGain(),b=AC.createBiquadFilter();s.buffer=NB;b.type="bandpass";b.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0006,t+d);s.connect(b).connect(g).connect(MG);s.start(t,Math.random());s.stop(t+d)}
function voice(sp,txt,lv){if(!AC)return;const n=Math.min(26,txt.length*.55|0),st=.072;for(let i=0;i<n;i++){if(txt[i*2]===" ")continue;tone((sp.v||170)*(1+(lv>1?lv*.07:0))*rnd(.9,1.14),.075,lv>3?"sawtooth":"triangle",Math.min(.2,.045+lv*.025),undefined,i*st)}}
const kassa=()=>{tone(1250,.09,"square",.05);tone(1680,.2,"square",.05,undefined,.08)};
const BAS=[98,0,117,0,131,0,117,104,98,0,87,0,78,0,87,92],VIB=[392,466,523,587,466];let mT=0,mI=0;
function music(dt){if(!AC)return;if(G.hell>0){if(mode==="spel")hellMusic();rainG.gain.value*=.9;sizG.gain.value*=.9;return}rainG.gain.value+=((mode==="spel"||mode==="meny"?.075:.03)-rainG.gain.value)*.05;const hot=G.slots.filter(Boolean).length;sizG.gain.value+=((G.combo||!P.in&&dist(P.x,WX)>500?0:hot*.006)-sizG.gain.value)*.08;
 mT-=dt;if(mT>0)return;mT+=G.combo?.17:.33;if(G.hush)return;const i=mI++%16,b=BAS[i];
 if(G.combo){tone([73,73,87,73,98,73,87,110][i%8],.16,"sawtooth",.07);if(i%2)noise(.05,6000,.05);return}
 if(b)tone(b,.34,"triangle",.1);if(i%4===2)noise(.06,7000,.025);if(i%2===1&&Math.random()<.22)tone(pick(VIB),.7,"sine",.035)}
/* ===== HJÄLPARE ===== */
const dist=(a,b)=>Math.abs(a-b);
const run=g=>{const t={g,w:0};G.tasks.push(t);return t};
function tick(dt){for(const t of[...G.tasks]){if(typeof t.w==="number"){t.w-=dt;if(t.w>0)continue}else if(!t.w())continue;const r=t.g.next();if(r.done)G.tasks.splice(G.tasks.indexOf(t),1);else t.w=r.value??0}}
function ach(k){if(S.ach[k])return;S.ach[k]=1;toast("Prestation: "+ACH[k][0]);tone(660,.12,"triangle",.1);tone(880,.12,"triangle",.1,undefined,.1);tone(1320,.3,"triangle",.1,undefined,.2)}
let toT;function toast(s){$("toast").textContent=s;$("toast").hidden=false;clearTimeout(toT);toT=setTimeout(()=>$("toast").hidden=true,3200)}
function viral(n){G.view+=n*3;S.follow+=n;if(Math.random()<.35+n/30){const k=(S.up.mick?2:1)*pick([5,10,10,20,50]);S.cash+=k;setTimeout(()=>line(pick(USERS),`skänkte ${k} kr`,1),700)}}
function pat(n){G.pat=cl(G.pat+n,0,100)}
function head(s){if(!G.heads.includes(s))G.heads.push(s)}
function rev(n,s){if(G.revs.length<9)G.revs.push([n,s])}
function komm(n){S.komm=cl(S.komm+n,0,6)}
const KT=["","Någon har mejlat kommunen","Kommunen vill ha komplettering","Oanmäld inspektion väntas","Kommunen har krisgrupp","Extraordinär insats","Nationell korvkris"];
function say(a,s,o={}){a.say=s;a.lv=o.lv||1;a.sayT=o.d||cl(1.3+s.length*.055,1.8,5.5);a.say0=a.sayT;voice(a.sp,s,a.lv);return a.sayT}
function act(id,x,y=436,o={}){const a=Object.assign({id,sp:SP[id]||TY[id]?.sp,x,y,tx:x,ty:y,sd:82,dir:1,ph:0,arm:"down"},o);if(a.sp.phone){a.arm="phone";a.item="phone"}G.actors.push(a);return a}
const at=a=>dist(a.x,a.tx)<2&&dist(a.y,a.ty)<2;
function*go(a,x,y=a.y,sd){a.tx=x;a.ty=y;if(sd)a.sd=sd;yield()=>at(a)}
function*bye(a,d){if(G.slakt&&G.slakt.c===a)yield()=>!G.slakt;if(a.dold)return;const q=G.queue.indexOf(a);if(q>=0)G.queue.splice(q,1);a.gone=true;a.ty=rnd(455,500);a.tx=(d||(Math.random()<.5?-1:1))>0?a.x+1300:a.x-1300;a.sd=95;yield 14;kill(a)}
const kill=a=>{const i=G.actors.indexOf(a);if(i>=0)G.actors.splice(i,1)};
const roffe=s=>say(P,s);
function*ask(who,q,opts,d=9,c){yield()=>!G.ask&&!G.combo&&!G.kok&&!G.slakt&&(!G.lag||who==="Polisen");if(c&&c.gone)return-1;/* kunden hann fly eller brinna upp */const A=G.ask={who,q,opts,d:d,t:d,res:null};drawAsk();yield()=>A.res!==null;G.ask=null;drawAsk();return A.res}
/* ===== KUNDER ===== */
const enter=(id,o)=>act(id,WX-75+(Math.random()<.75?-1:1)*760,rnd(450,490),o);
const put=(...cs)=>G.queue.splice(G.queue[0]&&G.queue[0].wait===-1?1:0,0,...cs);
const front=c=>()=>c.gone||(G.queue[0]===c&&at(c)&&G.open&&P.in&&!G.lag);
function mkOrder(ty){const k=Math.random()<.62?"korv":"burgare",s=[];if(Math.random()<.55)s.push("ketchup");if(Math.random()<.45)s.push("senap");if(TY[ty]?.hot||Math.random()<.2)s.push("stark");return{k,bread:Math.random()<.85,s,n:1}}
const SN={ketchup:"ketchup",senap:"senap",stark:"stark sås"};
function oText(o){return`${o.n>1?["","","Två","Tre"][o.n]:"En"} ${o.k==="korv"?(o.n>1?"korvar":"korv"):"hamburgare"}${o.bread?" med bröd":" utan bröd"}${o.s.length?(o.bread?" och ":", men med ")+o.s.map(k=>SN[k]).join(" och "):", ingen sås"}`}
function*serve(c,o,o2={}){const max=o2.t||75+(S.up.skylt?25:0);G.order=Object.assign({c,left:o.n,wrong:0,t:max,max,free:o2.free},o);const O=G.order;if(!S.served)G.mis="Lägg på maten. Vänd på grönt, ta upp på grönt. Eller gå med A och D till det färdiga och ta med 7 och 8. Lägg till bröd och sås enligt lappen. Servera.";renderCook();NEM.justera(O);renderCook();yield()=>O.done||c.gone;if(G.mis.startsWith("Lägg på"))G.mis="Ta hand om kön. Det är inte svårt. Det är bara folk.";if(G.order===O)G.order=null;renderCook();return O.done==="ok"}
function*cust(id,o={}){const c=enter(id,o.a);G.queue.push(c);c.wait=0;const D=TY[id];
 if(S.ban[id]&&S.ban[id]<S.night)c.fake=true;
 yield front(c);if(c.gone)return;c.wait=-1;
 let left=false;
 if(c.fake){say(c,"Hej. Vi har aldrig träffats.");const r=yield*ask(D.sp.n,"Hej. Vi har aldrig träffats.",["Näsan sitter snett.","Välkommen, främling.","Portad. Igen."]);
  if(r===2){roffe("Portad. Igen.");yield 1.5;yield say(c,"Hur visste du?")*.8;gone(c,"neka",1);left=true}else{delete S.ban[id];yield say(c,r===0?"Det är en medicinsk näsa.":r===1?"Så vänlig du är. Till skillnad från sist. Som jag inte var med om.":"Han känner inte igen mig.")*.9;c.fake=false;S.xp+=8}}
 else if(id==="goran"&&S.met.goran){ach("goran");const r=yield*ask("Göran","Jaha. En korv då.",["Det var en kort evighet.","Välkommen tillbaka, Göran."],9);if(r===0){roffe("Det var en kort evighet.");chat("sark",3);S.xp+=15;viral(4)}yield 1.4;yield say(c,r<0?"Titta inte på mig så där.":"Jag råkade ha vägarna förbi.")*.8}
 else{const e=pick(D.ex);left=yield*banter(c,e.q,e.o,e.t);if(id==="goran")S.met.goran=1}
 if(left||c.gone)return;
 /* utan menyskylt eller namnskylt frågar alla */
 if(!NEM.finns("meny")&&Math.random()<.8){const q=pick(["Vad finns det att äta?","Vad kostar en korv? Och en burgare? Och en korv?","Har ni en meny? Eller en känsla?","Finns det sushi?"]);say(c,q);const r=yield*ask(D.sp.n,q,["Korv. Burgare. Det är allt.","Skylten är stulen.","Gissa."],9);pat(-5);if(r>=0){roffe(["Korv. Burgare. Det är allt.","Skylten är stulen.","Gissa."][r]);yield 1.5;yield say(c,["Och om man vill ha något annat?","Av vem? Och varför?","Pannkaka?"][r])*.8}if(c.gone)return}
 else if(!NEM.finns("skylt")&&Math.random()<.5){say(c,pick(["Vad heter det här stället?","Är det här Roffes?","Är det en vagn eller en husvagn?"]));pat(-4);yield 1.6;roffe("Det stod på skylten.");yield 1.4}
 const O=mkOrder(id);say(c,oText(O)+".");const ok=yield*serve(c,O);
 if(c.gone)return;
 if(ok){if(c.tand)yield say(c,c.tand)*.8;else if(D.odd){const w=pick(D.odd),r=yield*ask(D.sp.n,`Här är ${w}. Jämnt.`,["Ta emot. Till museet.","Riktiga pengar, Bengt."],8);if(r===0){S.odd++;S.cash=Math.max(0,S.cash-G.lastPay);S.xp+=15;if(S.odd>=5)ach("bengt");yield say(c,"Behåll växeln.")*.7}else yield say(c,"Du har förändrats.")*.7}
  else yield say(c,pick(["Den är faktiskt god. Tyvärr.","Tack. Vi ses aldrig mer.","Varm. Det hade jag inte räknat med.","Fem av fem. Personalen drar ner det till en.","Mm."]))*.7;
  if(D.rev){rev(1,"Allt var perfekt på plats. 900 ord om varför det inte var det följer nedan.");komm(.4)}else if(Math.random()<.4)rev(pick([1,1,3,5]),pick(["Fantastisk korv. Fruktansvärd service. Återkommer på fredag.","Fick exakt vad jag förtjänade.","Blev utskälld innan jag hann beställa. Effektivt.","Han sa att det var öppet. Det var öppet. Ändå kändes det inte så.","Vägrade diskutera min rätt till gratis senap."]))}
 yield*bye(c)}
function gone(c,k,kvar){c.gone0=1;if(k==="neka"){S.ban[c.id]=S.night;S.neka++;if(S.neka>=3)ach("port");chat("neka",2);if(kvar&&vagOk())return run(vagrar(c))}run(bye(c))}
function*banter(c,q,o,silent){say(c,q);const r=yield*ask(c.sp.n,q,o.map(e=>e[0]),10,c);if(c.gone)return false;
 if(r<0){G.hush=true;yield 1.6;G.hush=false;S.xp+=12;S.tyst++;if(S.tyst>=5)ach("tyst");chat("tyst",2);viral(1);if(silent)yield say(c,silent)*.85;return false}
 const[tx,ton,sv,win]=o[r];roffe(tx);yield Math.min(2.4,1+tx.length*.03);
 if(win){chat("lose",3);pat(-6);S.xp+=2;viral(3);yield say(c,sv)*.9;P.sad=3;return false}
 if(ton==="sark"){S.xp+=9;pat(3);chat("sark",2);viral(2)}else if(ton==="snall"){S.rep+=2;pat(-4);S.xp+=3;if(Math.random()<.5)chat("snall",1)}
 else if(ton==="konf"){pat(6);S.xp+=5;S.rep-=1;komm(.25);viral(2)}else{pat(9);S.rep-=3;komm(.45);viral(3)}
 yield say(c,sv)*.9;
 if(ton==="neka"){rev(1,`${c.sp.n}: ”Jag kommer aldrig tillbaka. När öppnar ni imorgon?”`);gone(c,"neka",1);return true}
 if(ton==="konf"&&Math.random()<.35){say(c,"Då går jag till kebaben.");gone(c);return true}
 return false}
/* ===== MATLAGNING ===== */
const PRIS={korv:35,burgare:65};
function lay(k){if(!P.in)return;const i=G.slots.indexOf(null);if(i<0)return toast("Grillen är full.");if(S.stock[k]<1)return toast(k==="korv"?"Slut på korv. Gå till Grossen.":"Slut på burgare. Gå till Grossen.");S.stock[k]--;G.slots[i]={k,a:0,b:0,f:false};if(S.mk>0&&Math.random()<.5){S.mk--;G.slots[i].hk=1}noise(.35,4200,.12);renderCook()}
function slot(i){const s=G.slots[i];if(!s||!P.in)return;if(!s.f){if(s.a<.35)return toast("För tidigt. Vänta på det gröna.");if(fingrar(s.k))return;s.f=true;s.fl=.45;pact("flip",.55);noise(.3,3800,.14);return}
 /* upp från grillen: till brickan om kunden väntar på just den, annars till varmhållaren */
 const kl=q1(s.b);if(!kl)return toast("Inte klar än. Vänta på det gröna.");if(kl>1||q1(s.a)>1){G.slots[i]=null;toast("Bränd. Den åkte i soporna.");noise(.2,700,.2);return renderCook()}
 if(fingrar(s.k))return;const O=G.order,vill=O&&!O.done&&O.k===s.k&&!G.tray?.it;if(!vill){if(G.warm.length>=WMAX)return toast("Varmhållaren är full.");G.warm.push(s);G.slots[i]=null;pact("flip",.5);tone(260,.06,"triangle",.08);return renderCook()}
 G.tray=Object.assign(G.tray||{bread:false,s:[]},{it:s});G.slots[i]=null;pact("flip",.5);tone(300,.06,"triangle",.08);renderCook()}
const WMAX=8;
/* utan tång (korv) eller stekspade (burgare) går det bara att vända med fingrarna: långsamt och irriterande */
function fingrar(k){if(NEM.finns(NEM.verktyg(k)))return false;if((G.hand||0)>T){toast("Fingrarna är varma. Vänta lite.");return true}G.hand=T+2.4;pat(-2);if(Math.random()<.3)roffe(pick(["Aj. Aj. Aj.","Varm. Ja. Tack.","Med händerna. Som ett djur."]));return false}
/* platser i vagnen: [x, från, till, namn]. Roffe måste stå vid platsen. Klick går dit själv, tangenter kräver att man gått dit */
const ST={klart:[-98,-200,-68,"det färdiga"],brod:[-46,-78,-18,"brödet"],sas:[-8,-38,20,"såserna"],grill:[52,4,200,"grillen"]};
const vid=z=>!z||CK[0]>=ST[z][1]&&CK[0]<=ST[z][2];
function dit(z,f){if(!P.in||G.combo||G.slakt)return;if(vid(z)){P.goal=null;return f()}P.goal={x:ST[z][0],f}}
function har(z,f){if(vid(z))return f();toast(`Gå till ${ST[z][3]} med A och D.`)}
function gavagn(dt){let d=(K.right?1:0)-(K.left?1:0);if(d)P.goal=null;else if(P.goal){const g=P.goal,r=g.x-CK[0];if(Math.abs(r)<4){P.goal=null;g.f()}else d=Math.sign(r)}if(P.lock||G.combo)d=0;const x=cl(CK[0]+d*dt*(K.shift?230:165),-102,96);P.mov=x!==CK[0];CK[0]=x;if(d)P.dir=d;
 const z=Object.keys(ST).filter(vid).join();if(z!==G.zon){G.zon=z;if(!G.sw)renderCook()}if(G.sw&&!vid("sas"))G.sw=false}
/* varmhållaren: färdigt kött */
function take(k){if(!P.in)return;const i=G.warm.findIndex(s=>s.k===k);if(i<0)return toast(k==="korv"?"Ingen färdig korv. Grilla fler.":"Ingen färdig burgare. Grilla fler.");if(G.tray?.it)return toast("Det ligger redan mat på brickan. Servera den eller ta bort den med B.");G.tray=Object.assign(G.tray||{bread:false,s:[]},{it:G.warm.splice(i,1)[0]});pact("grab",.35);tone(300,.06,"triangle",.08);renderCook()}
/* klick direkt på maten i vagnen: färdigt kött */
function klickMat(e){if(!P.in||G.slakt||mode!=="spel"||G.ask||G.combo||G.hell>0||!R3||e.target.closest("button,#order,#klart"))return;const r=$("stage").getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;let bd=Math.max(26,r.height*.045),f=null;const pr=(x,y,z,g)=>{const p=R3.proj(WX+x,y,z),d=Math.hypot(p[0]*r.width-mx,p[1]*r.height-my);if(d<bd){bd=d;f=g}};
 G.warm.forEach((s,i)=>{const l=i>3?1:0;pr(-114.5+(i%4)*11+l*3,102+l*5.4,-34,()=>dit("klart",()=>take(s.k)))});if(f)f()}
/* lägg tillbaka rent kött bland det färdiga, annars i soporna */
function bort(){const t=G.tray;if(!t||!P.in)return;if(t.it&&!t.bread&&!t.s.length&&G.warm.length<WMAX){G.warm.push(t.it);tone(220,.07,"triangle",.08)}G.tray=null;renderCook()}
const passar=(t,O)=>!!t.it&&t.it.k===O.k&&t.bread===O.bread&&t.s.length===O.s.length&&O.s.every(k=>t.s.includes(k));
function addT(k){if(!P.in)return;G.tray=G.tray||{bread:false,s:[]};if(k==="brod"){if(G.tray.bread)return;if(S.stock.brod<1)return toast("Slut på bröd. Gå till Grossen.");S.stock.brod--;G.tray.bread=true;pact("grab",.35)}else{if(G.tray.s.includes(k))return;if(!NEM.finns(k)&&k!=="stark")return toast(`${k==="senap"?"Senapen":"Ketchupen"} är stulen. Hämta den eller köp ny hos Grossen.`);if(k==="ketchup"){if(G.ket<=0)return toast("Flaskan är tom. Håll in för att byta.");G.ket--}G.tray.s.push(k);noise(.12,900,.12);pact("grab",.35)}tone(240,.05,"triangle",.07);renderCook()}
const q1=v=>v<.75?0:v<=1.4?1:2;
function give(){const O=G.order;const t=G.tray;if(!P.in||!t)return;if(!O)return toast("Ingen har beställt än.");if(!t.it)return toast("Det ligger ingen mat på brickan.");
 const mat=(t.it.k==="korv"?"dog":"burger")+(t.bread?"":"N");pact("serve",.9,mat);const c=O.c,fel=t.it.k!==O.k?`Det här är ${t.it.k==="korv"?"en korv":"en hamburgare"}.`:t.bread!==O.bread?(O.bread?"Var är brödet?":"Jag sa utan bröd."):O.s.some(k=>!t.s.includes(k))?`Var är ${O.s.filter(k=>!t.s.includes(k)).map(k=>k==="stark"?"den starka såsen":k==="senap"?"senapen":"ketchupen")[0]}?`:t.s.some(k=>!O.s.includes(k))?"Jag bad inte om den såsen.":null;
 const a=q1(t.it.a),b=q1(t.it.f?t.it.b:0);G.tray=null;
 if(fel){say(c,fel);G.wN++;P.sad=2.4;pat(-7);chat("lose",1);O.wrong++;O.t-=15;if(O.wrong>2){say(c,"Det räcker så.");O.done="fel";rev(1,"Beställde en sak. Fick tre andra.");gone(c)}renderCook();return}
 let p=Math.max(5,PRIS[O.k]+(O.bread?5:0)-(O.rab||0));
 if(!a||!b){say(c,"Den är rå i mitten. Jag är inte i Frankrike.");komm(.5);p=p/2|0;head("Kund hittade puls i korv")}else if(a>1||b>1){say(c,"Den är svart. Men jag är hungrig.");chat("brand",2);p=p/2|0;G.heat=Math.min(100,(G.heat||0)+8)}else{S.xp+=6;const tip=pick([0,0,5,10]);p+=tip;pat(1);S.rep++;P.glad=2;G.heat=Math.min(100,(G.heat||0)+20);if(G.heat>=100)toast("Hettan är på max. Gasmasken åker snart på.")}
 if(t.it.hk){if(Math.random()<.6){c.tand="Vad är det i den här? Den är fantastisk.";p+=20;S.rep++;chat("snall",1)}else{c.tand="Det ligger en tand i min korv.";S.rep-=5;komm(.8);P.sad=3;rev(1,"Hittade en tand. Den hade en lagning. Senapen var bra.");head("Tand hittad i korv. Tandläkare söker ägaren.");chat("lose",2)}}
 if(!O.free){S.cash+=p;kassa();setTimeout(()=>pact("pay",.9),800)}G.lastPay=p;S.served++;G.sN++;ach("forsta");c.item=mat;c.arm="hold";O.left--;if(O.left<1)O.done="ok";renderCook()}
function hatch(){if(!P.in||G.slakt||G.lag)return;if(!G.open&&G.over)return;G.open=!G.open;noise(.25,500,.4);tone(G.open?180:120,.15,"square",.05);if(G.open){ach("oppna");if(G.mis.startsWith("Gå till"))G.mis="Ta hand om kön. Det är inte svårt. Det är bara folk."}renderCook()}
function coffee(){if(!P.in||G.cups<1||G.pat>96)return;if(!NEM.finns("kaffe"))return toast("Koppen är stulen. Inget kaffe utan kopp.");G.cups--;pat(S.up.kaffe?38:26);P.drink=2.2;tone(200,.3,"sine",.08,140);renderCook()}
/* ===== UTBROTT ===== */
/* Tålamodet är slut (auto=1) eller spelaren trycker F under 35: Roffe försöker lugna sig. Tre andetag i fältet innan ilskan (C.r) når 1.
   Klarar han det inte börjar det koka (kokar): några sekunder att nå vattentunnan. Annars helldog() */
const KOK=4.8,ANDAS=["Andas in.","Andas ut.","Det är bara korv."],MISS=["Alltså… fan.","Nej. Nej. Nej.","Det går inte!"];
function rage(auto){const c=G.queue[0];if(G.smack||G.lag||G.hell>0||G.slakt||G.combo||G.kok||P.beast>0||P.lock||!P.in||G.pat>35||G.ask||!c||!at(c))return;P.goal=null;G.sw=false;G.combo={x:0,d:1,hit:0,z:rnd(.25,.65),w:auto?.15:.18,sp:1,r:auto?.4:.2,t:0,c,L:0};roffe(auto?"Jag är lugn. JAG ÄR LUGN.":"Lugn nu. Lugn.");toast("Lugna dig: tryck F när strecket är i fältet, tre gånger, innan ilskan är full.");chat("kombo",4);renderCook()}
/* fingret: n=1 en hand, n=2 båda. Gesten går alltid. Tålamod ges bara första gången per kund och avtar under kvällen, annars brister han aldrig */
const FS=["Oj. Tydligt.","Var det till mig?","Har du fler?","Min terapeut sa att det här skulle hända.","Trevlig kväll själv.","Det där är inte ens på menyn."],FS2=["Båda? Vad gjorde jag?","Stereo. Fint.","Nu känner jag mig sedd."];
function finger(n){if(mode!=="spel"||P.lock||P.gomd||G.kl||P.fall>0||last())return;P.fuck=1.5;P.fuckN=n;P.glad=P.sad=0;tone(n>1?150:190,.18,"square",.08,n>1?70:110);if(P.fuckCd>0)return;
 const c=P.in?(G.open&&G.queue[0]&&at(G.queue[0])?G.queue[0]:null):G.actors.filter(a=>!a.gone&&Math.hypot(a.x-P.x,(a.y-P.y)*2)<300).sort((a,b)=>dist(a.x,P.x)-dist(b.x,P.x))[0];
 if(!c)return;P.fuckCd=7;ach("finger");if(n>1)ach("finger2");if(P.in&&!c.fing){pat((n>1?10:6)*Math.pow(.8,G.fn||0));G.fn=(G.fn||0)+1}S.rep-=n;S.xp+=2*n;if(Math.random()<.3)komm(.1*n);viral(n);chat(n>1?"finger2":"finger",1+n);c.fing=(c.fing||0)+n;
 run((function*(){yield .8;if(c.gone)return;const fri=!G.ask&&!G.combo&&!(c.sayT>0);
  if(TY[c.id]&&c.fing>=4&&!G.ask&&!G.combo&&G.queue.includes(c)){say(c,"Nu går jag till kebaben.");rev(1,"Fick fingret. Flera gånger. Korven såg god ut.");gone(c);return}
  if(!c.item2&&Math.random()<.4){const f=c.arm2;c.arm2="fuck";if(fri)say(c,"Detsamma.");yield 1.8;c.arm2=f}else if(fri)say(c,pick(n>1?FS2:FS))})())}
function strike(){const C=G.combo;if(!C||C.L)return;
 if(C.x>C.z&&C.x<C.z+C.w){C.hit++;C.r=Math.max(0,C.r-.1);roffe(ANDAS[C.hit-1]);tone(C.hit*60+200,.5,"sine",.12,C.hit*60+150);noise(.5,500,.1);if(C.hit>2){C.L=1;return run(lugnad(C))}C.z=rnd(.1,.75);C.w-=.025;C.sp+=.2}
 else{C.r+=.25;roffe(pick(MISS));tone(110,.3,"sawtooth",.15,60);G.shake=7;chat("kombo",1)}}
function komboTick(dt){const C=G.combo;if(!C||C.L)return;C.t+=dt;C.r+=dt*.085;C.x+=C.d*dt*.75*C.sp;if(C.x>1){C.x=1;C.d=-1}if(C.x<0){C.x=0;C.d=1}if(C.hit>1)C.z=cl(C.z+Math.sin(C.t*2.3)*dt*.13,.04,.96-C.w);if(C.r>=1){C.r=1;C.L=1;run(kokar(C.c))}}
function*lugnad(C){yield .7;G.combo=null;renderCook();ach("kombo");S.xp+=45;S.rep++;pat(45);P.glad=2;chat("snall",2);yield .5;roffe("Så. Nästa.");if(!C.c.gone&&!G.ask)say(C.c,pick(["Mår du bra?","Ska jag komma tillbaka?","Var det min tur?"]))}
/* det kokar: ut ur vagnen och ner med huvudet i tunnan innan k.t är noll */
function*kokar(c){yield .5;G.combo=null;const k=G.kok={t:KOK,c,ok:0},mal=G.mis;G.pat=0;G.mis="Stoppa huvudet i vattentunnan";toast("Det kokar! Ut (E), spring (Shift) till vattentunnan och stoppa ner huvudet.");roffe("Vatten. VATTEN!");G.shake=9;noise(1,2600,.2);chat("kombo",4);renderCook();
 yield()=>k.ok||k.t<=0||G.over||G.lag;if(G.mis==="Stoppa huvudet i vattentunnan")G.mis=mal;if(!k.ok){G.kok=null;if(!G.over&&!G.lag)yield*helldog();return}
 yield()=>!G.dopp;G.kok=null;P.lock=false;pat(55);S.xp+=20;roffe(pick(["Aaah. Lagom.","Det smakar cykel.","Nu är jag lugn. Och blöt."]));chat("snall",2)}
function doppa(){const k=G.kok;if(!k||k.ok)return;k.ok=1;P.lock=true;P.mov=false;P.x=WX+TUNNA.X-37;P.y=412+(TUNNA.Z+32)/KZ;G.dopp={t:0,d:2.8,n:0}}
function doppTick(dt){const k=G.kok,D=G.dopp;if(k&&!k.ok){k.t-=dt;if((k.t*3|0)!==k.n){k.n=k.t*3|0;tone(k.n%2?70:90,.09,"sine",.2)}}if(!D)return;D.t+=dt;if(!D.n&&D.t>.45){D.n=1;noise(.6,900,.5);noise(1.6,4200,.28,.1);G.shake=4}if((D.t*7|0)!==D.b&&D.t>.6&&D.t<2.1){D.b=D.t*7|0;tone(rnd(180,420),.07,"sine",.1,rnd(420,700))}if(D.t>=D.d)G.dopp=null}
/* han hann inte: hunden tar över, tar sig till vagnen och ger sig på kunden */
function*helldog(){P.beast=20;P.fuck=P.sad=P.glad=0;P.item=null;if(P.gomd)P.gomd=null;viral(14);komm(.5);chat("sark",6);head("Korvgubben tappar det över ingenting. Igen.");yield 1;
 if(!P.in){P.lock=true;P.led={x:WX+190,y:440,v:430};yield()=>!P.led;P.lock=false;P.in=true;P.x=WX+18;P.dir=-1;renderCook()}
 pat(60);if(G.lag||G.over){P.beast=Math.min(P.beast,1);return}if(!G.open)hatch();yield .3;const c=G.queue[0];if(c&&TY[c.id]&&at(c)&&!c.gone){if(G.ask)G.ask.res=-1;yield*tarKund(c)}else{roffe("GRRRAAAH!");G.shake=12;P.beast=Math.min(P.beast,3)}}
/* ===== GASMASKEN: hettan är full, masken på, 16 takter i 168 BPM, hela gatan dansar ===== */
const BPM=168,HI=1.7,HL=64*60/BPM,RIFF=[0,0,-1,0,3,-1,0,0,-1,0,5,-1,6,5,3,-1],LEAD=[12,-1,15,-1,17,-1,15,12,-1,10,12,-1,18,17,15,-1],SCL=[0,3,5,7,10,12,15,17,19,22,24,27];
const beat=()=>Math.max(0,G.hT*BPM/60);
const hellOk=()=>G.heat>=100&&!(G.hell>0)&&P.in&&G.open&&!G.closing&&!G.over&&!G.ask&&!G.combo&&!G.kok&&!G.meter&&!G.hush&&!G.hold&&!G.ring&&!P.lock&&P.beast<=0;
function startHell(){G.hell=HI+HL;G.hT=-HI;G.hS=G.hK=G.hN=G.hQ=0;G.fly=[];G.shake=16;P.act=null;P.actT=P.drink=0;P.phone=false;ach("mask");roffe("Håll i korven.");chat("mask",3);
 tone(70,HI,"sawtooth",.2,440);noise(HI,900,.3);tone(220,HI,"square",.05,880);
 const ids=Object.keys(TY).filter(k=>k!=="goran"&&!G.actors.some(a=>a.id===k)).sort(()=>Math.random()-.5);
 /* alla på gatan springer fram, resten fylls på utifrån. De som bodde på gatan går vidare själva efteråt */
 const plats=(a,i)=>{a.sd=Math.max(250,dist(a.x,WX)/3.2);a.tx=WX-250+(i%5)*105+rnd(-14,14);a.ty=i<5?500:548;a.gone=false;return a},gata=G.actors.filter(a=>a.amb&&TY[a.id]&&!a.gone).slice(0,8);gata.forEach(a=>{if(dist(a.x,WX)>600)a.x=WX+(a.x>WX?1:-1)*600});gata.forEach(plats);
 G.crew=ids.slice(0,10-gata.length).map((id,i)=>plats(act(id,WX+(i%2?1:-1)*rnd(480,560),rnd(450,560),{amb:1}),i+gata.length));
 renderCook()}
function hellHit(){if(!(G.hell>0)||G.hT<0||mode!=="spel"||G.hQ>0)return;G.hQ=.07;const O=G.order;let k=5,to=pick(G.actors.filter(a=>!a.gone&&dist(a.x,WX)<330))||P,it=Math.random()<.65?"dog":"burger";
 if(O&&!O.done&&!O.c.gone){k=(PRIS[O.k]+(O.bread?5:0))*3*O.left;O.left=0;O.done="ok";to=O.c;it=(O.k==="korv"?"dog":"burger")+(O.bread?"":"N");G.lastPay=k;S.served++;G.sN++;S.rep++;ach("forsta");kassa()}else if(G.hK>=300)k=0;
 S.cash+=k;G.hK+=k;G.hN++;G.shake=Math.max(G.shake||0,4);G.fly.push({t:0,a:to,it,r:rnd(-9,9),x:rnd(-30,30)});if(G.fly.length>16)G.fly.shift();
 tone(330*Math.pow(2,SCL[G.hN%12]/12),.12,"triangle",.12);noise(.05,3000,.05)}
function hellTick(dt){G.hT+=dt;G.hell-=dt;G.hQ-=dt;G.view+=dt*420;if(!G.hush&&(G.hT*1.4|0)!==((G.hT-dt)*1.4|0)&&G.hT>0)chat("mask",1);
 for(const f of G.fly)f.t+=dt/.65;G.fly=G.fly.filter(f=>{if(f.t<1)return true;if(f.a!==P&&!f.a.item&&!f.a.gone){f.a.item=f.it}return false});if(G.hell<=0)endHell()}
function endHell(){G.hell=0;G.heat=0;G.fly=[];G.shake=6;tone(300,.9,"sawtooth",.12,40);noise(.6,500,.2);S.follow+=25;S.xp+=30;chat("mask",2);
 for(const a of G.crew){a.sd=90;run(bye(a))}G.crew=[];head(pick(["Dans utbröt vid korvvagn. Polisen tog en sväng.","Korvgubbe i gasmask: ”Vilken dans?”","Grannar klagade på musiken. Sedan kom de ner."]));toast(`Gasmasken av. ${G.hN} korvkast, ${G.hK} kr.`);renderCook();
 run((function*(){yield 1.2;roffe(pick(["Det där hände inte.","Nästa.","Ingen filmade, va?"]))})())}
function hellMusic(){const len=60/BPM/4;while(G.hS*len<G.hT+.12&&G.hS<256){const at=Math.max(0,G.hS*len-G.hT),s=G.hS%16,bar=G.hS>>4,br=bar===7||bar===15;
  if(s%4===0||(bar>3&&!br&&s%16===14))tone(135,.15,"sine",.34,38,at);if(s%8===4||(br&&s%2===0))noise(.13,1800,.2,at);if(s%2===0)noise(.03,8000,s%4===2?.09:.05,at);
  const n=RIFF[s];if(n>=0){const f=55*Math.pow(2,n/12);tone(f,len*1.6,"sawtooth",.12,undefined,at);tone(f*1.5,len*1.4,"sawtooth",.055,undefined,at)}
  if(bar%8>3&&LEAD[s]>=0)tone(220*Math.pow(2,LEAD[s]/12),len*1.5,"square",.035,undefined,at);G.hS++}}
/* ===== BÖRJE ===== */
/* Börje kommer tomhänt, ställer sig i kön och köper en hamburgare till kunden som Roffe vägrar servera och som vägrar gå */
function borje(x=WX+720){S.met.borje=1;ach("borje");chat("borje",3);return act("borje",x,440,{dir:-1,st:"IDLE",sd:95})}
const vagOk=()=>!G.hold&&!G.closing&&P.in&&G.open&&(G.bN||0)<1&&G.time<25*60+20&&Math.random()<.4;
function*vagrar(k,s){G.hold++;G.bN=(G.bN||0)+1;const i=G.queue.indexOf(k);if(i>=0)G.queue.splice(i,1);k.tx=WX+28;k.ty=464;k.sd=60;k.dir=-1;yield say(k,s||pick(["Jag går ingenstans.","Jag står kvar tills jag får mat.","Då väntar jag. Jag har hela natten."]));yield .8;roffe(pick(["Du får ingen mat. Gå hem.","Nej. Fortfarande nej.","Stå där då."]));yield 2.4;say(k,"Jag står här.");chat("lose",2);yield 2;
 yield*engang("borje",borjeFilm,1);const b=borje();put(b);yield front(b);if(!b.gone){roffe("Börje. Vad ska du ha?");yield 2;say(b,"En hamburgare.");const r=yield*ask("Börje","En hamburgare.",["Till dig?","Inte till den där, hoppas jag.","Visst."],8);if(r>=0)roffe(["Till dig?","Inte till den där, hoppas jag.","Visst."][r]);yield 1.6;yield say(b,r===0?"Nä.":r===1?"Jo.":"Bra.");
  const ok=yield*serve(b,{k:"burgare",bread:true,s:[],n:1},{t:130});const j=G.queue.indexOf(b);if(j>=0)G.queue.splice(j,1);
  if(ok&&!b.gone){b.item="burger";b.arm="hold";yield 1;yield*diplomacy(b,k);head(pick(["Kund vägrade gå. Börje köpte ut kunden för 70 kronor.","Man köper hamburgare åt främling. Forskare söker förklaring."]));run(bye(k,-1));yield 2;roffe(pick(["Nu kommer alla vägra gå.","Du vet att det där lär dem fel sak?","Du betalade för det där."]));yield 2.6;yield say(b,"Jaha.")}else{yield say(k,"Inte ens han fick mat. Jag går.");run(bye(k,-1))}
  if(!b.gone)run(bye(b,1))}else run(bye(k,-1));G.hold--}
const BL=["Här.","Ta den.","Den är varm.","MEN TA BURGAREN DÅ.","TA! BURGAREN! NU!","DEN BLIR JU KAAALL!"];
function*diplomacy(b,t,o={}){b.st="OBSERVING_CONFLICT";yield 1.4;b.st="APPROACHING";yield*go(b,t.x+78,Math.max(t.y,440),70);b.dir=-1;yield .7;b.st="OFFERING_BURGER";b.arm="offer";G.hush=true;yield 2.4;const max=o.max||6;let lv=0,asked=false;
 while(lv<max){lv++;b.st=lv<3?"REPEATING_OFFER":lv<6?"ESCALATING_VOICE":"MAXIMUM_INTENSITY";G.meter={a:b,lv};const d=say(b,BL[lv-1],{lv});if(lv===6){G.shake=12;ach("max");chat("max",4);viral(12)}else chat(lv<3?"offer":"vol",2);yield d*.7;b.st="WAITING_FOR_RESPONSE";yield lv<3?2.2:1.2;
  if(t.gone)break;
  if(lv===2&&!asked){asked=true;const r=yield*ask("Situationen","Han håller fortfarande fram den.",o.opts||["Han bjuder dig. Gratis.","Börje. Andas.","Rikta kameran."],6);if(r===0){roffe("Han bjuder dig. Gratis.");yield 1.8;yield say(t,o.no||"Jag vill ju köpa den.")*.9}else if(r===1){roffe("Börje. Andas.");yield 1.8;b.nod=3;yield .5;b.nod=0;yield 1.2;lv=1}else if(r===2){viral(15);chat("cross",3);roffe("Alla ser det här nu.")}else{S.xp+=20;chat("tyst",2)}}}
 yield .8;G.meter=null;
 if(o.refuse){yield say(t,o.refuse);yield 1.3;yield say(b,"Nä.")}else{b.item=null;t.item="burger";t.arm="hold";b.st="BURGER_ACCEPTED";ach("fred");yield say(t,"…Tack.");chat("fred",4);S.xp+=15}
 G.hush=false;b.arm=b.item?"hold":"down";b.st="RETURN_TO_IDLE";b.dir=1}
/* ===== HÄNDELSER ===== */
const EV={
*borje1(){const k=enter("krister");put(k);G.hold++;yield front(k);if(k.gone){G.hold--;return}
 yield say(k,"Sju minuter har jag stått här. Och du ska kalla dig näringsidkare?");const r=yield*ask("Krister","Finns det nån vuxen jag kan prata med?",["Du får ingen mat.","Vuxna äter hemma vid den här tiden.","Det vill jag också."],9);roffe(r===1?"Vuxna äter hemma vid den här tiden. Du får ingen mat.":r===2?"Det vill jag också. Ingen mat till dig.":"Du får ingen mat.");pat(5);chat("sark",3);yield 2.6;
 yield*vagrar(k,"Det här är ett övergrepp! Jag står kvar tills jag får äta!");G.hold--},
*ko(){const a=enter("viktor"),k=enter("jurist");put(a,k);G.hold++;yield front(a);if(a.gone){G.hold--;return}k.tx=a.x-58;yield say(a,"Jag stod först.");yield say(k,"Enligt kölagen gjorde jag det.");const o=["Jag stod först.","Den som är tyst längst får mat.","Båda går hem."],r=yield*ask("Kön","Vem stod först?",o,9);
 if(r===1){roffe(o[1]);S.xp+=15;G.hush=true;yield 4.5;G.hush=false;yield say(a,"Vann jag?");roffe("Nej.")}else if(r===0){roffe(o[0]);S.xp+=10;viral(3);yield 2;yield say(k,"Det går inte att överklaga.")}else{if(r===2)roffe(o[2]);yield 1.6;yield say(a,"Jag är inte ens hungrig. Det är principen.")}
 yield 1;head("Kötvist löst genom att alla gick hem");for(const x of[a,k])run(bye(x));G.hold--},
*kalle(){const k=enter("kalle");put(k);yield front(k);if(k.gone)return;say(k,"En kokt med bröd?");const o=["Vi har grillad.","Hur länge har du stått där?"],r=yield*ask("Kokt-Kalle","En kokt med bröd?",o,8);if(r>=0){roffe(o[r]);yield 1.8}yield say(k,r===1?"Sen kapitel tre. Grillad går bra.":"Grillad går bra.");const ok=yield*serve(k,{k:"korv",bread:true,s:[],n:1},{t:110});if(k.gone)return;if(ok)yield say(k,"Äntligen.");yield*bye(k)},
*ket(){if(!NEM.finns("ketchup"))return;const k=enter("ketch");put(k);yield front(k);if(k.gone)return;G.ketEv={k,n:0,q:["Är det samma ketchup som förra året?","Ska den låta så?","Min syster har en annan sort. Vill du se en bild?"]};G.ket=0;renderCook();say(k,"Finns det ketchup?");yield*ask("Ketchuptanten","Finns det ketchup?",["Ja.","Det är frågan.","Den håller på att ta slut just nu."],8);roffe("Den är slut. Jag byter flaska.");G.mis="Byt ketchupflaska. Hon kommer att prata.";const e=G.ketEv;yield()=>e.ok||G.ket>0||k.gone;G.ketEv=null;G.mis="Ta hand om kön.";if(!k.gone){ach("ket");S.xp+=25;yield 1;G.hush=true;yield 1.6;yield say(k,"Jag skulle egentligen ha senap.");G.hush=false;chat("sark",5);pat(-15);head("Ketchupfrågor hanteras nu av extern konsult");const ok=yield*serve(k,{k:"korv",bread:true,s:["senap"],n:1},{t:100});if(ok)yield say(k,"Vad trevligt. Finns det servetter?")}yield*bye(k)},
*kent(){yield*engang("kent",kentFilm);const k=act("kent",WX+700,440);chat("kom",4);G.hold++;yield*go(k,WX+128,438);k.dir=-1;k.arm="hold";yield()=>P.in;yield say(k,"God kväll. Inspektion. Du skulle ha fått ett mejl om att vi inte mejlar.");let fel=0;
 const R=[["Jag behöver blankett 7B, som intygar att du inte behöver 7A.",["Här är 7A.","Här är 7B.","Här är ett kvitto på två hamburgare."],1],["7B gäller bara tillsammans med 7A.",["Då hämtar jag 7A.","Du sa nyss att 7B betyder att jag slipper 7A.","Kan jag få båda på en?"],1],["Öppettiderna ska vara synliga. Men skylten får inte vara uppsatt.",["Den ligger på disken. Synlig. Inte uppsatt.","Jag tar ner den.","Jag sätter upp en till."],0]];
 for(let i=0;i<3;i++){say(k,R[i][0]);const r=yield*ask("Kommun-Kent",R[i][0],R[i][1],14);if(r===R[i][2]){roffe(R[i][1][r]);yield 2;yield say(k,["Det var… rätt.","Det står i en annan bilaga. Som motsäger sig själv. Jag noterar det.","Juridiskt sett ligger den ner."][i]);S.xp+=15}else{fel++;if(r>=0)roffe(R[i][1][r]);yield 1.8;yield say(k,r<0?"Tystnad räknas som ofullständig komplettering.":"Då behöver du komplettera kompletteringen.");komm(.5);pat(-9)}}
 if(S.mk>0||G.warm.some(b=>b.hk)){fel++;yield say(k,"Den här korven har en tatuering. Det måste stå i innehållsförteckningen.");komm(.4)}
 if(fel<2){yield say(k,"Allt verkar vara i ordning. Det kommer vi att utreda.");S.komm=Math.max(0,S.komm-2);ach("kent");toast("Kommunen backar ett steg")}else{const a=120;S.cash=Math.max(0,S.cash-a);yield say(k,`Avgift, ${a} kronor. Plus avgiften för avgiften, som är noll.`);toast(`Avgift: −${a} kr`)}G.hold--;yield*bye(k,1)},
*tel(){if(!NEM.finns("mobil"))return;if(S.up.svar){line("Telefonsvararen",pick(CALLS)[0]+" *pip*",1);viral(2);return}G.ring=1;chat("tel",2);const r=yield*ask("Telefonen","Den ringer.",["Svara","Lägg på","Låt den ringa"],8);G.ring=0;if(r===0){const C=pick(CALLS);P.phone=1;const v=yield*ask("Telefonen",C[0],C[1],9);if(v>=0){roffe(C[1][v]);S.xp+=10;pat(-3);yield 1.8;yield*ask("Telefonen",C[2][v],["Lägg på"],4);chat("sark",2);viral(3)}else{S.xp+=10;chat("tyst",2)}P.phone=0}else if(r===1){pat(-2);noise(.08,300,.3)}else{pat(-9);chat("tel",1)}},
*satan(){yield*engang("satan",satanFilm);const s=enter("satan");s.sd=60;G.queue.push(s);G.tint=1;chat("vem är det där",1);chat("är det fler som luktar svavel",1);yield 3;roffe("Ställ dig sist.");yield 2;say(s,"Jag har väntat i sextusen år.");yield front(s);if(!s.gone){yield*banter(s,"Er korv var inte stark nog.",[["Du är inte min målgrupp.","sark","Jag är allas målgrupp."],["Vill du prata med ansvarig?","sark","Han och jag pratar inte."],["Vad saknades?","snall","Lidande. Och lite mer senap."]],"Du säger inget. Jag känner igen mig.");const ok=yield*serve(s,{k:"korv",bread:true,s:["senap","stark"],n:1},{t:120});if(ok){ach("satan");S.cash+=666;yield say(s,"…Hett. Har du mjölk?");head("Stamkund från underjorden ger fyra av fem");S.xp+=60}}G.tint=0;yield*bye(s,1)},
};
function*regular(id){yield*cust(id)}
function timeline(n){const h=(a,b)=>a*60+b;if(n===1)return[[h(22,20),"borje1"],[h(23,0),"ket"],[h(23,30),"kent"],[h(24,2),"ko"],[h(24,48),"kalle"]];
 const pool=["borje1","ko","kalle","ket","goran"].concat(n>2?["satan"]:[],Math.random()<.2?["tel"]:[],S.komm>=1.5||n%2?["kent"]:[]);pool.sort(()=>Math.random()-.5);if(n===2){pool.splice(pool.indexOf("borje1"),1);pool.unshift("borje1")}if(n===3){pool.splice(pool.indexOf("borje1"),1);pool.splice(1,0,"borje1")}return pool.slice(0,6).map((e,i)=>[h(21,24)+i*39,e])}
function*closing(){G.closing=true;G.mis="Klockan är två. Stäng luckan.";const s=enter("stefan");chat("stang",3);G.queue.push(s);s.tx=WX-75;for(const c of[...G.queue])if(c!==s&&!G.order)run(bye(c));yield()=>at(s)||!G.open;
 const L=[["Är det stängt?",["Nej, jag låser för att släppa in dig.","Ja."],"Så en snabb?"],["Men du står ju där?",["Det är en kartongfigur.","Jag bor här."],"Den rör sig."],["Grillen är väl fortfarande varm?",["Det är jag också. Du får inte äta mig.","Den kallnar när den ser dig."],"Jag ska bara ha en kokt."],["Jag känner ägaren.",["Det är jag som är ägaren.","Vad trevligt. Hälsa honom."],"Då känner vi varandra."]];let i=0;
 yield 1;while(i<4){say(s,L[i][0]);const r=yield*ask("Stefan",L[i][0],L[i][1],8);if(r>=0){roffe(L[i][1][r]);S.xp+=8;yield 1.8;yield say(s,L[i][2])*.9}else{S.xp+=10;yield 1}i++;if(!G.open&&i>=2)break}
 if(G.open){G.mis="Stäng luckan nu. Den gröna knappen. Du klarar det.";say(s,"Är det stängt nu då?");yield()=>!G.open;}
 yield 1.2;G.hush=true;yield 1.6;noise(.08,300,.5);yield .3;noise(.08,300,.5);yield say(s,"Öppnar ni imorgon?");ach("stang");yield 1.5;run(bye(s,-1));yield 2;
 G.hush=false;G.over=true;yield 1;endNight()}
function ambient(){const ids=Object.keys(TY).filter(k=>k!=="goran").sort(()=>Math.random()-.5);for(let i=0;i<7;i++){const id=ids[i],a=act(id,rnd(60,W-60),pick([424,rnd(480,window.THREE?590:520)]),{amb:true});run((function*(){while(1){yield rnd(1,9);let x=rnd(60,W-60);if(dist(x,WX)<230)x+=500;yield*go(a,cl(x,40,W-40),a.ty,rnd(40,75));if(dist(a.x,P.x)<330&&Math.random()<.4)say(a,pick(["Var bor jag?","Taxin sa fem minuter. För en timme sen.","Vi går inte dit. Han är arg.","Är det där han från internet?","Jag har en jacka nånstans.","Hon svarade med en tumme."]),{d:3})}})())}}
/* ===== STAD ===== */
const PL=[{x:WX+60,r:215,n:"Gå in i vagnen",f(){P.in=true;P.x=WX+18;P.dir=-1;CK[0]=52;P.goal=null;renderCook()}},{x:1855,r:80,n:"Handla hos Grossen",f:shopG},{x:2065,r:50,n:"Läs anslagstavlan",f(){sheet(`<h2>Anslagstavlan</h2><p>En handritad hamburgare. Under den står det:</p><p>”Pågående ärende. Handläggningstid 6–8 veckor.”</p><p>Ingen förklaring ges.</p>${KT[S.komm|0]?`<p>Din status: ${KT[S.komm|0]}.</p>`:""}`,1)}},{x:775,r:70,n:"Gå in på Nätkaféet",f:tele},{x:155,r:80,n:"Köp öl utan alkohol, 20 kr",f(){if(S.cash<20)return toast("Du har inte råd.");S.cash-=20;pat(20);toast("Det hjälpte lite.")}},{x:1595,r:80,n:"Spionera på kebaben",f(){toast(pick(["De har fyra kunder. Alla är nöjda. Äckligt.","De har en skylt som folk läser. Hur?","Någon sa tack där inne."]));pat(-4)}}];
function near(){if(P.in||G.slakt||G.dopp||last())return null;if(G.kok&&!G.kok.ok&&Math.hypot(P.x-WX-TUNNA.X,Z0(P.y)-TUNNA.Z)<78)return{n:"Stoppa huvudet i tunnan",f:doppa};const q0=NEM.nara();if(q0!==undefined)return q0;const q=nara();if(q!==undefined)return q;const c=G.cans.find(c=>Math.hypot(c.x-P.x,c.y-P.y)<34);if(c)return{n:"Plocka upp burken",f(){G.cans.splice(G.cans.indexOf(c),1);S.cash+=2;S.cans++;tone(900,.08,"square",.05);tone(1300,.1,"square",.04,undefined,.06);if(S.cans>=10)ach("pant");toast("Pant: +2 kr")}};
 return P.y<510&&PL.find(p=>dist(p.x,P.x)<p.r)||null}
function shopG(){const it=[["korv",5,60],["burgare",4,110],["brod",8,30]],nm={korv:"5 korvar",burgare:"4 burgare",brod:"8 bröd"};const dr=()=>{sheet(`<h2>Grossen</h2><p>Du har ${S.cash} kr. ”Betala, bär, gå.”</p>`+it.map((e,i)=>`<div class="kop"><span>${nm[e[0]]} (du har ${S.stock[e[0]]})</span><button data-i="${i}" ${S.cash<e[2]?"disabled":""}>${e[2]} kr</button></div>`).join("")+NEM.kop().map(e=>`<div class="kop"><span>Ny: ${e.n} (den gamla är stulen)</span><button data-s="${e.k}" ${S.cash<e.p?"disabled":""}>${e.p} kr</button></div>`).join(""),1);$("ark").querySelectorAll("[data-s]").forEach(b=>b.onclick=()=>{S.cash-=NEM.SAK[b.dataset.s].p;NEM.ersatt(b.dataset.s);if(b.dataset.s==="ketchup")G.ket=S.up.flaska?16:8;kassa();dr()});$("ark").querySelectorAll("[data-i]").forEach(b=>b.onclick=()=>{const e=it[b.dataset.i];S.cash-=e[2];S.stock[e[0]]+=e[1];kassa();dr()})};dr()}
function tele0(){NEM.finns("mobil")?tele():toast("Telefonen är stulen. Nätkaféet har datorer.")}
function tele(){const a=Object.entries(ACH);sheet(`<h2>Telefon</h2><p>Kväll ${S.night}. ${S.follow} följare. Rykte ${S.rep>0?"+":""}${S.rep}. ${KT[S.komm|0]||"Kommunen vet inte att du finns"}.</p><h3>Rubriker ikväll</h3><ul>${G.heads.map(h=>`<li>${h}</li>`).join("")||"<li>Inga än. Kvällen är ung.</li>"}</ul><h3>Portade</h3><p>${Object.keys(S.ban).map(k=>TY[k]?.sp.n).filter(Boolean).join(", ")||"Ingen. Än."}</p><h3>Prestationer, ${Object.keys(S.ach).filter(k=>ACH[k]).length} av ${a.length}</h3><ul class="tva">${a.map(([k,v])=>`<li class="${S.ach[k]?"":"last"}"><b>${v[0]}</b><br>${v[1]}</li>`).join("")}</ul>`,1)}
/* ===== MENYER ===== */
let back=null;
function sheet(h,close){if(mode==="spel")mode="paus";$("ark").innerHTML=h+(close?'<p style="margin-top:20px"><button class="stor" id="cl">Stäng</button></p>':"");$("sheet").hidden=false;$("sheet").scrollTop=0;if(close){$("cl").onclick=unsheet;$("cl").focus({preventScroll:true})}}
function unsheet(){if(!$("cl"))return;$("sheet").hidden=true;$("ark").innerHTML="";if(mode==="paus")mode="spel";back&&back();back=null}
function paus(){sheet(`<h2>Paus</h2><div class="kop"><label for="vol">Volym</label><input id="vol" type="range" min="0" max="1" step=".05" value="${S.vol}"></div><div class="kop"><span>Börja om kvällen från början</span><button id="omk">Börja om</button></div><div class="kop"><span>Gå till huvudmenyn. Spelet sparas mellan kvällar, så den här kvällen går förlorad.</span><button id="hem">Avsluta</button></div><div class="kop"><span>Testa figurer, händelser och scener direkt (tangenten ')</span><button id="tst">Testmeny</button></div>
<h3>Gasmasken (hell mode)</h3><p><b>Hettan är ${Math.round(G.heat||0)} av 100.</b> Varje rätt beställning som är lagom grillad ger 20, en bränd ger 8. Fem bra serveringar räcker alltså. På 100 åker masken på så fort du står i vagnen med luckan öppen och ingen väntar på svar. Tryck då på vilka knappar som helst: allt du kastar ger pengar.</p>
<h3>Helveteshunden</h3><p><b>Tålamodet är ${Math.round(G.pat)} av 100.</b> Tar det slut försöker Roffe lugna sig. Tryck F när strecket är i fältet, tre gånger, innan ilskan är full. Du kan börja i förväg med F när tålamodet är under 35, då är det lite lättare. Går det inte börjar det koka: spring ut och stoppa huvudet i vattentunnan till höger om vagnen innan tiden är ute. Hinner du inte blir han Helldog. Då sprutar han eld på kunden, som springer iväg brinnande eller blir en hög kol. Någon enstaka gång, aldrig två kvällar i rad, äter han upp kunden direkt. Kaffe (K) höjer tålamodet.</p><h3>Rosa Pantern</h3><p>Han är inte kund. Han tittar, provocerar, välter saker och stjäl från vagnen när du är upptagen. Tar han något kan du springa efter (E ut ur vagnen, Shift), köpa nytt hos Grossen eller strunta i det. Maten fortsätter grillas medan du är borta. F tar tag i honom: håll balansen med A och D, tryck mellanslag när rutan lyser grön, F släpper. Vänster musknapp knuffar, höger blockerar, mellanslag hoppar över såsfläckar. Kommer han undan får du ett tips på kartan senare.</p><h3>Polisen</h3><p>Kön flyr när den ser eld, och någon kan ringa polisen. Hinner du ut kan du muta vittnet. En kolhög sopar du bort med E, annars blir den anmäld. När polisen kommer svarar du snabbt med 1 till 3 och håller nålen i mitten med A och D. Blir misstanken full måste du springa och gömma dig i en container, bajamajan eller ekan. Tar de dig slutar kvällen i handklovar.</p><h3>Tangenter</h3><p>Gå med WASD eller pilarna, spring med Shift, använd saker med E. I vagnen går du med A och D mellan det färdiga, brödet, såserna och grillen, och måste stå vid maten för att ta den. 1 korv, 2 burgare, 3 bröd, 4 ketchup, 5 senap, 6 stark, Q, W, R, T, Y, U vänder och tar upp, 7 och 8 tar färdig korv och burgare från varmhållaren,  mellanslag serverar, B lägger tillbaka eller slänger, K kaffe, H lucka, F brister. När som helst: G ger fingret, J ger det med båda händerna. Håll in för att hålla kvar. Svara med 1–4. Vänta ut tiden om du vill svara med tystnad.</p>`,1);
 $("vol").oninput=e=>{S.vol=+e.target.value;if(MG)MG.gain.value=S.vol};$("omk").onclick=()=>{S=JSON.parse(SNAP);unsheet();start()};$("tst").onclick=testmeny;$("hem").onclick=()=>{S=JSON.parse(SNAP);unsheet();menu()}}
function menu(){mode="meny";document.body.classList.add("im");reset();$("menu").hidden=false;$("talk").hidden=true;$("log").replaceChildren();
 P.in=true;G.open=true;P.x=WX+18;P.dir=-1;G.actors=[];G.tasks=[];const b=act("krister",WX-62,440,{dir:-1});b.x=b.tx=WX+175;
 run((function*(){while(1){yield 16;b.look=1.4;yield 3;b.look=0;yield 5;const r=act("pant",WX+700,426,{sd:45});yield*go(r,WX-700);kill(r)}})());
 const s=load(),m=$("mb");m.innerHTML=(s?`<button class="stor" id="fort">Fortsätt kväll ${s.night}</button>`:"")+`<button class="stor ${s?"b":""}" id="nytt">Nytt spel</button>`;
 if(s)$("fort").onclick=()=>{S=s;start()};$("nytt").onclick=()=>{if(s&&!$("nytt").dataset.ok){$("nytt").dataset.ok=1;$("nytt").textContent="Radera kväll "+s.night+" och börja om";return}S=S0();start()}}
function start(){audio();if(MG)MG.gain.value=S.vol;SNAP=JSON.stringify(S);save();$("menu").hidden=true;$("talk").hidden=true;$("log").replaceChildren();reset();mode="spel";document.body.classList.remove("im","inne");size();misOld="";recent.length=0;chQ=[];renderCook();
 line("Mod_Pelle","sändningen är igång. sluta ring.");intro()}
function endNight(){NEM.natt();for(const s of G.warm){S.stock[s.k]++;if(s.hk)S.mk=(S.mk||0)+1}mode="slut";G.ask=null;$("talk").hidden=true;const e=S.cash-G.start,gr=G.gripen;S.rep=cl(S.rep,-99,99);if(!G.heads.length)head("Kväll passerade utan utredning. Kommunen orolig.");if(!G.revs.length)rev(5,"Fick mat. Förstår inte vad alla pratar om.");const n=S.night;S.night++;save();
 const dr=()=>{sheet(`<h2>${gr?`Kväll ${n} slutade i arresten`:`Kväll ${n} är över`}</h2>${gr?`<p>Böter: ${gr.b} kr.${gr.n?` ${gr.n} bitar kött togs som bevis.`:""} Du släpptes i gryningen. Ingen ville sitta i samma cell.</p>`:""}<p>${G.sN} serverade, ${G.wN} felbeställningar. ${e>=0?"Vinst":"Förlust"} ${Math.abs(e)} kr. Kassa ${S.cash} kr, ${S.xp} XP, ${S.follow} följare.${KT[S.komm|0]?" "+KT[S.komm|0]+".":""}</p><div class="tva"><div><h3>Rubriker</h3><ul>${G.heads.map(h=>`<li>${h}</li>`).join("")}</ul></div><div><h3>Recensioner</h3><ul>${G.revs.map(r=>`<li>${r[0]}/5. ${r[1]}</li>`).join("")}</ul></div></div><h3>Rusta vagnen</h3>${Object.entries(UPS).map(([k,u])=>`<div class="kop"><span><b>${u[0]}</b><br>${u[1]}</span><button data-u="${k}" ${S.up[k]||S.cash<u[2]?"disabled":""}>${S.up[k]?"Köpt":u[2]+" kr"}</button></div>`).join("")}<p style="margin-top:22px"><button class="stor" id="nk">Öppna kväll ${S.night}</button><button class="stor b" id="hm">Huvudmeny</button></p>`);
  $("ark").querySelectorAll("[data-u]").forEach(b=>b.onclick=()=>{const u=UPS[b.dataset.u];S.cash-=u[2];S.up[b.dataset.u]=1;kassa();save();const y=$("sheet").scrollTop;dr();$("sheet").scrollTop=y});$("nk").onclick=()=>{$("sheet").hidden=true;start()};$("hm").onclick=()=>{$("sheet").hidden=true;menu()}};film(gr?gripenFilm(n):slutFilm(n,e),dr,1)}
function traySvg(t){if(!t)return`<svg viewBox="0 0 120 44" aria-label="Tom bricka"><path d="M10 38h100" stroke="#0003" stroke-width="3" stroke-dasharray="5 5"/></svg>`;const c=t.it?`rgb(${colr(Math.max(t.it.a,t.it.b),t.it.k)})`:null,k=t.it?.k==="korv";let s="";if(t.bread)s+=`<rect x="26" y="25" width="68" height="14" rx="7" fill="#d9a45d" stroke="#1b1a18" stroke-width="2"/>`;if(c)s+=k?`<rect x="16" y="15" width="88" height="14" rx="7" fill="${c}" stroke="#1b1a18" stroke-width="2"/>`:`<rect x="24" y="17" width="72" height="12" rx="5" fill="${c}" stroke="#1b1a18" stroke-width="2"/>`;t.s.forEach((q,i)=>s+=`<path d="M28 ${17+i*4}q8 -5 16 0t16 0t16 0t16 0" fill="none" stroke="${{ketchup:"#d1382a",senap:"#e8b52a",stark:"#6b1712"}[q]}" stroke-width="3.4"/>`);if(t.bread&&!k)s+=`<path d="M26 15q4 -13 34 -13t34 13z" fill="#d9a45d" stroke="#1b1a18" stroke-width="2"/>`;return`<svg viewBox="0 0 120 44" aria-label="Bricka">${s}</svg>`}
function colr(v,k){const st=k==="korv"?[[205,120,95],[150,62,34],[28,20,18]]:[[196,110,104],[104,58,36],[24,19,18]];const a=v<1?v:1,b=cl((v-1.2)/.8,0,1);return st[0].map((c,i)=>(c+(st[1][i]-c)*a)*(1-b)+st[2][i]*b|0).join()}
/* ===== UPPDATERING ===== */
const K={};
function update(dt){
 T+=dt;if(mode==="spel")pipTick(dt);if(!(G.hell>0))tick(dt);const A=G.ask;if(A&&A.res===null){A.t-=dt;$("tt").style.width=cl(A.t/A.d*100,0,100)+"%";if(A.t<=0)A.res=-1}const sp=G.combo?.25:1;
 for(const a of G.actors){const dx=a.tx-a.x,dy=a.ty-a.y,l=Math.hypot(dx,dy);a.mov=l>2;if(a.mov){const v=Math.min(l,a.sd*dt*sp);a.x+=dx/l*v;a.y+=dy/l*v;if(Math.abs(dx)>3)a.dir=dx>0?1:-1;a.ph+=dt*sp*a.sd*.105}else if(G.queue.includes(a))a.dir=1;if(a.sayT>0)a.sayT-=dt;if(a.jump>0)a.jump-=dt}
 if(P.sayT>0)P.sayT-=dt;for(const k of["fuck","glad","sad","fuckCd"])if(P[k]>0)P[k]-=dt;if(K.fing)P.fuck=Math.max(P.fuck,.3);if(P.drink>0)P.drink-=dt;if(P.actT>0)P.actT-=dt;chatTick(dt);
 if(mode==="meny"){P.sp=T%18>11?SP.hund:SP.roffe;return}
 if(P.beast>0)P.beast-=dt;{const n=P.beast>0?SP.hund:SP.roffe;if(n!==P.sp){P.sp=n;G.shake=n.dog?14:4;tone(n.dog?95:190,.9,"sawtooth",.16,n.dog?38:120);noise(.7,n.dog?260:900,.35);chat(n.dog?"hund":"ter",3);if(n.dog&&mode==="spel"&&!G.sedd.hund)G.sedd.hund=1}}
 if(mode==="spel"&&hellOk()){if(G.sedd.mask)startHell();else{G.sedd.mask=1;const L=maskFilm();S.film.mask=1;film(L,startHell);if(mode!=="spel")return}}if(G.hell>0){P.mov=false;return hellTick(dt)}
 if(!G.combo&&!G.over&&!P.lock&&!G.lag&&!last())G.time+=dt*(G.closing?.05:.4);
 G.queue.forEach((c,i)=>{c.tx=WX-75-i*60-(G.slakt&&i?120:0);c.ty=440+(i%2)*9;if(c.wait>=0&&!G.lag&&at(c)){c.wait+=dt;const lim=110+(S.up.skylt?50:0);if(c.wait>lim&&i>0&&TY[c.id]){say(c,"Jag går till kebaben.");S.rep--;komm(.15);run(bye(c))}}});
 // rörelse
 if(!P.in&&!P.lock&&!P.gomd&&!(P.sop>0)&&!last()){let x=(K.right?1:0)-(K.left?1:0),y=(K.down?1:0)-(K.up?1:0);if(x||y){const X=x*Math.cos(AZ)+y*Math.sin(AZ),Y=-x*Math.sin(AZ)+y*Math.cos(AZ);x=X;y=Y/KZ/.7}const l=x||y?1:0;P.mov=l>0;if(P.fall>0||G.kl)P.mov=false;const fv=NEM.fart(dt,P.mov);if(P.mov){const v=fv*dt,X0=P.x-WX,Z0_=(P.y-412)*KZ,[X,Z]=NEM.ga2(X0,Z0_,X0+x*v,Z0_+y*v*.7*KZ);P.x=cl(X+WX,40,W-40);P.y=cl(412+Z/KZ,320,596);if(x)P.dir=x>0?1:-1;P.ph+=dt*(K.shift||K.touch?17:12)}}else if(P.in&&!G.slakt)gavagn(dt);else P.mov=false;
 // grill
 for(const s of G.slots)if(s){const r=dt*sp/7;if(s.f)s.b+=r;else s.a+=r;const v=s.f?s.b:s.a;if(v>1.9&&!s.w){s.w=1;chat("brand",2)}}
 if(G.order&&!G.combo&&!G.kok&&!G.slakt&&!G.lag&&!G.order.done){const O=G.order;if(!G.meter)O.t-=dt*(G.open&&P.in?1:.6);if(O.t<=0&&!O.c.gone){O.done="sen";say(O.c,"Jag hann bli mätt.");rev(1,"Väntetiden var längre än relationen.");S.rep-=2;pat(-6);gone(O.c)}}
 // flaskbyte
 if(G.sw&&P.in&&G.ket<=0&&NEM.finns("ketchup")){G.swap+=dt/2.6;const e=G.ketEv;if(e&&G.swap>.45+e.n*.15&&e.n<3){say(e.k,e.q[e.n++]);G.swap=0;G.sw=false;pat(-8);chat("sark",1);toast("Du tappade taget. Håll in igen.")}if(G.swap>=1){G.ket=S.up.flaska?16:8;G.swap=0;G.sw=false;if(e)e.ok=1;kassa();renderCook()}}else G.swap=Math.max(0,G.swap-dt);
 // tålamod
 if(!G.combo&&!G.kok&&!G.slakt&&!G.lag){pat(dt*(G.open?-.22-(NEM.finns("skylt")?0:.1)-(G.queue.length>3?.15:0):P.in?3.2:.8));if(G.ring){pat(-dt);if((T*2|0)%3&&(T*20|0)!==G.rl){G.rl=T*20|0;tone(G.rl%2?1050:840,.05,"square",.035)}}}
 const low=G.pat<=35;if(low!==G.low){G.low=low;if(P.in)renderCook()}
 slaktTick(dt);smackTick(dt);lagTick(dt);NEM.tick(dt);if(G.pat<=0&&!G.smack&&!G.lag&&!G.slakt&&!G.combo&&!G.ask&&G.queue[0]&&TY[G.queue[0].id])rage(1);
 komboTick(dt);doppTick(dt);
 // regi
 if(!G.slakt)if(G.open||G.time>21*60+15){if(!G.closing){G.spawnT-=dt;const big=G.order&&!TY[G.order.c.id]||G.hold;if(!NEM.finns("skylt"))G.spawnT+=dt*.3;if(G.spawnT<0&&G.queue.length<(S.night%7<3?4:3)&&!big&&G.time<25*60+40&&G.open){G.spawnT=rnd(10,20);const inq=G.actors.filter(a=>!a.amb).map(a=>a.id),l=Object.keys(TY).filter(k=>!inq.includes(k)&&k!==G.lastT);const id=G.lastT=S.night===1&&S.met.goran===1&&G.time>24*60&&!S.ach.goran?"goran":pick(l);run(cust(id))}
  const e=G.tl[0];if(e&&G.time>=e[0]&&!G.hold&&!G.evB&&!G.ask&&!NEM.akt()&&G.open&&P.in){G.tl.shift();G.evB=true;run((function*(){yield*(e[1]==="goran"?cust("goran"):EV[e[1]]());G.evB=false;})());run((function*(){yield 90;G.evB=false})())}
  if(G.time>=26*60&&!G.hold){if(!G.order&&!G.ask||G.time>26*60+25){if(G.order){G.order.done="ut";gone(G.order.c)}G.tl=[];run(closing())}}}}
 G.chatT-=dt;if(G.chatT<0){G.chatT=rnd(3,7);chat("amb")}G.view+=(S.follow*3+4-G.view)*dt*.02;
}
/* ===== INPUT OCH LOOP ===== */
const MAP={KeyA:"left",ArrowLeft:"left",KeyD:"right",ArrowRight:"right",KeyW:"up",ArrowUp:"up",KeyS:"down",ArrowDown:"down",ShiftLeft:"shift",ShiftRight:"shift"};
addEventListener("keydown",e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;if(mode==="scen"){e.preventDefault();if(e.code==="Escape")filmSlut();else if(!e.repeat)filmTryck();return}if(e.code==="Escape"){if(mode==="spel")paus();else if(mode==="paus")unsheet();return}if(e.key==="'"||e.key==="§"||e.key==="`"||e.key==="´"||e.code==="Backquote"){if(e.repeat)return;e.preventDefault();if(mode==="paus"&&document.querySelector("#ark .tst"))unsheet();else if(mode==="spel"||mode==="paus")testmeny();return}if(mode!=="spel")return;if(G.slakt||last()){e.preventDefault();return}if(MAP[e.code])K[MAP[e.code]]=true;
 if(G.hell>0){if(!/^F\d/.test(e.code))e.preventDefault();if(e.repeat)return;hellHit();const h=e.key.toLowerCase();if(h==="g"||h==="j"){K.fing=true;finger(h==="j"||e.shiftKey?2:1)}return}
 if(["Space","ArrowUp","ArrowDown","Tab"].includes(e.code))e.preventDefault();
 if(e.code==="Digit4"&&G.ket<=0&&P.in&&!G.ask&&NEM.finns("ketchup")){if(!e.repeat||vid("sas"))har("sas",()=>{G.sw=true});return}if(e.repeat)return;const c=e.key.toLowerCase();if(c==="g"||c==="j"){K.fing=true;return finger(c==="j"||e.shiftKey?2:1)}
 const zi="zxcv".indexOf(c),ni="1234".indexOf(c);if(c.length===1&&ni>=0&&G.ask)return choose(ni);if(c.length===1&&zi>=0&&G.ask)return choose(zi);
 if(G.lag==="forhor"||G.lag==="gripen")return;if(G.combo){if(c==="f"||e.code==="Space")strike();return}
 if(!P.in&&!P.lock&&!G.lag&&!P.gomd&&NEM.tangent(c,e))return;if(e.code==="Tab"||c==="p"){tele0();return}
 if(P.in){const g="qwrtyuio".indexOf(c);if(c==="e")return leave();if(c.length===1&&g>=0&&g<G.slots.length)return har("grill",()=>slot(g));({1:()=>har("grill",()=>lay("korv")),2:()=>har("grill",()=>lay("burgare")),3:()=>har("brod",()=>addT("brod")),4:()=>har("sas",()=>addT("ketchup")),5:()=>har("sas",()=>addT("senap")),6:()=>har("sas",()=>addT("stark")),7:()=>har("klart",()=>take("korv")),8:()=>har("klart",()=>take("burgare")),b:bort,k:coffee,h:hatch,f:rage}[c]||(e.code==="Space"?give:()=>{}))()}
 else if(c==="e"&&!P.lock){const n=near();n&&n.f()}});
addEventListener("keyup",e=>{if(MAP[e.code])K[MAP[e.code]]=false;if(e.code==="KeyG"||e.code==="KeyJ")K.fing=false;if(e.code==="Digit4")G.sw=false});addEventListener("pointerup",()=>G.sw=false);addEventListener("pointercancel",()=>G.sw=false);addEventListener("blur",()=>{for(const k in K)K[k]=false;if(mode==="spel"&&!window.TEST)paus()});
document.querySelectorAll("#pad button,#fh button").forEach(b=>{b.onpointerdown=e=>{K[b.dataset.d]=K.touch=true;b.setPointerCapture(e.pointerId)};b.onpointerup=b.onpointercancel=()=>{K[b.dataset.d]=K.touch=false};b.oncontextmenu=e=>e.preventDefault()});
$("stage").addEventListener("contextmenu",e=>{if(mode==="spel")e.preventDefault()});$("fhS").onclick=()=>NEM.slutKl("");
$("stage").addEventListener("pointerdown",e=>{if(e.pointerType==="mouse"&&!e.target.closest("button")&&NEM.mus(e.button))return;if(G.hell>0&&!e.target.closest("button"))hellHit();else klickMat(e)});$("act").onclick=()=>{const n=near();n&&n.f()};$("bF1").onclick=()=>finger(1);$("bF2").onclick=()=>finger(2);$("bPaus").onclick=()=>mode==="spel"&&paus();$("bTel").onclick=()=>mode==="spel"&&tele0();
let lt=0;function frame(t){const dt=Math.min(.05,(t-lt)/1000||0);lt=t;if(mode==="spel"||mode==="meny"){update(dt);if(mode==="spel"){uT-=dt;if(uT<0){uT=.08;hud()}}}else if(mode==="scen")filmTick(dt);render();music(dt);requestAnimationFrame(frame)}
