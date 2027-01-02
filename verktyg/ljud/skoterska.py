"""Sköterskans röst som ekar när Roffe vaknar på avdelningen (båda sluten): "Roffe? Hallå, Roffe?"
   python3 verktyg/ljud/skoterska.py <mapp>   kräver: ffmpeg, pip install pyworld numpy
   Tagningarna skoterska_roffe.wav och skoterska_halla.wav är gjorda med den svenska rösten sv_SE-nst-medium (piper-tts, rhasspy/piper-voices), tränad på Språkbankens inspelningar (CC0, fri att använda).
   Den säger aldrig lika två gånger, så de tydligaste av många tagningar är sparade. Byt dem gärna mot en riktig inspelning: en mono-wav per ord, 22050 Hz.
   Rösten är en man. Den görs ljusare och mindre till sköterskan, nära, med ett eko som hänger kvar efter sista ordet."""
import sys,os,wave,base64,subprocess,warnings; warnings.filterwarnings('ignore')
import numpy as np, pyworld as pw
UT=sys.argv[1]; HAR=os.path.dirname(os.path.abspath(__file__)); ROT=os.path.dirname(os.path.dirname(HAR)); SR=22050; rng=np.random.default_rng(7)
def sag(t,ton,sist,kropp=1.16):
    """ett ord: tonhöjd i Hz, och hur mycket tonen stiger på slutet"""
    w=wave.open(f'{HAR}/skoterska_{t}.wav'); x=np.frombuffer(w.readframes(10**8),'<i2')/32768.; w.close()
    f,tt=pw.harvest(x,SR,f0_floor=55,f0_ceil=260); sp=pw.cheaptrick(x,f,tt,SR); ap=pw.d4c(x,f,tt,SR); r=f>0; m=np.exp(np.log(f[r]).mean()); u=np.linspace(0,1,len(f)); n=sp.shape[1]; k=np.arange(n)/kropp
    f2=np.where(r,ton*(np.maximum(f,1)/m)**.9*(1+sist*np.clip((u-.45)/.4,0,1)),0); S2=np.array([np.interp(k,np.arange(n),a) for a in sp]); A2=np.clip(np.array([np.interp(k,np.arange(n),a) for a in ap])+.06,0,1)
    y=pw.synthesize(f2,S2.copy(order='C'),A2.copy(order='C'),SR); i=np.where(abs(y)>.02*abs(y).max())[0]; y=y[max(0,i[0]-300):i[-1]+900]; return y/np.sqrt((y**2).mean())*.13
def filt(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F/np.sqrt(1+(f/hi)**6)/np.sqrt(1+(lo/np.maximum(f,1))**4),len(x))
def rum(x,sek,mork):
    n=int(sek*SR); h=rng.normal(size=n)*np.exp(-np.arange(n)/SR*6.9/sek); h[:int(.02*SR)]=0; h=filt(h,180,mork); h/=np.sqrt((h**2).sum()); N=len(x)+n; return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)[:len(x)]
# text i bild (tom: hör till raden före), tagning, när, tonhöjd, stiger, hur ljust, torrt, eko, rum. Nära och i ett svep: ägaren tyckte att pauserna var för långa och att hon var för långt borta
RAD=[('Roffe?','roffe',.35,184,.10,3400,1.,.30,.26),('Hallå, Roffe?','halla',1.45,194,.06,4200,1.1,.26,.24),('','roffe',2.02,192,.14,4600,1.15,.46,.34)]; N=int(6.2*SR); ut=np.zeros(N)
for _,t,at,ton,st,hi,torr,eko,ru in RAD:
    y=filt(sag(t,ton,st),170,hi); s=np.zeros(N); a=int(at*SR); s[a:a+len(y)]=y; E=np.zeros(N)
    for i in range(1,6): d=int(.36*SR*i); E[d:]+=filt(s,200,max(500,hi*.72**i))[:N-d]*eko**i      # ekot blir mörkare för varje gång
    ut+=s*torr+E+rum(s+E*.7,2.8,1700)*ru
ut*=np.minimum(1,(N-np.arange(N))/(SR*1.2)); ut*=.8/abs(ut).max(); w=wave.open(f'{UT}/skoterska.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((ut*32767).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{UT}/skoterska.wav','-codec:a','libmp3lame','-b:a','56k',f'{UT}/skoterska.mp3'],check=True); b=base64.b64encode(open(f'{UT}/skoterska.mp3','rb').read()).decode()
open(f'{ROT}/src/skoterskaljud.js','w').write(f'/* Sköterskans röst när Roffe vaknar: "Roffe? Hallå, Roffe?". Gjord med verktyg/ljud/skoterska.py. Ändra aldrig här: kör om verktyget */\nconst SKOTLJ={{ord:{[[r[0],r[2]] for r in RAD if r[0]]},mp3:"{b}"}};\n'); print('kB',len(b)//1024)
