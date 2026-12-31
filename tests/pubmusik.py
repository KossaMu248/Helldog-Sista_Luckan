"""Pubens och rejvets musik: många olika låtar i blandad ordning, irländskt, åttiotal och bas, inga toner som skär, jämn nivå, inget vasst och inga hål. Kör: python3 tests/pubmusik.py"""
from common import *
T='''async()=>{window.TEST=1;const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},{KVALL,LAT,AK,REEL}=PUBL,ut={};
 ok(KVALL.length>=7&&LAT.length>=6&&DLAT.length===LAT.length,"för få låtar");ok(KVALL.filter(l=>l.ir).length===3,"irländska");
 /* melodin mot ackordet: aldrig en halvton ovanför en ackordton på ett betonat slag */
 const skar=(n,m,A,i)=>{if(m&&A.some(k=>((m-k)%12+12)%12===1)&&!A.some(k=>(m-k)%12===0))fel.push("skär "+n+" "+i+": "+m)};
 for(const L of KVALL)if(L.m){ok(L.m.length===L.a.length&&L.a.every(a=>AK[a]),"form "+L.n);L.m.forEach((M,b)=>{ok(M.length===L.n_,"takt "+L.n+b);M.forEach((m,i)=>{if(i%(L.n_===6?3:4)===0)skar(L.n,m,AK[L.a[b]],b+"/"+i)})});const s=PUBL.langd(L)*L.s;ok(s>35&&s<150,"längd "+L.n+" "+s)}
 LAT.forEach((L,l)=>L.mel.forEach((M,b)=>M.forEach((m,i)=>{if(i%4===0)skar("dans"+l,m,L.ack[b],b+"/"+i)})));
 /* ordningen */
 {const n=KVALL.length,o=[];for(let i=0;i<n*6;i++){PUBL.nasta();o.push(PUBL.kvall)}ok(new Set(o).size===n,"alla spelas inte");let rad=0;for(let i=1;i<o.length;i++){ok(o[i]!==o[i-1],"samma två gånger");if(o[i].ir&&o[i-1].ir)rad++}ut.irirad=rad;ok(!rad,"irländskt i rad "+rad);const d=new Set();for(let i=0;i<LAT.length*2;i++)d.add(PUBL.nastaD());ok(d.size===LAT.length,"danslåtar "+d.size)}
 /* spela in: nivå, topp, bas, vasst, hål */
 if(!AC)audio();const a0=AC,m0=MG,niv=[],mat=async(n,l,dans)=>{const sek=dans?34:Math.min(46,PUBL.KVALL[l].m?PUBL.langd(PUBL.KVALL[l])*PUBL.KVALL[l].s:46),o=new OfflineAudioContext(1,22050*sek|0,22050);AC=o;MG=o.createGain();MG.connect(o.destination);try{PUBL.prov(l,sek-.3,dans)}finally{AC=a0;MG=m0}const d=(await o.startRendering()).getChannelData(0);let topp=0,e=0,hp=0,lp=0,x0=0,y0=0,z=0,hal=0;const al=1/(1+2*Math.PI*3000/22050),be=1-Math.exp(-2*Math.PI*160/22050);for(const x of d){topp=Math.max(topp,Math.abs(x));e+=x*x;y0=al*(y0+x-x0);x0=x;hp+=y0*y0;z+=be*(x-z);lp+=z*z}for(let i=22050;i+11025<d.length-33075;i+=11025){let s=0;for(let k=0;k<11025;k++)s+=d[i+k]**2;if(Math.sqrt(s/11025)<.006)hal++}
  const r={topp:+topp.toFixed(2),rms:+Math.sqrt(e/d.length).toFixed(3),bas:+(lp/e).toFixed(2),vasst:+(hp/e).toFixed(3),hal};ut[n]=r;niv.push(r.rms);ok(r.topp<1.1,n+" för stark");ok(r.vasst<.05,n+" vasst");ok(!hal,n+" hål "+hal);return r};
 for(let l=0;l<KVALL.length;l++)await mat(KVALL[l].n,l);const k=Math.max(...niv)/Math.min(...niv);ok(k<1.8,"ojämn kväll "+k.toFixed(2));niv.length=0;for(let l=0;l<LAT.length;l++)await mat(DLAT[l].n,l,1);const q=Math.max(...niv)/Math.min(...niv);ok(q<1.8,"ojämn dans "+q.toFixed(2));ok(ut["Tung botten"].bas>.4&&ut["Elbas och ångest"].bas>.3,"för lite bas");
 /* rejvet: egna skivor, den gamla är kvar, och puben spelar ingen av dem */
 const V=REJV.SKIVOR,pubn=[...KVALL.map(l=>l.n),...DLAT.map(l=>l.n)];ok(V.length>=5&&!V.some(v=>pubn.includes(v.n)),"samma låt på puben");ok(REJV.LEAD.join()==="57,0,0,60,0,0,64,0,0,62,0,0,60,0,55,0"&&REJV.BAS.join()==="33,33,33,33,31,31,36,36","den gamla låten är ändrad");const pm=LAT.flatMap(l=>l.mel.map(m=>m.join()));ok(![...REJV.EU.M,...REJV.TR.M].some(m=>pm.includes(m.join())),"samma melodi på puben");
 {const o=[];for(let k=0;k<V.length*8;k++)o.push(REJV.skiva(k*32));ok(new Set(o.slice(0,V.length)).size===V.length&&!o.some((x,i)=>i&&x===o[i-1]),"skivornas ordning "+o);ok(REJV.skiva(40)===REJV.skiva(32)&&REJV.skiva(63)===REJV.skiva(32),"byter mitt i")}
 {const N=[];for(let l=0;l<V.length;l++){const o=new OfflineAudioContext(1,22050*62,22050);AC=o;MG=o.createGain();MG.connect(o.destination);try{REJV.prov(l,61)}finally{AC=a0;MG=m0}const d=(await o.startRendering()).getChannelData(0);let e=0,tp=0;for(const x of d){e+=x*x;tp=Math.max(tp,Math.abs(x))}const r=Math.sqrt(e/d.length);ut["rejv: "+V[l].n]={rms:+r.toFixed(3),topp:+tp.toFixed(2)};N.push(r);ok(tp<1.2,V[l].n+" för stark "+tp)}ok(Math.max(...N)/Math.min(...N)<1.7,"ojämnt rejv")}
 return{fel,ut}}'''
if __name__=='__main__':
    with sync_playwright() as p:
        b,pg=page(p,{'width':640,'height':360});r=pg.evaluate(T);b.close();print('PUBMUSIK',r);raise SystemExit(bool(r['fel']))
