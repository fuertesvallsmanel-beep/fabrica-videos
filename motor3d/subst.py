"""Apunta un Short substituït per la versió 2.  python3 motor3d/subst.py <tanda> <clau> <uploadId> <imageId> <revision> [youtube_v2]"""
import json,sys,pathlib
t,k,u,im,r=sys.argv[1:6]; yt=sys.argv[6] if len(sys.argv)>6 else None; b=pathlib.Path(__file__).parent.parent/'videos'/t
p=b/'v2.json'; J=json.loads(p.read_text()); x=J['shorts'].setdefault(k,{}); x.update(v2_uploadId=u,imageId=im,v2_programat=True,portada=True); x['youtube_v2']=yt or x.get('youtube_v2'); p.write_text(json.dumps(J,ensure_ascii=False,indent=1))
p=b/'esborranys.json'; J=json.loads(p.read_text())
for s in J['shorts']:
    if s['clau']==k: s.update(uploadId=u,revision=r,versio=2)
p.write_text(json.dumps(J,ensure_ascii=False,indent=1))
