import sys,io
from full import serve,obre
from playwright.sync_api import sync_playwright
from PIL import Image
P=["manPinca(GENT.tito)","dit(GENT.angles)","amunt(GENT.dona,['#fff','#CBD5EC'])","G('rotate(140)',manPuny(GENT.tito))","manAgafa(GENT.angles,burger(0))","bust({t:0,hy:-10,lid:.1,m:{t:'riu'}},GENT.tito,140,560,1.5)"]
JS='''x=>{C3.style.display='none';R.innerHTML=svg('<rect width="1080" height="1920" fill="#8fd0c4"/>'+G('translate(300 600) scale(1.75)',eval(x)));FR.innerHTML=''}'''
with sync_playwright() as p:
    b,g,e=obre(p,serve(),0);im=Image.new('RGB',(1800,1400))
    for i,x in enumerate(P):
        g.evaluate(JS,x);im.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92,clip=dict(x=0,y=0,width=1080,height=1260)))).resize((600,700)),(i%3*600,i//3*700))
    im.save('/tmp/mans.jpg');print(e[:2])
