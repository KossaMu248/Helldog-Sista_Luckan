/* ===== HUR DAGEN BÖRJAR: vad Roffe håller på med innan han öppnar =====
   I stan står han inte bara på gatan när bilden tonar fram. Han sitter i fällstolen utanför vagnen, på en bänk vid kajen eller står och hänger, och något händer: han röker, dricker kaffe,
   somnar, läser recensioner eller får ett busringt samtal. Allt sker i spelet medan kameran glider ut (intro() i film.js). Inget är låst: första steget man tar reser han sig.
   Det är en syssla som de på gården, P.gor med k:"start" (GOR i gardliv.js). S.dst minns de senaste, så att samma inte kommer två morgnar i rad.
   Ny start: en rad i DAGSL. plats är stol, bank eller sta. rad är Roffes två repliker medan kameran glider ut, f är det som händer sedan */
/* stolen följer vagnens gavel: satVagn() i vagn.js flyttar den. Ändra aldrig till fasta mått */const STOLP=[173,-106],BUSR=[
 ["Hej, det är från elbolaget. Går er grill?",["Ja.","Den står still. Det är hela poängen."],["Då får du springa ikapp den! *skratt*","Men… då funkar inte skämtet."]],
 ["Har du långa korvar?",["Vem är det här?","Sjutton centimeter. Med kvitto."],["…Mamma säger att jag ska lägga på.","Oj. Det var väldigt exakt."]],
 ["Jag vill beställa fyrtio hamburgare till Kungliga slottet.",["Vilken port?","Kungen har inte betalat för de förra."],["Den… stora?","Va? Har han varit där?"]],
 ["Hej, är det Pizzeria Napoli?",["Ja. Vi har korv, korv och korv.","Nej. Och du ringde i går också."],["Kan man få den med ananas?","Det var min bror."]],
 ["Du har vunnit en resa till Mallorca!",["Kan man få den i kontanter?","Jag har stått i regn i elva år. Jag litar inte på sol."],["Nej, men du måste betala frakten.","Det var det sorgligaste jag har hört. Hej då."]],
 ["*andas tungt*",["Du borde sluta röka.","Jag andas också. Vi kan turas om."],["Förlåt. Jag sprang till telefonen.","*lägger på*"]]];
