"""Steg 1 av 3 för raggarna: målar tyget. Jeans, sömmar, märken, ryggtexter och tatueringar, i kroppens mått, både färg och hur mycket det sticker ut.
   python raggarduk.py <mapp>   (kräver pillow och numpy). Sedan blender -b -P raggare.py -- <mapp>, och raggarpack.py <mapp>"""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
MAPP=sys.argv[1]; PX=26; R=np.random.default_rng(4); FT='C:/Windows/Fonts/'
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
def brus(w,h,s,seed=0,asp=1.):
    """mjukt brus 0-1. s: fläckarnas storlek i bildpunkter"""
    r=np.random.default_rng(seed); a=r.random((max(2,int(h/s)+2),max(2,int(w/(s*asp))+2))).astype(np.float32); return np.asarray(Image.fromarray(a).resize((w,h),Image.BICUBIC)).clip(0,1)
class Duk:
    def __init__(s,x0,x1,y0,y1,farg=None):
        s.b=(x0,x1,y0,y1); s.W,s.Hh=int((x1-x0)*PX),int((y1-y0)*PX); s.C=np.zeros((s.Hh,s.W,4),np.float32); s.H=np.zeros((s.Hh,s.W),np.float32)
        if farg is not None: s.C[:]=(*[v/255 for v in hx(farg)],1)
    def xy(s): return np.meshgrid(s.b[0]+(np.arange(s.W)+.5)/PX,s.b[3]-(np.arange(s.Hh)+.5)/PX)
    def mask(s,rita,mjuk=.6):
        I=Image.new('L',(s.W*2,s.Hh*2),0); d=ImageDraw.Draw(I); rita(d,lambda x,y:((x-s.b[0])*PX*2,(s.b[3]-y)*PX*2)); I=I.resize((s.W,s.Hh),Image.LANCZOS); return np.asarray(I.filter(ImageFilter.GaussianBlur(mjuk)),np.float32)/255
    def pa(s,m,farg,hojd=None,mul=None):
        """färg där masken är. farg: #hex eller (h,w,3)"""
        f=np.array([v/255 for v in hx(farg)],np.float32) if isinstance(farg,str) else farg
        if mul is not None: f=f*mul[...,None]
        a=m[...,None]; s.C[...,:3]=s.C[...,:3]*(1-a)+f*a; s.C[...,3]=np.maximum(s.C[...,3],m)
        if hojd is not None: s.H=s.H*(1-m)+(hojd)*m
    def poly(s,P,**k): return s.mask(lambda d,q:d.polygon([q(*p) for p in P],fill=255),**k)
    def linje(s,P,b,**k): return s.mask(lambda d,q:d.line([q(*p) for p in P],fill=255,width=max(1,int(b*PX*2)),joint='curve'),**k)
    def somm(s,P,farg='#c98b3c',b=.17,steg=.95,glapp=.38,ned=-.16,dubbel=0):
        """en söm: fåran i tyget, och stygnen som små streck"""
        P=np.array(P,float); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(l[-1]/.12)); t=np.linspace(0,l[-1],n); Q=np.c_[np.interp(t,l,P[:,0]),np.interp(t,l,P[:,1])]; T=np.gradient(Q,axis=0); T/=np.hypot(*T.T)[:,None]+1e-9; N=np.c_[-T[:,1],T[:,0]]
        for o in((0,) if not dubbel else(-dubbel/2,dubbel/2)):
            q_=Q+N*o; m=s.linje(q_,b*2.6,mjuk=2.); s.H+=m*ned; s.C[...,:3]*=1-.28*m[...,None]
            def rita(d,q):
                x=0
                while x<l[-1]: 
                    u=[i for i in range(n) if x<=t[i]<=x+steg-glapp]
                    if len(u)>1: d.line([q(*q_[i]) for i in u],fill=255,width=max(1,int(b*PX*2)))
                    x+=steg
            m=s.mask(rita,mjuk=.5); s.pa(m,farg); s.H+=m*.14
    def spara(s,namn): np.savez_compressed(f'{MAPP}/duk_{namn}.npz',C=(s.C.clip(0,1)*255+.5).astype(np.uint8),H=s.H.astype(np.float16),b=np.array(s.b,float)); Image.fromarray((s.C.clip(0,1)*255).astype(np.uint8)).save(f'{MAPP}/duk_{namn}.png')
