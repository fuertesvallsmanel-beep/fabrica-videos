"""Veus dels bessons: el narrador (veus pagades el 25/12, ../007-gemelos/veu) tallat per frases i sense pauses + diàleg nou.
Surt: voice.npy, seq.json (hora de cada frase) i env.json (boques)."""
import numpy as np, subprocess, json, pathlib, scipy.signal as sg
SR=44100; FPS=30; D=pathlib.Path(__file__).parent; V=D.parent/'007-gemelos/veu'; NIV={'N':.13,'E':.125,'T':.125,'O':.125,'M':.115,'J':.13,'K':.12}
lee=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).astype(float)
H=441
def rms(x): n=len(x)//H; return np.sqrt((x[:n*H].reshape(n,H)**2).mean(1))
def talla(x,i0,i1): s=x[max(0,i0*H):i1*H].copy(); s[:220]*=np.linspace(0,1,220); s[-500:]*=np.linspace(1,0,500); return s
RAP=1.06   # el narrador, un 6 % més ràpid (el to no canvia)
def rapid(x): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={RAP}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).astype(float)
def cua(e,b):
    n=b
    while n<min(len(e),b+20) and e[n]>.002: n+=1
    return n
S={}
for i in range(42):
    x=lee(V/f'{i}.mp3'); e=rms(x); on=e>.012; ix=np.flatnonzero(on); parts=[];a=ix[0];c=0
    for k in range(ix[0],ix[-1]+2):
        if k<=ix[-1] and on[k]:
            if c>25: parts.append((a,k-c)); a=k
            c=0
        else: c+=1
    parts.append((a,ix[-1]+1))
    for j,(a,b) in enumerate(parts): S[f'{i}.{j}']=('N',rapid(talla(x,a-4,cua(e,b+7))))
from dialeg import DIA,TROS
d=lee(D/'veu/dialeg2.mp3'); dM=lee(D/'veu/control.mp3'); DESPRES={}
for k,q,_,dp in DIA:   # 60 ms de marge a cada banda, sempre dins del silenci (els silencis fan 80 ms o més)
    a,b=TROS[k]; o=dM if q=='M' else d; S[k]=(q,talla(o,round(a*100)-4,round(b*100)+4)); DESPRES.setdefault(dp,[]).append(k)
# pausa ABANS de cada tros; per defecte .15 dins de la línia, .26 entre línies, .2 al voltant del diàleg
P={'0.4':.3,'18.2':1.95,'control':1.35,'1.0':.3,'3.2':.3,'pizza':.15,'jefe':3.5,'igual':.25,'igual2':.35,'4.0':.45,'agua':.15,'abajo':.25,'5.0':.35,'5.1':.12,'redondo':.28,'8.0':.45,'9.0':.4,'9.2':.3,'lunes':.7,'10.0':.3,'dias':.25,'basta':.2,'11.0':.35,'hueso':.2,'volver':.4,'correr':.35,'12.0':.25,'14.0':.45,'martes':.4,'pared':.15,'cual':.15,'todas':.3,'14.3':.35,'luz':.35,'esto':.2,'nosabe':.3,'18.0':.4,'20.0':.55,'joven':.15,'22.0':.12,'apunto':.3,'22.1':.35,'gravedad':.4,'que':.45,'23.0':2.1,'perfecto':.3,'25.0':.5,'25.1':.45,'yahay':.35,'28.4':.4,'30.0':.35,'hermano':.3,'desgracia':.45,'31.0':.4,'32.0':.4,'32.5':.35,'35.0':.3,'35.1':.4,'36.2':.35,'37.0':.5,'37.1':.4,'pena':.5,'38.0':.45,'lista':.35,'iguales':.3,'casi':.6,'38.3':.45,'39.0':.35,'marte':.35,'ojos':.35,'jubilo':.35,'40.0':.45,'borde':.35,'41.0':.4,'41.5':.25}
FORA={'1.4','2.0','2.1','2.2','2.3','2.4','3.0','3.1','7.0','7.1','7.2','12.3','18.1','28.3'}   # fora: promeses abans de començar, dades que no fan avançar la història
ordre=[]
for k in [k for k in S if k[0].isdigit() and k not in FORA]: ordre.append(k)

def posa(k):
    r=[k]
    for x in DESPRES.get(k,[]): r+=posa(x)
    return r
ordre=[y for k in ordre for y in posa(k)]
CUA=3.3; t=.25; seq=[]; loc=[]
for n,k in enumerate(ordre):
    q,x=S[k]; pr=ordre[n-1] if n else None
    if n: g=P.get(k); t+=max(.2,g) if g is not None else (.3 if q!='N' or S[pr][0]!='N' else .17 if k.split('.')[0]==pr.split('.')[0] else .28)   # mai enganxades: es trepitjaven
    a=np.abs(x); x=x/np.sqrt((x[a>a.max()*.08]**2).mean())*NIV[q]*(.8 if k in('ojos','nosabe') else 1); x=np.tanh(x/.5)*.5
    if q in 'MK': x=sg.sosfilt(sg.butter(2,[330/(SR/2),3600/(SR/2)],'band',output='sos'),x)*1.35   # ràdio: només s'aprima el so
    seq.append({'k':k,'q':q,'t0':round(t,3),'t1':round(t+len(x)/SR,3)}); loc.append((t,q,x)); t+=len(x)/SR-.05
DUR=round((t+CUA)*30)/30; N=int(DUR*FPS)+2; v=np.zeros(int(DUR*SR)+SR); env={k:np.zeros(N) for k in 'NETOMJK'}
for t0,q,x in loc:
    i=int(t0*SR); v[i:i+len(x)]+=x; h=SR//FPS; n=len(x)//h; e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)); e=np.clip(e/np.percentile(e,93),0,1.1); e[e<.09]=0; k0=int(round(t0*FPS)); m=min(n,N-k0); env[q][k0:k0+m]=np.maximum(env[q][k0:k0+m],e[:m])
for e in env.values():
    for j in range(1,N): e[j]=max(e[j],e[j-1]*.62)
np.save(D/'voice.npy',v[:int(DUR*SR)].astype(np.float32)); (D/'env.json').write_text(json.dumps({k:[round(float(x),2) for x in e] for k,e in env.items() if k!='N'})); (D/'seq.json').write_text(json.dumps({'dur':DUR,'seq':seq}))
print(DUR,len(seq)); print(' '.join(f"{s['k']}@{s['t0']:.1f}/{s['t1']-s['t0']:.1f}" for s in seq))
