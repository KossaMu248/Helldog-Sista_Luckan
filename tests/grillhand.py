"""Handen vid grillen: verktygets spets ska röra biten han tar i, på alla platser på alla vagnar, och händerna och verktyget får aldrig gå ner i gallret. Mäter i världsmått. Kör: python3 tests/grillhand.py [vagn ...]"""
import sys,json
from common import *
JS=r'''(vagn)=>{window.TEST=1;const fel=[],ut={kontakt:0,varst:["",0],lagst:["",999],glid:["",0]},V=(x,y,z)=>new THREE.Vector3(x,y,z),ok=(v,t)=>{if(!v&&fel.length<14)fel.push(t)};
 let t=1e6;performance.now=()=>t;const steg=(d=.04)=>{t+=d*1000;update(d);render()};
 S=Object.assign(S0(),{vagn,night:2,stock:{korv:30,burgare:20,brod:30}});S.up.grill=1;S.film={pant:1,kast1:1,mask:1,hund:1};document.getElementById("sheet").hidden=true;document.body.classList.remove("bokslut");start();G.tl=[];G.nemCd=1e9;G.spawnT=1e9;G.iz=1;P.in=true;if(!G.open)hatch();
 const n=G.slots.length,fyll=(k,f)=>{for(let i=0;i<n;i++)G.slots[i]={k,a:.9,b:f?.9:0,f};G.warm=[];G.tray=null;G.order=null;G.pat=100};for(let j=0;j<12;j++){fyll("korv");steg(.05)}
 /* spetsen och knogarna i världen */const lage=()=>{const g=R3.grip(),m=g.m;if(!m)return null;R3.sc.updateMatrixWorld(true);const o={h:[]};for(const r of m.arms){const mesh=[r.gr,r.ha,r.kn].find(q=>q&&q.visible);if(mesh){const b=new THREE.Box3().setFromObject(mesh);o.h.push(b)}}const r=m.arms[0],k=g.verk==="spad"?"spad":"tong";if(g.verk&&g.verk!=="hand"&&r.it[k]&&r.it[k].visible){o.spets=k==="spad"?r.it[k].mitt.getWorldPosition(V(0,0,0)):V(0,-25,0).applyMatrix4(r.it[k].matrixWorld);o.b=new THREE.Box3().setFromObject(r.it[k])}o.g=g;return o};
 const koll=(namn,L)=>{if(!L)return;/* över gallret får inget gå under dess ovansida */L.h.forEach((b,i)=>{const c=b.getCenter(V(0,0,0));if(paGrill(c.x,c.z)&&c.z>-67){if(b.min.y<ut.lagst[1])ut.lagst=[namn+" hand "+i,+b.min.y.toFixed(1)];ok(b.min.y>GRH.galler-1.2,`${namn}: hand ${i} i gallret, y ${b.min.y.toFixed(1)}`)}});if(L.b)ok(L.b.min.y>GRH.galler-1.6,`${namn}: verktyget i gallret, y ${L.b.min.y.toFixed(1)}`)};
 for(const k of["korv","burgare"])for(const upp of[0,1])for(let i=0;i<n;i++){fyll(k,!!upp);CK[0]=LA.GX;P.act=null;P.actT=0;P.mal=null;for(let j=0;j<4;j++){steg(.05);koll("vila "+k+i,lage())}slot(i);const namn=`vagn ${vagn} ${upp?"tar upp":"vänder"} ${k} ${i}`;let tog=0;
   for(let j=0;j<40&&P.actT>0;j++){steg(.045);const L=lage();koll(namn,L);const v=1-P.actT/P.act0;if(!L||!L.spets)continue;/* medan greppet sitter */if(v>GRH.griff&&v<(upp?GRH.kast:GRH.slapp)-.04){const b=upp?L.g.ly.find(q=>q.visible):L.g.gi[i];if(!b||!b.visible){ok(0,namn+": biten syns inte");continue}const d=L.spets.distanceTo(b.position);tog=Math.max(tog,d);ut.kontakt++}}
   if(tog>ut.varst[1])ut.varst=[namn,+tog.toFixed(1)];ok(tog>0&&tog<5.5,`${namn}: ${tog.toFixed(1)} från biten`)}
 /* lägga på, brödet, såserna och det färdiga */fyll("korv",true);for(const[namn,f,mal]of[["lägger på",()=>{G.slots[0]=null;lay("korv")},0],["brödet",()=>addT("brod"),1],["senapen",()=>addT("senap"),1],["det färdiga",()=>{G.tray=null;G.warm=[{k:"korv",a:.9,b:.9,f:true}];take("korv")},1]]){CK[0]=namn==="lägger på"?LA.GX:namn==="brödet"?ST.brod[0]:namn==="senapen"?ST.sas[0]:ST.klart[0];for(let j=0;j<6;j++)steg();f();let m=99;for(let j=0;j<30&&P.actT>0;j++){steg(.03);const L=lage();koll(namn,L);if(mal&&L&&P.mal){const h=L.h[0];if(h)m=Math.min(m,h.distanceToPoint(V(...P.mal.p)))}}if(mal){ok(m<7,`vagn ${vagn} ${namn}: handen ${m.toFixed(1)} ifrån`);ut[namn]=+m.toFixed(1)}}
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':240,'height':160});
    # utan skuggor går det fem gånger fortare, och måtten är desamma
    pg.evaluate("localStorage.setItem('sistaluckan.grafik','saker')");pg.reload(wait_until='domcontentloaded');pg.wait_for_function('window.BT');pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()")
    for v in [int(a) for a in sys.argv[1:]] or [1,2,3,4]:print(pg.evaluate(JS,v),flush=True)
    b.close()
