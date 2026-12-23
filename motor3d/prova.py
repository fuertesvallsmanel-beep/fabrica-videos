"""Fotogrames de prova d'un Short nou abans de tenir la veu: python3 motor3d/prova.py videos/S04-gener/<clau> [i-j]  → /tmp/pr/<clau>.jpg (2 per pla)"""
import sys,pathlib,subprocess; sys.path.insert(0,str(pathlib.Path(__file__).parent)); import render3d as R
from playwright.sync_api import sync_playwright
d=(R.ROOT/sys.argv[1]).resolve(); k=d.name; J=__import__('json').loads((d/'short.json').read_text()) if (d/'short.json').exists() else {'key':k}; AM=J.get('w',1080)>1200; o=pathlib.Path('/tmp/pr')/k; o.mkdir(parents=True,exist_ok=True); [f.unlink() for f in o.glob('*.jpg')]
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,J['key'],.5); I=g.evaluate('info'); S=I['shots']; nn=sys.argv[2].split('|') if len(sys.argv)>2 and not sys.argv[2][0].isdigit() else None; r=[int(x) for x in sys.argv[2].split('-')] if len(sys.argv)>2 and not nn else [0,999]
    n=0
    for i,(nm,t,dd) in enumerate(S):
        if not r[0]<=i<=r[-1] or (nn and nm not in nn): continue
        for u in ((.35,.88) if dd>1.3 else (.75,)): g.evaluate(f'seek({t+dd*u})'); g.screenshot(path=str(o/f'{n:03d}.jpg'),type='jpeg',quality=85); n+=1
        print(i,nm,round(t,1),round(dd,2))
    print('ERR',g._err[:3])
subprocess.run(['ffmpeg','-y','-v','error','-framerate','1','-i',str(o/'%03d.jpg'),'-vf',f'scale=460:-1,tile=4x{-(-n//4)}' if AM else f'scale=230:-1,tile=9x{-(-n//9)}','-frames:v','1','-q:v','3',f'/tmp/pr/{k}.jpg'],check=True)
