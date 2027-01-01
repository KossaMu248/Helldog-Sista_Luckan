"""Förklaringarna första gången: varje ruta kommer när saken händer, pausar spelet, går inte att klicka bort av misstag och visas aldrig två gånger."""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""async()=>{const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)},vila=ms=>new Promise(r=>setTimeout(r,ms)),ny=()=>{S=S0();S.night=3;S.kap=2;S.cash=900;S.dag=nyDag();start();G.iz=1;G.tl=[];G.spawnT=1e9;for(let i=0;i<20;i++)update(.05)},upp=()=>!$("sheet").hidden&&$("ark").classList.contains("forsta"),rub=()=>upp()?$("ark").querySelector("h2").textContent:"";
 ok(Object.keys(FORSTA).every(k=>FORSTA[k].n&&FORSTA[k].v&&FORSTA[k].h&&FORSTA[k].gor(true)&&FORSTA[k].gor(false)),"text saknas");window.FORSTATEST=1;
 const prov=async(id,f,vak)=>{window.FORSTATEST=0;ny();foS={};for(const k in FORSTA)if(k!==id)foS[k]=1;window.FORSTATEST=1;f();let n=0;/* stölden tar 40 till 46 sekunder */while(!upp()&&n++<1400)update(.05);ok(rub()===FORSTA[id].n,id+": ingen ruta ("+rub()+")");if(!upp())return;ok(mode==="paus","pausar inte "+id);$("cl").click();ok(upp(),"stängs direkt "+id);await vila(600);$("cl").click();ok(!upp()&&mode==="spel","stängs inte "+id);for(let i=0;i<30&&!upp();i++)update(.05);ok(!upp(),"kommer två gånger "+id);ok(JSON.parse(localStorage.getItem(FOK))[id],"sparas inte "+id)};
 const kund=()=>{const c=enter("sture");nyKund(c);c.x=WX-75;c.tx=c.x;G.queue.push(c);P.in=true;if(!G.open)hatch();return c};
 await prov("ilska",()=>{kund();G.pat=20;for(let i=0;i<40;i++)update(.05);if(G.ask)G.ask.res=0;update(.05);G.ask=null;rage(1)});
 await prov("kok",()=>{const c=kund();run(kokar(c))});
 await prov("vild",()=>{G.actors=[];P.in=false;P.beast=9;P.beast=0;S.film.hund=1});
 await prov("vittne",()=>{const c=kund();run(ringer(c))});
 await prov("forhor",()=>testPolis(forhor));await prov("jakt",()=>testPolis(jakt));await prov("polis",()=>run(polis(1)));
 await prov("kol",()=>G.kol.push({x:WX+200,y:440,m:1,t:0,k:0,r:1}));
 await prov("strid",()=>testStrid("ketchup",60));
 await prov("hetta",()=>{P.in=true;G.heat=70});await prov("sas",()=>{P.in=true;S.sas.ketchup=[0,0]});
 await prov("snart",()=>{kund();S.stock.korv=2;S.stock.burgare=1;G.warm=[]});
 await prov("full",()=>{G.full=.8});await prov("live",()=>testSand());await prov("stang",()=>{P.in=true;G.time=EKO.stanger-50});
 await prov("stold",()=>testRosa("stold","ketchup"));
 await prov("fiske",()=>{S.bil=1;testRes("skog");G.iz=1;P.in=false;P.x=WX-290;P.y=412+950/KZ;GOR.start("fiska")});await prov("bastu",()=>{S.bil=1;testRes("skog");G.iz=1;P.in=false;P.x=WX+974;P.y=412+676/KZ;GOR.start("bastu")});
 ok(Object.keys(FORSTA).every(k=>FOBILD[k]&&FOBILD[k].r.every(r=>FOP[r[0]])),"bild saknas");await prov("vadupp",()=>{S.vad=0;S.bil=1;testRes("skog");G.iz=1});
 await prov("gard",()=>{S.bil=1;S.omr="skog";P.in=false});
 /* knapparna släpps, så att han inte springer vidare */ny();foS={};K.right=true;G.full=.8;for(const k in FORSTA)if(k!=="full")foS[k]=1;update(.05);ok(upp()&&!K.right,"tangenten sitter kvar");await vila(600);unsheet();
 /* inga rutor när allt är sett, och pausmenyn kan visa dem igen */paus();$("foI").click();ok(!foL().full,"visa igen");unsheet();window.FORSTATEST=0;return F}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(240000);pg.on('pageerror',lambda e:fel.append((e.stack or str(e))[:400]))
    if os.path.exists(R+'/vendor/three.min.js'):pg.route('**/three.min.js',lambda r:r.fulfill(path=R+'/vendor/three.min.js',content_type='text/javascript'));pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.evaluate("window.TEST=1");pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0")
    fel+=pg.evaluate(JS);b.close()
print('FEL:' if fel else 'OK',*fel,sep='\n' if fel else ' ');raise SystemExit(bool(fel))
