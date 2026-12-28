/* ===== STARTEN: körs före three.js och spelet, och klarar sig utan dem =====
   GP är grafikprofilen (sparas under sistaluckan.grafik, utanför spelet). DG är felsökningen: vilket steg starten är i, vad som gått fel, felrutan och felrapporten.
   sistaluckan.diag har de fem senaste starterna. Inget skickas någonstans, och spelarens sparfil rörs aldrig */
(function(){"use strict";
const N="sistaluckan.grafik",D="sistaluckan.diag",las=k=>{try{return localStorage.getItem(k)}catch(e){return null}},skriv=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}},peka=!!(window.matchMedia&&matchMedia("(hover:none)").matches);
/* tex: målade bilders storlek, fig: klädernas, px: bildpunkter att rita (0 = skärmens), trad: byggtrådar som mest, latt: utan spegling och med färre skuggor, grov: glesare figurer, min: ansiktsbilder som sparas */
const PROFIL={hog:{n:"Hög",t:"Allt på. För dator.",tex:1,fig:1,px:0,trad:6,latt:0,grov:0,min:70},bal:{n:"Balanserad",t:"Samma figurer, lite mindre bild.",tex:.75,fig:.75,px:1.3e6,trad:3,latt:0,grov:0,min:40},mobil:{n:"Mobil",t:"För telefon och surfplatta.",tex:.6,fig:.625,px:.95e6,trad:2,latt:1,grov:1.5,min:28},saker:{n:"Säkert läge",t:"Minsta möjliga. Om spelet inte startar.",tex:.42,fig:.5,px:.42e6,trad:1,latt:1,grov:1.5,min:20,saker:1}};
const ur=/[?&]grafik=(\w+)/.exec(location.search),val=ur&&PROFIL[ur[1]]?ur[1]:las(N)||"auto",namn=PROFIL[val]?val:peka?"mobil":"hog";
const GP=window.GP=Object.assign({val:PROFIL[val]?val:"auto",id:namn},PROFIL[namn]);if(GP.grov)window.GROV=GP.grov;
let hist=[];try{hist=JSON.parse(las(D))||[]}catch(e){}if(!Array.isArray(hist))hist=[];
/* en start som varken blev lämnad eller gömd avbröts av webbläsaren, oftast för att minnet tog slut */
let kraschar=0;for(let i=hist.length-1;i>=0;i--){const h=hist[i];if(h.ut||Date.now()-h.t>6e5)break;kraschar++}
const rec={id:Math.random().toString(36).slice(2,8),t:Date.now(),steg:"start",g:namn,ut:0,klar:0,fel:""};hist.push(rec);hist=hist.slice(-5);const spara=()=>skriv(D,JSON.stringify(hist));spara();
const t0=performance.now(),DG=window.DG={v:"__BYGGE__",id:rec.id,kraschar,boot:0,tider:[],fel:[],nfel:0,forlorad:0,omstart:0,trad:0,klara:0,alla:0,sist:"",nu:"",misslyckade:[],bild:0,
 steg(n){const t=performance.now()-t0;DG.tider.push([n,Math.round(t)]);if(DG.tider.length>40)DG.tider.shift();rec.steg=n;spara()},
 klar(){rec.klar=1;spara()},
 /* skriver upp ett fel. Samma fel räknas, det fylls inte på */
 felet(var_,e){DG.nfel++;const s=var_+": "+(e&&(e.message||e)||"okänt").toString().slice(0,300),l=DG.fel.find(f=>f[0]===s);if(l)return l[1]++;if(DG.fel.length<12)DG.fel.push([s,1,(e&&e.stack||"").toString().replace(/https?:\/\/\S+\/|file:\/\/\S+\//g,"").split("\n").slice(0,4).join(" < ").slice(0,400)]);rec.fel=s.slice(0,160);spara()},
 minne(){let n="";try{const i=window.R3_INFO&&R3_INFO();n=i||""}catch(e){}return n},
 rapport(){let gl="okänd";try{gl=DG.gl||(()=>{const c=document.createElement("canvas"),g=c.getContext("webgl2")||c.getContext("webgl");if(!g)return"saknas";const v=g.getParameter(g.VERSION);const x=g.getExtension("WEBGL_lose_context");x&&x.loseContext();return v})()}catch(e){}
  return["SISTA LUCKAN, FELRAPPORT","Version: "+DG.v,"Start: "+DG.id+", startförsök i samma sida: "+DG.boot,"Steg: "+rec.steg,"Senaste fel: "+(rec.fel||"inget"),"Grafik: "+GP.n+(GP.val==="auto"?" (automatisk)":""),"WebGL: "+gl,"three.js: "+(window.THREE?"r"+THREE.REVISION:"saknas"),"Skärm: "+screen.width+"x"+screen.height+" @"+(devicePixelRatio||1)+", fönster "+innerWidth+"x"+innerHeight,"Ritar: "+(DG.ritar||"-"),"Minne: "+(DG.minne()||"-"),"Figurer: "+DG.klara+" av "+DG.alla+", senast "+(DG.sist||"-")+(DG.nu?", bygger "+DG.nu:""),"Misslyckade figurer: "+(DG.misslyckade.join(", ")||"inga"),"Trådar: "+DG.trad+", omstarter "+DG.omstart,"Tappad grafik: "+DG.forlorad+" gånger","Avbrutna starter i rad: "+kraschar,"Tid sedan start: "+Math.round((performance.now()-t0)/1000)+" s","Webbläsare: "+navigator.userAgent,"","Steg och tid (ms):",...DG.tider.map(q=>"  "+q[0]+" "+q[1]),"","Fel ("+DG.nfel+"):",...(DG.fel.length?DG.fel.map(f=>"  "+f[1]+" x "+f[0]+(f[2]?"\n     "+f[2]:"")):["  inga"]),"","Tidigare starter:",...hist.slice(0,-1).map(h=>"  "+new Date(h.t).toLocaleString("sv-SE")+" "+h.g+", "+(h.klar?"laddade klart":"kom till "+h.steg)+", "+(h.ut?"lämnad":"avbruten")+(h.fel?", "+h.fel:""))].join("\n")},
 ladda(p){if(p)skriv(N,p);rec.ut=1;spara();if(p&&las(N)!==p)location.href=location.pathname+"?grafik="+p;else if(location.search)location.href=location.pathname;else location.reload()},
 ruta(h){let d=document.getElementById("dgr");if(!d){d=document.createElement("div");d.id="dgr";d.setAttribute("role","dialog");document.body.appendChild(d)}d.innerHTML='<div class="dgi">'+h+"</div>";d.hidden=false;return d},
 stang(){const d=document.getElementById("dgr");if(d)d.hidden=true},
 /* felrutan. Ingen sida laddas om av sig själv */
 visa(rub,txt,o){o=o||{};const d=DG.ruta("<h2>"+rub+"</h2><p>"+txt+'</p><p class="dgl">Din sparfil är kvar.</p><div class="dgb"><button id="dgF">'+(o.f||"Försök igen")+'</button><button id="dgS">Starta i säkert läge</button><button id="dgV" class="b">Visa felrapport</button><button id="dgK" class="b">Kopiera felrapport</button></div><textarea id="dgT" readonly hidden aria-label="Felrapport"></textarea>');
  const q=i=>d.querySelector(i);q("#dgF").onclick=()=>o.g?(DG.stang(),o.g()):DG.ladda();q("#dgS").onclick=()=>DG.ladda("saker");DG.knappar(d)},
 knappar(d){const q=i=>d.querySelector(i),T=q("#dgT");q("#dgV").onclick=()=>{T.value=DG.rapport();T.hidden=!T.hidden};q("#dgK").onclick=()=>{T.value=DG.rapport();const ok=()=>{q("#dgK").textContent="Kopierad"},alt=()=>{T.hidden=false;T.focus();T.select();try{document.execCommand("copy")&&ok()}catch(e){}};navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(T.value).then(ok,alt):alt()}},
 /* valet av grafik, från startmenyn och pausmenyn */
 valj(fore){const L=[["auto","Automatisk","Väljer efter din enhet. Just nu: "+PROFIL[peka?"mobil":"hog"].n.toLowerCase()+"."],...Object.keys(PROFIL).map(k=>[k,PROFIL[k].n,PROFIL[k].t])],d=DG.ruta("<h2>Grafik</h2><p>Spelet laddas om när du byter. Sparfilen är kvar.</p><div class=\"dgp\">"+L.map(q=>'<button data-p="'+q[0]+'"'+(q[0]===GP.val?' class="pa"':"")+"><b>"+q[1]+"</b><span>"+q[2]+"</span></button>").join("")+'</div><div class="dgb"><button id="dgX">Stäng</button><button id="dgV" class="b">Visa felrapport</button><button id="dgK" class="b">Kopiera felrapport</button></div><textarea id="dgT" readonly hidden aria-label="Felrapport"></textarea>');
  d.querySelector("#dgX").onclick=DG.stang;for(const b of d.querySelectorAll("[data-p]"))b.onclick=()=>{if(b.dataset.p===GP.val)return DG.stang();try{fore&&fore()}catch(e){}DG.ladda(b.dataset.p)};DG.knappar(d)},
 text:()=>"Grafik: "+(GP.val==="auto"?"automatisk":GP.n.toLowerCase())};
addEventListener("error",e=>{if(e.message||e.error)DG.felet("fel",e.error||e.message)});addEventListener("unhandledrejection",e=>DG.felet("löfte",e.reason));
addEventListener("pagehide",()=>{rec.ut=1;spara()});addEventListener("pageshow",()=>{rec.ut=0;spara()});document.addEventListener("visibilitychange",()=>{rec.ut=document.hidden?1:0;spara()});
/* webbläsaren har stängt spelet två gånger i rad: vänta på spelaren i stället för att börja om en tredje gång */
DG.hindra=kraschar>=2&&GP.id!=="saker"&&!window.TEST;
})();
