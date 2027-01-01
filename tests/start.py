"""Starten: tål lite bildminne, trasiga trådar, figurer, porträtt och shaders, tappad grafik, inget nät och upprepade starter. Kör: python3 tests/start.py [antal starter]"""
import os,sys,time,json
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[];ANT=int(sys.argv[1]) if len(sys.argv)>1 else 3
MINNE="""(()=>{const L=[],MB=%d*1e6;window.__sum=()=>L.reduce((s,w)=>{const c=w.deref();return s+(c?c.width*c.height*4:0)},0);window.__mx=0;const c0=Document.prototype.createElement;Document.prototype.createElement=function(n,...a){const e=c0.call(this,n,...a);if((n+'').toLowerCase()==='canvas')L.push(new WeakRef(e));return e};const g0=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){if(t==='2d'){const s=__sum();__mx=Math.max(__mx,s);if(s>MB)return null}return g0.call(this,t,...a)}})()"""
def sida(b,init="",telefon=True,vag=None,q=""):
    c=b.new_context(viewport={'width':390,'height':780} if telefon else {'width':960,'height':540},has_touch=telefon,is_mobile=telefon,device_scale_factor=2 if telefon else 1);pg=c.new_page();pg.set_default_timeout(240000);pg.fall=[]
    pg.on('pageerror',lambda e:pg.fall.append((e.stack or str(e))[:300]));pg.route('**fonts.g**',lambda r:r.abort())
    if vag:pg.route('**/three.min.js*',vag)
    if init:pg.add_init_script(init)
    pg.goto('file://'+R+'/dist/index.html'+q,wait_until='domcontentloaded');return pg
def lage(pg):return pg.evaluate("()=>({klara:DG.klara,alla:DG.alla,mis:DG.misslyckade,om:DG.omstart,fel:DG.fel.map(f=>f[0].slice(0,90)),st:KO.L.map(q=>q.st),spel:!!document.getElementById('nytt')})")
def ok(v,t):
    if not v:fel.append(t)
def spela(pg,namn):
    """nytt spel går att starta, och bilden är inte svart"""
    pg.evaluate("window.TEST=1");pg.evaluate("requestAnimationFrame=()=>0");r=pg.evaluate("()=>{document.getElementById('nytt').click();for(let i=0;i<60;i++)update(.05);G.iz=1;G.tl=[];for(let i=0;i<8;i++)render();const c=document.createElement('canvas');c.width=64;c.height=64;const x=c.getContext('2d');x.drawImage(document.getElementById('g3'),0,0,64,64);const d=x.getImageData(0,0,64,64).data;let s=0;for(let i=0;i<d.length;i+=4)s+=d[i]+d[i+1]+d[i+2];return[mode,s/4096/3]}");ok(r[0]=='spel' and r[1]>14,f'{namn}: spelet startar inte eller är svart {r}')
