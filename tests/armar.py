"""Armarna får inte gå genom kroppen: mäter alla figurer i alla stillastående poser mot kroppens form (armKoll i gfx.js)."""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{const F=[],o={n:0,fore:0,efter:0,varst:["",0]};for(const[k,s]of Object.entries(SP).concat(Object.entries(TY).map(([k,t])=>[k,t.sp]))){if(s.dog||!R3.har(s))continue;for(const[p,a,k0,k1]of R3.armProv(s)){o.n++;o.fore+=k0;o.efter+=k1;if(k1>o.varst[1])o.varst=[k+" "+p,k1];if(!isFinite(k1)||k1>(/roffe/.test(k)&&p==="kvast"?14:4))F.push(`${k} ${p}: armen går ${k1.toFixed(1)} in i kroppen`)}}
 if(o.n<600)F.push("för få figurer mätta: "+o.n);/* i spelet: poserna används utan fel */for(const p of["cross","belly","hips","hold","tend"]){const a=act("sture",WX-200,460);a.arm=a.arm2=p;a.tend=[0,30];for(let i=0;i<4;i++){update(.05);render()}G.actors.splice(G.actors.indexOf(a),1)}return[F,o]}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(240000);pg.on('pageerror',lambda e:fel.append((e.stack or str(e))[:300]))
    if os.path.exists(R+'/vendor/three.min.js'):pg.route('**/three.min.js',lambda r:r.fulfill(path=R+'/vendor/three.min.js',content_type='text/javascript'));pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.evaluate("window.TEST=1");pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0");pg.evaluate("()=>{S=S0();S.dag=nyDag();start();G.iz=1;G.tl=[];G.spawnT=1e9;for(let i=0;i<20;i++)update(.05)}")
    f,o=pg.evaluate(JS);fel+=f;b.close()
print(o);print('FEL:' if fel else 'OK',*fel,sep='\n' if fel else ' ');raise SystemExit(bool(fel))
