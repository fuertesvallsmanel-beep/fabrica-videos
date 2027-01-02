#!/usr/bin/env python3
"""Porta de qualitat dels llargs (docs/LLARGS.md; llista a docs/PROTOCOL.md).
protocol.py <carpeta> nou · guio (abans de pagar la veu) · mostra (abans del render) · final [video.mp4] · anota guio|mostra|final "ganxo 8 · claredat 8 …" """
import hashlib, importlib.util, json, pathlib, re, subprocess, sys
RT = pathlib.Path(__file__).resolve().parent
MOSTRA = ['GUIÓ', 'COS', 'PERSONATGES', 'SO']; FINAL = MOSTRA + ['IMATGE', 'MINIATURA']
FASES = {'guio': ['GUIÓ'], 'mostra': MOSTRA, 'final': FINAL}
CPS = 11.2  # caràcters per segon de vídeo acabat (010: amb pauses i gags)

def punts():
    t = (RT/'docs/PROTOCOL.md').read_text().split('## LLISTA')[1].split('\n## ')[0]
    return {m[1]: [re.sub(r'\*\*', '', x).strip() for x in m[2].split(' · ')] for m in re.finditer(r'^\*\*([^*]+)\*\* · (.+)$', t, re.M)}

def falten(carp, fase):
    f = pathlib.Path(carp)/'porta.json'
    if not f.exists(): return [f'no hi ha {f}: fes «protocol.py {carp} nou»']
    d = json.loads(f.read_text()); out = []; av = []
    if d.get('versio') == 2: out, av = auto(pathlib.Path(carp), fase, d)
    for x in av: print('  avís:', x)
    for k in FASES[fase]:
        for x in punts()[k]:
            v = d['punts'].get(k, {}).get(x)
            if not (isinstance(v, str) and len(v) > 4): out.append(f'{k}: {x}')
    for k, t in (('rival', 'quin és el millor vídeo que ja existeix i què fa al segon 0'), ('per_que_nosaltres', 'una frase que no pugui dir ningú altre')) + ((('duel', 'posició de la miniatura o portada contra 5 de reals, per jutge'),) if fase == 'final' or d.get('versio') == 2 else ()):
        if len(str(d.get(k) or '')) < 15: out.append(f'{k}: {t}')
    if not d.get('espectador_cec_' + fase): out.append(f'espectador cec ({fase})')
    if fase == 'final' and not d.get('ok_mostra'): out.append('resposta del Manel a la mostra (o «treta» si ja no cal)')
    return out

def signa(c, fase):  # l'aprovació del revisor caduca si canvia el que ha revisat
    d = json.loads((c/'porta.json').read_text()); F = [c/'guio.py'] + ([] if fase == 'guio' else [c/'plans.json'] + [RT/'caricatura'/x for x in d.get('moduls', [])])
    return hashlib.md5(b''.join(x.read_bytes() for x in F if x.exists())).hexdigest()[:12]

