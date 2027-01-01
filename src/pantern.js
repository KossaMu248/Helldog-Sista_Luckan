/* ===== SMÄLLEN ===== */
/* smäll(c): Roffe slår över disken. G.smack är läget, smackTick() flyttar armen och huvudet, R3.draw ritar Roffe efter G.smack. Används av nemesis.js */
function*smäll(c){yield()=>c.gone||!P.sp.dog&&!G.slakt&&!G.combo&&!G.kok&&!G.lag&&!(G.hell>0)&&P.in&&at(c);if(c.gone)return false;P.lock=true;P.goal=null;P.mov=false;P.fuck=0;P.act=null;P.actT=P.drink=0;
 const s=G.smack={c,t:0,x:CK[0],x0:CK[0],z:0,h:0,lean:0,ry:.2,hit:0};yield()=>s.t>=1.75||G.smack!==s;slutSmack(s);return true}
function slutSmack(s){if(G.smack===s)G.smack=null;P.lock=false;CK[0]=s.x;const c=s.c;c.pos3=null;c.lean=c.hdx=c.twist=c.shake=0;c.mood="ledsen";renderCook()}
function smackTick(dt){slagTick(dt);const s=G.smack;if(!s)return;const c=s.c,cX=c.x-WX,cZ=Z0(c.y),t=s.t+=dt,j=(a,b)=>{const u=cl((t-a)/(b-a),0,1);return u*u*(3-2*u)};
 /* 0-.42 laddar, .42-.52 slår, står kvar, .95-1.5 drar tillbaka armen */
 s.x=s.x0+(cl(cX+16,LA.r0+4,LA.r1-18)-s.x0)*j(0,.36);CK[0]=s.x;const slag=cl((t-.42)/.1,0,1),bak=j(.95,1.5);s.h=slag*(1-bak);s.lean=(-.14*j(0,.38)*(1-slag)+.6*slag)*(1-bak);s.z=50*slag*(1-bak);s.ry=Math.atan2(cX-s.x,cZ-CK[2]);
 if(t>=.5&&!s.hit){s.hit=1;G.shake=16;noise(.09,1500,.6);noise(.2,240,.6,.01);tone(130,.22,"square",.22,42);tone(70,.35,"sawtooth",.2,34,.02);say(c,"AJ!",{lv:4,d:1});c.arm=c.arm2="shrug";c.mood="rasande";for(const a of G.queue)if(a!==c)a.jump=.8}
 const k=t-.5;if(k<0){const i=j(0,.4);c.lean=.26*i;c.pos3=[cX,0,cZ-14*i]}else{const u=cl(k/.13,0,1),r=j(.95,1.7),q=u*(1-r);c.shake=-.95*q;c.hdx=-.42*q;c.twist=-.45*q;c.lean=.26*(1-u)-.3*q;c.pos3=[cX,0,cZ-14*(1-u)+22*q]}
 if(k>.55&&!s.hand){s.hand=1;c.arm="palm";c.arm2="down"}}