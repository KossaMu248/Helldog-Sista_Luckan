/* ===== BYNS DJUR: hästen, korna, hönsen och tuppen =====
   Formen och pälsens färger. Körs i byggtrådarna som beaglarna, så filen får inte röra sidan. Hur de rör sig och vad de gör ligger i bydjur.js.
   Mått: z framåt, y upp, marken är y 0. sk är skalan i världen: hästen är 116 i manken, korna 104, en höna 30. De kan aldrig skadas */
const DJ={hast:{djur:"hast",n:"hästen",sk:3.05,f:"#5e3a26",man:"#1f1410"},ko1:{djur:"ko",n:"kon",sk:3.05,m:0,f:"#6b3724"},ko2:{djur:"ko",n:"kon",sk:3,m:1,f:"#5a2c1d"},hona:{djur:"hona",n:"hönan",sk:2.5},tupp:{djur:"tupp",n:"tuppen",sk:2.7}};
function djurParts(sp){const R={},T_=c=>hx3(c),BR=T_(sp.f||"#7a5a3a"),str=(x,y,z)=>.9+n3(x*1.7,y*.7,z*.8)*.2;
 if(sp.djur==="hast"){const MO=mulc(BR,.42),MAN=T_(sp.man),VIT=T_("#cfc6b2"),HOV=T_("#2b231d"),kort=(x,y,z,c)=>mulc(c,str(x,y,z));
  /* bålen: rund buk, tung bog, bred länd */
  const t=[[EL_(0,28,0,7.4,8.6,13.5),.01,BR],[EL_(0,28.6,10.5,6.9,9,7.6),4,BR],[EL_(0,30,-11.6,7.3,8.4,8),4,BR],[CP(0,36.4,9,0,36.2,-10,2.2,2.4),3,BR],[EL_(0,33,14,4.8,6.4,5.4),3,BR]];for(const k of[-1,1])t.push([EL_(k*4.4,26.6,11,3.2,8,5),2.6,BR],[EL_(k*4.2,27.6,-12,3.8,8,6.2),2.6,BR]);
  R.torso=sculpt(t,{cell:.62,paint:(x,y,z)=>kort(x,y,z,mixc(BR,mulc(BR,.62),sm(24,19,y)*.6+sm(34,38,y)*.35))});
  /* halsen med manen åt vänster sida. Origo vid halsens fäste (0,33,13) */
  const h=[[CP(0,-1,-.5,0,13.4,9,6,3.9),.01,BR],[EL_(0,3,1.6,4.6,7,5.4),3,BR]];for(let i=0;i<9;i++){const u=i/8,y=1+u*15.4,z=-4.6+u*8.6;h.push([CP(0,y+1.6,z,-3.6-(i%2)*.7,y-3.4-(i%3)*.8,z-1.8,1.7,.5),.9,MAN])}
  R.hals=sculpt(h,{cell:.5,paint:(x,y,z,c)=>c===MAN?mulc(MAN,.8+n3(x*1.2,y*.4,z*2)*.6):kort(x,y,z,BR)});
  /* huvudet. Origo i nacken */
  {const e=[[EL_(0,-.6,2,3.7,4.2,4.8),.01,BR],[CP(0,-1.4,3,0,-6.6,12.6,3.5,2.3),2.4,BR],[EL_(0,-7.4,14,2.5,2.5,3.2),1.4,BR],[EL_(0,-4.6,4,2.6,3.6,4.2),2,BR],[CP(0,2.6,2.6,0,-3.8,11,1.5,1.4),1,BR]],NO=T_("#3b2c25"),OG=T_("#0b0706");for(const k of[-1,1])e.push([CP(k*1.9,3,-.6,k*2.7,7.6,-.2,1.25,.35),.5,BR],[EL_(k*3.1,-.4,5,1.1,1,1.2),.5,BR],[EL_(k*3.55,-.3,5.3,.72,.8,.9),.12,OG],[EL_(k*1.5,-7,16.6,.7,.8,.7),.3,OG,"sub"]);for(let i=0;i<4;i++)e.push([CP((i-1.5)*.9,3.4,1,(i-1.5)*1.3,-1.4,7-i%2,.95,.35),.6,MAN]);
  R.head=sculpt(e,{cell:.36,paint:(x,y,z,c,nx,ny,nz)=>{if(c===OG)return c;if(c===MAN)return mulc(MAN,.8+n3(x*2,y*.6,z)*.5);if(z>14.4)return mixc(NO,BR,sm(16.5,14.4,z)*.6);/* bläsen */if(Math.abs(x)<1.05+n3(x*2,y*2,z*2)*.5-Math.max(0,z-10)*.06&&nz+ny>.5&&z>4.4)return VIT;return kort(x,y,z,BR)}})}
  /* benen: mörka nedtill, med hovskägg */
  const ben=(fram)=>{const P=(dy)=>(x,y,z,c)=>{const w=y+dy;if(c===HOV)return HOV;if(c===VIT)return mulc(VIT,.72+n3(x*2,y*.5,z*2)*.4);return kort(x,y,z,mixc(BR,MO,sm(15,8,w)))};
   return fram?[sculpt([[CP(0,3,0,0,-11.4,.2,3.7,2.35),.01,BR],[EL_(0,-11.8,.5,2.5,2.4,2.5),1,BR]],{cell:.5,paint:P(27)}),sculpt([[CP(0,.4,0,0,-9.4,0,2.05,1.6),.01,BR],[EL_(0,-10.4,-.3,2.6,2.8,2.9),1,VIT],[CP(0,-12,.7,0,-14.4,1.4,2.2,2.75),.3,HOV]],{cell:.44,paint:P(15)})]
    :[sculpt([[CP(0,3.4,1.4,0,-5,2.2,6,4),.01,BR],[CP(0,-5,2.2,0,-10.8,-1.6,3.7,2.4),2,BR]],{cell:.52,paint:P(28)}),sculpt([[CP(0,.4,0,0,-3,-1.2,2.5,2.1),.01,BR],[CP(0,-3,-1.2,0,-11,.2,2,1.65),1,BR],[EL_(0,-11.8,0,2.6,2.8,2.9),1,VIT],[CP(0,-13.4,.9,0,-15.8,1.6,2.2,2.75),.3,HOV]],{cell:.44,paint:P(17)})]};
  R.fram=ben(1);R.bak=ben(0);
  {const s=[];for(let i=0;i<7;i++){const a=(i-3)*.32;s.push([CP(Math.sin(a)*.5,0,0,Math.sin(a)*1.9,-9-(i%2),-3.4,1.4,1.5),.8,MAN],[CP(Math.sin(a)*1.9,-9-(i%2),-3.4,Math.sin(a)*2.6,-20-(i*3%4),-2.6,1.5,.4),.8,MAN])}R.svans=sculpt(s,{cell:.5,paint:(x,y,z)=>mulc(MAN,.75+n3(x*2.2,y*.35,z*2)*.7)})}
  return R}
 if(sp.djur==="ko"){const VI=T_("#cbc3b0"),RO=T_("#a5796a"),HOV=T_("#2b231d"),HORN=T_("#b5a888"),OG=T_("#0b0706"),S=sp.m*13.7,fl=(x,y,z)=>n3(x*.1+S+9,y*.12+S,z*.1+20)*.72+n3(x*.3+S,y*.3,z*.3+9)*.2+n3(x*.9,y*.9+S,z*.9)*.08,
   /* fläckarna: skarpa kanter, luddiga på nära håll */P=(dx,dy,dz,b=.5)=>(x,y,z,c)=>{if(c!==VI)return c;const v=fl(x+dx,y+dy,z+dz);return mulc(v>b?BR:VI,str(x,y,z)*(v>b-.012&&v<b+.012?.8:1))};
  const t=[[EL_(0,24,0,8.1,8.9,14.5),.01,VI],[EL_(0,24,11.4,6.8,8.4,6.6),4,VI],[BX(0,27.6,-12,7.2,5.8,6,4),4,VI],[CP(0,32,11,0,32.8,-15,1.7,1.9),2.6,VI],[EL_(0,18.4,4,6.4,5.4,9),4,VI],[EL_(0,14.2,-9.6,4.2,3.4,4.6),1.4,RO]];for(const k of[-1,1]){t.push([EL_(k*4.4,23,12,2.8,7,4.2),2.4,VI],[EL_(k*4.6,24.6,-13,3.2,7.6,5),2.4,VI],[EL_(k*5.2,31.4,-11,1.9,1.7,2),1.2,VI]);for(const z of[-11.4,-8])t.push([CP(k*1.8,12,z,k*2,9.6,z,.8,.55),.4,RO])}
  R.torso=sculpt(t,{cell:.62,par:1,paint:P(0,0,0)});
  R.hals=sculpt([[CP(0,0,-1,0,2.4,9,5.8,3.9),.01,VI],[EL_(0,-4,3.4,1.9,5,5.4),2,VI]],{cell:.55,par:1,paint:P(0,27,14)});
  {const e=[[BX(0,.4,2.6,3.5,3.6,3.8,2.2),.01,VI],[CP(0,-.8,4,0,-4.8,11,3.4,2.7),2.2,VI],[EL_(0,-5.4,12.6,3.2,2.5,2.4),1.2,RO],[EL_(0,-4,5,2.5,2.6,4),1.6,VI]];for(const k of[-1,1])e.push([CP(k*3,2,.6,k*7.6,1.2,-.6,1.5,.8),.7,VI],[CP(k*2.4,3.4,1.4,k*5.4,5.6,2.2,1,.8),.3,HORN],[CP(k*5.4,5.6,2.2,k*5.8,8.4,3.6,.8,.25),.3,HORN],[EL_(k*3.3,-.2,5.2,.9,.95,1.1),.3,VI],[EL_(k*3.75,-.2,5.4,.62,.78,.86),.1,OG],[EL_(k*1.5,-5,14.6,.62,.5,.7),.25,OG,"sub"]);
   R.head=sculpt(e,{cell:.36,par:1,paint:(x,y,z,c)=>{if(c===RO)return mixc(RO,T_("#6a4a42"),n3(x*.6,y*.6,z*.6)>.62?.7:0);if(c!==VI)return c;/* vit bläs, bruna sidor */const b=1.5+n3(x*.5+S,y*.5,z*.5)*1.6;return mulc(Math.abs(x)<b||z>10.4?VI:BR,str(x,y,z))}})}
  const ben=fram=>{const Q=(dy,dz)=>(x,y,z,c)=>{if(c===HOV)return c;const w=y+dy;return mulc(w>13&&fl(x+(fram?4:-4),w,z+dz)>.52?BR:VI,str(x,y,z)*(w<6?.86:1))};return fram?[sculpt([[CP(0,3,0,0,-8,.3,3.2,2.1),.01,VI],[EL_(0,-8.6,.5,2.2,2,2.1),.8,VI]],{cell:.5,paint:Q(21,11)}),sculpt([[CP(0,.4,0,0,-8.4,0,1.75,1.4),.01,VI],[CP(0,-9.4,.5,0,-11.6,1.1,1.8,2.2),.4,HOV],[EL_(0,-11,2.6,.35,1.6,1.4),.2,OG,"sub"]],{cell:.42,paint:Q(12.4,11)})]:[sculpt([[CP(0,3,1,0,-3.6,1.6,4.8,3.2),.01,VI],[CP(0,-3.6,1.6,0,-8.2,-1.4,3,2.1),1.6,VI]],{cell:.52,paint:Q(22,-13)}),sculpt([[CP(0,.4,0,0,-2.4,-.8,2.2,1.8),.01,VI],[CP(0,-2.4,-.8,0,-9.8,.2,1.7,1.4),.8,VI],[CP(0,-10.8,.8,0,-13,1.4,1.8,2.2),.4,HOV],[EL_(0,-12.4,2.8,.35,1.6,1.4),.2,OG,"sub"]],{cell:.42,paint:Q(13.8,-13)})]};
  R.fram=ben(1);R.bak=ben(0);
  R.svans=sculpt([[CP(0,0,0,0,-7,-1.6,.95,.7),.01,VI],[CP(0,-7,-1.6,.2,-15,-1.2,.7,.6),.5,VI],[EL_(.2,-18,-1.2,1.4,3.6,1.3),1,BR]],{cell:.42,paint:(x,y,z,c)=>mulc(c,.8+n3(x*2,y*.4,z*2)*.4)});
  return R}
 /* hönsen: kroppen är ljus och får sin färg av materialet. Kam, näbb och ben har egna färger */
 const LJ=T_("#e8e2d4"),RD=T_("#a8281e"),GU=T_("#c08a34"),OG=T_("#0b0706"),fj=(x,y,z)=>.8+.26*Math.abs(Math.sin(z*2.3+Math.sin(x*2.1)*1.2+y*1.1))*(.6+n3(x*1.4,y*1.4,z*1.4)*.6);
 if(sp.djur==="hona"){const t=[[EL_(0,7,-.4,3.5,3.5,5),.01,LJ],[EL_(0,7.6,3,2.9,3.4,3),2,LJ],[CP(0,8.6,-3.6,0,12.4,-6.6,2.4,1.1),1.6,LJ]];for(const k of[-2,-1,0,1,2])t.push([CP(k*.4,9.6,-4.4,k*.9,14-Math.abs(k)*.7,-7.4,1,.45),.6,LJ]);
  R.torso=sculpt(t,{cell:.36,paint:(x,y,z)=>mulc(LJ,fj(x,y,z))});R.vinge=sculpt([[EL_(0,0,-.6,.8,2.3,3.6),.01,LJ],[CP(0,-.4,-2.6,0,-1,-5.4,.9,.4),.7,LJ]],{cell:.3,par:1,paint:(x,y,z)=>mulc(LJ,fj(x,y,z)*(.76+.2*sm(-4,2,z)))});
  R.hals=sculpt([[CP(0,-.8,-.6,0,4.2,1.4,2.2,1.35),.01,LJ],[EL_(0,5,1.9,1.45,1.5,1.7),.8,LJ]],{cell:.3,paint:(x,y,z)=>mulc(LJ,fj(x*1.3,y,z))});
  R.kam=sculpt([...[-.6,.3,1.2,2].map((z,i)=>[EL_(0,6.7+(i===1||i===2?.4:0),z+1,.32,.75,.55),.3,RD]),[EL_(0,3.7,3.3,.5,.9,.45),.2,RD],[CP(0,5,3.2,0,4.6,4.8,.55,.12),.15,GU],...[-1,1].map(k=>[EL_(k*1.35,5.4,2.5,.28,.34,.34),.05,OG])],{cell:.2,paint:(x,y,z,c)=>c});
  R.ben=sculpt([[CP(0,0,0,0,-3.8,.2,.42,.34),.01,GU],[CP(0,-3.8,.2,0,-4,1.9,.34,.2),.2,GU],[CP(0,-3.8,.2,-.9,-4,1.5,.32,.18),.2,GU],[CP(0,-3.8,.2,.9,-4,1.5,.32,.18),.2,GU],[CP(0,-3.8,.2,0,-4,-.9,.32,.18),.2,GU]],{cell:.22,paint:(x,y,z,c)=>c});return R}
 /* tuppen: guldhals, rostrygg, grönsvart stjärt i bågar */
 const GD=T_("#b9803a"),RS=T_("#7a3420"),SV=T_("#1c2622"),t=[[EL_(0,8.6,0,3.8,4,5.4),.01,SV],[EL_(0,9.8,3.4,3.2,4,3.2),2,SV],[EL_(0,11,-2.4,2.9,2.4,4),1.6,RS]];
 R.torso=sculpt(t,{cell:.38,paint:(x,y,z,c,nx,ny)=>mulc(y>10.4+n3(x,y,z)*1.2&&z<3.4?RS:SV,fj(x,y,z)*1.05)});{const s=[];for(let i=0;i<7;i++){const k=(i-3)*.34,l=1-Math.abs(i-3)*.09;s.push([CP(k,0,0,k*2,6.4*l,-3.6,1.3,1.2),.6,SV],[CP(k*2,6.4*l,-3.6,k*3,7.6*l,-8,1.2,.95),.6,SV],[CP(k*3,7.6*l,-8,k*3.4,2.4*l,-11.6,.95,.25),.6,SV])}R.svans=sculpt(s,{cell:.36,paint:(x,y,z)=>mixc(SV,T_("#2f5a4c"),n3(x*1.4,y*.5,z*.5)*.8)})}
 R.vinge=sculpt([[EL_(0,0,-.6,.9,2.6,4),.01,RS],[CP(0,-.6,-2.8,0,-1.4,-5.8,1,.4),.7,SV]],{cell:.32,par:1,paint:(x,y,z,c)=>mulc(z<-2.4?SV:RS,fj(x,y,z))});
 R.hals=sculpt([[CP(0,-1.4,-1,0,5.8,1.6,3,1.6),.01,GD],[EL_(0,6.8,2.2,1.65,1.8,1.9),.8,GD]],{cell:.32,paint:(x,y,z)=>mulc(GD,fj(x*1.3,y,z)*(y<.4?.8:1.05))});
 R.kam=sculpt([...[-1,0,1,2,3].map((z,i)=>[EL_(0,9.2+[.2,.8,1.1,.8,.1][i],z+.8,.4,1.4,.62),.4,RD]),[EL_(-.5,4.6,3.7,.5,1.6,.6),.3,RD],[EL_(.5,4.6,3.7,.5,1.6,.6),.3,RD],[EL_(0,6.8,3,1.2,1.1,.9),.4,RD],[CP(0,6.8,3.6,0,6.2,5.8,.7,.12),.15,GU],...[-1,1].map(k=>[EL_(k*1.5,7.4,2.9,.3,.38,.38),.05,OG])],{cell:.22,paint:(x,y,z,c)=>c});
 R.ben=sculpt([[CP(0,0,0,0,-4.6,.2,.62,.44),.01,GU],[CP(0,-4.6,.2,0,-4.9,2.4,.42,.22),.2,GU],[CP(0,-4.6,.2,-1.1,-4.9,1.9,.4,.2),.2,GU],[CP(0,-4.6,.2,1.1,-4.9,1.9,.4,.2),.2,GU],[CP(0,-3.4,0,0,-3.4,-1.6,.4,.12),.2,GU]],{cell:.24,paint:(x,y,z,c)=>c});return R}
