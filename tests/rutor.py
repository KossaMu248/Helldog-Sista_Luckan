"""Inga rutor på skärmen ligger på varandra eller utanför kanten på dator: i menyn, ute, vid korta och långa frågor (ett gräl har åtta svar), med en beställning, när Roffe lugnar sig, med spaken på och i film. Laddtexten räknas som synlig hela tiden. Kör: python3 tests/rutor.py [mapp för bilder]"""
from common import *
MAT=((1920,1080),(1366,768),(1280,720),(1024,768),(900,600))
KROCK=r'''()=>{const l=document.getElementById('ladd');l.hidden=false;l.classList.remove('klar');document.getElementById('laddt').textContent='Folk på väg till vagnen: 43 av 43';
 const V=[...document.querySelectorAll('#ladd,#mission,#stat,#hK,#chat,#sand,#map,#keys,#act,#cook,#order,#talk,#toast,#rad,#klart,#spak,#danb,#stang,#fh,#pip,#mb,#visk,#bF1,#bF2')].filter(e=>{if(e.closest('[hidden]'))return false;for(let x=e;x;x=x.parentElement){const c=getComputedStyle(x);if(c.display==='none'||c.visibility==='hidden')return false}const r=e.getBoundingClientRect();return r.width>2&&r.height>2}),ut=[];
 for(let i=0;i<V.length;i++){const p=V[i].getBoundingClientRect();if(p.left<-1||p.top<-1||p.right>innerWidth+1||p.bottom>innerHeight+1)ut.push(V[i].id+' utanför kanten');for(let j=i+1;j<V.length;j++){if(V[i].contains(V[j])||V[j].contains(V[i]))continue;const q=V[j].getBoundingClientRect(),w=Math.min(p.right,q.right)-Math.max(p.left,q.left),h=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);if(w>2&&h>2)ut.push(V[i].id+' på '+V[j].id+' '+(w|0)+'x'+(h|0))}}
 return{ut,ladd:V.includes(l)}}'''
LAGEN=[('meny',None),
 ('ute',"()=>{document.getElementById('nytt').click();G.iz=1;G.actors=[];G.tl=[];G.spawnT=9999;G.nemCd=1e9;for(let i=0;i<30;i++)update(.05);toast('Lugna dig: tryck F när strecket är i fältet, tre gånger, innan ilskan är full.')}"),
 ('fraga',"()=>{P.in=true;renderCook();hatch();run(cust('sture'));for(let i=0;i<3000&&!(G.ask&&G.ask.t<8);i++)update(.05)}"),
 ('kort',"()=>{window.FR=(inne,o)=>{P.in=inne;renderCook();G.ask={who:'Stureplanskrigaren',q:'Jag har stått här i tjugo minuter. Vet du ens hur man lagar en korv, eller står du bara där?',opts:o,d:99,t:60,res:null};drawAsk()};FR.a=G.ask;FR(true,['Ja.','Nej.','Kanske.'])}"),
 ('gral',"()=>FR(true,Object.keys(VAL_).map(k=>VAL_[k]+(REP[k]?': ”'+[...REP[k]].sort((a,b)=>b.length-a.length)[0]+'”':'')))"),
 ('gralute',"()=>FR(false,Object.keys(VAL_).map(k=>VAL_[k]+(REP[k]?': ”'+REP[k][0]+'”':'')))"),
 ('kortute',"()=>FR(false,['Ja.','Nej.','Kanske.'])"),
 ('order',"()=>{P.in=true;renderCook();G.ask=FR.a;drawAsk();choose(0);for(let i=0;i<400&&!G.order;i++)update(.05);S.live.ag=1;renderCook()}"),
 ('visk',"()=>{G.hell=0;$('toast').hidden=true;VSK.bort();viska('Det finns ingen sås där. Den där provade precis samma sak på kebaben.')}"),
 ('viskfraga',"()=>{window.FRV=G.ask;FR(true,['Ja.','Nej.','Kanske.'])}"),
 ('viskute',"()=>{G.ask=null;drawAsk();P.in=false;renderCook()}"),
 ('viskslut',"()=>{VSK.bort();P.in=true;renderCook();G.ask=FRV||null;drawAsk()}"),
 ('spak',"()=>document.body.classList.add('spak')"),
 ('lugn',"()=>{document.body.classList.remove('spak');G.pat=20;rage();for(let i=0;i<5;i++)update(.05)}"),
 ('helv',"()=>{G.combo=null;G.pat=80;G.hell=20;G.hT=1;renderCook();for(let i=0;i<3;i++)render()}"),
 ('film',"()=>{G.hell=0;renderCook();render();G.combo=null;window.FILMTEST=1;film(UTUR.gardFilm(),()=>0,1);for(let k=0;k<40;k++)filmTick(.05)}")]
with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0");pg.add_style_tag(content='*{animation:none!important;transition:none!important}');fel=[];syns={}
    for n,js in LAGEN:
        if js:pg.evaluate(js)
        for w,h in MAT:
            pg.set_viewport_size({'width':w,'height':h});pg.evaluate("n=>{size();if(n!=='meny'&&n!=='film')hud();if(VSK.nu)VSK.plats(1)}",n);r=pg.evaluate(KROCK);syns[n]=r['ladd'];fel+=[f'{n} {w}x{h}: {x}' for x in r['ut']]
            if len(sys.argv)>1 and w in(1280,900):pg.evaluate("render()");pg.screenshot(path=f'{sys.argv[1]}/{n}_{w}.png')
    # viskningen på telefon, stående och liggande, i vagnen och ute
    pg.evaluate("()=>{FILM=null;mode='spel';document.body.classList.remove('film','bio');document.body.classList.add('touch','spak');G.combo=null;G.ask=null;drawAsk();$('toast').hidden=true}")
    for w,h in((390,844),(375,667),(844,390),(667,375)):
        for inne in(True,False):
            pg.set_viewport_size({'width':w,'height':h});r=pg.evaluate("inne=>{size();P.in=inne;renderCook();hud();VSK.bort();viska('Det finns ingen sås där. Den där provade precis samma sak på kebaben.');VSK.plats(1);const v=$('visk').getBoundingClientRect(),ut=[];for(const id of VISK.rutor){const e=$(id);if(!e||e.closest('[hidden]')||getComputedStyle(e).visibility==='hidden')continue;const q=e.getBoundingClientRect();if(q.width>2&&q.height>2&&Math.min(v.right,q.right)-Math.max(v.left,q.left)>2&&Math.min(v.bottom,q.bottom)-Math.max(v.top,q.top)>2)ut.push('visk på '+id)}if(!VSK.nu||v.left<0||v.right>innerWidth+1||v.top<0)ut.push('visk utanför');return ut}",inne);fel+=[f'telefon {w}x{h} {inne}: {x}' for x in r]
            if len(sys.argv)>1:pg.evaluate("render()");pg.screenshot(path=f'{sys.argv[1]}/visk_{w}_{int(inne)}.png')
    fel+=[f'laddtexten i {n}: {syns[n]}' for n in('meny','ute','order','lugn','film') if syns[n]==(n=='film')];b.close()
import json
print('RUTOR',json.dumps({'fel':fel,'syns':syns},ensure_ascii=False))
