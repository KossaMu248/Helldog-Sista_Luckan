/* ===== LACKEN PÅ ROFFES DESOTO =====
   Rosten, rödmönjan, rinnmärkena och dörrspringorna, målade efter ägarens foton av bilen. Sidorna är olika: höger bakskärm har stora bruna flagor, vänster har rödmönja runt tanklocket och längs framskärmens rygg.
   En bild med fem fält: vänster sida, höger sida (spegelvänd, så att text går att läsa), ovansidan, nosen och aktern. falt(normalen, mittens x och z) säger vilket fält en yta hör till (huvens och luckans sidor räknas till ovansidan, så att skärmarnas rost inte hamnar där), uv() var i bilden en punkt ligger.
   desoto.py läser samma bild (lack.png) när bilen visas i Blender. Fläckarna: [fält, sort, mitten, mitten, halva bredden, halva höjden] i bilens mått. */
const DESLACK=(()=>{const W=436,H=568,SIDA=154,TOPP=308,ANDE=458;
 const falt=(x,y,z,X,Z)=>y>.74?2:Math.abs(x)>.62?(x<0?3:4):Math.abs(Z)<46&&(X>130||X<-100)?2:Z>0?0:1,
  rum=[(x,y)=>[x+218,SIDA-y],(x,y)=>[218-x,2*SIDA-y],(x,y,z)=>[x+218,TOPP+75+z],(x,y,z)=>[z+75,ANDE+108-y],(x,y,z)=>[z+235,ANDE+108-y]],
  uv=(f,x,y,z)=>{const[a,b]=rum[f](x,y,z);return[a/W,1-b/H]};
 const FL=[
  [0,"mon",188,58,27,12],[0,"mon",150,67,36,5],[0,"mon",84,46,6,14],[0,"mon",-34,34,24,8],[0,"mon",38,30,28,6],[0,"mon",-128,76,58,6],[0,"mon",-190,66,11,12],[0,"rost",200,42,12,9],[0,"rost",10,25,84,4],[0,"rost",-96,32,12,9],
  [1,"rost",148,58,48,13],[1,"rost",108,56,20,13],[1,"rost",188,54,20,13],[1,"mon",100,66,12,6],[1,"mon",190,67,16,5],[1,"rost",0,25,94,5],[1,"rost",-140,77,44,3],[1,"rost",-186,57,10,9],[1,"rost",-94,31,12,8],
  [2,"mon",-132,39,66,7],[2,"mon",-186,38,14,9],[2,"mon",166,60,38,8],[2,"rost",146,-60,44,8],[2,"mon",176,-58,18,5],[2,"rost",192,36,12,7],[2,"rost",192,-36,12,8],[2,"rost",-140,-36,40,3],
  [3,"mon",0,65,37,13,15],[3,"rost",0,54,-30,24,4],[3,"rost",0,40,48,14,6],[4,"mon",0,62,47,17,15],[4,"rost",0,44,42,15,10],[4,"rost",0,45,-42,15,10],[4,"rost",0,34,0,44,5]];
 /* brus: jämnt mellan heltalen, tre lager */const T=new Float32Array(65536);{let s=7919;for(let i=0;i<65536;i++){s=(s*16807)%2147483647;T[i]=s/2147483647*2-1}}
 const n1=(x,y)=>{const a=Math.floor(x),b=Math.floor(y),u=x-a,v=y-b,p=u*u*(3-2*u),q=v*v*(3-2*v),h=(i,j)=>T[(i&255)+((j&255)<<8)],c=h(a,b),d=h(a,b+1);return(c+(h(a+1,b)-c)*p)*(1-q)+(d+(h(a+1,b+1)-d)*p)*q},br=(x,y)=>n1(x,y)*.55+n1(x*2.3+9,y*2.3+4)*.3+n1(x*5.1+31,y*5.1+17)*.2;
 /* en flagnad fläck. Kanten på lacken är ljus mot fläcken och mörk utanför, därför ser den tjock ut */
 const flack=(D,bw,bh,S,f,l)=>{const sort=l[1],[cx,cy]=f<3?(f===2?rum[2](l[2],0,l[3]):rum[f](l[2],l[3],0)):rum[f](0,l[3],l[4]),rx=f<3?l[4]:l[5],ry=f<3?l[5]:l[6],o=[0,SIDA,TOPP,ANDE,ANDE,H],y0=Math.max(f<3?o[f]:ANDE,cy-ry*1.5),y1=Math.min(f<3?o[f+1]:H,cy+ry*1.5),x0=Math.max(f===4?158:0,cx-rx*1.5),x1=Math.min(f===3?152:W,cx+rx*1.5);
  for(let py=Math.floor(y0*S);py<y1*S;py++)for(let px=Math.floor(x0*S);px<x1*S;px++){const x=px/S,y=py/S,i=(py*bw+px)*4;if(px<0||py<0||px>=bw||py>=bh)continue;const d=((x-cx)/rx)**2+((y-cy)/ry)**2,m=.86-d+(n1(x*.11,y*.15)*.75+n1(x*.3+9,y*.36)*.38+n1(x*.9+31,y*.9)*.14)*1.5;if(m<-.09)continue;
   if(m<0){D[i]*=.45;D[i+1]*=.45;D[i+2]*=.45;continue}const k=br(x*.33+50,y*.33),g=br(x*.55,y*.62+70);
   let c;if(sort==="rost"){if(k>.3&&m>.12){/* öar av lack som sitter kvar */if(k<.35){D[i]=14;D[i+1]=11;D[i+2]=10}continue}c=g>.22?[176,120,66]:g>-.02?[132,78,38]:g>-.3?[96,52,27]:[60,34,22];if(br(x*.12+20,y*.12)>.3)c=[150,62,40]}
   else c=k>.36?[112,62,36]:g>.28?[190,86,66]:g>-.2?[158,54,38]:[124,40,30];
   if(m<.07)c=[206,178,150];D[i]=c[0];D[i+1]=c[1];D[i+2]=c[2]}};
 return{W,H,falt,uv,SIDA,mala(c,S,q){c.fillStyle="#17181d";c.fillRect(0,0,W,H);
   for(const f of[0,1]){const P=(x,y)=>rum[f](x,y,0),X=x=>P(x,0)[0],Y=y=>P(0,y)[1];c.save();c.beginPath();c.rect(0,f*SIDA,W,SIDA);c.clip();c.fillStyle="#22252d";c.fillRect(0,Y(83),W,4);c.fillStyle="#0a0b0d";c.fillRect(0,Y(26),W,26);
    /* rinnmärken: smuts och mossa som regnet dragit ner */for(let i=0;i<120;i++){const x=-196+q()*400,y=84-q()*12-(x>84?12:0),l=8+q()*36,g=c.createLinearGradient(0,Y(y),0,Y(y-l)),k=q()<.6?"#59604c":"#7d8078";g.addColorStop(0,k+"00");g.addColorStop(.25,k+(q()<.5?"66":"3a"));g.addColorStop(1,k+"00");c.fillStyle=g;c.fillRect(X(x),Y(y),.5+q()*1.3,l)}
    /* saltet har tagit nederkanten */const s=c.createLinearGradient(0,Y(42),0,Y(22));s.addColorStop(0,"#4a2f1a00");s.addColorStop(1,"#4a2f1ac0");c.fillStyle=s;c.fillRect(0,Y(42),W,42);c.restore()}
   /* ovansidan: smuts i fåran mellan huven och skärmarna */{const g=(z,k)=>{const y=TOPP+75+z,h=c.createLinearGradient(0,y-5,0,y+5);h.addColorStop(0,k+"00");h.addColorStop(.5,k+"90");h.addColorStop(1,k+"00");c.fillStyle=h;c.fillRect(20,y-5,118,10)};g(36,"#4d3a26");g(-36,"#3c3a2c")}
   const t=c.getTransform();c.setTransform(1,0,0,1,0,0);const bw=Math.round(W*S),bh=Math.round(H*S),I=c.getImageData(0,0,bw,bh);for(const l of FL)flack(I.data,bw,bh,S,l[0],l);/* små stenskott överallt */for(let k=0;k<420;k++){const i=((q()*bh|0)*bw+(q()*bw|0))*4,a=q()<.5?[150,72,46]:[120,112,100];for(const j of[i,i+4,i+bw*4])if(j+2<I.data.length){I.data[j]=a[0];I.data[j+1]=a[1];I.data[j+2]=a[2]}}c.putImageData(I,0,0);c.setTransform(t);
   for(const f of[0,1]){const P=(x,y)=>rum[f](x,y,0),dra=(L,k,w)=>{c.strokeStyle=k;c.lineWidth=w;c.beginPath();L.forEach((p,i)=>c[i?"lineTo":"moveTo"](...P(...p)));c.stroke()};c.lineJoin="round";
    /* dörrarna: bakdörren har gångjärnen bak, handtagen sitter bredvid varandra */for(const L of[[[-78,88],[-80,62],[-80,30],[-76,25.5],[-7,24.5],[-6,88]],[[-4.6,88],[-4.6,24.5],[60,25],[65,30],[65,88]]])dra(L,"#050506",1.5);for(const x of[-77.4,-3])dra([[x,86],[x,30]],"#3a3e46",.7);
    /* repor */for(let i=0;i<9;i++){const x=-170+q()*330,y=40+q()*38,l=8+q()*26;dra([[x,y],[x+l*.5,y+q()*2-1],[x+l,y+q()*5-2]],q()<.5?"#6c6f72aa":"#8a8d8e77",.35)}}}}})();
