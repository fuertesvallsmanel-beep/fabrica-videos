"""Refà només uns plans d'un Short (mateixa veu i durada) i els empalma amb el silent.mp4 que ja hi ha. refa.py <dir> "nom,nom" · o «git»: els que han canviat respecte de HEAD"""
import sys,os,json,re,subprocess,pathlib,shutil; sys.path.insert(0,str(pathlib.Path(__file__).parent)); import render3d as r
from multiprocessing import Pool
from obre import run,nf
def fes(a,noms):
    d=(r.ROOT/a).resolve(); k=d.name
    if os.environ.get('PORTA')!='prova' and subprocess.run([sys.executable,str(r.ROOT/'porta_short.py'),a,'plans']).returncode: sys.exit('porta no passada: no es renderitza')
    J=r.prep(d); I=json.loads((d/'info.json').read_text())['shots']; T=json.loads((d/'tl.json').read_text()); N=int(round(T['dur']*r.FPS)); ve=pathlib.Path('/tmp/vell'); ve.mkdir(exist_ok=True); sv=ve/f'{k}_ant.mp4'; shutil.copy2(d/'silent.mp4',sv); shutil.copy2(d/'short.mp4',ve/f'{k}_short.mp4'); assert nf(sv)==N,(nf(sv),N)
    src=(r.ROOT/f'motor3d/shorts/{J["key"]}.js').read_text(); lin=lambda t:{m[2]:m[0] for m in re.finditer(r"^\s*(?:shots?0?\[0\] = )?(\w+)\(\d+, ?(?:null|'[^']*'), ?'([^']+)'.*$",t,re.M)}; L=lin(src)
    if noms=='git': o=lin(subprocess.run(['git','show',f'HEAD:motor3d/shorts/{J["key"]}.js'],capture_output=True,text=True,cwd=r.ROOT).stdout); R={n for n in L if o.get(n)!=L[n]}; gi=subprocess.run(['git','show',f'HEAD:{a}/info.json'],capture_output=True,text=True,cwd=r.ROOT).stdout; O={x[0]:x for x in json.loads(gi)['shots']} if gi else {}; R|={x[0].replace('avanc ','') for x in I if 'avanc' in x[0] or x[0]=='bucle' or x[0] not in O or abs(O[x[0]][1]-x[1])>.034 or abs(O[x[0]][2]-x[2])>.034}  # també els que s'han mogut, els nous i els clonats
    else: R=set(noms.split(','))
    bd=[0]+[int(round(x[1]*r.FPS)) for x in I[1:]]+[N]; fer=[s[0].replace('avanc ','') in R for s in I]
    for i in range(1,len(I)):
        if fer[i-1] and re.search(r"\btr: ",L.get(I[i][0],'')): fer[i]=True
    t=pathlib.Path('/tmp/refa')/k; shutil.rmtree(t,ignore_errors=True); t.mkdir(parents=True); seg=[]; jobs=[]; i=0
    while i<len(I):
        j=i
        if fer[i]: jobs.append((bd[i],bd[i+1],I[i][0],t/f'{i:02d}.mp4')); seg.append(t/f'{i:02d}.mp4'); i+=1; continue
        while j<len(I) and not fer[j]: j+=1
        o=t/f'{i:02d}.mp4'; run('ffmpeg','-y','-v','error','-i',str(sv),'-vf',f'trim=start_frame={bd[i]}:end_frame={bd[j]},setpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-r',str(r.FPS),str(o)); seg.append(o); i=j
    w=[[],[]]; ld=[0,0]
    for q in sorted(jobs,key=lambda q:q[0]-q[1]): m=ld.index(min(ld)); w[m].append(q); ld[m]+=q[1]-q[0]
    print(k,'plans a fer',[q[2] for q in jobs],sum(ld),'fotogrames',flush=True)
    with Pool(2) as P: P.map(r.chunk,[(d,J['key'],J.get('scale',.75),x) for x in w if x],chunksize=1)
    (t/'l.txt').write_text(''.join(f"file '{s}'\n" for s in seg)); run('ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(t/'l.txt'),'-c','copy',str(t/'silent.mp4')); assert nf(t/'silent.mp4')==N,(nf(t/'silent.mp4'),N); shutil.copy2(t/'silent.mp4',d/'silent.mp4')
    from so3d import mix; wav,rep=mix(r.ROOT,d,J,{'shots':I,**{q:v for q,v in json.loads((d/'info.json').read_text()).items() if q!='shots'}},T['dur']); (d/'so.json').write_text(json.dumps(rep))
    run('ffmpeg','-y','-v','error','-i',str(d/'silent.mp4'),'-i',str(wav),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',str(d/'short.mp4')); r.segella(d); print(k,'fet',(d/'short.mp4').stat().st_size//10**6,'MB',flush=True)
if __name__=='__main__': fes(sys.argv[1],sys.argv[2])
