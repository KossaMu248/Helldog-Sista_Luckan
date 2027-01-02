/* ===== KYRKBYN: byn nedanför kyrkan, efter ägarens bild =====
   Hör ihop med Kyrkbacken (kyrkbacken.js): samma väg fortsätter västerut, nerför backen och över bäcken. Alla mått här är räknade från KYB.X, x är alltid under noll i byn.
   Man kommer hit från kyrkan, eller på stigen från skogen vid gården när man har sett den från jakttornet (tornet.js).
   Här finns marken, husen, stängslen, träden och var man får gå. Utseendet: bygfx.js. Djuren: djur.js och bydjur.js. Det man gör och folket: byliv.js. Beskrivs i CHURCH_HILL.md */
const BY=(()=>{
 const B={x0:-3420,xo:-60,zn:-960,zs:925,niv:-64,
  /* husen: mitt, bredd (x), djup (z), vridning, vägghöjd, takets höjd och åt vilket håll nocken går. fot är grunden */
  hus:{
   skola:{x:-860,z:-335,w:268,d:270,ry:.04,h:126,t:98,nock:"z",fot:12},
   handel:{x:-1290,z:-322,w:290,d:250,ry:-.03,h:166,t:96,nock:"z",fot:14},
   gard1:{x:-1850,z:-368,w:310,d:180,ry:.05,h:148,t:88,nock:"x",fot:14},
   gard2:{x:-2245,z:-398,w:288,d:174,ry:-.06,h:138,t:84,nock:"x",fot:14},
   gard3:{x:-2622,z:-432,w:270,d:168,ry:.1,h:130,t:82,nock:"x",fot:14},
   loge:{x:-2945,z:112,w:270,d:230,ry:.12,h:146,t:112,nock:"z",fot:10},
   ladugard:{x:-3218,z:424,w:186,d:400,ry:.05,h:100,t:82,nock:"z",fot:26},
   bod:{x:-2556,z:400,w:150,d:106,ry:-.12,h:76,t:50,nock:"x",fot:8},
   torp1:{x:-1300,z:578,w:266,d:158,ry:-.05,h:90,t:78,nock:"x",fot:12},
   torp2:{x:-838,z:604,w:178,d:192,ry:.08,h:96,t:82,nock:"z",fot:12},
   dass:{x:-1580,z:600,w:56,d:52,ry:.1,h:76,t:28,nock:"x",fot:6},
   salu:{x:-292,z:566,w:214,d:148,ry:.14,h:86,t:74,nock:"x",fot:12},
   prast:{x:-296,z:-478,w:236,d:166,ry:-.04,h:174,t:82,nock:"x",fot:14},
   kulle1:{x:-1910,z:-858,w:186,d:128,ry:.1,h:94,t:68,nock:"x",fot:12},
   kulle2:{x:-1530,z:-868,w:258,d:128,ry:-.07,h:90,t:64,nock:"x",fot:12},
   kulle3:{x:-2168,z:-884,w:98,d:84,ry:.12,h:68,t:42,nock:"x",fot:8},
   plat:{x:-1800,z:-640,w:166,d:108,ry:.1,h:70,t:38,nock:"x",fot:8}},
  /* vägarna: punkter och bredd. Den första är byvägen som fortsätter upp till kyrkan */
  vag:[[[[3300,52],[2500,52],[1200,52],[300,52],[0,52],[-300,50],[-600,52],[-900,42],[-1250,30],[-1600,48],[-1950,68],[-2300,108],[-2580,212],[-2720,320]],118],
   [[[-1545,30],[-1580,-190],[-1640,-420],[-1690,-560],[-1770,-730],[-1910,-775],[-2100,-792],[-2260,-790]],70],
   [[[-1170,40],[-1240,170],[-1330,320],[-1480,428],[-1700,470],[-1880,420],[-1960,250],[-1990,90]],78]],
  /* smala stigar: till dörrar, trädgårdar och ut ur byn */
  stig:[[[-1700,470],[-1722,600],[-1704,780],[-1690,960],[-1700,1180]],[[-1850,60],[-1846,-120],[-1848,-262]],[[-2250,90],[-2240,-80],[-2238,-296]],[[-2560,200],[-2600,-60],[-2612,-332]],[[-1290,36],[-1290,-180]],[[-868,42],[-866,-186]],
   [[-1330,320],[-1420,520],[-1430,690],[-1300,690]],[[-900,46],[-960,300],[-985,470],[-960,740],[-840,730]],[[-960,740],[-740,734],[-600,720],[-440,700],[-300,668]],[[-300,50],[-330,-200],[-300,-380]],
   [[240,-30],[240,-200]],[[770,-20],[770,-190]],[[2040,-20],[2040,-700]],[[1690,-468],[2400,-468]],[[1690,-722],[2380,-722]],[[2820,-20],[2820,-200]]],
  /* gårdsplaner av grus: mitt och halvaxlar */
  plan:[[-2860,410,230,170],[-1290,-120,190,74],[-1560,250,86,60],[-860,-120,150,60]],
  brunn:[-1560,250],pall:[-1815,292],flagga:[-676,-118],klocka:[-1048,-128],bank:[-1462,206],tvatt:[[-1120,742],[-962,742]],appel:[-1062,566],kubb:[-1366,222],slip:[-2792,236],/* sitserna: bänken vid brunnen, Signes och Roffes stolar (från bordets mitt: x, z, vridning), kuskbocken (framåt från kärrans mitt, Oskar åt vänster, Roffe åt höger, höjd, ryggstöd) */sitsB:24,ryggB:7,stolS:[44,-8,-1.35],stolR:[-60,10,1.45],KS:{x:39,o:19,r:20,y:47.6,b:7},/* stammarna på de lösa granarna (z) */los:[-14,14,40,66,92,118],syren:[-2010,-196],
  /* hässjorna: mitt, längd och vridning */hassja:[[-2240,592,170,.22],[-2060,706,170,.3],[-2330,768,150,.12]],
  hovagn:[-2842,452,.35],/* grönsakslandet */land:{x0:-1480,x1:-1160,z0:742,z1:882},
  /* hagen: korna */hage:{x0:-3370,x1:-2520,z0:690,z1:905},stan:[-2690,560],
  /* skylten där byn tar slut, på vägen mot kyrkan */utskylt:[-1150,128],bro:{z:52,b:62,l:98},span:{z:722,b:20,l:84},torn_:null,
  sten:[[-2455,876,44],[-2400,892,30],[-2512,902,24],[-3300,-120,40],[-1010,-560,36],[-960,-600,26],[-470,300,30],[-700,300,22],[-2020,560,24]]};
 /* bäcken: mitten på djupet z. Rinner från skogen i norr, under byvägen, förbi torpet och ut i söder */
 B.back=z=>-600+44*Math.sin(z/240+.5);
 /* --- marken --- */
 const H_=B.hus;
 const grund=(x,z)=>{if(x>-60)return 0;let y=B.niv*sm(-60,-470,x);y+=104*sm(-540,-880,z)*sm(-520,-1040,x);y-=16*sm(560,920,z)*sm(-460,-560,x);return y};
 for(const k in H_){const h=H_[k];h.k=k;h.y=grund(h.x,h.z+h.d*.3);h.c=Math.cos(h.ry);h.s=Math.sin(h.ry)}
 const PAD=Object.values(H_).filter(h=>Math.abs(grund(h.x-h.w/2,h.z-h.d/2)-grund(h.x+h.w/2,h.z+h.d/2))>1.5||h.k==="prast");
 /* höjden utan bron. Under hus på sluttningen är marken plan */
 const mark=(x,z)=>{if(x>-60)return 0;let y=grund(x,z);for(const h of PAD){const X=x-h.x,Z=z-h.z;if(Math.abs(X)>h.w+90||Math.abs(Z)>h.d+110)continue;const a=X*h.c-Z*h.s,b=X*h.s+Z*h.c,d=Math.hypot(Math.max(0,Math.abs(a)-h.w/2-14),Math.max(0,Math.abs(b)-h.d/2-20));if(d<80)y+=(h.y-y)*(1-sm(0,80,d))}
  const d=Math.abs(x-B.back(z));if(d<84)y-=34*(1-sm(30,84,d));return y};
 const paBro=(x,z,r=0)=>{const b=B.bro,s=B.span,u=B.back(z);return Math.abs(z-b.z)<b.b-r&&Math.abs(x-B.back(b.z))<b.l+30?1:Math.abs(z-s.z)<s.b-r+4&&Math.abs(x-B.back(s.z))<s.l+30?2:0};
 const dack=(x,k)=>{const o=k===1?B.bro:B.span,u=(x-B.back(o.z))/o.l;return B.niv+(k===1?4:-3)+(k===1?12:15)*Math.cos(cl(u,-1,1)*1.45)};
 B.mark=mark;B.dack=dack;B.H=(x,z)=>{if(x>-60)return 0;const k=paBro(x,z);if(!k)return mark(x,z);return Math.max(mark(x,z),dack(x,k))};
 /* --- stängslen: sort, punkter och öppningar [från, till] mätt längs linjen --- */
 B.staket=[["spjal",[[-2030,-196],[-2030,-92],[-1668,-84],[-1668,-262]],[[276,340]]],["spjal",[[-2420,-232],[-2420,-66],[-2080,-70],[-2080,-240]],[[318,376]]],["spjal",[[-2790,-262],[-2790,-40],[-2466,-30],[-2462,-250]],[[370,428]]],
  ["spjal",[[-1060,-96],[-930,-94]],[]],["spjal",[[-800,-92],[-640,-90],[-640,-300]],[]],
  ["spjal",[[-1140,900],[-1140,700]],[[108,150]]],["spjal",[[-1500,900],[-1140,900]],[]],["spjal",[[-1010,860],[-700,850],[-698,770]],[]],
  ["gars",[[-3395,640],[-3390,905],[-2520,912]],[]],["gars",[[-3080,668],[-2520,690],[-2520,912]],[[130,196]]],["gars",[[-2480,905],[-1762,930]],[]],["gars",[[-1628,930],[-700,918]],[]],["gars",[[-500,912],[-90,900]],[]],
  ["gars",[[-1500,-190],[-1590,-470],[-1660,-640]],[]],["gars",[[-1560,-740],[-1310,-770]],[]],["gars",[[-60,-222],[-66,-420],[-90,-640]],[]],["gars",[[-2700,-640],[-2290,-672]],[]],["gars",[[-3390,-330],[-3080,-150]],[]],
  ["mur",[[-1640,540],[-1652,720],[-1640,905]],[]],["mur",[[-60,246],[-70,460],[-90,900]],[]],["mur",[[-2456,470],[-2440,560]],[]],["mur",[[-560,-250],[-420,-330]],[]]];
 const SEG=[];for(const[s,P_,O]of B.staket){let l=0;for(let i=1;i<P_.length;i++){const[a,b]=P_[i-1],[c,d]=P_[i],L=Math.hypot(c-a,d-b);let u=0;const hal=O.filter(o=>o[1]>l&&o[0]<l+L).map(o=>[Math.max(0,o[0]-l),Math.min(L,o[1]-l)]).sort((p,q)=>p[0]-q[0]);for(const o of[...hal,[L,L]]){if(o[0]-u>4)SEG.push([a+(c-a)*u/L,b+(d-b)*u/L,a+(c-a)*o[0]/L,b+(d-b)*o[0]/L,s==="mur"?11:4,s]);u=o[1]}l+=L}}B.seg=SEG;
 const tillSeg=(x,z,s)=>{const dx=s[2]-s[0],dz=s[3]-s[1],t=cl(((x-s[0])*dx+(z-s[1])*dz)/(dx*dx+dz*dz),0,1);return Math.hypot(x-s[0]-dx*t,z-s[1]-dz*t)};
 B.tillVag=(x,z)=>{let m=1e9;const g=(P_,b)=>{for(let i=1;i<P_.length;i++){const d=tillSeg(x,z,[...P_[i-1],...P_[i]])-b;if(d<m)m=d}};for(const[P_,b]of B.vag)g(P_,b/2);for(const P_ of B.stig)g(P_,20);for(const p of B.plan){const d=(Math.hypot((x-p[0])/p[2],(z-p[1])/p[3])-1)*Math.min(p[2],p[3]);if(d<m)m=d}return m};
 B.iHus=(x,z,r=0)=>{for(const k in H_){const h=H_[k],X=x-h.x,Z=z-h.z,a=X*h.c-Z*h.s,b=X*h.s+Z*h.c;if(Math.abs(a)<h.w/2+r&&Math.abs(b)<h.d/2+r)return k}return null};
 /* --- träden: x, z, sort, stamradie, höjd. l lövträd, b björk, a äppelträd, g gran, u ung gran, t tall. Fast slump --- */
 B.tr=(()=>{const q=sr(1866),L=[],fri=(x,z,r)=>L.every(t=>Math.hypot(t[0]-x,t[1]-z)>r+(t[2]==="l"||t[2]==="a"?26:0)),ut=(x,z,m)=>B.tillVag(x,z)>m&&!B.iHus(x,z,m*.7)&&!SEG.some(s=>tillSeg(x,z,s)<14)&&Math.abs(x-B.back(z))>70,
   lagg=(x,z,s,R,h)=>L.push([x,z,s,R,h]);
  /* de stora, på bestämda platser: som på bilden */
  for(const[x,z,s,h]of[[-3330,560,"b",470],[-2090,-262,"a",190],[-1650,-300,"l",250],[-2440,-330,"l",270],[-2800,-330,"l",300],[-1062,566,"a",236],[-1470,-250,"l",240],[-1090,-420,"l",300],[-660,-330,"l",260],[-1100,-226,"l",170],[-520,-300,"l",280],[-3080,-260,"l",310],[-2300,330,"a",170],[-2660,120,"l",210],[-2430,560,"a",150],[-2700,650,"a",130],[-470,430,"l",230],[-150,-330,"l",250],[-420,180,"b",330],[-150,360,"b",350],[-3390,240,"b",380],[-3150,-60,"b",400],[-1930,300,"a",140],[-560,-520,"l",290],[-1250,-560,"l",310],[-930,-640,"l",330],[-1190,-700,"b",420],[-2050,-640,"l",230]])lagg(x,z,s,7+h*.03,h);
  /* äppelgården på kullen */for(const[x,z]of[[-2330,-730],[-2440,-712],[-2560,-706],[-2665,-716],[-2350,-846],[-2462,-838],[-2575,-834],[-2690,-838]])lagg(x+q()*20-10,z+q()*16-8,"a",9,140+q()*40);
  /* syrener och buskträd längs husen sköts i bygfx.js. Skogen runt om: tätast i norr och väster */
  for(let i=0;i<2600&&L.length<430;i++){const n=q()<.62,x=n?-4250+q()*4160:-4300+q()*900,z=n?-960-q()*620:-1500+q()*2500;if(!n&&x>B.x0-14&&z>B.zn-10)continue;if(n&&x>-120&&z>-1000)continue;if(Math.abs(x-B.back(z))<66||!fri(x,z,54))continue;const s=q(),t=s<.56?"g":s<.72?"t":s<.86?"b":"l",h=t==="t"?430+q()*130:t==="g"?300+q()*230:t==="b"?330+q()*130:240+q()*110;lagg(x,z,t,(t==="t"?11:8)+q()*4,h)}
  /* framför byn, mot kameran: bara lågt, så att inget skymmer */for(let i=0;i<900;i++){const x=-3700+q()*3600,z=965+q()*330;if(z<990&&Math.abs(x+1694)<60||B.tillVag(x,z)<24||Math.abs(x-B.back(z))<60||!fri(x,z,62))continue;lagg(x,z,"u",4,54+q()*70)}
  for(let i=0;i<500&&i<500;i++){const x=-3400+q()*3300,z=-930+q()*1700;if(q()<.6&&z>-420||!ut(x,z,60)||!fri(x,z,150)||z>0||iRuta([B.land.x0-30,B.land.x1+30,B.land.z0-30,B.land.z1+30],x,z))continue;const s=q();lagg(x,z,s<.4?"l":s<.7?"b":s<.85?"g":"u",7+q()*3,s<.4?200+q()*90:s<.7?300+q()*100:s<.85?220+q()*120:60+q()*50)}
  return L})();
 /* --- hinder. [x, z, halva bredden, halva djupet, vridning] --- */
 const HI=B.H_=[];for(const k in H_){const h=H_[k];HI.push([h.x,h.z,h.w/2+3,h.d/2+3,h.ry])}
 const hu=B.vid=(k,a,b)=>{/* en punkt i husets egna mått till byns */const h=H_[k];return[h.x+a*h.c+b*h.s,h.z-a*h.s+b*h.c]},hh=(k,a,b,w,d)=>{const p=hu(k,a,b);HI.push([p[0],p[1],w,d,H_[k].ry])};
 HI.push([...B.kubb,13,13],[B.kubb[0],B.kubb[1]-34,36,13],[...B.slip,21,13],[...B.brunn,30,30],[...B.pall,34,14],[...B.flagga,5,5],[...B.klocka,14,10],[B.bank[0],B.bank[1],44,12]);for(const[x,z,l,r]of B.hassja)HI.push([x,z,l/2+4,18,r]);
 {const[x,z,r]=B.hovagn;HI.push([x,z,66,32,r],[x+128*Math.cos(r),z-128*Math.sin(r),52,18,r])}
 for(const s of B.sten)HI.push([s[0],s[1],s[2]*.9,s[2]*.62]);for(const p of B.tvatt)HI.push([...p,4,4]);
 /* farstukvistar, lådor, tunnor och bänkar intill husen */
 hh("gard1",6,116,46,26);hh("gard2",-10,110,40,23);hh("gard3",20,104,36,20);hh("handel",-104,142,38,16);hh("handel",104,142,38,16);hh("loge",-104,128,26,12);hh("bod",0,70,30,12);hh("torp1",-70,96,22,9);hh("prast",10,100,34,18);hh("ladugard",106,-120,12,40);
 HI.push([-1940,-190,72,34]);/* bersån */
 /* träden som står där man går */const TN=new Map();for(const t of B.tr){if(t[0]<B.x0-60||t[1]<B.zn-60||t[1]>B.zs+80)continue;const i=Math.floor(t[0]/160),j=Math.floor(t[1]/160);for(let a=i-1;a<=i+1;a++)for(let b=j-1;b<=j+1;b++){const k=a+"|"+b;if(!TN.has(k))TN.set(k,[]);TN.get(k).push(t)}}
 B.trad=(x,z,r=15)=>{const L=TN.get(Math.floor(x/160)+"|"+Math.floor(z/160));if(L)for(const t of L)if(Math.hypot(t[0]-x,t[1]-z)<t[3]*.8+r*.8)return true;return false};
 const HN=new Map();B.nyttHinder=()=>{HN.clear();for(const h of HI){const R_=Math.hypot(h[2],h[3])+40;for(let a=Math.floor((h[0]-R_)/200);a<=Math.floor((h[0]+R_)/200);a++)for(let b=Math.floor((h[1]-R_)/200);b<=Math.floor((h[1]+R_)/200);b++){const k=a+"|"+b;if(!HN.has(k))HN.set(k,[]);HN.get(k).push(h)}}};B.nyttHinder();
 B.hinder=(x,z,r=15)=>{const L=HN.get(Math.floor(x/200)+"|"+Math.floor(z/200));if(L)for(const h of L){const X=x-h[0],Z=z-h[1];if(h[4]){const c=Math.cos(h[4]),s=Math.sin(h[4]);if(Math.abs(X*c-Z*s)<h[2]+r&&Math.abs(X*s+Z*c)<h[3]+r)return h}else if(Math.abs(X)<h[2]+r&&Math.abs(Z)<h[3]+r)return h}return null};
 /* får man gå här. djur: korna får vara i hagen utan att gå genom grinden */
 B.fri=(x,z,r=15,djur=0)=>{if(x<B.x0+r||z<B.zn+r||z>B.zs+26-r&&!(Math.abs(x+1694)<46-r&&z<B.zs+60))return false;if(x>B.xo-r&&(z<-222+r||z>229))return false;
  const b=Math.abs(x-B.back(z));if(b<52+r*.4){const k=paBro(x,z,r);if(!k)return false}for(const s of SEG)if(Math.abs(s[0]+s[2]-2*x)<Math.abs(s[2]-s[0])+2*(s[4]+r)&&tillSeg(x,z,s)<s[4]+r)return false;return!B.hinder(x,z,r)&&!B.trad(x,z,r)};
 B.sma=(x,z,a,b,ry)=>{HI.push([x,z,a,b,ry]);B.nyttHinder()};
 /* ===== STORLEKEN =====
    Husen är byggda för att man går omkring i dem, och är små bredvid en bil. I färden i slut A (G.final.byS, sätts i fard.js) är hela byn SK gånger så stor: hus, väg, träd och backar. Folk, bil och skylten är som vanligt.
    Den växer från kyrkan (xo, 52), så att vägen dit hänger ihop. H och fri räknar om själva. kx och kz ger var en plats i byn hamnar. las är 1 medan byn byggs och ritas: då gäller byns egna mått */
 B.SK=1.75;B.las=1;Object.defineProperty(B,"sk",{get:()=>!B.las&&G&&G.final&&G.final.byS?B.SK:1});
 B.kx=x=>x>B.xo?x:B.xo+(x-B.xo)*B.sk;B.ix=x=>x>B.xo?x:B.xo+(x-B.xo)/B.sk;B.kz=z=>52+(z-52)*B.sk;B.iz=z=>52+(z-52)/B.sk;
 {const H0=B.H,F0=B.fri;B.H=(x,z)=>{const s=B.sk;return s===1||x>B.xo?H0(x,z):s*H0(B.ix(x),B.iz(z))};B.fri=(x,z,r=15,d)=>{const s=B.sk;return s===1||x>B.xo?F0(x,z,r,d):F0(B.ix(x),B.iz(z),r/s,d)}}
 /* landskapen långt österut i slut A (storby.js) har egna backar */{const H1=B.H;B.H=(x,z)=>x>40000&&typeof SLV!=="undefined"?SLV.iX(x+KYB.X)?SLV.H(x+KYB.X,z):0:H1(x,z)}
 return B})();
