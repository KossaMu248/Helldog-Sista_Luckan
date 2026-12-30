/* ===== HIMLEN: ritas bakom allt i filmbilderna och i bakgrunden till närbilderna =====
   HIMG(K) anropas från init3() i gfx.js. En enda yta över hela bilden, längst bort. Riktningen räknas ur kameran, så att molnen ligger stilla när kameran rör sig.
   Den läser samma värden som allt annat (VU: dagsljus, kväll, väta, slutens färger) och vädrets moln. Tecknad som resten: hårda kanter och få steg, aldrig mjuka toningar i molnen.
   Alfa 0 är tecknet till pm att det är himmel: ingen tusch, inget dis. Spelets egen kamera ser alltid nedåt, där är den släckt */
function HIMG(K){const{sc,VU}=K,U={him:VU.him,dag:VU.dag,vrm:VU.vrm,fin:VU.fin,blx:VU.blx,mln:{value:.9},tid:{value:0},land:{value:0}};
 const m=new THREE.ShaderMaterial({uniforms:U,depthTest:true,depthWrite:false,fog:false,blending:THREE.NoBlending,
  vertexShader:`varying vec3 v;void main(){vec2 p=position.xy*2.;/* spelets kamera har inget djup: då räknas himlen som genom ett vanligt objektiv, annars strålar den ut från mitten */bool ort=projectionMatrix[3][3]>.5;float asp_=projectionMatrix[1][1]/projectionMatrix[0][0];vec3 e=ort?vec3(p.x*.40*asp_,p.y*.40,-1.):vec3(p.x/projectionMatrix[0][0],p.y/projectionMatrix[1][1],-1.);v=e*mat3(viewMatrix);gl_Position=vec4(p,.99999,1.);}`,
  fragmentShader:`varying vec3 v;uniform vec3 him,fin;uniform float dag,vrm,blx,mln,tid,land;
  float H(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13);}
  float N(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(H(i),H(i+vec2(1.,0.)),f.x),mix(H(i+vec2(0.,1.)),H(i+vec2(1.,1.)),f.x),f.y);}
  float F(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*N(p);p=p*2.07+vec2(17.3,9.1);a*=.5;}return s;}
  /* rundade molntoppar: cirklar i rader, som man ritar dem för hand */
  float puff(vec2 p,float r){float b=-1.;for(int i=0;i<7;i++){float k=float(i),x=(k-3.)*.34,R=r*(.62+.38*sin(k*2.4+1.))*(1.-.09*abs(k-3.));b=max(b,R-length(p-vec2(x,R*.35)));}return min(b,p.y+.10);}
  void main(){vec3 d=normalize(v);float h=d.y,a=atan(d.x,-d.z);vec3 c;
   float g=clamp(h*1.9,0.,1.);
   /* natten: stadens sken vid taken, blåsvart uppåt */
   vec3 n=mix(mix(vec3(.092,.090,.118),vec3(.062,.078,.100),land),vec3(.030,.042,.074),pow(g,.7));n+=vec3(.105,.052,.018)*(1.-land*.8)*pow(1.-g,5.);
   vec3 q=mix(him*1.10+vec3(.03),him*vec3(.62,.72,.86),pow(g,.8));q=mix(q,mix(vec3(.72,.40,.24),him*.75+vec3(.05,.03,.05),pow(g,.6)),vrm*.75);
   float dk=clamp(max(dag*2.,vrm*.9),0.,1.);c=mix(n,q,dk);
   /* stjärnor och måne i gluggarna */
   float t=tid*.006;vec2 p=d.xz/(max(h,.0)+.20)*1.25+vec2(t,t*.35);float w=F(p),tk=mix(.62,.35,clamp(mln,0.,1.)),dj=w-tk;
   if(dag<.2){vec2 s=vec2(a*26.,h*30.),i=floor(s);float r=H(i+3.);vec2 o=fract(s)-vec2(.25+.5*H(i+9.),.25+.5*H(i+21.));float st=step(.80-.12*land,r)*step(length(o),.035+.045*H(i+5.));c+=vec3(.42,.46,.52)*st*(.6+.4*sin(tid*1.3+r*60.))*smoothstep(.05,.3,h);
    vec3 M=normalize(vec3(-.42,.44,-.78));float md=length(d-M);c=mix(c,vec3(.115,.135,.17),(1.-smoothstep(.05,.42,md))*.55);if(md<.062)c=vec3(.50,.53,.52)-.10*step(.56,N((d.xy-M.xy)*42.));}
   /* molnen i tre steg, med ljusare undersida närmast staden */
   float s1=smoothstep(0.,.006,dj),s2=smoothstep(.085,.091,dj+.03*(F(p*3.1)-.5)),s3=smoothstep(.17,.176,dj);
   vec3 k1=mix(mix(vec3(.082,.090,.118),vec3(.070,.084,.100),land)+vec3(.075,.038,.016)*(1.-land)*pow(1.-g,3.),him*1.02+vec3(.05,.05,.045)+vec3(.34,.12,-.02)*vrm,dk);
   vec3 k2=mix(k1*.74,him*.80,dk),k3=mix(k1*.56,him*.66,dk);
   float sy=smoothstep(-.01,.05,h);c=mix(c,k1,s1*sy);c=mix(c,k2,s2*sy);c=mix(c,k3,s3*sy);
   c+=blx*vec3(.35,.40,.50)*(.4+.6*w);
   /* slut A: rök som lyser underifrån av det som brinner */
   if(fin.x>.001){float f=F(d.xz/(max(h,0.)+.14)*1.1+vec2(tid*.018,-tid*.010)),e=pow(1.-g,2.2);vec3 A=mix(vec3(.052,.040,.046),vec3(.36,.095,.035),e);A=mix(A,mix(vec3(.030,.025,.030),vec3(.155,.045,.026),e),smoothstep(.44,.446,f));A=mix(A,mix(vec3(.018,.016,.020),vec3(.075,.026,.020),e),smoothstep(.56,.566,f));c=mix(c,A,fin.x);}
   /* Heavendog: hela himlen är med. Strålar från horisonten, runda moln med tuschkant och små stjärnor av socker */
   if(fin.y>.001){vec3 B=mix(vec3(.98,.80,.56),vec3(.95,.62,.66),smoothstep(.0,.26,h));B=mix(B,vec3(.62,.58,.86),smoothstep(.20,.52,h));B=mix(B,vec3(.30,.52,.84),smoothstep(.46,.95,h));
    float r=atan(d.x*1.0,h+.10),sv=r*5.5+fin.z*.05;B=mix(B,B*1.05+vec3(.09,.07,.03),step(.5,fract(sv))*(1.-smoothstep(.25,.95,h))*.8);
    /* två varv regnbåge i bandform, mjukt vågiga */float bw=h-.60-.05*sin(a*3.+fin.z*.25);if(abs(bw)<.045){float b=floor((bw+.045)/.018);vec3 R=b<1.?vec3(.86,.46,.52):b<2.?vec3(.93,.70,.42):b<3.?vec3(.90,.86,.52):b<4.?vec3(.50,.76,.58):vec3(.48,.60,.86);B=mix(B,R,.55);}
    for(int i=0;i<3;i++){float L=float(i),z=1.+L*.55,H0=.13+L*.19;vec2 u=vec2(a*(2.3-L*.35)+fin.z*.012*(1.+L*.6)+L*.7,(h-H0)*(5.2-L*.9));float ix=floor(u.x);vec2 o=vec2(fract(u.x)-.5,u.y);float j=H(vec2(ix+4.,L*13.+2.));o.y+=(j-.5)*.36+.02*sin(fin.z*.6+j*20.);if(j<.24)continue;float b=puff(o*vec2(2.7,1.9),.42+.14*j);if(b>-.028)B=vec3(.30,.17,.30);if(b>0.){B=vec3(1.,.965,.93);if(o.y<.02+.05*sin(o.x*14.+j*9.))B=vec3(.97,.78,.83);if(o.y<-.045+.03*sin(o.x*11.+j*5.))B=vec3(.80,.66,.88);}}
    vec2 s=vec2(a*13.,h*14.),i=floor(s),f=abs(fract(s)-vec2(.3+.4*H(i+2.),.5));float tw=.09*(.5+.5*sin(fin.z*1.7+H(i)*40.));if(H(i+7.)>.80&&h>.34&&min(f.x,f.y)<.016&&max(f.x,f.y)<tw)B=vec3(1.,.98,.86);c=mix(c,B,fin.y);}
   gl_FragColor=vec4(c,0.);}`});
 const o=new THREE.Mesh(new THREE.PlaneGeometry(1,1),m);o.frustumCulled=false;o.renderOrder=-50;o.layers.set(1);o.visible=false;o.raycast=()=>{};sc.add(o);
 const stad=[];return{o,stad,pa(v,land){/* stadens mörka utkant hör inte hemma i Heavendog */const b=!(v&&VU.fin.value.y>.4);for(const p of stad)if(!b||p.dolt_){p.visible=b;p.dolt_=!b}o.visible=v;if(!v)return;U.mln.value=VAD.nu.moln;U.tid.value=RM?0:T;U.land.value=land?1:0}}}
