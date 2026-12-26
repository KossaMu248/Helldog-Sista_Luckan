/* ===== RITNING ===== */
const W=2400,H=540,WX=1180,INK="#15100f";
const rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],cl=(v,a,b)=>v<a?a:v>b?b:v;
function sr(s){return()=>{s=(s*16807)%2147483647;return s/2147483647}}
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
function cv(w,h,k){const c=document.createElement("canvas");c.width=w*k;c.height=h*k;const x=c.getContext("2d");x.scale(k,k);return[c,x]}
const TUNNA={X:514,Z:-206};/* vattentunnan, där Roffe kan kyla ner sig */
/* gatans ändar i spelmått (x). Husen fortsätter en bit utanför */
const GA0=-240,GA1=2740;
/* gränderna (x från, till) leder upp från gatan till bakgatan. BAK är bakgatans djup i Z, HUSF husens framkant */
const GRAND=[[330,470],[1290,1450],[2310,2450]],BAK=[-800,-556],HUSF=-225;
/* trottoaren: kantstenen går vid Z -148, stenen är TRO hög och bryts av gränderna. markH är markens höjd, med ett mjukt steg vid kanten */
const TRO=6.5,markH=(X,Z)=>Z>-142||Z<-236||GRAND.some(g=>X+WX>g[0]&&X+WX<g[1])?0:TRO*Math.min(1,(-142-Z)/9);
/* bilarna: halva längden och halva bredden. BILZ är polisbilens körfält, TAXI den parkerade bilen */
const BILM=[150,54],BILZ=92,TAXI={X:-582,Z:-93};
const PLATSER={pant:{X:-1245,Z:-196},kikare:{X:-1190,Z:396},brunn:{X:1370,Z:235},affisch:{X:1345,Z:-176}};/* de nya platserna, X och Z i världsmått */
const LAMPS=[190,560,940,1480,1780,2120,-150,2480,2750];
const SIGNS=[[60,190,"#6b2f2a","Sista rundan","#f3b657"],[690,170,"#24405c","Nätkafé","#a3c9b6"],[1500,190,"#7a5a1c","Kebabkompaniet","#efe9d6"],[1770,170,"#2e4a3c","Grossen","#efe9d6"],[2080,230,"#3c4652","Kommunens hus","#efe9d6"]];
function burger(c,x,y,s=1){c.save();c.translate(x,y);c.scale(s,s);c.lineWidth=2;c.strokeStyle=INK;const R=(yy,h,f,r,w=22)=>{c.fillStyle=f;c.beginPath();c.roundRect(-w/2,yy,w,h,r);c.fill();c.stroke()};R(2,6,"#c98a45",[1,1,5,5]);R(-1,4,"#5b2f1e",2,25);R(-3,2.5,"#7faa4a",1,24);R(-12,9,"#d99a50",[10,10,2,2]);c.fillStyle="#f6e3b8";for(const p of[[-5,-8],[0,-10],[5,-7]])c.fillRect(p[0],p[1],2,1.3);c.restore()}
