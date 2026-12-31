/* ===== ZOOMEN: mushjulet drar kameran närmare eller längre bort =====
   Bara spelets egen kamera, även i sluten. Filmer, samtal och närbilder har sina egna avstånd och påverkas inte (upptagen i nu()): kameran går mjukt tillbaka efteråt.
   Mushjulet, två fingrar på en styrplatta, eller + och -. Nollan eller ett tryck på mushjulet ställer tillbaka. Valet sparas i sistaluckan.zoom, utanför spelet */
const ZOOMK={min:.68,max:2.4,steg:.0011,knapp:1.16,mjuk:9};
const ZOOM=(()=>{const N="sistaluckan.zoom",gr=v=>Math.max(ZOOMK.min,Math.min(ZOOMK.max,v));let m=1,u=1,sT=0;try{const v=+localStorage.getItem(N);if(v>0)m=u=gr(v)}catch(e){}
 const satt=v=>{m=gr(v);/* fastnar lite vid det vanliga avståndet, så att det är lätt att hitta tillbaka */if(Math.abs(m-1)<.03)m=1;clearTimeout(sT);sT=setTimeout(()=>{try{localStorage.setItem(N,m.toFixed(3))}catch(e){}},400)},
  kan=()=>(mode==="spel"||mode==="final")&&$("sheet").hidden;
 /* rullar man över något som går att rulla (chatten, listor) är det listan som ska röra sig */
 const rullar=e=>{for(let n=e.target;n&&n!==document.body&&n.nodeType===1;n=n.parentElement)if(n.scrollHeight>n.clientHeight+2&&/auto|scroll/.test(getComputedStyle(n).overflowY))return true;return false};
 addEventListener("wheel",e=>{if(!kan()||rullar(e))return;e.preventDefault();/* rader, sidor och bildpunkter ger samma fart, och ett enda ryck kan inte hoppa hela vägen */const d=e.deltaY*(e.deltaMode===1?33:e.deltaMode===2?400:1)*(e.ctrlKey?6:1);satt(m*Math.exp(-Math.max(-160,Math.min(160,d))*ZOOMK.steg))},{passive:false});
 addEventListener("mousedown",e=>{if(e.button===1&&kan()&&!rullar(e)){e.preventDefault();satt(1)}});
 addEventListener("keydown",e=>{if(e.ctrlKey||e.metaKey||e.altKey||!kan()||/INPUT|TEXTAREA/.test(e.target.tagName||""))return;if(e.key==="+"||e.code==="NumpadAdd")satt(m*ZOOMK.knapp);else if(e.key==="-"||e.code==="NumpadSubtract")satt(m/ZOOMK.knapp);else if(e.key==="0"&&!e.repeat)satt(1)});
 return{satt,get mal(){return m},get u(){return u},/* varje bildruta, från draw(). upptagen: kameran har ett eget avstånd just nu */nu(dt,upptagen){const v=upptagen?1:m;u+=(v-u)*Math.min(1,(dt||0)*ZOOMK.mjuk);if(Math.abs(u-v)<.0015)u=v;return u}}})();
