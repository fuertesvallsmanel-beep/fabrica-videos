"""Canvia la data d'un Short a esborranys.json.  python3 motor3d/data.py <tanda> <clau> <2027-01-03T18:00:00Z>"""
import json,sys,pathlib
t,k,d=sys.argv[1:4]; p=pathlib.Path(__file__).parent.parent/'videos'/t/'esborranys.json'; J=json.loads(p.read_text())
for s in J['shorts']:
    if s['clau']==k: s['publishAt']=d
p.write_text(json.dumps(J,ensure_ascii=False,indent=1))
