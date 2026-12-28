"""So de la prova: veus (voice.npy) + efectes sintetitzats + música que calla quan toca."""
import sys,pathlib,subprocess,json,numpy as np,scipy.signal as sg,scipy.io.wavfile as wf
D=pathlib.Path(__file__).resolve().parent; RT=D.parents[2]; sys.path.insert(0,str(RT/'motor3d')); import so3d as Q
SR=Q.SR; nz,T,bp,sw,fade,add,K=Q.nz,Q.T,Q.bp,Q.sw,Q.fade,Q.add,Q.KIND; rng=np.random.default_rng(11)
v=np.load(D/'voice.npy').astype(float); n=len(v); fx=np.zeros(n+6*SR); am=np.zeros(n+6*SR)
def p(t,x,g=1,b=None):
    b=fx if b is None else b; x=x/np.abs(x).max()*g; i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x)]+=x
def soroll_lent(d,f): k=int(d*f)+3; return np.interp(np.arange(int(d*SR))/SR*f,np.arange(k),rng.standard_normal(k))
def raig(d): x=bp(nz(d),900,6500)*(.7+.3*soroll_lent(d,14))+bp(nz(d),200,700)*.9*(.7+.4*soroll_lent(d,9)); return fade(x,.05,.12)
def fregit(d): x=bp(nz(d),3000,9000)*.35; c=np.zeros(int(d*SR)); 
def espurna(d,r=60):
    x=np.zeros(int(d*SR)+2000)
    for _ in range(int(d*r)): i=rng.integers(0,int(d*SR)); m=int(SR*(.002+.006*rng.random())); x[i:i+m]+=rng.standard_normal(m)*np.exp(-np.arange(m)/m*5)*rng.random()
    return fade(bp(x,1800,9500)[:int(d*SR)],.03,.15)
def budells(d,f0=58,s=1):   # rugit d'estómac: to greu que rellisca + bombolles
    t=T(d); f=f0*(1+.35*np.interp(t,np.linspace(0,d,9),rng.random(9)-.5)); ph=2*np.pi*np.cumsum(f)/SR; am_=np.clip(.45+.55*np.interp(t,np.linspace(0,d,int(d*11)+2),rng.random(int(d*11)+2)),0,1)**1.6; x=(np.sin(ph)+.6*np.sin(2*ph+.4)+.45*np.sin(3*ph)+.3*np.sin(4.02*ph))*am_+bp(nz(d),60,240)*1.6*am_; return fade(x,.15,.35)
def boing(d=.8): t=T(d); return fade(np.sin(2*np.pi*np.cumsum(150+210*np.abs(np.sin(2*np.pi*8.5*t))*np.exp(-t*2.5))/SR)*np.exp(-t*4.5),.003,.1)
def clac(): return add((0,fade(bp(nz(.05),1500,7000)*np.exp(-T(.05)*90),.001,.01)),(.0,fade(sw(420,180,.09,.9,40),.001,.02)),(.07,fade(bp(nz(.04),900,4000)*np.exp(-T(.04)*110)*.6,.001,.01)))
def cinta(d=.32): return fade(np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(60,150,int(d*SR)))/SR))*bp(nz(d),2000,8000)*.8+bp(nz(d),2500,7000)*.4,.01,.03)
def pas(): return fade(bp(nz(.07),120,900)*np.exp(-T(.07)*55)+sw(130,60,.07,.7,30),.001,.02)
def salt(f): return fade(sw(f,f*1.7,.07,.7,22),.002,.02)
def tro(d): return fade(bp(nz(d),22,110,3)*(1+.5*soroll_lent(d,6))+.35*bp(nz(d),110,420)*(1+.6*soroll_lent(d,11)),.35,.5)
def onada(d): t=np.linspace(0,1,int(d*SR)); return bp(nz(d),90,1400)*(.15+.85*t**1.7)+bp(nz(d),1400,7000)*.5*t**2.4
def esglai(): return add((0,Q.boom()),(0,fade(bp(nz(1.4),300,3500)*np.exp(-T(1.4)*3)*.5,.003,.4)))
# ambient: dins = goteig + bombolles + aire humit
for a,b in ((6.4,58.95),(60.35,66)):
    d=b-a; p(a,fade(bp(nz(d),70,320)*(1+.3*soroll_lent(d,.7)),.4,.05),.05,am)
    t=a+.3
    while t<b-.3: p(t,K['drip'](),.05+.05*rng.random(),am); t+=.5+1.4*rng.random()
    t=a+.6
    while t<b-1: p(t,K['bubble'](),.045+.03*rng.random(),am); t+=1.6+2.2*rng.random()
