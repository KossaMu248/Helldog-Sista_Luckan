"""Telefonens gränssnitt: inga knappar över varandra eller utanför bild i stående och liggande läge, klockan i telefonen visar tiden i spelet,
och knapparna på grillen sitter på rätt köttbit. Kör: python3 tests/mobil.py"""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KOLL="""()=>{const s=$('stage').getBoundingClientRect(),q=[...document.querySelectorAll('#cook button,#rad #order,#fbt button,#tbt button,#spB,#bStat,#act')].filter(e=>e.offsetWidth).map(e=>[e.id||e.title||e.textContent,e.getBoundingClientRect(),e.tagName]),u=[];
 q.forEach(([n,a,t],i)=>{if(a.left<s.left-1||a.right>s.right+1||a.top<s.top-1||a.bottom>s.bottom+1)u.push(n+' utanför');if(t==='BUTTON'&&!/^bF/.test(n)&&(a.width<36||a.height<36))u.push(n+' för liten '+a.width.toFixed()+'x'+a.height.toFixed());for(const[m,b]of q.slice(i+1))if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)u.push(n+' över '+m)});return u}"""
fel=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for vp in((393,632),(360,560),(734,284),(844,390)):
        pg=b.new_context(viewport={'width':vp[0],'height':vp[1]},has_touch=True,is_mobile=True).new_page();pg.set_default_timeout(150000);pg.on('pageerror',lambda e:fel.append(str(e)[:300]))
        lok=R+'/vendor/three.min.js'
        if os.path.exists(lok):pg.route('**/three.min.js',lambda r:r.fulfill(path=lok,content_type='text/javascript'))
        pg.route('**fonts.g**',lambda r:r.abort());pg.add_init_script("window.VAGN0=3;window.TEST=1")
        pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0")
        pg.evaluate("()=>{$('nytt').click();for(let i=0;i<60;i++)update(.05);G.iz=1;G.tl=[];G.spawnT=9999;P.in=true;if(!G.open)hatch();G.order={k:'burgare',bread:true,s:['ketchup','senap','stark'],c:P,t:50,max:60,left:2};CK[0]=52}")
        def koll(namn,js):
            pg.evaluate("s=>{eval(s);renderCook();render();hud()}",js);u=pg.evaluate(KOLL)
            if u:fel.append(f'{vp} {namn}: {u}')
        koll('order',"G.pat=30;G.warm=[{k:'korv',a:1,b:1,f:true},{k:'burgare',a:1,b:1,f:true}]")
        koll('bricka',"G.tray={bread:true,s:['ketchup'],it:{k:'burgare',a:1,b:1,f:true}}")
        koll('helvetesläget',"G.tray=null;G.hell=20;G.hT=1");n=pg.evaluate("()=>{const a=$('cook').firstChild.getBoundingClientRect(),s=$('stage').getBoundingClientRect();return a.top>s.top+s.height*.6}");n or fel.append(f'{vp} helvetesknappen sitter inte längst ner')
        koll('andas',"G.hell=0;G.combo={x:0,d:1,hit:0,z:.5,w:.2,sp:1,r:.1,t:0,c:P,L:0}")
        koll('ute',"G.combo=null;"+"G.tray=null;P.in=false;P.x=WX+LA.x1+34;P.y=412+30/KZ")
        r=pg.evaluate("""()=>{const u=[];P.in=true;G.time=20*60+38;G.slots.fill(null);G.slots.forEach((_,i)=>G.slots[i]={k:'korv',a:1,b:0,f:false});renderCook();render();hud();tele();if($('tKl').textContent!=='20:38')u.push('klockan: '+$('tKl').textContent);unsheet();render();
          const B=[...$('slots').children].map(b=>b.getBoundingClientRect()),s=$('stage').getBoundingClientRect();B.forEach((a,i)=>{const q=R3.slotPos(i,B.length),d=Math.hypot(a.x+a.width/2-s.x-q[0]*s.width,a.y+a.height/2-s.y-q[1]*s.height);if(d>75)u.push('knapp '+i+' långt från köttet: '+d.toFixed());if(a.left<s.left||a.right>s.right)u.push('knapp '+i+' utanför')});
          window.VALD=1;const a=B[1];return[u,a.x+a.width/2,a.y+a.height/2]}""")
        if r[0]:fel.append(f'{vp} {r[0]}')
        # klasserna på body får aldrig träffas av en regel som är till för något annat (pappersramen när kassan ändrades)
        r=pg.evaluate("""()=>{const B=document.body,g=()=>{const c=getComputedStyle(B),a=getComputedStyle(B,'::before').content,r=$('stage').getBoundingClientRect();return[c.transform,c.padding,c.margin,c.borderWidth,c.width,a,Math.round(r.width),Math.round(r.height)].join('|')},f=g(),u=[];for(const k of['kort','info','inne','fraga','strid','slakt','helv','sander','saga','svart','film','bio','final','narb','tyst']){if(B.classList.contains(k))continue;B.classList.add(k);const n=g();if(n!==f)u.push('klassen '+k+' ändrar hela sidan: '+n);B.classList.remove(k)}
          const c0=S.cash;hud();bokfor('korv',35);G.heat=(G.heat||0)+20;hud();if(!B.classList.contains('kort'))u.push('kassans ruta visades inte');if(g()!==f)u.push('sidan ändras när kassan gör det');bokfor('korv',-35);return u}""")
        if r:fel.append(f'{vp} {r}')
        # varje bit ska gå att ta för sig, även när en granne redan är klar
        for i in range(pg.evaluate("G.slots.length")):
            q=pg.evaluate("i=>{G.slots.forEach((_,j)=>G.slots[j]={k:'korv',a:1,b:0,f:false});renderCook();render();hud();const p=R3.slotPos(i,G.slots.length),s=$('stage').getBoundingClientRect();return[s.x+p[0]*s.width,s.y+p[1]*s.height]}",i)
            pg.touchscreen.tap(*q);v=pg.evaluate("()=>{for(let i=0;i<30;i++)update(.02);return G.slots.map((s,i)=>s&&s.f?i:-1).filter(i=>i>=0)}")
            if v!=[i]:fel.append(f'{vp} bit {i} gav {v}')
        # en öppen fråga: inga andra bubblor, och de kommer inte tillbaka efteråt
        v=pg.evaluate("()=>{say(P,'Hej.',{d:9});render();const a=P.bu>0;G.ask={who:'Roffe',q:'Hej?',opts:['Ja','Nej'],t:0,d:9,res:null};drawAsk();for(let i=0;i<99&&P.bu>0;i++)render();const b=P.bu;G.ask=null;drawAsk();for(let i=0;i<5;i++)render();return[a,b,P.bu,!!document.body.classList.contains('fraga')]}")
        if v!=[True,0,0,False]:fel.append(f'{vp} bubblor vid fråga {v}')
        pg.context.close()
    b.close()
print('FEL' if fel else 'OK',*fel,sep='\n');sys.exit(1 if fel else 0)
