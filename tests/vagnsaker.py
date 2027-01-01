"""Sakerna på vagnarna (vagnprylar.js): inget på disken står i något annat, allt står på disken, och det som syns följer spelet: såsens nivå, reserven, bröden, kaffet, det trasiga och såserna på maten."""
from common import *
JS=r'''(v)=>{const fel=[],ok=(a,t)=>{if(!a)fel.push("vagn "+v+": "+t)},ut={};let t=1e6;performance.now=()=>t;const rita=n=>{for(let i=0;i<n;i++){t+=40;render()}};
 S=Object.assign(S0(),{vagn:v,night:2,stock:{korv:30,burgare:20,brod:30}});for(const k in UPS)if(k!=="flaska")S.up[k]=1;S.live={...S.live,ag:1};S.film={pant:1,kast1:1,mask:1,hund:1};document.getElementById("sheet").hidden=true;document.body.classList.remove("bokslut");start();G.tl=[];G.nemCd=1e9;G.spawnT=1e9;G.iz=1;P.in=true;if(!G.open)hatch();rita(2);R3.sc.updateMatrixWorld(true);
 const Q=R3.saker(),box=o=>new THREE.Box3().setFromObject(o),L=[["ketchup",Q.sas[0]],["senap",Q.sas[1]],["stark",Q.sas[2]],["grill",Q.grill],...["stor","tang","servett","kort","dricks","svar","spade","korv","mobil","strom","kassa"].map(k=>[k,Q[k]])].filter(([,o])=>{let s=o;while(s){if(!s.visible)return false;s=s.parent}return true}).map(([n,o])=>{const b=box(o);if(n==="grill"&&v>1){/* handtagen på gavlarna räknas inte */b.min.x+=2.6;b.max.x-=2.6}return[n,b]});
 ut.antal=L.length;/* skaften ligger snett, så lådorna får gå in lite i varandra */const TAL=2.2;for(let i=0;i<L.length;i++){const[a,A]=L[i];ok(A.min.y>87.5&&A.min.y<92.5,a+" står inte på disken, y "+A.min.y.toFixed(1));ok(A.min.x>LA.x0-7&&A.max.x<LA.x1+12,a+" utanför disken");for(let j=i+1;j<L.length;j++){const[b,B]=L[j],d=Math.min(...["x","y","z"].map(k=>Math.min(A.max[k],B.max[k])-Math.max(A.min[k],B.min[k])));ok(d<TAL,a+" står i "+b+" "+d.toFixed(1))}}
 /* såsen */S.sas.ketchup=[4,2];S.sas.senap=[0,0];S.sas.stark=[8,1];rita(1);const n=k=>Q.sas[k].sas.U.niv.value;ok(n(0)>6&&n(0)<14,"halva flaskan "+n(0));ok(n(1)<0,"tom flaska");ok(n(2)>20,"full flaska");ok(Q.reserv.map(r=>r.filter(g=>g.visible).length).join()==="2,0,1","reserven "+Q.reserv.map(r=>r.filter(g=>g.visible).length));
 /* bröden */const br=()=>Q.brod.filter(o=>o.visible).length,b1=br();S.stock.brod=0;rita(1);ok(b1>=3&&br()===0,"bröden "+b1+" "+br());S.stock.brod=2;rita(1);ok(br()===1,"två bröd kvar "+br());
 /* trasigt */smu().grill=1;smu().terminal=1;rita(1);ok(Math.abs(Q.grill.rotation.z)>.02,"grillen står rak");ok(v<3||Q.kort.lut.rotation.z>.3,"kortläsaren");S.dag.smuts=null;rita(1);ok(!Q.grill.rotation.z,"grillen blir inte hel");
 /* såserna på maten följer brickan, och kunden får samma */G.slots=G.slots.map(()=>null);G.tray={bread:true,s:["senap"],it:{k:"korv",a:.9,b:.9,f:true}};CK[0]=LA.GX;P.act=null;P.actT=0;rita(3);const o=R3.grip().m.arms.map(r=>r.it.dog).find(o=>o&&o.visible);ok(o&&o.S_&&o.S_.senap.visible&&!o.S_.ketchup.visible&&!o.S_.stark.visible,"såsen på korven");
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':240,'height':160});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()")
    for v in(1,2,3,4):print(pg.evaluate(JS,v),flush=True)
    """en stulen tång betyder fingrarna: långsammare, och tålamodet kostar"""
    r=pg.evaluate("()=>{S.sak={};NEM.sk('tang').st='CARRIED';G.slots=G.slots.map((s,i)=>i<2?{k:'korv',a:.9,b:0,f:false}:null);G.hand=0;G.pat=80;slot(0);const a=[G.slots[0].f,G.pat];slot(1);const b=G.slots[1].f;S.sak={};slot(1);return[a[0],a[1]<80,b,G.slots[1].f]}");print('stulen tång:',r,'' if r==[True,True,False,True] else '"fel": ["fingrarna"]')
    b.close()
