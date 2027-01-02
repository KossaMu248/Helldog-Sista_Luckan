"""Sköterskans röst när Roffe vaknar på avdelningen (båda sluten): "Roffe? Hallå, Roffe?" i ett svep, nära, med ett eko som hänger kvar.
   python3 verktyg/ljud/skoterska.py <mapp> [tagning.wav]   kräver: ffmpeg, numpy
   skoterska_tagning.wav är gjord med Chatterbox Multilingual (MIT, svenska), med en kvinnoröst ur Kokoro-82M (Apache 2.0) som förlaga: båda fria att använda i spelet.
   Rösten ändras aldrig, bara rum och eko läggs på: den förra var en omgjord mansröst och ägaren tyckte att den lät som en robot. Byt gärna tagningen mot en riktig inspelning (mono, 24000 Hz)."""
import sys,os,wave,base64,subprocess
import numpy as np
UT=sys.argv[1]; HAR=os.path.dirname(os.path.abspath(__file__)); ROT=os.path.dirname(os.path.dirname(HAR)); PROV=len(sys.argv)>2; rng=np.random.default_rng(7)
w=wave.open(sys.argv[2] if PROV else f'{HAR}/skoterska_tagning.wav'); SR=w.getframerate(); x=np.frombuffer(w.readframes(10**8),'<i2')/32768.; w.close()
def filt(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F/np.sqrt(1+(f/hi)**4)/np.sqrt(1+(lo/np.maximum(f,1))**4),len(x))
# var orden börjar och slutar: första riktiga pausen skiljer "Roffe?" från "Hallå, Roffe?"
h=SR//100; r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); p=r>r.max()*.045; i0,i1=np.where(p)[0][[0,-1]]; g=[];a=None
for i in range(i0,i1+1):
    if not p[i]: a=i if a is None else a
    elif a is not None: g.append((i-a,a,i)); a=None
# de två pauserna mellan orden kortas: ägaren vill höra det i ett svep. Skarven ligger mitt i tystnaden
P=sorted(sorted(g,reverse=True)[:2],key=lambda q:q[1]); KORT=(20,9); bort=[]
for q,m in zip(P,KORT):
    if q[0]>m: c=q[1]+q[0]//2; d=q[0]-m; bort.append((c-d//2,c-d//2+d))
hal_i=P[0][2]-(P[0][0]-min(P[0][0],KORT[0]))
for b0,b1 in reversed(bort):
    l=x[:b0*h].copy(); v=x[b1*h:].copy(); k=h//2; l[-k:]*=np.linspace(1,0,k); v[:k]*=np.linspace(0,1,k); x=np.r_[l,v]; i1-=b1-b0
x=x[max(0,i0-4)*h:(i1+10)*h]; x=x*np.minimum(1,np.arange(len(x))/(SR*.01))*np.minimum(1,(len(x)-np.arange(len(x)))/(SR*.05)); x/=abs(x).max()
START=.45; hal=START+(hal_i-i0+4)*.01; N=int((START+len(x)/SR+3.4)*SR); s=np.zeros(N); a=int(START*SR); s[a:a+len(x)]=x; s=filt(s,90,9000)
E=np.zeros(N)
for i in range(1,8): d=int(.34*SR*i); E[d:]+=filt(s,220,max(600,3600*.74**i))[:N-d]*.5**i          # studsar bort, mörkare för varje gång
E*=.55+.45*np.clip((np.arange(N)/SR-hal)/.5,0,1)                                                  # svagare medan hon pratar, så att orden hörs
n=int(2.6*SR); k=rng.normal(size=n)*np.exp(-np.arange(n)/SR*2.7); k[:int(.018*SR)]=0; k=filt(k,200,2600); k/=np.sqrt((k**2).sum()); M=N+n; R=np.fft.irfft(np.fft.rfft(s+E*.8,M)*np.fft.rfft(k,M),M)[:N]
ut=s+E*.62+R*.3; ut*=np.minimum(1,(N-np.arange(N))/(SR*1.2)); ut*=.84/abs(ut).max(); namn='prov' if PROV else 'skoterska'
w=wave.open(f'{UT}/{namn}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((ut*32767).astype('<i2').tobytes()); w.close(); print('pauser',[(q[0],round(q[1]*.01,2)) for q in g],'hallå vid %.2f, %.1f s'%(hal,N/SR))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{UT}/{namn}.wav','-codec:a','libmp3lame','-b:a','80k',f'{UT}/{namn}.mp3'],check=True)
if not PROV:
    b=base64.b64encode(open(f'{UT}/skoterska.mp3','rb').read()).decode(); open(f'{ROT}/src/skoterskaljud.js','w').write(f'/* Sköterskans röst när Roffe vaknar: "Roffe? Hallå, Roffe?". Gjord med verktyg/ljud/skoterska.py. Ändra aldrig här: kör om verktyget */\nconst SKOTLJ={{ord:[["Roffe?",{START}],["Hallå, Roffe?",{hal:.2f}]],mp3:"{b}"}};\n'); print('kB',len(b)//1024)
