#!/usr/bin/env python3
"""Gör src/handstil.js: riktiga handstilar till gästboken hos Styggen, inbakade så att spelet inte behöver någon annans server.
   Kräver: npm i @fontsource/<namn> i en mapp (första argumentet) och pip install fonttools brotli. Typsnitten är fria (SIL Open Font License), licensen ligger i vendor/handstil-LICENSE.txt"""
import sys,glob,base64,io
from fontTools.ttLib import TTFont
from fontTools import subset
R=sys.argv[1].rstrip('/')+'/node_modules/@fontsource/'
# id: typsnitt, storlek mot sidans text, ihopskriven (bokstäverna flyttas inte var för sig), bläck
H=[("roffe","nothing-you-could-do",1.3,0,"#22355f"),("belle","la-belle-aurore",1.62,1,"#1f3470"),("bage","over-the-rainbow",1.28,0,"#23262b"),("rasp","reenie-beanie",1.72,0,"#3f2a5a"),("skola","cedarville-cursive",1.24,1,"#23262b"),("prydlig","shadows-into-light-two",1.26,0,"#1f4a42"),("tuff","just-me-again-down-here",1.72,0,"#2a2a30"),("skiss","waiting-for-the-sunrise",1.42,0,"#4a4a52"),("krok","zeyada",1.72,1,"#1f3470"),("rund","gochi-hand",1.2,0,"#6a2a3a"),("fin","dawning-of-a-new-day",1.86,1,"#7a1420")]
T="".join(chr(c) for c in range(32,127))+"åäöÅÄÖéÉüÜ–…”’´§½"
ut,lic=[],[]
for id_,n,sz,ihop,bl in H:
    f=[f for f in glob.glob(R+n+'/files/*latin-*-normal.woff2') if 'latin-ext' not in f][0];t=TTFont(f);o=subset.Options();o.layout_features=["kern","liga"];o.flavor="woff2";o.name_IDs=[0,13,14];s=subset.Subsetter(o);s.populate(text=T);s.subset(t);b=io.BytesIO();t.flavor="woff2";t.save(b)
    ut.append(f' {id_}:{{s:{sz},i:{ihop},f:"{bl}",d:"{base64.b64encode(b.getvalue()).decode()}"}}');lic.append(n+"\n"+open(R+n+'/LICENSE').read())
KOD=open(__file__.replace('handstil.py','handstil.mall.js'),encoding='utf-8').read()
open('src/handstil.js','w',encoding='utf-8').write(KOD.replace('/*TYPSNITT*/',"{\n"+",\n".join(ut)+"}"))
open('vendor/handstil-LICENSE.txt','w',encoding='utf-8').write(("\n\n"+"="*70+"\n\n").join(lic));print(sum(len(x) for x in ut))
