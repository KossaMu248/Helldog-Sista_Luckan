"""Bänkarna på Kyrkbacken: varje ledig plats går att sitta på och att komma ifrån, ingen svävar och ingen går genom ryggen, två sitter aldrig i varandra, och man hittar dit med spaken."""
from common import *
T=r"""()=>{const fel=[],ut={};const ok=(v,t)=>{v||fel.push(t)};window.VADERTEST=1;
S=S0();S.night=6;S.kap=3;S.met.pant=1;S.vad=1;S.satan.presented=1;S.dag=nyDag();start();G.iz=1;P.in=false;G.time=21.2*60;S.kb=kbNy_();S.kb.besok=3;KYBL.test=1;
const steg=(n=1)=>{for(let i=0;i<n;i++)update(.05)},rum=v=>{KYBL.avbryt();KYBL.bygg();P.in=false;P.sitt=null;P.lock=false;KYBL.stall(KYBL.ax(v,0),v==="ute"?190:-60,0);KYBL.folkIn(v);renderCook();steg(2)};
let n=0;for(const v of["kyrka","hem","sjuk","ute"]){rum(v);G.time=21.2*60;const B=BNK.L.filter(b=>b.k===v&&(!b.kan||b.kan()));ok(B.length>0,"inga bänkar i "+v);
 for(const b of B){const a0=b.lg?b.z0:b.x0,a1=b.lg?b.z1:b.x1,sett=[];
  for(let x=a0;x<=a1;x+=30){G.time=21.2*60;const q=BNK.plats(b,x);if(q==null)continue;const[bx,bz]=BNK.var_(b,q),s=Math.sin(b.ry),c=Math.cos(b.ry);
   /* från någon fri plats intill ska knappen finnas */let hit=null;for(const d of[30,34,38,44,-30,-34,-38,-44]){const X=KYBL.ax(v,bx+s*d),Z=bz+c*d;if(friKB(X,Z)){hit=[X,Z];KYBL.stall(X,Z,0);const k=KYBL.nara();if(k&&/Sätt dig/.test(k.n))break;hit=null}}
   if(!hit)continue;const k=KYBL.nara();k.f();ok(P.sitt&&P.sitt.p.bnk,v+" satte sig inte "+[bx|0,bz|0]+" "+k.n);if(!P.sitt)continue;steg(14);ok(P.sitt&&P.sitt.u===1,"kom inte ner");if(!P.sitt)continue;n++;sett.push(Math.round(P.sitt.p.v));
   for(const f of BNK.folk(P.sitt.p.bank))ok(Math.abs(f-P.sitt.p.v)>=(b.platser?11:BNKK.glest-.1),"sitter i någon "+v+" "+[f|0,P.sitt.p.v|0]);
   const r=KYBL.nara();ok(r,"ingen knapp när han sitter "+v);K.down=true;steg(8);K.down=false;ok(!P.sitt,"reser sig inte "+v);ok(friKB(P.x-WX,Z0(P.y)),"står i något efteråt "+v+" "+[P.x-WX-KYBL.ax(v,0)|0,Z0(P.y)|0]);P.sitt=null}
  ok(new Set(sett).size>=Math.min(2,Math.floor((a1-a0)/90)+1)||BNK.folk(b).length>0,"för få platser på bänken i "+v+" "+[a0|0,b.z|0,sett.length])}}
ut.satt=n;
/* mätt ur bilden: baken på sitsen, ryggen framför ryggstödet, för Roffe och alla andra */
ut.matt=[];for(const v of["kyrka","hem","sjuk"]){rum(v);G.time=21.2*60;const b=BNK.L.find(b=>b.k===v&&BNK.folk(b).length===0)||BNK.L.find(b=>b.k===v);if(!b)continue;const[bx,bz]=BNK.var_(b,BNK.plats(b,b.lg?(b.z0+b.z1)/2:(b.x0+b.x1)/2));KYBL.stall(KYBL.ax(v,bx),bz+Math.cos(b.ry)*34,0);BNK.sitt(b,1);R3.klipp();steg(4);for(let i=0;i<30;i++)render();
 for(const a of[P,...Object.values(KYBL.F)]){const B=a===P?P.sitt&&P.sitt.p.bank:a.bank;if(!B||a.gone)continue;const q=R3.sitKoll(a,B);if(!q)continue;ut.matt.push([v,(a.sp.n||"").slice(0,8),q.glapp,q.rygg]);ok(Math.abs(q.glapp)<2.2,v+" "+a.sp.n+" svävar eller sjunker "+q.glapp);ok(B.b==null||q.rygg<2.2,v+" "+a.sp.n+" går genom ryggen "+q.rygg)}P.sitt=null}
/* prästen i predikstolen syns i bild under mässan, och Roffe också */
{rum("kyrka");for(const[z,s]of[[KYB.bank[0],1],[KYB.bank[2],-1],[KYB.bank[4],1]]){S.kb.massT="";S.kb.massa=0;G.time=22*60;KYBL.avbryt();P.sitt=null;const b=BNK.L.find(b=>b.k==="kyrka"&&b.z===z&&(s>0?b.x0>0:b.x1<0));KYBL.massa(b);steg(20);ok(KYBL.M&&KYBL.M.k==="massa","ingen mässa");for(let i=0;i<50;i++)render();const p=KYBL.F.prast,q=R3.proj(p.x,130,Z0(p.y)),r=R3.proj(P.x,70,Z0(P.y));ok(q[0]>.05&&q[0]<.95&&q[1]>.05&&q[1]<.8,"prästen utanför bild "+q.map(v=>+v.toFixed(2)));ok(r[0]>.04&&r[0]<.96&&r[1]>.05&&r[1]<.93,"Roffe utanför bild "+r.map(v=>+v.toFixed(2)))}KYBL.avbryt();P.sitt=null}
/* den som lyssnar i biktstolen syns aldrig */{KYBL.stall(KYBL.ax("kyrka",-206),-520,0);S.kb.bikt={};KYBL.bikt_(BIKT[0].id);steg(60);ok(G.ask,"ingen fråga");ok($("ti").hidden,"porträttet syns i bikten");ok(KYBL.F.prast.osynlig,"prästen syns i båset");KYBL.avbryt();G.ask=null}
ok(!SP.prast.fem&&!/long|bun|bob/.test(SP.prast.hs)&&SP.prast.v<150,"prästen ska vara en man");
return JSON.stringify({fel:fel.length?fel.slice(0,20):"inga",ut})}"""
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));print(pg.evaluate("JSON.stringify(DG.fel)"));b.close()
