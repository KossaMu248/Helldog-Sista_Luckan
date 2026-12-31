/* ===== SIKTET i slut A (musen) =====
   Så fort musen rör sig i slut A finns ett sikte där den är. Roffe håller kolven i axeln och vänder sig dit, klick skjuter, håller man inne fortsätter han.
   Det man pekar på är det som träffas, och var på kroppen: huvudet, magen, armarna eller benen (F.tu, 0 fötterna till 1 hjässan, läses av BB.traffa).
   Siktet blir rött på någon som går att träffa, blått på någon Roffe känner (då blir det ett möte) och matt när det är för långt bort eller bakom ett hus.
   SIK.tick() körs först i SLA.tick(). Utan mus (pekskärm, bara tangenter) händer inget här: då väljer spelet den han är vänd mot, som förut.
   F.mp är punkten på skärmen, F.mus var på marken det är, F.sikA sant när han siktar, F.sik 0 till 1 hur högt Bettan är (GEV i gfx.js) */
const SIK=(()=>{let p=null,t=9,ner=0,kn=0,el=null;const spelar=()=>{const F=G&&G.final;return F&&F.k==="A"&&F.lage==="varld"&&!F.paus?F:null};
 const satt=e=>{const r=$("stage").getBoundingClientRect();p=[(e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height,r.width/r.height];t=0};
 addEventListener("pointermove",e=>{if(e.pointerType==="mouse"&&spelar())satt(e)});for(const h of["pointerup","pointercancel","blur"])addEventListener(h,()=>{ner=0});
 /* tre punkter räcker för att räkna baklänges från skärmen till ett plan i världen: kameran saknar perspektiv */
 const los=(o,u,w,q)=>{const a=u[0]-o[0],b=w[0]-o[0],c=u[1]-o[1],d=w[1]-o[1],D=a*d-b*c,x=q[0]-o[0],y=q[1]-o[1];return D?[(x*d-y*b)/D*100,(a*y-c*x)/D*100]:null},
  /* var på marken, h över den */mark=(q,h=0)=>{if(!R3||!R3.proj)return null;const X=SLUT.X_(P),Z=SLUT.Z_(P),f=(a,b)=>R3.proj(WX+a,h,b),r=los(f(X,Z),f(X+100,Z),f(X,Z+100),q);return r&&[X+r[0],Z+r[1]]},
  /* var på husväggarna mot gatan: [X, höjd] */vagg=(q,Z=-224)=>{if(!R3||!R3.proj)return null;const X=SLUT.X_(P),f=(a,b)=>R3.proj(WX+a,b,Z),r=los(f(X,0),f(X+100,0),f(X,100),q);return r&&[X+r[0],r[1]]};
 const fram=()=>{if(el)return el;el=document.createElement("div");el.id="sikte";el.innerHTML='<svg viewBox="-50 -50 100 100"><g class="k"><circle r="25"/><path d="M0-38V-15M0 38V15M-38 0H-15M38 0H15"/></g><g class="v"><circle r="25"/><path d="M0-38V-15M0 38V15M-38 0H-15M38 0H15"/></g><circle class="p" r="3.4"/><circle class="l" r="44" pathLength="100"/></svg>';$("stage").append(el);return el};
 function tick(dt,F,E){t+=dt;kn=Math.max(0,kn-dt*5);const on=!!p&&F.lage==="varld"&&!F.las&&!P.gor&&!SLUT.frid()&&!SLA.inne()&&!(F.boss&&F.boss.ph==="ord");
  if(on){F.mp=p;F.mus=mark(p,60);F.musE=1}else if(F.musE){F.mp=F.mus=null;F.musE=0}
  const pk=on?SLA.pekad(F,SLA.malL(F)):null,x=SLUT.X_(P),z=SLUT.Z_(P);F.pk=pk;const spring=K.shift&&P.mov&&!(F.syfte>.2)&&!F.bil;F.sikA=on&&!spring&&(t<5||!!pk);
  if(F.sikA&&F.mus&&!(F.rek_>0)){const m=pk?Math.atan2(SLUT.X_(pk)-x,SLUT.Z_(pk)-z):Math.atan2(F.mus[0]-x,F.mus[1]-z),d=Math.atan2(Math.sin(m-F.ry),Math.cos(m-F.ry));F.ry+=d*Math.min(1,dt*20)}
  /* högt eller lågt: ju närmare, desto mer lutar pipan mot det han siktar på */{const d=pk?Math.max(50,Math.hypot(SLUT.X_(pk)-x,SLUT.Z_(pk)-z)):0,y=pk?(pk.dod?12:(pk.sar?70:122)*(F.tu??.6)):0,h=pk?Math.atan2(y+(F.bil?-46:0)-86,d):F.bil?-.2:0;F.lutn=(F.lutn||0)+(cl(h,-.75,.35)-(F.lutn||0))*Math.min(1,dt*14)}
  const v=F.syfte>0||F.sikA?F.lad>0?.55:1:spring?0:F.boss||F.bil||F.het>.45?.5:0;F.sik=(F.sik||0)+(v-(F.sik||0))*Math.min(1,dt*(v>(F.sik||0)?17:7));
  if(ner&&on&&F.cd<=0&&!(F.lad>0)&&!(F.nere>0))SLUT.prim();if(G.final===F)rita(on&&F.lage==="varld",F,pk)}
 function rita(on,F,pk){document.body.classList.toggle("siktar",!!on);if(!on){if(el)el.hidden=true;return}fram().hidden=false;const d=pk?Math.hypot(SLUT.X_(pk)-SLUT.X_(P),SLUT.Z_(pk)-SLUT.Z_(P)):0,nar=pk&&(pk.mo?d<420&&SLA.samma(pk):d<SLK.A.rackvidd*1.35);el.className=F.lad>0?"ladd":pk?!nar?"langt":pk.mo?"kand":"traff":"";el.style.left=p[0]*100+"%";el.style.top=p[1]*100+"%";el.style.setProperty("--s",(pk&&nar?.86:1)+kn*.55);el.style.setProperty("--l",F.lad>0?100-F.lad/SLK.A.ladda*100:0)}
 return{tick,mark,vagg,satt,smäll(){kn=1},tryck(e){satt(e);const F=spelar();if(!F)return;tick(0,F,SLUT.E);ner=1},/* handen från avtryckaren och den vanliga pekaren tillbaka: film, paus */slapp(){ner=0;document.body.classList.remove("siktar");if(el)el.hidden=true},av(){p=null;ner=0;t=9;document.body.classList.remove("siktar");if(el)el.hidden=true},get p(){return p}}})();
/* siktet försvinner i samma stund som en film, en meny eller slutet tar över */
