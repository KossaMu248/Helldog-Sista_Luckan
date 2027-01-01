/* ===== MORAL, FÖLJDER OCH HISTORIK (session 12) =====
   Två dolda värden som aldrig påverkar varandra: corruption och compassion, i S.moral. Kaxigheten (S.xp) är något helt annat.
   Allt går genom MORAL.handla(typ,o). Spelaren får aldrig se något av det här: inga siffror, ingen text, inget tecken. Balansen ligger i MORK och MOR. Se MORALITY_SYSTEM.md.
   Fältnamnen i sparningen är på engelska, som i specen, eftersom sista avsnittet ska läsa dem */
const MORK={max:300,steg:[25,50,100,150,200,250,300],/* gränsen för steg 1 till 7 */
 namn:{corruption:["HUMAN","WHISPERS","TEMPTATION","FRACTURED REFLECTION","LOSING CONTROL","DEMONIC INFLUENCE","POINT OF NO RETURN","ABSOLUTE CORRUPTION"],compassion:["ORDINARY","KINDNESS","GENEROSITY","SELFLESSNESS","PURE INTENTIONS","UNNATURAL HAPPINESS","OVERWHELMING JOY","ABSOLUTE COMPASSION"]},
 finger:3,/* så många fingrar mot en oförarglig kund innan det är förnedring och inte ett skämt */ofarlig:30,/* högsta aggressivitet hos den som räknas som oförarglig */
 slut:{extrem:250,bland:100,andel:.5,/* blandat slut: båda minst bland, och det lägre minst andel av det högre */kontrakt:3,sann:{ond:100,god:50,kontroll:3}}};
/* --- handlingarna ---
   c, k: corruption och compassion. kat: grupp för frågor till historiken. oater: går aldrig att ta tillbaka. fl: flaggor, tal läggs till och 1:or i "!" sätts till sant. kommer: finns inte i spelet än.
   per: samma handling räknas bara en gång per "kampanj", "dag", "npc", "npcdag" eller "mote" (ett besök). Upprepningar kastas.
   avtar: varje ny gång ger så här stor del av den förra, aldrig under golv. over:"npc" räknar per person. max: efter så många gånger ger den noll men skrivs ändå upp */
