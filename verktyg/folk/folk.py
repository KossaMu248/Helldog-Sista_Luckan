"""Steg 2 av 2: folket byggs i Blender. Körs med Blenders egen python (pip install bpy).
   python3 verktyg/folk/folk.py <mapp med folk.json> [bara=kropp|huvud] [--blend]
   nat.py verktygen, kropp.py kroppen och kläderna (en form per plagg, delas av alla), huvud.py huvudena (ett per figur med bl:1 i data.js), ut.py skriver src/folkmodell.js."""
import json, sys, os, base64, zlib, time
HAR=os.path.dirname(os.path.abspath(__file__)); ROT=os.path.dirname(os.path.dirname(HAR)); T0=time.time()
args=[a for a in sys.argv[1:] if not a.startswith('-') and '=' not in a]; MAPP=args[0] if args else '.'; VAL=dict(a.split('=') for a in sys.argv[1:] if '=' in a); BLEND='--blend' in sys.argv
def las(n): exec(compile(open(f'{HAR}/{n}.py',encoding='utf-8').read(),f'{HAR}/{n}.py','exec'),globals()); print(n,round(time.time()-T0,1),'s',flush=True)
las('nat'); BAS=json.load(open(MAPP+'/folk.json'))
if VAL.get('bara')!='huvud': las('kropp')
if VAL.get('bara')!='kropp' and os.path.exists(HAR+'/huvud.py'): las('huvud')
if VAL.get('bara')!='huvud': las('trasor')
las('ut')
