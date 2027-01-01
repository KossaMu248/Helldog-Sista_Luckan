"""Helskärm: knappen i pausmenyn och startmenyn slår på och av, och Esc som lämnar helskärmen pausar spelet."""
from common import *
with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.wait_for_function('window.ALLA');fel=[];pa=lambda:pg.evaluate("HEL.pa()");v=lambda:pg.wait_for_timeout(700)
    def ok(x,t):
        if not x:fel.append(t)
    ok(pg.locator('#helA').is_visible(),'ingen knapp i startmenyn');pg.click('#helA');v();ok(pa() and 'på' in pg.inner_text('#helA').lower(),'startmenyn slår inte på');pg.click('#helA');v();ok(not pa(),'startmenyn slår inte av')
    if __import__('os').environ.get('BILD'):pg.screenshot(path='/tmp/hel0.png')
    pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0");pg.evaluate("document.getElementById('nytt').click();G.iz=1;for(let i=0;i<20;i++)update(.05);paus()")
    pg.click('#helB');v();ok(pa() and pg.inner_text('#helB').lower()=='på','pausmenyn slår inte på')
    if __import__('os').environ.get('BILD'):pg.locator('#helB').scroll_into_view_if_needed();pg.screenshot(path='/tmp/hel1.png')
    pg.click('#helB');v();ok(not pa() and pg.evaluate("mode")=='paus','av med knappen ska stanna i menyn')
    pg.click('#helB');v();pg.evaluate("unsheet()");ok(pg.evaluate("mode")=='spel','tillbaka i spelet');pg.evaluate("document.exitFullscreen()");v();ok(pg.evaluate("mode")=='paus','spelet pausas inte när helskärmen lämnas')
    print('{"fel":["'+'","'.join(fel)+'"]}' if fel else '{"fel":"inga"}');b.close()
