# python3 rend.py 2 → /tmp/est_2.mp4 (mut, 30 fps)
import sys,subprocess,base64,time
from playwright.sync_api import sync_playwright
from full import serve,obre
port=serve()
DUR=float(sys.argv[2]) if len(sys.argv)>2 else 6.9
with sync_playwright() as p:
    for s in sys.argv[1].split(','):
        b,g,err=obre(p,port,s);c=g.context.new_cdp_session(g);t0=time.time()
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','1',f'/tmp/est_{s}.part.mp4'],stdin=subprocess.PIPE)
        for i in range(round(DUR*30)):
            g.evaluate(f'seek({(i+.5)/30})');ff.stdin.write(base64.b64decode(c.send('Page.captureScreenshot',{'format':'jpeg','quality':94,'optimizeForSpeed':True})['data']))
        ff.stdin.close();assert ff.wait()==0;import os;os.rename(f'/tmp/est_{s}.part.mp4',f'/tmp/est_{s}.mp4');print(s,round(time.time()-t0),err[:2],flush=True);b.close()
