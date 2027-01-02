"""Lägger ihop bilderna från mynning.py till src/mynningsbok.js.   python verktyg/blender/mynningsbok.py <mapp>
   20 rutor, 10 i bredd. Övre halvan är hettan, undre rökens täthet. Färg och kanter sätts i mynning.js"""
import sys,glob,io,base64,os
import numpy as np
from PIL import Image
M=sys.argv[1]; ROT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); W,H,K=102,152,10
L=[np.asarray(Image.open(f).convert('RGB'),float)/255 for f in sorted(glob.glob(f'{M}/my_[0-9]*.png'))[:20]]; assert len(L)==20
m=np.max([a.max(2) for a in L],0)>.06; y=np.where(m.any(1))[0]; x=np.where(m.any(0))[0]; c=m.shape[1]/2; b=max(c-x[0],x[-1]-c)*1.05; r=(int(c-b),max(0,int(y[0]-4)),int(c+b),int(y[-1]+1)); hg=max(a[...,0].max() for a in L); tg=max(a[...,1][a[...,0]<.1].max() for a in L[14:])
A=np.zeros((H*4,W*K))
for i,a in enumerate(L):
    for j,(k,g) in enumerate(((0,hg),(1,tg))):
        im=Image.fromarray((np.clip(a[...,k]/g,0,1)*255).astype('uint8')).crop(r).resize((W-4,H-4),Image.LANCZOS); Y=(j*2+i//K)*H; X=i%K*W; A[Y+2:Y+H-2,X+2:X+W-2]=np.asarray(im)/255
b=io.BytesIO(); Image.fromarray((A*255).astype('uint8')).save(b,'WEBP',quality=80,method=6); s=base64.b64encode(b.getvalue()).decode()
open(f'{ROT}/src/mynningsbok.js','w',encoding='utf-8',newline='\n').write('/* Mynningsflamman ur Bettan, simulerad i Blender (verktyg/blender/mynning.py). Skrivs av mynningsbok.py. Ändra där, aldrig här */\nconst MYNBOK="data:image/webp;base64,'+s+'";\n'); print('mynningsbok',len(s)//1024,'kB, utsnitt',r)
