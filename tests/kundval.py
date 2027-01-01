"""Vem som kommer till luckan när alla redan är i bild: det blir alltid en kund, och alltid någon med en figur."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},bas=Object.keys(TY),alla=[...bas,...KVAL.nya],figur=id=>!!(id&&(SP[id]||TY[id]&&TY[id].sp)),kropp=id=>KVAL.kropp(TY[id].sp),har=R3&&R3.har;
 P.in=true;hatch();
 const scen=(ids,o)=>{G.actors=[];G.queue=[];G.tasks=[];G.order=G.gral=G.ask=null;G.hold=0;G.tl=[];S.dag.kund={};ids.forEach((id,i)=>act(id,WX+300+i*20,470,o(i)))};
 const prova=(namn,ids,o,villkor)=>{for(let i=0;i<60;i++){scen(ids,o);const id=KVAL.valj();if(!figur(id)){ok(0,namn+": ingen figur, id "+id);return}if(villkor&&!villkor(id)){ok(0,namn+": fel person, "+id);return}}};
 for(const[lage,byggd]of[["inget byggt",()=>false],["allt byggt",()=>true]]){if(R3)R3.har=byggd;const FK=FOLK.kund,PK=PUB.kund;FOLK.kund=PUB.kund=()=>null;
  /* alla i TY är ute och går, och några är på väg därifrån: det som stannade tests/nights.py */
  const strax=i=>({amb:true,gone:i%2===0});
  if(lage==="inget byggt")prova(lage+", hela TY i bild",bas,strax,id=>!G.actors.some(a=>a.id===id&&!a.gone));else prova(lage+", hela TY i bild",bas,strax);
  prova(lage+", hela TY på gatan",bas,()=>({amb:true}));
  /* ingen som redan står i kön och ingen med samma kropp som någon där */
  const ko=bas.slice(0,3);prova(lage+", tre i kön",bas,i=>({amb:i>2}),id=>!ko.includes(id)&&(/^f\\d+$/.test(id)||!ko.some(k=>kropp(k)===kropp(id))));
  /* och när precis alla namngivna är ute */
  prova(lage+", alla namngivna i bild",alla,i=>({amb:i>2}),id=>!ko.includes(id));
  FOLK.kund=FK;PUB.kund=PK}
 /* hela vägen: kunden ställer sig i kön, och det blir en och inte fler */
 if(R3)R3.har=()=>false;scen(bas,i=>({amb:true,gone:i%2===0}));{const f0=FOLK.har,p0=PUB.har;FOLK.har=PUB.har=()=>false;run(cust(KVAL.valj()));G.spawnT=1e9;update(.05);FOLK.har=f0;PUB.har=p0}
 ok(G.queue.length===1&&!!G.queue[0].sp,"en kund i kön: "+G.queue.length);if(R3)R3.har=har;
 return JSON.stringify(fel.length?{fel}:"ok")}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");s=pg.evaluate(T);print(s);b.close();raise SystemExit(s!='"ok"')
