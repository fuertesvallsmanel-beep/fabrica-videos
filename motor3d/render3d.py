"""Motor 2: Shorts verticals amb interior 3D.  python3 motor3d/render3d.py videos/S02-aguanta/pis [--stills 1,5.2 | --sheet 24 | --audio | --prep]
Necessita <dir>/short.json {"key","lines":[text],"tito":{"3":["no_llego",gain]},"musica":"..","gap":.1} i <dir>/veu/N.mp3 → <dir>/short.mp4 + so.json"""
import sys,json,pathlib,subprocess,re,threading,http.server,functools,time,os
from multiprocessing import Pool
import numpy as np, scipy.signal as sg
ROOT=pathlib.Path(__file__).resolve().parent.parent; SR=44100; FPS=30
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
def trim(x,pad=.04):
    e=np.abs(x)>.012*max(1e-6,np.abs(x).max()/.5); i=np.flatnonzero(e)
    return x if not len(i) else x[max(0,i[0]-int(pad*SR)):i[-1]+int((pad+.06)*SR)]
def rms(x,h): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
def words(text,x):
    """Temps de cada paraula: frases ↔ silencis reals (programació dinàmica) i, dins de la frase, proporcional a les lletres."""
    toks=text.split(); w=[len(re.sub(r'\W','',t))+1.6 for t in toks]; ends=[i for i,t in enumerate(toks[:-1]) if re.search(r'[.,:;?!…]$',t)]
    h=int(.01*SR); e=rms(x,h); th=np.percentile(e,90)*.085; q=e<th; sil=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)>=9 and i>8 and j<len(q)-4: sil.append((i*.01,j*.01))
            i=j
        else: i+=1
    D=len(x)/SR; tot=sum(w); speak=D-sum(b-a for a,b in sil); cs=np.cumsum(w)/tot; n,m=len(ends),len(sil)
    st=[s[0]-sum(b-a for a,b in sil[:k]) for k,s in enumerate(sil)]   # temps «parlat» a cada silenci
    INF=1e9; dp=np.full((n+1,m+1),INF); dp[0,:]=0; bk={}
    for a in range(1,n+1):
        for b in range(0,m+1):
            c1=dp[a-1,b]+.45; best,ch=c1,None                 # frase sense silenci
            if b:
                if dp[a,b-1]<best: best,ch=dp[a,b-1],'s'
                c=dp[a-1,b-1]+abs(st[b-1]-cs[ends[a-1]]*speak)-.25*min(1,(sil[b-1][1]-sil[b-1][0])/.3)
                if c<best: best,ch=c,'m'
            dp[a,b]=best; bk[a,b]=ch
    a,b=n,m; cut={}
    while a>0:
        ch=bk[a,b]
        if ch=='m': cut[ends[a-1]]=sil[b-1]; a-=1;b-=1
        elif ch=='s': b-=1
        else: a-=1
    out=[];i0=0;t=.04
    for k in sorted(cut)+[len(toks)-1]:
        t1=cut[k][0] if k in cut else D-.08; seg=w[i0:k+1]; s=sum(seg); u=t
        for j,ww in enumerate(seg): out.append({'w':toks[i0+j],'t':round(u,3),'t1':round(u+(t1-t)*ww/s,3)}); u+=(t1-t)*ww/s
        t=cut[k][1] if k in cut else t1; i0=k+1
    return out
