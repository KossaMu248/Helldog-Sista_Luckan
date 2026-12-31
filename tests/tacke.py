"""Täckena: ingen kropp sticker upp genom en filt, i sjukhuset, sovrummet, på loftet och på Kyrkbacken. Kör: python3 tests/tacke.py"""
from common import *
T='''()=>{window.TEST=1;requestAnimationFrame=()=>0;document.getElementById('nytt').click();const fel=[],ut=[];
 const matt=t=>{let n=0;for(const q of R3.TACKE.L){let o=q.mesh,v=1;for(;o;o=o.parent)if(!o.visible)v=0;if(!v||!q.o.vem())continue;const r=R3.TACKE.sticker(q);if(!r||!r.n)continue;n++;ut.push(t+' '+r.n+'/'+r.ut+' '+r.mest);if(r.mest>1.5||r.ut>r.n*.01)fel.push(t+' sticker upp '+JSON.stringify(r))}return n};
 const film_=id=>{BIO.provSpela(id,{tyst:1});let f=-1,n=0;for(let i=0;i<3000&&FILM&&n<8;i++){const s=FILM.L[FILM.i];if(s&&FILM.i!==f&&FILM.t>.7){f=FILM.i;if(!s.svart){render();n+=matt(id.slice(6,20)+' '+f)}}if(s&&s.val&&FILM.t>.4){filmVal(0);continue}filmTick(.1);if(i%4===0)render()}if(FILM)BIO.styr('ut');$('sheet').hidden=true;unsheet();mode='spel';if(n<4)fel.push(id+': inget täcke')};
 film_('SATAN_HOSPITAL_VISIT');film_('SATAN_DESPERATION_BEDROOM');
 const dag=n=>{S=Object.assign(S0(),{night:n,kap:3,cash:2000});S.film={hund:1,kent:1,pant:1,mask:1,borje:1};S.dag=nyDag();$('sheet').hidden=true};const ga=n=>{for(let i=0;i<n;i++){G.spawnT=1e9;G.nemCd=1e9;update(.05);if(i%4===0)render()}};
 dag(6);S.tak.vak=1;start();G.tl=[];G.iz=1;let m=0;for(let i=0;i<4;i++){ga(16);render();m+=matt('loftet '+i)}if(!m)fel.push('loftet: inget täcke');
 dag(4);S.kb.besok=3;start();G.tl=[];G.iz=1;MORAL.handla('eldOskyldig',{c:{id:'trev',sp:TY.trev.sp},id:'x'});for(const e of S.moral.history)if(/^eld/.test(e.actionType)&&!e.npcId)e.npcId='trev';KYBL.ak();KYBL.framme&&KYBL.framme();KYBL.dorr('sjuk');P.x=WX+KYB.rum.sjuk.X+110;P.y=412-280/KZ;ga(40);render();if(!matt('kyrkbacken'))fel.push('kyrkbacken: inget täcke');
 return JSON.stringify({fel,ut})}'''
with sync_playwright() as p:
    b,pg=page(p,{'width':640,'height':360},alla=True);print(pg.evaluate(T));b.close()
