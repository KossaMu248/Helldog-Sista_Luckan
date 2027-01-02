"""Saker ägaren hittade på nyårsdagen: flaskan, morgonen efter, det som lockar, ketchuptanten, bilderna i dialogen, slå till, kolhögen, tunnan, stolen."""
from common import *
T=r'''()=>{const fel=window.FEL_S=[],ut={},ok=(v,t)=>{if(!v&&fel.length<40)fel.push(t)};window.TEST=1;const $=i=>document.getElementById(i),vant=s=>{for(let i=0;i<s*20;i++){G.spawnT=1e9;update(.05)}},kor=(f,s=20)=>{for(let i=0;i<s*20;i++){if(f())return i/20;G.spawnT=1e9;update(.05)}return null};
 const ny=(n=5,tid=22*60,o={})=>{S=S0();Object.assign(S,{night:n,kap:2,vad:1,cash:900},o);S.film={hund:1,kent:1,satan:1,mask:1,borje:1,polis:1,kast1:1,pant:1,benny:1,maggan:1};S.gubben.talat=1;S.pub.sedd=1;S.satan.firstEncounterCompleted=S.satan.presented=true;S.stock.korv=S.stock.brod=40;S.dag=nyDag();start();if(FILM){FILM=null;filmStang()}mode="spel";G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.storT=T;G.time=tid;$("sheet").hidden=true;P.in=false;renderCook()};
 /* 1 ingen figur i en filmscen saknar plats: då hamnar den mitt i vagnen */
 ny();for(const id in BIOS)for(let v=0;v<(BIOS[id].varianter||1);v++)BIO.manus(id,BIO.ctx(id),v).forEach((s,i)=>{for(const f of s.fig||[])ok(f.x!=null&&f.z!=null,`${id} ${i} ${f.id} saknar plats`)});
 /* 2 flaskan: fyra olika gäster hur det än ser ut, Maggan är med, och Roffe har flaskan hela vägen */
 for(const c of[{},{vard:{sp:SP.ronny},x:{sp:SP.ronny},y:{sp:SP.ronny}},{vard:{sp:SP.lena},x:{sp:SP.bettan}},{vard:{sp:TY.viktor.sp},y:{sp:SP.uffe}}]){const L=BIO.manus("PUB_FLASKAN",BIO.ctx("PUB_FLASKAN",c),0);for(const s of L){const k=(s.fig||[]).map(f=>{const q=f.sp||SP_(f.w);return q.bas||q});ok(new Set(k).size===k.length,"tvillingar "+s.t)}ok(L.some(s=>(s.fig||[]).some(f=>f.w==="maggan")),"Maggan saknas");let har=0;for(const s of L){const r=(s.fig||[]).find(f=>f.id==="roffe");if(!r)continue;if(r.item==="vodka")har=1;else ok(!har,"flaskan är borta "+s.t)}ok(L.filter(s=>(s.fig||[]).some(f=>f.id==="roffe"&&(typeof f.arm==="function"?[0,.6,1.5].some(t=>f.arm(t)==="sup"):f.arm==="sup"))).length>=4,"dricker inte")}
 window.FILM_={bio:{id:"PUB_FLASKAN"}};
 /* 3 morgonen efter: han vaknar där scenen slutade, och kommer aldrig körande */
 for(const id of["MYSTISK_PASE","FEL_HALLPLATS","EFTERFESTEN","SAKNAD_SKO","OVANTAD_VAN"]){ny(6,22*60,{bil:true});const film0=film;S.vak=0;S.rus.bak=7;S.rus.utf=[{}];MIN.folj(id,"viktor");ok(S.vak!=null&&VAKNA[S.vak].id,id+" ingen plats");const v=VAKNA[S.vak];S.night=7;S.dag=null;S.omr="skog";window.FILMTEST=1;start();ok(!FILM,id+" kör in med bilen");if(FILM){FILM=null;filmStang();mode="spel"}ok(S.omr==="stad"&&Math.hypot(P.x-WX-v.X,Z0(P.y)-v.Z)<30&&P.fall>0,id+" vaknar inte där");ok(NEM.fri(v.X,v.Z,10),id+" i ett hinder");window.FILMTEST=0;vant(9);ok(!(P.fall>0)&&!P.gor,id+" reser sig inte")}
 /* 4 det som lockar: en gång var, aldrig bilen om han har sett den, och aldrig mitt i en beställning */
 ny();P.in=true;hatch();G.time=22.5*60;ok(LOCKA.mojliga().some(l=>l.id==="garage"),"garaget går inte");LOCKA.s().sedd.garage=2;ok(!LOCKA.mojliga().some(l=>l.id==="garage"),"två gånger");LOCKA.s().sedd={};S.film.desoto=1;ok(!LOCKA.mojliga().some(l=>l.id==="garage"),"har redan sett bilen");
 {window.LOCKTEST=1;ny();P.in=true;hatch();run(cust("viktor"));ok(kor(()=>G.order,40)!=null,"ingen beställning");const c=G.order.c;LOCKA.borja("garage");kor(()=>G.ask,25);ok(!G.ask,"frågar mitt i beställningen");G.order.done="ok";ok(kor(()=>G.ask,40)!=null,"frågar aldrig");if(G.ask)G.ask.res=1;vant(6);ok(!G.lockW,"kön släpps inte");window.LOCKTEST=0}
 /* 5 ketchuptanten */
 {let n=0;for(let i=0;i<60;i++){S.night=8;S.ketN=7;S.mal.ket=1;if(timeline(8).some(e=>e[1]==="ket"))n++}ok(!n,"ketchuptanten två kvällar i rad")}
 /* 6 bilderna: alla namngivna kunder hittas på namnet */
 for(const k of[...Object.keys(NYK),...Object.keys(LKUND)])ok(whoSp(TY[k].sp.n)===TY[k].sp||whoSp(TY[k].sp.n),"ingen bild på "+k);
 /* 7 lappen: en portion i taget */
 {const h=lapp({k:"korv",bread:true,s:[],n:2,left:2},null);ok(/1 av 2/.test(h)&&!/2×/.test(h),"lappen "+h.slice(0,80))}
 /* 8 slå till: i vagnen och på gatan */
 {ny();P.in=true;hatch();run(cust("viktor"));kor(()=>G.queue[0]&&at(G.queue[0])&&G.order,40);const c=G.queue[0];ok(kanSla(c,3)===false,"lugn men får slå");G.pat=30;ok(kanSla(c,3),"får inte slå");c.irr=86;run(grala(c));ok(kor(()=>G.ask,10)!=null,"inget gräl");const i=G.ask.opts.findIndex(o=>/Slå till/.test(o));ok(i>=0,"valet saknas "+G.ask.opts.join("|"));if(i>=0){G.ask.res=i;const r=S.rep;G.pat=30;ok(kor(()=>c.gone||c.slutar&&!G.gral,25)!=null,"grälet tar inte slut");ok(S.rep<r,"kostar inget")}vant(3);ok(!P.lock&&!G.hold,"låst "+G.hold)}
 {ny();P.in=false;P.x=WX-300;P.y=412+150/KZ;const c=nyPsy(act("viktor",P.x+46,P.y));c.irr=90;G.pat=20;say(c,"DU!",{lv:4,d:4});const q=near();ok(q&&q.n==="Slå till","ingen knapp ute "+(q&&q.n));if(q){q.f();vant(1.2);ok(c.fal||c.golv>0,"han ramlar inte");vant(8);ok(!P.lock&&!G.slagU,"låst ute")}}
 /* 9 kolhögen: ett tryck */
 {ny();P.x=WX-200;P.y=412+200/KZ;G.kol=[{x:P.x-40,y:P.y,m:1,t:0,k:0,r:1}];sopa(G.kol[0]);for(let i=0;i<30;i++){update(.05);render()}ok(G.kol[0]&&G.kol[0].m<.8,"blir inte mindre");ok(KVAST.moln.length>0,"inget damm");vant(3);ok(!G.kol.length&&!(P.sop>0),"högen är kvar")}
 /* 10 tunnan: huvudet hamnar i den, inte genom den */
 {ny();P.x=WX+TUNNA.X-40;P.y=412+TUNNA.Z/KZ;G.kok={t:30,ok:0,n:0};doppa();let m=99,d=0;for(let i=0;i<50;i++){update(.05);render();if(G.dopp&&G.dopp.t>1.2&&G.dopp.t<2.8){const h=R3.huvud?R3.huvud():null;if(h)d=Math.max(d,Math.hypot(h.x-TUNNA.X,h.z-TUNNA.Z))}}ok(d<6,"huvudet utanför tunnan "+d);vant(5);ok(!G.dopp,"fastnar i tunnan");P.lock=false;G.kok=null}
 /* 11 stolen: han reser sig på en stund, inte i ett ryck */
 {ny();P.x=WX+STOLP[0]-50;P.y=412+(STOLP[1]+10)/KZ;DAGS.sitt();{/* går dit och sätter sig, teleporteras inte */let h=0,x=P.x,y=P.y;const f=new Set();for(let i=0;i<120&&P.gor&&P.gor.fas!=="sitt";i++){update(.05);f.add(P.gor&&P.gor.fas);h=Math.max(h,Math.hypot(P.x-x,(P.y-y)*KZ));x=P.x;y=P.y}ok(h<9&&f.has("ga")&&f.has("ner"),"teleporteras till stolen "+h+[...f])}vant(1);ok(P.gor&&P.gor.fas==="sitt","sitter inte");DAGS.res();let h=0,x=P.x,y=P.y;for(let i=0;i<40;i++){update(.05);h=Math.max(h,Math.hypot(P.x-x,(P.y-y)*KZ));x=P.x;y=P.y}ok(!P.gor&&h<14,"rycker upp ur stolen "+h)}
 if(window.ERR&&ERR.length)fel.push(ERR.join().slice(0,300));return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':960,'height':540});pg.wait_for_function('window.ALLA');pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");pg.set_default_timeout(560000)
    try:r=pg.evaluate(T)
    except Exception as e:print('E',str(e)[:900],pg.evaluate("window.FEL_S"));raise SystemExit(1)
    print(r);b.close();raise SystemExit('"fel":"inga"' not in r)
