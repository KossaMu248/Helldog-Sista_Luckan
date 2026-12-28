/* ===== FÖRSVARA LUCKAN: kaststriden ===== */
/* Tar över PROJECTILE_ENCOUNTER_REQUESTED (kunder.js). G.strid är striden medan den pågår. Mått i vagnens värld: x längs disken, y upp, z ut mot gatan.
   Allt som ska finnas kvar efteråt (fläckar, skräp, skador) ligger i S.dag.smuts och sparas med dagen */
const STRID={
 kast:{STANDARD_CUSTOMER:[26,36],HARDCORE_NEMESIS:[20,28]},/* minst och flest kast */
 tid:60,/* sekunder, sedan orkar kunden inte mer */
 takt:{titta:.12,strack:.16,grepp:.07,ladda:.2,mellan:[.04,.16],vila:[.2,.45]},/* sekunder. mellan: mellan kasten i en omgång, vila: mellan omgångarna */
 fart:.48,/* gånger KAST.flyg. Lägre är snabbare */ minst:.31,/* så kort får ett kast aldrig flyga: man ska hinna undan */
 snabbare:.012,/* varje kast gör kunden så mycket snabbare, ner till .7 */
 /* varje kast siktar på där Roffe är när saken lämnar handen, även när han duckar eller står åt sidan. Aldrig bredvid: den som står still blir alltid träffad */
 omgang:[3,6],/* så många kast i rad innan han hämtar mer */
 /* Rosa Panterns strid. vikt: hur ofta varje drag väljs, ladda: varsel, mellan: ojämn väntan, lob: bollen i dubbelkastet, grepp: tidigast efter så många kast, forsok: högst så många stöldförsök */
 pant:{vikt:{rak:3.5,fint:1.5,drojt:1.5,dubbel:1.8,kurva:1.8,stor:0,grepp:1.5},ladda:.2,mellan:[.04,.42],vila:[.2,.45],lob:.92,kurva:52,grepp:5,forsok:2},
 ficka:{brod:4,choklad:14,servett:14},matmax:5,/* så mycket mat tar kunden högst */
 undan:{tid:.36,max:1.3,paus:.3,langd:50}/* håll in för att stanna kvar åt sidan */,duck:{max:1.7,paus:.45},
 temp:{start:.25,lugn:10,tung:15,varm:62},/* start: andel av det tålamod som redan är borta. lugn och tung: grader per träff. Vid 100 blir han Helldog. Tempen sjunker aldrig */
 lugn:38,/* under den irritationen lägger kunden av */ avlast:.8,/* så mycket ilska försvinner per kast */
 katastrof:55,/* smutsprocent som räknas som senapskatastrof */
 lar:{kast:.5,flyg:1.3},/* den allra första striden: andel av kasten och hur mycket långsammare de flyger */
 stold:{STANDARD_CUSTOMER:.05,HARDCORE_NEMESIS:.35},/* chans att kunden springer iväg med det han håller */
 ork:.13,/* gånger KAST.ork */ stada:{sek:2.4,min:4},/* en städning: sekunder för spelaren, minuter på klockan */
 kostnad:{flack:1,max:45,stor:39,grill:60,terminal:80},/* dras vid dagsavslutet för det som inte är städat eller är trasigt */
 bel:{perfekt:40,annars:10},fler:200/* högst så många fläckar */};
/* flyg: sekunder i luften, g: tyngd, tung: skadar utrustning, vikt: hur gärna kunden tar den, stank: antal droppar vid träff */
const KAST={
 stor:{n:"stora senapen",r:7,flyg:1,g:430,farg:"senap",droppar:26,spray:46,tung:1,vikt:9,ork:22,hall:"st_stor"},
 ketchup:{n:"ketchupen",r:5,flyg:.86,g:420,farg:"ketchup",droppar:18,spray:26,tung:1,vikt:3,ork:18,hall:"st_ketchup"},
 korv:{n:"korven",r:4,flyg:.62,g:380,farg:"fett",droppar:2,spray:0,vikt:2.4,ork:12,hall:"dogN"},
 burgare:{n:"hamburgaren",r:6,flyg:.8,g:420,farg:"fett",droppar:4,spray:0,vikt:2.4,ork:14,hall:"burger"},
 brod:{n:"brödet",r:5,flyg:.95,g:300,droppar:0,spray:0,vikt:1.6,ork:9,hall:"brod"},
 choklad:{n:"chokladmjölken",r:4.5,flyg:.84,g:420,farg:"choklad",droppar:15,spray:22,vikt:2,ork:13,hall:"st_choklad"},
 servett:{n:"servetterna",r:6,flyg:1.15,g:210,droppar:0,spray:0,vikt:1.3,ork:8,hall:"st_servett"}};
const FARG=["#d9a21c","#96220f","#4a2b17","#5c3b1a"],FNR={senap:0,ketchup:1,choklad:2,fett:3};
/* var sakerna står på disken [x,y,z] */
const DISK={stor:[-52,89.5,-3],ketchup:[-10,89.5,-52],korv:[-98,102,-34],burgare:[-84,102,-34],brod:[-44,103,-34],servett:[-114,94,-6],grill:[52,102,-38]};
const smu=()=>S.dag?(S.dag.smuts||(S.dag.smuts={fl:[],skr:[],troja:0,stor:0,grill:0,terminal:0})):{fl:[],skr:[],troja:0};
/* höjden på det som ligger under en punkt, sett uppifrån */
function yta(x,z){if(iVagn(x,5)&&z<=5&&z>=-69){if(paGrill(x,z))return 102.2;if(x>LA.klart[0]-LA.klart[1]/2&&x<LA.brod[0]+LA.brod[1]/2&&z>-57&&z<-11)return 100.2;return 90}if(iVagn(x)&&z<-69&&z>-132)return 20.4;return 1.4}
const tak=z=>z>-94?218-(z+72)*.277:218+(z+116)*.277;
/* fläckar i vagnen. Marken utanför räknas inte */
const vagnFl=()=>S.dag&&S.dag.smuts?S.dag.smuts.fl.filter(f=>!(f[3]===0&&f[1]<5)):[];
const smutsPct=()=>S.dag&&S.dag.smuts?cl(Math.round(vagnFl().reduce((s,f)=>s+(f[4]>9?2.6:1),0)*.42),0,100):0;
/* [x,y,z,riktning,storlek,färg,vridning]. Riktning: 0 uppåt, 1 bakre väggen, 2 vagnens framsida, 3 taket, 4 den stängda luckan */
function klick(x,y,z,r,s,f){const F=smu().fl;F.push([x,y,z,r,s,f,Math.random()*6.28].map(v=>Math.round(v*100)/100));while(F.length>STRID.fler)F.shift();const D=G.strid;if(D){D.smuts=smutsPct();if(!D.kont&&r===0&&y>80){D.kont=1;BUSS.ut("EQUIPMENT_CONTAMINATED",{id:D.c.id,smuts:D.smuts})}}}
/* ===== KASTBARA SAKER ===== */
const finnsKast=(D,k)=>/korv|burgare|brod/.test(k)&&D.mat>=STRID.matmax?false:k==="stor"?!smu().stor:k==="ketchup"?NEM.finns("ketchup")&&G.ket>0:k==="korv"||k==="burgare"?G.warm.some(s=>s.k===k):k==="brod"?S.stock.brod>0&&D.antal.brod>0:D.antal[k]>0;
const kvarKast=D=>Object.keys(KAST).filter(k=>finnsKast(D,k));
/* saken lämnar disken eller lagret i samma stund som den hamnar i handen */
function taKast(D,k){if(!finnsKast(D,k))return false;if(k==="stor")smu().stor=1;else if(k==="ketchup")NEM.sk("ketchup").st="CARRIED";else if(k==="korv"||k==="burgare")slang(G.warm.splice(G.warm.findIndex(s=>s.k===k),1)[0]);else if(k==="brod"){S.stock.brod--;svinn(null,1);D.antal.brod--}else D.antal[k]--;
 if(/korv|burgare|brod/.test(k))D.mat++;D.hand=k;D.c.item=KAST[k].hall;renderCook();return true}
