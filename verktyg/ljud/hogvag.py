"""Spelar in bilens låt (slut A) med riktiga instrument: inspelad bas och trummor ur FluidR3 GM (Frank Wen, MIT), och gitarrsträngar som räknas ut en och en genom en förstärkare och en högtalarlåda som räknas ut här.
   python3 verktyg/ljud/hogvag.py <mapp>   kräver: apt install fluidsynth fluid-soundfont-gm, ffmpeg, numpy
   Skriver <mapp>/hogvag.wav (att lyssna på) och src/hogvagljud.js (mp3 i base64, det spelet använder). Noterna är desamma som ägaren godkände: ändra dem inte."""
import sys,os,subprocess,struct,wave,base64,math
import numpy as np
UT=sys.argv[1]; os.makedirs(UT,exist_ok=True); SR=44100; BPM=116; S16=60/BPM/4; TAKT=S16*16; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'; rng=np.random.default_rng(66)
AK=dict(A=[45,52,57,61,64],C=[48,52,55,60,64],D=[50,57,62,66],G=[43,47,50,55,59,67],E=[40,47,52,56,59,64],Fs=[42,50,57,62,66],Ah=[45,52,57,64,69])
RIFF=[[(0,'A',2),(2,'A',2.5),(7,'C',1.6),(9,'C',1.4),(11,'D',4),(18,'D',1.7),(20,'C',1.7),(22,'A',7)],[(0,'A',2),(2,'A',2.5),(7,'C',1.6),(9,'C',1.4),(11,'D',4),(18,'G',3.4),(22,'D',1.8),(24,'E',7)]]
REF=[[(0,'Ah',5.6),(6,'G',1.8),(8,'D',7.5),(16,'Fs',3.6),(20,'G',3.6),(24,'D',7.5)],[(0,'Ah',5.6),(6,'G',1.8),(8,'D',7.5),(16,'C',3.6),(20,'G',3.6),(24,'E',7.5)]]
BAS=dict(A=33,Ah=33,C=36,D=38,G=31,E=28,Fs=30)
SOLO=[(0,76,3,2),(3,74,1.6),(5,72,1.6),(7,74,4,0,1),(12,69,3),(16,72,1.6),(18,74,1.6),(20,76,1.6),(22,79,6,2,1),(30,76,2),(32,81,5,2,1),(38,79,1.6),(40,76,1.6),(42,74,1.6),(44,72,1.6),(46,69,2),(48,67,1.6),(50,69,1.6),(52,72,3,1),(55,74,1.6),(57,76,7,2,1),(64,81,1.5),(66,79,1.5),(68,76,1.5),(70,81,1.5),(72,79,1.5),(74,76,1.5),(76,74,3.6,0,1),(80,76,1.5),(82,79,1.5),(84,81,3.5,2),(88,84,7.5,2,1),(96,81,1.5),(97,79,1.5),(99,76,1.5),(101,74,1.5),(103,72,1.5),(105,74,1.5),(107,72,1.5),(109,69,2.8),(112,76,2,2),(114,76,2,2),(116,79,2,1),(118,81,9,2,1)]
# intro 4 takter, sedan slingan: vers 8, refräng 8, solo 8, refräng 8. En vers till på slutet så att skarven kan tonas över
DELAR=[('in',4),('v',8),('r',8),('s',8),('r',8),('v',2)]; PLAN=[(d,b) for d,n in DELAR for b in range(n)]; TOT=len(PLAN)*TAKT+1.5
def midi(namn,prog,H,kanal=0):
    """H: (tid, 'n', ton, styrka, längd) eller (tid, 'b', böjning i halvtoner)"""
    T=960; tk=lambda t:max(0,int(round(t*T*2))); E=[(0,0,bytes([0xC0|kanal,prog])),(0,0,bytes([0xB0|kanal,101,0])),(0,0,bytes([0xB0|kanal,100,0])),(0,0,bytes([0xB0|kanal,6,12])),(0,0,bytes([0xB0|kanal,7,110]))]
    for h in H:
        if h[1]=='n': E+=[(tk(h[0]),2,bytes([0x90|kanal,h[2],int(np.clip(h[3],1,127))])),(tk(h[0]+h[4]),1,bytes([0x80|kanal,h[2],0]))]
        else: v=int(np.clip(8192+h[2]/12*8192,0,16383)); E.append((tk(h[0]),0,bytes([0xE0|kanal,v&127,v>>7])))
    E.sort(key=lambda e:(e[0],e[1])); b=bytearray(b'\x00\xff\x51\x03'+struct.pack('>I',500000)[1:]); l=0
    def vl(n):
        o=[n&127]; n>>=7
        while n: o.append(n&127|128); n>>=7
        return bytes(o[::-1])
    for t,_,d in E: b+=vl(t-l)+d; l=t
    b+=b'\x00\xff\x2f\x00'; f=f'{UT}/{namn}.mid'; open(f,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,T)+b'MTrk'+struct.pack('>I',len(b))+b)
    subprocess.run(['fluidsynth','-ni','-R','0','-C','0','-g','.6','-r',str(SR),'-F',f'{UT}/{namn}.wav','-O','s16',SF,f],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    w=wave.open(f'{UT}/{namn}.wav'); x=np.frombuffer(w.readframes(-1),np.int16).reshape(-1,2).T/32768; n=int(TOT*SR); return np.pad(x,((0,0),(0,max(0,n-x.shape[1]))))[:,:n]
j=lambda s:float(rng.normal(0,s))
def gitarr(slang,solo=False):
    H=[]
    for t,(d,b) in enumerate(PLAN):
        if b%2: continue
        for x,k,l in (REF if d=='r' else RIFF)[(b//2)%2]:
            t0=t*TAKT+x*S16+j(.005)+slang; ned=x%4<2 or l>3; L=AK[k] if ned else AK[k][::-1][:4]; v=104+j(5)+(6 if x%8==0 else 0)-(10 if d=='s' else 0)
            for i,m in enumerate(L): H.append((t0+i*(.007+abs(j(.002))),'n',m,v-i*3+j(4),l*S16*.97-i*.007))
    return H
def lead():
    H=[]
    for t,(d,b) in enumerate(PLAN):
        if d!='s': continue
        for q in SOLO:
            x,m,l=q[:3]; bo=q[3] if len(q)>3 else 0; vi=q[4] if len(q)>4 else 0
            if x//16!=b: continue
            t0=t*TAKT+(x%16)*S16+j(.006); H.append((t0-.004,'b',-bo)); H.append((t0,'n',m,106+j(8),l*S16*1.0))
            if bo:
                for i in range(1,13): H.append((t0+.02+i*.013,'b',-bo*(1-math.sin(i/12*math.pi/2))))
            if vi:
                for i in range(int((l*S16-.28)/.02)): H.append((t0+.28+i*.02,'b',.28*math.sin(i*.02*6.283*5.3)*min(1,i/12)))
            H.append((t0+l*S16-.01,'b',0))
    return H
def bas():
    H=[]
    for t,(d,b) in enumerate(PLAN):
        if d=='in' and b<2: continue
        L=(REF if d=='r' else RIFF)[(b//2)%2]
        for s in range(0,16,2):
            p=(b%2)*16+s; k=[a for x,a,_ in L if x<=p+1][-1]; H.append((t*TAKT+s*S16+j(.004)+.003,'n',BAS[k]+(12 if s==14 and b%2 and d!='r' else 0),98+j(6)+(8 if s%8==0 else 0),S16*1.86))
    return H
def trummor():
    H=[]; A_=lambda t,n,v:H.append((t+j(.0035),'n',n,v+j(5),.2))
    for t,(d,b) in enumerate(PLAN):
        T0=t*TAKT; full=d!='in' or b>1; ref=d=='r'
        if not full:
            for s in range(0,16,4): A_(T0+s*S16,42,74)
            if b==1:
                for s,v in((12,86),(13,70),(14,96),(15,108)): A_(T0+s*S16,38,v)
            continue
        fyll=b==7
        for s in range(0,16,2):
            if fyll and s>=10: continue
            A_(T0+s*S16,46 if ref and s%4==0 else 42,(96 if s%4==0 else 74)-(0 if ref else 4))
        for s in((0,6,8,10) if ref else (0,8,10)): A_(T0+s*S16,36,116 if s%8==0 else 100)
        for s in(4,12):
            if not(fyll and s==12): A_(T0+s*S16,38,118)
        if fyll:
            for s,n,v in((10,38,98),(11,38,106),(12,50,112),(13,47,110),(14,45,114),(15,43,118)): A_(T0+s*S16,n,v)
        if b==0 or ref and b==4: A_(T0,49,112)
    return H
def kor(okt):
    H=[]
    for t,(d,b) in enumerate(PLAN):
        if d!='r': continue
        for s in(0,8):
            r={0:57,8:62,16:57,24:64 if (b//2)%2 else 62}[(b%2)*16+s]
            for h in(0,7): H.append((t*TAKT+s*S16+j(.012),'n',r+h+okt,100+j(8),S16*6))
    return H
# ---------- förstärkaren ----------
def fir(pkt,n=1023):
    """ett filter ur punkter (Hz, dB), med minimal fas som en riktig högtalare"""
    f=np.fft.rfftfreq(8192,1/SR); L=np.log(np.maximum(f,20)); d=np.interp(L,np.log([p[0] for p in pkt]),[p[1] for p in pkt]); m=np.log(10**(d/20)+1e-6); c=np.fft.irfft(m); c[1:4096]*=2; c[4097:]=0; h=np.fft.irfft(np.exp(np.fft.rfft(c)))[:n]; return h*np.hanning(2*n)[n:]
def falt(x,h): n=len(x)+len(h); k=1<<(n-1).bit_length(); return np.fft.irfft(np.fft.rfft(x,k)*np.fft.rfft(h,k),k)[:len(x)]
PRE=fir([(20,-40),(80,-12),(160,-1),(600,3),(2000,2),(5000,-3),(12000,-12),(22000,-40)]); LADA=fir([(20,-50),(70,-18),(100,3),(160,6),(300,4),(480,1),(900,1.5),(1700,1.5),(2600,2.5),(3600,-1),(4800,-8),(6000,-16),(8000,-30),(12000,-50),(22000,-70)])
def rum(x,sek,mix,sd):
    g=np.random.default_rng(sd); n=int(sek*SR); h=g.normal(0,1,n)*np.exp(-np.arange(n)/n*6.9); h=falt(h,fir([(20,-30),(200,0),(3000,0),(7000,-14),(22000,-40)])); h[:int(.009*SR)]=0; h/=np.sqrt((h**2).sum()); return x+falt(x,h)*mix
def amp(x,gain,sag=.25):
    x=falt(x,PRE); x/=np.abs(x).max()+1e-9; n=len(x); X=np.fft.rfft(x); y=np.fft.irfft(np.pad(X,(0,n*4//2+1-len(X))),n*4)*4        # fyra gånger översamplat: annars viner det
    e=np.sqrt(np.convolve(y[::64]**2,np.ones(40)/40,'same')); e=np.interp(np.arange(len(y)),np.arange(len(e))*64,e); y=y*gain/(1+e*gain*sag); y=np.tanh(y+.18)-np.tanh(.18); y=np.tanh(y*1.35-.05); Y=np.fft.rfft(y); y=np.fft.irfft(Y[:n//2+1],n)/4; y-=y.mean(); y=falt(y,LADA); return y/np.sqrt((y**2).mean())*.1
N=int(TOT*SR); mix=np.zeros((2,N)); pan=lambda x,p:np.vstack((x*math.cos((p+1)*math.pi/4),x*math.sin((p+1)*math.pi/4)))
# ---------- gitarren: varje sträng räknas ut för sig. Inspelade enstaka toner lät som en keyboard, för varje anslag var likadant ----------
def strang(ton,sek,styrka,lage,damp,g):
    """en stålsträng över en pickup: plektrumets slag, var på strängen det tar, och hur den klingar ut"""
    f=440*2**((ton-69)/12); P=SR/f-.38; N=int(P); fr=P-N; n=int(sek*SR)+N+2; e=g.normal(0,1,N+1); k=np.fft.rfft(e); q=np.fft.rfftfreq(N+1,1/SR); k*=1/(1+(q/(1500+3600*styrka))**2)**.5; e=np.fft.irfft(k,N+1); a=max(1,int(N*lage)); e=e-np.roll(e,a)
    y=np.zeros(n+N+2); y[:N+1]=e/(np.abs(e).max()+1e-9)*styrka; i=N+1; r=damp**(1/f*110)
    while i<n:                                                      # en period i taget
        m=min(N-1,n-i); s=y[i-N-1:i-N-1+m+1]; A_=y[i-N:i-N+m]; B_=s[:m]; C_=y[i-N-2:i-N-2+m] if i-N-2>=0 else B_; x=(1-fr)*A_+fr*B_; z=(1-fr)*B_+fr*C_; y[i:i+m]=r*(.62*x+.38*z); i+=m
    y=y[:int(sek*SR)]; d=max(1,int(N*.13)); y=y-.75*np.concatenate((np.zeros(d),y[:-d])); u=int(.004*SR); y[:u]+=g.normal(0,1,u)*np.linspace(.5,0,u)*styrka; return y
def lagg(ut,t,y,slapp=.03):
    i=int(t*SR); 
    if i<0 or i>=len(ut): return
    m=min(len(y),len(ut)-i); y=y[:m].copy(); s=min(m,int(slapp*SR)); y[-s:]*=np.linspace(1,0,s); ut[i:i+m]+=y
GREPP=dict(A=[45,52,57,61,64],Ah=[45,52,57,61,64,69],C=[48,52,55,60,64],D=[50,57,62,66],G=[43,47,50,55,59,67],E=[40,47,52,56,59,64],Fs=[42,50,57,62,66])
def kompet(sd):
    g=np.random.default_rng(sd); ut=np.zeros(int(TOT*SR)); nr=lambda s:float(g.normal(0,s)); stam=[nr(.035) for _ in range(6)]
    for t,(d,b) in enumerate(PLAN):
        if b%2: continue
        L=(REF if d=='r' else RIFF)[(b//2)%2]; T0=t*TAKT; upp={x for x,_,_ in L}
        for x,k,l in L:
            ned=x%2==0; t0=T0+x*S16+nr(.0055)+(.002 if d=='r' else 0); G_=GREPP[k]; ix=list(range(len(G_))) if ned else list(range(len(G_)))[::-1][:3+int(g.integers(0,2))]; v=(.92 if ned else .7)*(1+nr(.07)); tempo=.0045+abs(nr(.002))+(.004 if l>5 else 0); kort=l<2
            for o,i in enumerate(ix): lagg(ut,t0+o*tempo,strang(G_[i]+stam[i]+nr(.02),max(.06,l*S16*(.78 if kort else .985)-o*tempo),v*(1-.05*o)*(1+nr(.09)),.11+.05*g.random(),.55 if kort else .80,g)*(.8 if i>3 else 1),.018 if kort else .05)
        for s in range(32):                                          # det dämpade skrapet mellan ackorden, där handen ändå rör sig
            if s in upp or any(x<s<x+l-.4 for x,_,l in L) or g.random()<.35 or d=='in' and b<2 and g.random()<.5: continue
            for o,m in enumerate((45,50,55)[:2+int(g.integers(0,2))]): lagg(ut,T0+s*S16+nr(.006)+o*.003,strang(m+nr(.1),.045,.5*(1+nr(.2)),.2,.02,g),.02)
    return ut
def solot():
    g=np.random.default_rng(77); ut=np.zeros(int(TOT*SR)); nr=lambda s:float(g.normal(0,s))
    for t,(d,b) in enumerate(PLAN):
        if d!='s': continue
        for q in SOLO:
            x,m,l=q[:3]; bo=q[3] if len(q)>3 else 0; vi=q[4] if len(q)>4 else 0
            if x//16!=b: continue
            sek=l*S16*.99; y=strang(m,sek*1.3+.1,.95*(1+nr(.06)),.09+.06*g.random(),.93,g); n=int(sek*SR); tt=np.arange(n)/SR; h=nr(.03)+np.zeros(n); h-=bo*np.clip(1-tt/(.13+.05*g.random()),0,1)**1.6
            if vi: h+=.33*np.sin(6.283*(5.1+nr(.3))*(tt-.25))*np.clip((tt-.25)/.35,0,1)
            p=np.cumsum(2**(h/12)); y=np.interp(p,np.arange(len(y)),y); lagg(ut,t*TAKT+(x%16)*S16+nr(.007)+.004,y,.012)
            if bo and l>2: lagg(ut,t*TAKT+(x%16)*S16+.004,np.interp(np.cumsum(2**((h*0+nr(.02))/12)),np.arange(len(y)),strang(m-5,sek*1.1+.1,.3,.15,.7,g)[:len(y)] if 0 else y*0),.02)
    return ut
for p,sd,g in((-.85,101,11.),(.85,202,9.)): y=amp(kompet(sd),g,.18); mix+=pan(rum(y,.45,.2,sd),p)*1.15
y=amp(solot(),26.,.10); e=np.zeros(N); dl=int(S16*3*SR); e[dl:]=y[:-dl]*.22; mix+=pan(rum(y,1.1,.32,5),.06)*.72+pan(e,-.5)
y=midi('bas',34,bas()).mean(0); y=y/np.abs(y).max(); y=.75*y+.35*np.tanh(falt(y,PRE)*5)*.3; y=falt(y,fir([(20,-30),(45,-4),(80,2),(200,0),(800,1),(2500,-2),(5000,-20),(22000,-50)])); mix+=pan(y/np.sqrt((y**2).mean())*.085,0)
d=midi('tru',0,trummor(),9); d/=np.abs(d).max(); d=np.vstack([rum(np.tanh(falt(c,fir([(20,-20),(60,3),(120,0),(400,-3),(3000,2),(9000,2),(22000,-4)]))*2.1)*.5,.65,.28,20+i) for i,c in enumerate(d)]); mix+=d/np.sqrt((d**2).mean())*.088
# ingen kör: den lät som en keyboard (ägaren)
# ---------- mastern ----------
m=mix.mean(0); e=np.sqrt(np.convolve(m[::32]**2,np.ones(120)/120,'same')); e=np.interp(np.arange(N),np.arange(len(e))*32,e); g=1/np.maximum(1,(e/.16))**.5; mix*=g; mix=np.tanh(mix/np.abs(mix).max()*1.9)*.89; mix[:,-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))
w=wave.open(f'{UT}/hogvag.wav','wb'); w.setparams((2,2,SR,0,'NONE','')); w.writeframes((mix.T*32767).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{UT}/hogvag.wav','-codec:a','libmp3lame','-b:a','112k',f'{UT}/hogvag.mp3'],check=True); b=base64.b64encode(open(f'{UT}/hogvag.mp3','rb').read()).decode()
ROT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
open(f'{ROT}/src/hogvagljud.js','w').write(f'/* Bilens låt i slut A, inspelad med verktyg/ljud/hogvag.py. Instrumenten är ur FluidR3 GM, Copyright (c) 2000-2002, 2008 Frank Wen, MIT-licens. Ändra aldrig här: kör om verktyget */\nconst HOGVLJ={{in:{4*TAKT:.5f},ut:{36*TAKT:.5f},mp3:"{b}"}};\n')
print('sek',round(TOT,1),'mp3 kB',len(b)*3//4//1024)
for a,b_,n in((0,2,'intro'),(4,12,'vers'),(12,20,'ref'),(20,28,'solo')):
    y=m[int(a*TAKT*SR):int(b_*TAKT*SR)]; P=np.abs(np.fft.rfft(y))**2; f=np.fft.rfftfreq(len(y),1/SR); print(n,[round(float(P[(f>=l)&(f<h)].sum()/P.sum()),2) for l,h in((0,100),(100,400),(400,1000),(1000,3000),(3000,20000))])
