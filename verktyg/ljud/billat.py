"""Packar bilens låt (slut A) ur ägarens egen inspelning, verktyg/ljud/hogvag_original.mp3 (Besökstid, den långa versionen, 180 sekunder, 116 slag i minuten).
   blender -b -P verktyg/ljud/billat.py -- <mapp>     (Blender har både avkodare och mp3, ingen ffmpeg behövs)
   Låten ändras inte: radioljudet görs i spelet (hogvag.js). Här läggs bara skarven där den går runt, och filen packas i 128 kbit. Skriver <mapp>/billat.mp3 och src/hogvagljud.js."""
import sys,os,base64
import numpy as np, aud
UT=sys.argv[sys.argv.index('--')+1]; os.makedirs(UT,exist_ok=True); HAR=os.path.dirname(os.path.abspath(__file__)); ROT=os.path.dirname(os.path.dirname(HAR))
l=aud.Sound(f'{HAR}/hogvag_original.mp3'); SR=int(l.specs[0]); X=l.data().copy(); T=240/116; P0=.0135
IN,UTT=P0+8*T,P0+80*T                                                  # efter åtta takter slår gitarrerna till, efter åttio går den tillbaka dit: sista takterna tonar ut i originalet
a,b,c=int(IN*SR),int(UTT*SR),int(.04*SR); k=np.linspace(0,1,c,dtype=np.float32)[:,None]
X[b-c:b]=X[b-c:b]*(1-k)+X[a-c:a]*k; Y=np.vstack([X[:b],X[a:a+SR]])      # en sekund till, så att skarven aldrig hamnar i filens slut
aud.Sound.buffer(np.ascontiguousarray(Y,np.float32),SR).write(f'{UT}/billat.mp3',SR,2,aud.FORMAT_S16,aud.CONTAINER_MP3,aud.CODEC_MP3,128000)
s=base64.b64encode(open(f'{UT}/billat.mp3','rb').read()).decode()
open(f'{ROT}/src/hogvagljud.js','w',newline='\n').write(f'/* Bilens låt i slut A: ägarens egen inspelning, packad med verktyg/ljud/billat.py. Ändra aldrig här: kör om verktyget */\nconst HOGVLJ={{p0:{P0},in:{IN:.5f},ut:{UTT:.5f},mp3:"{s}"}};\n'); print('slinga',IN,UTT,'kB',len(s)//1024)