/* ===== GRANARNA MELLAN KYRKAN OCH BYN =====
   Den som kommer med bussen ser bara skog, tills Roffe har hittat byn på stigen och dragit undan granarna från byns håll (S.by.oppen). Bandet står alltid kvar vid sidan av vägen.
   band: rad av granar som alltid finns. fyll: skogen som syns i stället för byn medan den är okänd. bandZ är öppningen */
BY.bandX=-62;BY.bandZ=[0,104];BY.band=(()=>{const u=sr(626),L=[];for(let r=0;r<3;r++)for(let z=-1000;z<960;z+=54){const x=BY.bandX+(r-1)*36+(u()-.5)*14,Z=z+r*18+(u()-.5)*16;if(Z>-34&&Z<150||L.some(t=>Math.hypot(t[0]-x,t[1]-Z)<40))continue;/* söder om vägen är de låga, annars syns den inte */L.push([x,Z,Z>100&&Z<900?(Z<420?70:46)+u()*60:230+u()*170])}return L})();
BY.fyll=(()=>{const u=sr(627),L=[];for(let i=0;i<5000&&L.length<330;i++){const x=-122-u()*1050,z=-1350+u()*2500;if(L.some(t=>Math.hypot(t[0]-x,t[1]-z)<62))continue;L.push([x,z,230+u()*210])}return L})();
const byOppen=()=>!!(S.by&&S.by.oppen)||/* finalen i slut A kör igenom byn */!!(G&&G.final&&G.final.finalt),/* byn är okänd för den som står vid kyrkan */byDold=()=>!byOppen()&&!skogS();
/* är Roffe i byn, alltså väster om kyrkan */
KYB.dorr.handel=BY.vid("handel",0,118);
/* huset vid bäcken inne (byhus.js): bordet, den första stolen (och var den står vid fönstret), Roffes stol, spisen, sängen, kammardörren i västra väggen, fönstret i norra. sh och sb är sitsens höjd och ryggstödet */
const HUSM={bord:[50,-150],stol:[120,-150],stolF:[122,-262],stolR:[46,-200],spis:[-24,-282],sang:[-142,-222],kam:-70,fon:[122,-286],sh:26,sb:9};
BY.salu=[-402,694];/* skylten framför huset */BY.sma(...BY.salu,48,7);KYB.dorr.hus=BY.vid("salu",-8,104);KYB.HR.hus=[[HUSM.bord[0],HUSM.bord[1],44,27],[HUSM.stol[0],HUSM.stol[1],13,13],[...HUSM.stolF,13,13],[...HUSM.stolR,13,12],[HUSM.spis[0],HUSM.spis[1]-4,44,34],[...HUSM.sang,52,82],[44,-304,18,12],[178,-60,18,40]];
const iBy=()=>iKB()&&!iKBin()&&P.x-WX-KYB.X<BY.xo;
/* kartan över hela området: byn, bäcken, kyrkan, kyrkogården och sjukhuset. Ritas av map3() i ui.js, i världens mått. ljus är gravarna som har ett ljus i kväll */
function byKarta(c){byKarta_(c);if(byDold()){/* från kyrkan: bara skog västerut */c.fillStyle="#1c2a20";c.fillRect(KYB.X-4600,-2000,4540,3900);c.fillStyle="#1f3a2a";for(const t of[...BY.fyll,...BY.band]){c.beginPath();c.arc(KYB.X+t[0],t[1],36,0,7);c.fill()}}}
function byKarta_(c){const x=KYB.X,rad=(P_,w,k)=>{c.strokeStyle=k;c.lineWidth=w;c.lineCap=c.lineJoin="round";c.beginPath();P_.forEach(p=>c.lineTo(x+p[0],p[1]));c.stroke()},lada=(f,a,b,w,d,r=0,ram=1)=>{c.save();c.translate(x+a,b);c.rotate(-r);c.fillStyle=f;c.fillRect(-w/2,-d/2,w,d);if(ram){c.strokeStyle="#0c131b";c.lineWidth=5;c.strokeRect(-w/2,-d/2,w,d)}c.restore()},prick=(f,a,b,r)=>{c.fillStyle=f;c.beginPath();c.arc(x+a,b,r,0,7);c.fill()};
 c.fillStyle="#1c2a20";c.fillRect(x-4600,-2000,8800,3900);c.fillStyle="#2e3b27";c.fillRect(x+BY.x0,BY.zn,BY.xo-BY.x0,BY.zs-BY.zn);c.fillStyle="#263226";c.fillRect(x-60,-880,3360,1120);c.fillStyle="#1f3a2a";for(const t of BY.tr)if(t[0]<BY.x0-20||t[1]<BY.zn-20||t[1]>BY.zs+50)if(t[2]!=="u"){c.beginPath();c.arc(x+t[0],t[1],36,0,7);c.fill()}
 /* fälten */c.fillStyle="#55522c";c.beginPath();c.ellipse(x-2110,700,330,180,0,0,7);c.fill();c.fillStyle="#3f4a2a";c.fillRect(x+BY.hage.x0,BY.hage.z0-30,BY.hage.x1-BY.hage.x0,BY.hage.z1-BY.hage.z0+30);c.fillStyle="#4a3a28";c.fillRect(x+BY.land.x0,BY.land.z0,BY.land.x1-BY.land.x0,BY.land.z1-BY.land.z0);
 {const L=[];for(let z=-1700;z<=1500;z+=60)L.push([BY.back(z),z]);rad(L,58,"#24485a")}
 for(const p of BY.plan){c.fillStyle="#5a5140";c.beginPath();c.ellipse(x+p[0],p[1],p[2],p[3],0,0,7);c.fill()}for(const P_ of BY.stig.slice(1))rad(P_,30,"#4c4636");for(const[P_,b]of BY.vag)rad(P_,b,"#5a5140");
 /* stigen till gården, när man vet vart den går */if(S.by&&S.by.stig||skogS()){c.setLineDash([40,40]);rad([...BY.stig[0],[-1700,1700]],34,"#c9b98a");c.setLineDash([])}else rad(BY.stig[0],30,"#4c4636");
 for(const o of[BY.bro,BY.span])lada("#8a7d62",BY.back(o.z),o.z,o.l*2,o.b*2,0,0);c.fillStyle="#6a5f4a";for(const s of BY.seg){c.strokeStyle=s[5]==="mur"?"#77756a":"#6a5a48";c.lineWidth=s[5]==="mur"?14:7;c.beginPath();c.moveTo(x+s[0],s[1]);c.lineTo(x+s[2],s[3]);c.stroke()}
 for(const k in BY.hus){const h=BY.hus[k];lada(k==="handel"?"#b3924a":k==="prast"?"#a34a36":k==="ladugard"||k==="loge"?"#74281e":"#8a3226",h.x,h.z,h.w,h.d,h.ry)}
 prick("#8a867a",...BY.brunn,26);prick("#1c3240",...BY.brunn,14);
 /* kyrkan, kyrkogården och de andra husen */{const g=KYB.gard;c.fillStyle="#30402c";c.fillRect(x+g[0],g[2],g[1]-g[0],g[3]-g[2]);rad([[2040,-20],[2040,-700]],66,"#5a5140");rad([[1690,-468],[2400,-468]],52,"#5a5140");rad([[1690,-722],[2380,-722]],52,"#5a5140");c.strokeStyle="#8a867a";c.lineWidth=14;c.lineCap="butt";c.beginPath();c.moveTo(x+KYB.grind[0],g[3]);c.lineTo(x+g[0],g[3]);c.lineTo(x+g[0],g[2]);c.lineTo(x+g[1],g[2]);c.lineTo(x+g[1],g[3]);c.lineTo(x+KYB.grind[1],g[3]);c.stroke();const L=S.by&&S.by.ljusD===S.night?S.by.ljus:[];for(const q of GRAVAR){c.fillStyle=L.includes(q.i)?"#ffd58a":"#9a9484";c.fillRect(x+q.x-14,q.z-7,28,14)}for(const q of[KYB.gosta,KYB.pihl,KYB.lutar,KYB.rut]){c.fillStyle="#b9b2a0";c.fillRect(x+q[0]-14,q[1]-7,28,14)}c.fillStyle="#17120e";c.fillRect(x+KYB.oppen[0]-28,KYB.oppen[1]-54,56,108)}
 for(const[a,b]of[[240,-236],[770,-222],[2820,-236]])rad([[a,b],[a,0]],60,"#5a5140");for(const[k,f]of[["hem","#7a2a20"],["kyrka","#8f8b7c"],["sjuk","#66706b"]]){const h=KYB[k];lada(f,(h[0]+h[1])/2,(h[2]+h[3])/2,h[1]-h[0],h[3]-h[2])}{const h=KYB.kyrka,m=(h[0]+h[1])/2,n=(h[2]+h[3])/2;c.fillStyle="#c9c4b4";c.fillRect(x+m-14,n-120,28,240);c.fillRect(x+m-70,n-60,140,28)}
 c.fillStyle="#24487a";c.fillRect(x+KYB.hall[0]-40,KYB.hall[1]+16,80,34);
 /* det som lever */for(const k of BYDJ.kor)prick("#d8cdb6",k.x,k.z,17);if(BYDJ.V&&iDag())lada("#7d5f3e",BYDJ.V.x,BYDJ.V.z,54,54,0,0);
 /* dörrarna man kan gå in genom */c.fillStyle="#d5a33f";for(const k of["hem","kyrka","sjuk","handel",...(S.hus&&S.hus.brutit?["hus"]:[])]){const d=KYB.dorr[k];c.fillRect(x+d[0]-22,d[1]-12,44,44)}}
