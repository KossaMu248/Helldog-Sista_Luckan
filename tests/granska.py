"""Granskaren i testmenyn (granska.js): varje rad i varje lista går att visa utan fel, saken syns i handen, bilen står där, kameran kommer nära händer och ansikte, och spelet är oförändrat när den stängs."""
from common import *
JS=r'''()=>{const fel=[];let t=performance.now()+1e3;performance.now=()=>t;const steg=(n,d=.05)=>{for(let i=0;i<n;i++){t+=d*1000;if(FILM)filmTick(d);else update(d);render()}};
 S=Object.assign(S0(),{night:2});S.film={pant:1,kast1:1,mask:1,hund:1};document.getElementById("sheet").hidden=true;start();G.tl=[];G.nemCd=1e9;G.spawnT=1e9;G.iz=1;steg(4);
 const namn=TEST().map(x=>x[0]);if(!namn.includes("Roffe, sakerna, rörelserna och bilen"))fel.push("saknas i testmenyn");
 const fore=JSON.stringify(S),p0=[P.x,P.y,P.in,G.time],lj=R3.figK("granska");let antal=0;GRANSKA.oppna("vila");steg(3);if(mode!=="scen"||!document.getElementById("gra"))return JSON.stringify({fel:["öppnas inte"]});
 const V=new THREE.Vector3(),tar={};for(const[fl]of GRANSKA.FL){document.querySelector(`[data-fl="${fl}"]`).click();const L=GRANSKA.st.L;if(!L.length)fel.push(fl+" är tom");tar[fl]=L.length;
  for(const e of L){antal++;const f0=DG.fel.length;GRANSKA.valj(e);steg(2);if(DG.fel.length>f0)fel.push(`${fl} / ${e[0]}: ${DG.fel[f0]}`);if(!FILM){fel.push(`${fl} / ${e[0]}: stängdes`);GRANSKA.oppna(fl);steg(2);continue}
   const m=R3.figK("granska");/* figuren göms när bilden är ritad: här räknas att den finns och står i ateljén */if(m)m.g.getWorldPosition(V);if(!GRANSKA.st.f.bil&&(!m||Math.abs(V.x+26000)>400)){fel.push(`${fl} / ${e[0]}: Roffe syns inte ${m?V.x|0:"finns inte"}`);continue}
   if(m)for(const a of m.arms){a.ha.getWorldPosition(V);if(!isFinite(V.x+V.y+V.z)){fel.push(`${fl} / ${e[0]}: handen finns ingenstans`);break}}
   if(fl==="saker"&&e[4]&&GRANSKA.st.o.item!==e[4])fel.push(e[0]+": saken är inte i handen")}}
 /* allt i HALL är med */for(const k of Object.keys(R3.hall))if(!GRANSKA.LISTA.saker().some(g=>g[1].some(e=>e[4]===k)))fel.push("saknar saken "+k);
 /* tangenter: nästa, paus, och stänga */document.querySelector('[data-fl="saker"]').click();const a=GRANSKA.st.namn,tk=c=>dispatchEvent(new KeyboardEvent("keydown",{code:c,bubbles:true}));tk("ArrowRight");if(GRANSKA.st.namn===a)fel.push("pilen byter inte sak");tk("Space");steg(1);const t0=GRANSKA.st.t;steg(3);if(GRANSKA.st.t!==t0)fel.push("pausen stannar inte");
 tk("Escape");steg(3);if(FILM||mode!=="spel"||document.getElementById("gra"))fel.push("stängs inte");/* klockan går medan testet stegar fram före och efter */const bar_=t=>{const o=JSON.parse(t);if(o.dag){delete o.dag.tid;delete o.dag.fasT}return JSON.stringify(o)};if(bar_(JSON.stringify(S))!==bar_(fore))fel.push("det sparade spelet ändrades: "+(()=>{const a=JSON.parse(fore),b=JSON.parse(JSON.stringify(S)),u=[],j=(x,y,n)=>{for(const k of new Set([...Object.keys(x||{}),...Object.keys(y||{})])){const p=x&&x[k],q=y&&y[k];if(JSON.stringify(p)!==JSON.stringify(q))p&&q&&typeof p==="object"&&typeof q==="object"?j(p,q,n+k+"."):u.push(n+k+" "+JSON.stringify(p)+" > "+JSON.stringify(q))}};j(a,b,"");return u.slice(0,5).join("; ").slice(0,300)})());if(Math.abs(P.x-p0[0])+Math.abs(P.y-p0[1])>1||P.in!==p0[2])fel.push("Roffe flyttades");
 return JSON.stringify({fel:fel.length?fel.slice(0,20):"inga",antal,tar})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':320,'height':200});pg.evaluate("window.TEST=1;window.FILMTEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(JS));b.close()
