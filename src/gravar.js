/* ===== KYRKOGÅRDEN: gravarna =====
   En person per sten. n namnet, a åren, t det som står, r vad Roffe säger, f formen (GRAVG i kyrkfasad.js), l lutning. Inga namn två gånger, och ingen är någon på riktigt.
   Det man gör här ligger i gravliv.js. Gösta, Evert, Rut, de tomma korsen, Pihl med klockan och den öppna graven har egna platser i KYB (kyrkbacken.js) */
const GRAVAR=[
 {n:"ELSA VIKSTRÖM",a:"1871–1958",t:"HON HANN MED TÅGET",r:"Grattis. Och hit gick det.",f:"rund"},
 {n:"KARL-OSKAR BERG",a:"1889–1961",t:"SKULLE BARA BYTA EN PROPP",r:"Proppen håller än.",f:"spets"},
 {n:"SIGRID ÖHMAN",a:"1902–1977",t:"SPARADE DET FINA PORSLINET",r:"Till vad? Till det här.",f:"bok"},
 {n:"FABRIKÖR A. WETTERLUND",a:"1848–1919",t:"ÄGDE HALVA STADEN",r:"Fick två kvadratmeter. Med utsikt mot parkeringen.",f:"obelisk"},
 {n:"BRÖDERNA LUNDH",a:"1901–1983 · 1904–1983",t:"TALADE INTE MED VARANDRA",r:"De ligger rygg mot rygg. Någon har mätt.",f:"dubbel"},
 {n:"DAGNY MALM",a:"1915–1999",t:"LÄMNADE INGET RECEPT",r:"Det är det värsta jag har läst.",f:"rund"},
 {n:"TANDLÄKARE E. ROOS",a:"1896–1970",t:"GAPA INTE",r:"Han fick sista ordet. Ingen annan kunde prata.",f:"spets"},
 {n:"ELVIRA NORÉN",a:"1860–1944",t:"VÄNTAR PÅ HJALMAR",r:"Han är alldeles intill. Säg inget.",f:"hjarta"},
 {n:"HJALMAR NORÉN",a:"1858–1951",t:"SKYNDADE INTE",r:"Sju år. Det var en lång omväg.",f:"hjarta"},
 {n:"POSTILJON G. HOLM",a:"1912–1979",t:"RETUR AVSÄNDAREN",r:"Stämpeln är på riktigt. Den sitter i stenen.",f:"tavla"},
 {n:"MÄRTA SUNDIN",a:"1927–2003",t:"SA ATT DET DROG",r:"Det drar fortfarande, Märta. Du hade rätt.",f:"rund"},
 {n:"OKÄND MAN",a:"1934",t:"HITTADES I EN KÖ",r:"Han stod sist. Han står kvar.",f:"tra"},
 {n:"URMAKARE I. FALK",a:"1880–1953",t:"KLOCKAN 14.10",r:"Punktlig in i det sista. Inte en minut till.",f:"spets"},
 {n:"HULDA OCH ASTOR KVIST",a:"1893–1971 · 1890–1972",t:"KUNDE INTE ENAS OM STENEN",r:"Hälften granit, hälften marmor. De delade på räkningen också.",f:"delad"},
 {n:"FOLKSKOLLÄRINA T. BERGGREN",a:"1873–1962",t:"RÄTTADE ALLA",r:"Det är stavfel på stenen. Hon ligger där nere och lider.",f:"rund"},
 {n:"SNICKARE J. ASP",a:"1866–1931",t:"GJORDE KISTAN SJÄLV",r:"Den blev för kort. Han ligger med knäna uppe.",f:"tra"},
 {n:"GUNNAR ”BLIXTEN” ÅS",a:"1920–1948",t:"STOD UNDER EKEN",r:"Eken klarade sig.",f:"pelare"},
 {n:"VERA LIND",a:"1931–2011",t:"FRÅGA INTE",r:"Äntligen någon som förstår.",f:"rund"},
 {n:"KAMRER O. STÅHL",a:"1899–1966",t:"DIFFERENS: 1 KRONA",r:"Han letar än. Den ligger på stenen. Någon har varit elak.",f:"tavla"},
 {n:"ALMA PÅ BACKEN",a:"1840–1938",t:"BLEV NITTIOÅTTA AV ILSKA",r:"Då finns det hopp.",f:"klippa"},
 {n:"SPELMAN PETRUS",a:"1851–1909",t:"KUNDE EN LÅT",r:"Hela byn kunde den. Mot sin vilja.",f:"lyra"},
 {n:"KORPRAL B. HJELM",a:"1878–1902",t:"HOPPADE FÖRST",r:"Någon måste. Det behövde inte vara han.",f:"kors"},
 {n:"ANNA-GRETA FORS",a:"1908–1989",t:"HADE KÖTTBULLAR I FRYSEN",r:"De hittade dem. Begravningen blev en timme försenad.",f:"rund"},
 {n:"MJÖLNARE S. DAMM",a:"1855–1920",t:"NU ÄR DET NÄSTAS TUR",r:"Han tittar på mig. Stenen, alltså.",f:"kvarn"},
 {n:"TELEFONIST I. BORG",a:"1910–1990",t:"KOPPLAR …",r:"Var god dröj.",f:"spets"},
 {n:"FAMILJEN ÅKERLUND",a:"FEM STYCKEN",t:"OSAMS ÄN",r:"Man hör det när det är vindstilla.",f:"bred"},
 {n:"ARVID TJÄDER",a:"1890–1971",t:"HADE RÄTT",r:"Om vad? Det står inte. Det är det som är så typiskt.",f:"klippa"},
 {n:"DOKTOR L. WIK",a:"1861–1926",t:"DET ÄR INGET FARLIGT",r:"Han sa det till alla. Till slut till sig själv.",f:"obelisk"},
 {n:"TYRA OCH TAGE",a:"1922–2006 · 1921–2006",t:"VI TOG SAMMA BUSS",r:"… Ja. Det är så man ska åka.",f:"dubbel"},
 {n:"KANTOR W. BÄCK",a:"1869–1940",t:"FÖR HÖGT, FÖR SNABBT",r:"Så dog han också. Tornet är högt.",f:"kors"}];
/* var de står: fem rader på båda sidor om gången. Elvira och Hjalmar bredvid varandra */
[[1702,-330],[1786,-330],[1870,-330],[1954,-330],[2208,-690],[1870,-420],[2292,-330],[2124,-330],[2208,-330],[2376,-330],[1702,-420],[1954,-420],[2124,-420],[2208,-420],[2376,-420],[1702,-510],[1786,-510],[1954,-510],[2124,-510],[2124,-764],[1786,-600],[1870,-600],[1954,-600],[2124,-600],[1702,-690],[1786,-690],[1870,-690],[1954,-690],[2124,-690],[1954,-764]].forEach(([x,z],i)=>Object.assign(GRAVAR[i],{i,x,z,l:((i*37)%11-5)*.012}));
KYB.sten=GRAVAR.map(g=>[g.x,g.z,g.i]);for(const g of GRAVAR)KYB.H.push([g.x,g.z,g.f==="bred"||g.f==="dubbel"?25:17,8]);KYB.H.push([KYB.gosta[0],KYB.gosta[1],17,7],[KYB.pihl[0],KYB.pihl[1],22,9],[KYB.lutar[0],KYB.lutar[1],20,9],[KYB.rut[0]+44,KYB.rut[1]+34,15,6]);
