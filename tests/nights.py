"""Automatspelare: spelar tre hela kvällar och skriver ut resultatet. Väntar tills alla figurer är byggda (alla=True): utan figur kommer ingen kund, och då blir kvällarna nästan tomma."""
from common import *
BOT='''(nights)=>{const out=[];let stuck=[];for(let N=0;N<nights;N++){let i=0,ls=0,li=0;const st=S.night;while(mode==="spel"&&i<60000){update(.05);i++;if(i%200===0){hud();}
  if(G.sN!==ls){ls=G.sN;li=i}if(i-li>2600&&!stuck[N]&&!G.closing)stuck[N]=JSON.stringify([st,G.time/60,G.queue.map(c=>[c.id,c.say]),G.hold,G.ask&&G.ask.who]);
  if(!P.in&&!P.lock&&!G.over&&i>100){P.in=true;renderCook()}if(P.in&&!G.open&&!G.closing)hatch();if(G.closing&&G.open&&i%700===0)hatch();
  if(G.ask&&G.ask.res===null&&G.ask.t<G.ask.d-1.5&&Math.random()<.03)choose(Math.random()*G.ask.opts.length|0);
  if(G.ket<=0&&P.in&&!G.sw){if(vid("sas"))G.sw=true;else if(!P.goal)dit("sas",()=>G.sw=true)}if(G.pat<40&&G.cups)coffee();if(G.pat<30)rage();if(G.combo&&!G.combo.L&&G.combo.x>G.combo.z+.03&&G.combo.x<G.combo.z+G.combo.w)strike();
  for(const k in S.stock)if(S.stock[k]<2)S.stock[k]=8;
  const O=G.order;if(O&&!O.done&&P.in){const on=G.slots.findIndex(s=>s&&s.k===O.k&&!s.w);if(on<0&&!(G.tray&&G.tray.it)&&G.slots.includes(null))lay(O.k);
   G.slots.forEach((s,j)=>{if(s&&!s.f&&s.a>.95)slot(j);else if(s&&s.f&&s.b>.95){if(G.tray?.it)G.slots[j]=null;else slot(j)}});
   if(G.tray?.it){if(G.tray.it.k!==O.k)G.tray=null;else{if(O.bread&&!G.tray.bread)addT("brod");for(const q of O.s)if(!G.tray.s.includes(q)&&(q!=="ketchup"||G.ket>0))addT(q);give()}}}}
  out.push([st,mode,i,"serv",G.sN,"fel",G.wN,"kr",S.cash,"kvar",G.tl.length]);if(mode!=="slut")break;if(N<nights-1)document.getElementById("nk").click()}
 return JSON.stringify([out,stuck,Object.keys(S.ach).length])}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0");pg.evaluate("document.getElementById('nytt').click()");print(pg.evaluate(BOT,3));b.close()
