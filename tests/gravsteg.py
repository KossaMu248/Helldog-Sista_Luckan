"""Kyrkogården i fem steg, ett per kapitel: allt går att nå i varje steg, det som hör till ett steg finns bara där, Roffe och Verner säger sin sak en gång, grenen går att dra undan, och ingenting nämner moral."""
from common import *
T=r"""()=>{const fel=[],ut={antal:{}};const ok=(v,t)=>{v||fel.push(t)};window.VADERTEST=1;const KX=KYB.X;
const ny=k=>{S=S0();S.night=6;S.kap=k;S.met.pant=1;S.satan.presented=1;S.film={hund:1,kent:1,pant:1};S.cash=900;S.dag=nyDag();start();G.iz=1;P.in=false;G.time=21.2*60;S.kb=kbNy_();S.kb.besok=3;S.by=byNy_();KYBL.test=1;KYBL.bygg();dit(2040,-300)};
const dit=(x,z)=>{KYBL.avbryt();P.sitt=null;P.in=false;KYBL.stall(KX+x,z,0);KYBL.folkIn("ute");renderCook()};
const steg=(n=1)=>{for(let i=0;i<n;i++){update(.05);if(G.ask&&G.ask.res===null)choose(0)}},klar=()=>{let i=0;while(KYBL.M&&i++<4000)steg();return!KYBL.M};
for(let k=1;k<=5;k++){ny(k);ok(GRAVS.steg()===k,"steget "+k);
 /* rutor om åtta från grinden: alla stenar och allt annat går att nå */const Q=[[2040/8|0,-200/8|0]],s=new Set([Q[0].join()]);for(let h=0;h<Q.length;h++)for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const c=[Q[h][0]+a,Q[h][1]+b],n=c.join(),x=c[0]*8,z=c[1]*8;if(s.has(n)||x<1600||x>2480||z<-830)continue;if(friKB(KX+x,z)){s.add(n);Q.push(c)}}
 const L=KYBL.PLK.filter(p=>p.k==="ute"&&p.b[0]>1600&&p.b[1]<2480&&p.b[3]<-236);let n=0;for(const p of L){if(p.kan&&!p.kan())continue;n++;ok(Q.some(([x,z])=>avL(p.b,x*8,z*8)<p.r-2),"når inte i steg "+k+": "+(typeof p.n==="function"?p.n():p.n)+" "+p.b)}ut.antal[k]=n;
 /* Roffe säger sin sak en gång */const sagt=[];const s0=say;dit(2040,-330);P.sayT=0;G.tasks=[];steg(10);ok(S.by.gst===k,"steg "+k+" märks inte");ok(P.say===GRAVST[k].r[0]||G.tasks.length>0,"säger inget i steg "+k);steg(140);
 /* Verner */dit(KYB.oppen[0]-58,KYB.oppen[1]+80);if(KYBL.F.verner){ok(GRAVS.verner()!==false,"Verner är tyst i steg "+k);ok(klar(),"Verner fastnar");ok(S.by.gvst===k&&GRAVS.verner()===false,"Verner säger om det i steg "+k)}else ok(0,"ingen Verner");
 const namn=L.filter(p=>!p.kan||p.kan()).map(p=>typeof p.n==="function"?p.n():p.n).join("|");ok(/Dra undan grenen/.test(namn)===(k===1),"grenen i steg "+k);ok(/lövhögen/.test(namn)===(k===2),"löven i steg "+k);ok(/kölapp/.test(namn)===(k>2),"automaten i steg "+k);ok(/skylten/.test(namn)===(k>3),"skylten i steg "+k);ok(/monumentet/.test(namn)===(k===5),"monumentet i steg "+k);
 for(const t of[/grenen/,/lövhögen/,/kölapp/,/skylten/,/monumentet/]){const p=L.find(p=>(!p.kan||p.kan())&&t.test(typeof p.n==="function"?p.n():p.n));if(!p)continue;{let b=null;for(let r=18;r<90&&!b;r+=6)for(let i=0;i<12&&!b;i++){const w=i*.5236,x=(p.b[0]+p.b[1])/2+Math.cos(w)*r,z=(p.b[2]+p.b[3])/2+Math.sin(w)*r;if(friKB(KX+x,z))b=[x,z]}dit(...(b||[2040,-300]))}p.f();ok(klar(),"fastnar "+t);steg(80);ok(friKB(P.x-WX,Z0(P.y)),"står i något efter "+t+" "+[P.x-WX-KX|0,Z0(P.y)|0])}
 if(k===1){ok(S.by.gren===1,"grenen ligger kvar");ok(friKB(KX+GRAVS.GREN[0],GRAVS.GREN[1]),"grenen är i vägen fast den är borta")}
 for(let i=0;i<3;i++)render()}
/* sparningen */{const o=byFlytta(JSON.parse(JSON.stringify(S.by)));ok(o.gst===5&&o.gvst===5,"sparas inte");ok(byFlytta({}).gst===0,"gammal sparning")}
ok(!/moral|ondska|godhet|medkänsla|Satan|Lucifer/i.test(JSON.stringify(GRAVST)),"avslöjar något");
return JSON.stringify({fel:fel.length?fel.slice(0,24):"inga",ut})}"""
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1100,'height':700},alla=True);pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));print(pg.evaluate("JSON.stringify(DG.fel)"));b.close()
