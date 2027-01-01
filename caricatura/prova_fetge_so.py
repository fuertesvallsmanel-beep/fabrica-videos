"""So de la prova d'actuació del fetge (16 s): efectes sintetitzats + música pròpia. Sense veu."""
import sys,pathlib,subprocess,numpy as np,scipy.io.wavfile as wf
RT=pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0,str(RT/'motor3d')); import so3d as Q
SR=Q.SR; nz,T,bp,sw,fade=Q.nz,Q.T,Q.bp,Q.sw,Q.fade; n=16*SR; fx=np.zeros(n+4*SR); rng=np.random.default_rng(3)
def s(t,x,g):
    x=x/np.abs(x).max()*g; i=int(t*SR); x=x[:len(fx)-i]; fx[i:i+len(x)]+=x
pas=lambda:fade(bp(nz(.07),120,900)*np.exp(-T(.07)*55)+sw(130,60,.07,.7,30),.001,.02)
pop=lambda:fade(bp(nz(.06),1500,8000)*np.exp(-T(.06)*70)+sw(900,300,.06,.5,40),.001,.02)
whoosh=lambda d:fade(bp(nz(d),300,3000)*np.sin(np.linspace(0,np.pi,int(d*SR)))**2,.02,.05)
cop=lambda:fade(sw(150,45,.25,.9,14)+bp(nz(.25),80,900)*np.exp(-T(.25)*25)*.6,.001,.05)
xiula=lambda f0,f1,d:fade(np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,int(d*SR))*(1+.012*np.sin(2*np.pi*6*T(d))))/SR),.02,.05)
for k in range(5): s(.1+k*.31,pas(),.16)
for t,a,b,d in((.1,1150,1400,.22),(.4,1400,1200,.18),(.66,1200,1600,.25),(1.0,1600,1350,.25)): s(t,xiula(a,b,d),.10)
for k in range(11): s(1.45+k*.085,pop(),.22*(.8+.4*rng.random()))
s(2.08,cop(),.25); s(2.4,fade(sw(220,40,.9,.9,2),.01,.4),.3)
s(3.55,pop(),.3); s(3.62,whoosh(.5),.12); s(4.5,whoosh(.22),.25); s(4.7,Q.bell(660,.5),.10)
s(5.1,fade(sw(300,900,.16,.9,3),.005,.04),.25); s(5.3,cop(),.2)
for k in range(3): s(5.5+k*.12,pas(),.22)
s(5.88,fade(bp(nz(.35),1800,6000)*(1+np.sign(np.sin(2*np.pi*60*T(.35)))),.01,.15),.22); s(6.5,whoosh(.18),.2)
def roda(t0,t1,f):  # cadena i dinamo: accelera amb el pedaleig
    d=t1-t0; t=T(d); F=np.array([f(x) for x in t[::400]]); F=np.interp(t,t[::400],F); ph=np.cumsum(F)/SR; x=np.sin(2*np.pi*ph*22)*.35+bp(nz(d),800,4000)[:len(t)]*(.5+.5*np.sin(2*np.pi*ph*2))**4; s(t0,fade(x,.05,.1),.2)
roda(7.2,10.3,lambda x:1.2+1.1*x); roda(10.3,12.5,lambda x:2.6); roda(12.5,14.85,lambda x:1.7)
for k in range(8): s(7.4+k*.38,pas(),.14)
for t in(10.35,10.8,11.3,11.9): s(t,fade(sw(120,70,.2,.8,5),.01,.1),.18)
for k,f in enumerate((523,659,784,1047)): s(12.6+k*.11,Q.bell(f,.7),.13)
s(14.35,fade(bp(nz(.35),1500,5000)*(1+.8*np.sin(2*np.pi*28*T(.35))),.05,.05),.14)
s(14.9,whoosh(.35),.22); s(15.27,cop(),.5); s(15.5,pas(),.2); s(15.75,Q.bell(1318,.4),.06)
m=subprocess.run(['ffmpeg','-v','error','-ss','20','-t','16','-i',str(RT/'marca/musica_fondo_v2.mp3'),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; m=np.frombuffer(m,np.float32).astype(float)[:n]; m=np.pad(m,(0,n-len(m))); e=np.ones(n); a,b=int(2.5*SR),int(3.5*SR); e[a:b]=.15
x=fx[:n]+m/np.abs(m).max()*.16*e; wf.write('/tmp/fetge.wav',SR,(np.clip(x/max(1,np.abs(x).max())*.9,-1,1)*32767).astype(np.int16)); print('so',SR,len(x)/SR)