# 1 oficina
for k in range(5): p(.12+k*.17,K['squish'](.12),.12)
p(.12,fade(sw(180,420,.8,.5),.1,.05),.12); p(.98,K['pop'](),.7); p(.985,fade(bp(nz(.09),800,7000)*np.exp(-T(.09)*40),.001,.02),.5); p(1.0,fade(sw(430,950,.34,.4),.01,.05),.16); p(1.36,fade(sw(950,360,.36,.4),.01,.03),.16); p(1.76,add((0,fade(sw(260,110,.13,.9,10),.004,.03)),(.09,fade(sw(140,310,.09,.6,14),.004,.03))),.95); p(2.62,K['whoosh'](),.2)
# 2 esòfag
p(3.35,K['zoom'](),.5); p(3.6,fade(Q.fsweep(nz(2.9),500,1500,1.6,30),.2,.3),.42); [p(3.9+k*.62,K['squish'](.35),.3) for k in range(4)]
# 3 cau
p(7.62,fade(sw(1250,240,.5,.4),.02,.04),.3); p(8.12,K['thud'](),.9); p(8.13,K['squish'](.4),.5); p(8.54,K['thud'](),.35); p(8.8,K['squish'](.2),.2)
p(6.9,fade(bp(nz(.9),150,900)*np.sin(np.linspace(0,np.pi,int(.9*SR)))**2,.05,.1),.1); p(10.78,K['whoosh'](),.35); p(11.05,pas(),.4)
# 4 ulleres i pistola
p(11.42,clac(),.8); p(12.5,K['whoosh'](),.4); p(12.63,clac(),.6); p(12.7,K['stretch'](),.2)
# 5 cargol
p(14.45,raig(2.7),.4); p(14.9,espurna(2.6,90),.35); p(17.1,K['drip'](),.3); p(17.05,fade(sw(900,300,.25,.4),.01,.08),.18)
# 6 dutxa
p(18.0,raig(4.1),.36); p(18.3,espurna(3.6,70),.25); [p(18.4+k*.29,fade(bp(nz(.13),900,3200)*np.sin(np.linspace(0,np.pi,int(.13*SR))),.01,.02),.13) for k in range(11)]; [p(18.2+k*.13,salt(500+60*k),.14) for k in range(7)]; [p(19.4+k*.11,K['pop'](),.13) for k in range(7)]
p(21.5,fade(bp(nz(1.1),400,5000)*np.linspace(.2,1,int(1.1*SR)),.1,.3),.35); p(22.2,espurna(1.6,120),.16); [p(t,K['drip'](),.35) for t in (22.95,23.05+.0,24.42,24.7)]
# 7 aixeca ulleres
p(25.0,clac(),.4); p(27.36,boing(.6),.45)
p(28.2,K['whoosh'](),.4); p(28.25,fade(bp(nz(.75),60,300)*(1+.6*np.sign(np.sin(2*np.pi*21*T(.75)))),.02,.1),.45); p(28.86,fade((np.sin(2*np.pi*np.cumsum(np.linspace(1250,860,int(.32*SR)))/SR)+.6*np.sin(2*np.pi*np.cumsum(np.linspace(1880,1270,int(.32*SR)))/SR))*(.6+.4*soroll_lent(.32,60)),.01,.09),.3); p(29.12,salt(420),.2); p(29.46,add((0,fade(np.sin(2*np.pi*1760*T(.35))*np.exp(-T(.35)*11),.002,.05)),(.05,fade(np.sin(2*np.pi*2637*T(.35))*np.exp(-T(.35)*11),.002,.05))),.25)
# 8 fora
p(30.6,K['whoosh'](),.45); p(31.45,K['zoom'](),.55); p(32.0,Q.boom(),.4); [(p(31.97+k*.25,salt(300+60*k),.22),p(32.2+k*.25,K['squish'](.2),.3),p(32.2+k*.25,K['thud'](),.28)) for k in range(3)]; p(32.72,K['thud'](),.4); p(33.14,clac(),.32); p(33.05,K['whoosh'](),.2)
p(34.85,cinta(),.45); p(36.34,K['whoosh'](),.35); p(37.15,K['zoom'](),.35); p(37.27,K['pop'](),.45); p(37.77,add((0,K['pop']()),(.05,K['pop']()*.6)),.5); p(38.76,clac(),.35); p(38.96,K['whoosh'](),.25)
# 9 cua
p(40.36,raig(1.38),.75); p(40.4,K['whoosh'](),.4); p(40.98,K['thud'](),.8); p(40.98,K['squish'](.5),.7); p(41.05,K['stretch'](),.4); [p(41.1+k*.13,fade(bp(nz(.12),300,1400)*np.hanning(int(.12*SR)),.01,.02),.2) for k in range(5)]
p(41.78,boing(.9),.85); p(41.82,K['whoosh'](),.5); p(42.34,K['thud'](),.3)
p(42.45,K['stretch'](),.3); [p(42.42+i*.235+k*.333,salt(560+40*i),.2) for i in range(11) for k in range(3) if 42.42+i*.235+k*.333<45.1]; [p(42.42+i*.235+.92,K['pop'](),.2) for i in range(8)]; p(45.05,K['squish'](.2),.3)
p(45.5,K['thud'](),.45); p(45.5,K['squish'](.35),.5); p(47.53,add((0,K['pop']()),(.04,boing(.5)*.4)),.42)
p(48.75,K['zoom'](),.2); p(50.5,clac(),.7)
# 10 hores: tic-tac
[p(51.1+k*.24,K['tick'](),.35 if k%2 else .5) for k in range(16)]; [p(51.05+k*.48,fade(bp(nz(.06),600,4000)*np.exp(-T(.06)*40),.001,.02),.14) for k in range(8)]
# 11 soroll
p(54.95,budells(1.75,54),1.0); p(54.95,tro(4.0),.6); [p(55.1+k*.37,fade(np.sin(2*np.pi*120*T(.07))*np.sign(np.sin(2*np.pi*60*T(.07))),.005,.02),.12) for k in range(8)]
p(56.6,tro(2.4),.35); [p(56.7+k*.45,Q.heartb(),.35) for k in range(5)]
p(58.98,budells(1.25,74),.95)
p(60.35,tro(3.2),.5); [p(60.45+k*.4,Q.heartb(),.4) for k in range(7)]; p(61.0,K['stretch'](),.35); p(62.38,add((0,fade(sw(500,1300,.12,.5),.005,.03))),.25)
[p(t_,K['thud'](),.45) for t_ in (63.55,64.2,64.95,65.4)]; p(63.0,onada(3.05),1.0); p(63.0,tro(3.05),.9); [p(63.05+k*.092,pas(),.2) for k in range(32)]; p(62.95,K['zoom'](),.4); p(64.72,K['zoom'](),.4); p(65.72,fade(bp(nz(.4),200,6000)*np.linspace(.2,1,int(.4*SR)),.03,.02),.8); [p(t,K['tick'](),.5) for t in (63.7,64.6,65.2)]
fx[int(66.05*SR):]=0; am[int(66.05*SR):]=0; p(66.17,esglai(),1.0)
fx=fx[:n]; am=am[:n]; act=sg.fftconvolve((np.abs(v)>.012).astype(float),np.ones(int(.2*SR))/int(.2*SR),'same'); du=np.clip(act*2,0,1)
# música
def mus(f,ini,d): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ini),'-t',str(d),'-i',str(RT/'marca'/f),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).astype(float); return x/np.sqrt((x**2).mean())
m=np.zeros(n)
def posa(f,ini,a,b,g,e=.04,s=.05): x=fade(mus(f,ini,b-a),e,s)*g; i=int(a*SR); x=x[:n-i]; m[i:i+len(x)]+=x
posa('musica_fondo_v2.mp3',8,0,21.98,1); posa('musica_fondo_v2.mp3',31,24.95,54.93,1); posa('musica_shorts_epica.mp3',0,56.55,66.05,1.15,.4,.03)
vl=np.sqrt((v[np.abs(v)>.01]**2).mean()); m*=vl*10**(-17.5/20)*(1.3-.45*du); fx*=vl*3.0*10**(-3.5/20)*(1-.42*du); am*=vl*3.0*10**(-4/20)*(1-.3*du)
y=np.tanh((v+fx+m+am)/.75)*.75; y*=.9/np.abs(y).max(); wf.write(D/'mix.wav',SR,(np.stack([y,y],1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-y','-v','error','-i',str(D/'mix.wav'),'-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar',str(SR),str(D/'mix_n.wav')],check=True)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); print('so',{'veu':db(v[np.abs(v)>.01]),'efectes':db(fx),'musica':db(m)})
for i,(a,b) in enumerate(((14.1,17.2),(18,21.1),(54.97,56.1),(63.2,65.9))): print(' veu/fons',a,round(db(v[int(a*SR):int(b*SR)])-db((fx+m+am)[int(a*SR):int(b*SR)]),1),'dB')
