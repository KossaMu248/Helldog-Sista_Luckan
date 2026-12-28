"""Kön: särskilda kunder går inte före varandra, ingen beställning skrivs över och ingen blir stående. Affischerna på gården sitter på stolpar."""
import os,json
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)},vant=s=>{for(let i=0;i<s/.05;i++)update(.05)},till=(f,s)=>{for(let i=0;i<s/.05&&!f();i++){update(.05);G.pat=80}return f()},dag=()=>{S=S0();S.night=5;S.kap=2;S.cash=900;S.dag=nyDag();$("sheet").hidden=true;$("menu").hidden=true;start();G.iz=1;G.tl=[];G.spawnT=1e9;P.in=true;if(!G.open)hatch();vant(1)};
 /* en särskild kund väntar länge på maten, och en till kommer: den nya ställer sig bakom, och ingen beställning skrivs över */
 for(const[a,b]of[["krister","kalle"],["satan","kalle"],["kalle","krister"]]){dag();S.satan.firstEncounterCompleted=S.satan.presented=true;run(EV[a]());ok(till(()=>{if(G.ask)G.ask.res=0;return G.order&&G.order.c.id===a},90),a+" beställer inte");const O=G.order;if(!O)continue;run(EV[b]());for(let i=0;i<400;i++){update(.05);G.pat=80;O.t=60}ok(G.order===O&&G.queue[0]===O.c,b+" går före "+a);O.done="ok";G.order&&(G.order.done="ok");ok(till(()=>{if(G.ask)G.ask.res=0;if(G.order&&G.order!==O&&G.order.t<70)G.order.done="ok";return!G.queue.length},160),"kön töms inte: "+a+", "+b+": "+G.queue.map(c=>c.id))}
 /* två som bråkar om vem som stod först: går den ena i förtid går den andra också */
 dag();run(EV.ko());till(()=>G.queue.length===2,5);G.queue[0].gone=true;ok(till(()=>!G.queue.length,40),"den andra står kvar");ok(!(G.hold>0),"hold");
 /* den som gått ligger aldrig kvar i kön, och den som blir stående går till slut */
 dag();run(cust("bengt"));till(()=>G.queue.length&&at(G.queue[0]),40);const c=G.queue[0];kill(c);update(.05);ok(!G.queue.includes(c),"borta men i kön");const d=enter("sture");put(d);till(()=>at(d),40);front(d)();ok(d.wait===-1,"märks inte som framme");ok(till(()=>{if(G.ask)G.ask.res=0;if(G.strid)G.strid.temp=0;return!G.queue.includes(d)},150),"fastnar för alltid");
 /* affischerna på gården sitter på en stolpe */S.omr="skog";S.bil=1;S.dag=null;start();G.iz=1;for(const a of AFF.filter(a=>a.st)){const[X,Z]=affP(a),L=[...LAMPS.map(x=>GARD.lamp[x-WX]?GARD.lamp[x-WX]:[x-WX,186,-160]),...GARD.vast.map(x=>[x,186,-160])];ok(L.some(l=>Math.hypot(l[0]-X,l[2]-Z)<4),"affisch utan stolpe "+a.id)}S.omr="stad";
 return{F,ut:{}}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(280000);pg.on('pageerror',lambda e:fel.append((e.stack or str(e))[:400]))
    if os.path.exists(R+'/vendor/three.min.js'):pg.route('**/three.min.js',lambda r:r.fulfill(path=R+'/vendor/three.min.js',content_type='text/javascript'));pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.evaluate("window.TEST=1");pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0")
    r=pg.evaluate(JS);b.close()
fel+=r['F'];print(r['ut']);print('FEL:' if fel else 'OK',*fel,sep='\n' if fel else ' ');raise SystemExit(bool(fel))
