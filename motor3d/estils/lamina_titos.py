import base64,pathlib,subprocess
from playwright.sync_api import sync_playwright
R='/home/claude/fabrica-videos/';S=R+'videos/S02-aguanta/estornudo/short.mp4'
N=['El Tito d’ara','Dibuixos animats','Paper retallat','Còmic','Dibuixat a mà','Volum suau','Cos sencer']
def fr(v,t,o): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',v,'-frames:v','1','-q:v','2',o],check=True);return 'data:image/jpeg;base64,'+base64.b64encode(open(o,'rb').read()).decode()
ft='data:font/ttf;base64,'+base64.b64encode(pathlib.Path(R+'motor/fonts/BricolageGrotesque.ttf').read_bytes()).decode()
F='@font-face{font-family:B;src:url(%s);font-weight:200 800}'%ft
def cel(i):
    v=S if i==1 else f'/tmp/est_{i}.mp4';T=[1.65,3.0,4.45,5.75] if i==1 else [1.55,5.8]
    return f'<div class="c {"w" if i==1 else ""}"><div class=f>'+''.join(f'<div><img src="{fr(v,t,"/tmp/q.jpg")}"></div>' for t in T)+f'</div><p><b>{i}</b>{N[i-1]}</p></div>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1240,'height':2000})
    g.set_content(f'<style>{F}body{{margin:0;background:#EDEFF3;font-family:B;color:#14161d;padding:30px;width:1180px;display:grid;grid-template-columns:1fr 1fr;gap:26px}}.c{{background:#fff;border-radius:18px;overflow:hidden}}.w{{grid-column:1/3}}.w img{{margin-top:-34px!important}}.f{{display:flex;gap:4px}}.f div{{flex:1;height:380px;overflow:hidden}}.f img{{width:100%;display:block;margin-top:-26px}}p{{margin:0;padding:14px 16px 16px;display:flex;gap:16px;align-items:center;font-size:34px;font-weight:700}}b{{width:48px;height:48px;border-radius:50%;background:#14161d;color:#fff;display:grid;place-items:center;font-size:30px;font-weight:800}}</style>'+''.join(cel(i) for i in range(1,8)))
    g.wait_for_timeout(600);g.screenshot(path='/tmp/titos_comparats.png',full_page=True)
    g.set_viewport_size({'width':1080,'height':150})
    for i,n in enumerate(N,1):
        g.set_content(f'<style>{F}body{{margin:0;font:700 44px B;display:grid;justify-items:center}}div{{margin-top:26px;background:#14161d;color:#fff;border-radius:50px;padding:14px 34px 16px 18px;display:flex;gap:18px;align-items:center}}b{{background:#fff;color:#14161d;border-radius:50%;width:56px;height:56px;display:grid;place-items:center;font-weight:800}}</style><div><b>{i}</b>{n}</div>');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/tag{i}.png',omit_background=True)
    b.close()
