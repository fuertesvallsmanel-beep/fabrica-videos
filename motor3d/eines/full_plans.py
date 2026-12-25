# fg.py i-j|nom,nom [fracs]  → /tmp/gm/<idx>_<k>.jpg (960 px)
import sys,pathlib,json; sys.path.insert(0,'/home/claude/fabrica-videos/motor3d'); import render3d as R
from playwright.sync_api import sync_playwright
from PIL import Image; import io
d=R.ROOT/'videos/007-gemelos'; o=pathlib.Path('/tmp/gm'); o.mkdir(exist_ok=True); a=sys.argv[1]; fr=[float(x) for x in (sys.argv[2] if len(sys.argv)>2 else '.35,.85').split(',')]
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,'gemelos',.5); S=g.evaluate('info')['shots']
    ids=range(int(a.split('-')[0]),min(len(S),int(a.split('-')[1])+1)) if a[0].isdigit() else [i for i,s in enumerate(S) if s[0] in a.split(',')]
    for i in ids:
        for k,u in enumerate(fr):
            g.evaluate(f'seek({S[i][1]+S[i][2]*u})'); im=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=88))); im.resize((960,540)).save(o/f'{i:03d}_{k}.jpg',quality=88)
        print(i,S[i][0],flush=True)
    print('N',len(S),'ERR',g._err[:6])
