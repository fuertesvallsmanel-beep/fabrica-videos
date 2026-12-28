"""Canvia l'entrada d'un Short aprofitant els trams ja fets. python3 motor3d/entrada.py <dir> [prep|fes]  (short.json i veu/ ja nous; tl.json i info.json, els vells de git)"""
import sys,json,subprocess,pathlib,shutil,math; sys.path.insert(0,str(pathlib.Path(__file__).parent)); import render3d as r
from playwright.sync_api import sync_playwright
d=(r.ROOT/sys.argv[1]).resolve(); rel=str(d.relative_to(r.ROOT)); piv=2 if d.name=='rayo' else 1
old=lambda f:json.loads(subprocess.run(['git','show',f'HEAD:{rel}/{f}'],capture_output=True,check=True,cwd=r.ROOT).stdout)
T0,I0=old('tl.json'),old('info.json'); J=json.loads((d/'short.json').read_text()); P=J.setdefault('pausa',{}); b=old('short.json').get('pausa',{}).get(str(piv-1),0); P[str(piv-1)]=b
(d/'short.json').write_text(json.dumps(J,ensure_ascii=False,indent=1)); r.prep(d); T=json.loads((d/'tl.json').read_text())
D=T['lines'][piv]['t0']-T0['lines'][piv]['t0']; D1=math.ceil(round(D*10,3))/10; P[str(piv-1)]=round(b+D1-D,4); (d/'short.json').write_text(json.dumps(J,ensure_ascii=False,indent=1)); r.prep(d); T=json.loads((d/'tl.json').read_text())
port=r.serve()
with sync_playwright() as p:
    br,g=r.page(p,port,d,J['key'],J.get('scale',.75)); I=g.evaluate('info'); (d/'info.json').write_text(json.dumps(I)); L1=T['lines'][piv]['t0']-.3; ini=[s for s in I['shots'] if s[1]<T['lines'][1]['t0']-.3]
    od=pathlib.Path('/tmp/ent')/d.name; shutil.rmtree(od,ignore_errors=True); od.mkdir(parents=True)
    for k,s in enumerate(ini): 
        for j,f in enumerate((.35,.9) if s[0].startswith('avanc') else (.6,)): g.evaluate(f'seek({s[1]+s[2]*f})'); g.screenshot(path=str(od/f'{k}{j}.jpg'),type='jpeg',quality=88)
    err=g._err; br.close()
F=lambda I,du:[0]+[round(s[1]*30) for s in I['shots'][1:]]+[round(du*30)]
a,b=F(I0,T0['dur']),F(I,T['dur']); n=len(I0['shots']); m=len(I['shots']); reus=0; parts=d/'parts'; tmp=d/'parts_v'; 
if not tmp.exists(): parts.rename(tmp)
parts.mkdir(exist_ok=True); prim=next(i for i,s in enumerate(I['shots']) if s[1]>=L1)
for k in range(1,m-prim): 
    i,j=n-k,m-k; o=tmp/f'{a[i]:05d}-{a[i+1]:05d}.mp4'
    if I0['shots'][i][0]==I['shots'][j][0] and a[i+1]-a[i]==b[j+1]-b[j] and o.exists(): shutil.copy2(o,parts/f'{b[j]:05d}-{b[j+1]:05d}.mp4'); reus+=1
print(d.name,'durada',T0['dur'],'→',T['dur'],'aprofitats',reus,'de',m,'entrada',[(s[0],s[1],s[2]) for s in ini],err[:2])
