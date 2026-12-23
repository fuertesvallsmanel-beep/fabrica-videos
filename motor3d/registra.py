"""Apunta un Short programat.  python3 motor3d/registra.py <tanda> <clau> <uploadId> <postId> <revision> <publishAt>"""
import json,sys,pathlib
t,k,u,po,r,a=sys.argv[1:7]; p=pathlib.Path(__file__).parent.parent/'videos'/t/'esborranys.json'; J=json.loads(p.read_text()) if p.exists() else {'shorts':[]}
J['shorts']=[x for x in J['shorts'] if x['clau']!=k]+[dict(clau=k,uploadId=u,postId=po,revision=r,publishAt=a,estat='programat')]; J['shorts'].sort(key=lambda x:x['publishAt']); p.write_text(json.dumps(J,indent=1,ensure_ascii=False))
