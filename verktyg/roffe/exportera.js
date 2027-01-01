// Steg 1 av 2: hämtar Roffes grundformer ur spelet (src/sculpt.js) utan skrovel, i fint nät, så att Blender har något att bygga på.
// node verktyg/roffe/exportera.js <mapp>   (kräver playwright och att dist/ är byggd). Sedan: python verktyg/roffe/roffe.py <mapp>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const R=path.resolve(__dirname,'../..'),ut=process.argv[2]||'.';fs.mkdirSync(ut,{recursive:true});
const b=await chromium.launch(),p=await b.newPage();p.setDefaultTimeout(120000);p.on('pageerror',e=>console.log(String(e)));
// bara de filer som byggtrådarna använder: inget av spelet startar
const kod=['data','folkform','draw','sculpt','beagle','djur','figur'].map(f=>fs.readFileSync(`${R}/src/${f}.js`,'utf8')).join('\n').replace('VK=RITAD?.22:1','VK=0');
const u=await p.evaluate(kod=>{const pre=`const window={GROV:.62},self=window,matchMedia=()=>({matches:false}),THREE={BufferGeometry:class{constructor(){this.a={}}setAttribute(k,v){this.a[k]=v}setIndex(i){this.i=i}},Float32BufferAttribute:class{constructor(v){this.v=v}}};\n`;
 const fn=new Function(pre+kod+`\nconst R=humanParts(SP.roffe),U={};RITAD=1;/* huvudet utan skägg: skägget byggs i Blender */R.head=humanHead({...SP.roffe,goat:undefined});RITAD=0;for(const k in R)for(const g of[R[k]].flat().slice(0,1))U[k]={p:g.a.position.v,c:g.a.color.v,m:g.a.mt.v,i:g.i};return JSON.stringify(U)`);return fn()},kod);
fs.writeFileSync(ut+'/bas.json',u);const o=JSON.parse(u);for(const k in o)console.log(k,o[k].p.length/3,'punkter');await b.close()})();
