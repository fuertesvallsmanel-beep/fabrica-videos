import json,sys,subprocess,pathlib
from guions import S
src,order=sys.argv[1],sys.argv[2].split(',')
L=sorted(json.load(open(src))['result']['lines'],key=lambda x:x['index']);k=0
for key in order:
    d=pathlib.Path(key)/'veu';d.mkdir(parents=True,exist_ok=True)
    for i,t in enumerate(S[key]):
        subprocess.run(['curl','-sSf',L[k]['audioUrl'],'-o',str(d/f'{i}.mp3')],check=True);k+=1
print(k,'linies')