def slut(pg):pg.context.close()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    # 1. lite bildminne, som en äldre iPhone. Utan nät utom spelets egna filer
    pg=sida(b,MINNE%224);pg.wait_for_function('window.ALLA');q=lage(pg);m=pg.evaluate('__mx/1e6');print('224 MB: högst',round(m),'MB,',q['klara'],'av',q['alla'],q['fel']);ok(m<150 and not q['fel'] and not q['mis'] and not pg.fall,f'minne {m} {q} {pg.fall}');spela(pg,'224 MB');slut(pg)
    # 1b. samma figur byggd på en tråd och direkt: samma punkter, färger, normaler och ytor
    pg=sida(b,"""(()=>{const W=window.Worker;window.__U={};window.Worker=class{constructor(u){this.w=new W(u);this.w.onmessage=e=>{const[i,U]=e.data;__U[i]=U;this.onmessage&&this.onmessage(e)};this.w.onerror=e=>this.onerror&&this.onerror(e)}postMessage(m){this.w.postMessage(m)}terminate(){this.w.terminate()}}})()""")
    pg.wait_for_function('window.ALLA');r=pg.evaluate("""()=>{const o=[];let n=0;for(const q of KO.L){const sp=q.sp,U=__U[q.i];if(sp===SP.hund)continue;/* färdig från Blender, går aldrig genom en tråd */if(!U){o.push(q.n+' ingen tråd');continue}const R=sp.bgl?beagleParts(sp):sp.dog?dogParts():humanParts(sp);for(const k in R){const A=[].concat(R[k]),B=[].concat(U[k]);if(A.length!==B.length){o.push(q.n+' '+k+' antal');continue}A.forEach((g,j)=>{for(const a in g.attributes){const x=g.attributes[a].array,y=B[j].a[a]&&B[j].a[a][0];n++;if(!y||x.length!==y.length||g.attributes[a].itemSize!==B[j].a[a][1]){o.push(q.n+' '+k+' '+a+' storlek');continue}let d=0;for(let i=0;i<x.length;i++)d=Math.max(d,Math.abs(x[i]-y[i]));if(d>1e-4)o.push(q.n+' '+k+' '+a+' skiljer '+d.toFixed(4))}const x=g.index.array,y=B[j].i;if(x.length!==y.length||x.some((v,i)=>v!==y[i]))o.push(q.n+' '+k+' ytor')})}}return[KO.L.length,n,o.slice(0,12)]}""");print('tråd mot direkt:',r);ok(not r[2],f'tråd mot direkt {r[2]}');slut(pg)
    # 2. inga trådar alls
    pg=sida(b,"window.Worker=undefined");pg.wait_for_function('window.ALLA');q=lage(pg);print('inga trådar:',q['klara'],q['mis']);ok(set(q['st'])=={'READY'} and not pg.fall,f'inga trådar {q} {pg.fall}');spela(pg,'inga trådar');slut(pg)
    # 3. en tråd som tystnar, en figur med trasiga tal, en som aldrig går att bygga. Resten ska klara sig
    pg=sida(b,"""(()=>{const W=window.Worker;window.__byggd={};window.Worker=class{constructor(u){this.w=new W(u);this.w.onmessage=e=>{const[i,U]=e.data;__byggd[i]=(__byggd[i]||0)+1;if(i===2&&!window.__tyst){window.__tyst=1;return}if(i===3&&U){for(const k in U){[].concat(U[k])[0].a.color[0][1]=NaN;break}}if(i===4)return this.onmessage&&this.onmessage({data:[i,null,'provfel']});this.onmessage&&this.onmessage(e)};this.w.onerror=e=>this.onerror&&this.onerror(e)}postMessage(m){this.w.postMessage(m)}terminate(){this.w.terminate()}}})()""")
    pg.wait_for_function('window.BT');pg.evaluate("()=>{KO.max=9000;const p=R3.parts;R3.parts=sp=>{if(sp===KO.L[4].sp)throw new Error('går inte');return p(sp)}}");prog=[];
    while not pg.evaluate('window.ALLA||0'):prog.append(pg.evaluate('DG.klara'));time.sleep(.4)
    q=lage(pg);print('trasiga figurer:',q['klara'],'av',q['alla'],'misslyckade',q['mis'],'omstarter',q['om']);ok(prog==sorted(prog),'mätaren gick bakåt');ok(q['st'].count('FAILED')==1 and q['st'].count('READY')==q['alla']-1 and q['om']==1 and not pg.fall,f'trasiga figurer {q} {pg.fall}');ok(max(pg.evaluate('Object.values(__byggd)'))<=2,'figur byggd för många gånger');ok(pg.evaluate("KO.L[3].fors")==2,'NaN godtogs');spela(pg,'trasiga figurer');slut(pg)
    # 4. porträtt som inte går att rita
    pg=sida(b);pg.wait_for_function('window.BT');pg.evaluate("DG.mjuk=false");pg.evaluate("()=>{R3.portrait=()=>{throw new Error('inget porträtt')}}");pg.wait_for_function('window.ALLA');q=lage(pg);print('utan porträtt:',q['klara'],q['fel'][:1]);ok(set(q['st'])=={'READY'} and not pg.fall,f'porträtt {q} {pg.fall}')
    # 5. en shader som inte går att bygga får ett vanligt material
    pg.evaluate("window.TEST=1");pg.evaluate("requestAnimationFrame=()=>0");r=pg.evaluate("()=>{const f=THREE.MeshPhongMaterial;const m=new f({color:'#aa3322'});m.onBeforeCompile=s=>{s.fragmentShader='trasig '+s.fragmentShader};const o=new THREE.Mesh(new THREE.BoxGeometry(200,200,200),m);R3.sc.add(o);const e=console.error;console.error=()=>{};render();const n=R3.kollaShader();render();render();const n2=R3.kollaShader();console.error=e;R3.sc.remove(o);return[n,n2,m.color.getHexString(),!!m.reserv]}");print('shader:',r);ok(r==[1,0,'aa3322',True],f'shader {r}')
    # 6. grafiken försvinner och kommer tillbaka: samma bild, samma pengar, samma folk, en slinga
    r=pg.evaluate("""async()=>{document.getElementById('nytt').click();for(let i=0;i<60;i++)update(.05);G.iz=1;G.tl=[];const bild=()=>{for(let i=0;i<70;i++)render();const c=document.createElement('canvas');c.width=96;c.height=96;const x=c.getContext('2d');x.drawImage(document.getElementById('g3'),0,0,96,96);return x.getImageData(0,0,96,96).data},A=bild(),f=[S.cash,G.actors.length,G.queue.length,slN];const igen=R3.forlora();await new Promise(r=>setTimeout(r,300));const borta=DG.borta;igen();await new Promise(r=>setTimeout(r,900));const B=bild();let d=0,s=0;for(let i=0;i<A.length;i++){d+=Math.abs(A[i]-B[i]);s+=B[i]}return[borta,DG.borta,d/A.length,s/B.length,JSON.stringify(f)===JSON.stringify([S.cash,G.actors.length,G.queue.length,slN]),DG.forlorad]}""");print('tappad grafik:',[round(x,2) if isinstance(x,float) else x for x in r]);ok(r[0]==1 and r[1]==0 and r[2]<6 and r[4] and r[5]==1,f'tappad grafik {r}')
    # låst till 30 bilder i sekunden (strömsparläge): bilden ska inte bli suddig. En riktigt långsam telefon ska få hjälp, och få tillbaka skärpan när det går bra
    r=pg.evaluate("()=>{window.TEST=0;const kor=(f,n)=>{for(let i=0;i<n;i++){T+=1/30;R3.tune(f(R3.ql))}return R3.ql};const L=[],w0=DG.ritar;L.push(kor(()=>1/60,900));kor(()=>.0333,1500);L.push(R3.ql,DG.ritar===w0);kor(()=>1/60,300);T+=300;L.push(kor(q=>[.05,.034,.022][q],2500));T+=300;L.push(kor(()=>1/60,3000)<2);window.TEST=1;return[...L,DG.kv.length]}");print('bildstorlek:',r);ok(r[0]==0 and r[1]==0 and r[2] and r[3]==2 and r[4],f'bildstorlek {r}')
    # ett fel mitt i en bild lämnar inget efter sig
    r=pg.evaluate("()=>{const o=R3.scen;const A=()=>{for(let i=0;i<4;i++)render();return R3.sc.overrideMaterial===null&&R3.sc.autoUpdate};R3.sc.overrideMaterial=new THREE.MeshBasicMaterial();R3.sc.autoUpdate=false;R3.aterstall();return A()}");ok(r,'övertaget material kvar');slut(pg)
    # 7. three.js saknas: felruta på svenska, inget omladdande, sparfilen kvar
    pg=sida(b,"localStorage.setItem('sistaluckan','{\"x\":1}')",vag=lambda r:r.abort());pg.wait_for_selector('#dgr h2');n0=pg.evaluate('DG.id');pg.click('#dgV');t=pg.evaluate("document.getElementById('dgT').value");time.sleep(2);print('utan three.js:',pg.inner_text('#dgr h2'),'|',t.split('\n')[1],'|',t.split('\n')[4][:70]);ok('Spelet kunde inte starta'.lower() in pg.inner_text('#dgr h2').lower() and pg.evaluate('DG.id')==n0 and 'three.js: saknas' in t and pg.evaluate("localStorage.getItem('sistaluckan')")=='{"x":1}','felrutan');slut(pg)
    # 8. två avbrutna starter i rad: fråga först. Säkert läge går att välja
    pg=sida(b,"if(!localStorage.getItem('sistaluckan.diag'))localStorage.setItem('sistaluckan.diag',JSON.stringify([1,2].map(i=>({id:'a'+i,t:Date.now()-i*20000,steg:'figurer',g:'mobil',ut:0,klar:0,fel:''}))))");pg.wait_for_selector('#dgr h2');ok('stängdes' in pg.inner_text('#dgr h2').lower() and not pg.evaluate('!!window.BT'),'stoppar inte omladdning');time.sleep(1)
    # webbläsaren tappar ibland ett tryck som kommer före den första bilden: tryck igen, som en människa
    for _ in range(4):
        if pg.evaluate("window.GP&&GP.id")=='saker':break
        pg.click('#dgS');time.sleep(3)
    pg.wait_for_function("window.DG&&window.GP&&GP.id==='saker'");pg.wait_for_function('window.ALLA');print('säkert läge:',pg.evaluate('DG.ritar'),lage(pg)['fel']);ok(pg.evaluate("localStorage.getItem('sistaluckan.grafik')")=='saker','profilen sparas inte');spela(pg,'säkert läge');slut(pg)
    # 9. flera starter i rad, med tider
    T=[]
    for i in range(ANT):
        pg=sida(b,telefon=i%2==0);pg.wait_for_function('window.BT');pg.wait_for_function('window.REDO');pg.wait_for_function('window.ALLA');q=lage(pg);d=dict(pg.evaluate('DG.tider'));T.append([d['menyn'],d['första kunderna'],d['alla figurer']]);ok(q['klara']==q['alla'] and not q['mis'] and not q['fel'] and not pg.fall and q['om']==0,f'start {i} {q} {pg.fall}');spela(pg,f'start {i}');print('start',i+1,'telefon' if i%2==0 else 'dator','meny, första kunderna, alla (ms):',T[-1]);slut(pg)
    b.close()
print('FEL' if fel else 'OK',*fel,sep='\n');sys.exit(1 if fel else 0)
