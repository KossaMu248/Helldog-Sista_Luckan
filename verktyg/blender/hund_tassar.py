# Tassarna och den trasiga byxkanten. Läses in av hund.py. Foten står på y = -20.2, +x är utsidan, tårna framåt (+z)
n=40; tg=A([(-3.4 if i%5==2 else -1.5 if i%5==4 else .3)+slump(-.6,.6) for i in range(n)]); R=[]
for y,ut_ in((-12.6,-.5),(-12.8,.25),(-14,.55),(-15.2,.8),(-15.2,.1),(-13.5,-.6)):
    R.append([])
    for i,a in enumerate(np.arange(n)/n*6.2832): q=CY(Y,a,-12.6)+A([math.sin(a),0,math.cos(a)])*ut_; q[1]=y+(tg[i] if y<-15 else 0); R[-1].append(q)
p,f=vand(*varv(R)); stycke('sh',p,f,lambda P:mix(BYX*.95,BYX*.6,sm(-13.5,-17,P[:,1])),.3)
MARK=-20.2; TX=(-6.7,-2.35,2.35,6.7); TZ=(15.,18.6,18.9,15.6)
p,f=voxel([ror([(0,7,-1,7.2),(0,-2,-1.2,6.6),(0,-9,-1.6,6.7)],9,22),ell((0,-14.6,-3.6),(6.7,6.2,6.2),20,14),ror([(0,-7,-.5,6.5),(0,-11.4,6,7.1),(0,-14.8,11.5,7)],9,22,.9,(0,1,.5)),ell((0,-15.8,10.5),(9.4,4.9,6.6),22,14)],.75,6)
n_=normaler(p,f); d=sum(veck(p,[(x,-8.5,10),(x*1.1,-12,14),(x*1.2,-16,17)],.8,.7) for x in(-4.3,0,4.3)); p=p+n_*d[:,None]; p[:,1]=np.maximum(p[:,1],MARK); p,f=glesa(p,f,760); FOT=Yta(p,f); stycke('bo',p,f,lambda P:mix(PALS,PALS*.7,sm(-16,-20,P[:,1])),2.4)
def klo(d,p,rikt,ner,l,r_):
    a=A(p,float); e,q=enh(rikt),enh(ner); stycke(d,*ror([(*(a-e*1.4),r_),(*(a+e*l*.35),r_*.95),(*(a+e*l*.72+q*l*.14),r_*.6),(*(a+e*l+q*l*.36),r_*.06)],8,8,.85,None,(0,0)),lambda P:mix(HORN*.95,HORN*.4,sm(l*.35,l,np.linalg.norm(P-a,axis=1))),3.3)
for x,z in zip(TX,TZ):
    p,f=ror([(x*.72,-12.6,8.5,2.9),(x*.95,-13.4,z-4.6,3.35),(x*1.03,-15.9,z-.6,3.15),(x*1.05,-17.6,z+1.1,2.5)],10,11,.96); p[:,1]=np.maximum(p[:,1],MARK); stycke('bo',p,f,lambda P:mix(PALS*1.06,PALS*.72,sm(-15,-19.5,P[:,1])),2.4); klo('bo',(x*1.06,-17.2,z+2.6),(x*.03,-.18,1),(0,-1,0),5.4,1.3)
    flamma('bo',Yta(*ihop([(p,f),(DEL['bo'][0][0],DEL['bo'][0][1])])),[(x*1.04,-13.5,z+3),(x*.95,-8,z-3),(x*.72,-4,z-7)],1.5,3.3,None,.38)
klo('bo',(-7.4,-10.6,2.5),(-.5,-.75,.45),(.3,-1,0),3.4,1.05)                                  # sporren på insidan
for lag,(y,l) in enumerate(((-1,6.5),(-5,6.5))):                                             # pälsen som väller fram under byxan
    for i in range(11):
        a=(i+.5*lag)/11*6.283; v=A([math.sin(a),0,math.cos(a)]); bak=.5-.5*v[2]; tuva('bo',FOT,CY(FOT,a,y),(v[0]*.35,-1,v[2]*.35),l*(.75+.45*bak)*slump(.85,1.15),2.3,PALS*slump(.85,1.15),.25+.35*bak)
for x,y in((-2.5,-8),(2.5,-8.5),(0,-11.5)): tuva('bo',FOT,(x,y,-12),(x*.1,-.5,-1),6.5,2.2,PALS*slump(.85,1.1),.55)     # hälen
