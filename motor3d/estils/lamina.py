import sys,io,base64,subprocess
sys.path.insert(0,'/home/claude/fabrica-videos/motor3d/estils')
from full import serve,obre
from playwright.sync_api import sync_playwright
b64=lambda b:'data:image/jpeg;base64,'+base64.b64encode(b).decode()
R='/home/claude/fabrica-videos/'
subprocess.run(['ffmpeg','-v','error','-y','-ss','2.2','-i',R+'videos/S02-aguanta/estornudo/short.mp4','-frames:v','1','/tmp/t1.jpg'],check=True)
from PIL import Image
N=[('1','El Tito d’ara'),('2','Tito 2.0'),('3','Cero, el maniquí'),('4','Cos de vidre'),('5','El senyor del manual'),('6','Una línia')]
F={};Sx={}
port=serve()
with sync_playwright() as p:
    for s in '23456':
        b,g,_=obre(p,port,s,'&ns=1');g.evaluate('seek(1.75)');F[s]=g.screenshot(type='jpeg',quality=92);b.close()
        b,g,_=obre(p,port,s,'&ns=1&sil=1');g.evaluate('seek(1.75)');Sx[s]=g.screenshot(type='jpeg',quality=92);b.close()
    im=Image.open('/tmp/t1.jpg').convert('RGB');o=io.BytesIO();im.save(o,'JPEG',quality=92);F['1']=o.getvalue()
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.set_content('<body style="margin:0;background:#fff"><svg width="0" height="0"><filter id="k"><feColorMatrix color-interpolation-filters="sRGB" values="0 0 0 0 .08 0 0 0 0 .08 0 0 0 0 .12 0 0 0 60 -3"/></filter></svg><div id="t" style="position:absolute;left:0;top:0;transform-origin:0 0;filter:url(#k)"></div>')
    g.add_script_tag(path=R+'motor/tito.js');g.evaluate("t.innerHTML=Tito.svg(400);const s=t.querySelector('svg');s.style.overflow='visible';try{Tito.render(s,3,0,'ok',{})}catch(e){}")
    print(g.evaluate("(()=>{const s=t.querySelector('svg');return [s.getAttribute('viewBox'),s.getBoundingClientRect().width,s.getBoundingClientRect().height]})()"))
    g.evaluate("t.style.transform='translate(-20px,270px) scale(2.8)'");Sx['1']=g.screenshot(type='jpeg',quality=92)
    cells=''.join(f'''<div class=c><div class=f><img style="margin-top:{-66 if n=='1' else -24}px" src="{b64(F[n])}"></div><div class=s><img src="{b64(Sx[n])}"></div><b>{n}</b><h2>{t}</h2></div>''' for n,t in N)
    g=b.new_page(viewport={'width':1240,'height':1780})
    import pathlib
    ft=b64(pathlib.Path(R+'motor/fonts/BricolageGrotesque.ttf').read_bytes()).replace('image/jpeg','font/ttf')
    g.set_content(f'''<style>@font-face{{font-family:B;src:url({ft});font-weight:200 800}}body{{margin:0;background:#EDEFF3;font-family:B;color:#14161d;padding:30px;width:1180px;display:grid;grid-template-columns:1fr 1fr;gap:26px}}.c{{position:relative;height:554px;background:#fff;border-radius:18px;overflow:hidden}}.f{{position:absolute;left:0;top:0;width:360px;height:474px;overflow:hidden}}.f img{{width:360px;margin-top:-24px;display:block}}.s{{position:absolute;right:18px;top:104px;width:178px;height:262px;overflow:hidden}}.s img{{width:178px;margin-top:-14px}}b{{position:absolute;left:16px;bottom:14px;width:52px;height:52px;border-radius:50%;background:#14161d;color:#fff;display:grid;place-items:center;font-size:32px;font-weight:800}}h2{{position:absolute;left:84px;bottom:20px;margin:0;font-size:36px;font-weight:700;line-height:1}}</style>{cells}''')
    g.wait_for_timeout(600);g.screenshot(path='/tmp/estils_comparats.png');b.close()