const MOR={
 slagit:{c:6,kat:"grymhet",per:"mote",avtar:.85,golv:.4},
 fornedrat:{c:2,kat:"grymhet",per:"mote",avtar:.85,golv:.5},
 lurat:{c:4,kat:"vinning",per:"mote",avtar:.9,golv:.5},
 sabotageGranne:{c:3,kat:"vinning",per:"dag",avtar:.6,golv:0},
 tystatVittne:{c:5,kat:"vinning",per:"mote",avtar:.8,golv:.4},
 forvandling:{c:10,kat:"overnaturligt",avtar:.9,golv:.3,oater:1,fl:{helldogTransformationCount:1,"!":["firstTransformationCompleted"]}},
 eldOskyldig:{c:30,kat:"overnaturligt",per:"mote",avtar:.7,golv:.15,oater:1,fl:{"!":["usedSupernaturalPowersAgainstInnocent"]}},
 atit:{c:40,kat:"overnaturligt",per:"mote",avtar:.75,golv:.25,oater:1,fl:{peopleConsumed:1}},
 utnyttjatFull:{c:5,kat:"vinning",per:"npcdag",avtar:.85,golv:.4},
 sabotage:{c:5,kat:"grymhet",per:"mote",avtar:.85,golv:.4,kommer:1},
 utnyttjatUtsatt:{c:15,kat:"vinning",per:"mote",avtar:.9,golv:.5},
 fornedratHemlos:{c:25,kat:"grymhet",per:"mote",avtar:.8,golv:.4,oater:1,fl:{"!":["hasMetHomelessMan","humiliatedHomelessMan"]}},
 /* kontrakten har var sitt värde: satan.js skickar det i o.v, det ersätter c */
 kontrakt:{c:10,kat:"kontrakt",oater:1,fl:{devilContractsAccepted:1,"!":["hasMetDevil"]}},
 viskning:{c:3,kat:"overnaturligt",per:"mote",avtar:.9,golv:.5},
 saltSjalen:{c:300,kat:"kontrakt",per:"kampanj",oater:1,fl:{devilContractsAccepted:1,"!":["hasMetDevil","hasSoldSoul"]}},
 aterlamnat:{k:3,kat:"hjalp",avtar:.8,golv:0},
 hjalptFull:{k:4,kat:"hjalp",per:"npcdag",avtar:.75,golv:0},
 friMat:{k:5,kat:"offer",per:"npcdag",avtar:.7,golv:0,over:"npc"},
 forsvarat:{k:7,kat:"hjalp",per:"mote",avtar:.9,golv:.4},
 planboken:{k:8,kat:"hjalp",per:"kampanj",fl:{"!":["returnedLostWallet"]}},
 hjalptUtsatt:{k:10,kat:"hjalp",per:"mote",avtar:.9,golv:.4},
 gettHemlos:{k:10,kat:"offer",per:"mote",avtar:.8,golv:.3,fl:{"!":["hasMetHomelessMan","helpedHomelessMan"]}},
 avstattVinst:{k:12,kat:"offer",per:"mote",avtar:.9,golv:.4},
 forlatit:{k:15,kat:"forlatelse",per:"npc",avtar:.8,golv:0,max:5},
 forlatitRosa:{k:15,kat:"forlatelse",per:"kampanj",fl:{"!":["rosaPanternForgiven"]}},
 gettUtrustning:{k:20,kat:"offer",per:"mote",avtar:.9,golv:.4,oater:1},
 gettJackan:{k:20,kat:"offer",per:"kampanj",oater:1,fl:{"!":["gaveAwayJacket","hasMetHomelessMan","helpedHomelessMan"]}},
 storUppoffring:{k:30,kat:"offer",per:"mote",oater:1},
 /* kyrkbacken (kyrkliv.js). Allt räknas en gång per person, sak eller dag, och det finns ett tak för allt */
 massa:{k:4,kat:"tro",max:5},bon:{k:2,kat:"tro",per:"npc",max:9},bikt:{k:3,kat:"tro",per:"npc",avtar:.9,golv:.3},bot:{k:4,kat:"tro",avtar:.85,golv:0,max:4},tantLjus:{k:2,kat:"tro",per:"npc",avtar:.85,golv:0,max:7},
 soppGava:{k:3,kat:"offer",per:"dag",avtar:.85,golv:.25},soppPass:{k:5,kat:"hjalp",per:"dag",avtar:.75,golv:0,max:5},gettBlod:{k:5,kat:"offer",avtar:.8,golv:0,max:3},besoktSjuk:{k:5,kat:"hjalp",per:"npc",avtar:.85,golv:0,max:4},
 skrytBikt:{c:3,kat:"grymhet",per:"npc"},mankottSoppa:{c:8,kat:"grymhet",per:"dag",avtar:.8,golv:.4},
 /* den första gåvan i grytan hos Styggen: o.vk är värdet, 2 eller 4 (stugminne.js) */styggenGava:{k:4,kat:"offer",per:"kampanj"},
 /* session 14B (ingen.js). Värdena skickas i o.v och o.vk, så att de står på ett ställe: INGK */forodmjukat:{c:2,kat:"grymhet"},undantrangt:{c:5,kat:"grymhet"},
 /* utan värde: skrivs upp för att de säger något om vem Roffe är */
 eldAngripare:{kat:"forsvar",per:"mote"},
 sjalvkontroll:{kat:"kontroll"},
 ensamIMorkret:{kat:"kontroll"},
 blackout:{kat:"fylla",per:"dag",fl:{alcoholBlackoutCount:1,"!":["experiencedAlcoholBlackout"]}},
 gripen:{kat:"polis",per:"dag"},
 mottDjavulen:{kat:"mote",per:"mote",fl:{devilEncounterCount:1,"!":["hasMetDevil"]}},
 kontraktNekat:{kat:"kontrakt",fl:{devilContractsRejected:1,"!":["hasMetDevil"]}},
 mottHemlos:{kat:"mote",per:"mote",kommer:1,fl:{homelessManEncounterCount:1,"!":["hasMetHomelessMan"]}}};
