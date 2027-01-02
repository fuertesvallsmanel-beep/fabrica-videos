#!/usr/bin/env python3
"""Tria de temes (docs/TEMES.md). tema.py → comprova i ordena docs/temes.json · tema.py <id> → diu què li falta · tema.py nou <id> <short|llarg> → fitxa buida"""
import json,sys,pathlib,re
from comu import prova,manel
RT=pathlib.Path(__file__).resolve().parent; F=RT/'docs/temes.json'
TIPUS=('exces','menjar','habit','misteri','producte','cos','extrem','accident','ficcio','festa')   # cos: coses que fa el cos sol (Shorts) · extrem: gesta o supervivència (aposta)
FILTRE={'llarg':('cas_publicat','quotidia','girs','pregunta','llocs','respecte','poc_vist_es'),'short':('dada_amb_font','quotidia','proces','segon0','dins','respecte','no_repetit')}
PUNTS=('em_podria_passar','contradiccio','es_veu','girs_o_gir','demanda','nomes_nosaltres')
def mira(t):
    """(errors, punts). Cada filtre i cada punt porten la prova escrita; un 2 sense prova val 1. La demanda val doble."""
    E=[]; fo=t.get('format')
    if fo not in FILTRE: return ['format: short o llarg'],0
    if t.get('tipus') not in TIPUS: E.append('tipus: '+' | '.join(TIPUS))
    ap=bool(t.get('aposta'))   # gesta espectacular triada pel Manel: no ha de ser quotidiana ni tenir demanda provada
    if ap and not manel(t.get('ok_manel')): E.append('aposta: només si la tria el Manel (ok_manel amb data i les seves paraules)')
    for k in FILTRE[fo]:
        v=t.get('filtre',{}).get(k,'')
        if re.match(r'\s*NO\b',str(v)): E.append(f'DESCARTAT per {k}: {v}')
        elif not prova(v) and not (ap and k in('quotidia','cas_publicat','poc_vist_es')): E.append(f'filtre {k}: falta la prova')
    if fo=='llarg':
        g=[x for x in t.get('girs',[]) if prova(x,6)]
        if len(set(g))<5: E.append(f'girs: {len(set(g))} de 5')
    if not ap and not re.search(r'https?://[\w.-]+\.\w{2,}/\S+',str(t.get('font',''))): E.append("font: falta l'enllaç de la publicació")
    if re.search(r'pendent|només (el )?resum|premsa',str(t.get('font','')),re.I): E.append('font: encara no s\'ha llegit sencera')
    if len({x for x in t.get('titols',[]) if prova(x)})<(3 if fo=='llarg' else 1): E.append('titols: en falten')
    p=0
    for k in PUNTS:
        n,pr=(list(t.get('punts',{}).get(k) or [])+[0,''])[:2]
        if n not in(0,1,2): E.append(f'punt {k}: 0, 1 o 2'); continue
        if n==2 and not prova(pr,15): n=1; E.append(f'punt {k}: un 2 sense prova compta 1')
        if k=='demanda' and n and not re.search(r'\d',str(pr)): n=0; E.append('punt demanda: falten les vistes (xifra i vídeo)')
        if k=='demanda' and n==0 and not ap: E.append('sense cap indici de demanda')
        p+=n*(2 if k=='demanda' else 1)
    if p<(6 if ap else 10): E.append(f'{p} punts de 14 (mínim {6 if ap else 10})')
    return E,p
def carrega(): return json.loads(F.read_text())['temes'] if F.exists() else []
def falten(i,fmt=None):
    L=carrega(); t=next((x for x in L if x['id']==i),None)
    if not t: return [f'tema «{i}» no és a docs/temes.json']
    E=list(mira(t)[0])
    if fmt and t['format']!=fmt: E.append(f"tema: «{i}» és per a {t['format']}, no per a {fmt}")
    if t['format']=='llarg':
        if len(str(t.get('tria') or ''))<40: E.append('tria: per què aquest i no els altres finalistes, i quin risc té')   # 2/01/2027: el tema el trio jo
        F=sorted((x for x in L if x['format']=='llarg' and x.get('publicat') and x['id']!=i),key=lambda x:x['publicat'])
        if F and F[-1]['tipus']==t['tipus'] and len({x['tipus'] for x in F})<3: E.append(f"tema: l'últim llarg també era «{t['tipus']}»")
        if t.get('aposta') and sum(bool(x.get('aposta')) for x in F[-3:]): E.append('aposta: ja n\'hi ha una als 4 últims llargs')
    return E
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['nou']:
        D=json.loads(F.read_text()) if F.exists() else {'temes':[]}; D['temes'].append({'id':a[1],'format':a[2],'tipus':'','font':'','titols':[],'girs':[],'filtre':{k:'' for k in FILTRE[a[2]]},'punts':{k:[0,''] for k in PUNTS},'ok_manel':'','publicat':'','resultat':''}); F.write_text(json.dumps(D,ensure_ascii=False,indent=1)); sys.exit()
    if a:
        e=falten(a[0]); print('\n'.join('✗ '+x for x in e) if e else '✓ passa'); sys.exit(bool(e))
    L=carrega(); R=sorted(((len(mira(t)[0])>0,-mira(t)[1],t) for t in L if not t.get('publicat')),key=lambda x:x[:2])
    for f,p,t in R: print(f"{'✗' if f else '✓'} {-p:2}/14 {t['format']:5} {t['tipus']:8} {t['id']:14} {(mira(t)[0] or [t['titols'][0]])[0][:95]}")
    ok={t['tipus'] for f,_,t in R if not f and t['format']=='llarg' and not t.get('publicat')}; print(f'llargs a punt per ensenyar al Manel: {len(ok)} tipus diferents (calen 3)')
