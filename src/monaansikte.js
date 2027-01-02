/* ===== MONAS ANSIKTE =====
   Ögon, ögonlock, fransar, bryn, läppar och tänder är riktiga former, gjorda i Blender (verktyg/blender/monaansikte.py, packade i landmodell.js). Sminket på huden målas av flortAnsikte() i figur.js.
   Varje del som rör sig finns i flera lägen med samma punkter: här blandas de. MONAAN(m,{mk,FF}) sätter dit delarna på huvudet, m.an3(s,dt) rör dem.
   s: mood, mun (0 stängd till 1,2), bl (blundar), vink (blundar med ena), lx (-1 till 1 åt sidan), ly (upp och ner), puss */
const MONAAN=(()=>{const del=BLMOD(LANDEL),K=k=>del("mona_"+k);
 /* lägen: [lock 0 öppet 1 stängt, bryn vänster i bild upp, bryn höger upp, arga bryn, glad mun, sur mun, putande mun] */
 const LAGE={flort:[.47,1,.15,0,0,0,0],glad:[.38,.75,.75,0,1,0,0],lugn:[.34,.15,.15,0,.12,0,0],irr:[.34,.35,0,.6,0,.7,0],arg:[.24,0,0,1,0,1,0],rasande:[.05,0,0,1,0,1,0],ledsen:[.5,.5,.5,0,0,.75,0],popp:[0,1,1,0,0,0,0]};
 const blanda=(ut,L,w,klot)=>{const n=ut.length,A=L[0];for(let i=0;i<n;i++){let v=A[i];for(let j=1;j<L.length;j++)if(w[j-1])v+=(L[j][i]-A[i])*w[j-1];ut[i]=v}
  /* ögonlocken glider på ögat, inte rakt igenom det */if(klot&&w[0]>.001&&w[0]<.999)for(let i=0;i<n;i+=3){const a=A,b=L[1],ra=Math.hypot(a[i],a[i+1],a[i+2]),rb=Math.hypot(b[i],b[i+1],b[i+2]),r=Math.hypot(ut[i],ut[i+1],ut[i+2])||1,q=(ra+(rb-ra)*w[0])/r;ut[i]*=q;ut[i+1]*=q;ut[i+2]*=q}};
 return(m,{mk,FF})=>{const g=new THREE.Group(),P=K("pos").attributes.position.array,EX=P[0],EY=P[1],EZ=P[2];m.hd.add(g);
  const rorlig=(lagen,far,klot)=>{const G=K(lagen[0]).clone(),L=lagen.map(l=>K(l).attributes.position.array),p=new Float32Array(L[0].length);p.set(L[0]);G.setAttribute("position",new THREE.BufferAttribute(p,3));G.setAttribute("normal",K(lagen[0]).attributes.normal.clone());const o=mk(G,FF,far);o.frustumCulled=false;let sist="";return{o,satt(w){const k=w.map(v=>v.toFixed(2)).join();if(k===sist)return;sist=k;blanda(p,L,w,klot);G.attributes.position.needsUpdate=true;G.computeVertexNormals();G.attributes.normal.needsUpdate=true}}};
  /* undre locket belyses som kinden under, annars ser det ut som en påse */const undre=K("undre").clone();{const P_=undre.attributes.position,N=undre.attributes.normal.clone();for(let i=0;i<N.count;i++){const x=P_.getX(i)*.11,l=Math.hypot(x,.12,1);N.setXYZ(i,x/l,.12/l,1/l)}undre.setAttribute("normal",N)}
  const vit=new THREE.MeshBasicMaterial({color:"#fffaf0"}),O=[-1,1].map(k=>{const h=new THREE.Group(),o=new THREE.Group();h.scale.x=k;g.add(h);o.position.set(EX,EY,EZ);h.add(o);const b=mk(K("oga"),FF,o);mk(undre,FF,o);const lock=rorlig(["lock","lockS"],o,1);
   /* ljuset i ögat sitter stilla när hon tittar åt sidan, på samma sida i båda ögonen */const gl=mk(new THREE.SphereGeometry(.4,10,8),vit,o,-k*.66,.66,3.17);gl.scale.z=.3;gl.castShadow=false;
   return{k,b,lock,gl,bryn:rorlig(["bryn","brynU","brynA"],h),s:0,u:0}});
  const lapp=rorlig(["lapp","lappO","lappG","lappS","lappP"],g),tand=mk(K("tand"),FF,g);tand.castShadow=false;
  const V=[.3,1,.1,0,0,0,0];let mu=0,pu=0,lx=0,ly=0;const mot=(a,b,f)=>Math.abs(b-a)<.004?b:a+(b-a)*f;
  m.an3=(s,dt)=>{const L=LAGE[s.mood]||LAGE.lugn,f=v=>1-Math.exp(-dt*v);for(let i=0;i<7;i++)V[i]=mot(V[i],L[i],f(9));mu=mot(mu,cl(s.mun>.05?s.mun:0,0,1.15),f(26));pu=mot(pu,s.puss||0,f(11));lx=mot(lx,s.lx||0,f(14));ly=mot(ly,s.ly||0,f(10));
   for(const e of O){const st=s.bl||s.vink&&e.k>0;e.s=mot(e.s,st?1:0,f(st?30:17));e.lock.satt([cl(V[0]+(1-V[0])*e.s-(e.k<0&&s.vink?.06:0),0,1)]);e.gl.visible=e.s<.45;e.b.rotation.set(-ly*.2,e.k*lx*.24+(-.035),0);/* brynet följer med ögat när hon blinkar */const upp=e.k<0?V[1]:V[2];e.bryn.satt([cl(upp*(1-V[3])-(s.vink&&e.k>0?.35*e.s:0),-.4,1.2),V[3]])}
   const o=Math.min(1,mu)*(1-.5*pu),q=1-o*.75;lapp.satt([o,V[4]*q*(1-pu),V[5]*q,cl(V[6]*q+pu,0,1)]);tand.visible=pu<.35&&(o>.12||V[4]*q>.3)};
  m.an3({mood:"lugn",mun:0},9);return m.an3}})();