/* --- flaggorna. Tal räknar, false/true är händelser. De nollställs aldrig av något senare. borjeEncounterCompleted läses ur S.flagg, se MORAL.flagga() --- */
const MORF=()=>({hasMetDevil:false,devilEncounterCount:0,devilContractsAccepted:0,devilContractsRejected:0,hasSoldSoul:false,hasMetHomelessMan:false,homelessManEncounterCount:0,helpedHomelessMan:false,humiliatedHomelessMan:false,gaveAwayJacket:false,returnedLostWallet:false,experiencedAlcoholBlackout:false,alcoholBlackoutCount:0,helldogTransformationCount:0,firstTransformationCompleted:false,usedSupernaturalPowersAgainstInnocent:false,peopleConsumed:0,rosaPanternForgiven:false,absoluteCorruptionReached:false,absoluteCorruptionLocked:false,absoluteCompassionReached:false,finalEpisodeStarted:false,endingCompleted:false});
/* from: när minnet börjar. migrated betyder att spelet påbörjades före moralen, så det som hände innan dess är okänt */
const moralNy=()=>({v:1,corruption:0,compassion:0,nr:0,flags:MORF(),history:[],ending:null,from:{day:1,chapter:1,migrated:false}});
/* gamla och trasiga sparningar. Hittar aldrig på något som har hänt */
function moralFlytta(m,s){const N=moralNy();if(!m||typeof m!=="object"||Array.isArray(m)){N.from={day:s.night,chapter:s.kap,migrated:true};return N}
 const tal=(v,d=0)=>Number.isFinite(v)?v:d;for(const k of["corruption","compassion"])N[k]=cl(Math.round(tal(m[k])),0,MORK.max);
 for(const k in N.flags){const v=m.flags&&m.flags[k];if(typeof N.flags[k]==="number")N.flags[k]=Math.max(0,tal(v)|0);else N.flags[k]=v===true}
 /* 300 är slutgiltigt, även i sparningar från före låset */if(N.corruption>=MORK.max)N.flags.absoluteCorruptionReached=true;if(N.flags.absoluteCorruptionReached)N.flags.absoluteCorruptionLocked=true;
 const sedd=new Set();for(const e of Array.isArray(m.history)?m.history:[])if(e&&typeof e.id==="string"&&typeof e.actionType==="string"&&!sedd.has(e.id)){sedd.add(e.id);N.history.push(Object.assign(e,{corruptionChange:tal(e.corruptionChange),compassionChange:tal(e.compassionChange),financialImpact:tal(e.financialImpact),context:e.context&&typeof e.context==="object"?e.context:{}}))}
 N.nr=Math.max(tal(m.nr)|0,N.history.length);if(m.from&&Number.isFinite(m.from.day))N.from={day:m.from.day,chapter:tal(m.from.chapter,1),migrated:!!m.from.migrated};if(typeof m.ending==="string"&&SLUTEN.some(e=>e.id===m.ending))N.ending=m.ending;return N}
/* --- sluten: bara villkoren. Det som händer står i sluten.js. F finns inte än (SLUT.finns) och hoppas över. Listan läses uppifrån, första som stämmer gäller.
   Absolut ondska (300) är det enda som låser: då är bara A kvar, vad som än händer sedan (MORAL.last()). 250 är sista varningen, medkänsla låser aldrig något --- */
const SLUTEN=[
 {id:"F",n:"Det hemliga slutet",om(m,f,q){const K=MORK.slut.sann;return m.corruption<K.ond&&m.compassion>=K.god&&q.kontroll>=K.kontroll&&!f.hasSoldSoul&&!f.devilContractsAccepted&&f.devilContractsRejected>0&&f.helpedHomelessMan&&!f.humiliatedHomelessMan&&f.returnedLostWallet&&!f.usedSupernaturalPowersAgainstInnocent&&!f.peopleConsumed}},
 {id:"D",n:"En sista chans",om(m){const K=MORK.slut,a=Math.min(m.corruption,m.compassion),b=Math.max(m.corruption,m.compassion);return a>=K.bland&&(a>=b*K.andel||a>=K.extrem)}},
 {id:"A",n:"Helldog: Sista beställningen",om:m=>m.corruption>=MORK.slut.extrem},
 {id:"C",n:"Det finstilta",om:(m,f)=>f.hasSoldSoul||f.devilContractsAccepted>=MORK.slut.kontrakt},
 {id:"B",n:"Heavendog: Kärlek med bröd",om:m=>m.compassion>=MORK.slut.extrem},
 {id:"E",n:"En vanlig jävla korvgubbe",om:()=>true}];
