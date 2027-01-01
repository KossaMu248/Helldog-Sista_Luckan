/* ===== LÅGORNA OCH RÖKEN =====
   Formerna är gjorda i Blender (verktyg/blender/mask.py: laga, rok). Används av vagnen när gasmasken är på (gfx.js) och av elden i slut A (elden.js, slutgfx.js).
   LAGOR({sc,NL,NR}): en instansierad yta för alla lågor och en för all rök, så två ritanrop oavsett hur mycket det brinner.
   En låga är [X, Y, Z, bredd, höjd, styrka 0-1, platt]. Platt ligger längs en fasad, annars vänder den sig mot kameran. Tre sorter, tre lager färg i varje.
   Lågorna slickar uppåt i shadern: smala vågor vandrar från foten till spetsen. De hoppar aldrig mellan bilder.
   Röken: borja(), puff(x,y,z,storlek,vridning,färg,opacitet) så många som behövs, klar(). Puffar försvinner genom att bli mindre, aldrig genom att blinka bort */
const LAGDEL=BLMOD(MASKDEL);
function LAGOR({sc,NL=40,NR=40,ordn=6}){const g0=LAGDEL("laga"),g=new THREE.InstancedBufferGeometry(),n=g0.attributes.position.count,P=g0.attributes.position.array,L=new Float32Array(n),Q=new Float32Array(n*3),mt=g0.attributes.mt.array;for(let i=0;i<n;i++){L[i]=Math.round(mt[i]*10);Q[i*3]=P[i*3]/50;Q[i*3+1]=P[i*3+1]/50;Q[i*3+2]=P[i*3+2]/50}
 g.setAttribute("position",new THREE.BufferAttribute(Q,3));g.setAttribute("lg",new THREE.BufferAttribute(L,1));g.setIndex(g0.index);const aP=new THREE.InstancedBufferAttribute(new Float32Array(NL*4),4),aS=new THREE.InstancedBufferAttribute(new Float32Array(NL*4),4);g.setAttribute("aP",aP);g.setAttribute("aS",aS);g.instanceCount=0;
 const bl={transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.SrcAlphaFactor,blendDst:THREE.OneMinusSrcAlphaFactor,blendSrcAlpha:THREE.ZeroFactor,blendDstAlpha:THREE.OneMinusSrcAlphaFactor},U={t:{value:0},am:{value:1}};
 const m=new THREE.ShaderMaterial({uniforms:U,side:2,depthWrite:false,...bl,vertexShader:`attribute vec4 aP,aS;attribute float lg;uniform float t;varying vec3 vC;void main(){float s=floor(lg/3.+.01),l=lg-s*3.,q=aP.w;
  if(abs(s-floor(q*2.999))>.5){gl_Position=vec4(2.,2.,2.,1.);return;}
  float y=position.y,a=q*6.2831+l*.55,st=aS.z,x=position.x;if(fract(q*7.)>.5)x=-x;
  /* slicket: en våg som vandrar uppåt, och spetsen som sträcker sig och drar ihop sig */
  x*=1.+(.20*sin(y*8.-t*8.5+a)+.09*sin(y*15.-t*13.+a*2.))*smoothstep(.05,.45,y);
  x+=(sin(y*3.4-t*4.1+a)*.13+sin(y*6.3-t*7.3+a*1.7)*.05)*y*(.5+y)*(1.-.15*l);
  float h=y*(1.+(.16*sin(t*5.3+a)+.10*sin(t*9.1+a*2.3))*y)*(.62+.38*st);
  vec3 r=normalize(vec3(viewMatrix[0][0],0.,viewMatrix[2][0]));if(aS.w>.5)r=vec3(1.,0.,0.);vec3 f=vec3(-r.z,0.,r.x);if(aS.w>.5)f=vec3(0.,0.,1.);
  vec3 w=aP.xyz+r*x*aS.x*(.7+.3*st)+vec3(0.,h*aS.y,0.)+f*position.z*min(aS.x,40.)*.5;
  vC=l<.5?mix(vec3(1.05,.20,.03),vec3(.62,.05,.02),smoothstep(.25,1.,y)):l<1.5?mix(vec3(1.45,.62,.06),vec3(1.2,.34,.03),smoothstep(.1,.8,y)):mix(vec3(1.75,1.5,.72),vec3(1.6,1.02,.2),smoothstep(.05,.5,y));
  gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,fragmentShader:`uniform float am;varying vec3 vC;void main(){gl_FragColor=vec4(vC,.97*am);}`}),lag=new THREE.Mesh(g,m);lag.frustumCulled=false;lag.castShadow=false;lag.layers.set(1);lag.renderOrder=ordn;lag.visible=false;sc.add(lag);
 /* röken: runda bullar i tre toner, med eldens färg underifrån */
 const r0=LAGDEL("rok"),rg=new THREE.InstancedBufferGeometry(),rp=r0.attributes.position.array.map(v=>v/50);rg.setAttribute("position",new THREE.BufferAttribute(rp,3));rg.setAttribute("normal",r0.attributes.normal);rg.setIndex(r0.index);const bP=new THREE.InstancedBufferAttribute(new Float32Array(NR*4),4),bC=new THREE.InstancedBufferAttribute(new Float32Array(NR*4),4),bR=new THREE.InstancedBufferAttribute(new Float32Array(NR*2),2);rg.setAttribute("bP",bP);rg.setAttribute("bC",bC);rg.setAttribute("bR",bR);rg.instanceCount=0;
 const rm=new THREE.ShaderMaterial({uniforms:{},depthWrite:true,...bl,vertexShader:`attribute vec4 bP,bC;attribute vec2 bR;varying vec3 vN;varying vec4 vC;varying float vG;void main(){float c=cos(bR.x),s=sin(bR.x);vec3 p=position,n=normal;p.xz=vec2(c*p.x+s*p.z,-s*p.x+c*p.z);n.xz=vec2(c*n.x+s*n.z,-s*n.x+c*n.z);float k=bR.x*.7,e=cos(k),d=sin(k);p.xy=vec2(e*p.x-d*p.y,d*p.x+e*p.y);n.xy=vec2(e*n.x-d*n.y,d*n.x+e*n.y);vN=n;vC=bC;vG=bR.y;gl_Position=projectionMatrix*viewMatrix*vec4(bP.xyz+p*bP.w,1.);}`,
  fragmentShader:`varying vec3 vN;varying vec4 vC;varying float vG;void main(){vec3 n=normalize(vN);float l=dot(n,normalize(vec3(.35,.8,.48)));vec3 c=vC.rgb*(l>.62?1.5:l>.12?1.1:.72);/* elden under lyser upp buken */c+=vec3(1.1,.34,.06)*vG*smoothstep(.1,-.7,n.y);gl_FragColor=vec4(c,vC.a);}`}),rok=new THREE.Mesh(rg,rm);rok.frustumCulled=false;rok.castShadow=false;rok.layers.set(1);rok.renderOrder=ordn-1;rok.visible=false;sc.add(rok);let nr=0;
 return{lag,rok,U,lagor(A,am=1){U.t.value=(RM?T*.35:T)%600;U.am.value=am;const k=Math.min(NL,A.length);g.instanceCount=k;lag.visible=k>0;for(let i=0;i<k;i++){const a=A[i],fr=a[7]??((a[0]*.37+a[2]*.113+a[3]*.071+i*.379)%1+1)%1;aP.setXYZW(i,a[0],a[1],a[2],fr);aS.setXYZW(i,a[3],a[4],a[5],a[6]?1:0)}aP.needsUpdate=aS.needsUpdate=true},
  borja(){nr=0},puff(x,y,z,s,v,c,a=.9,glod=0){if(nr>=NR||s<=.5)return;bP.setXYZW(nr,x,y,z,s*.5);bC.setXYZW(nr,c.r,c.g,c.b,a);bR.setXY(nr,v,glod);nr++},klar(){rg.instanceCount=nr;rok.visible=nr>0;bP.needsUpdate=bC.needsUpdate=bR.needsUpdate=true}}}
