/* ===== ROFFES TELEFON =====
   tele() är hemskärmen. APPAR är det som inte hör till kommunen, kommunens sidor ligger i KOM (VY). telefon(app,h) ritar en sida i luren,
   med Roffes hand runt. Klockan syns bara här. data-kf="hem" går hem, annars appens namn */
const TIK={/* tecknen, 24 rutor */
 hem:'<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',inkorg:'<path d="M3 6h18v12H3zM3 7l9 7 9-7"/>',fakturor:'<path d="M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6"/>',ekonomi:'<path d="M4 20h16M6 16v-4M11 16V8M16 16V5"/>',
 tillstand:'<path d="M5 3h14v12H5zM9 7h6M9 10h4"/><circle cx="15" cy="17" r="3"/>',arenden:'<path d="M3 6h7l2 3h9v10H3z"/>',historik:'<circle cx="12" cy="12" r="8.500"/><path d="M12 7v5l4 2"/>',
 kvall:'<path d="M5 5h14v15H5zM5 9h14M9 3v4M15 3v4M9 14l2 2 4-4"/>',vader:'<path d="M7 16a4 4 0 0 1 .3-8 5 5 0 0 1 9.400 1.200A3.500 3.500 0 0 1 17 16zM9 19v2M14 19v2"/>',nyheter:'<path d="M4 5h16v14H4zM7 9h10M7 12h5M7 15h5M15 12h2v3h-2z"/>',
 portade:'<circle cx="12" cy="12" r="8.500"/><path d="M6 6l12 12"/>',medaljer:'<circle cx="12" cy="9" r="5.500"/><path d="M9 14l-2 7 5-3 5 3-2-7"/>',live:'<circle cx="12" cy="12" r="3"/><path d="M6.500 6.500a8 8 0 0 0 0 11M17.500 6.500a8 8 0 0 1 0 11"/>'};
const tik=k=>`<svg viewBox="0 0 24 24" aria-hidden="true">${TIK[k]}</svg>`;
const APPAR={
 kvall:{n:"Kvällen",f:"#7d5a2c",h:()=>`<h2>Kvällen</h2><p>${cap_(veckodag())}, arbetsdag ${S.night}. Rykte ${S.rep>0?"+":""}${S.rep}. ${KT[S.komm|0]||(S.kommun.kent.met?"Kommunen har inget emot dig just nu":"Kommunen vet inte att du finns")}.</p><h3>Kapitel ${S.kap}: ${kapNu().n}</h3>${S.epilog?"<p>Klart. Vagnen står kvar.</p>":kapHtml()}<h3>Kassan ikväll</h3><div class="krad"><span>In</span><b>${summa(S.dag.bok,v=>v>0)} kr</b></div><div class="krad"><span>Ut</span><b>${-summa(S.dag.bok,v=>v<0)} kr</b></div><div class="krad"><span>Serverade</span><b>${S.dag.nojda}</b></div><div class="krad"><span>Förlorade</span><b>${S.dag.forlorade}</b></div>`},
 vader:{n:"Vädret",f:"#46616e",nar:()=>vadUpp(),h:()=>`<h2>Vädret</h2><p>Just nu: ${VAD.nam.toLowerCase()}.</p>${progHtml(S.night,iDag())}`},
 nyheter:{n:"Rubriker",f:"#5d2f2a",h:()=>`<h2>Rubriker</h2>${G.heads.map(h=>`<p class="tlr">${h}</p>`).join("")||"<p>Inga än. Kvällen är ung.</p>"}`},
 portade:{n:"Portade",f:"#3c3f47",h:()=>`<h2>Portade</h2>${Object.keys(S.ban).map(k=>TY[k]?.sp.n).filter(Boolean).map(n=>`<p class="tlr">${n}</p>`).join("")||"<p>Ingen. Än.</p>"}`},
 medaljer:{n:"Bedrifter",f:"#6b5a26",h:()=>{const a=Object.entries(ACH);return`<h2>Bedrifter</h2><p>${Object.keys(S.ach).filter(k=>ACH[k]).length} av ${a.length}</p>${a.map(([k,v])=>`<p class="tlr ${S.ach[k]?"":"last"}"><b>${v[0]}</b><br>${v[1]}</p>`).join("")}`}},
 live:{n:"Livestream",f:"#7c2a3c",nar:()=>S.live.ag,h:()=>LIVE.teleHtml().replace("<h3>Livestream</h3>","<h2>Livestream</h2>"),efter(){if($("teLive"))$("teLive").onclick=()=>{unsheet();LIVE.status()==="LIVE"?LIVE.sluta("normal"):LIVE.vaxla()}}}};
