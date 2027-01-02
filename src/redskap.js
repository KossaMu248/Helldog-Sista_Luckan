/* ===== REDSKAP MED LÅNGT SKAFT: spaden, yxan och högaffeln =====
   Alla som gräver, hugger och hässjar: Roffe, Verner och Evald. Formerna ligger i redskapsmodell.js (REDDEL), gjorda i Blender med verktyg/blender/redskap.py: arbetsänden på 0, skaftet uppåt, framsidan +z.
   Redskapet styr händerna, aldrig tvärtom (samma sätt som kvasten). Posen ger bara var redskapet är, i figurens egna mått (x vänster, y upp från marken, z framåt):
   a.red={k:"spade"|"yxa"|"grep", a:[arbetsänden], b:[en punkt åt det håll skaftet går], c:[vart framsidan vänder sig], g:[övre handen, nedre handen] mätt från arbetsänden, jord:1}.
   Då sitter båda händerna på skaftet i varje bild: når en arm inte fram flyttas hela redskapet närmare. Tummarna pekar mot arbetsänden, och den övre handen på spaden håller om tvärpinnen.
   REDS.nyckel() gör en rörelse av lägen: [tid, a, b, c, g, lean, twist]. REDS.kast() är jorden som flyger. */
const RED_L={spade:91.6,yxa:72,grep:116},REDK={grav:2.5,/* sekunder per spadtag */hugg:1.5,/* per hugg */ho:1.9};
const REDS=(()=>{const mj=u=>u*u*(3-2*u),lp=(a,b,u)=>a.map((v,i)=>v+(b[i]-v)*u);
 const nyckel=(k,N,t)=>{const d=N[N.length-1][0];t=(t%d+d)%d;let i=0;while(i<N.length-2&&t>=N[i+1][0])i++;const p=N[i],q=N[i+1],r=cl((t-p[0])/(q[0]-p[0]),0,1),u=q[7]?r*r:mj(r);return{red:{k,a:lp(p[1],q[1],u),b:lp(p[2],q[2],u),c:lp(p[3],q[3],u),g:lp(p[4],q[4],u)},lean:p[5]+(q[5]-p[5])*u,twist:p[6]+(q[6]-p[6])*u}};
 /* [tid, arbetsände, skaftets håll, framsida, händer, lutning, vridning, 1 = slår till] */
 const FRAM=[0,.3,1],GRAV=[[0,[4,10,52],[-25,72,28],FRAM,[90,42],.1,0],[.3,[4,16,50],[-25,78,30],FRAM,[90,42],.04,0],[.55,[4,-9,46],[-22,66,30],FRAM,[90,42],.3,0,1],[.95,[4,-5,54],[-14,64,0],[0,.8,.6],[90,40],.4,0],[1.35,[10,34,66],[-20,54,-10],[0,1,.1],[90,36],.1,.1],[1.7,[62,62,44],[-16,46,6],[.1,1,.2],[90,36],-.04,.42],[1.95,[66,58,36],[-16,46,6],[.9,.5,.1],[90,36],0,.46],[2.5,[4,10,52],[-25,72,28],FRAM,[90,42],.1,0]];
 const HUGG=[[0,[-26,96,8],[2,46,30],[.5,-.5,.75],[68,46],-.06,-.3],[.45,[-40,112,-14],[0,62,28],[.5,.1,.85],[68,48],-.16,-.5],[.56,[-14,112,56],[-2,66,34],[.2,-.4,.9],[68,54],.02,-.1,1],[.7,[10,26,62],[-4,46,10],[.45,-.75,.5],[68,57],.38,.26,1],[1,[9,28,61],[-4,48,10],[.45,-.75,.5],[68,56],.36,.24],[1.5,[-26,96,8],[2,46,30],[.5,-.5,.75],[68,46],-.06,-.3]];
 const HO=[[0,[6,8,64],[-42,56,-20],[0,1,0],[104,62],.28,0],[.35,[6,4,74],[-42,46,-16],[0,1,0],[104,62],.4,0,1],[.95,[8,84,62],[-40,40,0],[0,.5,-.8],[104,60],-.08,.05],[1.25,[8,94,66],[-40,46,2],[0,.9,.4],[104,60],-.04,.05],[1.9,[6,8,64],[-42,56,-20],[0,1,0],[104,62],.28,0]];
 const POT=[[0,[6,14,44],[-22,78,26],FRAM,[90,42],.06,0],[.22,[6,18,42],[-22,82,28],FRAM,[90,42],.02,0],[.42,[6,-10,40],[-20,66,28],FRAM,[90,42],.3,0,1],[.8,[6,-3,46],[-16,52,2],[0,.8,.6],[90,40],.38,0],[.95,[6,14,44],[-22,78,26],FRAM,[90,42],.06,0]];
 const jord=[];
 /* yxan över axeln när han går: bara högerhanden */const bar=()=>({k:"yxa",a:[-17,113,-26],b:[-20,71,34],c:[.1,.6,-.8],g:[62,62],en:1});
 return{jord,nyckel,bar,slip:t=>({red:{k:"yxa",a:[4+Math.sin(t*2.2)*2.4,42,43],b:[-14,64,8],c:[.1,-.72,.68],g:[62,16]},lean:.2+.02*Math.sin(t*9),twist:.05,hdx:.28}),dra:t=>{const u=Math.pow(Math.abs(Math.sin(t*2.6)),.6);return{red:{k:"yxa",a:[0,26,44],b:[0,60,10-u*3],c:[0,-.9,-.3],g:[68,46]},lean:.3-.42*u,ben:[-.3*u,.35*u,.2*u,.1],hdx:.2,mood:"arg"}},grav:t=>{const o=nyckel("spade",GRAV,t),f=t%2.5;o.red.jord=f>.75&&f<1.78?1:0;return o},hugg:t=>nyckel("yxa",HUGG,t),ho:t=>nyckel("grep",HO,t),/* potatisen på gården: två stick */pota:t=>nyckel("spade",POT,t),
  /* står och vilar med redskapet mot marken */vila:(k,h)=>({k,a:[h>0?16:-16,0,25],b:[h>0?9:-9,100,20],c:[0,0,1],g:k==="spade"?[90,66]:k==="yxa"?[70,60]:[84,62],h}),
  /* sort: 0 jord, 1 spån, 2 gnistor */kast(X,Y,Z,vx,vz,n=7,sort=0){for(let i=0;i<n;i++){if(jord.length>23)jord.shift();jord.push({X:X+rnd(-5,5),Y:Y+rnd(-3,4),Z:Z+rnd(-5,5),vx:vx*rnd(.75,1.25),vy:rnd(70,125),vz:vz*rnd(.7,1.3)+rnd(-10,10),s:sort===2?rnd(.4,.9):sort?rnd(.9,2.2):rnd(1.2,3.6),r:rnd(0,6),t:sort===2?rnd(.7,1):0,sort})}}}})();