def denim(D,f0,f1,f2,seed=1):
    """tvättad jeans: trådarna syns som korta streck, blekt där det nöts"""
    X,Y=D.xy(); a=brus(D.W,D.Hh,70,seed); b=brus(D.W,D.Hh,7,seed+1,.35); c=brus(D.W,D.Hh,2.4,seed+2); t=.5+.5*np.sin((X+Y)*2*math.pi*1.55); k=(.5*a+.28*b+.14*c+.1*t)[...,None]; f=[np.array(hx(q),np.float32)/255 for q in(f0,f1,f2)]
    D.C[...,:3]=np.where(k<.5,f[0]+(f[1]-f[0])*k*2,f[1]+(f[2]-f[1])*(k*2-1)); D.C[...,3]=1; D.H+=.05*(t-.5)+.07*(b-.5)
    return D
def tradar(D,v,tat=5.2,djup=.13):
    """broderiets trådar i riktningen v: ljusa och mörka streck"""
    X,Y=D.xy(); s=.5+.5*np.sin((X*math.cos(v)+Y*math.sin(v))*2*math.pi*tat/2.2); return 1-djup+2*djup*s*(.7+.6*brus(D.W,D.Hh,5,9))
def textmask(D,text,c,hojd,font='impact.ttf',r=0,ner=0,bredd=1.,fet=0,lut=0.,gles=0.,mjuk=.6):
    """text rakt (r=0) eller på en båge med radien r. ner: på undre bågen, läsbar rättvänd"""
    k=2; F=ImageFont.truetype(FT+font,int(hojd*PX*k*1.32)); I=Image.new('L',(D.W*k,D.Hh*k),0); w=[F.getlength(ch)/(PX*k)*bredd+gles for ch in text]; tot=sum(w)-gles; x=-tot/2
    for ch,b in zip(text,w):
        bb=F.getbbox(ch,stroke_width=fet); G=Image.new('L',(bb[2]-bb[0]+8,int(F.size*1.4)),0); ImageDraw.Draw(G).text((4-bb[0],4),ch,fill=255,font=F,stroke_width=fet); G=G.resize((max(1,int(G.width*bredd)),G.height),Image.LANCZOS); m=x+(b-gles)/2; x+=b
        if ch==' ': continue
        yb=ImageFont.ImageFont; mitt=F.getbbox('H'); my=4+(mitt[1]+mitt[3])/2; C_=Image.new('L',(G.width*2+F.size*2,F.size*3),0); C_.paste(G,(C_.width//2-G.width//2,int(C_.height/2-my)))
        if r: a=m/r; v=-a if not ner else a; px,py=(c[0]+math.sin(a)*r,c[1]+math.cos(a)*r) if not ner else (c[0]+math.sin(a)*r,c[1]-math.cos(a)*r)
        else: v=lut; px,py=c[0]+m*math.cos(lut),c[1]+m*math.sin(lut)
        C_=C_.rotate(math.degrees(v),Image.BICUBIC); X=(px-D.b[0])*PX*k-C_.width/2; Y=(D.b[3]-py)*PX*k-C_.height/2; I.paste(255,(int(X),int(Y)),C_)
    return np.asarray(I.resize((D.W,D.Hh),Image.LANCZOS).filter(ImageFilter.GaussianBlur(mjuk)),np.float32)/255
def cirk(D,c,r,**k): return D.mask(lambda d,q:d.ellipse([*q(c[0]-r,c[1]+r),*q(c[0]+r,c[1]-r)],fill=255),**k)
def marke(D,m,farg,hojd,v=.6,djup=.1): D.pa(m,farg,hojd,tradar(D,v,djup=djup))
def kantband(D,c,r,b,farg,hojd,n=90):
    """sydd kant runt ett märke: tjocka stygn tvärs över"""
    X,Y=D.xy(); d=np.hypot(X-c[0],Y-c[1]); a=np.arctan2(X-c[0],Y-c[1]); m=np.clip((b/2-np.abs(d-r))*PX*.7+.5,0,1); D.pa(m,farg,None,.78+.3*(.5+.5*np.cos(a*n+(d-r)*2.2))); D.H=D.H*(1-m)+m*(hojd*np.sqrt(np.clip(1-((d-r)/(b/2+.05))**2,0,1))+.1)
def korv(D,c,l,v,h):
    """en korv i bröd, broderad"""
    X,Y=D.xy(); x=(X-c[0])*math.cos(v)+(Y-c[1])*math.sin(v); y=-(X-c[0])*math.sin(v)+(Y-c[1])*math.cos(v); e=lambda a,b,dy=0,bo=0:np.clip((1-np.sqrt((x/a)**2+((y-dy+bo*x*x)/b)**2))*b*PX*.8+.5,0,1)
    marke(D,e(l*1.03,l*.41),'#3a1f10',h); marke(D,e(l*.97,l*.36),'#d99a45',h+.14,1.3); marke(D,e(l*1.1,l*.19,l*.07),'#3a1008',h+.2); marke(D,e(l*1.06,l*.155,l*.08),'#b8331d',h+.3,.2); m=np.clip((.13*l/4-np.abs(y-l*.09-.06*l*np.sin(x*9/l)))*PX*.9+.5,0,1)*(np.abs(x)<l*.86); D.pa(m,'#f6cf3a',h+.4); marke(D,e(l*.93,l*.14,-l*.2),'#eab766',h+.22,1.3)
def nott(D,m0,seed,styrka=.5,farg='#1c1a18'):
    """smuts och slitage som lägger sig ovanpå allt"""
    n=brus(D.W,D.Hh,34,seed)*.6+brus(D.W,D.Hh,9,seed+1)*.4; D.pa(np.clip((n-.60)*5,0,1)*styrka*m0,farg)
# ---------------- CONNY: jeansvästen ----------------
def conny():
    for sida in('bak','fram'):
        D=denim(Duk(-26,26,0,54),'#27405f','#4a6e94','#86a5bf',3 if sida=='bak' else 8)
        if sida=='bak':
            c=(0,23.2); D.somm([(-20,40.4),(-8,39.6),(0,39.4),(8,39.6),(20,40.4)],dubbel=.7)                       # oket
            for q in(-1,1): D.somm([(q*13.2,39.6),(q*12.2,24),(q*10.6,7.4)],dubbel=.7)
            marke(D,cirk(D,c,12.5),'#ece2c6',.42,.5,.07); kantband(D,c,12.3,1.15,'#a81f1a',.62,110); kantband(D,c,7.5,.7,'#a81f1a',.56,70); marke(D,cirk(D,c,7.2),'#123a66',.44,1.1,.16)
            for t,ner in(('BENSIN',0),('PILSNER',1)): f=textmask(D,t,c,3.55,r=9.95,ner=ner,bredd=1.06,gles=.28,fet=3); marke(D,f,'#4c0c0a',.5); marke(D,textmask(D,t,c,3.55,r=9.95,ner=ner,bredd=1.06,gles=.28),'#c4241b',.64,.1,.16)
            for q in(-1,1):                                                                                       # en liten stjärna på var sida
                P=[(c[0]+q*9.95+math.sin(a)*(1.25 if i%2==0 else .5),c[1]+math.cos(a)*(1.25 if i%2==0 else .5)) for i,a in enumerate(np.arange(10)/10*6.2832)]; marke(D,D.poly(P),'#c4241b',.6)
            marke(D,textmask(D,'V8',(0,26.0),5.4,fet=9,bredd=1.15,gles=.3),'#0a1c33',.5); marke(D,textmask(D,'V8',(0,26.0),5.4,fet=4,bredd=1.15,gles=.3),'#f4ead0',.56); marke(D,textmask(D,'V8',(0,26.0),5.4,bredd=1.15,gles=.3),'#f2b41f',.7,.1,.16); korv(D,(0,19.9),5.2,.1,.5)
            nott(D,1.,21,.16); D.somm([(-22,8.4),(22,8.4)]); D.somm([(-22,5.9),(22,5.9)])
        else:
            for q in(-1,1):
                D.somm([(q*19,37.6),(q*3,36.6)],dubbel=.6); D.somm([(q*12.6,31.4),(q*10.6,8.4)],dubbel=.6); D.somm([(q*6.8,31.4),(q*8.4,8.4)],dubbel=.6); D.somm([(q*5.6,44),(q*5.6,6)]); D.somm([(q*3.4,44),(q*3.4,6)])
                # bröstfickans lock: eget tygstycke med spets
                P=[(q*6.6,36.1),(q*14.4,36.5),(q*14.3,32.3),(q*10.5,30.3),(q*6.7,32.1)]; m=D.poly(P); D.H+=m*.3; D.C[...,:3]*=(1-.34*np.clip(D.poly([(x,y-.5) for x,y in P],mjuk=7)-m,0,1))[...,None]; D.somm([(x*.965+q*.36,y*.985+.5) for x,y in P[1:]+P[:1]])
            marke(D,D.poly([(-13.9,30.0),(-6.3,30.0),(-6.3,23.6),(-13.9,23.6)]),'#17130f',.4); marke(D,D.poly([(-13.5,29.6),(-6.7,29.6),(-6.7,24),(-13.5,24)]),'#f0b81f',.5,1.2); marke(D,textmask(D,'V8',(-10.1,26.9),4.1,bredd=1.15,gles=.2),'#17130f',.64)
            marke(D,D.poly([(6.3,30.0),(14,30.0),(14,24.6),(6.3,24.6)]),'#ece2c6',.4); marke(D,D.poly([(6.7,29.6),(13.6,29.6),(13.6,25),(6.7,25)]),'#15509a',.5,0); marke(D,D.poly([(8.7,29.6),(9.9,29.6),(9.9,25),(8.7,25)]),'#f3c21f',.58); marke(D,D.poly([(6.7,27.9),(13.6,27.9),(13.6,26.7),(6.7,26.7)]),'#f3c21f',.58)
            marke(D,cirk(D,(-10.2,16.2),4.2),'#ece2c6',.4,.5,.07); kantband(D,(-10.2,16.2),4.1,.7,'#1c6b3a',.56,52); korv(D,(-10.2,16.2),3.1,-.25,.5)
            for c,f in(((8.6,20.4),'#c01f1a'),((11.9,17.2),'#e9dcb8'),((8.9,15.0),'#1d1b1b')):                     # knappar av plåt
                X,Y=D.xy(); d=np.hypot(X-c[0],Y-c[1]); m=cirk(D,c,1.55); D.pa(m,f,None,1.15-.5*np.clip((X-c[0]+c[1]-Y)/3+.3,0,1)); D.H=D.H*(1-m)+m*(.3+.7*np.sqrt(np.clip(1-(d/1.7)**2,0,1)))
            marke(D,textmask(D,'KÖR',(8.6,20.4),.95),'#ffffff',.95); nott(D,1.,31,.2); D.somm([(-22,8.4),(22,8.4)]); D.somm([(-22,5.9),(22,5.9)])
        D.spara('conny_'+sida)
    # linnet: tvättat vitt, ribbat, med kvällens olja på
    D=Duk(-26,26,-4,60,'#d9d3bd'); X,Y=D.xy(); rb=.5+.5*np.cos(X*2*math.pi/.62); D.C[...,:3]*=(.90+.12*rb)[...,None]; D.H+=.07*(rb-.5); n=brus(D.W,D.Hh,60,41); D.pa(np.clip((n-.35)*1.4,0,1)*.3,'#a8976a')
    for x,y,r in((-5,24,2.9),(3.2,17,3.5),(-2.2,11,2.3),(5.6,29,1.7),(-7,17,2),(.8,33,1.3),(7.6,11,2.6)): d=np.hypot(X-x+(brus(D.W,D.Hh,64,int(x*9+90))-.5)*2.6,(Y-y)*.82+(brus(D.W,D.Hh,58,int(y*7))-.5)*2.6); D.pa(np.clip((r-d)*1.6,0,1)*.8,'#2a2119'); D.pa(np.clip((r*1.5-d)*.5,0,1)*.25,'#4a3a26')
    for i in range(4): D.pa(D.linje([(2.4+i*1.5,15.5-i*.3),(2.0+i*1.55,11.6-abs(i-1.3)*.5)],1.05,mjuk=5)*.72,'#1f1812')             # fyra fingrar har torkats av
    D.spara('conny_linne')
def krage(): denim(Duk(-26,26,0,54),'#2a4566','#4f7399','#8aa8c1',13).spara('conny_krage')
# ---------------- tatueringarna: x är vinkeln runt armen (0 utåt) gånger radien, y längs armen ----------------
def tat(D,m,f,a=.86): D.pa(m*a*(.82+.3*brus(D.W,D.Hh,16,3)),f)
def hjarta(x,y,s): return[(x+s*.95*math.sin(t)**3,y+s*(.8*math.cos(t)-.32*math.cos(2*t)-.12*math.cos(3*t)-.05*math.cos(4*t))) for t in np.linspace(0,6.2832,50)]
def tatueringar():
    B='#1d2a33'
    D=Duk(-20,20,-28,6); tat(D,D.poly(hjarta(0,-8.6,5.2)),B); tat(D,D.poly(hjarta(0,-8.6,4.6)),'#a32a24'); tat(D,D.linje([(-1.9,-6.6),(-2.6,-8.4)],.5,mjuk=3),'#dd8a78')
    b=lambda o:[(x,-9.4+o+1.1*math.sin(x*.42)) for x in np.linspace(-6.9,6.9,24)]; tat(D,D.poly(b(1.75)+b(-1.75)[::-1]),B); tat(D,D.poly([(x*.96,y) for x,y in b(1.35)]+[(x*.96,y) for x,y in b(-1.35)[::-1]]),'#dcc59a'); tat(D,textmask(D,'MORSAN',(0,-9.3),1.75,'georgiab.ttf'),B,1.)
    for q in(-1,1):
        for i in range(3): tat(D,D.linje([(q*(4.4+i*.5),-5+i*1.3),(q*(7.4-i*.2),-3.4+i*1.5)],.42),B)
    D.spara('conny_arm')
    D=Duk(-26,26,-28,6)                                                                                                                # Tompa: korslagda kolvar och en låga
    for v in(-.62,.62):
        r=lambda x,y:(x*math.cos(v)-y*math.sin(v),-9+x*math.sin(v)+y*math.cos(v))
        tat(D,D.linje([r(0,-6),r(0,3)],1.5),B); tat(D,D.linje([r(0,-5.6),r(0,2.6)],.7),'#8a9aa0'); tat(D,D.poly([r(-2.4,2.2),r(2.4,2.2),r(2.4,6.2),r(-2.4,6.2)]),B); tat(D,D.poly([r(-2,2.6),r(2,2.6),r(2,5.8),r(-2,5.8)]),'#8a9aa0')
        for h in(4.3,5.1): tat(D,D.linje([r(-2,h),r(2,h)],.26),B)
        tat(D,cirk(D,r(0,-6.2),1.5),B); tat(D,cirk(D,r(0,-6.2),.8),'#c98a70')
    tat(D,textmask(D,'RAGGARE',(0,-19.2),2.2,'impact.ttf',gles=.3),B)
    D.spara('tompa_arm')
    D=Duk(-20,20,-24,5)                                                                                                                # underarmen: lågor från handleden
    for lag,(f,s) in enumerate(((B,1.),('#a33a1e',.86),('#d99a35',.58))):
        L=D.mask(lambda d,q:d.rectangle([*q(-19,-17.2-(1-s)*6),*q(19,-23)],fill=255))
        for i in range(9):                                                                                                             # böjda tungor, som på en raggarbil
            x=-17+i*4.25; h=(8+4*((i*37%10)/10))*s; b_=2.3*s; t=np.linspace(0,1,22); m=x+1.5*np.sin(t*4.4)*t*1.2; w=b_*(1-t)**.8*(1+.35*np.sin(t*5)); y=-18.4+t*h; L=np.maximum(L,D.poly([(a-c,e) for a,c,e in zip(m,w,y)]+[(a+c,e) for a,c,e in zip(m[::-1],w[::-1],y[::-1])]))
        tat(D,L,f)
    D.spara('tompa_under')
# ---------------- TOMPA: skinnvästen. Texten är målad för hand med vit burkfärg ----------------
def skinn(D,f0,f1,seed):
    n=brus(D.W,D.Hh,80,seed)*.5+brus(D.W,D.Hh,14,seed+1)*.3+brus(D.W,D.Hh,3.2,seed+2)*.2; a,b=[np.array(hx(q),np.float32)/255 for q in(f0,f1)]; D.C[...,:3]=a+(b-a)*n[...,None]; D.C[...,3]=1; D.H+=.12*(brus(D.W,D.Hh,4,seed+3)-.5); sp=np.abs(brus(D.W,D.Hh,26,seed+4)-.5); m=np.clip(1-sp/.018,0,1)*(brus(D.W,D.Hh,70,seed+5)>.5); D.H-=.16*m; D.pa(m*.35,'#5a4a40'); return D
def malad(D,text,c,hojd,seed,lut=.05,bredd=1.):
    """penseldrag: kanten är ojämn, färgen har spruckit och runnit lite"""
    m=textmask(D,text,c,hojd,'impact.ttf',lut=lut,bredd=bredd,gles=.75,mjuk=2.6); n=brus(D.W,D.Hh,11,seed)-.5; n2=brus(D.W,D.Hh,3.5,seed+1)-.5; m=np.clip((m-.5+n*.34+n2*.16)*7+.5,0,1); r=np.random.default_rng(seed)
    X,Y=D.xy(); 
    for _ in range(5):
        x=c[0]+r.uniform(-.44,.44)*len(text)*hojd*.5; y=c[1]-hojd*.42; l=r.uniform(.8,2.6); k=D.linje([(x,y+1.4),(x+.05,y-l)],.34); m=np.maximum(m,k*(D.mask(lambda d,q:d.rectangle([*q(x-.5,y+1.6),*q(x+.5,y-l)],fill=255))))if np.max(m[(abs(X-x)<.3)&(abs(Y-y-.6)<.5)],initial=0)>.7 else m
    sp=np.clip(1-np.abs(brus(D.W,D.Hh,20,seed+4)-.5)/.016,0,1)*(brus(D.W,D.Hh,60,seed+5)>.52); m=m*(1-.75*sp); D.pa(m,'#efe9da',None,.9+.14*brus(D.W,D.Hh,6,seed+2,3.)); D.H+=m*.14
def tompa():
    for sida in('bak','fram'):
        D=skinn(Duk(-32,32,0,58),'#151211','#3b302b',50 if sida=='bak' else 60)
        if sida=='bak':
            D.somm([(-26,42),(0,40.6),(26,42)],'#0c0a0a',dubbel=.7); malad(D,'KUKEN',(0,30.4),10.4,5,.045,.90); malad(D,'STÅR!',(.4,16.4),10.4,6,-.03,.95)
        else:
            for q in(-1,1): D.somm([(q*25,40),(q*7,38.6)],'#0c0a0a',dubbel=.7); D.somm([(q*17,38),(q*16,4)],'#0c0a0a',dubbel=.6); D.somm([(q*15.2,20),(q*24,24)],'#0c0a0a',dubbel=.9)
            marke(D,cirk(D,(16.6,32.5),3.9),'#ece2c6',.4,.5,.07); kantband(D,(16.6,32.5),3.8,.7,'#a81f1a',.56,52); marke(D,textmask(D,'54',(16.6,32.6),3.6,bredd=1.1),'#14120f',.56)
            marke(D,D.poly([(-20.4,34.6),(-11.4,34.6),(-11.4,30.4),(-20.4,30.4)]),'#17130f',.4); marke(D,D.poly([(-20,34.2),(-11.8,34.2),(-11.8,30.8),(-20,30.8)]),'#a81f1a',.5); marke(D,textmask(D,'TOMPA',(-15.9,32.5),2.3,bredd=1.05,gles=.16),'#f4ead0',.62)
        D.somm([(-28,4.6),(28,4.6)],'#0c0a0a'); D.spara('tompa_'+sida)
def byxor(namn,f,seed):
    """jeansben, utvecklat: x är vinkeln (0 fram) gånger radien, y längs benet"""
    D=denim(Duk(-34,34,-34,10),*f,seed); X,Y=D.xy(); D.pa(np.exp(-(X/6.5)**2)*np.clip(brus(D.W,D.Hh,40,seed+6)*1.5-.2,0,1)*.5,f[2])
    for q in(-1,1): D.somm([(q*15.5,10),(q*15,-34)],dubbel=.7)
    nott(D,1.,seed+9,.3,'#20201f'); D.spara(namn)
vilka=sys.argv[2:] or['conny','tat','tompa','ben']
if 'conny' in vilka: conny()
if 'conny' in vilka or 'krage' in vilka: krage()
if 'tat' in vilka: tatueringar()
if 'tompa' in vilka: tompa()
if 'ben' in vilka: byxor('conny_ben',('#1f3450','#3d5d80','#8ea9bf'),71); byxor('tompa_ben',('#161f2c','#2c3e54','#64798e'),81)