def prep(d):
    J=json.loads((d/'short.json').read_text()); gap=J.get('gap',.1); t=.0; lines=[];tito=[];parts=[]
    def clip(names,t):
        for nm,g,*r in names:
            f=next((ROOT/'marca/tito_veu').glob(nm+'.*')); c=trim(load(f)); c=c/np.abs(c).max()*.8*g; mx=r[0] if r else 9; c=c[:int(mx*SR)]; f_=min(len(c),int(.05*SR)); c[-f_:]*=np.linspace(1,0,f_)
            e=rms(c,SR//30); tito.append({'n':nm,'t0':t,'t1':t+len(c)/SR,'env':[round(float(v),2) for v in np.clip(e/np.percentile(e,95),0,1)]}); parts.append((t,c)); t+=len(c)/SR+.06
        return t
    t=clip(J.get('pre',[]),t)
    for i,tx in enumerate(J['lines']):
        x=trim(load(d/f'veu/{i}.mp3')); x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.13; sp=J.get('tempo',1.06)
        if sp!=1:
            p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={sp}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True); x=np.frombuffer(p.stdout,np.float32).copy()
        ws=words(tx,x); lines.append({'text':tx,'qui':(J.get('qui') or ['N']*99)[i],'t0':round(t,3),'words':[{**w,'t':round(w['t']+t,3),'t1':round(w['t1']+t,3)} for w in ws]}); parts.append((t,x))
        if J.get('qui') and J['qui'][i]!='N':   # rèplica d'un personatge: la boca segueix la veu
            e=rms(x,SR//30); tito.append({'n':'','qui':J['qui'][i],'t0':round(t,3),'t1':round(t+len(x)/SR,3),'env':[round(float(v),2) for v in np.clip(e/np.percentile(e,95),0,1)]})
        t+=len(x)/SR+gap
        t=clip(J.get('tito',{}).get(str(i),[]),t)+J.get('pausa',{}).get(str(i),0)   # pausa: silenci extra després d'una línia
    dur=t-gap+J.get('cua',.12); dur=round(int(dur*FPS)/FPS,4)
    (d/'tl.json').write_text(json.dumps({'dur':dur,'lines':lines,'tito':tito},ensure_ascii=False)); v=np.zeros(int(dur*SR)+SR)
    for a,x in parts: i=int(a*SR); x=x[:len(v)-i]; v[i:i+len(x)]+=x
    np.save(d/'voice.npy',v[:int(dur*SR)].astype(np.float32)); return J
def serve():
    class Hd(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a): pass
        extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript'}
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Hd,directory=str(ROOT))); threading.Thread(target=s.serve_forever,daemon=True).start(); return s.server_port
def page(p,port,d,key,scale):
    J=json.loads((d/'short.json').read_text()) if (d/'short.json').exists() else {}; w,h=J.get('w',1080),J.get('h',1920)
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-gpu-rasterization']); g=b.new_page(viewport={'width':w,'height':h}); err=[]
    g.on('pageerror',lambda e:err.append(str(e))); g.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    g.goto(f'http://127.0.0.1:{port}/motor3d/short.html?k={key}&s={scale}&d={d.relative_to(ROOT)}&w={w}&h={h}')
    try: g.wait_for_function('window.ready',timeout=60000)
    except Exception: raise SystemExit('ERROR pàgina: '+' | '.join(err[:5]))
    g._err=err; return b,g
def chunk(a):
    """Un treballador, un navegador i una llista de plans; cada pla es desa a parts/<f0>-<f1>.mp4 (així després només es refan els que canvien)."""
    d,key,scale,jobs=a; from playwright.sync_api import sync_playwright; port=serve(); import base64
    with sync_playwright() as p:
        b,g=page(p,port,d,key,scale); cdp=g.context.new_cdp_session(g)
        for f0,f1,nm,out in jobs:
            tmp=out.with_suffix('.part.mp4'); t0=time.time()
            ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',str(tmp)],stdin=subprocess.PIPE)
            for i in range(f0,f1):
                g.evaluate(f'seek({(i+.5)/FPS})'); ff.stdin.write(base64.b64decode(cdp.send('Page.captureScreenshot',{'format':'jpeg','quality':94,'optimizeForSpeed':True})['data']))
            ff.stdin.close(); assert ff.wait()==0; tmp.rename(out); print(f'  {nm}: {f1-f0} f ({(time.time()-t0)/(f1-f0):.2f} s/f)',flush=True)
        b.close()
        if g._err: print('AVÍS',g._err[:3])
def segella(d):   # amb quin codi s'ha fet aquest vídeo (ho mira porta_short.py final)
    sys.path.insert(0,str(ROOT)); import porta_short; (d/'render.json').write_text(json.dumps({'signatura':porta_short.signa(d)}))
