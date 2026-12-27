# captura tinta.html amb transparència: python capa.py carpeta t0 t1 fps "&prova=prova_mosquit&tito=1" [llista de t]
import sys,os
from full import serve,obre
import full
from playwright.sync_api import sync_playwright
full.PAG='tinta.html';d,a,b,fps,ex=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5];os.makedirs(d,exist_ok=True);port=serve()
with sync_playwright() as p:
    B,g,err=obre(p,port,0,'&ns=1'+ex);g.add_style_tag(content='html,body{background:transparent!important}')
    T=[float(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else [a+(i+.5)/fps for i in range(round((b-a)*fps))]
    for i,t in enumerate(T):g.evaluate(f'seek({t})');g.screenshot(path=f'{d}/{i:04d}.png',omit_background=True)
    print('fet',len(T),err[:3]);B.close()
