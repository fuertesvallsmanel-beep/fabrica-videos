import json,pathlib
from guions import S
CFG={'pis':{'musica':'marca/musica_shorts_misteri.mp3','tito':{'3':[['no_llego',.9]]},'pre':[]},
'avion':{'musica':'marca/musica_shorts_epica.mp3','tito':{'0':[['mama',.9,1.6]],'1':[],'2':[]},'pre':[]}}
for k,c in CFG.items():
    c['scale']=1
    pathlib.Path(k,'short.json').write_text(json.dumps({'key':k,'lines':S[k],**c},ensure_ascii=False,indent=1))
