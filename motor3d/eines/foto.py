"""Fotogrames solts a qualsevol instant, sense veu ni render: python3 motor3d/eines/foto.py <dir> 0.5,1.5,… [columnes] [amplada] → /tmp/foto/<clau>.jpg"""
import sys,json,pathlib,subprocess,time; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent))
import render3d as R; from playwright.sync_api import sync_playwright
d=(R.ROOT/sys.argv[1]).resolve(); T=[float(x) for x in sys.argv[2].split(',')]; J=json.loads((d/'short.json').read_text()); key=J['key']; C=int(sys.argv[3]) if len(sys.argv)>3 else 3; W=int(sys.argv[4]) if len(sys.argv)>4 else 640
od=pathlib.Path('/tmp/foto')/key; od.mkdir(parents=True,exist_ok=True); [f.unlink() for f in od.glob('*.jpg')]
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,key,.75)
    for k,t in enumerate(T): t0=time.time(); g.evaluate(f'seek({t})'); g.screenshot(path=str(od/f'{k:02d}.jpg'),type='jpeg',quality=92); print(t,f'{time.time()-t0:.2f}s',flush=True)
    if g._err: print('ERR',g._err[:6])
    b.close()
n=len(T); c=min(n,C); subprocess.run(['ffmpeg','-y','-v','error','-framerate','1','-i',str(od/'%02d.jpg'),'-vf',f'scale={W}:-1,tile={c}x{-(-n//c)}','-frames:v','1','-q:v','3',f'/tmp/foto/{key}.jpg'],check=True)
