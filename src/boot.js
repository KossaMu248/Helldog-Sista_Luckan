/* ===== STARTEN AV SPELET: scenen, menyn och kön som bygger figurerna =====
   KO är kön. Varje figur är ett uppdrag med ett eget läge: PENDING, BUILDING, VALIDATING, READY, FALLBACK (byggs här i stället för på en tråd) eller FAILED. Ett uppdrag blir färdigt en enda gång.
   En figur som misslyckas eller tar för lång tid får ett försök till på en ny tråd, sedan byggs den här. Resten av kön påverkas aldrig, och mätaren går aldrig bakåt.
   window.REDO: de första som behövs är klara (introt väntar på dem). window.ALLA: varje uppdrag har fått ett slut */
const KO={L:[],max:25000,nedre:0};
function boot(){if(boot.d)return;boot.d=1;setTimeout(()=>{DG.boot++;const t=performance.now();if(matchMedia("(hover:none)").matches)document.body.classList.add("touch");
 if(DG.hindra)return DG.visa("Spelet stängdes av","Spelet hann inte starta två gånger i rad. Första gången efter en ny version kan grafikkortet behöva en minut: tryck Försök igen och låt sidan vara. Händer det igen är minnet oftast slut. Stäng då andra flikar, eller starta i säkert läge.",{g(){DG.hindra=false;startaSpel(t)}});startaSpel(t)},60)}
function startaSpel(t){if(R3)return;DG.steg("scenen");let fel=null;try{R3=window.THREE&&init3()}catch(e){console.error(e);fel=e;R3=null;DG.felet("scenen",e)}
 if(!R3){$("mb").textContent="";return DG.visa("Spelet kunde inte starta",!window.THREE?"Filen med grafikmotorn gick inte att hämta. Kontrollera nätet och försök igen.":fel&&(fel.minne||/minne|memory/i.test(fel.message))?"Bildminnet tog slut. Stäng andra flikar, eller starta i säkert läge.":fel?"Grafiken kunde inte laddas korrekt.":"Webbläsaren gav ingen 3D-grafik (WebGL). Den kan vara avstängd, eller upptagen av andra flikar.")}
 window.R3_INFO=()=>R3.minne();DG.steg("Roffe");new ResizeObserver(size).observe($("stage"));size();try{R3.parts(SP.roffe)}catch(e){DG.felet("Roffe",e);DG.misslyckade.push("Roffe");return DG.visa("Spelet kunde inte starta","Roffe gick inte att bygga. Utan honom blir det inget spel.")}
 /* grafikkortet gör sitt i bakgrunden medan mätaren går. Högst 90 sekunder, sedan fortsätter starten ändå */let f=null;try{f=R3.forvarm(SP.roffe)}catch(e){DG.felet("bakgrund",e)}if(!f)return startaKlar(t);
 DG.steg("grafikkortet");const t1=performance.now(),l=$("ladd");l.hidden=false;let forra=-1;(function vanta(){let q=[1,1];try{q=f(performance.now()-t1>9e4)}catch(e){DG.felet("bakgrund",e)}if(q[0]!==forra){forra=q[0];$("laddt").textContent=`Grafikkortet förbereder gatan: ${q[0]} av ${q[1]}`;$("laddb").style.width=q[0]/q[1]*100+"%"}if(q[0]<q[1])return setTimeout(vanta,60);$("laddb").style.width="0%";setTimeout(()=>startaKlar(t),30)})()}
function startaKlar(t){DG.steg("gatan");
 try{R3.varma(SP.roffe)}catch(e){console.error(e);DG.felet("förvärmning",e)}try{R3.kollaShader()}catch(e){DG.felet("shader",e)}menu();drift();window.BT=performance.now()-t;DG.steg("menyn");
 kon()}
