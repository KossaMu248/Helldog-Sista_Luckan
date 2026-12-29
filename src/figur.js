/* ===== FIGURERNAS YTA: material per bildpunkt, målade ansikten och plagg ===== */
/* Hörnfärgerna ger grundfärgen. Allt som ska vara skarpt målas här på en duk och läggs på framsidan (och ryggen) i shadern.
   mt per hörn: 0 tyg, 1 hud, 2 hår, 3 läder, 4 denim/byxa */
const figur=u=>s=>{Object.assign(s.uniforms,u);
 s.vertexShader=s.vertexShader.replace("#include <common>","#include <common>\nattribute float mt;varying vec3 vP,vO,vS;varying float vT;").replace("#include <begin_vertex>","#include <begin_vertex>\nvP=position;vO=normal;vT=mt;vS=normalize(normalMatrix*vec3(position.x,position.y*.62,position.z+2.));");
 s.fragmentShader=s.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vP,vO,vS;varying float vT;uniform sampler2D fm;uniform vec4 fr;uniform float fk,hem,fold,sot,glod,vat,pn,rx;uniform vec3 pf[6],pt[6];float fW;float fG;uniform vec3 hc;float fH,fV;`+NOISE)
 .replace("#include <color_fragment>",`#include <color_fragment>
 float fine=clamp(1.5-fwidth(vP.y)*2.6,0.,1.);bool hud=vT>.5&&vT<1.5,har=vT>=1.5&&vT<2.5,lad=vT>=2.5&&vT<3.5,byx=vT>=3.5;
 if(hem>-90.&&vP.y<hem){diffuseColor.rgb=hc*(vP.y>hem-.5?.35:1.);byx=true;}
 fV=1.;bool rit=vat>0.;
 if(rit){/* människorna är tecknade: rena färgytor. Hår med några få ljusa drag, tyg med tuschade veck */fH=0.;
  if(har){float a=vn(vP*vec3(1.7,.15,.13)+4.);diffuseColor.rgb*=mix(.4,1.15,step(.74,a));}
  else if(!hud&&!lad){float w=vn(vP*vec3(.1,.07,.1)+7.)*6.,q=abs(sin(vP.y*(byx?.2:.17)+w*.8+vP.x*.16)),mk=smoothstep(.58,.74,vn(vP*vec3(.1,.13,.1)+21.));if(fk<.5&&!byx)mk*=smoothstep(-9.,-14.,vP.y);fV=1.-.72*fold*mk*(1.-smoothstep(.05,.05+.06*mk,q));diffuseColor.rgb*=fV;}}
 else if(hud){float a=vn(vP*3.1),b=vn(vP*7.3);fH=(a*.035+b*.022)*fine;diffuseColor.rgb*=.93+.09*vn(vP*.8)+.05*b*fine;}
 else if(har){float a=vn(vP*vec3(2.4,.34,2.)),b=vn(vP*vec3(5.6,.7,5.));fH=a*.55+b*.25*fine;diffuseColor.rgb*=.58+.55*a+.3*b*fine;}
 else if(lad){fH=vn(vP*2.2)*.12;diffuseColor.rgb*=.85+.3*vn(vP*.9);}
 else{float w=vn(vP*vec3(.11,.08,.11)+7.)*6.,q=.5+.5*sin(vP.y*(byx?.42:.5)+w+vP.x*.22),r=.5+.5*sin(vP.y*.3-vP.x*.34+w*1.2+vP.z*.2),mk=smoothstep(.38,.72,vn(vP*vec3(.09,.12,.09)+21.));q=q*q*q*mk;r=r*r*r*r*(1.-mk*.6);fH=(q*.85+r*.6)*fold;fV=mix(1.,.84+.2*max(q,r),fold);
  float t=byx?sin((vP.x*.8+vP.y+vP.z*.8)*8.):sin(vP.y*9.)*sin((vP.x+vP.z)*9.);diffuseColor.rgb*=(.88+.2*vn(vP*.35)+(byx?.09:.06)*t*fine)*fV;if(byx)diffuseColor.rgb*=.9+.25*vn(vP*vec3(.5,.12,.5));}
 vec2 fq=(vP.xy-fr.xy)/fr.zw;float bak=fk>1.5&&vO.z<0.?1.:0.;vec4 ft=texture2D(fm,fk>1.5?vec2((bak>.5?1.-fq.x:fq.x)*.5+bak*.5,fq.y):fq);
 float fi=step(0.,fq.x)*step(fq.x,1.)*step(0.,fq.y)*step(fq.y,1.)*(fk>1.5?smoothstep(.08,.26,abs(vO.z)):fk>.5?smoothstep(.02,.2,vO.z)*step(0.,vP.z)*(rit&&!hud?0.:1.):0.);
 diffuseColor.rgb=diffuseColor.rgb*(1.-ft.a*fi)+ft.rgb*fi*mix(1.,fV,fk>1.5?.7:0.);
 /* huden får samma smuts, dova färg och ljus som gatan och vagnen */
 if(rit);else if(hud){float n=.56+.36*vn(vP*.22+5.)+.3*vn(vP*vec3(.95,.4,.95))+.2*vn(vP*1.9);diffuseColor.rgb*=mix(.93,n,.68*vat);diffuseColor.rgb=mix(vec3(dot(diffuseColor.rgb,vec3(.3,.59,.11))),diffuseColor.rgb,1.02)*vec3(.98,.9,.84);fH+=(vn(vP*1.5)*.16+vn(vP*.55)*.3)*fine*vat;}
 else if(har&&vat>0.)diffuseColor.rgb=mix(vec3(dot(diffuseColor.rgb,vec3(.3,.59,.11))),diffuseColor.rgb,.8)*.8;
 /* folket på gatan (folk.js): samma former och målade bilder, men egna färger. Varje tygfärg och hårfärg som liknar pf byts mot samma ton av pt */
 if(pn>.5&&!hud){float bd=.0036;vec3 bc=vec3(-1.);for(int i=0;i<6;i++){if(float(i)>=pn)break;vec3 F=pf[i];float r=dot(diffuseColor.rgb,F)/max(dot(F,F),.0001);vec3 e=diffuseColor.rgb-F*r;float d=dot(e,e)/max(dot(diffuseColor.rgb,diffuseColor.rgb),.0004)+(har?(i==1?0.:.004):(i==1?.004:0.));if(d<bd&&r<2.4){bd=d;bc=pt[i]*min(r,1.5);}}if(bc.x>=0.)diffuseColor.rgb=bc;
  if(rx>.5&&fk>1.5&&(abs(vP.y-13.)<1.7||abs(vP.y-25.)<1.7))diffuseColor.rgb=vec3(.82,.84,.78);}
 fG=0.;if(sot>0.){float n=vn(vP*.12)*.7+vn(vP*.4)*.3,A=sot*1.5*(fk>1.5?mix(smoothstep(2.,44.,vP.y),1.,smoothstep(.45,.95,sot)):fk>.5?1.:.72),k=smoothstep(n-.02,n+.16,A);if(fk>.5&&fk<1.5)k*=1.-smoothstep(.7,.84,min(ft.r,min(ft.g,ft.b)))*ft.a*fi;
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.03,.026,.025)+.05*vn(vP*3.),k);float sp_=1.-smoothstep(.0,.07,abs(vn(vP*.35+3.)-.5));fG=(k*sp_*sp_*.9+smoothstep(n-.1,n,A)*(1.-smoothstep(n,n+.13,A)))*glod;fH+=vn(vP*1.4)*.5*k;}`)
 .replace("#include <specularmap_fragment>",`#include <specularmap_fragment>
 fW=0.;if(rit)specularStrength=lad?1.:0.;else if(vat>0.){float up=smoothstep(.1,.85,vO.y),q=smoothstep(.42,.72,vn(vP*.3+11.)*.7+vn(vP*.9+4.)*.3);if(!hud&&!har&&!lad)fW=(.18+.82*up)*q*vat*(1.-min(sot*2.,1.));diffuseColor.rgb*=1.-.3*fW;
  float dr=smoothstep(.8,.88,vn(vP*2.3+2.))*fine*(.25+.75*up)*(hud?.35:har?0.:1.)*vat;specularStrength=(hud?1.1:har?1.8:lad?3.2:.55)+fW*1.6+dr*1.5;fH+=dr*.035;}`)
 .replace("#include <normal_fragment_maps>",`#include <normal_fragment_maps>
 if(rit&&hud&&fk>.5&&fk<1.5)normal=normalize(mix(normal,normalize(vS),.72));
 {vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),R1=cross(sy,normal),R2=cross(normal,sx);float dt_=dot(sx,R1);vec3 gr=sign(dt_)*(dFdx(fH)*R1+dFdy(fH)*R2);normal=normalize(abs(dt_)*normal-clamp(length(gr)>abs(dt_)*1.1?abs(dt_)*1.1/length(gr):1.,0.,1.)*gr);}`)
 .replace("#include <envmap_fragment>",`#include <envmap_fragment>
 {/* hårda toner som i en tecknad serie: ljuset delas i steg, huden går från varm dager till mörkbrun skugga */
 vec3 lj=reflectedLight.directDiffuse+reflectedLight.indirectDiffuse;const vec3 LU=vec3(.3,.59,.11);float al=max(dot(diffuseColor.rgb,LU),.003),li=dot(lj,LU)/al,x=sqrt(max(li,0.))*3.3,f=fwidth(x)*.8+.02,b=floor(x)+smoothstep(.5-f,.5+f,fract(x)),n=(b+.32)*(b+.32)/10.9;
 vec3 lc=lj/max(diffuseColor.rgb,vec3(.003));lc/=max(dot(lc,LU),.003);lc=mix(vec3(1.),lc,.8);float tn=clamp(b/2.6,0.,1.);
 vec3 a_=diffuseColor.rgb*(hud&&rit?mix(vec3(.86,.62,.5),vec3(1.14,1.04,.86),tn):vec3(1.));outgoingLight=a_*lc*n+a_*.03+totalEmissiveRadiance+fG*vec3(1.7,.42,.05)+(lad?.25:0.)*step(.12,dot(reflectedLight.directSpecular,LU))*vec3(.8);}
