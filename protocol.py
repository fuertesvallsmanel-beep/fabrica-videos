#!/usr/bin/env python3
"""Porta de qualitat dels llargs (docs/LLARGS.md; la LLISTA de correccions és a docs/PROTOCOL.md).
protocol.py <dir> nou      → porta.json amb tots els punts buits
protocol.py <dir> guio     → tema, guió, font i revisor · després, el Manel el mira (ok_guio)
protocol.py <dir> veu      → ABANS DE PAGAR LA VEU: guio + ok_guio
protocol.py <dir> mostra   → veu comprovada, personatges, música i mostra · després, el Manel la mira (ok_mostra)
protocol.py <dir> plans    → ABANS DEL RENDER: mostra + ok_mostra + tots els plans revisats
protocol.py <dir> final <video.mp4>
protocol.py <dir> anota guio|mostra|plans "ganxo 8 · claredat 8 …"
Les respostes del Manel (ok_guio, ok_mostra) s'escriuen amb data i les seves paraules: «…». L'aprovació del revisor caduca si canvia el que va mirar."""
import hashlib, importlib.util, json, pathlib, re, subprocess, sys
from comu import prova, manel, notes, iguals, tanca, empremta
RT = pathlib.Path(__file__).resolve().parent
FASES = ['guio', 'mostra', 'plans']
LLISTA = {'guio': ['GUIÓ'], 'mostra': ['COS', 'PERSONATGES', 'SO'], 'plans': ['IMATGE', 'MINIATURA']}
PUNTS = {'guio': ('ganxo', 'claredat', 'girs', 'humor', 'rigor'), 'mostra': ('dibuix', 'moviment', 'personatges', 'so', 'claredat'), 'plans': ('ganxo', 'claredat', 'dibuix', 'moviment', 'textos', 'anatomia', 'ritme')}
CPS = 11.2   # caràcters per segon de vídeo acabat (010: amb pauses i gags)
VELLS = {'005-sin-banarse', '006-sin-levantarse', '007-gemelos-caric', '010-arroz'}   # fets abans d'aquesta porta: només es mesura el vídeo

def punts():
    t = (RT/'docs/PROTOCOL.md').read_text().split('## LLISTA')[1].split('\n## ')[0]
    return {m[1]: [re.sub(r'\*\*', '', x).strip() for x in m[2].split(' · ')] for m in re.finditer(r'^\*\*([^*]+)\*\* · (.+)$', t, re.M)}

def esc(c):
    sp = importlib.util.spec_from_file_location('g_', c/'guio.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g); return g.ESC

def signa(c, fase, d):
    F = [c/'guio.py']
    if fase != 'guio': F += [c/'seq.json', *sorted((c/'veu').glob('*.mp3'))] + [y for x in d.get('moduls', []) for y in tanca(RT/'caricatura'/x, RT)]
    if fase == 'plans': F.append(c/'plans.json')
    return empremta([x for x in F if x.exists()])

def mira_guio(c, d):
    E, A = [], []
    if not (c/'guio.py').exists(): return ['falta guio.py (model: videos/010-arroz/guio.py)'], A
    G = esc(c); L = [(e[0], q, t) for e in G for q, t in e[1]]; n = sum(len(t) for *_, t in L)
    if not n: return ['guio.py és buit'], A
    dur = n/CPS; N = sum(len(t) for _, q, t in L if q == 'N')/n
    print(f'guió: {len(G)} escenes · {n} caràcters · ≈ {int(dur//60)}:{int(dur%60):02d} · narrador {N:.0%} · veu ≈ {-(-n//100)} crèdits')
    if not 210 <= dur <= 480: E.append(f'durada ≈ {dur/60:.1f} min (3,5–8; normal, 4–6)')
    elif dur > 375: A.append('més de 6 min: només si l\'anterior ha retingut ≥ 45 %')
    if len(G) < 8: E.append(f'{len(G)} escenes (mínim 8): falten llocs o girs')
    if not .4 <= N <= .6: E.append(f'narrador {N:.0%} (40–60)')
    r = m = 0
    for _, q, _t in L: r = r+1 if q == 'N' else 0; m = max(m, r)
    if m > 3: E.append(f'{m} frases seguides de narrador (màxim 3)')
    for nom, li in G:
        k = sum(len(x) for _, x in li)/CPS
        if k > 40: A.append(f'escena «{nom[:40]}» ≈ {k:.0f} s: hi ha un gir a dins?')
        if k > 12 and not any(q == 'N' for q, _ in li): A.append(f'escena «{nom[:40]}» sense narrador: se sap on som?')
    if not re.search(r'\b(un[oa]|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|quince|veinte|treinta|cuarenta|cien|mil|media|\d+)\b', ' '.join(t for *_, t in L)[:int(12*CPS)].lower()): E.append('cap xifra ni termini als primers 12 s')
    X = d.get('xifres') or []   # [[xifra del guió, frase de la font]]: cada dada, amb d'on surt
    if len([x for x in X if len(x) == 2 and prova(x[1])]) < 5: E.append('xifres: mínim 5 dades del guió amb la frase de la font al costat')
    t = ' '.join(t for *_, t in L).lower()
    for x in X:
        if str(x[0]).lower() not in t: E.append(f'xifres: «{x[0]}» no surt al guió')
    return E, A

def mira_mostra(c, d):
    E = []; T = ' '.join(t for e in esc(c) for _, t in e[1]); M = d.get('moduls', [])
    if not M: E.append('moduls: els .js del vídeo (a caricatura/)')
    E += [f'moduls: no existeix caricatura/{x}' for x in M if not (RT/'caricatura'/x).exists()]
    f = c/'veu/transcripcio.txt'
    if not f.exists(): E.append('falta veu/transcripcio.txt (transcribe_media de la veu acabada)')
    elif iguals(T, f.read_text()) < .93: E.append(f'la veu no diu el guió: {iguals(T, f.read_text()):.0%} igual (paraules tallades o canviades?)')
    m = c/'mostra.mp4'
    if not m.exists(): E.append('falta mostra.mp4 (PORTA=prova RANG=ini-fi render.py video)')
    else:
        s = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(m)], capture_output=True, text=True).stdout or 0)
        if not 18 <= s <= 45: E.append(f'la mostra dura {s:.0f} s (20–30)')
    return E, []

