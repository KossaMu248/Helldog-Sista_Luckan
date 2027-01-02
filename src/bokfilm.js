/* ===== BOKEN SOM FILM I SLUT A: Roffe läser om sig själv vid bordet hos Styggen =====
   Första gången han sitter vid bordet i slut A spelas filmen ABK (BOKF.borja() från GOR "stol"). Sedan ligger böckerna där som vanligt.
   De riktiga sidorna (ROFFEBOK, gästboken) läggs över bilden: en bild i filmen kan ha blad:{...}, och bladVisa() i film.js ritar den i #fiB.
     k "parm" pärmen · "saga" ett uppslag ur boken, i = sida · "gast" gästboken, i = sida
     z [från, till] hur nära man är, p var på uppslaget i procent · byt: sekunder när anteckning efter anteckning blir Roffes egen
   Gästboken börjar som i det vanliga spelet, med främmande namn. Sedan ser han vems handstil det är. Ägaren bestämde att det är här han förstår att alltihop är han själv. Ingen förklarar varför, och ingen säger en diagnos */
const BOKF=(()=>{const id="ABK",u=(x,z)=>STIG.ut(x,z);let pa=0;/* filmen spelas på den plats han satt på */const plats=()=>P.gor&&P.gor.k==="stol"&&STIG.sits[P.gor.s]&&STIG.sits[P.gor.s].bord?P.gor.s:"pall",/* från bänken är allt spegelvänt över bordet */sv=x=>plats()==="bank"?166-x:x;
 const par=(a,b)=>{const s=[];for(let i=0;i<a.length;i+=2)s.push(a.slice(i,i+2).map(b).join(""));return s};
 const gammal=()=>par(GASTB,([k,d,t,n])=>`<div class="${k}"><small>${d}</small>${t}<i>/ ${n}</i></div>`);
 const sida=(t,i)=>`<section class="sida ${i%2?"hog":"van"}">${t||""}</section>`;
 /* en sida eller ett uppslag, i rätt storlek för skärmen */
 function rita(e,b){const W=innerWidth,H=innerHeight,en=W<H,h=b.k==="parm"?H*.74:en?Math.min(H*.6,W*.9/.74):Math.min(H*.84,W*.86/1.5),B=Math.round(h*.74),i=b.i||0;e.style.setProperty("--h",h+"px");e.style.setProperty("--b",B+"px");
  const upp=(k,L,kl="")=>`<div class="uppslag ${k} ${en?"en":""} ${kl}">${sida(L[i],i)}${en?"":sida(L[i+1],i+1)}</div>`;
  e.innerHTML=`<div class="bokr">${b.k==="parm"?`<div class="parm saga">${HUV.parm()}</div>`:b.k==="saga"?upp("saga",ROFFEBOK):b.byt||b.fore?upp("gast",gammal(),"fore")+upp("gast",HUV.gast(),"nu"):upp("gast",HUV.gast())}</div>`;HAND_ST.rita(e);
  if(b.byt){const A=e.querySelectorAll(".fore .sida>div"),N=e.querySelectorAll(".nu .sida>div");b.byt.forEach((s,n)=>{for(const[q,k]of[[A[n],"bort"],[N[n],"fram"]])if(q){q.style.setProperty("--n",s+"s");q.classList.add(k)}})}}
 /* körs av filmNext: visar, byter eller tar bort bladet */
 function visa(s){const e=$("fiB"),b=s&&s.blad;e.hidden=!b;document.body.classList.toggle("blad_",!!b);if(!b){e.innerHTML="";return}rita(e,b);noise(.16,2600,.1);if(b.byt)for(const t of b.byt){noise(.5,3100,.05,t);tone(196,1.6,"sine",.035,185,t)}
  const[z0,z1]=b.z||[1,1.06],[x,y]=b.p||[50,50],r=e.firstChild,d=(s.d||Math.max(2,(s.fore||0)+(s.t||"").length*.06+(s.efter||0)+.6))*1000;r.style.transformOrigin=`${x}% ${y}%`;if(!RM&&r.animate)r.animate([{transform:`scale(${z0}) rotate(-.5deg)`},{transform:`scale(${z1}) rotate(.35deg)`}],{duration:d+500,easing:"ease-out",fill:"both"});else r.style.transform=`scale(${z1})`}
 const sedd=()=>!!SLUT.E&&SLUT.E.completedCinematics.includes(id);
 function borja(){if(pa||sedd()||FILM||!HUV.pa())return false;pa=1;const ok=SLUT.mote(id,()=>{pa=0;STIG.bok=0;const E=SLUT.E;for(const k of["bok_saga","bok_gast"])SLUT.ny(E.sagt,k)});if(!ok)pa=0;else SLUT.tema("bordet");return ok}
 /* det han säger vid bordet i slut A, i ordning och en gång var. Inget av det är mysigt */
 const SAGT=[["b1","Ljuset har inte brunnit ner. Inte en millimeter."],["b2","Hör du? Något som slår. Det finns ingen klocka här."],["b3","Det luktar lök om händerna. Och krut."],["b4","Det var skönare här förut."]],STOL=[["s1","Jag vet hur den här utsikten ser ut på vintern. Hur fan vet jag det?"],["s2","Stolen är varm. Som om någon nyss har rest sig."]];
 const rad=bord=>{for(const[k,t]of bord?SAGT:STOL)if(SLUT.ny(SLUT.E.sagt,k))return t;return null};
 /* hur han sitter: först tung, och när han har läst med ansiktet i händerna */
 function pose(q,bord){const t=q.t%19,v=sedd()&&bord,i=v&&(t<9||t>16),e=mjuk(cl(q.u||0,0,1));return i?{arm:"huvud",arm2:"huvud",lean:.2*e,hdx:.34*e,mood:"ledsen",shake:RM?0:Math.sin(T*23)*.012,sigh:Math.max(0,Math.sin(T*.7)-.8)*7}:{arm:"kna_",arm2:"kna_",lean:.13*e,hdx:v?.05:.3*e,look3:v?-1.1*Math.min(1,t-9):Math.sin(T*.23)*.3,mood:v?"irr":"ledsen",sigh:Math.max(0,Math.sin(T*.5)-.85)*7}}
 return{id,visa,borja,sedd,rad,pose,plats,sv,get film(){return!!FILM&&FILM.L.some(s=>s.scen===id)},get pa(){return pa||FILM&&FILM.L.some(s=>s.scen===id)?1:0},u}})();
