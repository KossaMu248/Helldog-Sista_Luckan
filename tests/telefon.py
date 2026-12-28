"""Roffes telefon (telefon.js) och testmenyns flikar."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ark=()=>$("ark"),q=s=>ark().querySelector(s);
 const dag=(o={})=>{$("sheet").hidden=true;ark().innerHTML="";document.body.classList.remove("bokslut");S=Object.assign(S0(),{night:3,cash:300},o);S.kommun.sist=3;$("menu").hidden=true;start();G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;for(let i=0;i<4;i++)update(.05)};
 try{dag();tele();ok(mode==="paus"&&ark().classList.contains("tlf")&&q(".lhand.fram")&&$("tKl").textContent===kl(visTid(G.time|0),":"),"hemskärmen");ok(!q('[data-kf="live"]')&&!q('[data-kf="vader"]'),"visar det som inte är upplåst");
  unsheet();ok(mode==="spel"&&$("sheet").hidden,"stängs inte");S.live.ag=1;S.vad=1;testSkuld(120,1);tele();ok(q('.appk[data-kf="live"]')&&q('.appk[data-kf="vader"]')&&q('.appk[data-kf="inkorg"] .ant'),"appar som saknas");
  for(const k of[...ark().querySelectorAll(".appk")].map(b=>b.dataset.kf)){tele();q(`.appk[data-kf="${k}"]`).click();ok(q("h2")&&!/undefined|NaN|\\[object/.test(ark().textContent)&&ark().dataset.v===k,"appen "+k);ok($("lurS").scrollWidth<=$("lurS").clientWidth+1,"för bred: "+k);q('[data-kf="hem"]').click();ok(ark().dataset.v==="hem","hem från "+k)}
  teleTill("live");ok($("teLive"),"ingen sändknapp");unsheet();ok(mode==="spel","kvar i telefonen");
  /* i dagsavslutet: bara kommunens appar, och stäng går tillbaka */S.vad=0;dag();endNight();visaDag();$("kPost").click();ok(ark().dataset.v==="fakturor"||ark().dataset.v==="inkorg","posten");q('[data-kf="hem"]').click();ok(ark().querySelectorAll(".appk").length===6&&!$("tKl"),"hem i dagsavslutet");$("clT").click();ok(mode==="slut"&&document.body.classList.contains("bokslut")&&$("nk"),"tillbaka till dagsavslutet");
  /* testmenyn */dag();TOPP_.clear();testmeny();const F=[...ark().querySelectorAll(".tfl")],n=TEST().filter(g=>typeof g!=="string");ok(F.length===n.length&&new Set(n.map(g=>g[0])).size===n.length&&F.every(d=>!d.open),"flikarna");ok(n.every(g=>g[1].length&&g[1].every(e=>typeof e[0]==="string"&&typeof e[1]==="function")),"knappar utan funktion");
  const i=n.findIndex(g=>g[0]==="Kvällen"),b=[...F[i].querySelectorAll("button")].find(b=>/Hettan/.test(b.textContent));F[i].open=true;b.click();ok(!$("tKor").disabled&&/1 vald/.test(F[i].textContent),"valet syns inte");$("tKor").click();ok(G.heat===90&&mode==="spel","Kör gör inget");MORAL.slutProv();SAT.slutProv();KOM.slutProv();
  testmeny();$("tAlla").click();ok([...ark().querySelectorAll(".tfl")].every(d=>d.open)!==[...ark().querySelectorAll(".tfl")].every(d=>!d.open),"alla flikar");unsheet()
 }catch(e){fel.push(String(e.stack).slice(0,600))}return JSON.stringify({fel:fel.length?fel:"inga"})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