const TELF={inkorg:"#2f4a6b",fakturor:"#7a3a28",ekonomi:"#3f5a35",tillstand:"#4d4668",arenden:"#6b4f2f",historik:"#3f4a50"};
function cap_(s){return s[0].toUpperCase()+s.slice(1)}
/* handen: bak ligger under luren (handflata, handled, ärm), fram ligger över kanten (tumme och fingertoppar). Luren är 400x800 i samma mått */
const HAND=(()=>{const L='stroke="#14100d" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"',b="#cf8a66",s="#9c593f",l="#e8ab86",ut=(d,f=b)=>`<path d="${d}" fill="${f}" ${L}/>`,yt=(d,f)=>`<path d="${d}" fill="${f}"/>`,st=d=>`<path d="${d}" fill="none" ${L} stroke-width="3.500"/>`,
  svg=(k,h)=>`<svg class="lhand ${k}" viewBox="-160 -20 720 1180" aria-hidden="true">${h}</svg>`,
  finger=(y,h,x)=>{const m=y+h/2;return ut(`M432 ${y+3}C412 ${y-5} ${x+34} ${y-2} ${x+14} ${y+7}C${x-7} ${y+18} ${x-7} ${y+h-18} ${x+14} ${y+h-7}C${x+34} ${y+h+2} 412 ${y+h+4} 432 ${y+h-3}C446 ${y+h-14} 446 ${y+14} 432 ${y+3}Z`)+yt(`M430 ${y+h-6}C410 ${y+h+1} ${x+36} ${y+h-1} ${x+16} ${y+h-9}C${x+30} ${y+h-18} 412 ${y+h-20} 441 ${y+h-22}Z`,s)+yt(`M${x+38} ${y+8}C${x+50} ${y+5} 418 ${y+6} 430 ${y+10}L428 ${y+16}C414 ${y+12} ${x+50} ${y+12} ${x+38} ${y+14}Z`,l)+`<path d="M${x+5} ${m-12}C${x+16} ${m-16} ${x+28} ${m-13} ${x+31} ${m-9}L${x+31} ${m+9}C${x+28} ${m+13} ${x+16} ${m+16} ${x+5} ${m+12}C${x} ${m+5} ${x} ${m-5} ${x+5} ${m-12}Z" fill="#e6bfa4" stroke="#14100d" stroke-width="2.500"/>`};
 return[svg("under",
   ut("M40 960C0 900 -66 840 -84 760C-98 690 -92 610 -62 556L60 520L390 500C432 560 446 660 430 760C418 830 372 890 350 960Z")+
   yt("M350 960C372 890 418 830 430 760C440 690 438 620 424 560L396 560L396 820C380 850 290 860 240 960Z",s)+
   yt("M-72 760C-84 690 -78 630 -58 588L-44 596C-62 640 -64 700 -52 768Z",l)+st("M-20 830C10 858 60 872 110 870")+
   /* ärmen: svart tröja med ribbad mudd */'<g transform="translate(25 -92) scale(.93 1)">'+ut("M-34 978C60 1010 300 1010 414 972L432 1050C300 1090 70 1092 -52 1052Z","#22242b")+[0,1,2,3,4,5,6,7,8].map(i=>st(`M${10+i*46} ${1002-Math.abs(4-i)*1.500}l${(i-4)*1.500} 66`)).join("")+ut("M-52 1050C70 1090 300 1088 432 1048C470 1110 480 1200 480 1200L-100 1200C-100 1200 -88 1110 -52 1050Z","#1a1b21")+yt("M330 1082C370 1074 410 1062 430 1054C462 1110 474 1200 474 1290L380 1290C380 1200 366 1130 330 1082Z","#111217")+"</g>"),
  svg("fram",[finger(352,64,374),finger(424,68,366),finger(500,66,370),finger(573,56,382)].join("")+
   yt("M-86 740C-96 660 -82 590 -56 520C-42 480 -34 440 -28 402C-22 366 2 352 17 366C32 380 29 420 20 462C10 510 2 560 -2 620C-6 690 -30 750 -58 772Z",b)+
   yt("M-2 620C2 560 10 510 20 462C27 428 31 398 25 380C16 430 -6 480 -18 540C-30 610 -34 690 -58 768C-30 748 -6 690 -2 620Z",s)+
   yt("M-76 700C-80 640 -66 590 -46 530L-38 534C-54 590 -66 640 -64 700Z",l)+`<path d="M-85 752C-96 660 -82 590 -56 520C-42 480 -34 440 -28 402C-22 366 2 352 17 366C32 380 29 420 20 462C10 510 2 560 -2 620C-4 652 -10 680 -22 708" fill="none" ${L}/>`+
   `<path d="M-19 404C-15 380 0 370 11 379C20 388 18 408 13 424C4 432 -12 430 -20 424Z" fill="#e6bfa4" stroke="#14100d" stroke-width="2.500"/>`+st("M-34 486C-24 492 -12 494 -2 492")+st("M-38 498C-30 503 -20 505 -12 504"))]})();
