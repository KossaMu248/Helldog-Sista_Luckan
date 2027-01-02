/* ===== RAGGARNA: bilen, hur de beställer, och Roffes ögon =====
   Mona kör, Conny sitter bredvid och Tompa i baksätet. Figurerna står i lantform.js, det de säger i lantfolk.js (LKUND och LGARD), bilen är gjord i Blender (raggarbilmodell.js, verktyg/blender/raggarbil.py).
   I stan: när KVAL väljer en av dem rullar bilen in från öster, parkerar till höger om vagnen och alla tre kliver ur. Den som är hungrig går till luckan och sedan tillbaka till bilen. Ofta vill en till ha. När de är klara backar de ut samma väg: bilen hittar bara backen när de har ätit.
   På gården: bilen står vid vägen hela natten, med dem bredvid. På dagen är de inte där.
   Bilen är ett hinder (i, nara) precis som polisbilen, men den kör aldrig på någon: den stannar och tutar. */
const RAGM={L:172,B:59,HJ:[[-106,47],[98,46]],FIL:104,
 /* i stan ute på gatan mellan garaget och kajen: Bennys trädäck (UTE), garageporten och polisbilens körfält är fria */stad:{X:900,Z:262},/* på gården nära stängslet: Rosas gömmor ligger på båda sidor */skog:{X:-985,Z:-78},
 /* var de står, räknat från bilens mitt. Nosen pekar åt -X */
 pl:{mona:[-112,80],conny:[-34,86],tompa:[46,80]},
 sits:[["mona",-4,20],["conny",-2,-19],["tompa",60,3]],
 fart:250,back:120,stanna:[55,100]/* så länge står de minst kvar i stan, i sekunder */,fler:.6/* chansen att en till vill ha */};
