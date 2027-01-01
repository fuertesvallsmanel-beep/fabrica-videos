"""Talla els tres diàlegs (veu/d1-3.mp3) per frases i les col·loca amb pauses de comèdia. Surt voice.npy, seq.json (hora de cada frase, clau «escena.frase») i env.json (boques).
Comprovat amb transcribe_media (1/01): aquest cop els startSeconds de vidIQ coincideixen; tot i així es talla sempre dins del silenci."""
import numpy as np, subprocess, json, pathlib, scipy.signal as sg
from guio import ESC
SR=44100; FPS=30; H=441; D=pathlib.Path(__file__).parent
INI=[[0,5.313,8.349,9.563,10.587,12.664,14.09,15.878,16.729,17.435,18.296,18.885,19.71,20.489,21.907,22.685,25.252,25.923,27.041,32.58,34.967,36.295,37.656,41.373,44.743,46.535,47.427,48.499,50.139,51.267,99],
[0,3.267,5.428,11.776,13.388,14.362,19.772,22.12,26.61,28.059,28.986,29.931,32.441,33.822,36.298,37.706,38.663,40.202,41.905,45.367,48.332,49.819,50.958,99],
[0,6.457,10.754,12.237,13.201,14.761,20.438,23.737,26.269,27.377,29.804,34.279,39.644,41.361,42.184,42.993,44.185,45.571,47.065,52.02,57.527,59.773,61.891,63.601,64.395,65.426,67.216,68.357,69.636,99]]
NIV={'N':.13,'T':.125,'O':.125,'J':.13,'M':.118}
lee=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def parts(x):
    n=len(x)//H; on=np.sqrt((x[:n*H].reshape(n,H)**2).mean(1))>.005; P=[]; a=None; c=0
    for k in range(n):
        if on[k]:
            if a is None: a=k
            elif c>=8: P.append((a,k-c)); a=k
            c=0
        else: c+=1
    P.append((a,n-c)); return P
