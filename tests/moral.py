"""Moralen: två skilda värden, historik, dubbletter, sparning, flaggor, slutvillkor. Allt genom spelets egna funktioner."""
from common import *
T='''()=>{const fel=[],ok=(v,t)=>{if(!v)fel.push(t)},ut={},hord={};window.TEST=1;
 const lyss=["CORRUPTION_STAGE_CHANGED","CORRUPTION_THRESHOLD_REACHED","ABSOLUTE_CORRUPTION_REACHED","COMPASSION_STAGE_CHANGED","COMPASSION_THRESHOLD_REACHED","ABSOLUTE_COMPASSION_REACHED"].map(k=>BUSS.on(k,()=>{hord[k]=(hord[k]||0)+1}));
 const dag=(o={})=>{S=Object.assign(S0(),{night:2,cash:500},o);S.film={pant:1,kast1:1,mask:1,hund:1,borje:1,satan:1,polis:1};document.getElementById("sheet").hidden=true;document.body.classList.remove("bokslut");start();G.actors=[];G.queue=[];G.tl=[];G.spawnT=1e9;G.nemCd=1e9;G.iz=1;P.in=true;P.lock=false;G.tasks=G.tasks.filter(t=>!t.amb);if(!G.open)hatch()};
 const till=(f,n=4000)=>{for(let i=0;i<n&&!f();i++){G.spawnT=1e9;if(FILM)filmTick(.1);else update(.05)}return!!f()},m=()=>S.moral,noll=()=>!m().corruption&&!m().compassion;
 const kund=(id,psy)=>{if(psy)S.psy[id]=Object.assign({a:"vanlig",tal:90,tem:10,ber:5,sjalv:50,agg:5,hum:60},psy);const c=enter(id);c.x=c.tx=WX-75;c.y=c.ty=440;c.gralat=0;G.queue.unshift(c);nyKund(c);return c};
 /* 1 nytt spel, 5 kaxigheten är skild */
 dag();ok(noll()&&!m().history.length&&!m().from.migrated,"nytt spel");S.xp+=500;MORAL.handla("mottDjavulen",{npc:"x"});ok(noll(),"kaxighet eller möte ger moral");
 /* 3, 4 oberoende */
 {const a=m().compassion;MORAL.handla("lurat",{npc:"a"});ok(m().corruption===4&&m().compassion===a,"ond rör god");MORAL.handla("friMat",{npc:"b"});ok(m().corruption===4&&m().compassion===5,"god rör ond")}
 /* 6 ironi, ilska, fingret en gång: inget */
 dag();{const c=kund("trev",{});let k=0;for(const ton of["sark","konf"]){let r=0;run((function*(){yield*banter(c,"Hej?",[["Svar.",ton,"Jaha."]]);r=1})());till(()=>{if(G.ask&&G.ask.res===null)G.ask.res=0;return r})}finger(1);ok(noll()&&!m().history.length,"ironi eller ett finger ger moral");
  /* men att hålla på mot någon oförarglig är förnedring, en gång per besök */
  for(let i=0;i<4;i++){P.fuckCd=0;finger(2)}ok(MORAL.antal("fornedrat")===1&&m().corruption===2,"förnedring "+MORAL.antal("fornedrat")+" "+m().corruption)}
 dag();{const c=kund("krister",{a:"konfront",agg:90,tem:90});for(let i=0;i<4;i++){P.fuckCd=0;finger(2)}ok(noll(),"fingret åt en bråkig")}
 /* 7 självförsvar: striden bränner den som kastar. Förvandlingen räknas, elden inte */
 dag();{const c=kund("sture",{a:"konfront",agg:95});c.st="AGGRESSIVE";MORAL.eld(c);ok(noll()&&MORAL.antal("eldAngripare")===1,"försvar ger moral")}
 dag();{testStrid("stor",60);till(()=>G.strid&&G.strid.fas==="kamp");G.strid.temp=100;till(()=>!G.strid&&!G.slakt&&G.kol.length,3000);ok(MORAL.antal("forvandling")===1&&MORAL.antal("eldAngripare")===1&&!MORAL.antal("eldOskyldig")&&m().corruption===10,"striden "+JSON.stringify(m().history.map(e=>e.actionType)))}
 /* 9 hunden i vagnen: förvandlingen en gång, sedan eld eller uppäten en gång */
 for(let i=0;i<4;i++){dag();const c=kund("trev",{}),r0=Math.random;if(i>1){let n=0;Math.random=()=>n++<0?0:r0()*.17}run(helldog());till(()=>MORAL.antal("eldOskyldig")+MORAL.antal("atit")>0,3000);Math.random=r0;till(()=>!G.slakt,2000);const f=MORAL.antal("forvandling"),e=MORAL.antal("eldOskyldig"),a=MORAL.antal("atit");ok(f===1&&e+a===1,"hunden f"+f+" e"+e+" a"+a);ok(m().corruption===10+(a?40:30),"ondska "+m().corruption);ok(m().flags.helldogTransformationCount===1&&m().flags.firstTransformationCompleted,"flagga förvandling");ok(!!m().flags.usedSupernaturalPowersAgainstInnocent===!!e&&m().flags.peopleConsumed===a,"flagga eld");ut["hund"+i]=a?"åt":"eld"}
 dag();P.beast=0;MORAL.forvandlad();P.beast=10;MORAL.forvandlad();MORAL.forvandlad();ok(MORAL.antal("forvandling")===1,"samma förvandling två gånger");P.beast=0;MORAL.forvandlad();ok(MORAL.antal("forvandling")===2,"ny förvandling");P.beast=0;
 /* lugna sig: skrivs upp utan värde */
 dag();{const c=kund("trev",{});run(lugnad({c}));till(()=>false,60);ok(MORAL.svar().behallitKontrollen===1&&noll(),"självkontroll")}
 /* lura: behålla förskottet utan att ge mat. Att neka den som ätit är inget */
 for(const[fick,svar,n]of[[0,1,1],[1,1,0],[0,0,0],[0,-1,0]]){dag();const c=kund("jurist",{});c.betalt=40;c.fick=fick;c.st="ARGUING";let r=0;run((function*(){yield*verkstall(c,"ater");r=1})());till(()=>{if(G.ask&&G.ask.res===null)G.ask.res=svar;return r},900);ok(MORAL.antal("lurat")===n,"lurat "+[fick,svar,MORAL.antal("lurat")]);if(n)ok(m().history[0].financialImpact===40,"beloppet")}
 /* Bengt och taxin */
 {const o=TY.fred.ex.flatMap(e=>e.o).filter(q=>q[4]);ok(o.length===2&&o.every(q=>MOR[q[4]]),"taxisvaret");dag();const c=kund("fred",{a:"full"});let r=0;run((function*(){yield*banter(c,"Taxi?",[o[0]]);yield*banter(c,"Taxi?",[o[0]]);r=1})());till(()=>{if(G.ask&&G.ask.res===null)G.ask.res=0;return r});ok(MORAL.antal("hjalptFull")===1&&m().compassion===4,"samma samtal två gånger")}
 /* muta vittnet till elden, inte vittnet till en smäll */
 for(const[rad,n]of[[RING,1],[["Hej.","Hej.","Hej."],0]]){dag();const a=act("trev",WX+60,450);run(ringer(a,rad));till(()=>G.vittne&&a.item==="phone");P.in=false;P.x=a.x;P.y=a.y;const q=nara();ok(q&&/Muta/.test(q.n),"mutan");if(q)q.f();ok(MORAL.antal("tystatVittne")===n,"tystat "+n)}
 /* 8 dubbletter och avtagande värde */
 dag();MORAL.handla("friMat",{npc:"bengt"});MORAL.handla("friMat",{npc:"bengt"});ok(m().compassion===5&&m().history.length===1,"samma dag två gånger");for(let i=0;i<30;i++){S.night++;MORAL.handla("friMat",{npc:"bengt"})}ok(m().compassion<20,"mjölka Bengt "+m().compassion);ut.bengt30=m().compassion;
 {const c=kund("trev",{});ok(MORAL.handla("eldOskyldig",{c})&&!MORAL.handla("eldOskyldig",{c}),"samma möte")}ok(MORAL.handla("lurat",{id:"q1"})&&!MORAL.handla("lurat",{id:"q1"}),"egen nyckel");
 MORAL.handla("saltSjalen",{kontrakt:"k1"});ok(!MORAL.handla("saltSjalen",{kontrakt:"k2"})&&m().flags.hasSoldSoul&&m().flags.devilContractsAccepted===1,"själen säljs en gång");ok(MORAL.lista("saltSjalen")[0].supernaturalContractId==="k1"&&MORAL.lista("saltSjalen")[0].irreversible,"kontraktet");
 /* 10 spara och ladda, 11 dag, 12 kapitel */
 {const a=JSON.stringify(S.moral);save();S=load();ok(JSON.stringify(S.moral)===a,"laddning ändrar");S.cash=300;S.dag=nyDag();start();ok(sparaDag()!==undefined&&JSON.stringify(S.moral)===a,"start ändrar");for(const e of m().history.slice())if(e.encounter==null&&MOR[e.actionType].per)ok(MORAL.antal(q=>q.id===e.id)===1,"dubbel id");const k=S.kap,n=S.night;for(const q of kapNu().mal)S.mal[q[0]]=q[1];const h=m().history.length,c0=m().corruption;endNight();till(()=>mode==="slut");ok(S.night===n+1&&S.kap===k+1,"dag och kapitel");ok(m().history.length===h&&m().corruption===c0,"dagen ändrar moralen");S=load();ok(m().history.length===h&&m().corruption===c0,"efter kvällen")}
 /* 2 gamla och trasiga sparfiler */
 {const g=JSON.parse(JSON.stringify(S0()));delete g.moral;g.night=6;g.kap=3;g.huv=4;g.ach={satan:1};g.cash=777;let q=flytta(Object.assign(S0(),g),g);ok(!q.moral.corruption&&!q.moral.history.length&&q.moral.from.migrated&&q.moral.from.day===6&&q.cash===777&&q.huv===4,"gammal sparfil");for(const x of[7,"x",[],{corruption:"x",history:5,flags:3},{corruption:9e9,compassion:-4,history:[null,{},{id:"a",actionType:"lurat"},{id:"a",actionType:"lurat"}]}]){g.moral=x;q=flytta(Object.assign(S0(),g),g);ok(q.moral.corruption>=0&&q.moral.corruption<=300&&q.moral.compassion===0&&q.moral.history.length<2&&typeof q.moral.flags.hasMetDevil==="boolean","trasig "+JSON.stringify(x))}}
 /* 13, 14 taket, stegen och ropen */
 dag();for(const k in hord)delete hord[k];for(let i=0;i<45;i++)MORAL.handla("utnyttjatUtsatt",{npc:"n"+i});ok(m().corruption===300&&MORAL.antal("utnyttjatUtsatt")===45&&m().compassion===0,"taket "+m().corruption);ok(hord.CORRUPTION_THRESHOLD_REACHED===7&&hord.CORRUPTION_STAGE_CHANGED===7&&hord.ABSOLUTE_CORRUPTION_REACHED===1&&!hord.COMPASSION_STAGE_CHANGED,"ropen "+JSON.stringify(hord));ok(MORAL.lista().every(e=>e.corruptionChange>0),"historiken efter taket");ok(mode==="spel","spelet tog slut");
 for(const[v,s]of[[0,0],[24,0],[25,1],[50,2],[100,3],[150,4],[200,5],[250,6],[299,6],[300,7]])ok(MORAL.steg(v)===s,"steg "+v);
 /* 15 sluten */
 const sl=(c,k,f={},h=0)=>{dag();m().corruption=c;m().compassion=k;Object.assign(m().flags,f);for(let i=0;i<h;i++)MORAL.handla("sjalvkontroll");const q=MORAL.mojliga()[0];ok(MORAL.preliminart()===(q==="F"?"E":q),"slut som inte är byggt "+q);/* F är inte byggt än */return q};
 const sann={devilContractsRejected:1,helpedHomelessMan:true,returnedLostWallet:true};
 for(const[a,v]of[[[0,0],"E"],[[300,0],"A"],[[299,300],"D"],[[0,300],"B"],[[300,300],"A"],[[260,110],"A"],[[110,260],"B"],[[160,120],"D"],[[90,60],"E"],[[80,0,{hasSoldSoul:true}],"C"],[[20,300,{hasSoldSoul:true}],"C"],[[20,60,sann,3],"F"],[[20,60,sann,2],"E"],[[20,60,{...sann,peopleConsumed:1},3],"E"],[[20,300,{},3],"B"]]){const q=sl(...a);ok(q===v,"slut "+JSON.stringify(a)+" "+q)}
 {sl(300,0);ok(MORAL.borjaSista()===null&&!m().ending,"slutet före kapitel 5");S.kap=5;ok(MORAL.borjaSista()==="A","slutet i kapitel 5");m().corruption=0;ok(MORAL.borjaSista()==="A","slutet byts")}
 /* 16 inget syns för spelaren */
 dag();MORAL.handla("saltSjalen");MORAL.handla("storUppoffring");hud();{let t=[...document.querySelectorAll("body *")].filter(e=>!/SCRIPT|STYLE/.test(e.tagName)).map(e=>[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.data).join(" ")).join(" ");paus();t+=document.getElementById("ark").textContent;unsheet();endNight();till(()=>mode==="slut");t+=document.getElementById("ark").textContent;ok(!/corrupt|compass|moral|karma|ondska/i.test(t),"syns: "+(t.match(/.{20}(corrupt|compass|moral|karma|ondska).{20}/i)||[""])[0])}
 /* provläget rör aldrig sparningen */
 dag();MORAL.handla("lurat",{npc:"z"});const akta=JSON.stringify(S.moral);MORAL.satt("corruption",300);MORAL.handla("storUppoffring",{npc:"z"});ok(m().corruption===300&&m().compassion===30&&JSON.stringify(S.moral)===akta,"provet sparas");save();ok(load().moral.corruption===4,"provet i filen");ok(moralRund(),"rundan");moralVisa();unsheet();MORAL.slutProv();ok(m().corruption===4,"tillbaka");
 ok(S.live.ag===0||!S.live.ag,"sändning utan mobil");lyss.forEach(f=>f());return JSON.stringify({fel:fel.length?fel:"inga",ut})}'''
if __name__=="__main__":
  with sync_playwright() as p:
    b,pg=page(p,{'width':1280,'height':720});pg.evaluate("window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click()");print(pg.evaluate(T));b.close()