def mira_plans(c, d):
    E, A = [], []; f = c/'plans.json'; P = json.loads(f.read_text()) if f.exists() else []
    if not P: return ['falta plans.json (render.py plans; copia /tmp/foto/plans_<mod>.json)'], A
    D = [p[2] for p in P]; print(f'plans: {len(P)} · mitjana {sum(D)/len(D):.1f} s')
    L = [f'«{p[0]}» {p[2]:.1f} s' for p in P if p[2] > 7]; L and E.append('plans de més de 7 s: '+', '.join(L))
    L = [f'«{p[0]}» {p[2]:.1f} s' for p in P if 5 < p[2] <= 7]; L and A.append('plans de més de 5 s (passa alguna cosa a la meitat?): '+', '.join(L))
    if sum(D)/len(D) > 4: E.append(f'plans de {sum(D)/len(D):.1f} s de mitjana (màxim 4)')
    i = 0
    while i < len(P):
        j = i
        while j+1 < len(P) and P[j+1][3] == P[i][3]: j += 1
        q = P[j][1]+P[j][2]-P[i][1]
        if q > 20: A.append(f'{q:.0f} s seguits a «{P[i][3]}» ({P[i][0]} → {P[j][0]}): canvia de lloc, d\'òrgan o de personatges')
        i = j+1
    if len(d.get('estrella') or []) < 5: E.append('estrella: els noms de 5–7 plans estrella')
    E += [f'estrella: «{x}» no és a plans.json' for x in d.get('estrella') or [] if x not in [p[0] for p in P]]
    return E, A