`)};
const RG=(c,a=1)=>`rgba(${c.map(v=>Math.round(cl(v,0,1)*255)).join(",")},${a})`;
/* mjuk fläck */
const flack=(x,cx,cy,rx,ry,c,a,rot=0)=>{x.save();x.translate(cx,cy);x.rotate(rot);x.scale(rx,ry);const g=x.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,RG(c,a));g.addColorStop(.45,RG(c,a*.62));g.addColorStop(1,RG(c,0));x.fillStyle=g;x.fillRect(-1,-1,2,2);x.restore()};
/* penseldrag som smalnar av */
const drag=(x,c,w,ax,ay,bx,by,dx,dy,p=.7)=>{x.fillStyle=c;const n=12,L=[],R=[];for(let i=0;i<=n;i++){const t=i/n,a=(1-t)*(1-t),b=2*t*(1-t),e=t*t,X=a*ax+b*bx+e*dx,Y=a*ay+b*by+e*dy,tx=(1-t)*(bx-ax)+t*(dx-bx),ty=(1-t)*(by-ay)+t*(dy-by),l=Math.hypot(tx,ty)||1,h=w*.5*Math.pow(Math.sin((.05+t*.9)*Math.PI),p);L.push([X-ty/l*h,Y+tx/l*h]);R.push([X+ty/l*h,Y-tx/l*h])}x.beginPath();[...L,...R.reverse()].forEach((e,i)=>i?x.lineTo(e[0],e[1]):x.moveTo(e[0],e[1]));x.fill()};
const ANR=[-8.5,-13.5,17,25.5];/* ansiktsdukens plats på huvudet */
/* ansiktet är tuschat: hårda skuggytor, dagrar från vänster och svarta penseldrag. Inga mjuka övergångar */
function malaAnsikte(cv,sp,ut){let q=sr((sp.v||9)*13+3);const x=cv.getContext("2d"),{bv,by,red,mu,mood,mun,bl,lx}=ut,U=cv.width/ANR[2];x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);x.setTransform(U,0,0,-U,-ANR[0]*U,(ANR[1]+ANR[3])*U);x.lineJoin="round";
 const sk=hx3(sp.skin),hr=hx3(sp.hair||"#2a1c14"),w=(sp.w||1)>1.08?1.08:(sp.w||1)<.9?.94:1,fem=sp.hs==="long"||sp.hs==="bun"||sp.hs==="bob",gam=sp.short||sp.gam||sp.hs==="bald"||sp.hs==="bun",
  sh=[sk[0]*.62,sk[1]*.42,sk[2]*.34],hi=mixc(sk,[1,.9,.66],.62),tu="#0c0707",r0=q(),r1=q(),r2=q(),
  yta=(c,...p)=>{x.fillStyle=c;x.beginPath();for(let i=0;i<p.length;i+=2)x.lineTo(p[i]*(Math.abs(p[i])>2.2?w:1),p[i+1]);x.closePath();x.fill()},T=(b,...p)=>drag(x,tu,b,...p,.6);
 /* skuggor och dagrar */
 yta(RG(sh,.62),8.6,7.5,6.4,5.2,5.7,1.6,6,-1.2,4.4-r0*.6,-4.4,4.9,-7.4,2.6,-10.6,2.2,-13.6,8.6,-13.6);
 if(!fem)yta(RG(sh,.42),-8.6,-.4,-6.9,-1.8,-5.6,-5.2,-5.9,-8.2,-3.4,-11.6,-3,-13.6,-8.6,-13.6);
 yta(RG(hi,.6),-6.2,8.6,.6,9.4,3.2,7,1.4,4.7,-4.8,4.9);yta(RG(hi,.65),-6,-.9,-2.9,-1.5,-3,-3.1,-4.8,-4);if(!sp.goat)yta(RG(hi,.5),-1.9,-9.4,.9,-9.2,.5,-10.9,-1.3,-11);
 if(!fem&&!sp.short){const c=mixc(sh,mulc(hr,.4),.45);yta(RG(c,.3+.25*r1),-7.6,-4.2,-4.6,-5,-2.9,-4.1,2.9,-4.1,4.6,-5,7.6,-4.2,6,-11.5,2,-13.6,-2,-13.6,-6,-11.5)}
 for(const k of[-1,1])yta(RG(sh,k>0?.8:.6),k*.95,2.9,k*2.6,3.2,k*5.1,2.7,k*5.6,1,k*4.7,-.5,k*3.2,-.95,k*1.7,-.35,k*1.05,.9);
 yta(RG(sh,.85),.25,2.6,.95,.6,2.1,-1.7,2.2,-2.9,0,-3.7,-1.7,-3,-.5,-2.75,.75,-2.35,.4,-.6);yta(RG(hi,.85),-.65,1.9,.05,1.9,.35,-1.5,-.35,-2.1,-1.05,-1.5);
 yta(RG(sh,.75),-1.9,-7.9,2.1,-7.9,1.3,-9,-1.1,-8.9);if(red)yta(RG([.75,.12,.08],red*.22),-8.6,3,8.6,3,8.6,-8,-8.6,-8);
 const öp=(bl?.03:{lugn:.84,irr:.66,arg:.7,rasande:1.1,glad:.68,ledsen:.6}[mood]||.7)*(sp.dead?.8:1)*(fem?1.25:1)*(.9+.2*r0),bT=(fem?.8:1.65+r1*.5)*(sp.short?1.1:1),bc=RG(mulc(sp.short?[.17,.13,.11]:hr,fem?.32:.18));
 for(const k of[-1,1]){const a=fem?1.95:1.8;x.save();x.translate(k*3.3*w,.95);x.scale(k,1);
  x.beginPath();x.moveTo(-a,-.14);x.quadraticCurveTo(-.3,öp*1.8,a,.14);x.quadraticCurveTo(.2,-öp*1.2,-a,-.14);x.closePath();x.fillStyle="#efe6d3";x.fill();x.save();x.clip();const ix=lx*k*.6-.08;x.fillStyle=RG(mulc(hx3(sp.eye||["#5a4632","#4b5f6e","#5d6a46","#3f2f26"][q()*4|0]),.75));x.beginPath();x.arc(ix,.1,.86,0,7);x.fill();x.fillStyle=tu;x.beginPath();x.arc(ix,.1,mood==="rasande"?.36:.52,0,7);x.fill();x.fillStyle="#fffdf4";x.beginPath();x.arc(ix+(k>0?-.34:.34),.4,.22,0,7);x.fill();x.restore();
  /* tunga lock */T(1.05,-a-.35,-.35,-.3,öp*1.9+.3,a+(fem?.95:.5),fem?.62:.05);T(.3,-a+.4,-.32,.2,-öp*1.3-.12,a+.1,0);T(.22,-a+.2,.75,0,öp*1.7+1,a+.35,.75);if(!fem||gam)T(.28,-a+.3,-1.15,.2,-2,a+.1,-1.05);if(gam){T(.24,a+.5,.1,a+1.1,.4,a+1.9,1);T(.24,a+.5,-.4,a+1.2,-.6,a+1.8,-1.2)}
  /* bryn i ett stycke */const yi=2.35-bv*2.3+by*.55,yy=3.35+bv*1.5+by*.5;x.fillStyle=bc;x.beginPath();x.moveTo(-2.35,yi-bT*.42);x.lineTo(-2.2,yi+bT*.5);x.quadraticCurveTo(.4,yy+bT*.75,3,yy-.75);x.quadraticCurveTo(.6,yy-bT*.05,-2.35,yi-bT*.42);x.fill();
  x.restore();
  T(.34,k*1.35,-1.5,k*2.45,-2.2,k*1.75,-3.05);x.fillStyle=tu;x.beginPath();x.ellipse(k*.85,-3.12,.55,.27,k*.35,0,7);x.fill();
  if(!fem&&!sp.must)T(.46,k*2.6,-2.6,k*(mood==="glad"?4.6:3.9),-3.7,k*(mood==="glad"?4.7:4),-6);else if(fem&&gam)T(.26,k*2.5,-2.7,k*3.6,-3.8,k*3.7,-5.3);if(bv>.1||gam&&!fem)T(.5,k*.55,1.9,k*.4,2.9,k*.75,3.9)}
 T(.5,.75,1.7,.85,-.2,1.95,-1.7);T(.44,-1,-3.25,0,-3.75,1.1,-3.25);if(!fem&&r2>.35)T(.4,6.1,-1.6,5.4,-3.8,4.6,-6.2);if(gam||bv>.1||r2>.7){T(.28,-4,6.3,-1,7.1-bv*1.4,2.4,6.2);T(.24,-2.4,7.8,0,8.2,3.2,7.5)}
 /* mun */
 const my=sp.must?-6.4:-6,mb=(fem?1.9:2.5)*(1+mu*.35),gl=mood==="glad"?.55:mood==="ledsen"||mood==="arg"?-.5:-.12,lp=fem?mixc(sk,[.62,.12,.14],.7):mulc(mixc(sk,[.6,.24,.2],.4),.8);
 if(mun>.2||mood==="rasande"){const h=mood==="rasande"?1+mun*1.1:.3+mun*1.2;x.fillStyle=tu;x.beginPath();x.ellipse(0,my-h*.42,mb+.35,h*.85+.5,0,0,7);x.fill();x.save();x.beginPath();x.ellipse(0,my-h*.42,mb,h*.85,0,0,7);x.clip();yta("#6d1c18",-4,my-h*.9,4,my-h*.9,4,my-4,-4,my-4);x.fillStyle="#e9e0cb";x.fillRect(-mb*.78,my+h*.2-.35,mb*1.56,.75);if(mood==="rasande")x.fillRect(-mb*.65,my-h*1.3,mb*1.3,.5);x.restore();yta(RG(hi,.5),-1.3,my-h*1.35-.5,1.1,my-h*1.35-.5,.7,my-h*1.35-1,-.9,my-h*1.35-1)}
 else{x.fillStyle=RG(lp);x.beginPath();x.moveTo(-mb,my+gl);x.lineTo(-.5,my+.85);x.lineTo(0,my+.6);x.lineTo(.5,my+.85);x.lineTo(mb,my+gl);x.lineTo(mb*.6,my-1.15);x.lineTo(-mb*.6,my-1.15);x.closePath();x.fill();yta(RG(mixc(hi,lp,fem?.55:.25)),-mb*.6,my-.3,mb*.35,my-.3,mb*.25,my-.95,-mb*.45,my-.95);T(.62,-mb-.5,my+gl*1.1,0,my-.1-gl*.4,mb+.4,my+gl*1.1);T(.34,-1.3,my-1.35,0,my-1.7,1.4,my-1.3)}
 /* skägg: en platt form och några drag */
 if(sp.goat||sp.must){const c0=hx3(sp.goat?sp.goat[0]:sp.must),c1=hx3(sp.goat?sp.goat[1]:sp.must),dr=mulc(c0,.35);yta(RG(mulc(c0,.8)),-4,-6,-2.6,-4.2,-.4,-3.8,0,-4.1,.4,-3.8,2.6,-4.2,4,-6,1.8,-5.4,-1.8,-5.4);if(sp.goat){for(const k of[-1,1])yta(RG(mulc(c0,.8)),k*2.9,-4.6,k*4.2,-5.6,k*4.6,-9,k*3.6,-11,k*3.1,-8);yta(RG(c1),-3.7,-8.4,3.7,-8.4,3.4,-11,1.6,-12.6,-1.6,-12.6,-3.4,-11);for(let i=-3;i<4;i++)drag(x,RG(dr),.24,i*.95,-8.8,i*.9,-10,i*.7,-12,.6)}for(let i=-3;i<4;i++)if(i)drag(x,RG(dr),.22,i*.5,-4.1,i*.85,-4.7,i*1.15,-5.6,.6)}}
/* plagg. Vänster halva av duken är framsidan, höger ryggen. Enheter: x -24..24, y -28..54 */
const PLR=[-24,-28,48,82];
function plaggTyp(sp){return sp.rock?"rock":sp.kind==="zip"?({"Swish-Simon":"huva","Kokt-Kalle":"huva","Den konflikträdda":"huva","Fredagsalkisen":"huva","Den trevliga kunden":"dun","Turisten":"dun"})[sp.n]||"blixt":sp.kind}
function malaPlagg(sp,sk_=1){const U=8*sk_,W=PLR[2]*U,cv=document.createElement("canvas");cv.width=W*2;cv.height=PLR[3]*U;const x=cv.getContext("2d");if(!x){cv.width=cv.height=0;throw new Error("Slut på bildminne (kläder)")}const C=hx3(sp.coat),w=sp.w||1,b=sp.b||0,ty=plaggTyp(sp),q=sr((sp.v||9)*7+1),mörk=(k,a=1)=>RG(mulc(C,k),a),ljus=(t,a=1)=>RG(mixc(C,[1,.96,.88],t),a),
  lin=(c,l,...p)=>{x.strokeStyle=c;x.lineWidth=l;x.beginPath();for(let i=0;i<p.length;i+=2)i?x.lineTo(p[i],p[i+1]):x.moveTo(p[i],p[i+1]);x.stroke()},pol=(c,...p)=>{x.fillStyle=c;x.beginPath();for(let i=0;i<p.length;i+=2)x.lineTo(p[i],p[i+1]);x.closePath();x.fill()},
  sy=(...p)=>{x.setLineDash([.7,.45]);lin(ljus(.4,.75),.2,...p);x.setLineDash([])},som=(...p)=>{lin(mörk(.35,.85),.42,...p)},knapp=(X,Y,r,c)=>{x.fillStyle="#0007";x.beginPath();x.arc(X+.15,Y-.25,r*1.15,0,7);x.fill();x.fillStyle=c;x.beginPath();x.arc(X,Y,r,0,7);x.fill();x.strokeStyle="#0007";x.lineWidth=.18;x.stroke();x.fillStyle="#0009";for(const k of[-1,1]){x.beginPath();x.arc(X+k*r*.32,Y,r*.17,0,7);x.fill()}x.fillStyle="#ffffff55";x.beginPath();x.arc(X-r*.3,Y+r*.35,r*.25,0,7);x.fill()};
 const sida=(bak,f)=>{x.save();x.beginPath();x.rect(bak?W:0,0,W,cv.height);x.clip();x.translate((bak?W:0)-PLR[0]*U,(PLR[1]+PLR[3])*U);x.scale(U,-U);x.lineJoin=x.lineCap="round";f();x.restore()};
 const mudd=(y0,y1)=>{x.fillStyle=mörk(.7);x.fillRect(-24,y0,48,y1-y0);for(let i=-24;i<24;i+=.9)lin(mörk(.42,.8),.3,i,y0,i,y1);som(-24,y1,24,y1)};
 const nyans=()=>{pol("#00000033",24,54,13*w,40,11*w,26,14*w,12,11*w,-28,24,-28)};
 const skjorta=(y0,slips)=>{const T=50;pol("#d9d2c4",-8,T,8,T,0,y0);flack(x,0,T-3,8,5,[0,0,0],.35);if(slips){const c=slips;pol(RG(mulc(c,.5)),-1.6,46.6,1.6,46.6,2.1,y0+8,0,y0-1,-2.1,y0+8);pol(RG(c),-1.35,46.6,1.35,46.6,1.8,y0+8,0,y0-.3,-1.8,y0+8);x.save();x.beginPath();x.moveTo(-1.35,46.6);x.lineTo(1.35,46.6);x.lineTo(1.8,y0+8);x.lineTo(0,y0);x.lineTo(-1.8,y0+8);x.clip();for(let i=0;i<14;i++)lin(RG(mixc(c,[1,.9,.7],.45),.7),.45,-3,y0-4+i*2.6,3,y0+i*2.6);x.restore();pol(RG(mulc(c,1.12)),-1.9,48.4,1.9,48.4,1.2,45.7,-1.2,45.7);lin("#0008",.25,-1.2,45.7,1.2,45.7)}else{lin("#0005",.3,0,T,0,y0);for(let i=0;i<3;i++)knapp(0,T-6-i*5,.42,"#efe9dc")}for(const k of[-1,1]){pol("#ece6d8",k*.6,48.6,k*6.8,51.5,k*7.4,47,k*3.6,43.6);lin("#0006",.25,k*.6,48.6,k*3.6,43.6,k*7.4,47)}};
 const slag=(y0,br)=>{for(const k of[-1,1]){pol("#0005",k*7.6,49.6,k*(br+1),38.6,k*.4,y0-1);pol(ljus(.1),k*7.4,51,k*(br+.4),42.6,k*(br-2.6),41.4,k*br,39.4,k*.1,y0);lin(mörk(.35),.35,k*7.4,51,k*(br+.4),42.6,k*(br-2.6),41.4,k*br,39.4,k*.1,y0);lin(mörk(.45,.9),.3,k*6.2,50,k*.1,y0);lin(ljus(.35,.5),.16,k*(br-.5),39.2,k*.6,y0+1.6)}};
 const lock=(X,Y,l,h=2.6)=>{x.fillStyle="#0006";x.fillRect(X-l/2-.1,Y-h-.5,l+.2,h);x.fillStyle=ljus(.07);x.fillRect(X-l/2,Y-h,l,h);x.strokeStyle=mörk(.35);x.lineWidth=.32;x.strokeRect(X-l/2,Y-h,l,h);sy(X-l/2+.5,Y-h+.5,X+l/2-.5,Y-h+.5)};
 const zip=(y0,y1)=>{x.fillStyle=mörk(.4);x.fillRect(-1.15,y0,2.3,y1-y0);x.fillStyle="#17171a";x.fillRect(-.6,y0,1.2,y1-y0);x.fillStyle="#a7a39a";for(let y=y0;y<y1;y+=.75)x.fillRect(y/.75&1?-.42:-.02,y,.44,.4);sy(-1.7,y0,-1.7,y1);sy(1.7,y0,1.7,y1);x.fillStyle="#c9c5ba";x.beginPath();x.roundRect(-.5,y1-4,1,3,.4);x.fill();x.strokeStyle="#0008";x.lineWidth=.15;x.stroke()};
 const rut=(bak)=>{const A=hx3(sp.vest[0]),B=hx3(sp.vest[1]);x.fillStyle=RG(A);x.fillRect(-24,-8,48,64);x.fillStyle=RG(mixc(A,B,.6),.92);for(let i=-90;i<60;i+=2.9){x.fillRect(i,-8,1.05,64);x.fillRect(-24,i,48,1.05)}x.fillStyle=RG(mulc(B,.75),.9);for(let i=-26.85;i<26;i+=2.9)for(let j=-8.7;j<56;j+=2.9)x.fillRect(i-.05,j-.05,1.05,1.05);x.strokeStyle=RG(mixc(A,[1,.9,.6],.4),.35);x.lineWidth=.16;for(let i=-90;i<60;i+=5.8){lin(x.strokeStyle,.16,i+2,-8,i+2,56);lin(x.strokeStyle,.16,-24,i+2,24,i+2)}};
 if(ty==="suit"){const sl=sp.slips?sp.slips:[[.42,.13,.12],[.13,.24,.38],[.2,.32,.2],[.45,.32,.12]][(sp.v||0)%4];
  sida(0,()=>{nyans();skjorta(21,sl);slag(20,9.6*w);som(0,20,.5,10,-1.4,2,-3,-1);for(const y of[17.6,11.2])knapp(-1,y,.85,mörk(.4));lock(-7.6*w,10,6.4);lock(7.6*w,10,6.4);x.fillStyle=mörk(.45);x.fillRect(4.7,33,5.2,1.1);pol(sp.nasduk||"#e6dfd0",5.2,34,6.2,36.4,7.1,34.6,8.2,36.2,9.2,34);for(const k of[-1,1])som(k*9.4*w,30,k*8.2*w,14)});
  sida(1,()=>{nyans();som(0,48,0,-6);lin("#0009",.6,0,8,0,-6);for(const k of[-1,1])som(k*10*w,38,k*8*w,14);pol(mörk(.75),-7.5,52,7.5,52,6.5,46.5,-6.5,46.5)})}
 else if(ty==="long"){const dub=(sp.v||0)%20<10,kn=RG(mixc(C,[.16,.1,.08],.75));
  sida(0,()=>{nyans();if(dub){slag(30,10.4*w);pol("#d9d2c4",-3.2,50,3.2,50,0,41);som(3.6,30,3.6,-26);for(const y of[27,20.5])for(const k of[-1,1])knapp(k*3.7-.4,y,1,kn)}else{som(1,46,1,-26);sy(2,46,2,-26);for(let i=0;i<5;i++)knapp(-.3,42-i*6.6,1.05,kn)}x.fillStyle="#0005";x.fillRect(-24,12.6,48,4.6);x.fillStyle=mörk(.72);x.fillRect(-24,13.4,48,4.2);som(-24,13.4,24,13.4);som(-24,17.6,24,17.6);x.strokeStyle="#c2a15a";x.lineWidth=.7;x.strokeRect(-2.6,12.9,5.2,5.2);lin("#c2a15a",.5,0,13.2,0,17.8);lock(-7.8*w,5,6.8,3);lock(7.8*w,5,6.8,3);sy(-24,-23,24,-23);if(!dub)for(const k of[-1,1]){pol(ljus(.12),0,47,k*8.6,51,k*8.2,42.4,k*3.6,41.6);lin(mörk(.35),.35,0,47,k*3.6,41.6,k*8.2,42.4)}});
  sida(1,()=>{nyans();som(0,46,0,-26);lin("#0009",.7,0,-6,0,-26);x.fillStyle=mörk(.72);x.fillRect(-9,13.4,18,4.2);x.strokeStyle=mörk(.35);x.lineWidth=.35;x.strokeRect(-9,13.4,18,4.2);knapp(-7,15.5,.9,kn);knapp(7,15.5,.9,kn);som(-24,36,24,36);sy(-24,-23,24,-23)})}
 else if(ty==="blixt"){const P=mixc(mulc(C,.45),[.12,.13,.16],.5);
  sida(0,()=>{pol(RG(P),-24,54,24,54,24,34,9,33,0,30.5,-9,33,-24,34);sy(-24,33.4,-9,32.4,0,29.9,9,32.4,24,33.4);nyans();zip(3,52);mudd(-3,3.4);for(const k of[-1,1]){lin("#0009",1,k*6.4,19,k*10.4*w,10);lin("#a7a39a",.35,k*6.4,19,k*10.4*w,10);sy(k*5.4,19.6,k*9.4*w,9.6)}x.fillStyle="#e8e1d2";x.beginPath();x.roundRect(5,35.6,4.4,2,.4);x.fill();x.fillStyle=RG(C);x.fillRect(5.7,36.2,3,.8)});
  sida(1,()=>{pol(RG(P),-24,54,24,54,24,34,-24,34);sy(-24,33.4,24,33.4);nyans();mudd(-3,3.4);som(-10,33,-9,4);som(10,33,9,4)})}
 else if(ty==="huva"){sida(0,()=>{nyans();zip(3,46);mudd(-3,3.4);for(const k of[-1,1]){pol(mörk(.86),k*1.8,19,k*7,19,k*12*w,8.4,k*12*w,5,k*1.8,5);lin(mörk(.4),.4,k*1.8,19,k*7,19,k*12*w,8.4);sy(k*1.8,18.2,k*6.7,18.2,k*11.4*w,8);lin("#0008",.95,k*2.7+.15,46,k*3+.2,33.8);lin("#ded6c6",.62,k*2.7,46,k*3,34);lin("#8d877b",.8,k*3,34.6,k*3.02,33);pol(mörk(.62),k*.6,48,k*8,52.5,k*8.6,48,k*4,44.4);lin(mörk(.35),.35,k*.6,48,k*4,44.4,k*8.6,48)}});
  sida(1,()=>{nyans();mudd(-3,3.4);pol(mörk(.6),-9,52,9,52,8,40,4,34.6,0,33,-4,34.6,-8,40);lin(mörk(.32),.45,-9,50,-8,40,-4,34.6,0,33,4,34.6,8,40,9,50);som(0,51,0,35);sy(-7,41,-3.6,35.8,0,34.2,3.6,35.8,7,41)})}
 else if(ty==="dun"){const kanal=()=>{for(let y=4;y<50;y+=6.4){const g=x.createLinearGradient(0,y,0,y+6.4);g.addColorStop(0,"#00000066");g.addColorStop(.2,"#0000001c");g.addColorStop(.62,"#ffffff2c");g.addColorStop(.86,"#ffffff10");g.addColorStop(1,"#00000055");x.fillStyle=g;x.fillRect(-24,y,48,6.4);lin(mörk(.32),.4,-24,y,24,y);for(let i=0;i<26;i++){const X=q()*48-24,s=q()<.5?0:6.4;lin("#0003",.22,X,y+s,X+q()-.5,y+s+(s?-1:1)*(1+q()*1.4))}}};
  sida(0,()=>{nyans();kanal();zip(1,52);for(const k of[-1,1]){lin("#000a",.9,k*7,20,k*8.6*w,10);lin(ljus(.3,.6),.25,k*6.5,20,k*8.1*w,10)}});sida(1,()=>{nyans();kanal()})}
 else if(ty==="vest"){const sn=hx3(sp.skin);
  sida(0,()=>{rut();flack(x,0,20,16,16,[1,.9,.7],.1);for(const k of[-1,1])pol(RG(C),k*13.6*w,54,k*24,54,k*24,27,k*22.6*w,27,k*22.6*w,30,k*13.6*w,30);const yv=25,v=(54-yv)*.36;pol(RG(C),-v-1,54,v+1,54,0,yv-1.6);pol(RG(sn),-6.4,54,6.4,54,0,35);flack(x,0,48,5,7,mulc(sn,.45),.6);flack(x,0,40,1.4,5,mulc(sn,.5),.5);for(const k of[-1,1]){pol(ljus(.1),k*.2,35,k*6.2,52,k*9.6,49,k*6,39.4);lin("#000a",.35,k*.2,35,k*6,39.4,k*9.6,49);sy(k*.8,35.6,k*5.8,40);lin(RG(mulc(hx3(sp.vest[1]),.7)),.85,k*(v+.5),54,0,yv-1.4)}lin("#0008",.4,0,35,0,yv);lin(RG(mulc(hx3(sp.vest[1]),.6)),.5,.9,yv-1,.9,-8);for(const y of[20.5,14,7.5])knapp(-.2,y,1.15,"#2a1a10");for(const k of[-1,1]){x.fillStyle=RG(mulc(hx3(sp.vest[1]),.75));x.fillRect(k*9-3.6,11,7.2,1.3);lin("#0008",.3,k*9-3.6,10.9,k*9+3.6,10.9)}});
  sida(1,()=>{pol("#0000",0,0,1,0,1,1)})}
 else if(ty==="rock"){/* badlakanet: vikningen fram och veck, helt vitt utan märke */const vk=L=>{for(const[a,b,y0,y1]of L)lin(mörk(.62,.6),.45,a,y0,b,y1)};sida(0,()=>{lin(mörk(.4),.6,15,36,13.4,14,16,-24);vk([[-15,-12,6,-14],[-9,-8,4,-18],[-2,-3,3,-12],[5,4,4,-20],[-16,-12,33,24],[17,18,30,12]])});sida(1,()=>{vk([[-14,-12,28,4],[-5,-6,30,-10],[4,3,26,-14],[12,12,30,6]])})}
 else if(ty==="sweat"){sida(0,()=>{for(const k of[-1,1])flack(x,k*17,22,5,24,[0,0,0],.25);flack(x,0,30,13,12,[1,.95,.85],.05);x.strokeStyle=mörk(.5);x.lineWidth=.4;x.beginPath();x.moveTo(-8.6,51);x.quadraticCurveTo(0,43.2,8.6,51);x.stroke()});sida(1,()=>{som(-24,40,24,40)})}
 else if(ty==="tee"){const sn=hx3(sp.skin);sida(0,()=>{nyans();for(const k of[-1,1])flack(x,k*7,33,6,3.4,[1,.85,.95],.12);for(const k of[-1,1])lin(mörk(.55,.35),.6,k*13,40,k*8,30);lin(mörk(.55,.3),.6,-11,12,0,9,11,12);pol(RG(sn),-8,54,8,54,0,39.5);flack(x,0,50,7,6,mulc(sn,.5),.55);for(const k of[-1,1]){lin(mörk(.68),1.3,k*8.3,54,0,39);lin(mörk(.4,.8),.25,k*8.9,53.6,0,37.9)}});sida(1,()=>{nyans();lin(mörk(.6),1.2,-9,50,0,48.4,9,50);som(-24,40,24,40)})}
 if(sp.txt)for(const b_ of[0,1])sida(b_,()=>{const f=b_?7.6:3;x.save();x.translate(b_?0:6.6,b_?31:29);x.scale(1,-1);x.font=`900 ${f}px Arial,sans-serif`;x.textAlign="center";x.fillStyle="#dfe6ea";x.fillText(sp.txt,0,0);x.fillStyle="#c9d24a";x.fillRect(-24,b_?12:20,48,2.2);x.restore()});
 return cv}
/* ===== HIT BEHÖVER BYGGTRÅDARNA ===== */
