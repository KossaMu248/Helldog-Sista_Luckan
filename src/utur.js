/* ===== UT UR STAN: kapitel 4 tar Roffe till gården och Kyrkbacken utan att det står som mål =====
   Målen i kapitlet säger bara hur många kunder. Resten händer honom: första dagen är gatan uppgrävd och vagnen får stå på gården, en senare dag somnar han i busskuren och vaknar vid Kyrkbacken.
   Den som redan hittat dit själv skickas inte dit igen. S.utur: {gard, kyrk: arbetsdagen det hände, vant: han valde gården den dagen, man: 1 = mannen vid vagnen ska visas, 2 = visad}.
   morgon() anropas av start() innan dagen sparas, så att "Börja om" ger samma morgon. I tester sker inget utan window.UTURTEST */
const UTURK={kap:4,klar:23*60/* då är gatan hel igen */};
const UTUR=(()=>{
 let nu=null;const s_=()=>S.utur=S.utur&&typeof S.utur==="object"?S.utur:{},av=()=>window.TEST&&!window.UTURTEST||S.epilog||S.kap<UTURK.kap||S.tak.vak||S.vak!=null||S.sov;
 /* vad som väntar nästa morgon */
 function kommer(){if(av())return null;const u=s_();if(u.gard===S.night)return"gard";if(S.bil&&!S.vad&&!u.gard)return"gard";if(!S.kb.besok&&(!u.kyrk||u.kyrk===S.night)&&S.night>=KYBK.fran)return"kyrk";return null}
 function morgon(){nu=kommer();const u=s_();if(nu==="gard"){u.gard=S.night;S.omr="skog";S.vomr=null}else if(nu==="kyrk"){if(S.omr==="skog"&&!u.vant&&!u.kyrk){u.vant=1;return nu=null}u.kyrk=S.night;if(S.omr==="skog")S.vomr=null;S.omr="stad"}return nu}
 const gravs=()=>!!S.utur&&S.utur.gard===S.night&&iSkog()&&G.time<UTURK.klar,tills=()=>kl(visTid(UTURK.klar));
 const gardFilm=()=>[{svart:1,r:"Kornhamn är uppgrävt",r2:`Vattenläcka. Klart ${tills()}, säger lappen. Vagnen får stå någon annanstans så länge.`,d:4.2}];
 /* kapitlet slutar med att någon står kvar vid vagnen. Han säger ingenting än */
 const manKvar=()=>!!S.utur&&S.utur.man===1&&!iSkog()&&!vagnBorta();
 function manFilm(){S.utur.man=2;return[{w:"roffe",z:44,dy:-2.5,bg:"gryning",ry:.4,mood:"lugn",t:"Vi har stängt."},{w:"sista",z:86,dy:-17,bg:"gryning",ry:0,arm:"down",arm2:"down",d:3.4,tyst:1},{w:"roffe",z:44,dy:-2.5,bg:"gryning",ry:.4,mood:"lugn",t:"Jaha. Stå där då."}]}
 return{kommer,morgon,gravs,tills,gardFilm,manKvar,manFilm,klart(){s_().man=1},get nu(){return nu}}})();