def falten(carp, fase):
    """Tot el que falta per passar una fase, incloses les anteriors. fase: guio | veu | mostra | plans | final"""
    c = pathlib.Path(carp).resolve(); f = c/'porta.json'
    if c.name in VELLS: return [] if fase == 'final' else ['aquest llarg ja està fet: no es torna a renderitzar']
    if not f.exists(): return [f'no hi ha {f}: fes «protocol.py {carp} nou»']
    d = json.loads(f.read_text()); E = []; A = []; fins = {'guio': 0, 'veu': 0, 'mostra': 1, 'plans': 2, 'final': 2}[fase]
    import tema; E += tema.falten(d['tema'], 'llarg') if d.get('tema') else ['tema: l\'identificador de docs/temes.json']
    for k, t in (('rival', 'el millor vídeo que ja existeix, què fa al segon 0 i les vistes'), ('per_que_nosaltres', 'una frase que no pugui dir ningú altre'), ('comprensio', 'què han dit els jutges cecs de la miniatura a 168 px')):
        if not prova(d.get(k), 25): E.append(f'{k}: {t}')
    for i, q in enumerate(FASES[:fins+1]):
        if q != 'guio' and not (c/'guio.py').exists(): break
        e, a = {'guio': mira_guio, 'mostra': mira_mostra, 'plans': mira_plans}[q](c, d); E += e; A += a
        for k in LLISTA[q]:
            for x in punts()[k]:
                if not prova((d.get('punts', {}).get(k) or {}).get(x)): E.append(f'{k}: {x}')
        if q != 'mostra' and not prova(d.get('cec_'+q), 30): E.append(f'cec_{q}: què ha entès l\'espectador cec i on s\'ha perdut')
        R = (d.get('revisions') or {}).get(q)
        if not R: E.append(f'falta el revisor de «{q}» (anota)')
        elif R['signatura'] != signa(c, q, d): E.append(f'ha canviat després de la revisió de «{q}»: torna-ho a mirar')
        else: E += ['revisor: '+x for x in notes(R['notes'], PUNTS[q])[1]]
    if fase != 'guio' and not manel(d.get('ok_guio')): E.append('ok_guio: la resposta del Manel al guió i la miniatura (data i «paraules»)')
    if fase in ('plans', 'final') and not manel(d.get('ok_mostra')): E.append('ok_mostra: la resposta del Manel a la mostra (data i «paraules»)')
    for x in A: print('  avís:', x)
    return E

def mesura(v):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', v, '-vf', 'scale=320:-2,freezedetect=n=0.0005:d=3', '-af', 'silencedetect=n=-45dB:d=1.2,ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
    if e.returncode: return ['ffmpeg ha fallat: ' + e.stderr[-200:]]
    s, out = e.stderr, []
    out += [f'imatge quieta des de {x} s' for x in re.findall(r'freeze_start: ([\d.]+)', s)]
    out += [f'silenci des de {x} s' for x in re.findall(r'silence_start: ([\d.-]+)', s)]
    r = s[s.rindex('Summary:'):]; I = float(re.search(r'I:\s+(-?[\d.]+)', r)[1]); P = float(re.search(r'Peak:\s+(-?[\d.]+)', r)[1])
    print(f'volum {I} LUFS · pic {P} dBFS')
    if not -15.5 <= I <= -13: out.append(f'volum {I} LUFS (ha de ser ≈ -14)')
    if P > -.9: out.append(f'pic {P} dBFS (màxim -1)')
    return out

def compara(c, v):
    """Un fotograma per pla: el vídeo és el del codi d'ara?"""
    if c.name in VELLS: return []
    import os; M = json.loads((c/'porta.json').read_text()).get('moduls') or ['']
    r = subprocess.run([sys.executable, str(RT/'caricatura/render.py'), 'compara', str(pathlib.Path(v).resolve())], env={**os.environ, 'MOD': M[0].removesuffix('.js')}, capture_output=True, text=True)
    return [] if r.returncode == 0 else ['el vídeo no és el del codi d\'ara: ' + (r.stdout+r.stderr).strip()[-400:]]

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[1] not in ('nou', 'guio', 'veu', 'mostra', 'plans', 'final', 'anota'): sys.exit(__doc__)
    c, fase = pathlib.Path(a[0]).resolve(), a[1]; f = c/'porta.json'
    if fase == 'nou':
        if f.exists(): sys.exit(f'{f} ja existeix')
        c.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps({'tema': '', 'rival': '', 'per_que_nosaltres': '', 'comprensio': '', 'xifres': [], 'cec_guio': '', 'ok_guio': '', 'moduls': [], 'ok_mostra': '', 'estrella': [], 'cec_plans': '', 'revisions': {}, 'correccions': [], 'punts': {k: {x: '' for x in v} for k, v in punts().items()}}, ensure_ascii=False, indent=1)); print('creat', f); sys.exit()
    if fase == 'anota':
        q, n = a[2], a[3]; d = json.loads(f.read_text()); b, E = notes(n, PUNTS[q]); E = [x for x in E if 'per sota' not in x]
        if E: sys.exit('no s\'anota: '+' · '.join(E))
        d.setdefault('revisions', {})[q] = {'notes': n, 'signatura': signa(c, q, d)}; f.write_text(json.dumps(d, ensure_ascii=False, indent=1)); print('anotat', q); sys.exit()
    F = falten(c, fase)
    if fase == 'final': F += mesura(a[2]) + compara(c, a[2]) if len(a) > 2 and pathlib.Path(a[2]).exists() else ['falta el vídeo: protocol.py <dir> final <video.mp4>']
    print('\n'.join('✗ ' + x for x in F) if F else '✓ passa'); sys.exit(bool(F))
