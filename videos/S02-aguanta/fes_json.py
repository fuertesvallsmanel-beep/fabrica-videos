import json,pathlib
from guions import S
CFG={'pis':{'musica':'marca/musica_shorts_misteri.mp3','tito':{'3':[['no_llego',.9]]},'pre':[]},
'avion':{'musica':'marca/musica_shorts_epica.mp3','tito':{'0':[['mama',.9,1.6]],'1':[],'2':[]},'pre':[]},
'chicle':{'musica':'marca/musica_shorts_misteri.mp3','mus_ini':20,'tito':{'0':[['glup',.8]]},'pre':[]},
'picante':{'musica':'marca/musica_shorts_epica.mp3','mus_ini':15,'tito':{'2':[['quema',.85,2.0]],'3':[['leche',.85,1.5]],'6':[['dame_otro',.9]]},'pre':[]},
'caca':{'musica':'marca/musica_shorts_misteri.mp3','mus_ini':35,'tito':{'0':[['aguanta',.85]],'4':[['ay_ay_ay',.85]],'7':[['ocupado',.9]]},'pre':[]},
'estornudo':{'musica':'marca/musica_shorts_cervell.mp3','mus_ini':5,'tito':{'2':[],'6':[['achis',.95]]},'pre':[]},
'organos':{'musica':'marca/musica_shorts_epica.mp3','mus_ini':40,'tito':{'0':[['eso_era_mio',.9]]},'pre':[]},
'caida':{'musica':'marca/musica_shorts_cervell.mp3','mus_ini':0,'tito':{'0':[['grito',.9,1.6]]},'pre':[]},
'rayo':{'musica':'marca/musica_llamp.mp3','mus_ini':0,'tito':{'3':[['hay_alguien',.85]],'6':[['por_poco',.9]]},'pre':[]},
'uvas':{'musica':'marca/musica_capdany.mp3','mus_ini':0,'tito':{'3':[['ay_ay_ay',.7]],'7':[]},'pre':[]},
'pastilla':{'musica':'marca/musica_shorts_cervell.mp3','mus_ini':30,'tito':{'0':[['glup',.8]]},'pre':[]}}
for k,c in CFG.items():
    c['scale']=1
    pathlib.Path(k,'short.json').write_text(json.dumps({'key':k,'lines':S[k],**c},ensure_ascii=False,indent=1))
