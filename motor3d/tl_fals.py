# tl.json provisional (sense veu) per provar escenes: ~15,5 car/s
import json,sys,re
TA=sys.argv.pop(1) if len(sys.argv)>1 and sys.argv[1].startswith('S0') else 'S04-gener'
sys.path.insert(0,'/home/claude/fabrica-videos/videos/'+TA); import guions as g
from pathlib import Path
for k in sys.argv[1:]:
    t=.15; L=[]; import re
    for l in g.VEU(k):
        w=[]; t0=t
        for x in l.split():
            d=(len(re.sub(r'\W','',x))+1)/15.5; w.append(dict(w=x,t=round(t,3),t1=round(t+d*.92,3))); t+=d
            if x[-1] in '.?!…:': t+=.28
            elif x[-1]==',': t+=.12
        L.append(dict(t0=t0,t1=t,words=w)); t+=.1
    d=(Path('/home/claude/fabrica-videos/videos')/TA)/k; d.mkdir(exist_ok=True)
    json.dump(dict(lines=L,tito=[],dur=t+.4),open(d/'tl.json','w'))
