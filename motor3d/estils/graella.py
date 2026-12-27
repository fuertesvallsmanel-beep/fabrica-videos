# graella de fotogrames de tinta.html: python3 graella.py "0,0.5,1.2" [ample] [columnes] --tinta → /tmp/gr.jpg
import sys,io
from full import serve,obre
from playwright.sync_api import sync_playwright
from PIL import Image
T=[float(x) for x in sys.argv[1].split(',')];w=int(sys.argv[2]) if len(sys.argv)>2 else 240;n=int(sys.argv[3]) if len(sys.argv)>3 else 8;h=w*16//9
port=serve()
with sync_playwright() as p:
    b,g,err=obre(p,port,0);im=Image.new('RGB',(w*n,h*((len(T)+n-1)//n)))
    for i,t in enumerate(T):
        try:g.evaluate(f'seek({t})')
        except Exception as e:print('ERR',t,str(e)[:400],err[:2]);continue
        im.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).resize((w,h),Image.LANCZOS),(i%n*w,i//n*h))
    im.save('/tmp/gr.jpg',quality=88);print(err[:3]);b.close()
