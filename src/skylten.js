/* ===== STRAX TILLBAKA: skylten som gör att kön står kvar =====
   V inne i vagnen (eller knappen) hänger ut skylten och Roffe kliver ut. Medan han är borta står kundernas väntan och beställningens tid stilla, tills skyltens tid är slut (SNARTK.tid).
   Varje gång samma dag tror kön lite mindre på den. Den tas ner av sig själv när han kommer tillbaka. Håller han vad den lovar ger det lite rykte, annars går folk fortare än vanligt.
   Att stänga luckan (H) är något annat, och att avsluta dagen (håll F) skickar hem alla. Skylten på vagnen ritas av snartRita() i gfx.js */
const SNARTK={/* sekunder kön väntar, per gång samma dag */tid:[170,125,90,60],snabb:.6,fortare:1.5,tips:3};
const SNART=(()=>{
 const ko=()=>G.queue.filter(c=>!c.gone&&!c.slutar),n_=()=>S.dag?S.dag.snart||0:0;
 const TEXT=["STRAX TILLBAKA","STRAX TILLBAKA IGEN","SNART. PÅ RIKTIGT.","JAG VET."];
 const text=()=>TEXT[Math.min(3,Math.max(0,n_()-1))];
 const kan=()=>P.in&&G.open&&!G.snart&&!P.lock&&!G.lag&&!G.slakt&&!G.strid&&!G.combo&&!G.kok&&!(G.hell>0)&&!G.slutar&&!G.closing&&!G.over&&!G.ask&&!(P.beast>0);
 const sag=(L,lv)=>{const c=ko().find(c=>at(c)&&!(c.sayT>0)&&!(G.gral===c));if(c)say(c,NYRAD("snart"+L[0],L),lv?{lv}:undefined);return c};
 function upp(){if(!kan())return false;const i=Math.min(n_(),SNARTK.tid.length-1);S.dag.snart=n_()+1;G.snart={t:0,max:SNARTK.tid[i],n:S.dag.snart,sagt:0,ute:0};noise(.06,1800,.14);noise(.05,900,.12,undefined,.12);roffe(["Strax tillbaka. Rör inget.","Jag ska bara en sak till.","Två minuter. Räkna högt.","Ni ser skylten."][i]);leave();
  if(P.in){G.snart=null;S.dag.snart--;return false}G.snart.ute=1;toast(ko().length?`Skylten hänger ute. Kön står kvar ${i?"en stund, men litar mindre på den nu":"medan du är borta"}.`:"Skylten hänger ute. Kommer det någon så väntar de.");return true}
 function ner(){const s=G.snart;if(!s)return;G.snart=null;noise(.05,1400,.12);if(s.t<5||!ko().length)return;const u=s.t/s.max;
  if(u<SNARTK.snabb){S.rep++;sag(["Strax betydde strax. Det var nytt.","Han kom tillbaka. Precis som på skylten.","Jag hann inte ens bli arg."])}
  else if(u<1)sag(["Strax är ett ganska brett begrepp.","Jag har läst skylten elva gånger.","Den där skylten och jag är du med varandra nu."]);
  else{const c=sag(["Strax, sa skylten. STRAX.","Jag har hunnit fylla år här ute."],2);if(c&&c.psy)reta(c,"vanta")}}
 function tick(dt){const s=G.snart;if(!s)return;if(G.slutar||G.closing||G.over||G.slakt||P.beast>0||iKB()||!G.open){G.snart=null;return}if(P.in)return ner();s.t+=dt;
  if(s.sagt<1&&s.t>s.max*.5){s.sagt=1;sag(["Strax. När började det?","Undrar vad han gör.","Ska vi låsa åt honom?","Han hänger ju ut skylten, så då kommer han väl."])}
  if(s.sagt<2&&s.t>s.max*.85){s.sagt=2;if(ko().length)toast("Kön börjar titta på klockan. Skylten håller inte mycket längre.");sag(["Jag ger honom en minut.","Nu ljuger skylten snart."])}
  if(!s.slut&&s.t>s.max){s.slut=1;sag(["Det där är inte strax. Det är bara borta."],2)}}
 /* hur fort kön och beställningen räknar ner */const fart=()=>{const s=G.snart;return!s||P.in?1:s.slut?SNARTK.fortare:0};
 /* den som går ut utan skylt får veta att den finns, några gånger */function gick(){if(G.snart||!ko().length||(S.snartT|0)>=SNARTK.tips||!G.open)return;S.snartT=(S.snartT|0)+1;toast(document.body.classList.contains("touch")?"Kön väntar inte länge. Med skylten ”Strax tillbaka” i vagnen står de kvar.":"Kön väntar inte länge. Med V i vagnen hänger du ut ”Strax tillbaka”, då står de kvar.")}
 return{upp,ner,tick,fart,kan,text,gick,ko}})();