function valjKast(D){/* Rosa sparar stora flaskan till senapsmassakern */const L=kvarKast(D).filter(k=>k!=="stor"||D.d.typ!==MOTE.HARDCORE);if(!L.length)return null;if(!D.kast&&L.includes(D.forst))return D.forst;const W=L.map(k=>KAST[k].vikt*(k===D.sista?.3:1)*(D.c.psy&&D.c.psy.ber>50&&k==="choklad"?2:1));let r=Math.random()*W.reduce((a,b)=>a+b,0);for(let i=0;i<L.length;i++)if((r-=W[i])<=0)return L[i];return L[0]}
/* ===== BANOR OCH TRÄFFAR ===== */
/* så läggs kastet: samma tyngdkraft hela vägen, farten räknas ut så att saken når målet på flygtiden */
function bana(p,m,t,g){return[(m[0]-p[0])/t,(m[1]-p[1]+g*t*t/2)/t,(m[2]-p[2])/t]}
const roffeX=()=>CK[0]+(G.strid?G.strid.dx:0);
/* sikta() följer Roffe ända tills saken lämnar handen. Duckar han redan då går kastet lågt */
function malpunkt(D){D.my=pick([150,142,134]);D.off=rnd(-3,3);D.mal="roffe";return sikta(D)}
function sikta(D){return D.mp=[roffeX()+D.off,Math.max(97,D.my-D.duck*58),-88]}
function kasta(D,o={}){const c=D.c,k=D.hand,K_=KAST[k];if(!k)return;D.hand=null;c.item=null;const h=R3&&!window.TEST&&R3.hand(c),p=h||[c.x-WX+6,150,Z0(c.y)-14],m=D.mal?sikta(D):malpunkt(D),t=(D.lar?STRID.lar.flyg:1)*(o.t||Math.max(STRID.minst,K_.flyg*STRID.fart*(1.12-.04*D.d.svar)*rnd(.94,1.06)));
 const b={k,p:[...p],v:bana(p,m,t,K_.g),g:K_.g,rot:[0,0,0],spin:[k==="stor"?-9:rnd(-9,9),rnd(-2,2),k==="stor"?1.5:rnd(-6,6)],r:K_.r,akt:1,t:0,sp:0,spr:0};b.m=m;b.mal=D.mal;b.sprut=o.sprut||1;if(o.kurva){/* skruvad bana: samma mål, men svänger dit */b.sv=8*o.kurva/(t*t);b.v[0]-=b.sv*t/2}D.lost.push(b);D.kast++;D.mp=null;D.sista=k;D.trott=Math.min(100,D.trott+K_.ork*STRID.ork*(c.psy?1.25-c.psy.agg/300:1));if(c.irr!=null)c.irr=Math.max(0,c.irr-STRID.avlast);
 noise(.16,700,.25);tone(210,.2,"triangle",.08,420);BUSS.ut("OBJECT_THROWN",{id:c.id,sak:k,mal:D.mal,nr:D.kast});return b}
const sakLjud=k=>k==="stor"||k==="ketchup"?(noise(.3,500,.5),tone(120,.2,"square",.07,60)):k==="korv"?tone(330,.12,"triangle",.12,150):noise(.12,900,.3);
/* droppar: de flyger, landar och blir fläckar där de landar */
function stank(p,n,f,v=[0,0,0],kraft=90){const D=G.strid;if(!D||f==null)return;for(let i=0;i<n&&D.dropp.length<90;i++){const a=Math.random()*6.283,u=Math.random()*kraft;D.dropp.push({p:[...p],v:[v[0]+Math.cos(a)*u,v[1]+rnd(-.2,1)*kraft,v[2]+Math.sin(a)*u],f,s:rnd(1.1,2.6),t:0})}}
/* tempen går bara uppåt. Full temp: hunden, och ingen väg tillbaka */
function varmare(D,n){if(D.fas!=="kamp")return;D.temp=Math.min(100,D.temp+n);D.puls=1;tone(110+D.temp,.35,"sawtooth",.12,70+D.temp*2);if(D.temp>=100){D.fas="hund";D.lage=null;D.nd=0}}
/* Roffe blir träffad */
function traffad(D,b){const K_=KAST[b.k],f=FNR[K_.farg];D.traff++;D.skak=1;G.shake=8;varmare(D,STRID.temp[K_.tung?"tung":"lugn"]);P.sad=0;sakLjud(b.k);if(f!=null){stank(b.p,K_.droppar,f,[0,40,-20],80);if(f!==3){smu().troja=Math.min(6,(smu().troja||0)+(b.k==="stor"?3:2));smu().trF=f;P.troja=0}BUSS.ut("PLAYER_SPLASHED",{id:D.c.id,sak:b.k,farg:K_.farg})}
 chat("lose",2);viral(2,"traff");if(D.temp<100&&!(P.sayT>.5))roffe(D.temp>=STRID.temp.varm?nyRep("varm",VARM):nyRep("traff_"+b.k,TRAFF[b.k]||TRAFF.annat));b.v=[b.v[0]*.2+rnd(-20,20),30,rnd(-6,24)];slapp_(D,b)}
