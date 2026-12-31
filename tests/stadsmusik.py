"""Stadens musik: inga toner som skär mot ackordet, jämn nivå, inget vasst, inga hål, och rätt färg för natt, dag, regn och snö. Pubens, kyrkans, skogens och stugans musik är orörd. Kör: python3 tests/stadsmusik.py [mapp för wav-filer]"""
from common import *
import base64
T='''()=>{window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click();const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},{DEL,ACK,FORM}=STADM;
 /* melodin mot ackordet: aldrig en halvton ovanför en ackordton, aldrig ett tomt ackord */
 for(const d in DEL){ok(DEL[d].a.length===8&&DEL[d].m.every(m=>m.length===8&&m.every(t=>t.length===8)),'form '+d);DEL[d].m.forEach((M,v)=>M.forEach((t,b)=>{const A=ACK[DEL[d].a[b]];t.forEach((m,s)=>{if(!m)return;ok(m>=60&&m<=79,'läge '+m);const nara=A.filter(k=>((m-k)%12+12)%12===1);if(nara.length&&!A.some(k=>(m-k)%12===0))fel.push('skär '+d+v+' takt '+b+' slag '+s+': '+m+' mot '+DEL[d].a[b])})}))}
 for(const f in FORM)for(const q of FORM[f])ok(DEL[q[0]]&&(q[1]==='-'||DEL[q[0]].m[+q[1]]),'del '+q);
 ok(STADMK.bpm[0]>=96,'natten är för långsam');ok(STADMK.bpm[1]>=108,'dagen är för långsam');
 const varv=f=>FORM[f].length*8*4*60/STADMK.bpm[f==='natt'?0:1]/60;
 /* färgen följer dygnet och vädret */
 const dag=(pass,v)=>{S=Object.assign(S0(),{night:5,pass,vad:1});S.dag=nyDag();mode='spel';start();G.tl=[];VAD.tvinga(v);G.time=EKO.oppnar+200;for(let i=0;i<900;i++)VAD.tick(.05);return STADM.farg().map(x=>+x.toFixed(2))};
 const F={natt:dag('natt','klart'),nattregn:dag('natt','regn'),nattsno:dag('natt','sno'),dag:dag('dag','klart'),dagregn:dag('dag','regn'),dagsno:dag('dag','sno')};
 ok(F.natt.join()==='0,0,0','natt '+F.natt);ok(F.nattregn[1]>.8&&!F.nattregn[0],'regn '+F.nattregn);ok(F.nattsno[2]>.8,'snö '+F.nattsno);ok(F.dag[0]>.8&&!F.dag[1],'dag '+F.dag);ok(F.dagregn[0]>.4&&F.dagregn[1]>.8,'dagregn '+F.dagregn);
 /* vädret hörs: eget arrangemang och egen fart, och bytet kommer inom några sekunder även när vädret tvingas fram */
 for(const[n,v]of Object.entries({natt:'natt',nattregn:'natt',dag:'dag',dagregn:'dagregn',dagsno:'dagsno'}))ok(STADM.vilken(F[n])===v,'fel arrangemang '+n+' '+STADM.vilken(F[n]));
 const fart=f=>{STADM.F=f;return 30/STADM.slag()},farter={};for(const n in F)farter[n]=Math.round(fart(F[n]));ok(farter.dag>=112&&farter.dagregn>=92&&farter.dag-farter.dagregn>=12,'farten på dagen '+JSON.stringify(farter));
 /* var den hörs: bara i stan. Allt annat har sin egen musik */
 const hors=()=>{music(.05);return STADM.mal>0},vid=(X,Z)=>{P.in=false;P.x=WX+X;P.y=412+Z/KZ};
 if(!AC)audio();ok(AC,'inget ljud');dag('natt','klart');vid(-420,150);ok(hors(),'tyst i stan');G.hush=true;ok(!hors(),'hörs i tystnaden');G.hush=false;P.in=true;ok(hors(),'tyst i vagnen');
 {const n=STADM.mal;STADM.nara(1);for(let i=0;i<4;i++)music(.05);ok(STADM.mal<n*.3,'viker inte för gatumusikanten');for(let i=0;i<200;i++)music(.05);ok(STADM.mal>n*.9,'kommer inte tillbaka')}
 vid(300,-1200);for(let i=0;i<80;i++){update(.05);music(.05)}ok(PUB.musik()&&!hors(),'hörs i puben '+PUB.musik());
 S.volM=0;vid(-420,150);ok(!hors(),'reglaget biter inte');S.volM=1;
 S.kb.besok=1;P.in=false;KYBL.somna();ok(iKB()&&!hors(),'hörs vid kyrkan');
 S=Object.assign(S0(),{night:5,bil:1,vad:1,omr:'skog'});S.dag=nyDag();mode='spel';start();G.tl=[];for(const[n,X,Z]of[['gården',250,40],['skogen',-830,-560],['stugan',...STIG.ut(0,10)]]){vid(X,Z);ok(!hors(),'hörs i '+n)}
 mode='meny';
 return{fel,F,farter,varv:[varv('natt'),varv('dag')].map(x=>+x.toFixed(1))}}'''
R='''async([f,sek])=>{const a0=AC,m0=MG,o=new OfflineAudioContext(1,44100*sek,44100);AC=o;MG=o.createGain();MG.gain.value=.6;MG.connect(o.destination);const r0=Math.random;let q=7;Math.random=()=>(q=(q*16807)%2147483647)/2147483647;STADM.F=f;STADM.form=STADM.vilken(f);STADM.skriv(sek);Math.random=r0;AC=a0;MG=m0;const d=(await o.startRendering()).getChannelData(0);
 let topp=0,e=0;for(const x of d){topp=Math.max(topp,Math.abs(x));e+=x*x}const fon=[];for(let i=44100;i+22050<=d.length-44100;i+=22050){let s=0;for(let k=0;k<22050;k++)s+=d[i+k]**2;fon.push(Math.sqrt(s/22050))}
 /* hur stor del av ljudet som ligger över 3 kHz */let hp=0,x0=0,y0=0;const al=1/(1+2*Math.PI*3000/44100);for(const x of d){y0=al*(y0+x-x0);x0=x;hp+=y0*y0}
 const b=new Int16Array(d.length);for(let i=0;i<d.length;i++)b[i]=Math.max(-1,Math.min(1,d[i]*2.2))*32767;let s='';const u=new Uint8Array(b.buffer);for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));
 return{topp:+topp.toFixed(3),rms:+Math.sqrt(e/d.length).toFixed(4),svagast:+Math.min(...fon).toFixed(4),starkast:+Math.max(...fon).toFixed(4),vasst:+(hp/e).toFixed(4),wav:btoa(s)}}'''
def spara(m,n,x):
    import wave
    with wave.open(str(Path(m)/(n+'.wav')),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(44100);w.writeframes(base64.b64decode(x))
with sync_playwright() as p:
    b,pg=page(p,{'width':640,'height':360},alla=True);r=pg.evaluate(T);fel=r.pop('fel');print(r);niv=[]
    for n,f in r['F'].items():
        q=pg.evaluate(R,[f,50]);w=q.pop('wav');print(n,q);niv.append(q['rms'])
        if len(sys.argv)>1:spara(sys.argv[1],n,w)
        if q['topp']>.4:fel.append(n+' för starkt')
        if q['vasst']>.02:fel.append(n+' vasst')
        if q['svagast']<.002:fel.append(n+' tyst hål')
    if max(niv)/min(niv)>1.7:fel.append('ojämn nivå')
    print({'fel':fel});b.close();raise SystemExit(bool(fel))
