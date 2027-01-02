#!/usr/bin/env python3
"""Porta de qualitat dels Shorts (docs/SHORTS.md). porta_short.py <dir> plans|final   ·   porta_short.py <dir> anota "<notes>" "<què s'ha corregit>"
plans: abans del render (codi + revisor) · final: abans de pujar (mesures del vídeo). L'aprovació del revisor caduca si el codi canvia."""
import sys,json,re,pathlib,subprocess,hashlib
RT=pathlib.Path(__file__).resolve().parent
ORG2D=r"\b(TORAX|VIES|CERV|CERVELL|COLL|PARK|COR|ORELLAG|BUFETA|TALL)\(|\$\{(CERV|CERVELL|COLL)\b|ORG\.\w+"
def dades(d):
    J=json.loads((d/'short.json').read_text()); k=J['key']; f=RT/f'motor3d/shorts/{k}.js'; return k,f.read_text(),json.loads((d/'info.json').read_text())['shots'],J
def signa(src): return hashlib.sha1((src+(RT/'motor3d/organs3.js').read_text()).encode()).hexdigest()[:12]
def codi(d):
    k,src,sh,J=dades(d); E=[];A=[]; L={}
    for l in src.splitlines():
        m=re.match(r"\s*(?:shots?0?\[0\] = )?(\w+)\((\d+), ?(?:null|'[^']*'|\"[^\"]*\"), ?'([^']+)'",l)
        if m: L[m[3]]=(m[1],l)
    dur=sh[-1][1]+sh[-1][2]; tip=lambda s:L.get(s[0].replace('avanc ',''),('?',''))
    d3=[s for s in sh if tip(s)[0]=='tres' or 'K.mk(' in tip(s)[1] or 'sfn(' in tip(s)[1]]; ti=[s for s in sh if tip(s)[0]=='tit']
    for s in sh:
        t,l=tip(s)
        if t!='tres' and s[2]>.35 and re.search(ORG2D,l) and '2D OK' not in l: E.append(f'òrgan en 2D: «{s[0]}» ({s[2]:.1f} s)')
        if s[2]>4.8: A.append(f'pla llarg: «{s[0]}» {s[2]:.1f} s')
    if len(d3)<3: E.append(f'només {len(d3)} plans en 3D (mínim 3)')
    if tip(sh[0])[0]=='tit': E.append('el primer pla és un bust del Tito')
    p=100*sum(s[2] for s in ti)/dur
    if p>35: A.append(f'el Tito surt el {p:.0f} % del temps (màxim 35)')
    m=dur/len(sh)
    if not 1.6<=m<=2.8: A.append(f'mitjana de {m:.1f} s per pla')
    print(f'{k}: {dur:.0f} s · {len(sh)} plans · {len(d3)} en 3D ({100*sum(s[2] for s in d3)/dur:.0f} %) · Tito {p:.0f} %'); return E,A,signa(src)
def main():
    if len(sys.argv)<3: sys.exit(__doc__)
    d=(RT/sys.argv[1]).resolve(); f=d/'porta.json'; P=json.loads(f.read_text()) if f.exists() else {}; E,A,h=codi(d)
    if sys.argv[2]=='anota': P.update(revisor=sys.argv[3],corregit=sys.argv[4] if len(sys.argv)>4 else '',signatura=h); f.write_text(json.dumps(P,ensure_ascii=False,indent=1)); print('anotat',h); return
    X=P.get('excepcions',{}); E=[e for e in E if not any(k in e for k in X)]
    for k,v in X.items(): print('  excepció:',k,'→',v)
    if not P.get('revisor'): E.append('falta el revisor independent (anota-ho amb «anota»)')
    elif P.get('signatura')!=h: E.append('el codi ha canviat després de la revisió: torna a mirar els plans i anota-ho')
    else:
        b=[float(x) for x in re.findall(r'\d+(?:\.\d+)?',P['revisor'].split('|')[0])]
        if b and min(b)<8: E.append(f'nota {min(b)} per sota de 8')
    for a in A: print('  avís:',a)
    if sys.argv[2]=='final':
        sys.path.insert(0,str(RT)); import protocol; E+=protocol.mesura(str(d/'short.mp4')); s=json.loads((d/'so.json').read_text())
        if float(s.get('efectes_sota_veu',9))<8: E.append('efectes massa forts')
        w=subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,nb_frames','-of','csv=p=0',str(d/'short.mp4')],capture_output=True,text=True).stdout; print('  ',w.split()[0])
    print('\n'.join('✗ '+e for e in E) if E else '✓ passa'); sys.exit(bool(E))
if __name__=='__main__': main()
