"""Baixa les línies d'una veu de vidIQ i fa short.json.  python3 motor3d/baixa_veu.py <tanda> <clau> url0 url1 …"""
import sys,json,subprocess,pathlib
R=pathlib.Path(__file__).parent.parent; t,k,*u=sys.argv[1:]; d=R/'videos'/t/k; (d/'veu').mkdir(parents=True,exist_ok=True)
for i,x in enumerate(u):
    x=x if x.startswith('http') else f'https://assets.vidiq.com/voiceovers/5d59e20a-d1d6-4fd9-aa8f-d2a57ec246d9/{x}.mp3'
    subprocess.run(['curl','-sfL','-o',str(d/f'veu/{i}.mp3'),x],check=True)
sys.path.insert(0,str(R/'videos'/t)); import guions as g; assert len(g.VEU(k))==len(u)
C=g.CFG[k]; (d/'short.json').write_text(json.dumps({'key':k,'lines':g.VEU(k),'pre':[],'scale':1,'tito':{},**C},ensure_ascii=False,indent=1)); print(k,'ok')