/* saken har träffat något: den slutar vara farlig, delar sig eller studsar */
function slapp_(D,b){b.akt=0;b.g=520;b.spin=b.spin.map(v=>v*.6);if(b.k==="burgare"){D.lost.splice(D.lost.indexOf(b),1);for(const k of["lock","sallad","kott","ost","botten"])D.lost.push({k,p:[...b.p],v:[b.v[0]+rnd(-45,45),b.v[1]+rnd(10,70),b.v[2]+rnd(-30,45)],g:520,rot:[rnd(6),rnd(6),0],spin:[rnd(-9,9),rnd(-4,4),rnd(-9,9)],r:2,akt:0,t:0})}else if(b.k==="servett")sprid(D,b)}
function sprid(D,b){const i=D.lost.indexOf(b);if(i<0)return;b.akt=0;D.lost.splice(i,1);for(let j=0;j<7;j++)D.lost.push({k:"lapp",p:[...b.p],v:[b.v[0]*.5+rnd(-50,50),b.v[1]*.4+rnd(0,40),b.v[2]*.6+rnd(-25,25)],g:70,lufts:2.2,rot:[rnd(6),rnd(6),rnd(6)],spin:[rnd(-4,4),rnd(-4,4),rnd(-4,4)],r:1,akt:0,t:0})}
function utrust(D,b,vad){const K_=KAST[b.k],f=FNR[K_.farg];D.utr++;D.skak=.5;G.shake=5;sakLjud(b.k);stank(b.p,K_.droppar,f,[b.v[0]*.1,60,b.v[2]*.12],95);
 if(K_.tung&&(vad==="grill"||vad==="terminal")&&!smu()[vad]){smu()[vad]=1;D.skador.push(vad);if(S.dag)S.dag.skador++;BUSS.ut("PROPERTY_DAMAGED",{sak:vad,kr:STRID.kostnad[vad]})}
 if(vad==="mat"&&G.warm.length)G.warm[Math.random()*G.warm.length|0].kl=1;
 b.v=[b.v[0]*.35+rnd(-25,25),b.k==="korv"?150:70,b.k==="korv"?rnd(30,90):b.v[2]*.12+rnd(0,30)];slapp_(D,b)}
/* ett litet steg i taget så att inget flyger igenom */
function flygSteg(D,b,h){const p=b.p,q=[...p];b.t+=h;if(b.lufts){const u=Math.exp(-h*b.lufts);b.v[0]*=u;b.v[2]*=u;b.v[1]=Math.max(b.v[1],-46)}if(b.sv&&b.akt)b.v[0]+=b.sv*h;b.v[1]-=b.g*h;for(let i=0;i<3;i++){p[i]+=b.v[i]*h;b.rot[i]+=b.spin[i]*h}
 const K_=KAST[b.k],r=b.r,X=roffeX();
 if(b.akt){if(K_.spray){b.spr+=h*K_.spray*(b.sprut||1);while(b.spr>1){b.spr--;stank(p,1,FNR[K_.farg],[b.v[0]*.45,b.v[1]*.4+30,b.v[2]*.45],34)}}
  if(b.k==="servett"&&b.t>.95)return sprid(D,b);
  /* Roffe: huvud och överkropp */{const ner=D.duck*62,hy=150-ner,dz=p[2]+88;if(Math.hypot(p[0]-X,p[1]-hy,dz)<13+r*.8||Math.abs(p[0]-X)<19+r*.7&&p[1]<142-ner&&p[1]>92-ner&&Math.abs(dz)<11+r*.6&&p[1]>84)return traffad(D,b);
   if(!b.forbi&&q[2]>=-88&&p[2]<-88){b.forbi=1;if(b.mal!=="mat"&&b.mal!=="grill"&&(D.lage==="undan"||D.duck>.4)){D.undvek++;BUSS.ut("OBJECT_DODGED",{id:D.c.id,sak:b.k,satt:D.duck>.4?"duck":"undan"});D.ord={t:"MISS",d:.5};tone(500,.12,"sine",.07,900)}}}
  /* vagnens framsida och utrustningen */if(p[2]<5&&q[2]>=5&&p[1]<88&&iVagn(p[0],3)){klick(p[0],p[1],0,2,rnd(12,18),FNR[K_.farg]??3);stank(p,K_.droppar*.5|0,FNR[K_.farg],[0,20,40],50);sakLjud(b.k);b.v=[b.v[0]*.2,20,40];return slapp_(D,b)}
  const y=yta(p[0],p[2]);if(p[1]-r*.6<y&&y>80)return utrust(D,b,paGrill(p[0],p[2])?"grill":paMat(p[0],p[2])?"mat":vagnT()>2&&p[0]>96&&p[2]>-9?"terminal":"disk")}
 /* bakre skåpet */if(p[2]<-127&&q[2]>=-127&&p[1]<62&&iVagn(p[0],-7)){if(b.akt){const f=FNR[K_.farg];if(f!=null)klick(p[0],p[1],-126.6,1,rnd(14,22),f);stank(p,(K_.droppar||0)*.6|0,f,[0,40,40],60);sakLjud(b.k);slapp_(D,b)}p[2]=-126;b.v[2]=Math.abs(b.v[2])*.3}
 const y=yta(p[0],p[2]);if(p[1]<y+1.2&&b.v[1]<0){if(b.akt){sakLjud(b.k);stank(p,(K_.droppar||0)*.6|0,FNR[K_&&K_.farg],[0,50,0],60);p[1]=y+1.2;b.v=[b.v[0]*.3,40,b.v[2]*.25];return slapp_(D,b)}p[1]=y+1.2;if(b.v[1]<-60&&!b.lufts){b.v=[b.v[0]*.5,-b.v[1]*(b.k==="korv"?.45:.25),b.v[2]*.5];b.spin=b.spin.map(v=>v*.5)}else landat(D,b)}
 else if(p[1]<-20||b.t>5||Math.abs(p[2])>700)landat(D,b)}
/* saken ligger still: ketchupflaskan går att hämta, resten blir skräp */
function landat(D,b){const i=D.lost.indexOf(b);if(i>=0)D.lost.splice(i,1);b.akt=0;const[x,,z]=b.p;if(b.k==="ketchup")return stallKetchup(x,z);const s=smu();if(b.k==="stor")s.stor=1;s.skr.push([b.k,x,yta(x,z),z,b.rot[1]].map(v=>typeof v==="number"?Math.round(v*10)/10:v));while(s.skr.length>24)s.skr.shift()}
function stallKetchup(x,z){const s=NEM.sk("ketchup");G.ket=Math.max(1,G.ket-3);if(z>5){let X=cl(x,-180,180),Z=Math.max(z,34);for(let i=0;i<12&&!NEM.fri(X,Z);i++)Z+=10;s.st="DROPPED";s.X=X;s.Z=Z;s.t=T;s.gomt=0}else s.st="AVAILABLE";renderCook()}
function droppTick(D,h){for(let i=D.dropp.length-1;i>=0;i--){const d=D.dropp[i],p=d.p,z0=p[2];d.t+=h;d.v[1]-=460*h;for(let j=0;j<3;j++)p[j]+=d.v[j]*h;let bort=d.t>2.5;const X=roffeX();
  if(z0>=-78&&p[2]<-78&&Math.abs(p[0]-X)<20&&p[1]>95-D.duck*62&&p[1]<160-D.duck*62){bort=true;if(d.f<3&&Math.random()<.2){const s=smu();s.troja=Math.min(6,(s.troja||0)+.34);s.trF=d.f}}
  else if(z0>=5&&p[2]<5&&p[1]<88&&iVagn(p[0],3)){klick(p[0],p[1],0,2,d.s*rnd(1.6,3),d.f);bort=true}
  else if(z0>=-127&&p[2]<-127&&p[1]<62&&iVagn(p[0],-7)){klick(p[0],p[1],-126.6,1,d.s*rnd(1.6,3),d.f);bort=true}
  else if(p[2]<-49&&p[2]>-140&&iVagn(p[0],11)&&p[1]>tak(p[2])-3){klick(p[0],tak(p[2])-2.6,p[2],3,d.s*rnd(1.5,3),d.f);bort=true}
  else{const y=yta(p[0],p[2]);if(p[1]<y){bort=true;const s=d.s*rnd(2.4,5);if(y>80||Math.random()<.4)klick(p[0],y+.25+Math.random()*.3,p[2],0,s,d.f);if(d.f<3&&y===100.2&&paMat(p[0],-10)&&++D.pMat%5===0&&G.warm.length)G.warm[Math.random()*G.warm.length|0].kl=1;if(d.f<3&&y===102.2&&++D.pGr%6===0){const L=G.slots.filter(Boolean);if(L.length)pick(L).kl=1}}}
  if(bort)D.dropp.splice(i,1)}}
