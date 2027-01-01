"""Platserna på taket: vid frukostbordet och vid elden går Roffe till sitsen och sitter på den, inte i luften."""
from common import *
T=r"""()=>{const fel=[],ut=[];S.night=6;S.kap=3;S.vad=1;S.dag=nyDag();R3.kyrka();S.tak.upp=1;for(const[k,rum,x,z,f]of[["frukost","tak",217,-175,()=>TAK.frukost()],["eld","loft",110,-150,()=>{const q=KYBL.nara();if(!q||!/elden/.test(q.n))fel.push("ingen knapp vid elden");else q.f()}]]){KYBL.avbryt();G.ask=null;TAK.ga(rum,x,z,0);for(let i=0;i<6;i++)update(.05);f();const b=BNK.STOLAR[k];
 for(let i=0;i<16;i++)update(.05);for(let i=0;i<12;i++)render();if(!P.sitt||P.sitt.u<1){fel.push(k+": sitter inte");continue}const d=Math.hypot(P.x-WX-KYBL.ax(rum,b.x0),Z0(P.y)-b.z),q=R3.sitKoll(P,b);ut.push([k,+d.toFixed(1),q&&q.glapp]);if(d>2)fel.push(k+": sitter "+d.toFixed(0)+" från sitsen");if(!q||Math.abs(q.glapp)>2.2)fel.push(k+": svävar "+(q&&q.glapp))}return[fel,ut]}"""
with sync_playwright() as p:
    b,pg=page(p,{'width':960,'height':540},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");pg.evaluate("()=>{for(let i=0;i<20;i++)update(.05);G.iz=1;G.tl=[]}");f,u=pg.evaluate(T);b.close()
print(u);print('FEL:' if f else 'OK',*f,sep='\n' if f else ' ');raise SystemExit(bool(f))
