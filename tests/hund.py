"""Hundens längd när ingen blivit tagen, och att gatans saker står fritt, på rätt höjd och går att nå."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ut={};window.TEST=1;
 const dag=(inne)=>{S=S0();S.night=3;S.slN=3;S.film={pant:1,kast1:1,mask:1,hund:1};document.getElementById("sheet").hidden=true;start();G.actors=[];G.queue=[];G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.iz=1;P.in=inne;if(inne){if(!G.open)hatch()}else{P.x=WX-1100;P.y=440}};
 const kor=(f,max)=>{let t=0;while(t<max&&!f()){update(.05);G.spawnT=1e9;G.nemCd=1e9;t+=.05}return t};
 /* på gatan, i gränden och i vagnen utan folk */
 for(const[n,inne,y]of[["gatan",0,440],["gränden",0,412-640/KZ],["vagnen",1]]){dag(inne);if(!inne){P.y=y;if(n==="gränden")P.x=WX+190}let klar=0;run((function*(){yield*helldog();klar=1})());const t=kor(()=>klar&&P.beast<=0,120);ut[n]=+t.toFixed(1);ok(t>24&&t<45,n+" "+t);ok(!P.lock&&!G.vild&&P.sp===SP.roffe,"fastnar "+n)}
 /* i vagnen: han tar den som kommer fram */
 dag(1);{const n0=S.dag.forlorade;let klar=0,tog=0;run((function*(){yield*helldog();klar=1})());kor(()=>0,6);ok(P.sp===SP.hund,"hunden slutar i förtid");/* inte från puben: då hinner han inte fram */run(cust("sture",{a:{}}));const t=kor(()=>{tog=tog||G.slakt;return klar&&!G.slakt},90);ok(tog,"tar inte kunden");ok(klar,"blir aldrig klar");ut.tog=+t.toFixed(1)}
 /* går ut ur vagnen och letar vidare, sedan hittar han någon */
 dag(1);{let klar=0,tog=0;run((function*(){yield*helldog();klar=1})());kor(()=>0,4);leave();P.x=WX-700;P.y=440;kor(()=>0,2);ok(G.vild,"letar inte ute");const c=act("sture",WX-560,440);const t=kor(()=>{tog=tog||G.slakt;return klar&&!G.slakt&&P.beast<=0},90);ok(tog,"tar ingen ute");ok(!P.lock,"låst ute")}
 /* gatan */
 dag(0);for(const s of GOM)ok(NEM.fri(s.x-WX,Math.min(Z0(s.y),404+KAJ)),"gömställe i vägen "+s.n+s.X);for(const l of NEM.LOS)ok(NEM.fri(l.X,l.Z,8),"sak i en sak "+l.k+l.X);
 ok(NEM.fri(TUNNA.X+TUNNA.fr[0],TUNNA.Z+TUNNA.fr[1]),"tunnan nås inte");{G.kok={t:20,n:0};P.x=WX+TUNNA.X-37;P.y=412+(TUNNA.Z+32)/KZ;const n=near();ok(n&&/tunnan/.test(n.n),"tunnans knapp");G.kok=null}
 const vag=(X,Z)=>{const L=NEM.hitta({X:-190,Z:80},{X,Z}),e=L[L.length-1];return Math.hypot(e.X-X,e.Z-Z)<40&&(L.length>1||L.length===1)};for(const s of GOM)ok(vag(s.x-WX,Math.min(Z0(s.y),404+KAJ)),"ingen väg till "+s.n+s.X);
 ok(markH(400,-200)===TRO&&markH(190,-200)===0&&markH(0,0)===0,"markens höjd");
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