/* ===== ROFFES FÖRSVAR ===== */
/* bara tre val: hoppa åt vänster, hoppa åt höger eller ducka. Vänster är vänster i bild */
function stridNer(D,k){if(D.fas!=="kamp")return;const byt=D.lage==="undan"&&k!==D.nk&&D.lt>.09,fri=!D.lage&&!(D.cd>0)||byt;/* man kan alltid kasta sig vidare åt andra hållet eller ner */
 if((k==="a"||k==="d")&&(fri||D.lage==="duck")){D.lage="undan";D.lt=0;D.dir=k==="a"?-1:1;D.nd=1;D.nk=k;noise(.1,500,.2)}
 else if(k==="s"&&fri){D.lage="duck";D.lt=0;D.nd=1;noise(.1,300,.2)}}
function stridUpp(D,k){if(k==="s"&&D.lage==="duck"||D.lage==="undan"&&k===D.nk)D.nd=0}
function rorelse(D,dt){const h=STRID;D.lt+=dt;D.cd=Math.max(0,(D.cd||0)-dt);let dx=0,du=0;
 if(D.lage==="undan"){dx=D.dir*h.undan.langd;const lang=D.lt>h.undan.max;if(!D.nd&&D.lt>h.undan.tid||lang){D.lage=null;D.cd=lang?h.undan.paus:.08}}
 else if(D.lage==="duck"){du=1;if(!D.nd&&D.lt>.22||D.lt>h.duck.max){D.lage=null;D.cd=D.lt>h.duck.max?h.duck.paus:.08;if(D.cd>.2)roffe("Knäna.")}}
 const e=(a,b,s)=>a+(b-a)*Math.min(1,dt*s);D.dx=e(D.dx,dx,dx?20:12);D.duck=e(D.duck,du,du?22:12)}
/* ===== KUNDEN ===== */
const klar_=D=>G.strid!==D||D.c.gone||G.over||!!G.slutar;
/* går fram, tar något och rafsar åt sig en famn på n saker (D.famn), backar. Ger 1 när det gick, 0 för nytt försök, -1 när inget finns kvar */
function*rafsa(D,v,n){const c=D.c,t=STRID.takt;
 if(!D.hand){const k=valjKast(D);if(!k){D.skal="slut";return-1}
  /* tittar på saken */D.sikt=k;const q=DISK[k];c.mood="rasande";c.arm="fists";c.arm2="fists";c.lean=.1;c.look3=q?cl(-(q[0]-(c.x-WX))/70,-.9,.9):0;c.hdx=.25;yield t.titta*v();if(klar_(D))return-1;
  /* går fram och sträcker sig */if(q){c.sd=300;c.tx=WX+cl(q[0],-92,60);c.ty=412+30/KZ;c.arm="strack";c.arm2="down";c.lean=.42;const t0=T;yield()=>at(c)&&T-t0>.15||T-t0>.8;yield t.strack*v()*.5}else{c.arm="ficka";c.arm2="down";yield t.strack*v()}if(klar_(D))return-1;
  if(!taKast(D,k)){/* någon hann före */D.sikt=null;D.trott=Math.min(100,D.trott+16);c.arm=c.arm2="shrug";c.lean=0;c.hdx=.3;D.tom++;say(c,nyRep("tom",["Den stod ju här nyss.","Vart tog den vägen?","Ge hit den!","Det där är fusk."]),{lv:3});yield 1.1;return 0}
  c.arm="hold";c.lean=.1;c.hdx=0}
 D.famn=[D.hand];while(D.famn.length<Math.min(n,D.max-D.kast)){yield t.grepp*v();if(klar_(D))return-1;const k=valjKast(D);if(!k||!taKast(D,k))break;D.famn.push(k);tone(240,.08,"square",.05)}
 D.hand=D.famn.shift();c.item=KAST[D.hand].hall;D.sikt=null;return 1}
function*backa(D,X){const c=D.c;c.lean=c.look3=0;c.sd=260;c.tx=WX+X+rnd(-16,16);c.ty=412+rnd(86,104)/KZ;const t0=T;yield()=>at(c)||T-t0>.7}
/* kastar i omgångar, se STRID.omgang */
function*kastare(D){const c=D.c,t=STRID.takt,X=CK[0]-18,v=()=>(1.15-.05*D.d.svar)*Math.max(.7,1-D.kast*STRID.snabbare);
 while(D.fas==="kamp"&&!klar_(D)){
  if(!D.hand){if(D.kast>=D.max||D.trott>=100||D.t>STRID.tid){D.skal="slut";break}if(D.kast&&c.irr<STRID.lugn){D.skal="backar";break}}
  const r=yield*rafsa(D,v,Math.round(rnd(...STRID.omgang)));if(r<0)break;if(!r)continue;
  if(Math.random()<(STRID.stold[D.d.typ]||0)&&D.kast>=STRID.kast[D.d.typ][0]&&D.hand!=="ketchup"){D.skal="stulen";break}
  yield*backa(D,X);if(klar_(D))return;
  while(D.hand){
   malpunkt(D);D.ladd=1;c.arm="ladda";c.arm2="peka";c.twist=.5;c.lean=-.1;yield t.ladda*v()*rnd(.85,1.15);if(klar_(D))return;
   if(D.d.svar>3&&Math.random()<.12){/* fint: börjar kasta men håller igen */c.arm="kasta";c.twist=0;yield .12;c.arm="ladda";c.twist=.5;yield .28*v();if(klar_(D))return}
   c.arm="kasta";c.arm2="down";c.twist=-.45;c.lean=.3;yield .08;kasta(D);D.ladd=0;yield rnd(...t.mellan)*v();if(klar_(D))return;
   if(D.famn.length){D.hand=D.famn.shift();c.item=KAST[D.hand].hall}}
  {const t0=T;yield()=>!D.lost.some(b=>b.akt)||T-t0>1.2}if(klar_(D))return;c.twist=0;c.lean=0;c.arm="fists";c.arm2="fists";
  if(Math.random()<.6)say(c,nyRep("hets",HETS),{lv:4});yield rnd(...t.vila)*v()}}
/* ===== ROSA PANTERNS STRID (HARDCORE_NEMESIS) ===== */
/* Oregelbunden där kunden är regelbunden. Dragen väljs utan att se vad spelaren trycker på:
   rak, fint (låtsas, kastar sedan), drojt (håller kvar), dubbel (en hög boll och en snabb), kurva (skruvad), stor (senapsmassakern, en gång),
   grepp (låtsas kasta och nyper något från disken: den som redan duckat eller hoppat hinner inte slå bort handen) */
