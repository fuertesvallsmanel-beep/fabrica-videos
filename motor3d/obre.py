"""Refà només l'ENTRADA d'un Short (primers plans canviats, mateixa veu i durada) i l'empalma amb el silent.mp4 que ja hi havia.
python3 motor3d/obre.py <dir> [<dir>…]   · el vell es llegeix de git (info.json) · deixa el vídeo vell a /tmp/vell/<clau>.mp4"""
import sys,json,subprocess,pathlib,shutil; sys.path.insert(0,str(pathlib.Path(__file__).parent)); import render3d as r
from multiprocessing import Pool
def run(*a): subprocess.run(a,check=True)
def nf(f): return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout.strip().strip(','))
def fes(a):
    d=(r.ROOT/a).resolve(); k=d.name; rel=str(d.relative_to(r.ROOT)); ve=pathlib.Path('/tmp/vell'); ve.mkdir(exist_ok=True)
    if not (ve/f'{k}.mp4').exists(): shutil.copy2(d/'short.mp4',ve/f'{k}.mp4')
    sv=ve/f'{k}_silent.mp4'
    if not sv.exists(): shutil.copy2(d/'silent.mp4',sv)
    I0=json.loads(subprocess.run(['git','show',f'HEAD:{rel}/info.json'],capture_output=True,check=True,cwd=r.ROOT).stdout); J=r.prep(d); port=r.serve()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b,g=r.page(p,port,d,J['key'],J.get('scale',.75)); I=g.evaluate('info'); err=g._err; b.close()
    assert not err,err[:2]
    (d/'info.json').write_text(json.dumps(I)); F=lambda s:int(round(s[1]*r.FPS)); N=nf(sv); T=json.loads((d/'tl.json').read_text()); assert N==int(round(T['dur']*r.FPS)),(k,N,T['dur'])
    O=I0['shots']; S=I['shots']; c=next(i for i in range(1,len(S)) if [(x[0],F(x)) for x in S[i:]]==[(x[0],F(x)) for x in O[len(O)-len(S)+i:]]); X=F(S[c])
    if c==1 and F(S[1])<15: raise SystemExit('entrada massa curta')
    t=pathlib.Path('/tmp/obre')/k; shutil.rmtree(t,ignore_errors=True); t.mkdir(parents=True); bd=[0]+[F(x) for x in S[1:c+1]]
    jobs=[(bd[i],bd[i+1],S[i][0],t/f'{i}.mp4') for i in range(c)]; w=[jobs[::2],jobs[1::2]]
    with Pool(2) as P: P.map(r.chunk,[(d,J['key'],J.get('scale',.75),x) for x in w if x],chunksize=1)
    run('ffmpeg','-y','-v','error','-i',str(sv),'-vf',f'trim=start_frame={X},setpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-r',str(r.FPS),str(t/'cua.mp4'))
    (t/'l.txt').write_text(''.join(f"file '{j[3]}'\n" for j in jobs)+f"file '{t/'cua.mp4'}'\n"); run('ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(t/'l.txt'),'-c','copy',str(t/'silent.mp4')); assert nf(t/'silent.mp4')==N; shutil.copy2(t/'silent.mp4',d/'silent.mp4')
    from so3d import mix; wav,rep=mix(r.ROOT,d,J,I,T['dur']); (d/'so.json').write_text(json.dumps(rep))
    run('ffmpeg','-y','-v','error','-i',str(d/'silent.mp4'),'-i',str(wav),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',str(d/'short.mp4'))
    import render3d as _r; _r.segella(d)
    print(k,'plans nous',[(s[0],round(s[1],2)) for s in S[:c]],'empalma a',X,'de',N,'MB',(d/'short.mp4').stat().st_size//10**6,rep if not isinstance(rep,dict) else {q:rep[q] for q in list(rep)[:4]},flush=True)
if __name__=='__main__':
    import os
    if os.environ.get('PORTA')!='prova':
        for q in sys.argv[1:]:
            if subprocess.run([sys.executable,str(r.ROOT/'porta_short.py'),q,'plans']).returncode: sys.exit('porta no passada (docs/SHORTS.md)')
    for a in sys.argv[1:]: fes(a)