def auto(c, fase, d):
    """El que es pot mesurar sol. Torna (errors, avisos)."""
    E, A = [], []
    if not (c/'guio.py').exists(): return ['falta guio.py'], A
    sp = importlib.util.spec_from_file_location('g_', c/'guio.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    L = [(e[0], q, t) for e in g.ESC for q, t in e[1]]; n = sum(len(t) for _, _, t in L); dur = n/CPS
    N = sum(len(t) for _, q, t in L if q == 'N'); print(f'guió: {len(g.ESC)} escenes · {n} caràcters · ≈ {int(dur//60)}:{int(dur%60):02d} · narrador {N/n:.0%}')
    if not 210 <= dur <= 480: E.append(f'durada ≈ {dur/60:.1f} min (ha de ser 3,5–8)')
    if len(g.ESC) < 8: E.append(f'{len(g.ESC)} escenes: falten llocs o girs (mínim 8)')
    if N/n < .4: E.append(f'narrador {N/n:.0%} (mínim 40: fa de pont)')
    if N/n > .6: E.append(f'narrador {N/n:.0%} (màxim 60)')
    r = m = 0
    for _, q, t in L: r = r+1 if q == 'N' else 0; m = max(m, r)
    if m > 3: E.append(f'{m} frases seguides de narrador (màxim 3)')
    t = 0
    for nom, li in g.ESC:
        k = sum(len(x) for _, x in li)/CPS
        if k > 40: A.append(f'escena «{nom}» ≈ {k:.0f} s: hi ha un gir a dins?')
        if 'NARRADOR' not in nom.upper() and li and not any(q == 'N' for q, _ in li) and k > 12: A.append(f'escena «{nom}» sense narrador: se sap on som?')
        t += k
    G = ' '.join(x for _, _, x in L if True)[:int(12*CPS)]; X = len(re.findall(r'\b(un[oa]?|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|cien|mil|media|\d+)\b', G.lower()))
    if not X: A.append('cap xifra ni termini als primers 12 s')
    if fase != 'guio' and (c/'plans.json').exists():
        P = [p for p in json.loads((c/'plans.json').read_text())]; D = [p[2] for p in P]; print(f'plans: {len(P)} · mitjana {sum(D)/len(D):.1f} s')
        for p in P:
            if p[2] > 7: E.append(f'pla «{p[0]}» de {p[2]:.1f} s (màxim 7)')
            elif p[2] > 5: A.append(f'pla «{p[0]}» de {p[2]:.1f} s: passa alguna cosa a la meitat?')
        if sum(D)/len(D) > 4: E.append(f'plans de {sum(D)/len(D):.1f} s de mitjana (màxim 4)')
        i = 0
        while i < len(P):
            j = i
            while j+1 < len(P) and P[j+1][3] == P[i][3]: j += 1
            q = P[j][1]+P[j][2]-P[i][1]
            if q > 30: A.append(f'{q:.0f} s seguits a «{P[i][3]}» ({P[i][0]} → {P[j][0]}): canvia de lloc o d\'òrgan')
            i = j+1
    R = (d.get('revisor') or {}).get(fase)
    if not R: E.append(f'falta el revisor independent ({fase}): «anota»')
    else:
        b = [float(x.replace(',', '.')) for x in re.findall(r'\b(\d+(?:[.,]\d+)?)\b', R['notes'])]
        if len(b) < 5: E.append(f'revisor ({fase}): calen ≥ 5 notes')
        if any(x < 8 for x in b): E.append(f'revisor ({fase}): hi ha notes per sota de 8')
        if R['signatura'] != signa(c, fase): E.append(f'ha canviat després de la revisió ({fase}): torna-ho a passar')
    return E, A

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

if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[2] not in ('nou', 'guio', 'mostra', 'final', 'anota'): sys.exit(__doc__)
    c, fase = pathlib.Path(sys.argv[1]), sys.argv[2]
    if fase == 'anota':
        q, n = sys.argv[3:5]; assert q in FASES; f = c/'porta.json'; d = json.loads(f.read_text()); d.setdefault('revisor', {})[q] = {'notes': n, 'signatura': signa(c, q)}; f.write_text(json.dumps(d, ensure_ascii=False, indent=1)); print('anotat', q); sys.exit()
    if fase == 'nou':
        f = c/'porta.json'
        if f.exists(): sys.exit(f'{f} ja existeix')
        c.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps({'versio': 2, 'moduls': [], 'revisor': {}, 'punts': {k: {x: False for x in v} for k, v in punts().items()}, 'rival': '', 'per_que_nosaltres': '', 'duel': '', 'espectador_cec_guio': '', 'espectador_cec_mostra': '', 'ok_mostra': '', 'espectador_cec_final': '', 'correccions': []}, ensure_ascii=False, indent=1)); print('creat', f); sys.exit()
    F = falten(c, fase) + (mesura(sys.argv[3]) if len(sys.argv) > 3 else [])
    print('\n'.join('✗ ' + x for x in F) if F else '✓ tot passat'); sys.exit(bool(F))