const teleKl=()=>kl(visTid(G.time|0),":");
/* en sida i luren. Hemknappen och de tre vanligaste ligger längst ner */
function telefon(app,h,namn){const y=$("ark").dataset.v===app&&$("lurS")?$("lurS").scrollTop:0,n=KOM.nya(),f=KOM.forfallna().length,mk=i=>i==="inkorg"&&n?`<b class="ant">${n}</b>`:i==="fakturor"&&f?'<b class="ant">!</b>':"";
 document.body.classList.remove("bokslut");
 sheet(`<div class="lurh">${HAND[0]}<div class="lurk"><i class="lurt"></i><div class="lurst"><span>${app==="hem"?"Korvnät":teleKl()}</span><span class="lurb"><i></i><i></i><i class="av"></i><i class="av"></i><u><s style="width:${Math.round(cl(82-(G.time-EKO.oppnar)*.2,9,82))}%"></s></u></span></div><div class="lurs ${app==="hem"?"hem":"app"}" id="lurS" tabindex="-1">${h}</div>
<nav class="kfl" aria-label="Telefonen">${["hem","inkorg","fakturor","ekonomi"].map(i=>`<button data-kf="${i}" aria-label="${i==="hem"?"Hem":cap_(i)}" class="${i===app?"vald":""}" ${i===app?'aria-current="page"':""}>${tik(i)}<span>${i==="hem"?"Hem":cap_(i)}</span>${mk(i)}</button>`).join("")}</nav><i class="spricka" aria-hidden="true"></i></div>${HAND[1]}</div>`,1);
 $("ark").className="ark tlf";$("ark").setAttribute("aria-label",namn||"Telefon");$("ark").dataset.v=app;if(mode==="slut")back=visaDag;$("lurS").scrollTop=y;
 const E=[...$("ark").querySelectorAll("[data-kf]")];E.forEach((b,i)=>{b.onclick=()=>teleTill(b.dataset.kf);b.onkeydown=e=>{const d=/^Arrow(Right|Down)$/.test(e.key)?1:/^Arrow(Left|Up)$/.test(e.key)?-1:0;if(d){e.preventDefault();e.stopPropagation();E[(i+d+E.length)%E.length].focus()}}});
 const v=$("ark").querySelector(".kfl .vald")||E[0];if(v)v.focus({preventScroll:true})}
function teleTill(k){if(k==="hem")return tele();if(APPAR[k]){telefon(k,APPAR[k].h(),APPAR[k].n);APPAR[k].efter&&APPAR[k].efter()}else KOM.visa(k)}
function tele(){const slut=mode==="slut",n=KOM.nya(),f=KOM.forfallna().length,ik=(i,t,c)=>`<button class="appk" data-kf="${i}"><i style="background:${c}">${tik(i)}</i><span>${t}</span>${i==="inkorg"&&n?`<b class="ant">${n}</b>`:i==="fakturor"&&f?'<b class="ant">!</b>':""}</button>`;
 telefon("hem",`${slut?"":klockHtml()}<div class="appar">${[...Object.keys(TELF).map(k=>ik(k,KOM.FLN[k],TELF[k])),...(slut?[]:Object.keys(APPAR).filter(k=>!APPAR[k].nar||APPAR[k].nar()).map(k=>ik(k,APPAR[k].n,APPAR[k].f)))].join("")}</div>${slut?"":`<div class="hkort"><b>${S.epilog?"Klart. Vagnen står kvar.":`Kapitel ${S.kap}: ${kapNu().n}`}</b>${S.epilog?"":kapHtml()}</div>`}`)}