KEYS=[(f'{i}.{j}',q,t) for i,(_,L) in enumerate(ESC) for j,(q,t) in enumerate(L)]; S={}; n=0
MAXP=.34   # pausa màxima dins d'una frase
for f,I in enumerate(INI):
    x=lee(D/f'veu/d{f+1}.mp3'); P=parts(x)
    for a,b in zip(I,I[1:]):
        k,q,t=KEYS[n]; n+=1; L=[p for p in P if a-.12<=p[0]/100<b-.12]; out=[]
        for m,(u,v) in enumerate(L):
            lim0=P[P.index((u,v))-1][1] if P.index((u,v)) else 0; i0=max(u-4,(u+lim0)//2); nx=P.index((u,v))+1; i1=min(v+9,(v+P[nx][0])//2) if nx<len(P) else v+9
            s=x[max(0,i0*H):i1*H].copy(); s[:180]*=np.linspace(0,1,180); s[-700:]*=np.linspace(1,0,700); out.append(s)
            if m+1<len(L): g=(L[m+1][0]-v)/100; out.append(np.zeros(int(max(0,min(g,MAXP)-.1)*SR)))
        S[k]=(q,np.concatenate(out))
assert n==len(KEYS)
# narrador afegit (Manel, 1/01, 21:24: «costa entendre, no hi ha prou narrador»): veu/d4.mp3, s'insereix abans de la clau sense la «a»
I4=[0,6.353,7.159,9.247,10.059,13.313,14.125,19.718,20.51,25.325,26.103,27.881,28.663,99]
EXT=[('1.0a',0,'Entremos en su estómago. Aquí trabajan dos: el jefe y el nuevo. Ellos deciden qué pasa.'),('3.0a',2,'Traducción: toca vomitar.'),('4.0a',4,'El arroz salió. Parte de la toxina se quedó dentro.'),('4.1a',6,'Hay bacterias que sobreviven a la cocción. Si el arroz pasa horas sin frío, fabrican esa toxina.'),('5.1a',8,'La toxina pasó del intestino a la sangre. Y la sangre la llevó directo al hígado.'),('8.3a',10,'El hígado volvió a funcionar.'),('9.2a',12,'Y en el estómago cambiaron las normas.')]
x=lee(D/'veu/d4.mp3'); P4=parts(x); PARTS={}
for k,i,tx in EXT:
    L=[p for p in P4 if I4[i]-.12<=p[0]/100<I4[i+1]-.12]; out=[]; n_=0; PARTS[k]=[]
    for m,(u,v) in enumerate(L):
        i0=max(u-4,0); s=x[i0*H:(v+8)*H].copy(); s[:180]*=np.linspace(0,1,180); s[-700:]*=np.linspace(1,0,700); PARTS[k].append(round(n_/SR,2)); out.append(s); n_+=len(s)
        if m+1<len(L): g_=int(max(0,min((L[m+1][0]-v)/100,MAXP)-.1)*SR); out.append(np.zeros(g_)); n_+=g_
    S[k]=('N',np.concatenate(out)); KEYS.insert([z[0] for z in KEYS].index(k[:-1]),(k,'N',tx))
P={'0.1':.45,'0.2':.35,'0.3':.3,'1.0a':1.5,'1.0':.35,'1.4':1.5,'1.6':.42,'1.8':.45,'1.9':.4,'1.10':.75,'2.0':1.0,'2.3':.5,'2.4':.75,'2.6':.35,'3.0a':.5,'3.0':.55,'3.1':.35,'3.2':.55,'3.3':1.5,'3.4':.5,'3.5':.8,'3.7':.45,'4.0a':1.3,'4.0':.75,'4.1a':.5,'4.1':.5,'4.4':.4,'5.0':.9,'5.1a':.7,'5.1':2.95,'5.2':2.3,'5.3':.5,'5.4':.4,'5.5':.75,'5.6':2.4,'5.7':.4,'5.8':.7,'5.9':.45,'5.10':.45,'5.11':1.0,'5.12':.5,'6.0':1.3,'6.1':.8,'6.3':.45,'6.4':.55,'7.0':1.2,'7.1':.5,'7.2':.8,'7.3':.55,'7.4':.65,'7.5':.8,'8.0':1.1,'8.1':2.2,'8.2':.9,'8.3a':1.5,'8.3':.65,'9.0':1.1,'9.1':.4,'9.2a':.6,'9.2':.8,'9.6':.35,'9.7':.5,'9.8':1.0,'9.9':.7,'9.10':2.5,'9.11':.3,'10.0':1.0,'10.3':.5,'10.4':.45,'10.5':.55,'10.6':1.3}
t=.35; seq=[]; loc=[]; pr=None
for k,q,tx in KEYS:
    x=S[k][1]
    if pr: t+=P.get(k,.3 if q==pr=='N' else .2)
    a=np.abs(x); x=x/np.sqrt((x[a>a.max()*.08]**2).mean())*NIV[q]; x=np.tanh(x/.5)*.5
    if q=='M': x=sg.sosfilt(sg.butter(2,[280/(SR/2),4200/(SR/2)],'band',output='sos'),x)*1.25
    seq.append({'k':k,'q':q,'t0':round(t,3),'t1':round(t+len(x)/SR-.09,3),'x':tx}); loc.append((t,q,x)); t+=len(x)/SR-.09; pr=q
DUR=round((t+5.8)*30)/30; N=int(DUR*FPS)+2; v=np.zeros(int(DUR*SR)+SR); env={k:np.zeros(N) for k in 'TOJM'}
for t0,q,x in loc:
    i=int(t0*SR); v[i:i+len(x)]+=x
    if q=='N': continue
    h=SR//FPS; m=len(x)//h; e=np.sqrt((x[:m*h].reshape(m,h)**2).mean(1)); e=np.clip(e/np.percentile(e,93),0,1.1); e[e<.09]=0; k0=int(round(t0*FPS)); m=min(m,N-k0); env[q][k0:k0+m]=np.maximum(env[q][k0:k0+m],e[:m])
for e in env.values():
    for j in range(1,N): e[j]=max(e[j],e[j-1]*.55)
np.save(D/'voice.npy',v[:int(DUR*SR)].astype(np.float32)); (D/'env.json').write_text(json.dumps({k:[round(float(x),2) for x in e] for k,e in env.items()})); (D/'seq.json').write_text(json.dumps({'dur':DUR,'seq':seq},ensure_ascii=False))
print(DUR,len(seq)); print(' '.join(f"{s['k']}@{s['t0']:.1f}/{s['t1']-s['t0']:.1f}" for s in seq))
print('trossos narrador nou',PARTS)
