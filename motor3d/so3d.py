"""Efectes de so sintetitzats i mescla dels Shorts 3D. Tipus: vegeu KIND. Veu > efectes > música."""
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, subprocess
SR=44100; rng=np.random.default_rng(5)
T=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:rng.standard_normal(int(d*SR))
def bp(x,lo,hi,o=2):
    s=sg.butter(o,[lo/(SR/2),min(.99,hi/(SR/2))],'band',output='sos') if lo else sg.butter(o,hi/(SR/2),'low',output='sos'); return sg.sosfilt(s,x)
def sw(f0,f1,d,g=1,dec=0):
    t=T(d); f=np.geomspace(f0,f1,len(t)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)*g
def fade(x,a=.01,b=.05):
    a,b=int(a*SR),int(b*SR); x=x.copy(); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
def add(*p):
    n=max(int(o*SR)+len(x) for o,x in p); y=np.zeros(n)
    for o,x in p: i=int(o*SR); y[i:i+len(x)]+=x
    return y
def fsweep(x,f0,f1,q=1.2,n=24):  # soroll amb filtre que es mou
    y=np.zeros(len(x)); L=len(x)//n
    for k in range(n):
        f=f0*(f1/f0)**(k/(n-1)); w=np.zeros(len(x)); a=max(0,(k-1)*L); b=min(len(x),(k+2)*L); w[a:b]=np.hanning(b-a); y+=bp(x,f/q,f*q)*w
    return y
