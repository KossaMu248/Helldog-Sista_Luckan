// Steg 1 av 2: hämtar folkets grundformer ur spelet (src/sculpt.js) utan skrovel, hår, skägg och krage, i fint nät, så att Blender har något att bygga på.
// node verktyg/folk/exportera.js <mapp>   Sedan: python3 verktyg/folk/folk.py <mapp>
// Kräver bara node: formerna räknas ut utan webbläsare. Ändras mått i sculpt.js eller figurerna i data.js ska båda stegen köras om.
const fs=require('fs'),path=require('path'),R=path.resolve(__dirname,'../..'),ut=process.argv[2]||'.';fs.mkdirSync(ut,{recursive:true});
const kod=['data','folkform','draw','sculpt','beagle','djur','figur'].map(f=>fs.readFileSync(`${R}/src/${f}.js`,'utf8')).join('\n')
 .replace('VK=RITAD?.22:1','VK=0')
 .replace('lo[i]-=cs*2.2;hi[i]+=cs*2.2','lo[i]-=3;hi[i]+=3')/* annars kapas ryggen av */
 .replace('sf=sp.hs==="crop"','sf=sp.sf||sp.hs==="crop"')/* kraftigt ansikte utan håret */
 .replace('ring=(r,th,y0,y1,cut)=>({','ring=(r,th,y0,y1,cut)=>self.UK?{b:[0,30,0,.1,30.1,.1],f:()=>99}:({');/* kragarna byggs i Blender */
const pre=`const window={GROV:.62},self=window,matchMedia=()=>({matches:false}),document={body:{}},THREE={BufferGeometry:class{constructor(){this.a={}}setAttribute(k,v){this.a[k]=v}setIndex(i){this.i=i}},Float32BufferAttribute:class{constructor(v){this.v=v}}};\n`;
const post=`\nself.UK=self.HELT=1;const g_=g=>{g=[g].flat()[0];return{p:g.a.position.v,i:g.i}},U={huvud:{},sp:{},bal:{},arm:{},ben:{},hand:0};
const ALLA_={...Object.fromEntries(Object.entries(TY).map(([k,t])=>[k,t.sp]))};for(const k of Object.keys(SP))ALLA_[k]=SP[k];Object.assign(ALLA_,FFORM);for(const k in ALLA_){const s=ALLA_[k];if(!s.bl||s.bl!==k)continue;const fem=!!s.fem||/long|bun|bob/.test(s.hs);RITAD=1;U.huvud[k]=g_(humanHead({...s,fem,sf:s.hs==="crop",hs:"shaved",hat:undefined,hc:undefined,must:undefined,goat:undefined,skagg:undefined,horn:0}));RITAD=0;U.sp[k]={...s,n:s.n,fem}}
for(const[n,s]of Object.entries(KITREF)){const R=humanParts(s);U.bal[n]=g_(R.torso);U.arm[n]={up:g_(R.up),fo:g_(R.fo)}}
for(const[n,s]of Object.entries(KITBEN)){const R=humanParts(s);U.ben[n]={th:g_(R.th),sh:g_(R.sh)}}
/* kläder som bara en person har (pa i data.js) mäts mot den kroppen */U.pa={};for(const k in ALLA_)if(ALLA_[k].pa){const s=ALLA_[k];U.pa[k]=g_(humanParts({...s,ac:0}).torso);U.sp[k]=U.sp[k]||{...s,n:""}}
return JSON.stringify(U)`;
const u=new Function(pre+kod+post)();fs.writeFileSync(ut+'/folk.json',u);const o=JSON.parse(u);
for(const k of['huvud','bal'])for(const n in o[k])console.log(k,n,o[k][n].p.length/3);
