"""Ägarens tre beaglar (beagle.js, hundar.js): rörelse, klapp, korv, att de går undan, bara finns på gården och att de aldrig är i vägen."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)};window.HUNDTEST=1;
 const dag=()=>{$("sheet").hidden=true;$("menu").hidden=true;S=Object.assign(S0(),{night:2,cash:300,bil:1,omr:"skog",vad:1});S.film={pant:1,kast1:1,mask:1,hund:1};start();G.iz=1;G.tl=[];G.spawnT=1e9;G.nemCd=1e9;for(let i=0;i<4;i++)update(.05)},vant=(s,f)=>{for(let i=0;i<s/.05;i++){update(.05);f&&f()}};
 try{dag();const H=()=>HUNDAR.L;ok(H().length===3&&BGL.every(b=>R3.har(b)),"tre hundar");ok(BGL.every(b=>!G.actors.some(a=>a.sp===b)),"i kön");
 /* de går omkring utan att gå in i något eller försvinna */
 let ur=0,st=new Set(),rort=0;const p0=H().map(h=>[h.X,h.Z]);P.in=true;vant(150,()=>{for(const h of H()){st.add(h.st);if(!NEM.fri(h.X,h.Z,5))ur++;if(!isFinite(h.X+h.Z+h.ry))fel.push("NaN")}});H().forEach((h,i)=>rort+=Math.hypot(h.X-p0[i][0],h.Z-p0[i][1]));ok(!ur,"i ett hinder "+ur);ok(st.has("ligg")&&st.has("sitt")&&st.has("ga"),"gör för lite "+[...st]);ok(rort>10,"rör sig inte");ok(H().every(h=>Math.hypot(h.X-HUNDK.hem[h.i][0],h.Z-HUNDK.hem[h.i][1])<260),"för långt bort");
 /* klappa: tålamod en gång, sedan bara glad */
 dag();P.in=false;const h=H()[0];HUNDAR.lage(h,"sitt",99);P.x=h.X+WX+30;P.y=412+h.Z/KZ;G.pat=50;G.cans=[];G.warm=[];let q=near();ok(q&&q.n==="Klappa hunden","klappa "+(q&&q.n));if(q)q.f();ok(G.pat>55&&h.glad>0&&HUNDAR.zoom(),"ingen glädje");const m0=JSON.stringify(S.moral);vant(2);const p1=G.pat;q=near();q&&q.f();ok(G.pat-p1<2,"tålamod hela tiden");
 /* korv */vant(2);G.warm=[{k:"korv",a:1,b:1,f:true}];P.x=h.X+WX+30;P.y=412+h.Z/KZ;const kr=S.cash;H().forEach((o,i)=>{if(i)o.X+=300});q=near();ok(q&&q.n==="Ge hunden en korv","korv "+(q&&q.n));if(q)q.f();ok(!G.warm.length&&h.atit&&h.st==="folj"&&S.cash===kr,"korven");G.warm=[{k:"korv",a:1,b:1,f:true}];vant(2);P.x=h.X+WX+30;P.y=412+h.Z/KZ;q=near();ok(q&&q.n==="Klappa hunden","två korvar");ok(JSON.stringify(S.moral)===m0,"moralen");
 /* följer efter */h.t=60;P.x=h.X+WX+260;vant(6);ok(Math.hypot(P.x-WX-h.X,Z0(P.y)-h.Z)<120,"följer inte");
 /* helveteshunden: de går undan, ingen fråga, och kommer hem igen */
 P.sp=SP.hund;P.beast=9;vant(4);ok(H().every(o=>o.st==="radd")&&H().every(o=>Math.hypot(P.x-WX-o.X,Z0(P.y)-o.Z)>40),"går inte undan");P.sp=SP.hund;ok(HUNDAR.nara()===null,"klappa som hund");P.beast=0;P.sp=SP.roffe;G.kok=G.combo=null;vant(12);ok(H().every(o=>o.st!=="radd"),"rädda för alltid");
 /* inte i vägen för vagnen */
 dag();P.in=false;H().forEach(o=>{o.X=LA.x1+27;o.Z=18});P.x=WX+LA.x1+27;P.y=412+18/KZ;G.cans=[];q=near();ok(q&&q.n==="Gå in i vagnen","tar vagnens plats");save();ok(!/bgl/.test(localStorage.getItem("sistaluckan")),"sparas");
 /* aldrig i stan */S.omr="stad";start();G.iz=1;vant(20);ok(!H().length,"hundar i stan");P.in=false;for(const[a,b]of HUNDK.hem){P.x=a+WX;P.y=412+b/KZ;const q=near();ok(!q||!/hunden/.test(q.n),"klappa i stan")}S.omr="skog";start();G.iz=1;vant(1);ok(H().length===3,"inga hundar på gården");S.omr="stad";start();
 }catch(e){fel.push(String(e.stack).slice(0,600))}window.HUNDTEST=0;return JSON.stringify({fel:fel.length?fel:"inga"})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.wait_for_function('window.ALLA');pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
