#!/usr/bin/env python3
"""Quines regles es noten a les dades? aprenem.py → docs/EVIDENCIA.md. Llegeix docs/resultats.json (Studio) i cada mesura.json.
Correlació de rangs amb les vistes i amb «continuen mirant», amb prova de permutació. Amb pocs vídeos només es veuen efectes molt grans: «no es nota» NO vol dir «no serveix»."""
import json,pathlib,numpy as np
RT=pathlib.Path(__file__).resolve().parent; D=json.loads((RT/'docs/resultats.json').read_text())['shorts']; R=[]
for v in D:
    f=RT/v['dir']/'mesura.json'
    if v.get('sense_mesura') or not f.exists(): continue
    m=json.loads(f.read_text()); P=m['plans']; w=[p['d'] for p in P]
    R.append({**v,'durada':m['dur'],'nombre de plans':len(P),'durada mitjana del pla':m['dur']/len(P),'pla més llarg':max(w),'% en 3D':m['p3'],'% amb Tito':m['tito'],'Tito al primer pla':m['primer_tito'],'moviment entre el segon 0 i el 0,5':m['obre'],'moviment mitjà':float(np.average([p['mou'] for p in P],weights=w)),'plans als 5 primers s':sum(p['t']<5 for p in P)})
rk=lambda a:np.array([(np.array(a)<x).sum()+(np.array(a)==x).sum()/2 for x in a]); rng=np.random.default_rng(1)
def cor(a,b):
    a,b=rk(a),rk(b); c=np.corrcoef(a,b)[0,1]; return c,float(np.mean([abs(np.corrcoef(a,rng.permutation(b))[0,1])>=abs(c)-1e-9 for _ in range(5000)]))
n=len(R); K=[k for k in R[0] if k not in D[0] and k!='sense_mesura']; lim=1.96/np.sqrt(n-1); o=[f"# Què es nota a les dades ({n} Shorts mesurats; el fa `aprenem.py`, no l'editis)",f"Amb {n} vídeos només es pot veure un efecte enorme (|r| > {lim:.2f}). Com que es miren {2*len(K)} parelles, ≈ {.05*2*len(K):.0f} sortiria «significativa» per atzar: cal p < 0,005 i que es repeteixi a la lectura següent.",'','| Mesura | Vistes | Continuen mirant | Veredicte |','|---|---|---|---|']
for k in K:
    a,b=cor([r[k] for r in R],[r['vistes'] for r in R]),cor([r[k] for r in R],[r['continuen'] for r in R]); q=min(a[1],b[1]); o.append(f"| {k} | {a[0]:+.2f} (p {a[1]:.2f}) | {b[0]:+.2f} (p {b[1]:.2f}) | {'ES NOTA' if q<.005 else 'indici, a confirmar' if q<.06 else 'no es nota'} |")
T={}
for v in D: T.setdefault(v['tema'],[]).append(v)
o+=['','## Per tipus de tema (tots els llegits)','| Tema | n | Mediana de vistes | Mediana «continuen mirant» | Disparats (> 5.000) |','|---|---|---|---|---|']+[f"| {t} | {len(x)} | {np.median([v['vistes'] for v in x]):.0f} | {np.median([v['continuen'] for v in x]):.1f} % | {sum(v['vistes']>5000 for v in x)} |" for t,x in sorted(T.items(),key=lambda q:-np.median([v['vistes'] for v in q[1]]))]
B=[v for v in D if v['continuen']>=73 and v['vist']>=76]; o+=['',f"**Patró 73/76**: {sum(v['vistes']>3500 for v in B)} dels {len(B)} que compleixen ≥ 73 % «continuen mirant» i ≥ 76 % vist passen de 3.500 vistes i {sum(v['vistes']>5000 for v in B)} de 5.000; dels altres {len(D)-len(B)}, {sum(v['vistes']>3500 for v in D if v not in B)}. Trobat mirant aquestes mateixes dades: només val si es compleix amb els nous."]
(RT/'docs/EVIDENCIA.md').write_text('\n'.join(o)+'\n'); print('\n'.join(o))