def main():
    if not any(x in('--prep','--stills','--mids') for x in sys.argv) and os.environ.get('PORTA')!='prova' and subprocess.run([sys.executable,str(ROOT/'porta_short.py'),sys.argv[1],'plans']).returncode: sys.exit('porta no passada (docs/SHORTS.md): no es renderitza')
    if not (ROOT/'motor3d/models/juliane.json').exists(): subprocess.run([sys.executable,str(ROOT/'motor3d/modela.py')],check=True)   # models dels personatges (30 s)
    a=sys.argv; d=(ROOT/a[1]).resolve() if not a[1].startswith('/') else pathlib.Path(a[1]); J=prep(d); key=J['key']; scale=J.get('scale',.75); from playwright.sync_api import sync_playwright
    dur=json.loads((d/'tl.json').read_text())['dur']; print('durada',dur)
    if '--prep' in a: return
    port=serve(); stills=None
    with sync_playwright() as p:
        b,g=page(p,port,d,key,scale); info=g.evaluate('info'); (d/'info.json').write_text(json.dumps(info))
        if '--stills' in a: stills=[float(x) for x in a[a.index('--stills')+1].split(',')]
        if '--mids' in a: # u o dos fotogrames per pla
            r=a[a.index('--mids')+1].split('-'); r0,r1=int(r[0]),int(r[-1]); stills=[s[1]+s[2]*k for s in info['shots'][r0:r1+1] for k in ((.3,.85) if s[2]>1.6 else (.7,))]
        if stills:
            od=pathlib.Path('/tmp/st3')/key; od.mkdir(parents=True,exist_ok=True); [f.unlink() for f in od.glob('*.jpg')]
            for k,t in enumerate(stills): t1=time.time(); g.evaluate(f'seek({t})'); g.screenshot(path=str(od/f'{k:02d}.jpg'),type='jpeg',quality=90); 
            print(f'{len(stills)} fotogrames, últim {time.time()-t1:.2f}s'); n=len(stills); cols=min(n,6)
            subprocess.run(['ffmpeg','-y','-v','error','-framerate','1','-i',str(od/'%02d.jpg'),'-vf',f'scale=324:-1,tile={cols}x{-(-n//cols)}','-frames:v','1','-q:v','3',str(od/'full.jpg')],check=True)
            for s in info['shots']: print(s)
            if g._err: print('ERR',g._err[:4])
            return
        b.close()
    N=int(round(dur*FPS)); sil=d/'silent.mp4'
    if '--audio' not in a:
        parts=d/'parts'; parts.mkdir(exist_ok=True); sh=info['shots']; bd=[0]+[int(round(x[1]*FPS)) for x in sh[1:]]+[N]
        redo=None if '--redo' not in a else set(a[a.index('--redo')+1].split(','))
        if redo=={'LLOCS'}: redo=set(info['llocs'])   # noms de plans a refer; els altres s'aprofiten si el seu tros encara existeix
        if redo: redo|={sh[i+1][0] for i in range(len(sh)-1) if sh[i][0] in redo}   # el pla següent en pot ensenyar l'últim fotograma: també es refà
        J_=[(bd[i],bd[i+1],x[0],parts/f'{bd[i]:05d}-{bd[i+1]:05d}.mp4') for i,x in enumerate(sh) if bd[i+1]>bd[i]]; todo=[j for j in J_ if redo is None or j[2] in redo or not j[3].exists()]
        if '--redo' in a and a[a.index('--redo')+1]=='LLOCS': ref=(ROOT/'motor3d/llocs_mapa.js').stat().st_mtime; todo=[j for j in todo if not (j[3].exists() and j[3].stat().st_mtime>ref)]   # si es va tallar, no repeteix els plans ja refets
        w=[[],[]]; ld=[0,0]
        for j in sorted(todo,key=lambda j:j[0]-j[1]): k=ld.index(min(ld)); w[k].append(j); ld[k]+=j[1]-j[0]
        print('plans a fer:',len(todo),'de',len(J_),flush=True)
        with Pool(2) as pool: pool.map(chunk,[(d,key,scale,x) for x in w if x],chunksize=1)
        (parts/'l.txt').write_text(''.join(f"file '{j[3]}'\n" for j in J_)); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(parts/'l.txt'),'-c','copy',str(sil)],check=True)
    from so3d import mix; wav,rep=mix(ROOT,d,J,info,dur); (d/'so.json').write_text(json.dumps(rep)); print('so',rep)
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(sil),'-i',str(wav),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',str(d/'short.mp4')],check=True); segella(d); print('fet',d/'short.mp4',(d/'short.mp4').stat().st_size//1e6,'MB')
if __name__=='__main__': main()