function*pantKastare(D){const c=D.c,P_=STRID.pant,X=CK[0]-18,v=()=>(1.1-.05*D.d.svar)*Math.max(.78,1-D.kast*.012);let sist="",gr=0;
 const nasta=()=>{if(D.hand)return;if(D.famn.length){D.hand=D.famn.shift();c.item=KAST[D.hand].hall}},luft=function*(m){const t0=T;yield()=>!D.lost.some(b=>b.akt)||T-t0>m},
  ladda=function*(s){malpunkt(D);D.ladd=1;c.arm="ladda";c.arm2="peka";c.twist=.5;c.lean=-.1;yield s},slapp=o=>{c.arm="kasta";c.arm2="down";c.twist=-.45;c.lean=.3;return kasta(D,o)};
 while(D.fas==="kamp"&&!klar_(D)){
  if(!D.hand){if(D.kast>=D.max||D.trott>=100||D.t>STRID.tid){D.skal="slut";break}const r=yield*rafsa(D,v,3+(Math.random()*4|0));if(r<0)break;if(!r)continue;yield*backa(D,X);if(klar_(D))return}
  const W={...P_.vikt};if(!D.famn.length)W.dubbel=0;if(D.kast<P_.grepp||gr>=P_.forsok)W.grepp=0;if(D.kast>3&&!smu().stor&&!D.massa)W.stor=4;if(sist)W[sist]*=.25;let m=G.testDrag;if(m&&!(W[m]>0)&&m!=="stor")m=null;if(!m){let r=Math.random()*Object.values(W).reduce((a,b)=>a+b,0);for(const k in W)if((r-=W[k])<=0){m=k;break}m=m||"rak"}
  if(m==="stor"&&(smu().stor||D.massa))m="rak";let sak=null;if(m==="grepp"){sak=NEM.valj(c.x-WX);if(!sak)m="fint"}sist=m;(D.drag=D.drag||[]).push(m);
  if(D.kast>1&&Math.random()<.22&&!(c.sayT>0)){/* försöker få honom att titta bort.*/say(c,nyRep("bort",BORT),{lv:3});c.look3=pick([-.9,.9]);yield .35;c.look3=0;if(klar_(D))return}
  if(m==="grepp"){gr++;yield*luft(1.2);yield*ladda(P_.ladda*v()*rnd(.9,1.2));if(klar_(D))return;c.arm="kasta";c.twist=0;yield .12;D.ladd=0;D.mp=null;if(klar_(D))return;
   /* språnget mot disken */const q=NEM.SAK[sak].X;NEM.sk(sak).st="TARGETED";c.sd=440;c.tx=WX+q;c.ty=412+28/KZ;c.arm="strack";c.arm2="down";c.lean=.45;tone(500,.2,"square",.06,900);{const t0=T;yield()=>at(c)&&T-t0>.32||T-t0>.6}const fri=NEM.sk(sak).st==="TARGETED";if(fri)NEM.sk(sak).st="AVAILABLE";if(klar_(D))return;
   if(!D.lage&&D.duck<.35){/* Roffe står kvar och slår bort handen */D.fingrar=(D.fingrar||0)+1;D.ord={t:"FINGRARNA!",d:.8};D.slag=.35;chat("blockad",2);G.shake=5;noise(.09,1500,.5);tone(140,.15,"square",.14,60);S.xp+=10;c.arm=c.arm2="shrug";c.lean=-.2;say(c,nyRep("aj",["Aj! Jag kollade bara.","Du slog mig!","Mina fingrar!"]),{lv:3});roffe(nyRep("fing",["Fingrarna.","Inte en chans.","Jag ser dig."]));yield .9;if(klar_(D))return;c.lean=0;c.item=KAST[D.hand].hall;yield*backa(D,X);if(klar_(D))return;continue}
   if(fri&&G.nem){D.famn.unshift(D.hand);D.hand=null;c.item=null;if(NEM.stjal(G.nem,sak)){D.stulen=sak;D.skal="stulen";break}nasta()}
   continue}
  if(m==="stor"){/* senapsmassakern: lång laddning, men det skvätter över allt */D.massa=1;D.famn.unshift(D.hand);D.hand=null;c.sd=320;c.tx=WX+DISK.stor[0];c.ty=412+30/KZ;c.arm="strack";c.lean=.42;{const t0=T;yield()=>at(c)||T-t0>.7}if(klar_(D))return;if(!taKast(D,"stor")){nasta();continue}say(c,nyRep("massa",["NU BLIR DET GULT!","SENAP TILL ALLA!","Den här är familjestorlek!"]),{lv:4});tone(90,.8,"sawtooth",.12,220);yield*backa(D,X);if(klar_(D))return;yield*ladda(.65);if(klar_(D))return;slapp({sprut:2.6,t:.66})}
  else if(m==="dubbel"){yield*ladda(P_.ladda*v());if(klar_(D))return;slapp({t:P_.lob});yield .1;nasta();yield*ladda(.24);if(klar_(D))return;slapp()}
  else{yield*ladda(P_.ladda*v()*rnd(.85,1.2));if(klar_(D))return;
   if(m==="fint"){c.arm="kasta";c.twist=0;yield .13;c.arm="ladda";c.twist=.5;yield rnd(.22,.5);if(klar_(D))return}else if(m==="drojt"){yield rnd(.45,.95);if(klar_(D))return}
   slapp(m==="kurva"?{kurva:pick([-1,1])*P_.kurva,t:Math.max(.46,KAST[D.hand].flyg*STRID.fart)}:{})}
  D.ladd=0;yield rnd(...P_.mellan)*v();if(klar_(D))return;c.twist=0;nasta();
  if(!D.hand){yield*luft(1.3);if(klar_(D))return;c.lean=0;c.arm=c.arm2="fists";if(Math.random()<.6)say(c,nyRep("phets",PHETS),{lv:4});yield rnd(...P_.vila)*v()}}}
