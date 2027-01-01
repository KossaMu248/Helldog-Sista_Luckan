// Steg 1 av 2: hämtar figurernas grundformer ur spelet (src/sculpt.js) utan skrovel, i fint nät, så att Blender har något att bygga på.
// node verktyg/blender/exportera.js <mapp>   (kräver playwright). Sedan: python3 verktyg/blender/bygg.py roffe|hund|sats|kund <mapp>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const R=path.resolve(__dirname,'../..'),ut=process.argv[2]||'.';fs.mkdirSync(ut,{recursive:true});
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(String(e)));
// bara de filer som byggtrådarna använder: inget av spelet startar
let kod=['data','folkform','draw','sculpt','beagle','djur','figur'].map(f=>fs.readFileSync(`${R}/src/${f}.js`,'utf8')).join('\n');
const byt=(a,c)=>{if(kod.split(a).length!==2)throw new Error('hittar inte i sculpt.js: '+a);kod=kod.replace(a,()=>c)};
byt('VK=RITAD?.22:1','VK=0');
// hunden utan horn, öron, tofsar, tänder, halsband och taggar: de byggs i Blender
byt('add(CP(k*9,9,-3,k*15.5,14.5,-6,4.2,1),1.6,FUR);add(CP(k*6.8,11,0,k*9.5,18.5,-1.5,4.7,4.1),1.4,HORN);add(CP(k*9.5,18.5,-1.5,k*17,22.3,-.5,4.1,3.3),1.6,HORN);add(CP(k*17,22.3,-.5,k*23.5,19.8,1.2,3.2,2),1.6,HORN);add(CP(k*23.5,19.8,1.2,k*27.6,23.4,2,1.9,.5),1.2,HORN);','');
byt('for(let i=0;i<7;i++){const y=6-i*3.1','for(let i=0;i<0;i++){const y=6-i*3.1');byt('for(let i=0;i<4;i++)add(CP(k*8,-6-i*1.6','for(let i=0;i<0;i++)add(CP(k*8,-6-i*1.6');
byt('for(let i=0;i<5;i++)add(CP(0,12.5-i*2.6','for(let i=0;i<0;i++)add(CP(0,12.5-i*2.6');byt('add(CP(0,12,5,1,17.2,2.5,2.3,.4),1,FUR);','');byt('const tooth=(k,z,l,r)=>add(','const tooth=(k,z,l,r)=>0&&add(');
byt('jw.push([CP(k*3.2,-7.6,20.6,k*3.3,-3.6,21.4,1.2,.25),.2,BONE]);for(let i=0;i<4;i++)jw.push(','for(let i=0;i<0;i++)jw.push(');
byt('for(let i=0;i<14;i++){const a=i/14*6.283+.2','for(let i=0;i<0;i++){const a=i/14*6.283+.2');byt('t.push([collar,.4,"#9c2119"]);for(let i=0;i<9;i++)','for(let i=0;i<0;i++)');
byt(',[CP(k*5,0,-5,k*8.5,3.5,-9,2.6,.4),1,FUR],[CP(k*6,-5,-5,k*10,-3,-8,2.4,.4),1,FUR],[CP(k*5,-10,-4,k*8.6,-8,-7.5,2.2,.4),1,FUR]','');
const KUNDER=['meny','simon','bengt','sture','viktor'];
const u=await p.evaluate(([kod,KUNDER])=>{const pre=`const window={GROV:.62,HELA:1},self=window,matchMedia=()=>({matches:false}),THREE={BufferGeometry:class{constructor(){this.a={}}setAttribute(k,v){this.a[k]=v}setIndex(i){this.i=i}},Float32BufferAttribute:class{constructor(v){this.v=v}}};\n`;
 return new Function(pre+`const KUNDER=${JSON.stringify(KUNDER)};\n`+kod+`\nconst f=R=>{const U={};for(const k in R)for(const g of[R[k]].flat().slice(0,1))U[k]={p:g.a.position.v,c:g.a.color.v,m:g.a.mt.v,i:g.i};return JSON.stringify(U)},R=humanParts(SP.roffe);RITAD=1;/* huvudet utan skägg */R.head=humanHead({...SP.roffe,goat:undefined});RITAD=0;
/* satsen: ärmar och byxben i normalstorlek, en gång per sort (sats.py). partCache töms, annars blandas sorterna ihop */
const S={},tag=(n,sp,L)=>{for(const k in partCache)delete partCache[k];const Q=humanParts({n:"sats",w:1,skin:"#cccccc",coat:"#808080",leg:"#808080",hair:"#333333",hs:"shaved",v:9,...sp});for(const k of L)S[n+k]=Q[k]};
tag("blixt_",{kind:"zip"},["up","fo"]);tag("lang_",{kind:"long"},["up","fo"]);tag("kavaj_",{kind:"suit"},["up","fo"]);tag("dun_",{kind:"zip",ty:"dun"},["up","fo"]);tag("vid_",{kind:"vest",vest:["#808080","#808080"]},["up","fo"]);
tag("byx_",{kind:"zip"},["th","sh"]);tag("fin_",{kind:"suit"},["th","sh"]);
/* de första kunderna: skallen utan hår och mössa, och bålen (kund.py) */
const K={},KS={};for(const n of KUNDER){const sp=TY[n]?TY[n].sp:SP[n];for(const k in partCache)delete partCache[k];RITAD=1;K[n+"_head"]=humanHead({...sp,hs:"shaved",hat:undefined,must:undefined,goat:undefined,skagg:undefined});RITAD=0;K[n+"_torso"]=humanParts(sp).torso;KS[n]=JSON.parse(JSON.stringify(sp))}
const ks=JSON.parse(f(K));ks.sp=KS;return{roffe:f(R),hund:f(dogParts()),sats:f(S),kund:JSON.stringify(ks)}`)()},[kod,KUNDER]);
for(const n in u){fs.writeFileSync(`${ut}/bas_${n}.json`,u[n]);const o=JSON.parse(u[n]);console.log(n,Object.entries(o).filter(([k,v])=>v.p).map(([k,v])=>k+' '+v.p.length/3).join(', '))}await b.close()})();
