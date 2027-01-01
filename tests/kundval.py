"""Vem som kommer till luckan när få eller inga figurer är klara: hellre lugnt en stund än samma kund i ett kör, aldrig någon utan figur, och aldrig ett stopp."""
from common import *
T_='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},bas=Object.keys(TY),har0=R3.har,FK=FOLK.kund,PK=PUB.kund,FH=FOLK.har,PH=PUB.har;P.in=true;if(!G.open)hatch();
 let klara=new Set();R3.har=sp=>klara.has(sp.bl||sp.n)||klara.has("*");FOLK.kund=PUB.kund=()=>null;FOLK.har=PUB.har=()=>false;
 const tom=()=>{G.actors=[];G.queue=[];G.tasks=[];G.order=G.gral=G.ask=G.lastT=null;G.hold=0;G.tl=[];S.dag.kund={};G.spawnT=0;G.time=EKO.oppnar+60},lista=[],med=KVAL.med;KVAL.med=id=>{lista.push([T,id]);return med(id)};
 /* kunden försvinner direkt, så att det bara är valet som prövas */
 const ga=sek=>{const n=lista.length,t0=T;while(T-t0<sek){const t1=T;update(.05);if(T===t1)break;G.time=EKO.oppnar+60;if(G.queue.length){for(const c of[...G.queue])kill(c);G.queue=[];G.actors=G.actors.filter(a=>a.amb);G.order=G.ask=G.gral=null;G.hold=0;G.tasks=G.tasks.filter(t=>t.amb)}}return lista.slice(n)};
 /* 1. ingenting klart: ingen kommer, inget stannar */
 tom();let r=ga(150);ok(!r.length,"ingen figur klar men kunder kom: "+r.map(x=>x[1]));ok(mode==="spel","spelet stannade");
 /* Görans sista besök i kapitel 1 väntar också på hans figur */{const g=S.met.goran,t=G.time;S.met.goran=1;S.kap=1;tom();G.time=25*60;ok(KVAL.valj()!=="goran","Göran kom utan figur");klara.add("goran");if(!S.ach.goran)ok(KVAL.valj()==="goran","Göran kom inte fast han var klar");S.met.goran=g;G.time=t}
 /* 2. bara två figurer klara: de, och folk från gatan med samma kropp, kommer en gång var. Sedan lugnt: ingen kommer tillbaka innan det varit tomt en minut */
 klara=new Set(["simon","fred"]);tom();r=ga(1500);const ids=r.map(x=>x[1]),spA=id=>TY[id]?TY[id].sp:FOLK.person(+id.slice(1)).sp,sett=new Set();let igen=0;ok(ids.includes("simon")&&ids.includes("fred"),"de två klara kom aldrig: "+ids);
 r.forEach(([t,id],i)=>{ok(klara.has((spA(id).bas||spA(id)).bl),"någon utan figur kom: "+id);if(sett.has(id)){igen++;ok(t-r[i-1][0]>=KVALK.vila-1,id+" kom tillbaka efter bara "+(t-r[i-1][0]).toFixed(0)+" s");ok(id!==r[i-1][1]||t-r[i-1][0]>=KVALK.vila*2-1,id+" två gånger i rad för tätt")}sett.add(id)});ok(igen>0,"ingen kom tillbaka fast det var tomt länge: "+r.length);
 /* 3. en ny blir klar mitt i lugnet: den kommer direkt */
 tom();ga(1200);klara.add("isab");G.spawnT=Math.min(G.spawnT,KVALK.forsok);r=ga(KVALK.forsok+2);ok(r.length&&(spA(r[0][1]).bas||spA(r[0][1])).bl==="isab","den nya kom inte direkt: "+r.map(x=>x[1]));
 /* 4. alla stamkunder är redan i bild: det som stannade spelet förut */
 tom();klara=new Set(bas);bas.forEach((id,i)=>act(id,WX+300+i*20,470,{amb:true}));let n=0;for(let i=0;i<40;i++){const id=KVAL.valj();if(id&&!TY[id])n++}ok(!n,"okänd kund");run(cust(null));update(.05);
 /* 5. allt klart: aldrig samma två gånger */
 klara=new Set(["*"]);FOLK.kund=FK;tom();r=ga(900);const a=r.map(x=>x[1]);ok(a.length>12,"för få kunder när allt är klart: "+a.length);ok(new Set(a).size===a.length,"samma kund två gånger fast det finns nya");
 R3.har=har0;FOLK.kund=FK;PUB.kund=PK;FOLK.har=FH;PUB.har=PH;KVAL.med=med;return[fel,ids.length+' besök, varav '+igen+' en andra gång',a.length]}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':960,'height':540},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");pg.evaluate("()=>{for(let i=0;i<20;i++)update(.05);G.iz=1}");f,i,a=pg.evaluate(T_);b.close()
print('två klara:',i,'på 1500 s. Allt klart:',a,'kunder på 900 s');print('FEL:' if f else 'OK',*f,sep='\n' if f else ' ');raise SystemExit(bool(f))
