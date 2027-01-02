#!/usr/bin/env python3
"""Porta de qualitat dels Shorts (docs/SHORTS.md).
porta_short.py <dir> nou                → porta.json i guio.txt buits (una línia per frase de veu)
porta_short.py <dir> guio               → ABANS DE PAGAR LA VEU
porta_short.py <dir> plans              → abans del render (mesura els plans MUNTATS amb motor3d/eines/mesura.py, no el codi)
porta_short.py <dir> final              → abans de pujar
porta_short.py <dir> anota guio|plans "ganxo 8 · claredat 8 · …" "<què s'ha corregit>"
L'aprovació del revisor caduca si canvia el guió (guio) o qualsevol fitxer de codi que fa servir el Short (plans)."""
import sys,json,re,pathlib,subprocess,hashlib
from comu import prova,notes,iguals
RT=pathlib.Path(__file__).resolve().parent
ORG2D=r"\b(TORAX|VIES|CERV|CERVELL|COLL|PARK|COR|ORELLAG|BUFETA|TALL)\(|\$\{(CERV|CERVELL|COLL)\b|ORG\.\w+"
PUNTS={'guio':('ganxo','claredat','gir','rigor','final'),'plans':('ganxo','claredat','disseny','anatomia','ritme','textos','rigor','final')}
FETS=set((RT/'docs/shorts_fets.txt').read_text().split())   # fets abans del 2/01/2027: no se'ls demana tema ni guió
LLINDAR=22   # diferència mitjana de color (0–255) entre el vídeo i el codi: bons 5–14, plans vells ≥ 38 (mesurat el 2/01)
EXC={'primer pla':'el primer pla és un bust','3D':'plans en 3D','organ 2D':'possible òrgan en 2D','tallat':'rètol tallat','quiet':'pla quiet'}   # les úniques que es poden declarar, amb motiu
def signa(d):
    sys.path.insert(0,str(RT/'motor3d/eines')); import mesura; return mesura.signa(d)
def mides(d):
    f=d/'mesura.json'; h=signa(d)
    if not f.exists() or json.loads(f.read_text())['signatura']!=h:
        r=subprocess.run([sys.executable,str(RT/'motor3d/eines/mesura.py'),str(d.relative_to(RT))]); 
        if r.returncode: sys.exit('no es pot mesurar: el Short no munta')
    return json.loads(f.read_text()),h
def codi(d):
    M,h=mides(d); E=[];A=[]; P=M['plans']; D=M['dur']; n=lambda L:', '.join(f"«{p['n']}»" for p in L[:6])
    if M['errors']: E.append(f"errors de la pàgina: {M['errors'][:2]}")
    if M['d3']<3: E.append(f"només {M['d3']} plans en 3D (mínim 3)")
    if M['primer_tito']>.25 and not M['primer_3d']: E.append('el primer pla és un bust del Tito')
    L=[p for p in P if p['tall']]; L and E.append('rètol tallat per la vora: '+', '.join(f"«{p['n']}» ({p['tall'][0]})" for p in L[:6]))
    L=[p for p in P if p['sub']]; L and E.append('rètol sobre el subtítol: '+', '.join(f"«{p['n']}» ({p['sub'][0]})" for p in L[:6]))
    L=[p for p in P if p['d']<.55 and p is not P[-1]]; L and A.append('pla de menys de 0,55 s (es llegeix?): '+n(L))
    L=[p for p in P if p['mou']<5 and p['d']>2.5]; L and E.append('pla quiet més de 2,5 s: '+n(L))
    L=[p for p in P if p['mou']<5 and 1.2<p['d']<=2.5]; L and A.append('pla gairebé quiet: '+n(L))
    if not 30<=D<=62: E.append(f'durada {D:.0f} s (30–62)')
    elif D>55: A.append(f'dura {D:.0f} s: els curts ens van una mica millor (indici)')
    if M['tito']>35: A.append(f"Tito {M['tito']} % del temps (màxim 35)")
    L=[p for p in P if p['d']>6]; L and A.append('pla de més de 6 s: '+n(L))
    src=(RT/f"motor3d/shorts/{json.loads((d/'short.json').read_text())['key']}.js").read_text()
    L=[m[1] for l in src.splitlines() if re.search(ORG2D,l) and '2D OK' not in l and (m:=re.search(r"(?:name: |, )'([^']{3,})'",l)) and any(p['n']==m[1] and not p['dins'] for p in P)]; L and E.append('possible òrgan en 2D (si no ho és, posa «2D OK» a la línia): '+', '.join(L[:6]))
    print(f"{d.name}: {D:.0f} s · {len(P)} plans · {M['d3']} en 3D ({M['p3']} %) · Tito {M['tito']} %"); return E,A,h
