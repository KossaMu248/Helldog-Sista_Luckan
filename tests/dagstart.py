"""Hur dagen börjar, vilka som presenterar sig när, de fasta platserna, farten på gatan och nattens längd. Kör: python3 tests/dagstart.py"""
from common import *
T='''()=>{window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click();const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ut={};
 const ny=(night,kap,o={},film={pant:1,borje:1})=>{S=Object.assign(S0(),{night,kap},o);S.film=Object.assign({hund:1,mask:1,kast1:1},film);S.satan.firstEncounterCompleted=true;S.dag=nyDag();$('sheet').hidden=true;$('menu').hidden=true;mode='spel';start();G.spawnT=1e9;G.iz=1};
 const steg=(n,f)=>{for(let i=0;i<n;i++){update(1/30);G.spawnT=1e9;if(f&&f(i))return true}return false};
 /* längden */ok(EKO.stanger-EKO.oppnar===540&&kl(EKO.stanger)==='06.00','natten slutar '+kl(EKO.stanger));S.pass='dag';ok(kl(visTid(EKO.oppnar))==='11.00'&&kl(visTid(EKO.stanger))==='20.00','dagen');S.pass='natt';ok(timeline(3).every(e=>e[0]<EKO.stanger-60),'händelser efter stängning');
 /* varje början: repliker, går att resa sig, aldrig låst */
 for(const d of DAGS.DAGSL){ny(4,1);VAD.tvinga('klart');G.tl=[];G.nemCd=1e9;P.gor=null;ok(DAGS.start(d.id)===d.rad,d.id+' börjar inte');steg(20);ok(P.gor&&!P.lock,d.id+' sitter inte');let n=0;steg(30*30,()=>{if(P.sayT>0)n=1;if(G.ask&&G.ask.res===null&&G.ask.t<G.ask.d-1)G.ask.res=0});ok(n,d.id+' säger inget');K.right=true;steg(40);K.right=false;ok(!P.gor&&NEM.fri(P.x-WX,Z0(P.y),8),d.id+' kommer inte upp');steg(400);ok(!G.ask,d.id+' frågan hänger kvar')}
 {ny(4,1);G.tl=[];const v=[];for(let i=0;i<5;i++){P.gor=null;DAGS.start();v.push(S.dst[S.dst.length-1])}ok(new Set(v.slice(0,4)).size===4,'samma igen '+v)}
 /* Rosa: inte första kvällen, presenterar sig den andra och tar ingenting */
 ny(1,1,{},{});G.tl=[];P.in=true;hatch();steg(30*60);ok(!S.film.pant,'Rosa första kvällen');
 ny(2,1,{},{});G.tl=[];P.in=true;hatch();ok(steg(30*90,()=>S.film.pant&&!G.nem),'Rosa kommer inte andra kvällen');ok(S.nem.log.join()==='hej'&&!Object.keys(S.nem.stal).length,'Rosa gör annat '+S.nem.log);
 /* Börje: början av kapitel 2, en gång, och han löser ingenting */
 ny(8,2,{},{pant:1});ok(G.tl[0][1]==='borje0','Börje är inte först');ok(!timeline(1).concat(timeline(3)).some(e=>e[1]==='borje0'),'fel kapitel');G.tl=G.tl.slice(0,1);G.nemCd=1e9;P.in=true;hatch();let of=0;ok(steg(30*120,()=>{const b=G.actors.find(a=>a.id==='borje');if(b&&b.arm==='offer')of=1;if(G.ask&&G.ask.res===null&&G.ask.t<G.ask.d-1)G.ask.res=1;return S.film.borje}),'Börje kommer inte');ok(!of&&!borjeKlar()&&!timeline(2).some(e=>e[1]==='borje0'),'Börje efteråt');
 /* fasta platser, fart och hinder */
 ny(5,3);VAD.tvinga('klart');G.tl=[];G.nemCd=1e9;const sedd=new Set(),fore=new Map();let max=0,prov=0,snabb=0,inne=0;for(const X of[250,3040,2300,-900]){P.x=WX+X;P.y=412+60/KZ;steg(30*35,()=>{G.time=22*60;for(const p of FOLK.L){if(p.post&&FOLK.av(p,p.post.X,p.post.Z)<12)sedd.add(p.post.id);const a=p.a;if(!a||a.pos3)continue;const x=a.x-WX,z=Z0(a.y),f=fore.get(a);if(f&&!p.radd&&!p.cyk){const v=Math.hypot(x-f[0],z-f[1])*30;prov++;if(v<700){max=Math.max(max,v);if(v>190)snabb++}if((p.st==='ga'||p.st==='folj')&&!(p.nu&&/ut|port|pub/.test(p.nu.k))&&!(p.led&&/in|inne|pubin/.test(p.led.st))&&NEM.fri(f[0],f[1],6)&&!NEM.fri(x,z,3))inne++}fore.set(a,[x,z])}})}
 ut.max=max|0;ut.prov=prov;ut.snabb=snabb;ut.inne=inne;ut.sedd=[...sedd];ok(sedd.has('gitarr')&&sedd.size>=6,'fasta platser '+[...sedd]);ok(snabb<prov*.002,'för fort '+snabb+' av '+prov);ok(inne<6,'går in i hinder '+inne);
 return JSON.stringify({fel,ut})}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':640,'height':360},alla=True);print(pg.evaluate(T));b.close()
