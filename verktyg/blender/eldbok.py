"""Lägger ihop bilderna från eld.py till src/eldbok.js: 48 rutor eld och 48 rutor rök som går runt utan skarv.
   python verktyg/blender/eldbok.py <mapp>     Arket är grått, tre delar under varandra: eldens hetta, rökens täthet, rökens ljus. Färg och kant sätts i shadern (lagor.js)."""
import sys,glob,io,base64,os
import numpy as np
from PIL import Image,ImageFilter
M=sys.argv[1]; ROT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); N,K,R=48,8,6; W,H=128,176
def las(v):
    L=sorted(glob.glob(f'{M}/{v}_[0-9]*.png')); assert len(L)>=64,(v,len(L)); return [Image.open(f).convert('RGBA') for f in L[:64]]
def runt(F): return [F[i]*(w:=i/16)+F[48+i]*(1-w) if i<16 else F[i] for i in range(N)]
med=lambda a:np.asarray(Image.fromarray(a).filter(ImageFilter.MedianFilter(5)),float)/255
E=[med(np.asarray(im)[...,0]) for im in las('eld')]; Q=las('rok'); D=[med(np.asarray(im)[...,3]) for im in Q]; G=[med(np.asarray(im)[...,0]) for im in Q]
def ram(L,marg=.02):
    """samma utsnitt för alla rutor: det som någonsin syns"""
    m=np.max(L,0)>.05; y=np.where(m.any(1))[0]; x=np.where(m.any(0))[0]; h,w=m.shape; c=w/2; b=max(c-x[0],x[-1]-c)+w*marg; return max(0,int(c-b)),max(0,int(y[0]-h*marg)),min(w,int(c+b)),min(h,y[-1]+1)
def ark(L,r):
    A=np.zeros((R*H,K*W))
    for i,f in enumerate(L):
        im=Image.fromarray((np.clip(f,0,1)*255).astype('uint8')).crop(r).resize((W-4,H-4),Image.LANCZOS); y,x=i//K*H,i%K*W; A[y+2:y+H-2,x+2:x+W-2]=np.asarray(im)/255
    return A
re,rr=ram(E),ram(D); print('utsnitt',re,rr); a=np.vstack([ark(runt(E),re),ark(runt(D),rr),ark(runt(G),rr)]); im=Image.fromarray((a*255).astype('uint8')); im.save(f'{M}/ark.png')
b=io.BytesIO(); im.save(b,'WEBP',quality=74,method=6); s=base64.b64encode(b.getvalue()).decode()
open(f'{ROT}/src/eldbok.js','w',encoding='utf-8',newline='\n').write('/* Eld och rök, simulerade i Blender. Skrivs av verktyg/blender/eldbok.py (simuleringen: eld.py). Ändra där, aldrig här. Tre delar under varandra: hetta, rökens täthet, rökens ljus. 48 rutor, 8 i bredd */\nconst ELDBOK={n:48,k:8,r:6,b:"data:image/webp;base64,'+s+'"};\n'); print('eldbok',len(s)//1024,'kB',im.size)
