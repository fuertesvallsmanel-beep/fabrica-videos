"""python3 caricatura/render.py foto 18.5,20 3 [ample] → /tmp/foto/caric.jpg · python3 caricatura/render.py video <sortida.mp4>"""
import os,sys,pathlib,subprocess,http.server,threading,functools,time; from multiprocessing import Process
from playwright.sync_api import sync_playwright
RT=pathlib.Path(__file__).resolve().parents[1]; MOD=__import__('os').environ.get('MOD','escena')
HTML='''<!doctype html><meta charset=utf8><style>@font-face{font-family:Brico;src:url(/motor/fonts/BricolageGrotesque.ttf);font-weight:200 800}body{margin:0;background:#000;overflow:hidden}</style><div id=a></div><script type=module>import {quadre,INI,FI} from '/caricatura/%s.js';await document.fonts.load('800 50px Brico');window.q=t=>{document.getElementById('a').innerHTML=quadre(t)};window.info=[INI,FI];window.q_='';window.quadre_=quadre;window.plans=(await import('/caricatura/%s.js')).PLANS||[];q(INI);window.ok=1</script>'''%(MOD,MOD)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        if s.path=='/p.html': b=HTML.encode(); s.send_response(200); s.send_header('content-type','text/html'); s.end_headers(); s.wfile.write(b)
        else: super().do_GET()
def serve(): v=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(RT))); threading.Thread(target=v.serve_forever,daemon=True).start(); return v.server_address[1]
def obre(pw,port):
    b=pw.chromium.launch(); g=b.new_page(viewport={'width':1920,'height':1080}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.on('console',lambda m:er.append(m.text) if m.type=='error' else 0); g.goto(f'http://127.0.0.1:{port}/p.html')
    try: g.wait_for_function('window.ok',timeout=15000)
    except Exception: print('ERROR',er[:5]); sys.exit(1)
    return b,g
def tros(k,n0,n1,out,ini):
    port=serve()
    with sync_playwright() as pw:
        b,g=obre(pw,port); f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(n0,n1): g.evaluate(f'q({ini+i/30})'); f.stdin.write(g.screenshot(type='jpeg',quality=97))
        f.stdin.close(); f.wait(); b.close()
if __name__=='__main__':
    if sys.argv[1]=='plans':   # plans <de> <a> <cols> <ample> [on 0..1]
        a,z,c,W=map(int,sys.argv[2:6]); on=[float(x) for x in (sys.argv[6] if len(sys.argv)>6 else '.72').split(',')]; d=pathlib.Path('/tmp/foto/caric'); d.mkdir(parents=True,exist_ok=True); [x.unlink() for x in d.glob('*')]
        with sync_playwright() as pw:
            b,g=obre(pw,serve()); P=g.evaluate('plans'); __import__('json').dump(P,open(f'/tmp/foto/plans_{MOD}.json','w')); P=P[a:z]; k=0
            for n,(q,t,dd,*_) in enumerate(P):
                for o in on: g.evaluate(f'q({t+dd*o})'); g.screenshot(path=str(d/f'{k:03d}.png')); k+=1
                print(f'{a+n}:{q}@{t}/{dd}',end='  ')
            b.close()
        subprocess.run(['ffmpeg','-y','-v','error','-framerate','1','-i',str(d/'%03d.png'),'-vf',f'scale={W}:-1,tile={c}x{-(-k//c)}','-frames:v','1','-q:v','3','/tmp/foto/caric.jpg'],check=True)
    elif sys.argv[1]=='mira':   # passa tots els instants (10 fps) sense pintar: errors i números no vàlids
        with sync_playwright() as pw:
            b,g=obre(pw,serve()); print(g.evaluate('''()=>{const R={};for(let t=info[0];t<info[1];t+=.1){let q='';for(const l of plans)if(t>=l[1]-1e-6)q=l[0];try{q_=quadre_(t);if(/NaN|undefined|Infinity/.test(q_))(R[q]=R[q]||[]).push('NaN '+t.toFixed(1))}catch(e){(R[q]=R[q]||[]).push(e.message+' '+t.toFixed(1))}}return Object.entries(R).map(([k,v])=>k+': '+v.length+' '+v[0])}''')); b.close()
    elif sys.argv[1]=='foto':
        T=[float(x) for x in sys.argv[2].split(',')]; c=int(sys.argv[3]); W=int(sys.argv[4]) if len(sys.argv)>4 else 640; d=pathlib.Path('/tmp/foto/caric'); d.mkdir(parents=True,exist_ok=True); [x.unlink() for x in d.glob('*')]
        with sync_playwright() as pw:
            b,g=obre(pw,serve())
            for k,t in enumerate(T): g.evaluate(f'q({t})'); g.screenshot(path=str(d/f'{k:02d}.png'))
            b.close()
        subprocess.run(['ffmpeg','-y','-v','error','-framerate','1','-i',str(d/'%02d.png'),'-vf',f'scale={W}:-1,tile={c}x{-(-len(T)//c)}','-frames:v','1','-q:v','2','/tmp/foto/caric.jpg'],check=True)
    else:
        porta=os.environ.get('PORTA','')   # docs/PROTOCOL.md: cap render sencer sense la llista de la mostra passada
        if porta!='prova':
            sys.path.insert(0,str(RT)); import protocol; F=protocol.falten(RT/porta,'mostra') if porta else ['falta PORTA=videos/<carpeta> (o PORTA=prova per a un tros curt)']
            d=RT/porta/'porta.json'
            if porta and d.exists() and not __import__('json').loads(d.read_text()).get('ok_mostra'): F.append('resposta del Manel a la mostra (o «treta»)')
            if F: sys.exit('NO ES RENDERITZA (docs/PROTOCOL.md):\n'+'\n'.join('✗ '+x for x in F))
        out=pathlib.Path(sys.argv[2]).resolve(); 
        with sync_playwright() as pw: b,g=obre(pw,serve()); ini,fi=g.evaluate('info'); b.close()
        n=round((fi-ini)*30); m=n//2; t0=time.time(); P=[Process(target=tros,args=(k,a,z,f'/tmp/foto/{MOD}_c{k}.mp4',ini)) for k,(a,z) in enumerate(((0,m),(m,n)))]; P=[] if os.environ.get('NOMES_SO') else P; [p.start() for p in P]; [p.join() for p in P]
        open('/tmp/foto/l.txt','w').write("file '/tmp/foto/%s_c0.mp4'\nfile '/tmp/foto/%s_c1.mp4'\n"%(MOD,MOD)+""); wav=RT/os.environ.get('AUD','videos/S10-dins/xiclet/mix_n.wav'); d=n/30
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','/tmp/foto/l.txt','-ss',str(ini),'-t',str(d),'-i',str(wav),'-map','0:v','-map','1:a','-c:v','copy','-af',f'afade=t=in:d=0.05,afade=t=out:st={d-.25:.2f}:d=0.25','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)],check=True); print('fet',out,n,'fotogrames',round(time.time()-t0),'s')