const RAGG=(()=>{const K3=["mona","conny","tompa"],NAMN={lMona:"mona",lConny:"conny",lTompa:"tompa"},ID={mona:"lMona",conny:"lConny",tompa:"lTompa"},sp=k=>SP[k];
 let B=null,nyckel="",tolkad=-1;const UT=74;
 const ar=id=>!!NAMN[id],klara=()=>!!R3&&K3.every(k=>R3.har(sp(k))),pl=()=>iSkog()?RAGM.skog:RAGM.stad;
 /* får de komma till vagnen nu? I stan när som helst de får plats, på gården bara på natten när bilen står där */
 const far=()=>iSkog()?!!B&&B.st==="star":klara()&&!(B&&(B.st==="ut"||B.st==="in_"));
 const ny=(st,X)=>({st,X,Z:RAGM.FIL,ry:0,v:0,t:0,vant:0,hjul:0,kund:{},vill:[],ata:{},klar:0,L:RAGM.L,B:RAGM.B});
 /* vägen: rakt i körfältet, sedan in mot kanten. Samma väg ut, baklänges */
 const vag=X=>{const p=pl(),u=cl((X-p.X-20)/330,0,1),z=u*u*(3-2*u);return[p.Z+(RAGM.FIL-p.Z)*z,X>p.X+20&&X<p.X+350?Math.atan((RAGM.FIL-p.Z)*6*u*(1-u)/330):0]};
 const lagg=()=>{const[z,v]=vag(B.X);B.Z=z;B.ry=-v};
 const vid=k=>{const[x,z]=RAGM.pl[k];for(let r=0;r<90;r+=12)for(let i=0;i<(r?10:1);i++){const X=B.X+x+Math.cos(i*.63)*r,Z=B.Z+z+Math.abs(Math.sin(i*.63))*r;if(NEM.fri(X,Z,13))return[X,Z]}return[B.X+x,B.Z+z]};
 const bort=a=>{const i=G.actors.indexOf(a);if(i>=0)G.actors.splice(i,1);a.gone=true};
 /* ställ någon vid bilen. Kommer han från luckan går han dit med maten i handen */
 function stall(k,x,y,fran){const[X,Z]=vid(k),D=LGARD[k],a=LANT.nu[k]=Object.assign(act(k,x??WX+X,y??412+Z/KZ,{amb:true,sd:88}),{X,Zl:Z,ry3:null,lant:1,pavag:1,arm:"down",arm2:"down"});a.tx=WX+X;a.ty=412+Z/KZ;if(fran){/* runt de andra, inte mellan dem och bilen */a.via=1;a.ty=412+(Z+UT)/KZ;a.item=fran.item;a.arm=fran.arm||"hold";B.ata[k]=T+rnd(14,22)}a.pt=T;return a}
 function ur(){for(const k of K3)if(!LANT.nu[k]&&!B.kund[k]){const[x]=RAGM.pl[k];stall(k,WX+B.X+x*.35,412+(B.Z+RAGM.B+14)/KZ)}B.ute=1;dorr();setTimeout(dorr,260)}
 const hor=()=>cl(1-Math.abs(B.X-(P.x-WX))/1500,0,1)*(P.in?.7:1),dorr=()=>{if(B)noise(.09,210,.3*hor())},
  motor=()=>{const v=hor();if(v<.05)return;tone(47+B.v*.12,.5,"sawtooth",.045*v,42+B.v*.1);noise(.45,150,.07*v);if(Math.random()<.1)noise(.07,520,.4*v)},tuta=()=>{const v=hor();for(const[t,d]of[[0,.16],[.24,.5]])for(const f of[349,440])tone(f,d,"square",.035*v,undefined,t)};
 /* står någon i vägen? sg är åt vilket håll bilen rör sig */
 const ivag=sg=>{const s=(x,z)=>{const d=(x-B.X)*sg;return d>0&&d<RAGM.L+75&&Math.abs(z-(Math.abs(x-B.X)>RAGM.L?vag(x)[0]:B.Z))<RAGM.B+17};if(G.bil&&Math.abs(G.bil.X-B.X)<RAGM.L+BILM[0]+90&&Math.abs(G.bil.Z-B.Z)<RAGM.B+BILM[1]+6&&(G.bil.X-B.X)*sg>0)return true;/* Roffe: 2, då väntar den hur länge som helst */return!P.in&&s(P.x-WX,Z0(P.y))?2:G.actors.some(a=>!a.gone&&!a.dold&&!a.pos3&&s(a.x-WX,Z0(a.y)))};
 function kor(dt,mal,sg,max){const kvar=(mal-B.X)*sg,iv=ivag(sg),stopp=iv===2||iv&&B.vant<9,v=stopp?0:Math.min(max,Math.max(14,kvar*1.1));B.v+=(v-B.v)*Math.min(1,dt*(stopp?7:2.2));if(stopp&&B.v<12){const f=B.vant;B.vant+=dt;if(f<1.2&&B.vant>=1.2||(f/6|0)!==(B.vant/6|0))tuta()}else if(!iv)B.vant=0;/* de som står i vägen går undan när det tutar */if(iv&&iv!==2&&B.vant>1.2)for(const a of G.actors)if(!a.gone&&!a.dold&&!a.pos3&&!a.ragg&&!G.queue.includes(a)&&Math.abs(a.x-WX-B.X)<RAGM.L+90&&Math.abs(Z0(a.y)-B.Z)<RAGM.B+20){a.ty=412+(B.Z+(Z0(a.y)>=B.Z?1:-1)*(RAGM.B+34))/KZ;a.tx=a.x}const s=Math.min(Math.max(0,kvar),B.v*dt)*sg;B.X+=s;B.hjul-=s/20;lagg();if((B.lj=(B.lj||0)-dt)<0){B.lj=.42;motor()}return(mal-B.X)*sg<2}
 const start=()=>oX(1250,2050),folkV=()=>K3.filter(k=>LANT.nu[k]);
 /* ny natt, ny plats eller nytt spel: den gamla bilen är borta */const koll=()=>{const n=[S.night,S.omr,S.pass].join();if(G!==koll.G||S.dag!==koll.D||nyckel!==n){koll.G=G;koll.D=S.dag;nyckel=n;B=null;for(const k of K3)delete LANT.nu[k]}};
 function tick(dt){koll();
  if(G.final||G.over||mode==="meny"){if(B&&G.final){for(const k of folkV())bort(LANT.nu[k]),delete LANT.nu[k];B=null}return}
  for(const k of K3){const a=LANT.nu[k];if(a&&(!G.actors.includes(a)||a.gone))delete LANT.nu[k]}
  if(!B){/* gården: bilen står redan där när natten börjar */if(iSkog()&&!iDag()&&klara()&&!iKBx(P.x-WX)){B=ny("star",RAGM.skog.X);B.Z=RAGM.skog.Z;B.hem=1;ur();for(const k of K3){const a=LANT.nu[k];a.x=a.tx;a.y=a.ty}}else return}
  B.t+=dt;
  if(B.st==="in"){if(kor(dt,pl().X,-1,RAGM.fart)){B.st="star";B.t=0;B.v=0;B.stann=rnd(...RAGM.stanna);noise(.5,90,.2*hor());ur();B.vill=K3.filter(k=>k!==B.forst&&Math.random()<RAGM.fler&&!KVAL.idag(ID[k])&&!(S.ban[ID[k]]>=S.night))}return}
  if(B.st==="ut"){if(B.X>start()+RAGM.L&&B.X>P.x-WX+1150||kor(dt,99999,1,RAGM.back)){B=null}return}
  for(const k of K3){const a=LANT.nu[k],D=LGARD[k];if(!a)continue;if(a.pavag===2)continue;/* på väg till luckan, se tillVagn */if(a.pavag){if(a.via){if(Math.hypot(a.x-a.tx,(a.y-a.ty)*KZ)<44||T-a.pt>20){a.via=0;a.pt=T;a.ty=412+a.Zl/KZ}continue}if(at(a)||T-a.pt>26||B.st==="in_"&&Math.hypot(a.x-a.tx,(a.y-a.ty)*KZ)<36){a.pavag=0;if(B.st==="in_"){bort(a);delete LANT.nu[k];dorr()}}continue}
   if(a.lan)continue;if(!(P.beast>0)){a.tx=a.x;a.ty=a.y}if(B.ata[k]&&T>B.ata[k]){B.ata[k]=0;a.item=null}if(!B.ata[k]){a.arm=D.arm;a.arm2=D.arm2;if(D.item)a.item=D.item}
   const d=Math.hypot(P.x-a.x,(P.y-a.y)*KZ);a.ry3=d<170&&!P.in?cl(Math.atan2(P.x-a.x,(P.y-a.y)*KZ),-1.9,1.9):D.ry+Math.sin(T*.25+a.X)*.15;a.look=d<170&&!P.in?.3:0}
  mote();
  if(B.st==="in_"){/* alla sitter i: nu åker de */if(!folkV().length){B.st="ut";B.t=0;B.v=0;tone(60,1.1,"sawtooth",.06*hor(),38);noise(1,120,.1*hor())}return}
  if(B.hem)return;
  const upp=K3.some(k=>B.kund[k]&&!B.kund[k].gone);/* en till vill ha */if(!upp&&B.vill.length&&B.t>6&&G.open&&!G.closing&&G.queue.length<3&&!G.hold&&!G.bil){const k=B.vill.shift();if(LANT.nu[k])run(cust(ID[k]));return}
  if(!upp&&!B.vill.length&&!Object.values(B.ata).some(v=>v>T)&&B.t>B.stann&&!G.bil&&!G.ask||G.closing&&!upp||B.t>400&&!upp)for(const k of(B.st="in_",folkV())){const a=LANT.nu[k];a.pavag=1;a.pt=T-14;a.ry3=null;a.item=null;a.arm=a.arm2="down";a.tx=WX+B.X+RAGM.pl[k][0]*.35;a.ty=412+(B.Z+RAGM.B+15)/KZ}}
 /* KVAL har valt en av dem: ger figuren som ska till luckan, 0 om den får gå dit själv, -1 om det inte blir något */
 function*tillVagn(id){koll();const k=NAMN[id];if(!B){if(iSkog()||G.final||!klara())return-1;const t0=T;yield()=>!G.bil||T-t0>40;if(B||G.bil)return-1;B=ny("in",start());B.forst=k;lagg();motor()}const b=B,t0=T;yield()=>B!==b||B.st!=="in"&&LANT.nu[k]&&!LANT.nu[k].pavag||B.st==="ut"||B.st==="in_"||T-t0>90;const a=LANT.nu[k];if(B!==b||B.st!=="star"||!a||G.over||G.closing)return-1;
  /* först rakt ut på gatan, så att han inte fastnar bakom de andra */a.pavag=2;a.ry3=null;a.item=null;a.arm=a.arm2="down";a.tx=a.x-24;a.ty=412+(a.Zl+UT)/KZ;const t1=T;yield()=>a.gone||Math.hypot(a.x-a.tx,(a.y-a.ty)*KZ)<20||T-t1>5;if(a.gone||B!==b||!G.actors.includes(a))return-1;
  const c=nyPsy(act(id,a.x,a.y));bort(a);delete LANT.nu[k];b.kund[k]=c;c.ragg=k;return c}
 /* färdig vid luckan, nöjd eller inte: tillbaka till bilen */
 function efter(c){const k=c.ragg;if(!k)return false;if(!B||B.st==="ut"||B.kund[k]!==c||G.over)return false;delete B.kund[k];const x=c.x,y=c.y;kill(c);stall(k,x,y,c.fick?c:null);return true}
 /* ===== SPRÅKET ===== raggarballe med svängdörr är gammal raggarslang för korv med bröd. Navkapseln är vår egen */
 const TAL=["","En","Två","Tre"],slang=o=>{const n=o.n||1,f=n>1,s=o.s.map(k=>SN[k]).join(" och ");return`${TAL[n]} ${o.k==="korv"?(f?"raggarballar":"raggarballe")+(o.bread?(f?" med svängdörrar":" med svängdörr"):(f?" utan svängdörrar":" utan svängdörr")):(f?"navkapslar":"navkapsel")+(o.bread?" med däck":" utan däck")}${s?(o.bread?" och ":", men med ")+s:f?", torra":", torr"}`};
 const antal=id=>{if(!NAMN[id])return 1;const u=Math.random();return u<.42?2:u<.54?3:1};
 /* Roffe översätter: alltid första gången på kvällen, sedan ibland. Lappen visar bilder som vanligt */
 function*tolk(c,O){if(tolkad===S.night&&Math.random()<.5)return;tolkad=S.night;const t0=T;yield()=>!(c.sayT>0)||T-t0>6;yield .3;if(c.gone||!P.in||P.say&&P.sayT>0)return;const n=O.n||1,v=O.k==="korv"?(n>1?"korvar":"korv"):"hamburgare",b=O.bread?" med bröd":" utan bröd";roffe(pick([`${TAL[n]} ${v}${b}. På svenska.`,`${TAL[n]} ${v}${b}, alltså.`,`Han menar ${TAL[n].toLowerCase()} ${v}${b}.`.replace("Han",NAMN[c.id]==="mona"?"Hon":"Han")]))}
 /* ===== FÖRSTA MÖTET MED MONA ===== en gång per spel. Ögonen far ut som i gamla tecknade filmer */
 function mote(){if(S.flagg.mona||mode!=="spel"||FILM||G.ask||P.lock||G.hold||G.gral||G.combo||G.kok||G.strid||G.slakt||G.lag||G.nem||P.beast>0||P.dold)return;const a=LANT.nu.mona||B.kund.mona;if(!a||a.gone||a.pavag&&T-a.pt<1.2)return;const d=Math.hypot(P.x-a.x,(P.y-a.y)*KZ);/* först när de verkligen möts: hon står vid luckan, eller Roffe går fram till henne. Förr kom den mitt i serveringen medan hon stod borta vid bilen */if(P.in?!(G.queue[0]===a&&at(a)&&!G.order&&!G.tray):d>105)return;S.flagg.mona=1;
  /* ögonen (popogon.js): samma förlopp i tre bilder. pop är tiden i förloppet, ljuden ligger efter samma klocka */const pr=(o,fr,d)=>({w:"roffe",bg:"gata",mood:"popp",pop:t=>fr+t+.001,d,gor(){popLjud(fr,d)},...o});
  film([{w:"mona",z:112,dy:-24,bg:"gata",ry:.3,arm:"lock",arm2:"hips",kurv:1.25,mood:"flort",vand:-.2,hdx:.05,vink:[1.55,1.95],push:2.8,t:"Hej, korven.",d:2.7},pr({z:56,dy:-1,cx:9,ry:.56,push:1.5},0,1.7),pr({z:72,dy:-3,cx:2,ry:.08,fov:54,el:.12,push:2.6},1.7,1.55),pr({z:56,dy:-1,cx:9,ry:.56,push:.3},3.25,1.72),{w:"mona",z:62,dy:-5,bg:"gata",ry:.16,arm:"lock",arm2:"hips",kurv:1.25,mood:"flort",vand:-.1,hdx:.06,vink:[1.6,2.1],push:2,t:"Du tappade något.",d:2.7},{w:"roffe",z:50,dy:-3,bg:"gata",ry:.25,mood:"irr",t:"Jag vet. De brukar komma tillbaka.",d:2.9}],()=>{P.glad=3})}
 return{ar,far,tick,tillVagn,efter,slang,antal,tolk,bil:()=>B,i:(X,Z,r)=>!!B&&Math.abs(X-B.X)<RAGM.L+r&&Math.abs(Z-B.Z)<RAGM.B+r,
  /* den bil man ska väja för: polisens om den är nära, annars raggarnas */nara:(X,p)=>p&&(!B||Math.abs(X-p.X)<=Math.abs(X-B.X))?p:B&&Math.abs(X-B.X)<520?B:p,
  /* proven och testmenyn */prov:{in:()=>{B=ny("in",start());B.forst="mona";lagg()},B:()=>B}}})();