const MORAL=(()=>{
 const steg=v=>MORK.steg.filter(g=>v>=g).length,M=()=>S.moral;
 const plats=()=>P.in?"vagnen":iKB()?{kyrka:"kyrkan",hem:"soppköket",sjuk:"sjukhuset",tak:"taket",loft:"taket",klock:"tornet",verk:"tornet"}[iKBin()]||"kyrkbacken":PUB.inne(P)?"Sista Utvägen":GRO.inne(P)?"Grossen":iSkog()?"gården":iSkugga(P)?"gränden":"gatan";
 /* ett besök: samma figur från att den kommer tills den går. Numret sparas, så det blir aldrig samma igen */
 const mote=c=>c?c.mid||(c.mid=++M().nr):null;
 /* ändrar ett värde och ropar när en gräns passeras. Värdena går bara uppåt, utom i provläget */
 function andra(k,v){const m=M(),a=m[k],b=cl(Math.round(v),0,MORK.max);if(a===b)return;m[k]=b;const s0=steg(a),s1=steg(b),K=k.toUpperCase();if(s0===s1)return;
  BUSS.ut(K+"_STAGE_CHANGED",{from:s0,to:s1,value:b});for(let i=s0;i<s1;i++)BUSS.ut(K+"_THRESHOLD_REACHED",{stage:i+1,threshold:MORK.steg[i],value:b});
  if(b>=MORK.max){const f=k==="corruption"?"absoluteCorruptionReached":"absoluteCompassionReached";if(!m.flags[f]){m.flags[f]=true;if(k==="corruption")m.flags.absoluteCorruptionLocked=true;BUSS.ut("ABSOLUTE_"+K+"_REACHED",{value:b})}}}
 const samma=(e,per,n,mid)=>per==="kampanj"||per==="dag"&&e.workingDay===S.night||per==="npc"&&e.npcId===n||per==="npcdag"&&e.npcId===n&&e.workingDay===S.night||per==="mote"&&mid!=null&&e.encounter===mid;
 /* enda vägen in. o: c figuren, kr pengarna, id egen nyckel för något som flera system kan melda, kontrakt, ctx det som är bra att minnas.
    Ger tillbaka posten i historiken, eller null om det redan är uppskrivet */
 function handla(typ,o={}){const D=MOR[typ],m=S&&S.moral;if(!D){console.error("okänd handling",typ);return null}if(!m||mode==="meny")return null;
  const c=o.c||null,npc=c?c.id:o.npc||null,mid=mote(c),lika=m.history.filter(e=>e.actionType===typ),id=o.id!=null?`${typ}|${o.id}`:`${typ}|${S.night}|${++m.nr}`;
  if(lika.some(e=>e.id===id||D.per&&samma(e,D.per,npc,mid)))return null;
  const n=(D.over==="npc"?lika.filter(e=>e.npcId===npc):lika).length,f=n>=(D.max||1/0)?0:Math.max(D.golv??0,Math.pow(D.avtar||1,n)),dc=o.v!=null?Math.round(o.v):Math.round((D.c||0)*f),dk=o.vk!=null?Math.round(o.vk):Math.round((D.k||0)*f);
  const e={id,actionType:typ,category:D.kat,chapter:S.kap,workingDay:S.night,gameTime:kl(visTid(G.time)),location:o.plats||plats(),npcId:npc,npcName:c?c.sp.n:o.namn||null,encounter:mid,corruptionChange:dc,compassionChange:dk,financialImpact:Math.round(o.kr||0),supernaturalContractId:o.kontrakt||null,context:o.ctx||{},irreversible:!!D.oater,timestamp:Date.now()};
  m.history.push(e);for(const k in D.fl||{})if(k==="!")for(const q of D.fl[k])m.flags[q]=true;else m.flags[k]+=D.fl[k];
  BUSS.ut("MORAL_EVENT_RECORDED",e);if(dc)andra("corruption",m.corruption+dc);if(dk)andra("compassion",m.compassion+dk);return e}
 /* Roffe blir hund. Anropas av alla vägar dit, räknas en gång per förvandling */
 function forvandlad(c,ctx,mer){if(G.forv&&P.beast>0)return null;G.forv=++M().nr;return handla("forvandling",{c,id:S.night+"|h"+G.forv,ctx,...mer})}
 /* den som slåss, kastar eller välter saker är inte oskyldig. Den som bara gnäller är det */
 const oskyldig=c=>!(c.id==="pant"||c.st==="AGGRESSIVE"||/kast|mote|stor/.test(c.utf||""));
 const forsvarslos=c=>!!c.psy&&!c.gralat&&niva(c)===0&&c.psy.agg<=MORK.ofarlig;
 const eld=(c,ctx)=>handla(oskyldig(c)?"eldOskyldig":"eldAngripare",{c,ctx:{ute:!P.in,...ctx}});
 /* --- frågor till historiken --- */
 const lista=(f=()=>true)=>M().history.filter(typeof f==="string"?e=>e.actionType===f:f),antal=f=>lista(f).length,grupp=k=>lista(e=>e.category===k);
 const flagga=k=>k==="borjeEncounterCompleted"?borjeKlar():M().flags[k];
 const flaggor=()=>({...M().flags,borjeEncounterCompleted:borjeKlar()});
 /* svaren som sista avsnittet behöver. Tomma svar betyder att det inte har hänt, eller att det hände före from */
 const svar=()=>{const f=flaggor(),p=lista(e=>e.npcId);return{forvandlingar:antal("forvandling"),kontraktJa:f.devilContractsAccepted,kontraktNej:f.devilContractsRejected,hjalpta:antal(e=>e.category==="hjalp"||e.category==="offer"),utnyttjade:antal(e=>/^(utnyttjat|lurat)/.test(e.actionType)),egenVinning:grupp("vinning").length,hemlos:lista(e=>/[Hh]emlos/.test(e.actionType)),planboken:f.returnedLostWallet,offratPengar:lista(e=>e.compassionChange>0&&e.financialImpact<0),missbrukatKraft:f.usedSupernaturalPowersAgainstInnocent,tappatKontrollen:antal("forvandling"),behallitKontrollen:grupp("kontroll").length,drabbade:[...new Set(p.filter(e=>e.corruptionChange>0||e.irreversible).map(e=>e.npcName||e.npcId))],heltMinne:!M().from.migrated}};
 /* --- sluten. preliminart() är bara för utveckling. borjaSista() är det enda som bestämmer, en gång, i kapitel 4. Anropas av spelaSlut() i borje.js --- */
 const last=()=>!!M().flags.absoluteCorruptionLocked||M().corruption>=MORK.max;
 const mojliga=()=>{if(last())return["A"];const m=M(),f=flaggor(),q={kontroll:grupp("kontroll").length};return SLUTEN.filter(e=>e.om(m,f,q)).map(e=>e.id)},preliminart=()=>mojliga().find(SLUT.finns)||"E";
 function borjaSista(){const m=M();if(S.kap<SISTAKAP)return null;if(!m.ending){m.ending=preliminart();m.flags.finalEpisodeStarted=true;BUSS.ut("FINAL_EPISODE_STARTED",{ending:m.ending})}return m.ending}
 /* --- provläget: testmenyn räknar på en kopia. Det riktiga ligger kvar orört, och det är det som sparas (toJSON) --- */
 const iProv=()=>!!M().prov;
 function prov(){if(iProv())return;const akta=M(),kopia=JSON.parse(JSON.stringify(akta));S.moral=Object.assign(Object.create({prov:1,akta,toJSON(){return akta}}),kopia)}
 function slutProv(){if(iProv())S.moral=M().akta}
 const satt=(k,v)=>{prov();andra(k,v)};
 return{handla,last,forvandlad,eld,oskyldig,forsvarslos,steg,lista,antal,grupp,flagga,flaggor,svar,mojliga,preliminart,borjaSista,prov,slutProv,iProv,satt}})();
