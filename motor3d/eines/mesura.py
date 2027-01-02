"""Mesura un Short MIRANT-LO (serveix per a qualsevol motor): mesura.py <dir> → <dir>/mesura.json i el full /tmp/p3_<clau>.jpg
Per pla: 3D de veritat (malles visibles i no tapades), Tito (part de la pantalla), rètols tallats o sobre el subtítol, i moviment entre dos fotogrames."""
import sys,json,pathlib,io,re,hashlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1])); import render3d as R
import numpy as np
from PIL import Image,ImageDraw,ImageFont
JS='''()=>{const T=%f,s=shots_.find(s=>T>=s.t0&&T<s.t1)||shots_[shots_.length-1],o=s.L.children[2],W=1080,H=1920,r={};
const sc=s.r.sc,c=sc.cam;c.updateMatrixWorld();let n=0,ar=0;sc.s.traverseVisible(m=>{if(!m.isMesh||!m.geometry||/Plane|Circle|Shape/.test(m.geometry.type))return;const g=m.geometry;if(!g.boundingSphere)g.computeBoundingSphere();const v=g.boundingSphere.center.clone().applyMatrix4(m.matrixWorld),R0=g.boundingSphere.radius*m.matrixWorld.getMaxScaleOnAxis(),d=v.clone().sub(c.position).length();if(R0<1e-3)return;const a=R0/(d*Math.tan(c.fov*Math.PI/360));v.project(c);if(Math.abs(v.x)>1.5||Math.abs(v.y)>1.5||v.z>1||a<.03)return;n++;ar=Math.max(ar,a)});
// una capa 2D opaca que ho tapa tot?
let tapa=getComputedStyle(s.L.children[0]).display==='none';for(const e of o.querySelectorAll('*')){if(e.closest('.tito'))continue;const b=e.getBoundingClientRect();if(b.width<W*.97||b.height<H*.97||b.left>8||b.top>8)continue;const q=getComputedStyle(e);if(+q.opacity<.9||q.display==='none')continue;if(e.tagName==='rect'||e.tagName==='path'){const f=q.fill;if(f&&f!=='none'&&!/rgba\\(.*, 0(\\.\\d+)?\\)/.test(f)&&+q.fillOpacity>.9)tapa=true}else if((/rgb\\(/.test(q.backgroundColor)||q.backgroundImage!=='none')&&e.tagName==='DIV')tapa=true}
r.n3=tapa?0:n;r.gran=tapa?0:+ar.toFixed(2);
let t=0;for(const e of o.querySelectorAll('svg.tito')){const g=e.querySelector('.body')||e;let p=e,vis=1;while(p&&p!==o){const q=getComputedStyle(p);if(q.display==='none'||q.visibility==='hidden')vis=0;vis*=+q.opacity;p=p.parentElement}if(vis<.3)continue;const b=e.getBoundingClientRect(),w=Math.max(0,Math.min(W,b.right)-Math.max(0,b.left)),h=Math.max(0,Math.min(H,b.bottom)-Math.max(0,b.top));t=Math.max(t,w*h/(W*H))}r.tito=+t.toFixed(3);
const S=document.getElementById('sub'),sb=[...S.children].map(x=>x.getBoundingClientRect()),su=sb.length?{l:Math.min(...sb.map(b=>b.left)),r:Math.max(...sb.map(b=>b.right)),t:Math.min(...sb.map(b=>b.top)),b:Math.max(...sb.map(b=>b.bottom))}:null;
r.ret=[...o.querySelectorAll('div')].filter(e=>/nowrap/.test(e.style.whiteSpace)&&e.innerText.trim()).map(e=>{let p=e,v=1;while(p&&p!==o){v*=+getComputedStyle(p).opacity;p=p.parentElement}const b=e.getBoundingClientRect();return{x:e.innerText.trim().slice(0,30),v,l:Math.round(b.left),r:Math.round(b.right),t:Math.round(b.top),b:Math.round(b.bottom),k:b.width/(e.offsetWidth||1)}}).filter(e=>e.v>.5&&e.k>.9).map(e=>({...e,tall:e.l<-4||e.r>W+4||e.t<-4||e.b>H,sub:!!su&&e.l<su.r&&e.r>su.l&&e.t<su.b-14&&e.b>su.t+14}));return r}'''
def signa(d):   # el codi del Short i TOT el que importa, més la veu
    sys.path.insert(0,str(R.ROOT)); import comu; k=json.loads((d/'short.json').read_text())['key']
    return comu.empremta(comu.tanca(R.ROOT/f'motor3d/shorts/{k}.js',R.ROOT/'motor3d')+[R.ROOT/'motor3d/short.html',d/'tl.json'])