/* hur långt ute ögonen är: 0 inne, 1 ute. De far ut med en fjäder, dallrar, och smäller tillbaka */
/* ljuden till ögonen: [när i förloppet, ljud]. fr är var bilden börjar, d hur lång den är */
const POPLJ=[[.3,()=>tone(320,.16,"sine",.07,240)],[.55,()=>{tone(150,.3,"sawtooth",.09,720);tone(300,.5,"triangle",.1,900)}],[.62,()=>{noise(.07,500,.3);tone(95,.16,"square",.08,60)}],...[0,1,2,3].map(i=>[.78+i*.17,()=>tone(520-i*60,.15,"triangle",.07-i*.013,360-i*30)]),[.8,()=>tone(700,.4,"sine",.05,180)],...Array.from({length:5},(_,i)=>[[1.06+i*.56,()=>tone(64,.13,"sine",.26,44)],[1.23+i*.56,()=>tone(56,.12,"sine",.2,40)]]).flat(),[2,()=>tone(260,.3,"sine",.05,330)],[3.7,()=>{noise(.16,1900,.14);tone(900,.2,"sawtooth",.05,240)}],[3.88,()=>{tone(700,.07,"triangle",.16,130);noise(.05,1500,.3)}],[3.93,()=>{tone(640,.07,"triangle",.16,120);noise(.05,1300,.3)}],[4.1,()=>{noise(.05,2600,.34);tone(150,.09,"square",.1,70)}],[4.32,()=>tone(420,.07,"triangle",.08,300)],[4.41,()=>tone(360,.07,"triangle",.07,260)]];
const popLjud=(fr,d)=>{for(const[t,f]of POPLJ)if(t>=fr&&t<fr+d){const v=(t-fr)*1000;v<20?f():setTimeout(()=>{if(FILM)f()},v)}};
/* ===== BILDEN AV BILEN ===== */
function RAGGARBILG({sc,mk,mat,tex,FF,strT,smT,BW,FN,q,kupFolk}){const g=new THREE.Group(),del=BLMOD(RAGDEL),PI=Math.PI,F=new Map(),hj=[],lager=o=>{o.layers.set(1);o.castShadow=o.receiveShadow=false;return o};mk(del("kaross"),FF,g);for(const[x,z]of RAGM.HJ)for(const k of[-1,1]){const y=new THREE.Group();y.position.set(x,20,k*z);if(k<0)y.rotation.y=PI;g.add(y);const h=mk(del("hjul"),FF,y);hj.push([h,k])}
 /* rutan, skyltarna och texten på rutans kant */const yta=(p,m)=>{const e=new THREE.BufferGeometry();e.setAttribute("position",new THREE.Float32BufferAttribute([0,1,2,0,2,3].flatMap(i=>p[i]),3));e.setAttribute("uv",new THREE.Float32BufferAttribute([0,0,1,0,1,1,0,0,1,1,0,1],2));e.computeVertexNormals();return mk(e,m,g)};
 const gT=tex(64,64,3,c=>{c.clearRect(0,0,64,64);c.fillStyle="#9fc6d01e";c.fillRect(0,0,64,64);c.fillStyle="#e8f6f830";for(const[x,b]of[[16,9],[31,3.2]]){c.beginPath();c.moveTo(x+14,0);c.lineTo(x+14+b,0);c.lineTo(x-12+b,64);c.lineTo(x-12,64);c.fill()}});lager(yta([[-45,67,42],[-45,67,-42],[-31,92,-37],[-31,92,37]],new THREE.MeshBasicMaterial({map:gT,transparent:true,depthWrite:false,side:2}))).renderOrder=3;
 const sk=(w,h,f)=>mat({map:tex(w,h,6,f)}),pM=sk(46,12,c=>{c.fillStyle="#d8d3c0";c.fillRect(0,0,46,12);c.fillStyle="#14161a";c.font=`700 10px ${FN}`;c.textAlign="center";c.textBaseline="middle";c.fillText("KAM 450",23,6.6,42);c.strokeStyle="#0008";c.strokeRect(.4,.4,45.2,11.2)}),pl=(m,x,y,z,w,h,ry,rx=0)=>{const o=mk(new THREE.PlaneGeometry(w,h),m,g,x,y,z);o.rotation.set(rx,ry,0);o.castShadow=false;return o};pl(pM,172.5,46,0,34,9,PI/2);pl(pM,-181.4,22,0,34,9,-PI/2);
 pl(sk(70,13,c=>{c.fillStyle="#e6d9b4";c.fillRect(0,0,70,13);c.strokeStyle="#7d2018";c.lineWidth=1.2;c.strokeRect(1,1,68,11);c.fillStyle="#7d2018";c.font=`400 9px ${BW}`;c.textAlign="center";c.textBaseline="middle";c.fillText("SIST BETALAR",35,7,62)}),171.9,58.5,0,52,9.6,PI/2);
 const sken=(x,y,z,f,st)=>{const s=lager(new THREE.Sprite(new THREE.SpriteMaterial({map:strT,color:f,transparent:true,depthWrite:false,opacity:.6,blending:THREE.AdditiveBlending})));s.position.set(x,y,z);s.scale.set(st,st,1);g.add(s);return s},fram=[-1,1].flatMap(k=>[sken(-178,52,k*43,"#ffd9a0",46),sken(-178,52,k*28,"#ffd9a0",40)]),bak=[-1,1].map(k=>sken(177,76,k*51,"#ff3a22",30)),vit=[-1,1].map(k=>sken(177,40,k*40,"#fff6e0",46));
 const kon=lager(mk(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:smT,color:"#ffdf9a",transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,opacity:.45}),g,-300,1.6,0,290,180,1));kon.rotation.x=-PI/2;
 const rok=Array.from({length:6},()=>{const s=lager(new THREE.Sprite(new THREE.SpriteMaterial({map:smT,color:"#8f8d86",transparent:true,depthWrite:false})));sc.add(s);return s});sc.add(g);
 return{g,rita(B){g.visible=true;const gar=B.st!=="star"||false,v=Math.min(1,B.v/90),sk_=RM?0:B.st==="star"?0:1,y=markH(B.X,B.Z);g.position.set(B.X,y+Math.abs(Math.sin(B.X*.06))*.9*v*sk_+Math.sin(T*23)*.16*sk_,B.Z);g.rotation.set(Math.sin(T*17)*.0022*sk_,B.ry,Math.sin(B.X*.03)*.005*v*sk_);for(const[h,k]of hj)h.rotation.z=-B.hjul*k;
   const pa=B.st!=="star";for(const s of fram)s.visible=pa;kon.visible=pa&&B.st!=="in_";for(const s of bak)s.visible=pa&&(B.st!=="in"||B.v<60);for(const s of vit)s.visible=B.st==="ut";
   /* de som sitter i */const inne=[];for(const[k,x,z]of RAGM.sits)if((B.st==="in"||B.st==="ut")&&!(B.st==="ut"&&G.actors.some(a=>!a.gone&&a.sp===SP[k])))inne.push([k,x,k==="tompa"?30:20,z,.74,{arm:k==="mona"?"styre":k==="tompa"?"cheer":"knappt",arm2:k==="mona"?"styre":"knappt",vila:1,item:null}]);kupFolk(F,g,1,inne.map(([k,x,y,z,s,o])=>[k,x,z,y,s,o]));
   rok.forEach((s,i)=>{const u=(T*.75+i/6)%1;s.visible=pa&&!RM;if(!s.visible)return;s.position.set(B.X+176+u*40,y+14+u*36,B.Z+(i%2?30:-30));s.scale.setScalar(10+u*36);s.material.opacity=.32*(1-u)});if(!pa)for(const s of rok)s.visible=false}}}