const DAGS=(()=>{
 let q=null,BORDQ=null;const hemma=()=>P.gor===q&&!!q,ton=()=>{for(let i=0;i<10;i++)tone(i%2?1050:840,.05,"square",.045,undefined,i*.05)};
 const PLATS={stol:()=>({X:STOLP[0],Z:STOLP[1]+3,ry:.25,ut:[STOLP[0]-43,STOLP[1]+4],sitt:1}),bank:()=>{const b=BANKAR[1];return{X:b[0]-22,Z:b[1],ry:b[2],ut:[b[0]-22,b[1]-34],sitt:1}},bordet:()=>({X:BORDQ.X,Z:BORDQ.Z,q:BORDQ,ry:BORDQ.ry,/* en bit från kanten: precis på gränsen kan avrundningen ställa honom i bordet */ut:[BORDQ.Xf+4*Math.sign(BORDQ.Xf-BORDQ.X),BORDQ.Zf+4*Math.sign(BORDQ.Zf-BORDQ.Z)],sitt:1}),sta:()=>({X:232,Z:74,ry:.5,ut:[232,74],sitt:0})};
 /* vad händerna gör */
 const POSE={rok:()=>({arm:"hold",item:"cigg",arm2:q.p.sitt?"belly":"ficka"}),lur:()=>({arm:"ear",item:"phone",arm2:q.p.sitt?"belly":"hips"}),las:()=>({arm:"phone",item:"phone",arm2:q.p.sitt?"belly":"ficka",hdx:.18}),
  kaffe:()=>{const u=T*.13%1;return{arm:u<.22?"phone":"hold",item:"cup",arm2:q.p.sitt?"belly":"ficka"}},sover:()=>({arm:"belly",arm2:"belly",sover:1,hdx:.38+.03*Math.sin(T*1.1)}),vila:()=>({arm:"belly",arm2:"belly"})};
 const sag=function*(t,v){if(!hemma())return;roffe(t);yield v||Math.min(3.4,1.3+t.length*.045)};
 /* någon som redan finns i spelet går förbi och säger något */
 const forbi=function*(id,rad,svar){const Z=q.p.Z>200?q.p.Z-120:q.p.Z+92,a=act(id,WX+q.p.X+420,412+Z/KZ,{sd:70,amb:true});yield*go(a,WX+q.p.X+46,412+Z/KZ);a.dir=-1;if(hemma()){q.titta=.5;yield say(a,rad);if(svar)yield*sag(svar);q&&(q.titta=0)}yield*bye(a,-1)};
 const busring=function*(){ton();yield 1.1;if(!hemma())return;q.pose="las";yield 1;ton();yield .9;if(!hemma())return;q.pose="lur";yield*sag("Helldog. Vi har stängt.");const k=(S.dstR|0)%BUSR.length,C=BUSR[k];S.dstR=k+1;if(!hemma())return;
  const v=yield*ask("Telefonen",C[0],C[1],11);if(!hemma())return;if(v<0)yield*sag("Hallå? …Barn.");else{yield*sag(C[1][v]);if(!hemma())return;yield*ask("Telefonen",C[2][v],["Lägg på"],5);S.xp+=5}noise(.08,300,.3);if(!hemma())return;q.pose="rok";yield*sag(pick(["Ingen respekt för yrket.","Och ändå är det kvällens trevligaste samtal.","Jag borde ta betalt per minut."]))};
 const DAGSL=[
  {id:"stolrok",plats:"stol",pose:"rok",rad:["Fem minuter. Sedan är jag trevlig.","Trevlig är ett starkt ord."],*f(){yield 2;yield*sag("Bästa stolen i stan. Ingen kan ställa sig i kö bakom den.");yield 3;q&&(q.pose="vila");yield*sag("Nåja. Korven öppnar inte luckan själv.")}},
  {id:"busstol",plats:"stol",pose:"rok",rad:["Tyst. Äntligen.","Om ingen ringer nu så…"],f:busring},
  {id:"kaj",plats:"bank",pose:"rok",rad:["Vatten. Det beställer ingenting.","Vi förstår varandra, vattnet och jag."],*f(){yield 2;yield*forbi("goran","Är det ledigt här?","Nej. Jag väntar på mig själv.")}},
  {id:"kaffe",plats:"stol",pose:"kaffe",rad:["Kaffet är från i går.","Det är jag också."],*f(){yield 2.5;yield*forbi("viktor","Har ni öppet?","Ser det ut som en lucka, det här?")}},
  {id:"somnat",plats:"stol",pose:"sover",rad:["Zzz… två med allt…","…nej, vi har inte sushi…"],*f(){yield 2.2;if(!hemma())return;noise(.3,500,.35);tone(196,.35,"sawtooth",.09,160);q.pose="vila";G.shake=2;yield .5;yield*sag("VA? VEM? …Jaha. En båt.");yield 1;yield*sag("Jag sov inte. Jag vilade ögonen på insidan.")}},
  {id:"recension",plats:"sta",pose:"las",rad:["”En stjärna. Mannen suckade åt min hund.”","Hunden började."],*f(){yield 1.5;yield*sag("”Fem stjärnor. Han kallade mig idiot. Han hade rätt.”");yield 1;yield*sag("Den där ramar jag in.")}},
  {id:"busbank",plats:"bank",pose:"las",rad:["Elva missade samtal.","Alla från samma nummer."],f:busring},
  {id:"hang",plats:"sta",pose:"rok",rad:["Titta på den. Lite rostig. Lite sned.","Vagnen är också fin."],*f(){yield 2;yield*forbi("kalle","Kokt korv?","Klockan är inte ens korv än.")}}];
 function borja(d,rad){const p=PLATS[d.plats]();if(P.in||P.lock||P.gor||iSkog()||G.lag)return false;if(!GOR.start("start",{fas:"sitt",u:1,p,pose:d.pose,ut:p.ut,titta:0,spontan:!rad}))return false;q=P.gor;P.x=WX+p.X;P.y=412+p.Z/KZ;P.item=null;const min=q;
  run((function*(){try{yield()=>!last()||P.gor!==min;yield .4;if(d.f&&P.gor===min)yield*d.f()}finally{if(q===min&&P.gor!==min)q=null}})()).amb=1;return true}
 /* anropas av intro(). Ger replikerna, eller null när dagen börjar på något annat sätt */
 function start(id){if(iSkog()||!id&&S.dag&&S.dag.tid>EKO.oppnar)return null;const m=S.dst=Array.isArray(S.dst)?S.dst:[],L=DAGSL.filter(d=>!m.includes(d.id)&&!(VAD.nu.regn>.4&&d.plats==="bank")),d=DAGSL.find(d=>d.id===id)||(S.night===1?DAGSL[0]:pick(L.length?L:DAGSL));if(!borja(d,1))return null;m.push(d.id);while(m.length>4)m.shift();return d.rad}
 /* stolen står kvar hela kvällen */
 const sitt=()=>{borja({plats:"stol",pose:pick(["rok","rok","kaffe"]),*f(){yield 3;yield*sag(pick(["Skönt. Olagligt skönt.","En minut. Eller fyra.","Härifrån ser kön kortare ut."]))}})};
 /* en plats vid något av bänkborden (servering.js) */
 const vid=b=>{BORDQ=b;const keb=b.k==="kebab";return borja({plats:"bordet",pose:keb?"kaffe":"vila",*f(){yield 2.5;yield*sag(keb?pick(["Det är varmt. Jag hatar att det är varmt.","Te. Jag dricker te på kebaben. Säg inget.","Fårskinn. Han har fårskinn på bänkarna.","Jag sitter här. Jag njuter inte. Det är en skillnad."]):pick(["Mitt bord. Mina stickor.","Det vickar. Det gör jag med.","Så det är så här de ser mig. Jaha."]))}})};
 function tick(q,dt){if(q.fas==="res"){if((q.u-=dt/.45)<=0||!q.p.sitt){if(G.ask&&G.ask.who==="Telefonen"&&G.ask.res===null)G.ask.res=-1;GOR.slut(1)}return}if(last())return;if(q.spontan&&G.pat<100)pat(1.5*dt);if(q.t>.4&&(K.left||K.right||K.up||K.down||K.ax||K.ay||P.goal))res()}
 function res(){if(q&&P.gor===q&&q.fas==="sitt"){q.fas="res";noise(.2,260,.12)}}
 function pose(q){const o=POSE[q.pose]();return Object.assign({ry:q.p.ry,sitt:q.p.sitt?GOR.mj(q.u):0,mood:q.pose==="sover"?"lugn":undefined,look3:q.titta||(q.pose==="sover"?0:Math.sin(T*.4)*.25),sigh:Math.max(0,Math.sin(T*.4)-.88)*8},o)}
 return{start,sitt,vid,tick,res,pose,DAGSL,get q(){return P.gor&&P.gor.k==="start"?P.gor:null}}})();
