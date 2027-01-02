"""Folket i slut A (src/slutfolk.js): att de är många, att ingen kommer igen i samma film, att församlingen är finklädd och inte finns någon annanstans, att skorna är olika, och att kjolar, sår och lemmar håller ihop när de blir skjutna."""
from common import *
T=r'''()=>{const fel=[],ut={},ok=(v,t)=>{if(!v&&fel.length<40)fel.push(t)};window.TEST=1;const BN=FARD.verk.BN,sp=w=>SP[w]||TY[w].sp;
 /* 1 hur många de är, och att alla är byggda */
 ut.land=BN.length;ok(BN.length>=55&&new Set(BN).size===BN.length,"för få på landet "+BN.length);for(const F of[LANDF,KYRKF])for(const k in F)ok(R3.har(F[k]),"inte byggd "+k);for(const k in FINA)ok(R3.har(FINA[k]),"inte byggd fin "+k);
 {const s=new Set(Object.values(LANDF).map(q=>[q.coat,q.leg,q.hair,q.bl].join()));ok(s.size===Object.keys(LANDF).length,"två ser likadana ut")}ok(new Set(Object.values(LANDF).map(q=>q.bl)).size>=18,"för få huvuden");
 ok(LBOND().length>=36,"för få i körningen "+LBOND().length);
 /* 2 i en film: samma person har aldrig två olika liv i bilder som följer på varandra, och många är med */
 const syns=s=>Object.keys(s.f||{}).filter(k=>/^b\d+$/.test(k)&&s.f[k]&&typeof s.f[k]==="object"&&!(s.f[k].y<-2e3));
 for(const id of["FC1","FB1","FC2","FC4"]){const L=SLUTS[id].bild(),alla=new Set();let f=[],igen=0,tal=0;for(const s of L){const n=syns(s);if(!n.length)continue;/* i de riktigt stora bilderna är nästan alla med */{const q=n.filter(k=>f.includes(k)).length;igen+=q;tal+=Math.max(0,n.length+f.length-BN.length)}n.forEach(k=>alla.add(k));f=n}ut[id]=[alla.size,igen];ok(igen<=tal,id+" samma folk i två bilder i rad "+igen);ok(alla.size>=(id==="FC1"?6:20),id+" för få personer "+alla.size)}
 /* 3 kyrkan: egna personer, finklädda, ingen två gånger och ingen av dem utanför */
 {const I=Object.keys(KYRKF),U=Object.keys(FINA);ok(I.length>=15,"församlingen");ok(!I.some(k=>BN.includes(k)||U.includes(k)||LANDF[k]),"någon ur församlingen finns någon annanstans");const sit=Object.values(KYS.folk()).map(f=>f.w||f);ut.bank=sit.length;
  for(const[F,n]of[[KYRKF,"inne"],[FINA,"ute"]])for(const k in F){const q=F[k];ok(q.kind==="suit"||q.kind==="vest"||q.kj,"inte finklädd "+n+" "+k);ok(!q.smuts,"smutsig i kyrkan "+k);ok(["fin","rem","loafer"].includes(skoVal(q)[0]),"fel skor i kyrkan "+k)}}
 /* 4 skorna */
 {const R=Object.values(LANDF).map(q=>skoVal(q).slice(0,2).join()),n=new Set(R).size,t=new Set(R.map(r=>r.split(",")[0]));ut.skor=[n,t.size];ok(n>=24&&t.size>=5,"för lika skor "+n+" "+t.size);const G={};for(const t of Object.values(TY))if(t.sp&&!t.sp.dog){const k=skoVal(t.sp).slice(0,2).join();G[k]=(G[k]||0)+1}ok(Math.max(...Object.values(G))<=2,"för många kunder har samma skor "+JSON.stringify(G))}
 /* 5 skjutna: kjolen följer benen, pärlorna och huvudet går, såret ligger utanpå kläderna */
 {const g=(w,o)=>{const s={rum:"arkiv",tj:1,fov:12,kam:[[0,80,900,0,70,0]],fig:[{id:"x_"+w,w,x:0,y:0,z:0,ry:0,arm:"down",arm2:"down",...o}]};for(let i=0;i<3;i++)R3.scen(s,1+i*.1,.1,1.7,1);return R3.kfig_("x_"+w)};
  for(const w of[...Object.keys(KYRKF),"bKarin","bLova","bBirgit","bAlvar"]){const q=sp(w),a=g(w,{}),m0=a.kj&&a.kj.o.geometry.attributes.position.array.slice();if(q.kj)ok(a.kj,"ingen kjol "+w);g(w,{sitt:1});if(a.kj){const P=a.kj.o.geometry.attributes.position.array;let d=0,n=0;for(let i=0;i<P.length;i++){d=Math.max(d,Math.abs(P[i]-m0[i]));if(!isFinite(P[i]))n++}ok(d>5,"kjolen sitter inte "+w);ok(!n&&d<70,"kjolen går sönder "+w+" "+d)}
   g(w,{hl:1,av:{m:1,a0:1,b1:1}});ok(!a.hd.visible&&!a.arms[0].s.visible&&!a.legs[1].h.visible,"lemmarna sitter kvar "+w);ok(a.mage&&a.mage.visible,"inget sår "+w);if(a.pl)ok(!a.pl.visible,"pärlorna hänger i luften "+w);g(w,{av:{},hl:0});ok(a.hd.visible&&a.arms[0].s.visible&&!a.mage.visible,"lagas inte "+w)}}
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':640,'height':360},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;S=S0();S.night=3;S.kap=2;S.dag=nyDag();document.getElementById('menu').hidden=true;start();G.iz=1;G.tl=[];G.spawnT=1e9;R3.kyrka()")
    r=pg.evaluate(T);print(r);print('ERR',pg.evaluate("ERR.join()"));b.close();raise SystemExit('"fel":"inga"' not in r)
