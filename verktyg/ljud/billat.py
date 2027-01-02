"""Klipper till bilens låt (slut A) ur ägarens egen inspelning, verktyg/ljud/hogvag_original.mp3 (gjord av ägaren i Runway).
   python3 verktyg/ljud/billat.py <mapp>   kräver: ffmpeg, numpy
   Fyra takter låter som den gamla bilradion, sedan slår låten till med lyfta gitarrer och går runt i 32 takter. Skriver <mapp>/billat.wav och src/hogvagljud.js."""
import sys,os,subprocess,wave,base64
import numpy as np
UT=sys.argv[1]; os.makedirs(UT,exist_ok=True); SR=44100; T=60/116*4; P0=.01; HAR=os.path.dirname(os.path.abspath(__file__)); ROT=os.path.dirname(os.path.dirname(HAR))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{HAR}/hogvag_original.mp3','-ar',str(SR),'-ac','2',f'{UT}/original.wav'],check=True)
w=wave.open(f'{UT}/original.wav'); X=np.frombuffer(w.readframes(-1),np.int16).reshape(-1,2).astype(float).T/32768
def eq(x,P):
    """frekvenskurva ur punkter (Hz, dB)"""
    n=1<<int(np.ceil(np.log2(x.shape[1]+1))); f=np.fft.rfftfreq(n,1/SR); g=10**(np.interp(np.log(np.maximum(f,15)),np.log([p[0] for p in P]),[p[1] for p in P])/20); return np.fft.irfft(np.fft.rfft(x,n)*g,n)[:,:x.shape[1]]
full=eq(X,[(20,-6),(60,-1),(120,-3.5),(260,-3.5),(450,1),(800,5),(2000,6),(3500,4.5),(8000,2),(20000,0)])
radio=eq(np.vstack([X.mean(0)]*2),[(20,-60),(250,-34),(500,-4),(900,3),(2200,4),(3200,-3),(5000,-30),(20000,-70)]); radio=np.tanh(radio*5)*.16
a=int(P0*SR); i4=int((P0+4*T)*SR); m=np.zeros(X.shape[1]); r=int(.02*SR); m[i4:]=1; m[i4-r:i4]=np.linspace(0,1,r); y=(radio*(1-m)+full*m)[:,a:int((P0+36*T)*SR)]
s=i4-a; n=y.shape[1]; c=int(.03*SR); k=np.linspace(0,1,c); y[:,-c:]=y[:,-c:]*(1-k)+full[:,i4-c:i4]*k                     # slutet tonas över i takten före slingan
y=np.hstack((y,y[:,s:s+SR])); y=np.tanh(y/np.abs(y[:,s:]).max()*1.5)*.88                                              # en sekund till, så att skarven aldrig hamnar i filens slut
w=wave.open(f'{UT}/billat.wav','wb'); w.setparams((2,2,SR,0,'NONE','')); w.writeframes((y.T*32767).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{UT}/billat.wav','-codec:a','libmp3lame','-b:a','128k',f'{UT}/billat.mp3'],check=True); b=base64.b64encode(open(f'{UT}/billat.mp3','rb').read()).decode()
open(f'{ROT}/src/hogvagljud.js','w').write(f'/* Bilens låt i slut A: ägarens egen inspelning, klippt med verktyg/ljud/billat.py. Ändra aldrig här: kör om verktyget */\nconst HOGVLJ={{in:{s/SR:.5f},ut:{n/SR:.5f},mp3:"{b}"}};\n'); print('slinga',s/SR,n/SR,'kB',len(b)//1024)
