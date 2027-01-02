#!/usr/bin/env python3
"""Porta de qualitat (docs/PROTOCOL.md). Ús: protocol.py <carpeta> nou|mostra|final [video.mp4]"""
import json, pathlib, re, subprocess, sys
RT = pathlib.Path(__file__).resolve().parent
MOSTRA = ['GUIÓ', 'COS', 'PERSONATGES', 'SO']; FINAL = MOSTRA + ['IMATGE', 'MINIATURA']

def punts():
    t = (RT/'docs/PROTOCOL.md').read_text().split('## LLISTA')[1].split('\n## ')[0]
    return {m[1]: [re.sub(r'\*\*', '', x).strip() for x in m[2].split(' · ')] for m in re.finditer(r'^\*\*([^*]+)\*\* · (.+)$', t, re.M)}

def falten(carp, fase):
    f = pathlib.Path(carp)/'porta.json'
    if not f.exists(): return [f'no hi ha {f}: fes «protocol.py {carp} nou»']
    d = json.loads(f.read_text()); out = []
    for k in (MOSTRA if fase == 'mostra' else FINAL):
        for x in punts()[k]:
            v = d['punts'].get(k, {}).get(x)
            if not (isinstance(v, str) and len(v) > 4): out.append(f'{k}: {x}')
    for k, t in (('rival', 'quin és el millor vídeo que ja existeix i què fa al segon 0'), ('per_que_nosaltres', 'una frase que no pugui dir ningú altre')) + ((('duel', 'posició de la miniatura o portada contra 5 de reals, per jutge'),) if fase == 'final' else ()):
        if len(str(d.get(k) or '')) < 15: out.append(f'{k}: {t}')
    if not d.get('espectador_cec_' + fase): out.append(f'espectador cec ({fase})')
    if fase == 'final' and not d.get('ok_mostra'): out.append('resposta del Manel a la mostra (o «treta» si ja no cal)')
    return out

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
    if len(sys.argv) < 3 or sys.argv[2] not in ('nou', 'mostra', 'final'): sys.exit(__doc__)
    c, fase = pathlib.Path(sys.argv[1]), sys.argv[2]
    if fase == 'nou':
        f = c/'porta.json'
        if f.exists(): sys.exit(f'{f} ja existeix')
        c.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps({'punts': {k: {x: False for x in v} for k, v in punts().items()}, 'rival': '', 'per_que_nosaltres': '', 'duel': '', 'espectador_cec_mostra': '', 'ok_mostra': '', 'espectador_cec_final': '', 'correccions': []}, ensure_ascii=False, indent=1)); print('creat', f); sys.exit()
    F = falten(c, fase) + (mesura(sys.argv[3]) if len(sys.argv) > 3 else [])
    print('\n'.join('✗ ' + x for x in F) if F else '✓ tot passat'); sys.exit(bool(F))
