# fotogrames a mida real: gran.py dir nom:frac nom:frac …
import sys,pathlib; sys.path.insert(0,'/home/claude/fabrica-videos/motor3d'); import render3d as R, time
from playwright.sync_api import sync_playwright
d=(R.ROOT/sys.argv[1]).resolve(); J=__import__('json').loads((d/'short.json').read_text()) if (d/'short.json').exists() else {'key':d.name}
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,J['key'],J.get('scale',.75)); S={s[0]:s for s in g.evaluate('info')['shots']}
    for i,a in enumerate(sys.argv[2:]):
        n,f=a.rsplit(':',1); s=S[n]; t=s[1]+s[2]*float(f); g.evaluate(f'seek({t})'); t0=time.time()
        for q in range(5): g.evaluate(f'seek({t+q/30})'); g.screenshot(path=f'/tmp/g{i}.jpg',type='jpeg',quality=90)
        print(n,round((time.time()-t0)/5,2),'s/f')
    print(g._err[:3])
