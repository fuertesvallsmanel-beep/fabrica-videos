"""Prèvia ràpida d'un Short (540×960, 10 fps, amb so) per revisar-lo ABANS del render sencer (≈ 2 min en lloc de 15).
python3 motor3d/previa.py videos/<tanda>/<clau>  → /tmp/W_<clau>.mp4 (prèvia) i /tmp/F_<clau>.jpg (full a 2 fps)"""
import sys,json,base64,subprocess,pathlib,time; sys.path.insert(0,str(pathlib.Path(__file__).parent)); import render3d as R
from multiprocessing import Pool
FP=10
def tros(a):
    d,key,sh,k=a; from playwright.sync_api import sync_playwright; port=R.serve(); out=f'/tmp/pv_{key}_{k}.mp4'
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-gpu-rasterization']); g=b.new_page(viewport={'width':540,'height':960}); err=[]; g.on('pageerror',lambda e:err.append(str(e)[:200]))
        g.goto(f'http://127.0.0.1:{port}/motor3d/short.html?k={key}&s=.5&prev=1&d={d.relative_to(R.ROOT)}&w=1080&h=1920'); g.wait_for_function('window.ready',timeout=60000); g.evaluate("document.getElementById('v').style.cssText+=';transform:scale(.5);transform-origin:0 0'"); cdp=g.context.new_cdp_session(g)
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(FP),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE)
        for i in range(*sh): g.evaluate(f'seek({(i+.5)/FP})'); ff.stdin.write(base64.b64decode(cdp.send('Page.captureScreenshot',{'format':'jpeg','quality':90,'optimizeForSpeed':True})['data']))
        ff.stdin.close(); ff.wait(); b.close()
    return out,err[:2]
if __name__=='__main__':
    t0=time.time(); d=(R.ROOT/sys.argv[1]).resolve(); J=R.prep(d); key=J['key']; dur=json.loads((d/'tl.json').read_text())['dur']; N=int(dur*FP); from playwright.sync_api import sync_playwright
    with sync_playwright() as p: b,g=R.page(p,R.serve(),d,key,.5); info=g.evaluate('info'); b.close()
    m=N//2; q=min(info['shots'],key=lambda s:abs(s[1]*FP-m)); m=int(q[1]*FP)
    with Pool(2) as pool: r=pool.map(tros,[(d,key,(0,m),0),(d,key,(m,N),1)],chunksize=1)
    from so3d import mix; wav,rep=mix(R.ROOT,d,J,info,dur)
    open(f'/tmp/pv_{key}.txt','w').write(''.join(f"file '{x[0]}'\n" for x in r)); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'/tmp/pv_{key}.txt','-i',str(wav),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-shortest',f'/tmp/W_{key}.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'/tmp/W_{key}.mp4','-vf','fps=2,scale=138:-1,tile=15x8','-frames:v','1','-q:v','3',f'/tmp/F_{key}.jpg'],check=True)
    print(key,'prèvia',round(time.time()-t0),'s',[x[1] for x in r],{k:round(float(v),1) for k,v in rep.items()})
