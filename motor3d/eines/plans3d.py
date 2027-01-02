"""Full dels plans 3D d'un Short: 2 fotogrames per pla → /tmp/p3_<clau>.jpg · plans3d.py <dir> [nom,nom…]"""
import sys,pathlib,json; sys.path.insert(0,'/home/claude/fabrica-videos/motor3d'); import render3d as R
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
d=(R.ROOT/sys.argv[1]).resolve(); J=json.loads((d/'short.json').read_text()); R.prep(d)
with sync_playwright() as p:
    b,g=R.page(p,R.serve(),d,J['key'],J.get('scale',.75)); I=g.evaluate('info'); (d/'info.json').write_text(json.dumps(I)); S=I['shots']
    N=sys.argv[2].split(',') if len(sys.argv)>2 else [s[0] for s in S]; im=[]
    for s in S:
        if s[0] not in N: continue
        for f in (.25,.8):
            g.evaluate(f'seek({s[1]+s[2]*f})'); g.screenshot(path='/tmp/_p_'+d.name+'.jpg',type='jpeg',quality=90); im.append((s[0],Image.open('/tmp/_p_'+d.name+'.jpg').convert('RGB').resize((340,604))))
    print(d.name,len(im),'errors:',g._err[:3]); b.close()
c=7; W=Image.new('RGB',(c*342,-(-len(im)//c)*626),'#111'); D=ImageDraw.Draw(W); F=ImageFont.truetype(str(R.ROOT/'motor/fonts/BricolageGrotesque.ttf'),18)
for i,(n,x) in enumerate(im): W.paste(x,(i%c*342,i//c*626+22)); D.text((i%c*342+4,i//c*626),n,font=F,fill='#fff')
W.save(f'/tmp/p3_{d.name}.jpg',quality=88)
