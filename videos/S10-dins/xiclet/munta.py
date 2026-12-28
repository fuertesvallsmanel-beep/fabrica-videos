"""Col·loca les veus al temps (munta.py): voice.npy + tl.json + env.json (boca de cada personatge a 30 fps)."""
import numpy as np, json, pathlib, scipy.signal as sg
SR=44100; FPS=30; D=pathlib.Path(__file__).parent; Z=np.load(D/'veu/seg.npz'); I=json.loads((D/'seg.json').read_text()); DUR=67.6
# línia: segon on comença
T={0:1.2,1:5.55,2:9.15,3:11.3,4:14.1,5:18.0,6:23.3,7:25.0,8:27.3,9:30.15,10:33.1,11:34.9,12:36.4,13:40.5,14:45.5,15:48.9,16:51.2,17:56.7,18:59.1,19:60.6,20:61.9,21:63.2}
NIV={'N':.13,'A':.12,'C':.12,'P':.135}; GN={17:.75,19:.85,2:.8}   # xiuxiueigs una mica per sota
rng=np.random.default_rng(3)
def cova(x,seg,hum):   # reverberació curta d'espai humit
    n=int(seg*SR); h=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*(6.2/seg)); h=sg.sosfilt(sg.butter(2,[260/(SR/2),3600/(SR/2)],'band',output='sos'),h); h/=np.sqrt((h**2).sum()); w=sg.fftconvolve(np.pad(x,(0,n)),h)[:len(x)+n]; pre=int(.018*SR); w=np.pad(w,(pre,0))[:len(w)]; y=np.pad(x,(0,n)); return y+w*hum
v=np.zeros(int(DUR*SR)+2*SR); N=int(DUR*FPS)+2; env={k:np.zeros(N) for k in 'NACP'}; wid={k:np.zeros(N) for k in 'NACP'}; lines=[]
for r in I:
    i,q=r['i'],r['qui']; x=Z[str(i)].astype(float); a=np.abs(x); x=x/np.sqrt((x[a>a.max()*.08]**2).mean())*NIV[q]*GN.get(i,1)
    x=np.tanh(x/.5)*.5
    if q=='P': x=x+.5*sg.sosfilt(sg.butter(2,230/(SR/2),'low',output='sos'),x)   # més cos, sense tocar el to
    h=SR//FPS; n=len(x)//h; fr=x[:n*h].reshape(n,h); e=np.sqrt((fr**2).mean(1)); sp=np.abs(np.fft.rfft(fr*np.hanning(h),axis=1)); fq=np.fft.rfftfreq(h,1/SR); ce=(sp*fq).sum(1)/(sp.sum(1)+1e-9)
    e=np.clip(e/np.percentile(e,93),0,1.1); e[e<.09]=0; k0=int(round(T[i]*FPS)); m=min(n,N-k0); env[q][k0:k0+m]=np.maximum(env[q][k0:k0+m],e[:m]); wid[q][k0:k0+m]=np.clip((ce[:m]-700)/2600,0,1)
    y=x if q=='N' else cova(x,.62 if q!='P' else .95,.3 if q!='P' else .42); s0=int(T[i]*SR); y=y[:len(v)-s0]; v[s0:s0+len(y)]+=y; lines.append([i,q,T[i],round(T[i]+r['dur'],2)])
for a,b in zip(lines,lines[1:]): assert b[2]>a[3]-.15,(a,b)
for k in env:   # la boca s'obre de pressa i es tanca una mica més a poc a poc
    e=env[k]; o=e.copy()
    for j in range(1,N): o[j]=e[j] if e[j]>o[j-1] else max(e[j],o[j-1]*.62)
    env[k]=o; wid[k]=np.convolve(wid[k],[.25,.5,.25],'same')
np.save(D/'voice.npy',v[:int(DUR*SR)].astype(np.float32))
(D/'env.json').write_text(json.dumps({'e':{k:[round(float(x),2) for x in env[k]] for k in env},'w':{k:[round(float(x),2) for x in wid[k]] for k in wid},'T':T}))
(D/'tl.json').write_text(json.dumps({'dur':DUR,'lines':[{'text':'x','qui':'N','t0':0,'words':[{'w':'x','t':0,'t1':.05}]}],'tito':[]}))
(D/'short.json').write_text(json.dumps({'key':'dins_xiclet','w':1920,'h':1080,'lines':['x'],'scale':1})); print('ok',lines[-1])