function REDSKG({sc,mk,FF}){const del=BLMOD(REDDEL),V=()=>new THREE.Vector3(),S=V(),A=V(),B=V(),C=V(),X=V(),n=V(),f=V(),e=V(),p=V(),mi=new THREE.Matrix4(),mx=new THREE.Matrix4(),ut=[0,1].map(()=>({t:V(),n:[0,0,0],f:[0,0,0]}));const SP_=new THREE.MeshPhongMaterial({color:"#c9a46a",shininess:4}),GN_=new THREE.MeshBasicMaterial({color:"#ffb04a"});
 const KN=[0,-5.7,2.2];
 function satt(m,a){const r=a.red,M=m.rd||(m.rd={});let o=M[r.k];if(!o){o=M[r.k]=mk(del(r.k),FF,m.g);if(r.k==="spade"){o.jo=mk(del("jord"),FF,o)}}for(const k in M)M[k].visible=M[k]===o;if(o.jo)o.jo.visible=!!r.jord;const q=m.sp.short?.84:1;o.scale.setScalar(q);
  m.bod.updateMatrix();mi.copy(m.bod.matrix).invert();A.set(...r.a);S.set(...r.b).sub(A).normalize();const h=r.h||-1;/* vilken hand som är överst */
  C.set(...r.c);C.addScaledVector(S,-C.dot(S)).normalize();X.crossVectors(S,C);
  /* händernas platser. Når en arm inte fram följer redskapet med */
  for(let i=0;i<2;i++)ut[i].av=!!r.en&&m.arms[i].k!==h;const pos=i=>{const k=m.arms[i].k;return p.copy(A).addScaledVector(S,(k===h?r.g[0]:r.g[1])*q)};
  for(let v=0;v<4;v++)for(let i=0;i<2;i++){if(ut[i].av)continue;const ar=m.arms[i];e.copy(ar.s.position).applyMatrix4(m.bod.matrix);pos(i).sub(e);const l=p.length(),mxl=(m.L1+m.L2)*.985+4;if(l>mxl)A.addScaledVector(p,-(l-mxl)/l)}
  mx.makeBasis(X,S,C);o.quaternion.setFromRotationMatrix(mx);o.position.copy(A);
  m.arms.forEach((ar,i)=>{const u=ut[i],k=ar.k,ov=k===h,tv=ov&&r.k==="spade";u.t.copy(pos(i)).applyMatrix4(mi);
   /* tummens håll i kroppens mått, speglat så att båda händerna räknas som vänster */if(tv)B.copy(X).multiplyScalar(X.x*k>0?-1:1);else B.copy(S).negate();B.transformDirection(mi);B.x*=k;
   /* fingrarna fortsätter underarmen: från armbågen ungefär, aldrig längs skaftet */e.set(ar.s.position.x+k*6,ar.s.position.y-m.L1*.8,ar.s.position.z-4);f.copy(u.t).sub(e);f.x*=k;f.addScaledVector(B,-f.dot(B));if(f.lengthSq()<4)f.set(0,0,1).addScaledVector(B,-B.z);f.normalize();
   n.crossVectors(f,B);u.f[0]=f.x;u.f[1]=f.y;u.f[2]=f.z;u.n[0]=n.x;u.n[1]=n.y;u.n[2]=n.z;if(ar.hq){const z=ar.ha.scale.x;u.t.sub(e.set(...KN).multiplyScalar(z).applyQuaternion(ar.hq))}});
  return ut}
 const fl=Array.from({length:24},()=>{const o=mk(del("koka"),FF,sc);o.visible=false;return o});
 function rita(dt,me){const J=REDS.jord,M=[FF,SP_,GN_];for(let i=J.length;i--;){const p=J[i];p.t+=dt;if(p.t>1.3){J.splice(i,1);continue}if(p.y_)continue;p.vy-=330*dt;p.X+=p.vx*dt;p.Y+=p.vy*dt;p.Z+=p.vz*dt;const g=(p.golv??kbH(p.X,p.Z))+p.s*.4;if(p.vy<0&&p.Y<g){p.Y=g;p.y_=1}}fl.forEach((o,i)=>{const p=me?null:J[i];o.visible=!!p;if(!p)return;o.material=M[p.sort||0];o.castShadow=p.sort!==2;o.position.set(p.X,p.Y,p.Z);if(p.sort===1)o.scale.set(p.s*1.5,p.s*.4,p.s);else o.scale.setScalar(p.s*Math.min(1,(1.3-p.t)*5));o.rotation.set(p.r+(p.y_?0:p.t*7),p.r*2,p.r)})}
 return{satt,rita,del,bort(m){if(m.rd)for(const k in m.rd)m.rd[k].visible=false}}}
