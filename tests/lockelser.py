"""Det som drar Roffe från vagnen: varje lockelse går att tacka ja till, skylten hängs ut, han hamnar på fri mark och det sista steget är ett enda tryck bort. Två nej, sedan frågar ingen. Den som lockade går vidare efteråt."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},H=.05,ut={};
 const steg=(f,max=3000,varje)=>{for(let i=0;i<max&&!f();i++){if(G.iz!==1)G.iz=1;update(H);G.spawnT=1e9;varje&&varje()}return!!f()};
 const dag=(skog,bil)=>{S=S0();S.night=8;S.kap=2;S.met.pant=1;S.satan.presented=1;S.satan.firstEncounterCompleted=1;S.vad=1;S.pass="natt";S.film={pant:1,hund:1,mask:1};if(bil||skog)S.bil=1;if(skog)S.omr="skog";start();G.tl=[];G.spawnT=1e9;G.iz=1;G.nemCd=1e9;G.time=22.6*60;P.in=true;P.x=WX+18;if(!G.open)hatch();S.stock.korv=20;S.stock.brod=20;renderCook();steg(()=>0,40)};
 /* det sista steget: vad E gör där han hamnar */
 const VAD={dans:/^Dansa/,bord:/Sätt dig/,gransd:/Prata med/,buss:/Kliv på bussen/,garage:/Titta på bilen/,gard:/Bilen/,fiske:/Fiska|spö|Kasta/i,bastu:/[Bb]astu|[Bb]asta/,torn:/steg|torn/i};
 for(const l of LOCKA.L){dag(l.skog,l.id==="gard");let kan=false;try{kan=l.kan()}catch(e){fel.push(l.id+" "+e.message)}ok(kan,l.id+": kan inte hända");if(!kan)continue;const c0=S.cash;ok(LOCKA.borja(l.id),l.id+": börjar inte");
  let tf=0;const fr=steg(()=>G.ask,1200,()=>{tf+=H});ok(fr&&G.ask.opts.length===2,l.id+": ingen fråga");if(!fr)continue;G.ask.res=0;ok(steg(()=>!P.in,200),l.id+": han går inte");ok(G.snart,l.id+": skylten hänger inte ute");
  steg(()=>0,12);const p0=[P.x-WX,Z0(P.y)];ok(NEM.fri(p0[0],p0[1],12),l.id+": står i något "+p0.map(Math.round));let n=null,f=0;steg(()=>{const q=near();if(q){n=q.n;if(VAD[l.id]&&VAD[l.id].test(n))f=1}if(l.id==="skal")f=FEST.nu||G.ask?1:f;return f},200);
  if(VAD[l.id]||l.id==="skal")ok(f,l.id+": sista steget saknas, E säger "+n);ut[l.id]=[...p0.map(Math.round),n,Math.round(tf)];ok(S.cash>=c0,l.id+": kostar pengar");
  if(l.id==="bas")ok(Math.hypot(p0[0]-STIG.rejv.X,p0[1]+1900)<1150&&REJV.pa(),"bas: för långt bort");
  /* han går därifrån, och den som lockade släpps */if(G.ask)G.ask.res=-1;P.x=WX+(l.skog?-200:p0[0]<0?300:-500);P.y=412+150/KZ;ok(steg(()=>!LOCKA.nu,400,()=>{if(G.ask)G.ask.res=-1}),l.id+": tar aldrig slut");ok(!G.lockB,"biljetten ligger kvar");if(!l.skog)ok(!FOLK.L.some(p=>p.han&&p.nu&&p.nu.k==="väntar"),l.id+": någon står kvar");else steg(()=>!SALJ.some(a=>a.lan),900),ok(!SALJ.some(a=>a.lan)&&Math.abs(SALJ[0].x-WX-GARD.stand[0][0]+74)<4,l.id+": Arne är inte tillbaka")}
 /* två nej, sedan frågar ingen */
 dag();for(let i=0;i<2;i++){LOCKA.borja("garage");ok(steg(()=>G.ask,1200),"nej "+i);if(G.ask)G.ask.res=1;ok(steg(()=>!LOCKA.nu,400)&&P.in,"ett nej är inte ett nej")}ok(LOCKA.s().nej===2,"nejen räknas inte "+LOCKA.s().nej);LOCKA.borja("garage");let fraga=0;ok(steg(()=>!P.in,1500,()=>{if(G.ask)fraga=1}),"tvånget");ok(!fraga,"frågar ändå");ok(LOCKA.s().nej===0,"nollas inte");
 /* telefonen som inte frågar */dag();LOCKA.borja("dans","tvang");ok(steg(()=>G.ask&&G.ask.opts.length===1,300),"telefonen");ok(steg(()=>!P.in,400),"telefonen utan val");
 /* av sig själv: efter en stund i vagnen, aldrig mitt i något */
 window.LOCKTEST=1;dag();G.pat=100;let t=0;steg(()=>LOCKA.nu,8000,()=>{t+=H;G.pat=100;G.time=22.6*60});ut.forsta=Math.round(t);ok(LOCKA.nu&&t>LOCKT.efter-5&&t<LOCKT.efter+120,"kommer inte av sig själv "+t);dag();LOCKA.iV=1e3;G.lag="jakt";steg(()=>LOCKA.nu,60);ok(!LOCKA.nu,"mitt i en jakt");G.lag=null;
 {dag();let n=0;for(let i=0;i<LOCKT.natt+2;i++){LOCKA.iV=1e3;if(steg(()=>LOCKA.nu,400,()=>{G.time=22.6*60})){n++;steg(()=>!LOCKA.nu,2600,()=>{if(G.ask)G.ask.res=-1;G.time=22.6*60});P.in=true;P.x=WX+18;G.snart=null;LOCKA.s().nej=0}}ok(n===LOCKT.natt,"så många på en natt: "+n)}window.LOCKTEST=0;
 /* raderna tar slut: då är det tyst, inget kraschar */ok(say(P,null)===0,"tom replik");for(let i=0;i<12;i++)roffe(NYRAD("lockT",["a","b"]));
 /* sparningen */S.lock.nej=1;const o=JSON.parse(JSON.stringify(S));ok(o.lock&&o.lock.nej===1,"sparas inte");
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));print(pg.evaluate("JSON.stringify(DG.fel)"));b.close()
