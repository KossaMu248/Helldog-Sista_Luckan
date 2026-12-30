# Fallen: fyra sorter, kroppen får aldrig hamna inne i något, och alla kommer upp igen.
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)},Z=()=>(P.y-412)*KZ,X=()=>P.x-WX;
 document.getElementById("nytt").click();for(let i=0;i<40;i++)update(.05);G.iz=1;G.tl=[];G.spawnT=9999;P.in=false;G.actors=[];G.queue=[];
 const satt=(x,z)=>{P.x=WX+x;P.y=412+z/KZ;P.fall=0;P.kx=0};
 /* var kroppen hamnar: från fötterna till huvudet */
 const punkter=f=>{const L=f.typ==="sitt"?52:112,U=[];for(let s=18;s<=L;s+=8)for(const b of f.typ==="sitt"||s<35||s>95?[0]:[-20,0,20])U.push([f.X+Math.sin(f.D)*s+Math.cos(f.D)*b,f.Z+Math.cos(f.D)*s-Math.sin(f.D)*b]);return U};
 const typer={},stallen=[[0,60],[0,34],[-150,20],[300,-190],[KONT[0],-60],[KONT[1],-60],[-790,310],[200,-150],[985,-140],[560,-1130],[-560,60],[100,380],[-1000,-190]];let trang=0,n=0,rad=0,mest=0,fore="";
 for(const[x,z]of stallen){if(!NEM.fri(x,z))continue;for(let i=0;i<60;i++){const ry=Math.random()*6.28,v=i%3?200:0,f=NEM.fallplan(x,z,ry,Math.sin(ry)*v,Math.cos(ry)*v,P);n++;typer[f.typ]=(typer[f.typ]||0)+1;rad=f.typ===fore?rad+1:1;fore=f.typ;if(x===0&&z===60)mest=Math.max(mest,rad);
   const i_=punkter(f).filter(p=>!NEM.fri(p[0],p[1],4)).length;if(i_)f.typ==="sitt"?trang++:ok(false,"ligger i något vid "+x+","+z+" "+f.typ)}}
 for(const t of["rygg","mage","sida","sitt"])ok(typer[t]>n*.06,"för få: "+t+" "+typer[t]+"/"+n);ok(trang<n*.03,"sitter i något "+trang+"/"+n);ok(mest<9,"samma fall "+mest+" gånger i rad");
 /* öppen yta: knuffen avgör hållet */
 {let r=0;for(let i=0;i<60;i++){const f=NEM.fallplan(100,120,0,200,0,P);if(Math.sin(f.D)>.2)r++}ok(r>50,"faller åt fel håll "+r+"/60")}
 /* hela fallet på riktigt, för Roffe: huvudet går ner, inget NaN, och han står rakt efteråt */
 for(let k=0;k<12;k++){satt(100,120);NEM.ramla(P,1.9,1);let lag=0;for(let i=0;i<60;i++){update(.04);if(P.fall>0){const o=NEM.kropp();ok(o&&o.fal&&isFinite(o.fal.th)&&isFinite(o.dy),"trasig kropp");if(o.fal.th>1.2||o.golv>.8)lag++;ok(o.fal.th<1.75,"går genom marken")}}ok(lag>8,"kom aldrig ner "+P.F.typ+lag);ok(!(P.fall>0),"ligger kvar");render()}
 return{F,typer,trang,n,mest}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(240000);pg.on('pageerror',lambda e:fel.append(str(e)))
    if os.path.exists(R+'/vendor/three.min.js'):pg.route('**/three.min.js',lambda r:r.fulfill(path=R+'/vendor/three.min.js',content_type='text/javascript'));pg.route('**fonts.g**',lambda r:r.abort())
    pg.goto('file://'+R+'/dist/index.html',wait_until='domcontentloaded');pg.evaluate("window.TEST=1");pg.wait_for_function('window.ALLA');pg.evaluate("requestAnimationFrame=()=>0")
    r=pg.evaluate(JS);b.close()
print(r);fel+=r['F'];print('FEL:' if fel else 'OK',*fel,sep='\n' if fel else ' ');raise SystemExit(bool(fel))
