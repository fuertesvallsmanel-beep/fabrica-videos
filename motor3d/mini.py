"""Miniatures: python3 motor3d/mini.py videos/<dir>/mini A,B,C → <dir>/mini/A.jpg (1280×720) + /tmp/mini.jpg (full a mida real i a 168 px, com al mòbil)"""
import sys,json,subprocess,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).parent)); import render3d as R
from playwright.sync_api import sync_playwright
d=(R.ROOT/sys.argv[1]).resolve(); V=sys.argv[2].split(','); J=json.loads((d/'short.json').read_text())
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,J['key'],1); g.add_style_tag(content='#sub,#gr{display:none!important}'); S={s[0]:s for s in g.evaluate('info')['shots']}
    for k in V: g.evaluate(f'seek({S[k][1]+.62})'); g.screenshot(path=str(d/f'{k}.png')); subprocess.run(['ffmpeg','-y','-v','error','-i',str(d/f'{k}.png'),'-vf','scale=1280:720:flags=lanczos','-q:v','2',str(d/f'{k}.jpg')],check=True); (d/f'{k}.png').unlink()
    print(g._err[:3]); b.close()
n=len(V); i=sum([['-i',str(d/f'{k}.jpg')] for k in V],[])
f=''.join(f'[{j}]split[a{j}][b{j}];[a{j}]scale=640:-1[c{j}];[b{j}]scale=168:-1,pad=640:110:0:8:black[d{j}];[c{j}][d{j}]vstack[e{j}];' for j in range(n))+''.join(f'[e{j}]' for j in range(n))+(f'hstack={n}' if n>1 else 'null')
subprocess.run(['ffmpeg','-y','-v','error',*i,'-filter_complex',f,'-q:v','2','/tmp/mini.jpg'],check=True)
