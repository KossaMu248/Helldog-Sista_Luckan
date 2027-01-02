/* ===== BUSSEN OCH TAXIN: dit Roffe kan åka utan vagnen =====
   Vagnen och bilen står alltid kvar där de är. Bussen går från kuren (KYBL.ak), taxin från taxiplatsen på bakgatan, och från muren vid kyrkan hem till vagnen.
   RESV.taxi() är frågan "Vart ska vi?". Ett nytt mål är en rad i MAL: namn, text, pris, kan() och gor(). Till gården går ingen taxi: dit hittar bara Roffe */
const RESVK={kyrka:159,hem:159};
const RESV=(()=>{
 const fri=(X,Z)=>{for(const r of[0,30,60,90,120])for(let i=0;i<8;i++){const x=X+Math.sin(i*.785)*r,z=Z+Math.cos(i*.785)*r;if(NEM.fri(x,z))return[x,z]}return[X,Z]};
 /* en vanlig resa inom stan: betala, svart bild, framme */
 function till(X,Z,t,klar){const p=BIOK.taxi.pris;bokfor("ovrigt",-p);kassa();noise(.2,300,.4);film([{svart:1,d:2.4,r:"Taxi",r2:t}],()=>{PUB.taxiAk();const[x,z]=fri(X,Z);P.x=WX+x;P.y=412+z/KZ;P.sitt=null;P.mov=false;P.goal=null;G.time=Math.min(G.time+4,Math.max(G.time,EKO.stanger-5));renderCook();if(R3)R3.klipp();toast(klar);sparaDag()})}
 const MAL=[
  {id:"vagn",n:"Vagnen",t:"Hem till luckan",get pris(){return BIOK.taxi.pris},kan:()=>!vagnBorta(),gor:()=>BIO.taxi()},
  {id:"kyrka",n:"Kyrkbacken",t:"Kyrkan, sjukhuset och soppköket. Bussen är billigare",get pris(){return RESVK.kyrka},hinder:()=>KYBL.kanAka(1),ko:1,gor:()=>KYBL.taxi()},
  {id:"torg",n:"Torget",t:"Bion, hotellet och färjan som inte går",get pris(){return BIOK.taxi.pris},gor:()=>till(2960,-90,"Han körde förbi bion. Filmen hade börjat. Den var mörk.","Du är framme vid torget.")},
  {id:"bil",n:"Min egen bil",t:"Den står vid kajen. Chauffören frågar inte",kan:()=>!!S.bil,get pris(){return BIOK.taxi.pris},gor:()=>till(DESO.X,DESO.Z-DESO.B-44,"”Du tar taxi till din bil.” ”Ja.” Sedan sa ingen något mer.","Du är framme vid bilen.")}];
 function taxi(){if(!BIO.lugnt())return toast("Inte just nu.");const L=MAL.filter(m=>!m.kan||m.kan());let sagt=0;
  sheet(`<h2>Vart ska vi?</h2><p>Chauffören tittar i spegeln. ${vagnBorta()?"Bilen står kvar där den är.":S.bil?"Vagnen och bilen står kvar där de är.":"Vagnen står kvar där den är."}</p><div class="rader2">${L.map(m=>`<button class="ratt" data-tx="${m.id}" ${S.cash<m.pris?"disabled":""}><b>${m.n}</b><i></i><em>${m.pris} kr</em><small>${S.cash<m.pris?"Det har du inte råd med":m.t}</small></button>`).join("")}<button class="ratt" id="cl"><b>Ingenstans</b><i></i><em>gratis</em><small>Stå kvar</small></button></div>`);
  $("cl").onclick=unsheet;for(const b of document.querySelectorAll("[data-tx]"))b.onclick=()=>{const m=MAL.find(q=>q.id===b.dataset.tx),h=m.hinder&&m.hinder(),s=b.querySelector("small");if(h){s.textContent=h;return}/* står det folk i kön måste han säga till två gånger */if(m.ko&&koN()&&!sagt){sagt=1;s.textContent=koN()>1?`Det står ${koN()} i kö. Tryck igen så skickar du hem dem`:"Det står en i kö. Tryck igen så skickar du hem den";return}unsheet();konT=T;m.gor()}}
 return{taxi,MAL}})();
