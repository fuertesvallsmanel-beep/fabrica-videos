"""Apunta la versió nova d'un Short ja programat (Tito corregit).  python3 motor3d/apunta.py <tanda> <clau> <uploadId> <imageId> <revision>"""
import json,sys,pathlib
t,k,u,im,r=sys.argv[1:6]; p=pathlib.Path(__file__).parent.parent/'videos'/t/'esborranys.json'; J=json.loads(p.read_text())
for s in J['shorts']:
    if s['clau']==k: s.update(uploadId=u,imageId=im,revision=r,tito='corregit')
p.write_text(json.dumps(J,ensure_ascii=False,indent=1))
