"""Roffe står kvar åt det håll han gick när han stannar. Han vänder sig aldrig om av sig själv, men fingret ska fortfarande visas framåt."""
from common import *
JS=r'''()=>{const fel=[],ut={};let t=1e6;performance.now=()=>t;const steg=(n,d=.04)=>{for(let i=0;i<n;i++){t+=d*1000;update(d);render()}},vinkel=()=>R3.grip().m.ry,skillnad=(a,b)=>Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)));
 S=Object.assign(S0(),{night:2});S.film={pant:1,kast1:1,mask:1,hund:1};document.getElementById("sheet").hidden=true;start();G.tl=[];G.nemCd=1e9;G.spawnT=1e9;G.iz=1;
 for(const[namn,k]of[["upp",["up"]],["ner",["down"]],["vänster",["left"]],["höger",["right"]],["snett upp",["up","right"]]]){P.in=false;P.x=WX-330;P.y=470;P.goal=null;P.fuck=0;steg(3);for(const q of k)K[q]=true;steg(16);for(const q of k)K[q]=false;steg(3);const a=vinkel();steg(70);const b=vinkel();ut[namn]=[+a.toFixed(2),+b.toFixed(2)];if(skillnad(a,b)>.12)fel.push(`${namn}: vänder sig ${skillnad(a,b).toFixed(2)} när han stannat`)}
 const v=Object.values(ut).map(x=>x[0]);if(skillnad(v[0],v[1])<2)fel.push("upp och ner är åt samma håll");P.fuck=2;steg(25);if(skillnad(vinkel(),AZ)>.2)fel.push("fingret visas inte framåt");
 return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':240,'height':160});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(JS));b.close()
