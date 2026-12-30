"""Klöfilmen: alla introduktioner visas i helskärm, pausar spelet, går att hoppa över, ritas utan fel och kommer en gång."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},V={};
 S=S0();S.night=3;start();G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.iz=1;P.in=true;if(!G.open)hatch();for(let i=0;i<20;i++)update(.05);render();
 for(const[n,f]of Object.entries({hundFilm,pantFilm,kentFilm,satanFilm,borjeFilm,polisFilm,grossenFilm,bennyFilm,magganFilm,arneFilm})){const L=f(),K=L.filter(s=>s.r);ok(K.length===1&&K[0].kl&&K[0].r2,"namnskylt "+n);
  for(const s of L){ok(!!SP_(s.w),"okänd figur "+n);ok(s.oga||s.t||s.r,"tom bild "+n)}
  window.FILMTEST=1;const t0=G.time;let klar=0;film(L,()=>klar++);ok(mode==="scen"&&FILM&&!PIP&&$("pip").hidden,"inte helskärm "+n);let i=0;
  while(FILM&&i++<900){const id=FILM.i;filmTick(.05);if(FILM&&FILM.i!==id||i===12)render();if(FILM&&FILM.t>FILM.d-.1){const s=FILM.L[FILM.i];if(s.t)ok($("fiT").textContent===s.t&&(!$("fiT").lastChild.textContent),"texten hinner inte ut "+n+": "+s.t)}}
  ok(klar===1&&mode==="spel"&&G.time===t0,"släpper inte "+n);ok(!document.body.classList.contains("klof")&&!document.body.classList.contains("oga"),"klass kvar "+n);film(f());filmSlut();ok(mode==="spel","hoppa över "+n)}
 /* i händelsen: väntar på filmen, kommer en gång */S.film={};let steg=0;run((function*(){yield*engang("kent",kentFilm);steg++})());update(.05);ok(FILM&&!steg,"händelsen väntar inte");filmSlut();for(let i=0;i<5;i++)update(.05);ok(steg===1,"händelsen fortsätter inte");run((function*(){yield*engang("kent",kentFilm);steg++})());for(let i=0;i<5;i++)update(.05);ok(!FILM&&steg===2,"visas två gånger");
 /* möten man går fram till */const vanta=n=>{for(let i=0;i<40&&!FILM;i++){P.lock=false;update(.05)}const w=FILM&&FILM.L[0].w;if(FILM)filmSlut();for(let i=0;i<30;i++)update(.05);ok(w===n,"mötet "+n+" gav "+w);ok(!FILM,"igen "+n)};
 P.in=false;P.x=GRO.B.x;P.y=GRO.B.y+30/KZ;vanta("benny");P.x=WX+723+GDX;P.y=412-240/KZ-8;if(!GRO.inne(P))P.y=412-290/KZ;vanta("grossen");G.time=EKO.oppnar+80;for(let i=0;i<20;i++)update(.05);if(PUB.oppet()){P.x=WX+660;P.y=412-1090/KZ;vanta("maggan")}else fel.push("puben stängd");
 /* Helldog: inget före, film efter */S.film.hund=0;S.film.hundS=0;P.in=true;P.lock=false;P.x=WX+18;run(helldog());let fore=0;for(let i=0;i<1400&&!FILM;i++){update(.05);if(FILM&&(P.beast>0||G.slakt))fore=1}ok(FILM&&FILM.L.some(s=>s.w==="hund"),"ingen film efteråt");ok(!fore,"filmen kommer före");if(FILM)filmSlut();ok(FORSTA.vild.nar(),"rutan kommer inte efteråt");
 window.FILMTEST=0;S.bil=1;P.x=WX;P.y=440;testRes("skog");G.iz=1;G.tl=[];update(.05);P.in=false;window.FILMTEST=1;P.x=SALJ[0].x;P.y=SALJ[0].y+60/KZ;vanta("arne");window.FILMTEST=0;
 return JSON.stringify({fel:fel.length?fel:"inga"})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':960,'height':540});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");r=pg.evaluate(T);print(r);b.close();raise SystemExit('inga' not in r)
