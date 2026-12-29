from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
from playwright.sync_api import sync_playwright
STEP="(f)=>{const g=new Function('return '+f);for(let i=0;i<3000&&!g();i++){update(.05);if(G.ask&&G.ask.who==='Roffe tänker'&&G.ask.res===null)choose(2)}for(let i=0;i<12;i++)render();hud();return g()}"
def page(p,vp,touch=False,alla=False):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=vp,has_touch=touch,is_mobile=touch,device_scale_factor=1);pg=c.new_page();pg.add_init_script("window.ERR=[];addEventListener('error',e=>ERR.push(String(e.message)));addEventListener('unhandledrejection',e=>ERR.push(String(e.reason)))");pg.set_default_timeout(150000)
    pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:print('C',m.text[:900]) if m.type in('error','warning') and 'ERR_' not in m.text and 'GPU stall' not in m.text else None)
    pg.route('**/three.min.js',lambda r:r.fulfill(path=str(ROOT/'vendor/three.min.js'),content_type='text/javascript'))
    pg.goto((ROOT/'dist/index.html').as_uri(),wait_until='domcontentloaded');pg.wait_for_function('window.BT',timeout=140000);pg.wait_for_function('window.ALLA',timeout=240000) if alla else None;print('boot',pg.evaluate('BT'));return b,pg
