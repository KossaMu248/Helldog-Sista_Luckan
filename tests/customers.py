"""Kundernas psyke: olika reaktioner, väntan, lugnande, återbetalning, nekande, sällsynt våld, minne, kö, Börje och Rosa."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ny=(id,p,irr=40)=>({id,sp:TY[id].sp,psy:Object.assign({a:"vanlig",tal:50,tem:50,ber:0,sjalv:60,agg:20,hum:50},p),irr,st:"ORDERING",hist:[]});
 const till=(f,svar)=>{for(let i=0;i<6000&&!f();i++){update(.05);G.spawnT=1e9;if(G.ask&&G.ask.res===null&&G.ask.t<G.ask.d-.5)G.ask.res=svar?svar(G.ask):0}return f()},hit=s=>A=>Math.max(0,A.opts.findIndex(o=>o.startsWith(s)));
 const kund=id=>{G.actors=G.actors.filter(a=>a.amb);G.queue=[];G.tasks=G.tasks.filter(t=>t.amb);G.order=G.gral=G.ask=null;G.hold=0;G.tl=[];run(cust(id));till(()=>G.order&&G.queue[0]&&at(G.queue[0]));return G.queue[0]};
 /* samma svar, olika personer */
 ok(reta(ny("trev",{hum:90,tem:10}),"sark")<0,"ironi roar");ok(reta(ny("viktor",{hum:15,tem:80}),"sark")>9,"ironi retar");
 ok(reta(ny("viktor",{tal:10}),"vanta")>reta(ny("trev",{tal:90}),"vanta"),"väntan");ok(reta(ny("trev",{}),"snabb")<-15,"snabb mat lugnar");
 {const c=ny("trev",{}),a=reta(c,"ursakt"),b=reta(c,"ursakt");ok(a<b&&b<0,"ursäkter tappar värde")}
 /* olika utfall, våld sällsynt och bara för den som har det i sig */
 {const n=a=>{let k=0;for(let i=0;i<3000;i++){const p={};for(const d of DRAG)p[d]=rnd(...ARK[a][d]);p.a=a;if(utfall({id:"trev",psy:p,irr:99},9)==="kast")k++}return k/3000};S.night=S.dag.n=3;ok(n("full")===0&&n("otalig")===0,"full och otålig slåss inte");const k=n("konfront");ok(k>.03&&k<.35,"konfrontation "+k)}
 P.in=true;hatch();
 /* pengarna tillbaka */
 let c=kund("sture");if(!(G.order.bet>0))forskott(G.order);const b=G.order.bet,f0=S.dag.bok.aterbet||0;c.irr=80;run(grala(c));till(()=>c.gone,hit("Ge pengarna"));ok((S.dag.bok.aterbet||0)===f0-b,"återbetalt en gång");ok(kmin("sture").ater===1,"minns återbetalningen");till(()=>!G.gral&&!G.order);ok(!G.queue.length&&!G.hold,"kön hel");
 /* nekad */
 c=kund("jurist");c.irr=80;run(grala(c));till(()=>c.gone,hit("Neka"));ok(S.ban.jurist===S.night&&kmin("jurist").neka===1,"nekad");
 /* lugnas ner och får sin mat */
 c=kund("trev");c.irr=74;run(grala(c));till(()=>c.utf,hit("Ursäkt"));ok(c.utf==="lugn"&&!c.gone&&G.order,"lugnad står kvar");till(()=>!G.gral);ok(!(run(grala(c)),till(()=>G.gral,null)),"inget andra gräl")
 /* reserven när ingen tar över. Striden själv provas i strid.py */;let m=null;G.utanStrid=1;const av=BUSS.on("PROJECTILE_ENCOUNTER_REQUESTED",d=>m=d);c=kund("goran");c.gralat=1;c.irr=96;c.psy.agg=99;c.psy.hum=0;c.st="ARGUING";G.gral=c;G.hold++;run((function*(){yield*verkstall(c,"kast");G.hold--;G.gral=null})());till(()=>c.gone,()=>2);av();
 ok(m&&m.typ===MOTE.STANDARD&&m.foremal.length&&m.dialog.length&&m.kap&&m.dag&&m.svar>0,"mötet har allt");ok(c.gone&&!G.hold,"reserven avslutar");G.utanStrid=0;
 ok(begarMote(MOTE.BORJE,{id:"trev",sp:TY.trev.sp}).next().done,"Börje nekas");ok(!PSYK.pant&&!TY.pant&&!nyPsy({id:"pant"}).psy,"Rosa är ingen kund");
 /* minnet sparas */
 S.km.trev=Object.assign(kmin("trev"),{lov:1,sist:1,borta:2});save();ok(load().km.trev.lov===1,"minnet sparas");{c=ny("trev",{});c.gone=0;run(aterblick(c));till(()=>!S.km.trev.lov);ok(!S.km.trev.lov,"återblicken en gång")}
 return JSON.stringify(fel.length?fel:"ok")}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
