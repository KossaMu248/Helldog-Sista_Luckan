"""Bilarna (åker framåt ut genom tunneln, ambulansen kör förbi och hämtar), skylten Strax tillbaka, kötvisten, polisbilsfilmen och taket i närbilderna."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},H=.05,ut={};
 const steg=(f,max=3000,varje)=>{for(let i=0;i<max&&!f();i++){update(H);G.spawnT=1e9;varje&&varje()}return!!f()};
 const dag=()=>{S=S0();S.night=5;S.kap=2;S.met.pant=1;S.satan.presented=1;S.film={pant:1,hund:1,mask:1};start();G.tl=[];G.spawnT=1e9;G.iz=1;G.nemCd=1e9;P.in=true;P.x=WX+18;if(!G.open)hatch();S.stock.korv=20;S.stock.brod=20;renderCook()};
 /* skylten: kön står kvar medan Roffe är borta, längre än utan */
 const vanta=skylt=>{dag();const K=["bengt","trev","isab"];for(const k of K)run(cust(k));steg(()=>G.queue.length===3&&G.queue.every(at),1200,()=>{if(G.ask)G.ask.res=-1});for(const c of G.queue)if(c.wait!==-1)c.wait=0;if(skylt){ok(SNART.upp(),"skylten hängs upp");ok(!P.in&&G.snart,"han kliver ut")}else{P.in=false}P.x=WX+900;P.y=440;let t=0;const n0=G.queue.filter(c=>!c.gone).length;steg(()=>{t+=H;return t>150},4000,()=>{if(G.ask)G.ask.res=-1});return[n0,G.queue.filter(c=>!c.gone).length,G.order&&G.order.t]};
 const utan=vanta(0),med=vanta(1);ut.ko={utan,med};ok(med[1]>=3,"kön går trots skylten "+med);ok(utan[1]<med[1],"skylten gör ingen skillnad "+utan+" / "+med);
 {const r0=S.rep;P.in=true;P.x=WX+18;G.snart.t=40;update(H);ok(!G.snart,"skylten tas ner");ok(S.rep>r0,"ett hållet löfte ger rykte");ok(SNART.upp()&&G.snart.max<SNARTK.tid[0],"andra gången är kortare");let t=0;steg(()=>{t+=H;return t>SNARTK.tid[1]+150},8000,()=>{G.pat=100;if(G.ask)G.ask.res=-1});ok(G.snart&&G.snart.slut,"skylten blir en lögn");ok(G.queue.filter(c=>!c.gone).length<3,"ingen tröttnar")}
 /* vem stod först: svaret gäller */
 for(const[svar,forst]of[[0,"viktor"],[1,"jurist"],[3,null],[-1,"viktor"]]){dag();let bet=null;run(EV.ko());steg(()=>G.ask&&G.ask.who==="Kön",1500);ok(G.ask&&G.ask.opts.length===4,"fyra svar");if(G.ask)G.ask.res=svar;steg(()=>G.order||!G.queue.length,1500,()=>{});bet=G.order&&G.order.c.id;ok(bet===forst,"svar "+svar+" ger "+bet);if(forst){const O=G.order;O.done="ok";steg(()=>!G.order,200)}ok(steg(()=>!G.queue.some(c=>c.id===forst&&!c.gone),1500),"vinnaren går aldrig "+forst)}
 /* utryckningen kör framåt genom hela gatan och försvinner i väster. Den backar aldrig */
 for(const typ of["amb","polis"]){dag();P.in=false;P.x=WX-200;P.y=412+230/KZ;ok(AKUT.forbi(typ),"kör "+typ);let x0=1e9,bak=0,min=1e9;update(H);ok(steg(()=>!G.bil,1500,()=>{if(G.bil){if(G.bil.X>x0+.5)bak++;x0=G.bil.X;min=Math.min(min,x0)}}),"försvinner aldrig "+typ);ok(!bak,"backar "+bak);ok(min<-1990,"når inte tunneln "+min)}
 /* gripen: bilen lämnar gatan åt väster */
 {dag();P.in=false;P.x=WX+600;P.y=440;G.bil={X:760,mal:760,Z:BILZ};run(bilUt());let x0=760,bak=0;steg(()=>!G.bil,1500,()=>{if(G.bil){if(G.bil.X>x0+.5)bak++;x0=G.bil.X}});ok(!G.bil&&!bak&&x0<-1700,"bilUt "+x0+" "+bak)}
 /* körfältet är fritt för fasta hinder hela vägen */
 {let n=[];for(let X=-1700;X<1900;X+=20)for(const z of[BILZ-44,BILZ,BILZ+50])if(!NEM.fri(X,z,4)&&Math.abs(X)<9e3)n.push([X,z]);ut.hinder=n.slice(0,6);ok(!n.length,"i körfältet: "+n.slice(0,4))}
 /* polisbilsfilmen: båda sitter kvar på samma plats i varje bild inne i bilen, och ingen frågar vem han pratar med */
 for(const v of[0,1]){const L=BIO.bilder("SATAN_POLICE_CAR",BIOS.SATAN_POLICE_CAR.bild({m:{}},v),null,null).filter(s=>s.rum==="polisbil"&&s.fig.some(f=>f.id==="roffe"));const x=new Set(L.map(s=>s.fig.find(f=>f.id==="roffe").x));ok(x.size===1,"Roffe byter plats "+[...x]);ok(L.every(s=>s.fig.some(f=>f.id==="satan"&&f.x===32)),"Ferm försvinner i variant "+v);const A=BIO.bilder("SATAN_POLICE_CAR",BIOS.SATAN_POLICE_CAR.bild({m:{}},v),null,null);ok(!A.some(s=>/Vem pratar/.test(s.t||"")),"vem");ok(A[A.length-1].rum==="natten","slutar inte i natten");ok(!A.slice(-4).some(s=>s.t),"någon svarar")}
 {const L=BIO.bilder("GRIPEN",BIOX.GRIPEN.bild({n:"Måndag",fragor:bilFragor(),slut:"x"}),null,null),x=new Set(L.filter(s=>s.rum==="polisbil").map(s=>s.fig.find(f=>f.id==="roffe").x));ok(x.size===1,"Gripen: byter plats");ok(L.filter(s=>s.t).length===7,"Gripen: sju repliker")}
 /* ingen tv på avdelningen */ok(!SJUK("A").some(s=>s.k==="tv"||s.s&&s.s.tv),"tv:n är kvar");
 /* tak över alla rum */for(const k in KYB.rum)ok(inomhus(KYB.rum[k].X,-100)===(k!=="tak"),"inomhus "+k);ok(inomhus(640,-1250)&&inomhus(740+GDX,-330)&&!inomhus(300,120),"inomhus i stan");
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T.replace("\\n av:return","\\n return")));print(pg.evaluate("JSON.stringify(DG.fel)"));b.close()
