"""Render d'un llarg amb línia de temps pròpia (tl.json fet per munta.py; NO el refà): python3 motor3d/render_llarg.py <dir> [--redo a,b] [--baix] [--nomes a,b]
--baix = prèvia 960x540 a 10 fps → previa.mp4. Si hi ha <dir>/so.py, en fa la mescla (mix_n.wav) i l'afegeix."""
import sys,json,pathlib,subprocess; from multiprocessing import Pool
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); import render3d as R
from playwright.sync_api import sync_playwright
def main():
    a=sys.argv; d=(R.ROOT/a[1]).resolve(); J=json.loads((d/'short.json').read_text()); key=J['key']; sc=J.get('scale',1); dur=json.loads((d/'tl.json').read_text())['dur']; baix='--baix' in a
    if baix: R.FPS=10
    F=R.FPS; port=R.serve()
    with sync_playwright() as p: b,g=R.page(p,port,d,key,sc); info=g.evaluate('info'); b.close()
    (d/'info.json').write_text(json.dumps(info)); N=int(round(dur*F)); parts=d/('parts_b' if baix else 'parts'); parts.mkdir(exist_ok=True); sh=info['shots']; bd=[0]+[int(round(x[1]*F)) for x in sh[1:]]+[N]
    redo=set(a[a.index('--redo')+1].split(',')) if '--redo' in a else set()
    if redo: redo|={sh[i+1][0] for i in range(len(sh)-1) if sh[i][0] in redo and sh[i+1][0] in J.get('trans',[])}
    L=[(bd[i],bd[i+1],x[0],parts/f'{bd[i]:05d}-{bd[i+1]:05d}.mp4') for i,x in enumerate(sh) if bd[i+1]>bd[i]]; todo=[j for j in L if j[2] in redo or not j[3].exists()]; w=[[],[]]; ld=[0,0]
    for j in sorted(todo,key=lambda j:j[0]-j[1]): k=ld.index(min(ld)); w[k].append(j); ld[k]+=j[1]-j[0]
    print('plans',len(todo),'de',len(L),flush=True)
    with Pool(2,initializer=_f,initargs=(F,)) as pool: pool.map(R.chunk,[(d,key,sc,x) for x in w if x],chunksize=1)
    (parts/'l.txt').write_text(''.join(f"file '{j[3]}'\n" for j in L)); sil=d/('silent_b.mp4' if baix else 'silent.mp4'); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(parts/'l.txt'),'-c','copy',str(sil)],check=True)
    if (d/'so.py').exists(): subprocess.run([sys.executable,str(d/'so.py')],check=True)
    out=d/('previa.mp4' if baix else 'short.mp4'); subprocess.run(['ffmpeg','-y','-v','error','-i',str(sil),'-i',str(d/'mix_n.wav'),'-map','0:v','-map','1:a',*(['-c:v','libx264','-vf','scale=960:-2','-crf','24','-preset','veryfast'] if baix else ['-c:v','copy']),'-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)],check=True); print('fet',out,out.stat().st_size//1e6,'MB')
def _f(F): R.FPS=F
if __name__=='__main__': main()
