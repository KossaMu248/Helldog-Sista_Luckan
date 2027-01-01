"""Klicka på folk: Roffe går dit och pratar, släpper om man styr själv, och fastnar aldrig. Räckvidden, och att folk på gatan inte går in i varandra."""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fel=[]
JS=r"""()=>{const F=[],ok=(v,t)=>{if(!v&&!F.includes(t))F.push(t)},ut={};S=S0();S.night=5;S.kap=2;S.gubben.talat=1;S.dag=nyDag();start();G.iz=1;G.tl=[];G.spawnT=1e9;G.time=23*60;
 const st=(X,Z,n=60)=>{P.in=false;KLICK.slapp();for(let i=0;i<n;i++){P.x=WX+X;P.y=412+Z/KZ;update(.05)}render()},av=p=>FOLK.av(p,P.x-WX,Z0(P.y)),tryck=(x,y,z)=>{const q=R3.proj(x+WX,y,z),r=$("stage").getBoundingClientRect();return KLICK.tryck({clientX:r.left+q[0]*r.width,clientY:r.top+q[1]*r.height,target:$("stage")})},pa=p=>{const a=p.a;return a.pos3?tryck(a.pos3[0],a.pos3[1]+60,a.pos3[2]):tryck(a.x-WX,70,Z0(a.y))};
 let fram=0,n=0;for(const[X,Z]of[[-200,240],[150,260],[400,240],[-500,220],[1500,150],[2400,150]]){st(X,Z);const p=FOLK.L.filter(p=>p.a&&R3.har(p.a.sp)&&p.typ!=="gubbe"&&!p.han&&p.Z>-215&&av(p)>90&&av(p)<520)[0];if(!p)continue;n++;ok(pa(p),"trycket tar inte");if(KLICK.a!==p.a)continue;let i=0;while(KLICK.a&&i++<400)update(.05);ok(i<400,"ger aldrig upp");if(p.pr||G.ask||P.sayT>0||p.a&&p.a.sayT>0)fram++;if(G.ask){G.ask=null;drawAsk()}for(let k=0;k<160;k++)update(.05);G.ask=null;drawAsk()}
 ok(n>=3&&fram>=n-1,"kom inte fram: "+fram+" av "+n);ut.klick=[fram,n];
 /* styr man själv släpper han */{st(-200,240);const p=FOLK.L.find(p=>p.a&&av(p)>90&&av(p)<520);if(p&&pa(p)&&KLICK.a){K.right=true;update(.05);K.right=false;ok(!KLICK.a,"släpper inte")}}
 /* tomt på gatan: inget händer, och i vagnen gäller köttet */ok(!tryck(-200,0,560)||KLICK.a,"tryck i vattnet");KLICK.slapp();P.in=true;ok(!tryck(0,70,60),"klick från vagnen");P.in=false;
 /* räckvidden */ok(FOLKT.prat>=75&&FOLKT.prat<=95,"räckvidden "+FOLKT.prat);
 /* förbi varandra: två som går rakt mot varandra och en som står i vägen */{st(3000,300,5);let L=[act("trev",WX-300,412+200/KZ,{amb:true,sd:70}),act("bengt",WX+300,412+200/KZ,{amb:true,sd:70}),act("radd",WX,412+200/KZ,{amb:true,sd:70})];L[0].tx=WX+300;L[1].tx=WX-300;L[0].ty=L[1].ty=412+200/KZ;let min=1e9;for(let i=0;i<260;i++){update(.05);for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)min=Math.min(min,Math.hypot(L[a].x-L[b].x,(L[a].y-L[b].y)*KZ))}ok(min>19,"går in i varandra "+min);ok(Math.abs(L[0].x-WX-300)<30&&Math.abs(L[1].x-WX+300)<30,"kom inte förbi "+[L[0].x-WX,L[1].x-WX]);ut.min=Math.round(min)}
 return{F,ut}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=b.new_page(viewport={"width":1000,"height":620});pg.set_default_timeout(280000);pg.on("pageerror",lambda e:fel.append(str(e)))
    pg.goto("file://"+R+"/dist/index.html");pg.evaluate("window.TEST=1");pg.wait_for_function("window.ALLA");pg.evaluate("requestAnimationFrame=()=>0");r=pg.evaluate(JS);fel+=r["F"];b.close()
print(r["ut"]);print("KLICK:","UNDERKÄNT "+str(fel) if fel else "OK");sys.exit(1 if fel else 0)
