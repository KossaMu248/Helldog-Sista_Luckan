"""Lantfolket: bönder, grannar och bybor kommer aldrig till vagnen i stan, inte ens när alla andra redan har varit där. På gården går de före stans folk. Ingen finns två gånger, och alla på gården går att nå och prata med."""
from common import *
T_='''()=>{const fel=[],ok=(v,t)=>{if(!v&&fel.length<30)fel.push(t)},land=id=>!!LGRANN[id]||LKUND[id]&&LKUND[id][1]!=="alla",by=id=>LKUND[id]&&LKUND[id][1]==="by",ut={};window.TEST=1;
 const borja=(omr,b,pass="natt")=>{S=S0();S.night=6;S.kap=3;S.bil=1;S.vad=1;S.omr=omr;S.pass=pass;S.by.besok=b;S.met={kent:1,borje:1};S.film={hund:1,kent:1};S.dag=nyDag();$("sheet").hidden=true;$("menu").hidden=true;start();G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;for(const o of[...G.queue])kill(o);for(let i=0;i<20;i++)update(.05)};
 const dra=n=>{const L=[];for(let i=0;i<n;i++){const id=KVAL.valj();if(id){L.push(id);KVAL.med(id);G.lastT=id}T+=.01}return L};
 /* varje figur har text, sort och namn */for(const id of[...Object.keys(LKUND),...Object.keys(LGRANN)]){ok(TY[id]&&TY[id].sp&&TY[id].ex.length>1&&PSYK[id]&&CHATT.KORT[id],"saknar något: "+id);ok(KVAL.nya.includes(id),"kan inte komma: "+id)}
 for(const id in LKUND)for(const e of LKUND[id][3])ok(e.o.length===3&&e.o.every(o=>o[0]&&o[2]&&/^(sark|snall|konf|neka)$/.test(o[1]))&&e.t,"fel fråga "+id);
 /* stan: aldrig någon från landet. Också när alla har varit där och någon ska komma en gång till */
 for(const b of[0,1]){borja("stad",b);let n=0,rag=0;for(let v=0;v<12;v++){S.dag.kund={};for(const id of dra(40)){n++;if(land(id))ok(0,"lantfolk i stan: "+id);if(LKUND[id])rag++}}ut.stan=[n,rag];
  for(const id of[...Object.keys(TY),...KVAL.nya])S.dag.kund[id]=1;const fk=FOLK.person,an=FOLKT.antal;FOLKT.antal=0;let m=0;for(let i=0;i<300;i++){T+=KVALK.vila*.7;const id=KVAL.valj();if(id){m++;if(land(id))ok(0,"lantfolk i stan en andra gång: "+id);G.lastT=id}}FOLKT.antal=an;ok(m>60,"ingen kom en andra gång "+m)}
 /* gården: först de som bor där, byborna bara när byn är känd */
 for(const b of[0,1]){borja("skog",b);let l=0,n=0,s=0;for(let v=0;v<12;v++){S.dag.kund={};const L=dra(12);ok(new Set(L).size===L.length,"samma två gånger på gården");for(const id of L){n++;if(LKUND[id]||LGRANN[id])l++;if(by(id))s++}}ut["garden"+b]=[n,l,s];ok(l>n*.6,"för få från landet "+l+" av "+n);ok(b?s>0:!s,"bybor "+s+" när byn "+(b?"är":"inte är")+" känd")}
 /* de som står på gården */
 for(const pass of["natt","dag"]){borja("skog",1,pass);for(const k in LANT.nu){const a=LANT.nu[k];ok(G.actors.filter(x=>!x.gone&&x.sp===a.sp).length===1,"två av "+k)}const vill=Object.keys(LGARD).filter(k=>pass==="natt"||!LGARD[k].bil/* raggarna är där bara på natten */);ok(vill.every(k=>LANT.nu[k])&&Object.keys(LANT.nu).length===vill.length,"fel folk på gården "+pass+": "+Object.keys(LANT.nu));
  for(const k in LANT.nu){const a=LANT.nu[k];let n=0;for(let v=0;v<16;v++){const x=a.X+Math.cos(v*.393)*40,z=a.Zl+Math.sin(v*.393)*40;if(NEM.fri(x,z))n++}ok(n>3,"går inte att gå fram till "+k+" "+n);const p=GARDPL.find(p=>p.n===LGARD[k].n);ok(p,"ingen knapp "+k);a.say=null;p.f();ok(LGARD[k].r.includes(a.say),"säger inget: "+k)}
  /* blir den som står där kund går han till luckan därifrån, och det blir aldrig två */
  if(pass==="dag"){const a=LANT.nu.gote,x=a.x;run(cust("lGote"));let max=0;for(let i=0;i<400;i++){update(.05);max=Math.max(max,G.actors.filter(c=>!c.gone&&c.sp===SP.gote).length)}ok(max===1,"två Göte "+max);ok(!LANT.nu.gote,"står kvar fast han är kund")}}
 /* i stan står ingen av dem */borja("stad",1);ok(!Object.keys(LANT.nu).length&&!G.actors.some(a=>a.lant),"lantfolk står i stan");
 return[fel,ut]}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':960,'height':540},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0");f,u=pg.evaluate(T_);b.close()
print(u);print('FEL:' if f else 'OK',*f,sep='\n' if f else ' ');raise SystemExit(bool(f))