/* ===== REPLIKER ===== */
const BORT=["Bakom dig!","Det brinner i grillen!","Är det där kommunen?","Din telefon ringer!","Du har något på tröjan!"],
 PHETS=["Jag har hela natten!","Du är långsam för en hund!","Vem behöver kvitto?","Stå still, din grillade gubbe!","Det här är gratis underhållning!","Jag övade på duvorna!"],
 PINTRO=[{sak:"ketchup",k:"Jag har hört att du har reflexer.",r:"Jag har hört att du har ett hem.",n:"Nej. Inte ketchupen. Inte igen."},{sak:"choklad",k:"Tycker du om lekar?",r:"Jag tycker om tystnad.",n:"Ställ ner chokladmjölken, Rosa."},{sak:"servett",k:"Vi hade ett oavslutat ärende.",r:"Vi har aldrig avslutat något ärende.",n:"Det där är mina servetter."},{sak:"brod",k:"Fin disk. Synd om det hände den något.",r:"Det händer den något varje kväll.",n:"Lägg tillbaka brödet."}],
 VARM=["Det kliar under huden.","Inte nu. Inte här.","En till. Kasta en till, så får vi se."],
 /* det sista han säger som människa: först lågt, sedan för full hals */
 SVOR=[["Nu…","NU FÅR DET FAN VARA NOG!"],["I hela jävla ansiktet.","DRA ÅT HELVETE!"],["Elva år i den här jävla vagnen.","ELVA ÅR, DIN SATANS IDIOT!"],["Jag har varit så jävla snäll ikväll.","MEN FÖR I HELVETE!"],["Du skulle ha tagit kvittot och gått.","FAN TA DIG, DIN JÄVLA KORVTJUV!"]],
 HETS=["Den här då!","Där har du din service!","Jag vill prata med chefen!","Ät din egen mat!","Jag betalar skatt!","Stå still!"],
 TRAFF={stor:["Det där var en hel dagslön i senap.","Senap. I ögat. Tack.","Det är gult överallt."],ketchup:["Det är inte blod. Tyvärr.","Rött. Fint."],korv:["Jag blev just slagen av en korv.","Den var inte ens klar."],burgare:["Där gick salladen.","65 kronor. I ansiktet."],brod:["Ett bröd. Jaha.","Det där gjorde bara ont inuti."],choklad:["Är det där… chokladmjölk?","Pucko."],annat:["Tack.","Jaha."]},
 INTRO=[{sak:"stor",k:"Vad fan är det för jävla bemötande?",r:"Det ingår i priset.",n:"Rör inte den där."},{sak:"stor",k:"Är det här någon sorts skämt?",r:"Skämtet kostar trettiofem kronor.",n:"Nej. Inte senapen."},{sak:"ketchup",k:"Du ska få se på service!",r:"Gärna. Jag har aldrig sett någon.",n:"Ställ tillbaka den. Den är öppnad."},{sak:"choklad",k:"Jag kom hit på gott humör!",r:"Det måste ha varit någon annan.",n:"Du har egen dryck med dig. Det är förbjudet."},{sak:"korv",k:"Kallar du det här för en korv?",r:"Jag kallar den ingenting. Vi är inte vänner.",n:"Du tänker inte kasta den."}];
/* ===== FÖRLOPPET ===== */
function stridSlut(){const D=G.strid;if(!D)return;if(D.hand==="ketchup"||D.famn.includes("ketchup"))stallKetchup(0,0);for(const b of[...D.lost])landat(D,b);if(D.hand&&D.hand!=="ketchup")D.c.item=null;const c=D.c;c.ry3=null;c.look3=c.lean=c.twist=c.hdx=0;c.arm=c.arm2="down";D.sikt=null;G.strid=null;document.body.classList.remove("strid");$("lk").hidden=true;$("lkB").hidden=true;renderCook();keyOld="";hud()}
function*strid(d){const c=d.vem,[lo,hi]=STRID.kast[d.typ],p=d.psy;if(P.beast>0)yield()=>!(P.beast>0);if(!P.in||!G.open||G.over||c.gone)return"avbrutet";
 const lar=d.typ===MOTE.STANDARD&&S.kap===1&&!S.film.kast1,D=G.strid={c,d,lar,fas:"intro",temp:cl((100-G.pat)*STRID.temp.start,0,40),mp:null,t:0,max:cl(Math.round(lo+((p.agg||50)-45)/26+d.svar/4+rnd(-.5,.7)),lo,hi)*(lar?STRID.lar.kast:1)|0,kast:0,traff:0,undvek:0,utr:0,tom:0,mat:0,smuts:smutsPct(),smuts0:smutsPct(),trott:0,skador:[],antal:{...STRID.ficka},famn:[],lost:[],dropp:[],lage:null,lt:0,dx:0,duck:0,pMat:0,pGr:0,skal:null,hand:null,sikt:null};
 document.body.classList.add("strid");P.goal=null;P.phone=false;P.drink=0;for(const k in K)K[k]=false;renderCook();const N=d.typ===MOTE.HARDCORE,IN=N?PINTRO:INTRO;
 /* inledningen, som ett vanligt gräl */
 const I=G.testSak&&finnsKast(D,G.testSak)&&IN.find(i=>i.sak===G.testSak)||pick(IN.filter(i=>finnsKast(D,i.sak)&&(p.a!=="full"||i.sak!=="korv")))||IN[N?2:3];G.testSak=null;D.forst=I.sak;const q=DISK[I.sak];c.ry3=Math.PI;c.sd=110;c.tx=WX+(q?cl(q[0]+4,-92,40):CK[0]-18);c.ty=412+42/KZ;c.arm=c.arm2="fists";c.mood="rasande";
 yield say(c,I.k,{lv:4})*.8;if(klar_(D))return"avbrutet";yield roffe(I.r)*.75||1.6;if(klar_(D))return"avbrutet";
 D.sikt=I.sak;c.hdx=.3;c.arm="down";P.look=.6;yield 1;roffe(I.n);yield 1.9;if(klar_(D))return"avbrutet";/* pinsam tystnad */
 c.arm=q?"strack":"ficka";c.lean=.4;yield .45;if(klar_(D))return"avbrutet";taKast(D,I.sak);D.sikt=null;c.arm="hold";c.lean=.05;c.hdx=0;P.look=0;G.shake=4;tone(90,.7,"sawtooth",.1,55);yield .45;if(klar_(D))return"avbrutet";
 D.fas="kamp";BUSS.ut("ENCOUNTER_STARTED",{id:c.id,typ:d.typ,svar:d.svar,max:D.max,forst:I.sak});$("lkB").hidden=false;chat("kombo",3);viral(6,"strid");stridHud(D);
 run((function*(){yield 1.4;if(G.strid===D)$("lkB").hidden=true})());
 /* kunden kastar tills något tar slut. Full temp bryter mitt i en rörelse */
 if(!N&&!S.film.kast1){S.film.kast1=1;toast("Kunden siktar på dig. Hoppa eller ducka när saken har lämnat handen, inte före.")}
 if(N&&!S.film.pstrid){S.film.pstrid=1;toast("Rosa fuskar. Rör dig först när saken lämnat handen: ibland vill han bara sno något från disken.")}
 for(const k=N?pantKastare(D):kastare(D);;){const s=k.next();if(s.done||D.fas==="hund")break;const v=s.value,t0=T;yield()=>D.fas==="hund"||(typeof v==="number"?T-t0>=v:v())}
 if(G.strid!==D)return"avbrutet";if(D.fas==="hund")return yield*hunden(D);if(G.strid!==D)return"avbrutet";if(!D.stulen){const t0=T;yield()=>!D.lost.some(b=>b.akt)||G.strid!==D||T-t0>3;yield .5}if(G.strid!==D)return"avbrutet";
 /* slutet */D.fas="slut";D.lage=null;D.nd=0;let ut=D.skal||"slut";const ny=D.smuts-D.smuts0;if(ut!=="stulen"){if(!D.traff&&D.kast)ut="perfekt";else if(D.traff&&ny>=STRID.katastrof)ut="senap"}
 c.arm=c.arm2="down";c.lean=.12;c.mood=undefined;
 if(N){if(ut!=="stulen"){yield .3;yield say(c,ut==="perfekt"?pick(["…Fan.","Du har övat.","Det där räknas inte. Jag är vänsterhänt."]):pick(["Så. Nu ser du ut som jag känner mig.","Tack för matchen.","Jag har slut på saker. Inte på idéer."]))*.8;roffe(ut==="perfekt"?pick(["Gå hem, Rosa.","Nästa gång: ta med egen senap."]):pick(["Försvinn.","Jag vet var du står och tittar."]));S.xp+=ut==="perfekt"?STRID.bel.perfekt*2:STRID.bel.annars;if(ut==="perfekt")viral(10,"perfekt");yield 1.3}}
 else if(ut==="stulen"){const k=D.hand;say(c,"Den här tar jag!",{lv:4});c.sd=230;c.ry3=null;c.tx=c.x-900;BUSS.ut("OBJECT_STOLEN",{id:c.id,sak:k,vem:c,typ:d.typ});yield .9;roffe("Den var ändå gammal.");yield 1.6}
 else if(ut==="perfekt"){yield .4;roffe("Ska du ha nåt mer på den?");S.xp+=STRID.bel.perfekt;viral(8,"perfekt");chat("sark",3);yield 2.2;if(G.strid!==D)return"avbrutet";yield say(c,pick(["…Nej tack.","Hur gjorde du det där?","Jag har ont i axeln."]))*.9}
 else if(ut==="backar"){yield say(c,pick(["Vad håller jag på med. Det är vardag.","Förlåt. Jag har mycket på jobbet.","Jag går hem. Säg inget till någon."]))*.9;roffe("Gå hem.");S.xp+=STRID.bel.annars;yield 1.3}
 else{yield say(c,ut==="senap"?pick(["Så. Nu är vi kvitt.","Oj. Det blev mycket."]):pick(["Har du något mer jag kan kasta?","Jag har… slut på saker.","Kan jag få tillbaka brödet?"]))*.9;roffe(ut==="senap"?"…":"Nej. Kassan är stängd för kastvaror.");S.xp+=STRID.bel.annars;yield 1.6}
 if(G.strid!==D)return"avbrutet";const mot=forlust(D);BUSS.ut("ENCOUNTER_COMPLETED",{id:c.id,typ:d.typ,ut,kast:D.kast,traff:D.traff,undvek:D.undvek,temp:Math.round(D.temp),smuts:D.smuts,skador:[...D.skador],mat:D.mat,sek:Math.round(D.t)});
 /* värmen sitter i */G.pat=Math.min(G.pat,Math.max(12,100-D.temp));const troff=D.traff;stridSlut();for(const o of G.queue)if(o.psy&&!o.gone)reta(o,"framat",ut==="perfekt"?1:.01);
 if(ut!=="stulen"&&!c.gone&&!N)run(bye(c));if(mot)toast(mot);if(N){head(ut==="stulen"?"Kaststrid var avledningsmanöver. Föremål saknas.":ut==="perfekt"?"Rosa man kastade allt. Träffade inget.":"Två män, en senap, inga vinnare.");return ut}yield .8;
 if(ut==="senap"){/* nästa kund kommer fram */if(!G.queue.length&&!G.closing&&G.time<EKO.stanger-10){run(cust(valjKund(Object.keys(TY).filter(k=>!G.actors.some(a=>a.id===k)))));const t0=T;yield()=>G.queue[0]||T-t0>3}
  const n=G.queue[0];if(n){const t0=T;yield()=>at(n)||n.gone||T-t0>14;if(!n.gone&&!G.over){say(n,"En grillad. Utan senap.");n.sett=1;yield 3.6;roffe("Det kan jag fan inte lova.");yield 2}}}
 else if(vagnFl().length>5)toast("Tryck C i vagnen för att torka rent.");
 head(pick(ut==="perfekt"?["Korvhandlare duckade för senap. Kunden gick hem."]:["Senapsincident vid korvvagn. En kavaj skadad.","Vittne: ”Flaskan roterade.”"]));if(troff)relat(c.id,-10);return ut}
