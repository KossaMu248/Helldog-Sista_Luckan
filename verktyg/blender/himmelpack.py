"""Steg 2 av 2 för ovädershimlen: <mapp>/himmel.png (himmel.py) till src/himmelbild.js.  python himmelpack.py <mapp>   (kräver pillow)"""
import sys, io, os, base64
from PIL import Image
ROT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); I=Image.open(sys.argv[1]+'/himmel.png').convert('RGB'); b=io.BytesIO(); I.save(b,'WEBP',quality=90,method=6)
with open(ROT+'/src/himmelbild.js','w',encoding='utf-8',newline='\n') as f: f.write('/* ovädershimlen i slut A, gjord i Blender: verktyg/blender/himmel.py och himmelpack.py. Ändra aldrig här */\nconst HIMBILD="data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+'";\n')
print('himmelbild.js',len(b.getvalue())//1024,'kB',I.size)