def fes(a):
    from playwright.sync_api import sync_playwright
    d=(R.ROOT/a).resolve(); J=json.loads((d/'short.json').read_text()); g0=lambda x:np.asarray(x.convert('L').resize((135,240)),float)
    R.prep(d)   # sempre: si la veu ha canviat, els temps també
    with sync_playwright() as p:
        b,g=R.page(p,R.serve(),d,J['key'],J.get('scale',.75)); I=g.evaluate('info'); (d/'info.json').write_text(json.dumps(I)); P=[]; im=[]
        def foto(t): g.evaluate(f'seek({t})'); return Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=88))).convert('RGB').resize((340,604))
        a0,a1=foto(.03),foto(.5); obre=float(np.abs(g0(a0)[:160]-g0(a1)[:160]).mean())
        for s in I['shots']:
            q=dict(n=s[0],t=s[1],d=s[2]); F=[]; M=[]
            for f in (.32,.78):
                t=s[1]+s[2]*f; x=foto(t); M.append(g.evaluate(JS%t)); F.append(x); im.append((s[0],x))
            t=min(s[1]+s[2]*.55,s[1]+s[2]*.78); q.update(n3=max(m['n3'] for m in M),gran=max(m['gran'] for m in M),tito=max(m['tito'] for m in M),mou=round(float(np.abs(g0(F[0])[:160]-g0(F[1])[:160]).mean()),1),tall=sorted({r['x'] for m in M for r in m['ret'] if r['tall']}),sub=sorted({r['x'] for m in M for r in m['ret'] if r['sub']})); q['dins']=q['n3']>0 and q['gran']>=.12; P.append(q)
        err=g._err[:3]; b.close()
    D=I['dur']; r=dict(signatura=signa(d),dur=round(D,1),obre=round(obre,1),d3=sum(x['dins'] for x in P),p3=round(100*sum(x['d'] for x in P if x['dins'])/D),tito=round(100*sum(x['d'] for x in P if x['tito']>.12)/D),primer_tito=P[0]['tito'],primer_3d=P[0]['dins'],plans=P,errors=err); (d/'mesura.json').write_text(json.dumps(r,ensure_ascii=False))
    c=7; W=Image.new('RGB',(c*342,-(-len(im)//c)*626),'#111'); Q=ImageDraw.Draw(W); F_=ImageFont.truetype(str(R.ROOT/'motor/fonts/BricolageGrotesque.ttf'),18)
    for i,(n,x) in enumerate(im): W.paste(x,(i%c*342,i//c*626+22)); Q.text((i%c*342+4,i//c*626),n,font=F_,fill='#fff')
    W.save(f'/tmp/p3_{d.name}.jpg',quality=88); print(d.name,{k:v for k,v in r.items() if k not in('plans',)})
def compara(d,v):
    """Plans del vídeo acabat que NO són els del codi d'ara (un fotograma per pla, 27×48)."""
    import subprocess; from playwright.sync_api import sync_playwright
    J=json.loads((d/'short.json').read_text()); E=[]; pet=lambda x:np.asarray(x.convert('RGB').resize((27,48),Image.BOX),float)
    with sync_playwright() as p:
        b,g=R.page(p,R.serve(),d,J['key'],J.get('scale',.75))
        for s in g.evaluate('info')['shots']:
            k=int((s[1]+s[2]*.6)*30); r=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,k/30-.005)),'-i',str(v),'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout; m=999; w=pet(Image.open(io.BytesIO(r))) if r else None
            for q in (k,k-2,k-1,k,k+1):   # alguns plans depenen del fotograma anterior o fan un zoom ràpid: si no quadra, es miren els veïns
                g.evaluate(f'seek({q/30})')
                if w is not None: m=min(m,float(np.abs(w-pet(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))))).mean()))
                if m<8: break
            E.append((s[0],round(m,1)))
        b.close()
    return E
if __name__=='__main__': [fes(a) for a in sys.argv[1:]]
