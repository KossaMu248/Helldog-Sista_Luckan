#!/usr/bin/env python3
"""Slår ihop src/ till en enda fil: dist/index.html"""
import hashlib
from pathlib import Path
R=Path(__file__).resolve().parent
ORDER=["head.html","data.js","folkform.js","lantform.js","draw.js","sculpt.js","beagle.js","djur.js","figur.js","roffemodell.js","hundmodell.js","landmodell.js","raggarbilmodell.js","popmodell.js","kvastmodell.js","flaskormodell.js","redskapsmodell.js","maskmodell.js","blmodell.js","sarmodell.js","folkmodell.js","logga.js","desoto.js","skogen.js","farhus.js","garage.js","gardliv.js","gardhus.js","dagstart.js","utur.js","gardmark.js","skogstig.js","styggbilder.js","roffebilder.js","handstil.js","styggbok.js","roffebok.js","styggen.js","kallarbod.js","rejvet.js","svampen.js","torget.js","kyrkbacken.js","gravar.js","byn.js","byhinder.js","tornet.js","dag.js","vader.js","kunder.js","vagn.js","skylten.js","moral.js","main.js","ljudbild.js","stadsmusik.js","pausmeny.js","forsta.js","fobild.js","slakt.js","polis.js","dass.js","pantern.js","nemesis.js","klick.js","rader.js","pub.js","publjud.js","pubwc.js","bordsprat.js","danser.js","butik.js","benny.js","rus.js","ruskund.js","nattliv.js","folk.js","servering.js","kajen.js","snack.js","minns.js","gatliv.js","rusliv.js","grupper.js","akut.js","gruppliv.js","kompisar.js","fylla.js","lucka.js","live.js","chatt.js","borje.js","satan.js","viskning.js","kommun.js","telefonhand.js","telefon.js","aterliv.js","kundval.js","lantfolk.js","raggare.js","monaansikte.js","popogon.js","klader.js","kyla.js","pubinre.js","fordon.js","nattstad.js","innetak.js","pubgfx.js","kyrkinre.js","kyrkgfx.js","takgfx.js","takinne.js","torngfx.js","bygge.js","bygfx.js","bygront.js","kyrkfasad.js","byinne.js","byhusgfx.js","soppkok.js","bydjurgfx.js","ruminre.js","avdelning.js","biogfx.js","elden.js","slutgfx.js","himmel.js","blodbad.js","avratt.js","vagnprylar.js","grillhand.js","gatgfx.js","hundar.js","tacke.js","kvast.js","redskap.js","flaskor.js","maskg.js","lagor.js","gfx.js","ui.js","zoom.js","film.js","scenplats.js","sagan.js","bio.js","minneslucka.js","meddelanden.js","efterspel.js","fest.js","gubben.js","stugminne.js","ingen.js","bydjur.js","banksits.js","kyrkliv.js","resval.js","byliv.js","gravliv.js","gravsteg.js","sjukhus.js","nervos.js","taket.js","byhus.js","lockelser.js","sluten.js","slutfilm.js","hogvagljud.js","hogvag.js","slutA.js","sikte.js","slutB.js","testmeny.js","boot.js"]
(R/"dist").mkdir(exist_ok=True)
# versionen är innehållets eget nummer: samma källkod ger samma version, och three.js hämtas aldrig från en gammal kopia
delar=[(R/"src"/f).read_text(encoding="utf-8") for f in ORDER]
start=(R/"src/start.js").read_text(encoding="utf-8")
three=(R/"vendor/three.min.js").read_bytes()
bygge=hashlib.sha256(("".join(delar)+start).encode()+three).hexdigest()[:8]
out="".join(delar).replace("/*START*/",start.replace("__BYGGE__",bygge)).replace("__BYGGE__",bygge)+"\n</script></body></html>\n"
(R/"dist/index.html").write_bytes(out.encode("utf-8"))
(R/"dist/three.min.js").write_bytes(three)
(R/"dist/handstil-LICENSE.txt").write_bytes((R/"vendor/handstil-LICENSE.txt").read_bytes())
(R/"dist/skyltar-LICENSE.txt").write_bytes((R/"vendor/skyltar-LICENSE.txt").read_bytes())
(R/"dist/three-LICENSE.txt").write_bytes((R/"vendor/three-LICENSE.txt").read_bytes())
print("dist/index.html",len(out),"tecken, version",bygge)