/* tempen är full. Roffe står kvar där han står, svär, och blir hund först när han svurit klart. Sedan sprutar han allt han har och kunden blir kol. Ingen flyr, ingen äts */
function*hunden(D){const c=D.c,s=nyRep("svor",SVOR),bryt=()=>G.strid!==D||G.over||!!G.slutar;CK[0]=cl(roffeX(),LA.r0+4,LA.r1-18);D.dx=0;D.ladd=0;$("lkB").hidden=true;P.sayT=0;P.look=0;
 c.twist=0;c.lean=0;c.look3=0;c.arm="hold";c.arm2="down";c.tx=c.x;c.ty=c.y;c.sayT=0;tone(46,2.6,"sawtooth",.1,64);yield .7;if(bryt())return"avbrutet";
 yield say(P,s[0],{lv:2})*.8+.25;if(bryt())return"avbrutet";c.mood=undefined;c.arm=c.arm2="shrug";D.vral=1;G.shake=9;tone(75,1.2,"sawtooth",.15,150);yield say(P,s[1],{lv:5})*.85;if(bryt())return"avbrutet";
 say(c,pick(["Du, vi kan prata om det här.","Vad händer med ögonen?","Jag tar tillbaka det."]),{lv:2,d:1.3});c.ty+=16/KZ;yield .9;if(bryt())return"avbrutet";G.sedd.hund=1;BUSS.ut("ENCOUNTER_COMPLETED",{id:c.id,typ:D.d.typ,ut:"helldog",kast:D.kast,traff:D.traff,undvek:D.undvek,temp:100,smuts:D.smuts,skador:[...D.skador],mat:D.mat,sek:Math.round(D.t)});
 const mot=forlust(D);stridSlut();c.tx=c.x;c.ty=c.y;if(G.order?.c===c)G.order.done="ut";MORAL.forvandlad(c,{strid:true});P.beast=20;P.fuck=P.sad=P.glad=0;P.item=null;viral(14,"hund");const N=D.d.typ===MOTE.HARDCORE;komm(N?.4:.9);S.rep-=N?1:3;chat("sark",6);head(N?"Rosa tröja fattade eld. Bäraren sprang vidare.":"Korvgubben eldade upp en kund. Senap inblandad.");
 yield*slakt(c,1,1);MORAL.eld(c,{strid:true,dog:!N});if(N){/* Rosa brinner men klarar sig alltid, se anfall() */G.pat=Math.max(G.pat,60);if(mot)toast(mot);return"helldog"}G.pat=Math.max(G.pat,60);yield*kolna(c);if(mot)toast(mot);return"helldog"}
