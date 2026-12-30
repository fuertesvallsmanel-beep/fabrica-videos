# so dels Shorts S08: python3 so_s08.py <clau> → /tmp/s8/<clau>/mix_n.wav (efectes a videos/S08-estil/<clau>/sfx.json)
import sys,json,pathlib
import numpy as np
R=pathlib.Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'motor3d'))
src=open(pathlib.Path(__file__).parent/'tinta_so.py').read().split("\nSFX=")[0].replace('__file__',repr(str(pathlib.Path(__file__))));exec(src)
k=sys.argv[1];V=R/'videos'/(sys.argv[2] if len(sys.argv)>2 else 'S08-estil')/k;d=pathlib.Path('/tmp/s8')/k;d.mkdir(parents=True,exist_ok=True);D=json.loads((V/'tl.json').read_text())['dur']
np.save(d/'voice.npy',np.load(V/'voice.npy')[:int(round(D*SR))]);X=json.loads((V/'sfx.json').read_text());falta={a[0] for a in X['sfx']}-set(KIND);assert not falta,(falta,sorted(KIND))
o,i=s.mix(R,d,json.loads((V/'short.json').read_text()),{'sfx':X['sfx'],'mut':X.get('mut',[])},D);print(o,i)
