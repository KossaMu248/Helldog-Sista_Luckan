/* ===== BYNS DJUR: kropparna och hur de rör sig =====
   DJURG(K) ger bygg(sort,o) och pose(modell,h). Formerna kommer ur djur.js. Vad djuren gör bestäms i bydjur.js.
   h: v farten, ph stegen, bet 0-1 huvudet i marken, look åt vilket håll, ligg 0-1, skak, fladd (vingar), pick (näbben i marken) */
function DJURG(K_){const{mk,ms,tm,parts,yta,G3}=K_,G=()=>new THREE.Group(),PI=Math.PI,pals=yta(null),fargad={},ton=c=>fargad[c]||(fargad[c]=(()=>{const m=yta(null);m.color.set(c);return m})());
 const LED={hast:{h:[0,33,13],hu:[0,13.6,9.2],s:[0,34.4,-18.4],f:[4,27,10.4,-11.8,.2],b:[4,28.4,-11.6,-10.8,-1.6],H:27},ko:{h:[0,27.4,14],hu:[0,2.6,9.8],s:[0,32.6,-18],f:[4.5,21,11.2,-8.4,.3],b:[4.7,22.2,-12.8,-8.2,-1.4],H:21}};
 function bygg(k,o={}){const sp=DJ[k],R=parts(sp),g=G(),bod=G(),m={g,bod,k,typ:sp.djur,sp,o,ben:[]};g.add(bod);g.scale.setScalar(sp.sk*(o.s||1));
  if(sp.djur==="hast"||sp.djur==="ko"){const L=LED[sp.djur],hast=sp.djur==="hast",i=o.spegel?1:0,v=q=>Array.isArray(q)?q[i]:q,mt=pals;mk(v(R.torso),mt,bod);const h=m.h=G();h.position.set(...L.h);bod.add(h);mk(v(R.hals),mt,h);const hu=m.hu=G();hu.position.set(...L.hu);h.add(hu);mk(v(R.head),mt,hu);const s=m.s=G();s.position.set(...L.s);bod.add(s);mk(R.svans,mt,s);
   for(let j=0;j<4;j++){const s_=j%2?1:-1,fr=j<2,P=fr?L.f:L.b,Q=fr?R.fram:R.bak,a=G(),b=G();a.position.set(s_*P[0],P[1],P[2]);bod.add(a);mk(Q[0],mt,a,0,0,0,s_<0&&!fr?1:1,1,1);b.position.set(0,P[3],P[4]);a.add(b);mk(Q[1],mt,b);m.ben.push({a,b,s:s_,fr})}
   if(hast)selar(m,o);else if(o.klocka){/* skällkon har klockan */const t=ms(new THREE.TorusGeometry(5.3,.5,6,20),tm("#4a3222"),h,0,.6,3);t.rotation.set(PI/2-.7,0,0);t.scale.set(1,1.15,1);ms(G3.TAP,tm("#9a7a3a",40),h,0,-6.6,5.4,1.6,3.2,1.3)}
   if(!hast)ms(G3.BOX,tm("#b98a2c"),hu,7.2,.4,.2,1.5,1.7,.3)}
  else{const tu=sp.djur==="tupp",f=o.farg?ton(o.farg):pals;mk(R.torso,f,bod);const h=m.h=G();h.position.set(0,tu?11.2:8.6,tu?3.6:2.8);bod.add(h);mk(R.hals,f,h);mk(R.kam,pals,h).castShadow=false;m.v=[-1,1].map((s,j)=>{const w=G();w.position.set(s*(tu?3.6:3.2),tu?10.2:8.2,tu?.6:.8);bod.add(w);mk(R.vinge[j],f,w);return w});if(tu){const s=m.s=G();s.position.set(0,11.6,-4.4);bod.add(s);mk(R.svans,pals,s)}for(const s of[-1,1]){const a=G();a.position.set(s*(tu?1.7:1.4),tu?5:4.2,.2);bod.add(a);mk(R.ben,pals,a).castShadow=false;m.ben.push({a,s})}}
  return m}
 /* grimma, bogträ, ryggrem, tömmar: läder med mässing */
 function selar(m,o){const L=tm("#2c1c14",20),B=tm("#a8863c",60),{h,hu}=m,bod=m.sele=G();m.bod.add(bod);const r=(p,x,y,z,R,t,rx,ry=0,sx=1,sy=1)=>{const q=ms(new THREE.TorusGeometry(R,t,6,22),L,p,x,y,z);q.rotation.set(rx,ry,0);q.scale.set(sx,sy,1);return q};
  /* grimman */r(hu,0,-4.6,8,3.3,.32,.5,0,.95,1);r(hu,0,-.4,1.6,4.3,.32,.18,0,.96,1);for(const k of[-1,1]){const b=ms(G3.BOX,L,hu,k*3.2,-2.6,4.8,.4,.7,8.4);b.rotation.x=.5;ms(G3.SPH,B,hu,k*3.4,-4.7,8,.7)}
  if(o.lat)return;/* bogträt runt halsen */const c=r(bod,0,31.4,12.4,8.2,1.25,.62,0,.9,1.28);c.renderOrder=0;ms(G3.SPH,B,bod,0,41.6,8.4,1);for(const k of[-1,1])ms(G3.SPH,B,bod,k*7.2,29,15.4,1);
  /* ryggrem, svansrem, skaklarnas fäste */r(bod,0,28,3,9.6,.75,0,0,.84,.98);r(bod,0,28.6,-9,9.2,.5,0,0,.86,.94);const b=ms(G3.BOX,L,bod,0,37.8,-2,1,.6,24);b.rotation.x=.02;ms(G3.BOX,tm("#5a2c22"),bod,0,38.2,3,5.4,1,4);for(const k of[-1,1])ms(G3.BOX,L,bod,k*8,26.6,4,.7,1.3,26)}
 const mj=u=>{u=cl(u,0,1);return u*u*(3-2*u)};
 function pose(m,h,dt){const t=T+(m.o.fas||0),v=h.v||0,g=v>6,ph=h.ph||0,an=Math.sin(t*1.7)*.12;
  if(m.typ==="hast"||m.typ==="ko"){const hast=m.typ==="hast",L=LED[m.typ],be=mj(h.bet||0),l=mj(h.ligg||0),am=g?Math.min(.52,.24+v*.0022):0,ls=hast?0:1;
   m.bod.position.set(0,an+(g?Math.abs(Math.sin(ph))*(v>150?1.4:.35):0)-l*(L.H-(hast?9.6:9)),0);m.bod.rotation.set((g&&v>150?Math.sin(ph*2)*.04:0),0,l*.12+Math.sin(ph)*(g?.012:0));
   /* halsen och huvudet: betar, idisslar, tittar, nickar i steget */const lo=(h.look??Math.sin(t*.31)*.22+Math.sin(t*.83)*.08)*(1-be*.7),ni=(g?Math.sin(ph*2)*.045:0)+(h.nick||0);
   if(hast){m.h.rotation.set(be*2.08+ni+(v>150?.32:0)+l*.1,lo*.55,0);m.hu.rotation.set(-be*1.3+(1-be)*(.1+Math.sin(t*.9)*.03)-ni*.6-(v>150?.2:0)+(h.mat>0?Math.sin(t*9)*.06:0),lo*.6,0)}
   else{m.h.rotation.set(be*1.02+ni-l*.18-.1*(1-be),lo*.6,0);m.hu.rotation.set(be*.36+(1-be)*.06-ni*.5+(h.rop>0?-.5*Math.sin(Math.min(1,h.rop)*PI):0),lo*.7,(!g&&be<.5?Math.sin(t*3.4)*.045:0))}
   m.s.rotation.set((hast?.22:.12)-(v>150?.7:0),Math.sin(t*(hast?1.9:1.4))*(Math.sin(t*.37)>.2?.42:.07),0);
   for(const b of m.ben){/* fyrtakt: vänster bak, vänster fram, höger bak, höger fram */const fa=ph+(b.fr?1.57:0)+(b.s>0?PI:0),sv=Math.sin(fa)*am,bo=Math.max(0,Math.cos(fa))*am*1.5,vi=!g&&!l&&hast&&!b.fr&&b.s>0?.18*sm(.2,.6,Math.sin(t*.11)):0;if(b.fr){b.a.rotation.set(-sv-l*.5,0,l*b.s*.1);b.b.rotation.set(bo+l*2.2,0,0)}else{b.a.rotation.set(-sv-l*1.2-vi*.6,0,b.s*l*.42);b.b.rotation.set(bo*.8+l*1.7+vi*1.6,0,0)}}
   return}
  /* höns: korta ryck med huvudet, kroppen framåt när de pickar */const p=mj(h.pick||0),fl=h.fladd>0?1:0,s=m.typ==="tupp",gal=h.gal>0?Math.sin(Math.min(1,h.gal*.7)*PI):0;m.bod.position.set(0,(g?Math.abs(Math.sin(ph))*.5:0)+(h.lyft||0)/m.sp.sk-(h.ligg||0)*3.2,0);m.bod.rotation.set(p*.62-gal*.34+(g?.06:0),0,g?Math.sin(ph)*.07:0);
  m.h.rotation.set(p*1.15-gal*.3+Math.sin(ph*2)*(g?.2:0)+(h.radd?-.1:0),(h.look??(Math.floor(t*1.3)%3-1)*.5)*(1-p),0);m.h.position.z=(s?3.6:2.8)+(g?Math.sin(ph*2)*.7:0);m.v.forEach((w,j)=>{const k=j?1:-1;w.rotation.set(0,0,k*(fl?.7+Math.sin(T*38+j)*.8:gal*.5))});if(m.s)m.s.rotation.set(Math.sin(t*2)*.03-p*.2,0,Math.sin(ph)*.06);for(const b of m.ben)b.a.rotation.x=g?Math.sin(ph+(b.s>0?PI:0))*.8:-m.bod.rotation.x}
 return{bygg,pose,ton}}
