#!/usr/bin/env python3
"""Slår ihop src/ till en enda fil: dist/index.html"""
from pathlib import Path
R=Path(__file__).resolve().parent
ORDER=["head.html","data.js","draw.js","sculpt.js","beagle.js","figur.js","logga.js","desoto.js","skogen.js","farhus.js","gardliv.js","gardmark.js","skogstig.js","styggbilder.js","styggbok.js","styggen.js","rejvet.js","dag.js","vader.js","kunder.js","vagn.js","moral.js","main.js","ljudbild.js","pausmeny.js","forsta.js","fobild.js","slakt.js","polis.js","pantern.js","nemesis.js","pub.js","butik.js","nattliv.js","fylla.js","lucka.js","live.js","borje.js","satan.js","kommun.js","telefonhand.js","telefon.js","pubgfx.js","biogfx.js","slutgfx.js","hundar.js","gfx.js","ui.js","film.js","sagan.js","bio.js","sluten.js","testmeny.js","boot.js"]
(R/"dist").mkdir(exist_ok=True)
out="".join((R/"src"/f).read_text(encoding="utf-8") for f in ORDER)+"\n</script></body></html>\n"
(R/"dist/index.html").write_text(out,encoding="utf-8")
print("dist/index.html",len(out),"tecken")
