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
CAU=pathlib.Path(os.environ.get('CAU','/tmp/foto/cau')); TR=60   # memòria de trossos de 2 s: només es pinta el que ha canviat (docs/PROTOCOL.md, «Temps»)
HASH='''async([ini,a,z,n,T])=>{const R=[];for(let c=a;c<z;c++){let s='';for(let i=c*T;i<Math.min(n,(c+1)*T);i++)s+=quadre_(ini+i/30)+'|';const h=await crypto.subtle.digest('SHA-1',new TextEncoder().encode(s));R.push([...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,'0')).join(''))}return R}'''
def tros(k,K,n,ini):
    port=serve(); nc=-(-n//TR); a,z=nc*k//K,nc*(k+1)//K; L=[]; fets=0
    with sync_playwright() as pw:
        b,g=obre(pw,port)
        for c0 in range(a,z,10):
            hs=g.evaluate(HASH,[ini,c0,min(z,c0+10),n,TR])
            for c,h in enumerate(hs,c0):
                o=CAU/f'{h}.mp4'; L.append(str(o))
                if o.exists(): os.utime(o); continue
                tmp=CAU/f'{h}.{k}.tmp.mp4'; f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',str(tmp)],stdin=subprocess.PIPE)
                for i in range(c*TR,min(n,(c+1)*TR)): g.evaluate(f'q({ini+i/30})'); f.stdin.write(g.screenshot(type='jpeg',quality=97))
                f.stdin.close()
                if f.wait(): sys.exit('ffmpeg ha fallat al tros %d'%c)
                tmp.rename(o); fets+=1
        b.close()
    open(f'/tmp/foto/{MOD}_l{k}.txt','w').write(''.join(f"file '{x}'\n" for x in L)); print(f'part {k}: {fets} trossos pintats de {z-a}',flush=True)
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
    elif sys.argv[1]=='compara':   # compara <video.mp4>: plans del vídeo que no són els del codi d'ara (ho fa protocol.py final)
        import io,json,numpy as np; from PIL import Image; pet=lambda x:np.asarray(Image.open(io.BytesIO(x)).convert('RGB').resize((48,27),Image.BOX),float); E=[]; v=sys.argv[2]
        with sync_playwright() as pw:
            b,g=obre(pw,serve()); ini,fi=g.evaluate('info'); D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
            if abs(D-(fi-ini))>.5: print(f'dura {D:.1f} s i hauria de durar {fi-ini:.1f}'); sys.exit(1)
            for q,t,dd,*_ in g.evaluate('plans'):
                k=int((t+dd*.6-ini)*30); g.evaluate(f'q({ini+k/30})'); r=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,k/30-.005)),'-i',v,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
                m=999 if not r else float(np.abs(pet(g.screenshot(type='jpeg',quality=90))-pet(r)).mean()); E.append((q,round(m,1)))
            b.close()
        L=[x for x in E if x[1]>12]; print('màxima',max(x[1] for x in E),'plans diferents:',L); sys.exit(bool(L))
    elif sys.argv[1]=='foto':
        T=[float(x) for x in sys.argv[2].split(',')]; c=int(sys.argv[3]); W=int(sys.argv[4]) if len(sys.argv)>4 else 640; d=pathlib.Path('/tmp/foto/caric'); d.mkdir(parents=True,exist_ok=True); [x.unlink() for x in d.glob('*')]
        with sync_playwright() as pw:
            b,g=obre(pw,serve())
            for k,t in enumerate(T): g.evaluate(f'q({t})'); g.screenshot(path=str(d/f'{k:02d}.png'))
            b.close()
        subprocess.run(['ffmpeg','-y','-v','error','-framerate','1','-i',str(d/'%02d.png'),'-vf',f'scale={W}:-1,tile={c}x{-(-len(T)//c)}','-frames:v','1','-q:v','2','/tmp/foto/caric.jpg'],check=True)
    else:
        porta=os.environ.get('PORTA',''); rang=os.environ.get('RANG','')   # docs/LLARGS.md: cap render sencer sense la porta. Mostra: PORTA=prova RANG=12-38
        if porta=='prova':
            if not rang: sys.exit('PORTA=prova només val per a un tros: RANG=ini-fi (segons, màxim 45)')
        else:
            import json; sys.path.insert(0,str(RT)); import protocol; F=protocol.falten(RT/porta,'plans') if porta else ['falta PORTA=videos/<carpeta>']
            f=RT/porta/'porta.json'
            if porta and f.exists() and MOD+'.js' not in json.loads(f.read_text()).get('moduls',[]): F.append(f'MOD={MOD} no és als moduls de {porta}')
            if F: sys.exit('NO ES RENDERITZA (docs/LLARGS.md):\n'+'\n'.join('✗ '+x for x in F))
        if not os.environ.get('AUD') or not (RT/os.environ['AUD']).exists(): sys.exit('falta AUD=<àudio final> (ruta des de l\'arrel del repositori)')
        out=pathlib.Path(sys.argv[2]).resolve(); 
        with sync_playwright() as pw: b,g=obre(pw,serve()); ini,fi=g.evaluate('info'); b.close()
        if rang:
            r0,r1=map(float,rang.split('-')); ini,fi=ini+r0,min(fi,ini+r1)
            if fi-ini>45: sys.exit('la mostra, màxim 45 s')
        n=round((fi-ini)*30); t0=time.time(); CAU.mkdir(parents=True,exist_ok=True); K=2; P=[Process(target=tros,args=(k,K,n,ini)) for k in range(K)]
        if not os.environ.get('NOMES_SO'):
            [p.start() for p in P]; [p.join() for p in P]
            if any(p.exitcode for p in P): sys.exit('un tros ha fallat: no es munta el vídeo')
            open('/tmp/foto/l.txt','w').write(''.join(open(f'/tmp/foto/{MOD}_l{k}.txt').read() for k in range(K)))
            for x in sorted(CAU.glob('*.mp4'),key=lambda x:-x.stat().st_mtime)[900:]: x.unlink()
        wav=RT/os.environ['AUD']; d=n/30
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','/tmp/foto/l.txt','-ss',str(ini),'-t',str(d),'-i',str(wav),'-map','0:v','-map','1:a','-c:v','copy','-af',f'afade=t=in:d=0.05,afade=t=out:st={d-.25:.2f}:d=0.25','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)],check=True); print('fet',out,n,'fotogrames',round(time.time()-t0),'s')
