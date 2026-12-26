"""Bilder av människa, lugna sig och hund: h1-h4.png"""
from common import *
with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()")
    pg.evaluate("()=>{G.actors=[];for(let i=0;i<8;i++){update(.05);render()}K.down=true;for(let i=0;i<8;i++){update(.03);render()}K.down=false;P.sayT=0;for(let i=0;i<6;i++)render();hud()}");pg.screenshot(path='h1.png')
    pg.evaluate("()=>{G.actors=[];G.tl=[];G.spawnT=9999;P.in=true;renderCook();hatch();run(cust('sture'))}")
    pg.evaluate(STEP,"!!G.ask&&G.ask.t<8");pg.screenshot(path='h2.png')
    pg.evaluate("()=>{choose(0);for(let i=0;i<300&&!G.order;i++)update(.05);G.pat=20;rage();for(let i=0;i<5;i++){update(.05);render()}hud()}");pg.screenshot(path='h3.png')
    print(pg.evaluate("()=>{const a=P.sp.dog;G.combo=null;run(helldog());for(let i=0;i<16;i++){update(.05);render()}hud();return a}"));pg.screenshot(path='h4.png')
    print(pg.evaluate("()=>{for(let i=0;i<400;i++)update(.05);return !P.sp.dog}"));b.close()
