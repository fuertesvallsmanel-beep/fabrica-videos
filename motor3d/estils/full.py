# full de fotogrames: python3 full.py 2,3 "0.6,1.7,3.2,4.4,5.3,6.2"
import os,sys,pathlib,functools,http.server,threading,io
from playwright.sync_api import sync_playwright
from PIL import Image
D=pathlib.Path(__file__).resolve().parents[2]
PAG='estils.html'  # o titos.html (--titos)
for k in ('titos','tinta'):
    if '--'+k in sys.argv:
        PAG=k+'.html'
        if 'rend' not in sys.argv[0]: sys.argv.remove('--'+k)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(D)));threading.Thread(target=s.serve_forever,daemon=True).start();return s.server_port
def obre(p,port,s,ns=''):
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});err=[]
    g.on('pageerror',lambda e:err.append(str(e)));g.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    g.goto(f'http://127.0.0.1:{port}/motor3d/estils/{PAG}?s={s}{ns}'+os.environ.get('TINTA_Q',''))
    try:g.wait_for_function('window.ready',timeout=120000)
    except Exception:print('ERR',s,err[:4]);raise
    return b,g,err
if __name__=='__main__':
    port=serve();T=[float(x) for x in sys.argv[2].split(',')];w=int(sys.argv[3]) if len(sys.argv)>3 else 330;h=w*16//9
    with sync_playwright() as p:
        for s in sys.argv[1].split(','):
            b,g,err=obre(p,port,s);im=Image.new('RGB',(w*len(T),h))
            for i,t in enumerate(T):
                g.evaluate(f'seek({t})');im.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((w,h),Image.LANCZOS),(i*w,0))
            im.save(f'/tmp/es_{s}.jpg',quality=90);print(s,err[:3]);b.close()
