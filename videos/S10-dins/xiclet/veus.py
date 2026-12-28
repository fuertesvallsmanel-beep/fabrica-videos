"""Talla el diàleg en frases i en mesura el to. Desa veu/seg.npz i seg.json"""
import numpy as np, subprocess, json, pathlib
SR=44100; D=pathlib.Path(__file__).parent
Q='N N A A N N C A C A P A P N C A N A N P C N'.split()
T=[(0,4.96),(4.96,2.992),(7.952,2.146),(10.098,2.942),(13.04,3.776),(16.816,3.604),(20.42,1.5),(21.92,2.35),(24.27,2.797),(27.067,1.853),(28.92,1.86),(30.78,1.44),(32.22,3.98),(36.2,4.956),(41.156,3.212),(44.368,1.992),(46.36,5.272),(51.632,2.428),(54.06,1.327),(55.387,1.28),(56.667,1.197),(57.864,3.016)]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(D/'veu/dialeg.mp3'),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
out={}; info=[]
for i,(q,(a,d)) in enumerate(zip(Q,T)):
    s=x[int(a*SR):int((a+d)*SR)]; h=441; n=len(s)//h; e=np.sqrt((s[:n*h].reshape(n,h)**2).mean(1)); th=max(.004,e.max()*.03); ix=np.flatnonzero(e>th); i0=max(0,ix[0]-4); i1=min(n,ix[-1]+9); s=s[i0*h:i1*h].copy()
    f=np.linspace(0,1,300); s[:300]*=f; s[-600:]*=np.linspace(1,0,600)
    # to (autocorrelació)
    P=[]
    for k in range(0,len(s)-2048,1024):
        w=s[k:k+2048]; 
        if np.sqrt((w**2).mean())<e.max()*.25: continue
        w=w-w.mean(); r=np.correlate(w,w,'full')[2047:]; lo,hi=SR//400,SR//65; j=lo+np.argmax(r[lo:hi]); 
        if r[j]>.4*r[0]: P.append(SR/j)
    # silencis interns
    e2=e[i0:i1]; q_=e2<th*1.5; g=[];k=0
    while k<len(q_):
        if q_[k]:
            j=k
            while j<len(q_) and q_[j]: j+=1
            if j-k>=12: g.append((round(k*.01,2),round(j*.01,2)))
            k=j
        else: k+=1
    out[str(i)]=s; info.append({'i':i,'qui':q,'dur':round(len(s)/SR,2),'to':round(float(np.median(P)),0) if P else None,'rms':round(float(np.sqrt((s**2).mean())),3),'gaps':g})
np.savez(D/'veu/seg.npz',**out); (D/'seg.json').write_text(json.dumps(info))
for r in info: print(r)