/* ---- filmen ---- */
SLUTS.ABK={n:"Boken om Roffe",get folk(){const s=STIG.sits[BOKF.plats()],p=BOKF.u(s.x,s.z);return{roffe:{w:"roffe",x:p[0],z:p[1],bank:s.bank,ry:STIG.stuga.ry+s.ry,sitt:1,arm:"kna_",arm2:"kna_",mood:"ledsen",lean:.1,nick:.25,suck:t=>RM?0:Math.max(0,Math.sin(t*1.2))*.5}}},
 get kam(){const w=q=>{const p=BOKF.u(BOKF.sv(q[0]),q[2]);/* han sitter på sitsen, 13 högre än förr */return[p[0],q[1]+13,p[1]]},k=(a,b,c,d)=>[[...w(a),...w(c)],[...w(b),...w(d||c)]];return{/* alla kameror är inne i rummet. Den sista lyfter genom taket */rum:k([140,146,86],[124,134,76],[30,56,-10]),bord:k([146,118,54],[134,106,42],[82,64,-4]),nara:k([132,100,26],[121,97,20],[30,84,-8]),sida:k([66,100,86],[58,98,76],[30,82,-8]),axel:BOKF.plats()==="bank"?k([30,150,50],[34,142,42],[86,54,-6]):k([-34,122,40],[-22,116,30],[78,64,-6]),/* över axeln, ner i boken han håller i */ibok:k([26,166,38],[28,158,31],[58,80,-8]),langt:k([138,112,60],[146,330,150],[36,66,-6])}},
 bild(){const hp=BOKF.u(BOKF.sv(60),4),/* handen vilar på bordsskivan, inte i den */hand=[hp[0],66,hp[1]],F=(o,x={})=>({f:{roffe:o},...x}),las={arm:"hold",arm2:"hold",item:"bok",hb:9,nick:.42,lean:.05},bok=n=>()=>{STIG.bok=n},B=(blad,d,x={})=>({blad,d,...x}),H=()=>[];
  return[{gata:1,s:{omr:"skog",torr:1,lucka:0},k:"rum",kd:9,fov:36,...F({}),d:3.4,gor:bok(0),ljud:H(1,2.6)},{k:"bord",kd:6,fov:32,d:2.4},
   B({k:"parm",z:[.94,1.1],p:[50,40]},0,{...R_("Roffes stuga?",{fore:1.3,efter:1.1}),d:undefined}),
   {k:"nara",kd:7,fov:32,gor:bok(1),...F(las),...R_("Det stod ett annat namn här förut.",{fore:.5,efter:.8})},
   B({k:"saga",i:0,z:[1,1.24],p:[27,42]},6,{ljud:H(.6,2.4,4.2)}),{k:"ibok",kd:5,fov:34,...F({nick:.36}),d:2},{k:"sida",kd:7,fov:30,...F({nick:.22,mood:"irr"}),...R_("Det där är jag.",{fore:.7,efter:.8})},
   /* fortare och fortare. En av raderna är skriven för hand */B({k:"saga",i:2,z:[1.15,1.32],p:[75,30]},2.2,{ljud:H(.3)}),B({k:"saga",i:4,z:[1.15,1.3],p:[27,30]},1.6,{ljud:H(.2)}),B({k:"saga",i:6,z:[1.15,1.28],p:[27,30]},1.2,{ljud:H(.1)}),B({k:"saga",i:8,z:[1.15,1.26],p:[27,30]},1,{ljud:H(.1)}),B({k:"saga",i:2,z:[1.5,1.9],p:[26,88]},4.4,{ljud:H(.5,1.7,2.9)}),
   {k:"nara",kd:6,fov:29,...F({nick:.06,mood:"rasande",skak:1}),...R_("Vem fan har suttit här och ritat av mig?",{fore:.4,efter:.7}),lv:4},
   /* gästboken: där måste det ju finnas andra */{k:"axel",kd:6,fov:36,gor:bok(0),...F({arm:"kna_",arm2:"tryck",stodP:hand,item:null,nick:.36,skak:0,mood:"irr"}),...R_("Andra har varit här. De har skrivit i gästboken.",{fore:.5,efter:.5})},
   B({k:"gast",i:0,fore:1,z:[1,1.07],p:[50,45]},5),B({k:"gast",i:0,byt:[.7,2.1,3.3,4.3],z:[1.07,1.2],p:[50,50]},7,{ljud:H(.7,2.1,3.3,4.3,5.4)}),B({k:"gast",i:2,byt:[.5,1,1.4,1.7],z:[1.05,1.16],p:[50,50]},4.6,{ljud:H(.5,1.2,1.9,2.6,3.3)}),
   {k:"nara",kd:7,fov:26,...F({arm:"kna_",arm2:"kna_",nick:.05,mood:"ledsen"}),...R_("Det är min handstil.",{fore:1.2,efter:1})},B({k:"gast",i:4,z:[1.02,1.14],p:[30,50]},0,{...R_("På allihop.",{fore:1,efter:2}),d:undefined}),
   {k:"sida",kd:8,fov:28,...F({nick:.14}),...R_("Familjen med det blå tältet. Det var jag det också.",{fore:.8,efter:1})},
   {k:"nara",kd:9,fov:25,...F({nick:.02,look3:-.3}),...R_("Det har aldrig varit någon annan här.",{fore:1,efter:1.5}),ljud:H(.3)},{...F({nick:.1}),...R_("Det finns ingen stuga.",{fore:.8,efter:1.8})},
   {k:"rum",kd:8,fov:30,...F({arm:"huvud",arm2:"huvud",nick:.34,lean:.16,skak:1}),...R_("Det är jag. Alltihop är jag.",{fore:1.2,efter:1.4})},{k:"langt",kd:10,fov:38,d:5.4,stopp:1,gor:bok(0),ljud:H(.4,2,3.8)}]}};
