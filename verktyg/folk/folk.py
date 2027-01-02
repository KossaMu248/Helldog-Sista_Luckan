"""Steg 2 av 2: folket byggs i Blender. Körs med Blenders egen python (pip install bpy).
   python3 verktyg/folk/folk.py <mapp med folk.json> [bara=kropp|huvud|klader] [figur=namn,namn] [--delvis] [--blend]
   --delvis byter bara det som byggdes om i src/folkmodell.js (en halv minut i stället för tre): bara=klader eller bara=huvud figur=namn
   nat.py verktygen, kropp.py kroppen och kläderna (en form per plagg, delas av alla), huvud.py huvudena (ett per figur med bl:1 i data.js), ut.py skriver src/folkmodell.js."""
import json, sys, os, time
from importlib.machinery import SourceFileLoader
sys.dont_write_bytecode=True
HAR=os.path.dirname(os.path.abspath(__file__)); ROT=os.path.dirname(os.path.dirname(HAR)); T0=time.time()
args=[a for a in sys.argv[1:] if not a.startswith('-') and '=' not in a]; MAPP=args[0] if args else '.'; VAL=dict(a.split('=') for a in sys.argv[1:] if '=' in a); BLEND='--blend' in sys.argv
# delarna läses in som vanliga moduler, men i samma namnrymd: de bygger vidare på varandras former och färger
def las(n): SourceFileLoader('__main__',f'{HAR}/{n}.py').exec_module(sys.modules['__main__']); print(n,round(time.time()-T0,1),'s',flush=True)
las('nat'); BAS=json.load(open(MAPP+'/folk.json'))
if VAL.get('bara') not in('huvud','klader'): las('kropp')
if VAL.get('bara') not in('kropp','klader') and os.path.exists(HAR+'/huvud.py'): las('huvud')
if VAL.get('bara') not in('huvud','klader'): las('trasor')
if VAL.get('bara')!='huvud': las('finklader')
las('ut')