/* Roffes hörna vid vagnens gavel: fällstolen, en lastpall på högkant som tar vinden, en ölback till bord och en lykta. Ett ställe att försvinna på i fem minuter */
function DAGSG({sc,ms,mk,tm,tmN,tex,G3,steel}){const g=new THREE.Group(),s=new THREE.Group();sc.add(g);g.add(s);s.rotation.y=.25;const ty=tmN({map:tex(40,40,4,c=>{for(let i=0;i<5;i++){c.fillStyle=i%2?"#d9cfb4":"#8d2018";c.fillRect(i*8,0,8,40)}}),side:2}),W=17;
 const ror=(x,a,b)=>{const l=Math.hypot(b[0]-a[0],b[1]-a[1]),o=ms(G3.CYL,steel,s,x,(a[0]+b[0])/2,(a[1]+b[1])/2,1,l,1);o.rotation.x=Math.atan2(b[1]-a[1],b[0]-a[0])};
 for(const k of[-1,1]){ror(k*W,[0,-15],[27,16]);ror(k*W,[0,17],[62,-17]);ms(G3.BOX,tm("#2a211a"),s,k*W,40,2,3,2,24)}
 ms(G3.BOX,ty,s,0,26,2,W*2,1.4,28);const r=ms(G3.BOX,ty,s,0,47,-10,W*2,26,1.2);r.rotation.x=-.5;
 /* pallen lutar mot två pinnar bakom stolen */{const p=new THREE.Group();p.position.set(2,0,-25);p.rotation.x=-.08;g.add(p);for(let i=0;i<6;i++)ms(G3.BOX,["#7d6444","#6b5438","#846a49"][i%3],p,0,7+i*12.4,2.4,66,8.6,1.8);for(const x of[-29,0,29])ms(G3.BOX,"#5a452d",p,x,37,-1.4,7,76,5);
  /* en lapp, en handduk på tork, och lyktan på kroken */const t=tex(24,15,6,c=>{c.fillStyle="#cfc8b4";c.fillRect(0,0,24,15);c.fillStyle="#1b1815";c.font="700 5.4px sans-serif";c.textAlign="center";c.fillText("RAST",12,6.6);c.font="700 3.8px sans-serif";c.fillText("Stör inte.",12,11.6)});const l=mk(G3.PL,tmN({map:t}),p,-17,62,3.6,21,13,1);l.rotation.z=.06;ms(G3.BOX,"#8a8f7d",p,20,58,3.9,15,26,1.2);ms(G3.BOX,"#8d2018",p,20,49,4.6,15.2,2,.5);
  ms(G3.CYL,steel,p,0,79,5,.6,10,.6).rotation.x=Math.PI/2;ms(G3.CYL,"#2a2622",p,0,76,9,3.6,1.6,3.6);ms(G3.CYL,"#2a2622",p,0,65,9,4,1.6,4);const f=mk(G3.SPH,new THREE.MeshBasicMaterial({color:"#ffc768"}),p,0,70,9,2.7,4,2.7);f.castShadow=false;for(let i=0;i<4;i++)ms(G3.BOX,"#2a2622",p,i<2?(i?3.4:-3.4):0,70.5,9+(i>1?(i>2?3.4:-3.4):0),.6,10,.6)}
 /* ölbacken: askkopp, termos och en kopp */{const b=new THREE.Group();b.position.set(27,0,6);b.rotation.y=-.2;g.add(b);ms(G3.BOX,"#7d3b22",b,0,12,0,22,23,18);for(const y of[7,17])ms(G3.BOX,"#4a2214",b,0,y,9.2,8,4,.6);ms(G3.BOX,"#8a6d45",b,0,24.4,0,24,1.6,20);ms(G3.CYL,"#8d979b",b,-5,26.4,3,4.4,2.2,4.4);ms(G3.CYL,"#c98a3c",b,-3,28,3,.6,5,.6).rotation.z=.9;ms(G3.CYL,tm("#7a2a24",50),b,6,33,-4,3.3,16,3.3);ms(G3.CYL,"#2b2523",b,6,41.6,-4,2.4,1.8,2.4);ms(G3.TAP,tm("#b9b4a8",60),b,4,28.4,5,2.9,-6,2.9)}
 return{g,rita(rigg){g.visible=!iSkog()&&!iKB()&&!rigg;g.position.set(STOLP[0],0,STOLP[1])}}}