def drip(): return fade(sw(480,1500,.07,.7)*np.exp(-T(.07)*18),.002,.02)
def squish(d=.4): return fade(bp(nz(d),120,1400)*np.abs(np.sin(2*np.pi*9*T(d)+.5))**2*np.exp(-T(d)*4)+sw(170,75,d,.5,5),.01,.08)
def heartb(): return add((0,sw(68,42,.16,.9,16)),(.2,sw(80,50,.13,.6,20)))
def boom(): return fade(add((0,sw(120,32,.9,1,4.5)),(0,bp(nz(.5),0,600)*np.exp(-T(.5)*9)*.9)),.002,.2)
def bell(f,d=.7): return sum(np.sin(2*np.pi*f*k*T(d))*np.exp(-T(d)*(5+3*k))/k for k in (1,2,3.01,4.2))*.4
KIND={
 'mosq':lambda:fade(sg.sawtooth(2*np.pi*np.cumsum(560+60*np.sin(2*np.pi*1.1*T(1.6))+12*np.sin(2*np.pi*23*T(1.6)))/SR)*(.55+.45*np.sin(2*np.pi*.8*T(1.6)))*.4,.1,.3),
 'cut':lambda:fade(bp(nz(.13),700,6000)*np.exp(-T(.13)*26)*.45+sw(150,70,.13,.4,18),.002,.03),
 'zoom':lambda:fade(fsweep(nz(.5),250,4200)*np.sin(np.linspace(0,np.pi,int(.5*SR)))**1.5*1.4,.02,.08),
 'whoosh':lambda:fade(fsweep(nz(.42),2800,350)*np.sin(np.linspace(0,np.pi,int(.42*SR)))**2*1.4,.02,.08),
 'pop':lambda:fade(sw(330,900,.08,.8)*np.exp(-T(.08)*20),.002,.02),'drip':drip,'drips':lambda:add(*[(k*.21+rng.random()*.06,drip()*(.6+.4*rng.random())) for k in range(7)]),
 'squish':squish,'stretch':lambda:fade(sg.sawtooth(2*np.pi*np.cumsum(np.geomspace(70,190,int(1.1*SR))*(1+.05*np.sin(2*np.pi*17*T(1.1))))/SR)*bp(nz(1.1),0,40)*.0+bp(sg.sawtooth(2*np.pi*np.cumsum(np.geomspace(80,230,int(1.1*SR))*(1+.06*np.sin(2*np.pi*13*T(1.1))))/SR),200,1500)*.35*np.sin(np.linspace(0,np.pi,int(1.1*SR))),.05,.15),
 'boom':boom,'thud':lambda:fade(sw(110,45,.3,1,11)+bp(nz(.3),0,900)*np.exp(-T(.3)*25)*.6,.002,.05),
 'heart':lambda:add((0,heartb()),(.85,heartb()),(1.7,heartb())),
 'siren':lambda:fade(np.sin(2*np.pi*np.cumsum(700+260*np.sin(2*np.pi*1.5*T(1.9)))/SR)*.4,.05,.3),
 'ding':lambda:add((0,bell(1175)),(.11,bell(1568))),'buzz':lambda:add(*[(o,fade(bp(np.sign(np.sin(2*np.pi*155*T(.2))),80,900)*.5,.01,.03)) for o in (0,.28)]),
 'no':lambda:add((0,fade(sw(300,290,.12,.5),.01,.03)),(.15,fade(sw(210,200,.2,.5),.01,.05))),
 'zap':lambda:fade(bp(np.sign(np.sin(2*np.pi*np.cumsum(np.geomspace(2200,300,int(.35*SR)))/SR))*(.6+.4*np.sign(nz(.35))),300,7000)*np.exp(-T(.35)*7)*.55,.002,.05),
 'signal':lambda:add(*[(k*.09,fade(sw(700+k*110,900+k*110,.06,.4),.005,.02)) for k in range(8)]),
 'splash':lambda:fade(fsweep(nz(.9),3000,500,1.8)*np.exp(-T(.9)*4.5)*1.6,.005,.2),'pour':lambda:fade((bp(nz(1.8),500,3200)*.35+sum(np.roll(np.pad(drip()*.3,(0,int(1.8*SR)-len(drip()))),int(o*SR)) for o in rng.random(16)*1.5)),.08,.3),
 'leak':lambda:fade(bp(nz(1.5),1800,7000)*.35*(1+.2*np.sin(2*np.pi*7*T(1.5))),.05,.5),
 'knock':lambda:add(*[(k*.16,fade(sw(210,150,.09,.9,40)+bp(nz(.09),200,1800)*np.exp(-T(.09)*60)*.7,.001,.02)) for k in range(4)]),
 'wind':lambda:fade((fsweep(nz(3.2),400,900,2.2,30)+fsweep(nz(3.2),1200,500,1.8,30)*.5)*.9,.25,.7),'fall':lambda:fade(sw(1500,260,1.5,.3),.03,.25),
 'freeze':lambda:fade(sum(np.sin(2*np.pi*f*T(1.1))*np.exp(-T(1.1)*3.5) for f in (2093,2637,3136,4186))*.14+bp(nz(1.1),5000,12000)*np.exp(-T(1.1)*6)*.3,.01,.3),
 'tick':lambda:fade(bp(nz(.03),2000,6000)*np.exp(-T(.03)*160),.001,.01),'ticks':lambda:add(*[(k*.13,KIND['tick']()) for k in range(9)]),
 'crack':lambda:add(*[(k*.05*rng.random()*2,bp(nz(.05),1200,8000)*np.exp(-T(.05)*80)*.8) for k in range(6)]),
 'jungle':lambda:fade(bp(nz(3),0,500)*.12+sum(np.sin(2*np.pi*f*T(3)+3*np.sin(2*np.pi*11*T(3)))*(((T(3)+o)%p)<.22)*.09 for f,p,o in ((3100,.9,.1),(2450,1.3,.6),(4100,1.7,.3))),.4,.6),
 'plane':lambda:fade(bp(nz(3),60,420)*.55+np.sin(2*np.pi*118*T(3))*.05,.2,.6),'bad':lambda:fade(sw(196,98,.7,.5)+sw(208,103,.7,.4),.01,.25),'good':lambda:add((0,bell(784,.5)),(.1,bell(988,.5)),(.2,bell(1318,.8))),
 'bubble':lambda:add(*[(k*.1+rng.random()*.05,fade(sw(260+240*rng.random(),700+300*rng.random(),.06,.35),.004,.02)) for k in range(9)]),
 'riser':lambda:fade(fsweep(nz(1.3),200,5000)*np.linspace(0,1,int(1.3*SR))**2*1.3+sw(110,880,1.3,.12)*np.linspace(0,1,int(1.3*SR)),.02,.03),
}
def lv(x): y=x[np.abs(x)>.01]; return 20*np.log10(np.sqrt((y**2).mean())) if len(y) else -99
def mix(ROOT,d,J,info,dur):
    v=np.load(d/'voice.npy').astype(float); n=len(v); s=np.zeros(n+4*SR)
    for k,t,g in info['sfx']:
        x=KIND[k](); x=x/np.abs(x).max()*g; i=max(0,int(t*SR)); x=x[:len(s)-i]; s[i:i+len(x)]+=x
    s=s[:n]; act=sg.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.25*SR))/int(.25*SR),'same'); duck=1-.45*np.clip(act*2,0,1); s*=duck
    vl=lv(v); s*=10**((vl-J.get('sfx_db',11)-lv(s))/20); pk=np.percentile(np.abs(v),99.9)*10**(-5/20); s=np.tanh(s/pk)*pk
    m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(J.get('mus_ini',0)),'-i',str(ROOT/J['musica']),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    m=np.tile(m,int(np.ceil(n/len(m))))[:n]; m*=10**((vl-J.get('mus_db',16)-lv(m))/20)*(1.25-.45*np.clip(act*2,0,1)); f=int(.06*SR); m[:f]*=np.linspace(0,1,f); m[-f:]*=np.linspace(1,0,f)
    for q0,q1 in info.get('mut',[]):   # silencis volguts: la música s'atura de cop i torna de cop
        i0,i1,w=int(q0*SR),int(q1*SR),int(.05*SR); e=np.ones(n); e[i0:i1]=0; e[max(0,i0-w):i0]=np.linspace(1,0,i0-max(0,i0-w)); e[i1:i1+w]=np.linspace(0,1,len(e[i1:i1+w])); m=m*e
    y=v+s+m; y*=.9/max(1e-6,np.abs(y).max()) if np.abs(y).max()>.9 else 1; w=d/'mix.wav'; wf.write(w,SR,(np.stack([y,y],1)*32767).astype(np.int16))
    o=d/'mix_n.wav'; subprocess.run(['ffmpeg','-y','-v','error','-i',str(w),'-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar',str(SR),str(o)],check=True)
    return o,{'veu_db':round(vl,1),'efectes_sota_veu':round(vl-lv(s),1),'musica_sota_veu':round(vl-lv(m),1)}