function kon(){const ty=Object.values(TY).map(q=>q.sp),forst=[...ty.slice(0,5),SP.hund],sen=[SP.borje,SP.pant,SP.krister,...ty.slice(5),SP.kent,SP.ketch,SP.stefan,SP.kalle,SP.satan,SP.polis,SP.sista],
  /* sist: de som bara finns på en egen plats eller sent i spelet. Telefonen bygger filmfigurerna när scenen är svart */plats=[SP.maggan,SP.micke,SP.grossen,SP.benny,SP.uffe,SP.ronny,SP.lasse,SP.arne,SP.siv,SP.kada,SP.badroffe,SP.gubben,...Object.values(LANTF),...(window.GROV?[]:Object.values(GRANNF)),...BGL,...(window.GROV?[]:[...Object.values(DJ),SP.lena,SP.bettan,SP.polis2,SP.skot,SP.sjukroffe]),...(window.GROV?[]:[...Object.values(FFORM),...Object.values(KYRKF),...Object.values(FINA),...Object.values(LANDF)])],
  L=KO.L=[...new Set([...forst,...sen,...plats])].map((sp,i)=>({i,sp,n:sp.n||sp.bgl&&"beagle"||"figur "+i,st:"PENDING",fors:0,p:forst.includes(sp)?1:sen.includes(sp)?2:3,w:null,t:0,ms:0}));
 DG.alla=L.length;let klara=0,url=null,vakt=0,reserv=[],reservPa=false,nl=0,slutat=false;const W=new Set();
 const visa=()=>{$("laddt").textContent="Folk på väg till vagnen: "+klara+" av "+L.length;$("laddb").style.width=klara/L.length*100+"%"};$("ladd").hidden=false;visa();R3.vanta=new Set(L.map(q=>q.sp));
 const sista=q=>q.st==="READY"||q.st==="FAILED";
 /* ett uppdrag är slut, en enda gång */
 function slut(q,st){if(sista(q))return;q.st=st;q.w=null;klara++;DG.klara=klara;DG.sist=q.n;R3.vanta&&R3.vanta.delete(q.sp);if(st==="FAILED"){DG.misslyckade.push(q.n);console.error("Figuren kunde inte byggas:",q.n)}visa();
  if(!window.REDO&&L.every(q=>q.p>1||sista(q))){window.REDO=1;DG.steg("första kunderna")}
  if(klara===L.length&&!slutat){slutat=true;clearInterval(vakt);for(const w of[...W])bort(w);if(url)URL.revokeObjectURL(url);R3.vanta=null;window.REDO=window.ALLA=1;DG.nu="";DG.steg("alla figurer");DG.klar();try{R3.KLG.varm()}catch(e){DG.felet("kläderna",e)}try{R3.kollaShader()}catch(e){DG.felet("shader",e)}$("ladd").classList.add("klar");setTimeout(()=>$("ladd").hidden=true,700)}}
 /* det som är bra att ha men inte krävs: går det fel ska kön ändå gå vidare */
 function extra(q){const f=(n,g)=>{try{g()}catch(e){DG.felet(n+" "+q.n,e)}};if(q.sp===SP.hund)f("förvärmning",()=>R3.varma(SP.hund));else if(!q.sp.bgl&&!q.sp.djur&&(mode==="meny"||G.iz<1))f("porträtt",()=>R3.portrait(q.sp));f("fråga",()=>{if(G.ask&&whoSp(G.ask.who)===q.sp)drawAsk()})}
 /* geometrin måste vara hel innan den används */
 function prova(U,sp){let n=0;for(const k in U)for(const g of[].concat(U[k])){n++;const p=g.a.position&&g.a.position[0],c=g.a.color&&g.a.color[0],nm=g.a.normal&&g.a.normal[0],ant=p?p.length/3:0;if(!ant||ant%1)return k+" saknar punkter";if(!c||c.length!==p.length)return k+" saknar färger";if(!nm||nm.length!==p.length)return k+" saknar normaler";let s=0;for(let i=0;i<p.length;i++){if(!(p[i]-p[i]===0&&c[i]-c[i]===0&&nm[i]-nm[i]===0))return k+" har trasiga tal";s+=c[i]}if(s<=0)return k+" är helt svart";const ix=g.i;if(!ix||!ix.length)return k+" saknar ytor";for(let i=0;i<ix.length;i++)if(ix[i]>=ant)return k+" har fel ytor"}/* den som har huvudet i folkmodell.js och inget på sig har inget kvar att skulptera */return n||sp&&sp.bl?"":"tom figur"}
 const bort=w=>{W.delete(w);DG.trad=W.size;try{w.terminate()}catch(e){}};
 /* en gång till på en ny tråd, sedan här */
 function om(q,varfor){DG.felet("figur "+q.n,varfor);q.w=null;if(++q.fors<2){q.st="PENDING";q.ny=1}else{q.st="FALLBACK";reserv.push(q);nx()}}
 function nx(){if(reservPa)return;reservPa=true;setTimeout(function steg(){const n=performance.now();if(!reserv.length){reservPa=false;return}
   /* i menyn direkt, annars i svarta öppningen, vid klipp eller utspritt */if(mode!=="meny"&&(FILM?FILM.u>.2&&FILM.t>.06:G.iz<1?G.iz>.03&&G.iz<.75:n-nl<900))return setTimeout(steg,15);nl=n;const q=reserv.shift();DG.nu=q.n;try{R3.parts(q.sp);if(!R3.har(q.sp))throw new Error("blev inte byggd");extra(q);slut(q,"READY")}catch(e){DG.felet("figur "+q.n,e);slut(q,"FAILED")}DG.nu="";setTimeout(steg,60)},15)}
 /* de som redan är på gatan eller i luckan byggs först, sedan i ordning */
 const nasta=()=>{const V=L.filter(q=>q.st==="PENDING"),g=G.actors||[];return V.find(q=>g.some(a=>a.sp===q.sp&&!a.amb))||V.sort((a,b)=>a.p-b.p||a.i-b.i)[0]};
 function ge(w){const q=nasta();if(!q)return bort(w);/* hunden och beaglarna är färdiga (hundmodell.js, beaglemodell.js) och packas bara upp: ingen tråd behövs */if(q.sp===SP.hund||q.sp.bgl){q.st="BUILDING";try{R3.parts(q.sp);extra(q);slut(q,"READY")}catch(e){om(q,e)}return ge(w)}q.st="BUILDING";q.w=w;q.t=performance.now();w.q=q;DG.nu=q.n;try{w.postMessage([q.i,q.sp])}catch(e){w.q=null;om(q,e);ge(w)}}
 function ny(){const w=new Worker(url);W.add(w);DG.trad=W.size;w.onmessage=e=>{const[i,U,fel]=e.data,q=L[i];/* gammalt svar från en tråd som gett upp */if(!W.has(w)||w.q!==q||q.w!==w||q.st!=="BUILDING")return;w.q=null;q.ms=Math.round(performance.now()-q.t);let f=fel;
    if(!f){q.st="VALIDATING";try{f=prova(U,q.sp);if(!f)R3.klar(q.sp,U)}catch(e){f=e}}
    if(f)om(q,f);else{extra(q);slut(q,"READY");/* telefonen börjar med en tråd, och får en till bara om den hinner med */if(GP.latt&&!KO.matt){KO.matt=1;if(GP.trad>1&&q.ms<1500&&nasta())ny()}}
    if(!slutat)ge(w)};
   w.onerror=e=>{const q=w.q;e.preventDefault&&e.preventDefault();bort(w);DG.omstart++;if(q&&q.w===w)om(q,e.message||"tråden dog");if(!slutat&&nasta())nyS()};ge(w)}
 /* går det inte att starta en tråd alls byggs allt här */
 function nyS(){try{ny()}catch(e){DG.felet("tråd",e);if(!W.size)allaHar()}}
 function allaHar(){for(const q of L)if(q.st==="PENDING"){q.st="FALLBACK";reserv.push(q)}reserv.sort((a,b)=>a.p-b.p||a.i-b.i);nx()}
 try{if(!GP.trad||!window.Worker)throw new Error("inga trådar");const src=[...document.scripts].map(s=>s.textContent).find(t=>t.includes("SKULPTUR: SDF")),del=src.slice(0,src.indexOf("/* ===== HIT BEHÖVER BYGGTRÅDARNA"));
  url=URL.createObjectURL(new Blob([`self.window=self;self.GROV=${window.GROV||0};self.matchMedia=()=>({matches:false});self.THREE={BufferGeometry:class{constructor(){this.a={}}setAttribute(k,v){this.a[k]=v}setIndex(i){this.i=new Uint32Array(i)}},Float32BufferAttribute:class{constructor(v,n){this.v=new Float32Array(v);this.n=n}}};\n`+del+`\nonmessage=e=>{const[i,sp]=e.data;try{const R=sp.djur?djurParts(sp):sp.dog?dogParts():humanParts(sp),U={},f=g=>({i:g.i,a:Object.fromEntries(Object.entries(g.a).map(([k,b])=>[k,[b.v,b.n]]))});for(const k in R)U[k]=Array.isArray(R[k])?R[k].map(f):f(R[k]);postMessage([i,U])}catch(e){postMessage([i,null,String(e&&e.message||e)])}}`],{type:"text/javascript"}));
  /* telefonen kan stänga av en tråd utan att säga till. Bara den figuren börjar om */
  vakt=setInterval(()=>{const n=performance.now();if(document.hidden){for(const w of W)if(w.q)w.q.t=n;return}for(const w of[...W])if(w.q&&n-w.q.t>KO.max){const q=w.q;bort(w);DG.omstart++;om(q,"tog för lång tid");if(!slutat&&nasta())nyS()}if(!W.size&&nasta()&&!slutat)nyS()},2000);
  const nT=GP.latt?1:Math.max(1,Math.min(GP.trad,(navigator.hardwareConcurrency||2)-1));for(let j=0;j<nT;j++)nyS()}catch(e){DG.felet("trådar",e);allaHar()}}
setTimeout(boot,2500);document.fonts?Promise.all(["20px 'Bowlby One'","700 16px 'Barlow Condensed'","700 16px 'Barlow Semi Condensed'"].map(f=>document.fonts.load(f)).concat(HUNDI.decode().catch(()=>0))).then(boot,boot):boot();
