"""Folket rör sig rent: ingen skakar, ingen trampar på stället, ingen fastnar. Mäter varje figur i fyra minuter vid vagnen, på däcket, på bakgatan och i kön."""
from common import *
T=r'''(o)=>{const fel=window.FEL_S=[],ut={};window.TEST=1;window.GRUPPTEST=1;const $=i=>document.getElementById(i),DT=1/60;
 S=S0();Object.assign(S,{night:o.n,kap:o.kap||3,vad:1,cash:900});S.film={hund:1,kent:1,satan:1,mask:1,borje:1,polis:1,kast1:1,pant:1,benny:1,maggan:1};S.up.bord=1;S.gubben.talat=1;S.pub.sedd=1;S.satan.firstEncounterCompleted=S.satan.presented=true;S.stock.korv=90;S.stock.brod=90;S.stock.burgare=90;S.dag=nyDag();start();G.iz=1;mode="spel";G.storT=T+1e4;G.time=o.tid;$("sheet").hidden=true;
 P.in=!!o.inne;P.x=WX+(o.inne?18:o.X);P.y=o.inne?412:412+o.Z/KZ;if(o.inne&&!G.open)hatch();renderCook();
 const H=new Map(),fall=[],bok=(typ,a,x)=>{const p=a.folk,k=typ+"|"+a.id;let b=ut[k];if(!b)b=ut[k]={typ,id:a.id,n:0,X:a.x-WX|0,Z:Z0(a.y)|0,vad:p?[p.typ,p.st,p.nu&&p.nu.k,p.fnr].join():[a.pub?"pub":"",G.queue.includes(a)?"kö":"",a.arm].join(),mal:[a.tx-WX|0,Z0(a.ty)|0],x};b.n++};
 for(let i=0;i<o.sek*60;i++){G.pat=100;if(G.ask&&G.ask.res===null&&i%120===0)G.ask.res=Math.random()*G.ask.opts.length|0;if(FILM){FILM=null;mode="spel"}if(mode!=="spel")break;
  /* kön rör sig: den första får sin mat ibland */if(o.inne&&i%(60*9)===0&&G.queue[0]&&at(G.queue[0]))run(bye(G.queue[0]));
  update(DT);if(i%600===0)render();
  for(const a of G.actors){let h=H.get(a);if(!h)H.set(a,h=[]);h.push([a.x,a.y*KZ,a.mov?1:0]);if(h.length>150)h.shift();{const f=a.fal?a.fal.th:0,o_=a.golv||0;if(a.pF!=null&&(Math.abs(f-a.pF)>.35||Math.abs(o_-a.pO)>.35))bok('fallryck',a,[+a.pF.toFixed(2),+f.toFixed(2),+a.pO.toFixed(2),+o_.toFixed(2)]);a.pF=f;a.pO=o_;const k=h.length;if(k>1&&!a.pos3&&!a.pos3_&&Math.hypot(h[k-1][0]-h[k-2][0],h[k-1][1]-h[k-2][1])>22)bok('hoppar',a,Math.hypot(h[k-1][0]-h[k-2][0],h[k-1][1]-h[k-2][1])|0);a.pos3_=a.pos3}if(a.pos3||flyg(a))continue;const n=h.length;if(n>=30&&i%15===0){let l=0,v=0,m=0;for(let j=n-29;j<n;j++){const dx=h[j][0]-h[j-1][0],dz=h[j][1]-h[j-1][1];l+=Math.hypot(dx,dz);if(h[j][2]!==h[j-1][2])m++;if(j>n-29){const ex=h[j-1][0]-h[j-2][0],ez=h[j-1][1]-h[j-2][1];if(dx*ex+dz*ez<-.01)v++}}const net=Math.hypot(h[n-1][0]-h[n-30][0],h[n-1][1]-h[n-30][1]);if(v>4)bok("skakar",a,v);else if(l>12&&net<l*.4)bok("studsar",a,[l|0,net|0]);if(m>5)bok("hackar",a,m)}
   if(i%60===0&&!a.mov&&!a.sitt&&!a.golv)for(const b of G.actors)if(b!==a&&!b.mov&&!b.pos3&&!b.sitt&&!b.golv&&!flyg(b)&&Math.hypot(a.x-b.x,(a.y-b.y)*KZ)<24)bok('trangs',a,b.id);
   if(n===150&&i%60===0&&h.every(q=>q[2])&&Math.hypot(h[149][0]-h[0][0],h[149][1]-h[0][1])<8)bok("fast",a,Math.hypot(a.tx-a.x,(a.ty-a.y)*KZ)|0)}}
 const L=Object.values(ut).sort((a,b)=>b.n-a.n),sum={};for(const b of L)sum[b.typ]=(sum[b.typ]||0)+b.n;
 return JSON.stringify({n:o,personer:H.size,sum,varst:L.slice(0,o.visa||14)})}'''
FALL=[dict(n=6,tid=22*60,inne=1,sek=240),dict(n=9,tid=23.5*60,X=300,Z=120,sek=200),dict(n=12,tid=22.5*60,X=560,Z=90,sek=200),dict(n=7,tid=23*60,X=560,Z=-690,sek=160)]
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':960,'height':540});pg.wait_for_function('window.ALLA');pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");pg.set_default_timeout(560000)
    import json;s=0
    for f in (FALL if len(sys.argv)<2 else [FALL[int(x)] for x in sys.argv[1:]]):
        r=json.loads(pg.evaluate(T,f));print(f,r['personer'],r['sum'])
        for q in r['varst']:print('   ',q)
        s+=sum(r['sum'].values())
    print('summa',s);b.close()
    if s>110:print('E folket skakar eller fastnar')
