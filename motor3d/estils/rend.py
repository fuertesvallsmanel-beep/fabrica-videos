# render de «tinta» per trams, en paral·lel: python3 rend.py /tmp/sortida.mp4 0 55.367 [--nomes 30.12,35.2]  (els trams queden a /tmp/tinta/trams i només es refan els que toca)
import sys,subprocess,base64,time,os,pathlib
from multiprocessing import Pool
FPS=30;D=pathlib.Path(os.environ.get('TINTA_D','/tmp/tinta/trams'));D.mkdir(parents=True,exist_ok=True)
def tram(j):
    from playwright.sync_api import sync_playwright
    from full import serve,obre
    port=serve();out=[]
    with sync_playwright() as p:
        b,g,err=obre(p,port,0);c=g.context.new_cdp_session(g)
        for a,z in j:
            t0=time.time();f=D/f'{a:05d}-{z:05d}.mp4';q=D/f'{a:05d}-{z:05d}.part.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','1',str(q)],stdin=subprocess.PIPE)
            for i in range(a,z):
                g.evaluate(f'seek({(i+.5)/FPS})');ff.stdin.write(base64.b64decode(c.send('Page.captureScreenshot',{'format':'jpeg','quality':93,'optimizeForSpeed':True})['data']))
            ff.stdin.close();assert ff.wait()==0;os.rename(q,f);print(a,z,round(time.time()-t0),err[:2],flush=True)
        b.close()
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from full import serve,obre
    sys.argv+=['--tinta'] if '--tinta' not in sys.argv else []
    A=sys.argv;so,t0,t1=A[1],float(A[2]),float(A[3]);port=serve()
    with sync_playwright() as p: b,g,e=obre(p,port,0);P=g.evaluate('PLANS');T3=g.evaluate('[...Array(600)].map((_,i)=>te3(i/10+.001))');b.close()
    N0,N1=round(t0*FPS),round(t1*FPS);J=[(max(N0,round(a*FPS)),min(N1,round(z*FPS))) for a,z in P];J=sorted(j for j in J if j[1]>j[0]);assert all(a[1]==b[0] for a,b in zip(J,J[1:])) and J[0][0]==N0 and J[-1][1]==N1,('plans amb forats o encavalcats',[(a,b) for a,b in zip(J,J[1:]) if a[1]!=b[0]])
    no=[float(x) for x in A[A.index('--nomes')+1].split(',')] if '--nomes' in A else None
    todo=[j for j in J if (not (D/f'{j[0]:05d}-{j[1]:05d}.mp4').exists()) or no is None or any(j[0]/FPS-.02<=x<j[1]/FPS-.02 for x in no)]
    W=[[],[]];L=[0,0]
    for j in sorted(todo,key=lambda j:-(j[1]-j[0])*(4 if T3[min(599,int(j[0]/3)+1)] else 1)): k=L.index(min(L));W[k].append(j);L[k]+=(j[1]-j[0])*(4 if T3[min(599,int(j[0]/3)+1)] else 1)
    with Pool(2) as pool: pool.map(tram,[w for w in W if w],chunksize=1)
    (D/'l.txt').write_text(''.join(f"file '{D}/{a:05d}-{z:05d}.mp4'\n" for a,z in J));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(D/'l.txt'),'-c','copy',so],check=True);print('fet',so)