def guio(d,P):
    f=d/'guio.txt'; E=[];A=[]
    if not f.exists(): return ['falta guio.txt (una línia per frase de veu)'],A
    L=[x.strip() for x in f.read_text().splitlines() if x.strip()]; t=' '.join(L); n=len(t); X=re.findall(r'\b(un[oa]?|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|quince|veinte|treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa|cien(?:to)?s?|mil|mill[oó]n(?:es)?|\d+)\b(?= \w*(?:segundo|minuto|hora|d[ií]a|semana|mes|año|por ciento|grado|litro|mililitro|cent|metro|kilo|gramo|vece|persona|cada|de cada|mil|mill))',t.lower())
    print(f'{d.name}: {len(L)} frases · {n} caràcters · ≈ {n/14.6:.0f} s · {len(X)} temps o xifres')
    if not 500<=n<=890: E.append(f'{n} caràcters (500–890: 34–61 s)')
    elif n>800: A.append('més de 55 s: retalla si pots')
    if not X: A.append('cap temps ni xifra amb unitat (n\'hi hem tingut de bons sense)')
    if L and re.match(r'\W*(hola|bienvenid|hoy (vamos|te)|sab[ií]as que|en este v[ií]deo)',L[0],re.I): E.append('la primera frase és una presentació, no una acció')
    if L and len(L[0])>110: A.append('la primera frase és llarga (> 110 caràcters)')
    if '?' not in ' '.join(L[:3]): A.append('cap pregunta a les 3 primeres frases')
    import tema; E+=tema.falten(P['tema'],'short') if P.get('tema') else ["tema: falta l'identificador de docs/temes.json"]
    for k in ('rival','per_que_nosaltres'):
        if not prova(P.get(k),20): E.append(f'{k}: falta (docs/PER_QUE_NOSALTRES.md)')
    return E,A
def sg(d): return hashlib.sha1((d/'guio.txt').read_bytes()).hexdigest()[:12] if (d/'guio.txt').exists() else ''
def rev(P,fase,h):
    R=(P.get('revisions') or {}).get(fase)
    if not R: return [f'falta el revisor independent de «{fase}» (anota)']
    if R['signatura']!=h: return [f'ha canviat després de la revisió de «{fase}»: torna-ho a mirar i anota-ho']
    return ['revisor: '+x for x in notes(R['notes'],PUNTS[fase])[1]]
def main():
    a=sys.argv[1:]
    if len(a)<2 or a[1] not in('nou','guio','plans','final','anota'): sys.exit(__doc__)
    d=(RT/a[0]).resolve(); f=d/'porta.json'; P=json.loads(f.read_text()) if f.exists() else {}; vell=str(d.relative_to(RT)) in FETS; desa=lambda:f.write_text(json.dumps(P,ensure_ascii=False,indent=1))
    if a[1]=='nou':
        if f.exists(): sys.exit(f'{f} ja existeix')
        d.mkdir(parents=True,exist_ok=True); P={'tema':'','rival':'','per_que_nosaltres':'','excepcions':{},'revisions':{}}; desa(); (d/'guio.txt').touch(); print('creat',d); return
    if a[1]=='anota':
        fase,t=a[2],a[3]; b,E=notes(t,PUNTS[fase]); E=[e for e in E if 'per sota' not in e]
        if E: sys.exit('no s\'anota: '+' · '.join(E))
        if fase=='plans': mides(d)
        P.setdefault('revisions',{})[fase]={'notes':t,'corregit':a[4] if len(a)>4 else '','signatura':signa(d) if fase=='plans' else sg(d)}; desa(); print('anotat',fase); return
    E,A=[],[]
    if a[1]=='guio' or not vell: E,A=guio(d,P); E+=rev(P,'guio',sg(d))
    if a[1]!='guio':
        e,b,h=codi(d); A+=b
        for k,v in (P.get('excepcions') or {}).items():
            if k not in EXC: E.append(f'excepció desconeguda «{k}» (només: {", ".join(EXC)})')
            elif not prova(v,25): E.append(f'excepció «{k}» sense motiu')
            else: print('  excepció:',k,'→',v); e=[x for x in e if EXC[k] not in x]
        E+=e+rev(P,'plans',h)
        if not vell and (d/'guio.txt').exists():
            r=iguals((d/'guio.txt').read_text(),' '.join(x['text'] for x in json.loads((d/'tl.json').read_text())['lines']))
            if r<.97: E.append(f'la veu no diu el guió aprovat ({r:.0%} igual)')
    for x in A: print('  avís:',x)
    if a[1]=='final':
        import protocol; v_=d/'short.mp4'
        if not v_.exists(): sys.exit('✗ falta short.mp4')
        E+=protocol.mesura(str(v_)); s=json.loads((d/'so.json').read_text())
        if float(s.get('efectes_sota_veu',9))<8: E.append('efectes massa forts')
        w=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height:format=duration','-of','json',str(v_)],capture_output=True,text=True).stdout); v=next(x for x in w['streams'] if 'width' in x); du=float(w['format']['duration']); M=json.loads((d/'mesura.json').read_text())
        if (v['width'],v['height'])!=(1080,1920): E.append(f"mida {v['width']}×{v['height']}")
        if abs(du-M['dur'])>.3: E.append(f"el vídeo dura {du:.1f} s i n'hauria de durar {M['dur']}")
        sys.path.insert(0,str(RT/'motor3d/eines')); import mesura; C=mesura.compara(d,v_); L=[f'«{n}»' for n,m in C if m>LLINDAR]; print('  diferència màxima vídeo/codi:',max(m for _,m in C))
        L and E.append("plans del vídeo que no són els del codi d'ara (render vell?): "+', '.join(L))
    print('\n'.join('✗ '+e for e in E) if E else '✓ passa'); sys.exit(bool(E))
if __name__=='__main__': main()
