# full previ: 1 fotograma (al 60 %) de cada pla → /tmp/PRE_<clau>.jpg. pre.py dir [frac]
import sys,pathlib,json,io; sys.path.insert(0,'/home/claude/fabrica-videos/motor3d'); import render3d as R
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
d=(R.ROOT/sys.argv[1]).resolve(); f=float(sys.argv[2]) if len(sys.argv)>2 else .6
J=json.loads((d/'short.json').read_text()) if (d/'short.json').exists() else {'key':d.name}
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,J['key'],J.get('scale',.75)); S=g.evaluate('info')['shots']; I=[]
    for s in S:
        t=s[1]+s[2]*f
        for q in range(2): g.evaluate(f'seek({t+q/30})')
        im=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85))).convert('RGB').resize((270,480)); ImageDraw.Draw(im).text((5,465),f'{s[0]} {t:.1f}s',fill='white',stroke_width=2,stroke_fill='black'); I.append(im)
    c=9; r=-(-len(I)//c); o=Image.new('RGB',(270*c,480*r))
    for i,im in enumerate(I): o.paste(im,(270*(i%c),480*(i//c)))
    o.save(f'/tmp/PRE_{d.name}.jpg',quality=86); print(len(I),g._err[:3])