/* det nedsmutsade köttet slängs genom lagret, en gång */
function forlust(D){let k=0;for(let i=G.warm.length-1;i>=0;i--)if(G.warm[i].kl){slang(G.warm.splice(i,1)[0]);k++}G.slots.forEach((s,i)=>{if(s&&s.kl){slang(s);G.slots[i]=null;k++}});D.mat+=k;const L=[];if(D.mat)L.push(D.mat===1?"en matbit förstörd":D.mat+" matbitar förstörda");for(const s of D.skador)L.push(s==="grill"?"grillen är skev och går långsammare":"kortläsaren är trasig");renderCook();return L.length?"Efter striden: "+L.join(", ")+".":""}
BUSS.on("PROJECTILE_ENCOUNTER_REQUESTED",d=>{if((d.typ===MOTE.STANDARD||d.typ===MOTE.HARDCORE)&&P.in&&G.open&&!G.utanStrid)d.ta(strid(d))});
/* ===== LUCKAN STÄNGS MITT I STRIDEN ===== */
/* stangDagen() har redan räknat av och skickat hem alla. Här är bara plåten, smällen och Stefan */
function stridStang(){const D=G.strid;if(!D)return;D.fas="stangt";D.lage=null;$("lkB").hidden=true;stridHud(D);BUSS.ut("HATCH_CLOSED",{id:D.c.id,kast:D.kast,sek:Math.round(D.t)});for(const b of D.lost)if(b.akt)slapp_(D,b);
 run((function*(){yield .95;const k=D.hand&&D.hand!=="ketchup"?D.hand:null;if(k){D.hand=null;D.c.item=null}const f=k?FNR[KAST[k].farg]:null;G.shake=11;D.skak=1;noise(.5,240,.7);tone(95,.6,"square",.14,50);if(k){smu().skr.push([k,rnd(-60,20)|0,1.4,34,1]);if(f!=null)for(let i=0;i<7;i++)klick(rnd(-44,10),rnd(105,165),6.6,4,i?rnd(4,10):24,f)}
  yield 1;stridSlut();const s=G.actors.find(a=>a.id==="stefan")||act("stefan",WX-250,446,{sd:120});s.tx=WX-120;yield .7;say(s,"Är det stängt eller?")})())}
/* ===== STÄDA ===== */
const kanStada=()=>P.in&&!G.strid&&!P.lock&&!G.ask&&!G.gral&&!G.combo&&!G.kok&&!G.lag&&!G.slakt&&!(G.hell>0)&&!G.slutar&&!P.stad&&(vagnFl().length>0||smu().skr.some(s=>s[3]<=5));
function stada(){if(!kanStada())return;P.stad=STRID.stada.sek;P.lock=true;P.goal=null;pact("tend",STRID.stada.sek);noise(.3,1800,.15);if(Math.random()<.5)roffe(pick(["Senap. Fogarna är fulla av senap.","Det här står inte i arbetsbeskrivningen.","Jag borde ha blivit präst."]))}
function stadTick(dt){if(!(P.stad>0))return;const s=smu(),n0=P.stad;P.stad-=dt;if((P.stad*3|0)!==(n0*3|0))noise(.16,2000,.12);/* fläckarna försvinner efter hand */const V=vagnFl(),kvar=Math.ceil(V.length*cl(P.stad/n0,0,1));for(let i=kvar;i<V.length;i++)s.fl.splice(s.fl.indexOf(V[i]),1);
 if(P.stad<=0||!P.in||G.slutar){P.stad=0;if(!G.slutar)P.lock=false;s.valt=0;s.fl=s.fl.filter(f=>f[3]===0&&f[1]<5);s.skr=s.skr.filter(k=>k[3]>5);G.time+=STRID.stada.min;BUSS.ut("WORKSTATION_CLEANED",{min:STRID.stada.min});toast("Rent. Nästan.");renderCook()}}
/* det som är kvar vid stängning kostar, en gång */
function stadkostnad(){const s=S.dag&&S.dag.smuts;if(!s)return;const k=STRID.kostnad;bokfor("reparationer",-(Math.min(k.max,vagnFl().length*k.flack)+(s.stor?k.stor:0)+(s.grill?k.grill:0)+(s.terminal?k.terminal:0)))}
/* ===== VARJE BILDRUTA ===== */
let stK=false;function luckTick(dt){stadTick(dt);{const k=kanStada();if(k!==stK){stK=k;if(P.in)renderCook()}}const D=G.strid;if(!D){/* kunder ser röran */const c=G.queue[0];if(c&&c.psy&&!c.sett&&at(c)&&!G.ask&&!G.gral&&smutsPct()>=22){c.sett=1;reta(c,"smuts");if(!(c.sayT>0)&&!G.hold)say(c,nyRep("smuts",["Är det där… senap?","Har det hänt något här?","Ska disken se ut så?","Jag rör ingenting."]))}return}
 /* han ställer sig så att hoppen syns: menyskylten skymmer högra änden */if(D.fas==="intro"){const m=cl(CK[0],...LA.sm),r=m-CK[0];CK[0]+=Math.sign(r)*Math.min(Math.abs(r),dt*70)}
 G.pat=Math.max(G.pat,6);if(D.fas==="kamp"||D.fas==="slut"||D.fas==="hund"){D.t+=dt;rorelse(D,dt)}if(D.ladd&&D.fas==="kamp")sikta(D);const n=Math.max(1,Math.ceil(dt/.016));for(let i=0;i<n;i++){for(const b of[...D.lost])if(D.lost.includes(b))flygSteg(D,b,dt/n);droppTick(D,dt/n)}
 D.puls=Math.max(0,(D.puls||0)-dt*2);if(D.slag>0)D.slag-=dt;if(D.skak>0)D.skak-=dt*2;if(D.ord&&(D.ord.d-=dt)<0)D.ord=null;const c=D.c;if(c.sud>0){c.sud-=dt;c.shake=Math.sin(T*30)*.12}else c.shake=0;
 /* ingen går mellan kastaren och luckan */for(const o of G.actors)if(o!==c&&!o.gone){const X=o.x-WX,Z=Z0(o.y);if(X>-175&&X<160&&Z>0&&Z<190)o.x+=(X<-5?-1:1)*dt*260}
 for(const o of G.queue)if(at(o)&&!o.gone){o.arm=o.item==="phone"?"phone":D.lost.some(b=>b.akt)?"brow":"cross";o.look3=0}
 stridHud(D)}
/* ===== GRÄNSSNITT ===== */
let lkOld="";
function stridHud(D){const v=D.fas==="kamp"||D.fas==="slut";$("lk").hidden=!v;if(!v)return;$("lkO").textContent=D.ord?D.ord.t:"";const t=Math.round(D.temp),h=[["a","A","Vänster"],["s","S","Ducka"],["d","D","Höger"],["f","F","Håll: stäng luckan"]];
 $("lk").classList.toggle("het",t>=STRID.temp.varm);$("lkT").style.width=t+"%";$("lkG").textContent=37+Math.round(t*.63)+"°";const s=D.lage+D.dir;if(s===lkOld&&$("lkK").children.length)return;lkOld=s;
 const L=$("lkK");if(!L.children.length)L.replaceChildren(...h.map(x=>{const b=document.createElement("button");b.innerHTML=`<kbd>${x[1]}</kbd><span>${x[2]}</span>`;b.onpointerdown=ev=>{ev.preventDefault();if(x[0]==="f")fNer();else if(G.strid)stridNer(G.strid,x[0])};b.onpointerup=b.onpointerleave=()=>{if(x[0]==="f")fUpp();else if(G.strid)stridUpp(G.strid,x[0])};return b}));
 h.forEach((x,i)=>L.children[i].classList.toggle("pa",D.lage==="undan"&&x[0]===(D.dir<0?"a":"d")||D.lage==="duck"&&x[0]==="s"))}