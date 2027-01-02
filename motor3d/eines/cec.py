"""Per al jutge cec: un full amb un fotograma per pla, numerat i SENSE subtítol ni nom. cec.py <dir> → /tmp/cec_<clau>.jpg. Se li demana: «què passa a cada imatge?»"""
import sys,json,pathlib,io
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1])); import render3d as R
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
d=(R.ROOT/sys.argv[1]).resolve(); J=json.loads((d/'short.json').read_text()); im=[]
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,J['key'],J.get('scale',.75)); g.add_style_tag(content='#sub{display:none!important}')
    for s in g.evaluate('info')['shots']: g.evaluate(f'seek({s[1]+s[2]*.6})'); im.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=88))).convert('RGB').resize((405,720)))
    b.close()
c=6; W=Image.new('RGB',(c*409,-(-len(im)//c)*752),'#111'); Q=ImageDraw.Draw(W); F=ImageFont.truetype(str(R.ROOT/'motor/fonts/BricolageGrotesque.ttf'),24)
for i,x in enumerate(im): W.paste(x,(i%c*409,i//c*752+30)); Q.text((i%c*409+6,i//c*752),str(i+1),font=F,fill='#fff')
W.save(f'/tmp/cec_{d.name}.jpg',quality=86); print(f'/tmp/cec_{d.name}.jpg',len(im),'plans')
