# fotogrames o vídeo mut d'un short sense tornar a preparar la veu: python3 prova_viu.py videos/S09-viu/doomsday_viu "0,1.2" [ample] | --video sortida.mp4
import sys,json,pathlib,io;sys.path.insert(0,str(pathlib.Path(__file__).parent));import render3d as r
from playwright.sync_api import sync_playwright
if __name__=='__main__':
    d=(r.ROOT/sys.argv[1]).resolve();k=json.loads((d/'short.json').read_text())['key'];port=r.serve()
    with sync_playwright() as p:
        b,g=r.page(p,port,d,k,.75);info=g.evaluate('info')
        if sys.argv[2]!='--video':
            from PIL import Image
            T=[float(x) for x in sys.argv[2].split(',')];w=int(sys.argv[3]) if len(sys.argv)>3 else 200;n=int(sys.argv[4]) if len(sys.argv)>4 else 10;h=w*16//9;im=Image.new('RGB',(w*n,h*-(-len(T)//n)))
            for i,t in enumerate(T):g.evaluate(f'seek({t})');im.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((w,h),Image.LANCZOS),(i%n*w,i//n*h))
            im.save('/tmp/viu.jpg',quality=90);print([s[:3] for s in info['shots']],g._err[:3]);b.close();sys.exit()
        b.close()
    dur=json.loads((d/'tl.json').read_text())['dur'];N=round(dur*r.FPS);sh=info['shots'];bd=[0]+[round(x[1]*r.FPS) for x in sh[1:]]+[N];pa=pathlib.Path('/tmp/viu_parts');pa.mkdir(exist_ok=True);[f.unlink() for f in pa.glob('*')]
    J=[(bd[i],bd[i+1],x[0],pa/f'{bd[i]:05d}.mp4') for i,x in enumerate(sh)];from multiprocessing import Pool;import subprocess
    with Pool(2) as po:po.map(r.chunk,[(d,k,.75,J[::2]),(d,k,.75,J[1::2])])
    (pa/'l.txt').write_text(''.join(f"file '{j[3]}'\n" for j in J));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(pa/'l.txt'),'-c','copy',sys.argv[3]],check=True);print('fet')
