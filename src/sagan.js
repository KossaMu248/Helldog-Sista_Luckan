/* ===== SAGAN: första gången Roffe öppnar boken om stugan =====
   Sidorna blir filmscener i den riktiga skogen, med bokens text på gammalt papper under bilden (klassen saga på body).
   Han somnar över sista sidan. Kvällen slutar med endNight("saga"), och nästa arbetsdag börjar vid bordet (S.sov, vakna()).
   S.saga är 1 när det har hänt. Sedan är det en vanlig bok (bokVisa). Figurerna byggs medan skärmen är svart, aldrig vid start */
Object.assign(SP,{sagoman:{n:"",w:1,skin:"#c4967a",coat:"#8d7352",kind:"long",leg:"#54483a",hair:"#b5ada0",hs:"messy",must:"#b5ada0",v:112,hk:.07,hat:"flat",hc:"#352d25",sk:"kanga",ac:[["halsduk","#7a3a2c"]]},
 sagoprast:{n:"",w:1.02,b:3,skin:"#d8a98c",coat:"#17161a",kind:"long",leg:"#17161a",hair:"#8f887c",hs:"slick",gl:"#2a2a2a",v:140,ac:[["halsduk","#ece6d6"]],sk:"fin"}});
const SAGA=(()=>{const u=(x,z)=>STIG.ut(x,z);let spar=null;
 /* får det hända nu? Mitt i något annat är det bara en bok, och sagan väntar till en annan gång */
 const kan=()=>!S.saga&&!G.final&&iSkog()&&franBord()&&!incident()&&!G.closing&&!G.slutar&&!G.over&&!G.bscen&&!G.ask&&!(G.hell>0)&&!last()&&!SAT.fig()&&!(S.epilog&&slutKvar());
 /* ljus och väder för en bild. Roffe själv syns inte i filmen, men taket lyfts där han är */
 const plats=inne=>{if(!spar)spar={x:P.x,y:P.y,pass:S.pass,tid:G.time,nu:Object.assign({},VAD.nu)};const p=inne===1?u(-60,20):u(0,240);P.x=WX+p[0];P.y=412+p[1]/KZ;S.pass=inne?"natt":"dag";G.time=EKO.oppnar+(inne?120:100);STIG.bok=inne===2?0:inne?STIG.bok:0;VAD.satt("mulet");Object.assign(VAD.nu,{moln:.2,vat:0,regn:0,sno:0,tacke:0,blixt:0})};
 const ater=()=>{if(!spar)return;P.x=spar.x;P.y=spar.y;S.pass=spar.pass;G.time=spar.tid;Object.assign(VAD.nu,spar.nu);spar=null;STIG.bok=0};
 const blad=()=>noise(.16,2600,.1);
 const bild=(inne,a,b,fov,t,o={})=>{const w=q=>{const p=u(q[0],q[2]);return[p[0],q[1],p[1]]},A=w(a[0]),B=w(a[1]||a[0]),C=w(b[0]),E=w(b[1]||b[0]),f=u(b[0][0]+20,b[0][2]+90),ljud=o.ljud,efter=o.efter;delete o.ljud;delete o.efter;
  return Object.assign({gata:1,omr:"skog",saga:1,torr:1,bg:"gata",tj:1.5,ps:170,fov,kd:9,kam:[[...A,...C],[...B,...E]],foll:[f[0],150,f[1],.5],t,forb(){plats(inne)},gor(){plats(inne);efter?efter():blad();ljud&&ljud()}},o)};
 const fig=(id,w,x,y,z,ry,o={})=>{const p=u(x,z);return Object.assign({id,w,x:p[0],y,z:p[1],ry:STIG.stuga.ry+ry},o)};
 const mj_=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)},sag=t=>voice(SP.roffe,t,1),snark=L=>{for(const d of L){tone(74,1,"sawtooth",.05,52,d);noise(1.1,300,.06,d)}},
  las=o=>fig("r","roffe",25,undefined,-8,Math.PI/2,Object.assign({sitt:1,arm:"hold",arm2:"hold",item:"bok",suck:t=>Math.max(0,Math.sin(t*.9))*.4},o)),sov=(o={})=>fig("r","roffe",25,undefined,-8,Math.PI/2,{sitt:1,sover:1,arm:"hold",arm2:"hold",nick:t=>.5+Math.sin(t*1.5)*.02,lean:.42,suck:t=>Math.max(0,Math.sin(t*1.5))*.7,...o});
 const film_=()=>{const gub=(x,y,z,ry,o)=>fig("sg","sagoman",x,y,z,ry,o),ka=(x,z,ry,o)=>fig("s1","stefan",x,0,z,ry,o),kb=(x,z,ry,o)=>fig("s2","ronny",x,0,z,ry,o),
   hund=(x,z,ry)=>{const p=u(x,z);return[{i:0,X:p[0],Z:p[1],ry:STIG.stuga.ry+ry,sitt:0,ligg:0,blink:2,skall:0,glad:1}]},
   prast=(o,t,k)=>Object.assign({rum:"kyrka",saga:1,lj:{P1:[46,150,0,"#ffe0b0",1,330]},tj:1.6,ps:150,fov:32,kd:9,kam:k,t,fig:[Object.assign({id:"sp",w:"sagoprast",x:0,y:0,z:-104,ry:.12},o)],gor:blad});
  const L=[
   bild(0,[[300,170,620],[210,135,500]],[[-60,95,0]],36,"Han hette något helt annat, men det har alla slutat bry sig om. Bygden kallade honom Styggen."),
   bild(0,[[-150,95,400],[-190,95,330]],[[-140,82,90]],36,"År 1875 byggde han sin stuga mot ett stenblock så stort att han slapp mura en hel vägg.",{fig:[gub(-105,0,142,-.5,{arm:"hips",arm2:"klapp",mood:"glad",vand:-.3})]}),
   bild(0,[[430,250,640],[300,200,560]],[[40,40,40]],40,"Ingenting fick växa runt stugan. Inte en gran. Inte en buske. Det var han som bestämde det."),
   bild(0,[[40,80,420],[20,86,370]],[[0,84,120]],40,"En dag kom de för att riva.",{fig:[ka(-46,190,2.9,{arm:"hips",arm2:"hips",mood:"irr"}),kb(60,185,-2.9,{arm:"cross",arm2:"cross2"})]}),
   bild(0,[[40,150,345],[26,165,300]],[[14,250,0],[8,278,0]],58,"Då stod han på taket. Det skulle gå illa för den som först rörde en stock.",{fig:[gub(0,262,4,.12,{arm:"fists",arm2:"cheer",mood:"rasande",rock:t=>Math.sin(t*5)*.05})],ljud(){tone(95,.5,"sawtooth",.05,70,.3)}}),
   bild(0,[[10,96,330],[10,96,300]],[[8,104,170]],36,"Alla tittade på varandra. Ingen ville vara först. Så de gick hem allihop.",{fig:[ka(-34,180,.75,{arm:"shrug",arm2:"shrug",vand:t=>t>2?-.4:.4}),kb(50,180,-.75,{arm:"huvud",arm2:"hips",vand:t=>t>3?.4:-.3})]}),
   prast({arm:"point",arm2:"hips",mood:"arg",rock:t=>Math.sin(t*3)*.03},"Prästen talade illa om honom från predikstolen.",[[60,120,140,2,104,-120],[30,118,100,2,104,-120]]),
   prast({arm:"down",arm2:"down",mood:"ledsen",nick:.2},"Styggen lät hälsa att det var sista gången han stod där.",[[-40,112,40,0,108,-110],[-26,112,10,0,110,-110]]),
   bild(0,[[150,92,430],[180,90,380]],[[196,78,140]],44,"Han hade en liten hund till älgjakten. Den fick åka under rocken, så att ingen skulle se att han var på jakt.",{fig:[gub(186,0,140,.15,{arm:"hold",arm2:"rygg",mood:"glad"})],hund:hund(218,162,.6)}),
   bild(0,[[196,112,270],[192,112,250]],[[186,106,140]],34,"Patron undrade varför rocken skällde. Styggen svarade att det var magen.",{fig:[gub(186,0,140,.1,{arm:"belly",arm2:"belly",mood:"lugn",vand:t=>t>2.6?-.4:0})],ljud(){for(const d of[.5,.8,1.9]){tone(330,.13,"sawtooth",.045,180,d);noise(.09,900,.05,d)}}}),
   bild(1,[[172,138,70],[150,122,44]],[[74,70,-22]],36,"Någon stal grytan en gång. Den kom tillbaka, med ett brev. Sedan dess lägger folk mynt i den."),
   bild(1,[[60,84,30],[0,66,14]],[[-125,48,-8]],40,"1997 brann stugan. Stenen stod kvar. Folk byggde upp den igen, stock för stock.",{ljud(){noise(2.6,420,.12)}}),
   /* tillbaka i kvällen: han läser, kämpar emot, somnar. Ljuset på bordet brinner hela tiden. Hoppar man över sagan hamnar man här (stopp) */
   bild(1,[[205,128,86],[182,114,60]],[[40,66,-4]],38,"Jag läser bara en sida till.",{saga:0,stopp:1,in_:1.1,d:4.8,efter(){STIG.bok=1},vem:"r",fig:[las({nick:.3})],ljud(){sag("Jag läser bara en sida till.")}}),
   bild(1,[[140,96,30],[126,92,22]],[[32,76,-8]],36,"Jag sover inte. Jag vilar ögonen.",{saga:0,d:5.6,efter(){STIG.bok=1},vem:"r",fig:[las({mood:"lugn",sover:t=>t>.9&&t<2.1||t>4.1,/* huvudet sjunker, rycker till och sjunker igen */nick:t=>t<2.1?.1+.4*mj_(t/2):t<2.4?.05:.05+.5*mj_((t-3.4)/2),lean:t=>t<2.1?.05*mj_(t/2):.1*mj_((t-3.4)/2)})],ljud(){sag("Jag sover inte. Jag vilar ögonen.");noise(.5,500,.05,1.2)}}),
   bild(1,[[196,120,74],[172,108,50]],[[46,64,2]],36,"",{saga:0,d:6.4,efter(){STIG.bok=2},fig:[sov()],ljud(){snark([.5,2.6,4.7])}}),
   bild(1,[[138,88,78],[132,86,72]],[[88,72,22]],30,"",{saga:0,d:4.6,ut_:.9,efter(){STIG.bok=2},/* nu ligger det en filt om honom. Ingen säger något om det */fig:[sov({filt:1})],ljud(){snark([.4,2.7])}}),
   bild(2,[[250,170,560],[290,190,640]],[[-20,90,0]],38,"Och den natten sov det någon hos Styggen igen.",{d:6.4,in_:.9,ut_:1.8,ljud(){snark([3.2])}}),
   {svart:1,r:"Natten gick",r2:"Ingen väckte honom. Någon hade lagt in mer ved.",d:4,gor(){ater()}}];
  return[{svart:1,ladda:L.slice(),varma:[L[1],L[6],L[11],L[16]],r:"Styggens stuga",r2:"En liten bok om en svår man",d:2.2},...L]};
 function natt(){if(!kan())return false;back=null;unsheet();for(const k in K)K[k]=false;film(film_(),()=>{ater();S.saga=1;S.sov=1;if(P.gor)GOR.slut(1);G.over=true;head(pick(["Korvvagn stod tom hela natten. Ägaren läste.","Ljus i Styggens stuga. Ingen vågade titta in.","Snarkningar hörda i skogen. Älgjakten avbruten."]));endNight("saga")},1);return true}
 /* nästa arbetsdag: han sitter kvar vid bordet */
 function vakna(){S.sov=0;/* Gubben frågar om det en annan kväll */S.gubben.sov=S.night;HOS.filt();save();G.iz=1;document.body.classList.remove("intro","introut");const s=STIG.sits.pall,p=u(s.x,s.z);P.in=false;P.x=WX+p[0];P.y=412+p[1]/KZ;P.gor={k:"stol",s:"pall",fas:"sitt",t:0,u:1,nl:80,/* den ligger om axlarna tills han reser sig (tacke.js) */filt:1,fr:u(...s.fr)};G.vaknat=1;G.mis="Gå tillbaka till vagnen och öppna luckan.";pat(100);renderCook();
  run((function*(){yield 1.2;toast("Du somnade över boken och sov över hos Styggen.");yield 2.6;roffe("Jag sov. Utan att någon ropade. Hela natten.");yield 4.6;roffe("Vem la filten på mig?");/* när han har rest sig finns den inte längre */yield()=>!P.gor||!P.gor.filt||P.gor.fas!=="sitt";yield 1.4;if(HOS.inne()&&!P.gor){roffe("Vart tog den vägen?");yield 1.6;toast("Det finns ingen filt.")}})())}
 return{kan,natt,vakna,film:film_}})();
