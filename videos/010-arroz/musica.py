"""Banda sonora del 010, composta escena per escena (cap pista contínua). Instruments mostrejats FluidR3 (llicència MIT) amb fluidsynth: 0 crèdits.
Motius: GROOVE dels obrers (contrabaix + escombretes, aprovat pel Manel a la prova A) · TEMA DE LA TOXINA (havanera, trompeta amb sordina) · vals del refugi · sintetitzador del cervell · piano per a les dades greus. Silenci a cada gag.
Surt musica.npy (estèreo, 44100). apt-get install fluidsynth fluid-soundfont-gm; pip install mido"""
import json,pathlib,subprocess,numpy as np,mido,scipy.signal as sg
D=pathlib.Path(__file__).resolve().parent; SR=44100; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'; Q=json.loads((D/'seq.json').read_text()); TT={s['k']:s for s in Q['seq']}; DUR=Q['dur']; N=int(DUR*SR); OUT=np.zeros((2,N+SR*4))
H=lambda k,d=0:TT[k]['t0']+d; F=lambda k,d=0:TT[k]['t1']+d
PRG={'baix':32,'ep':4,'tpt':59,'metalls':61,'tbn':57,'cla':71,'piano':0,'corda':48,'trem':44,'aco':21,'git':28,'sax':67,'sbaix':38,'clave':6,'timp':47,'pizz':45,'synth':81,'pad':89,'vib':11,'cor':60,'fag':70,'harpa':46}
rng=np.random.default_rng(4)
class Cue:
    def __init__(s): s.ev=[]; s.ch={}
    def n(s,ins,t,d,p,v=80,pan=None):
        if ins not in s.ch: s.ch[ins]=[c for c in range(16) if c!=9][len(s.ch)]
        for q in (p if isinstance(p,(list,tuple)) else [p]): s.ev+= [(max(0,t),1,s.ch[ins],int(q),int(np.clip(v+rng.integers(-5,6),1,127))),(max(0,t)+max(.03,d),0,s.ch[ins],int(q),0)]
    def d(s,t,p,v=80): s.ev+=[(max(0,t),1,9,p,int(np.clip(v+rng.integers(-6,7),1,127))),(max(0,t)+.12,0,9,p,0)]
    def so(s,dur):
        m=mido.MidiFile(ticks_per_beat=1000); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=1000000)); PAN={'baix':64,'ep':44,'tpt':78,'metalls':84,'cla':52,'aco':58,'git':92,'sax':36,'piano':60,'vib':88,'clave':70,'harpa':40}
        for i,c in s.ch.items(): tr.append(mido.Message('program_change',channel=c,program=PRG[i])); tr.append(mido.Message('control_change',channel=c,control=10,value=PAN.get(i,64)))
        tr.append(mido.Message('program_change',channel=9,program=40)); t=0
        for e in sorted(s.ev,key=lambda e:(round(e[0]*1000),e[1])):
            k=round(e[0]*1000); tr.append(mido.Message('note_on' if e[1] else 'note_off',channel=e[2],note=e[3],velocity=e[4],time=k-t)); t=k
        tr.append(mido.Message('note_off',channel=0,note=0,time=int(1500))); m.save('/tmp/cue.mid')
        subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-o','synth.reverb.room-size=.45','-o','synth.reverb.level=.35','-o','synth.chorus.active=0','-F','/tmp/cue.wav','-T','wav',SF,'/tmp/cue.mid'],check=True,capture_output=True)
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/cue.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T.astype(float); n=int(dur*SR); return np.pad(x,((0,0),(0,max(0,n-x.shape[1]))))[:,:n]
LOG=[]
def posa(t0,t1,f,g=1,a=.01,z=.06,cinta=None,niv=.1,cua=0):
    """toca f(c, durada) de t0 a t1; tall sec (z) o cua que ressona; cinta=(segon,durada): s'atura com una cinta sense corrent"""
    c=Cue(); d=t1-t0; f(c,d); x=c.so(d+cua+.2)
    if cinta: n1=int(cinta[0]*SR); u=np.linspace(0,1,int(cinta[1]*SR)); ph=n1+np.cumsum((1-u)**1.5); y=np.zeros_like(x); y[:,:n1]=x[:,:n1]; L=min(len(ph),x.shape[1]-n1); y[:,n1:n1+L]=np.stack([np.interp(ph[:L],np.arange(x.shape[1]),x[i]) for i in(0,1)])*(1-u[:L]*.3); x=y
    n=int((d+cua)*SR); x=x[:,:n]; A,Z=max(8,int(a*SR)),max(8,int((z if not cua else cua)*SR)); x[:,:A]*=np.linspace(0,1,A); x[:,-Z:]*=np.linspace(1,0,Z)**(1 if not cua else 1.5)
    w=np.sqrt((x**2).mean(0)); r=np.sqrt((w[w>w.max()*.05]**2).mean())+1e-9; x=x/r*niv*g; i=int(t0*SR); x=x[:,:OUT.shape[1]-i]; OUT[:,i:i+x.shape[1]]+=x; LOG.append((round(t0,1),round(t1,1)))
# ───── material
BAIX=[[38,41,44,45],[46,45,44,43],[41,43,44,45],[46,40,45,37]]; ACO=[[53,57,60,64],[53,56,60,62],[53,57,60,64],[55,58,61,64]]
RIF=[[(0,62),(.67,65),(1,68),(1.67,69),(2.67,65),(3,62)],[(0,65),(.67,64),(1,61),(2,64),(2.67,67),(3.33,70)]]
def groove(c,d,bpm,cap=2,b0=0,tb=None,rif='tpt',tr=0):
    """cap: nombre o funció(temps)→ 0 baix · 1 +escombretes · 2 +piano elèctric · 3 +riff · 4 +metalls"""
    T=tb or (lambda b:b*60/bpm); k=0; f=cap if callable(cap) else (lambda t:cap)
    while T(k)<d:
        t=T(k); s=T(k+1)-t; B=(k+b0)//4; q=(k+b0)%4; n=f(t); b=BAIX[B%4][q]+tr; c.n('baix',t,s*.92,b,98 if q%2==0 else 88)
        if q==3: c.n('baix',t+s*.67,s*.28,b+1,70)
        c.d(t,51,46 if q%2==0 else 58); 
        if q%2==1: c.d(t+s*.67,51,38)
        if n>=1:
            c.d(t,42 if q%2 else 44,40)
            if q%2==1: c.d(t,38,72); c.d(t,37,30)
            else: c.d(t,40,44); c.d(t,36,58 if q==0 else 44)
        if n>=2 and q in(1,3): c.n('ep',t+(s*.67 if q==3 else 0),s*.55,[x+tr for x in ACO[B%4]],62)
        if n>=3:
            for o,m in RIF[B%2]:
                if int(o)==q: c.n(rif,t+(o-q)*s,max(.1,s*.5),m+tr+(0 if rif!='sax' else -12),92); c.n('git',t+(o-q)*s,.1,m+tr-12,60)
        if n>=4 and q==3: c.n('metalls',t+s*.67,s*.25,[57+tr,61+tr,64+tr],96)
        k+=1
MEL=[(0,.75,69),(.75,.25,70),(1,.5,69),(1.5,.5,68),(2,1.4,65),(3.5,.5,62),(4,.75,64),(4.75,.25,65),(5,.5,64),(5.5,.5,61),(6,1.8,62),(8,.75,69),(8.75,.25,72),(9,.5,70),(9.5,.5,67),(10,1.4,65),(11.5,.5,64),(12,.75,61),(12.75,.25,64),(13,.5,70),(13.5,.5,69),(14,1.8,62)]
HA=[(38,45),(37,45),(43,46),(38,45)]
def toxina(c,d,bpm,ins='tpt',acomp=1,b0=0,tr=0,v=92):   # havanera del senyor de la maleta
    s=60/bpm
    for o,l,m in MEL:
        if o<b0: continue
        if (o-b0)*s<d: c.n(ins,(o-b0)*s,l*s*.95,m+tr,v)
    if acomp:
        for B in range(int(d/(4*s))+1):
            a,b=HA[(B+b0//4)%4]
            for o,m,w in((0,a,96),(1.5,b,74),(2,a+12 if B%2 else b,84),(3,b,74)):
                if (B*4+o)*s<d: c.n('baix',(B*4+o)*s,s*.6,m+tr,w)
            for o in(1,3):
                if (B*4+o)*s<d: c.n('ep',(B*4+o)*s,s*.4,[x+tr for x in ACO[[0,3,1,0][(B+b0//4)%4]]],54); c.d((B*4+o)*s,37,46)
            for o in(0,1.5,2,3):
                if (B*4+o)*s<d: c.d((B*4+o)*s,42,34)
def vals(c,d,bpm=176,b0=0,mel=1):
    s=60/bpm; G=[(43,[59,62,67]),(38,[60,62,66]),(43,[59,62,67]),(48,[60,64,67])]; M=[(0,1,79),(1,.5,78),(1.5,.5,79),(2,1,83),(3,2,81),(5,1,78),(6,1,79),(7,.5,78),(7.5,.5,79),(8,1,74),(9,2,76),(11,1,72)]
    for B in range(int(d/(3*s))+1):
        b,a=G[(B+b0)%4]; c.n('baix',B*3*s,s*.8,b,92); [c.n('aco',(B*3+o)*s,s*.45,a,58) for o in(1,2)]; [c.d((B*3+o)*s,40,34) for o in(1,2)]
        if mel: [c.n('aco',(B*3+o-3*(B%4))*s,l*s*.95,m,88) for o,l,m in M if B%4==int(o//3)]
def acords(ins,L,v=70): return lambda c,d:[c.n(ins,t,l,a,v) for t,l,a in L]
P=posa
# ───── 0 · el sopar: vals de refugi que s'espatlla
P(0,H('0.0',4.75),lambda c,d:vals(c,d),.9,cinta=(H('0.0',2.9),1.75))
P(H('0.1',-.05),H('0.1',1.15),lambda c,d:[c.n('ep',.0+i*.09,.5,m,80) or c.n('harpa',i*.09,.5,m+12,70) for i,m in enumerate((62,66,69,74))],.8,cua=.2)
P(H('0.1',1.15),H('0.2',-.1),lambda c,d:(c.n('trem',0,d,[38,45,50],70),c.n('timp',.55,.5,38,110),c.n('pad',0,d,[50,53,56],60)),.9,a=.05,cua=.3)
P(F('0.3',.3),F('0.3',1.45),lambda c,d:(c.n('piano',0,1.1,[50,57,65],58),c.n('cla',.28,.3,69,70),c.n('cla',.6,.9,62,64)),.55,cua=.35)
# ───── 1 · la duana: el groove dels obrers
g0=F('0.3',1.6); P(g0,F('1.3',.1),lambda c,d:groove(c,d,116,lambda t:1 if t<1.9 else 2 if t<4.1 else 3),1)
P(F('1.3',.2),H('1.4',.5),lambda c,d:toxina(c,d,126),1.05,cua=.15)
def puntejat(c,d):
    for o,m in((0,38),(H('1.6')-H('1.5'),44),(H('1.7')-H('1.5'),41),(H('1.8')-H('1.5'),47)): c.n('baix',o+.45,.35,m,92); c.n('baix',o+.68,.3,m-1,76); c.d(o+.45,37,40)
P(H('1.5'),H('1.9'),puntejat,.62)
P(H('1.9',-.02),H('1.10',-.35),lambda c,d:groove(c,d,120,2,b0=4),.95)
P(H('1.10',-.02),H('1.10',.62),lambda c,d:(c.n('metalls',0,.5,[50,56,59,62],118),c.n('tbn',0,.55,[38,44],112),c.n('timp',0,.5,38,118)),1.25,cua=.3)
# ───── 2 · l'alarma i el cervell
def presses(c,d,bpm=164,tr=0):
    s=60/bpm/2; k=0; L=[38,38,50,38,44,38,45,41]
    while k*s<d: c.n('baix',k*s,s*.7,L[k%8]+tr,98 if k%4==0 else 80); c.d(k*s,42,56 if k%2==0 else 38); (k%4==2) and c.d(k*s,38,78); (k%8 in(0,3,6)) and c.n('metalls',k*s,s*.5,[62+tr,65+tr,68+tr],66); k+=1
P(F('1.10',.3),H('2.2',-.05),presses,.9); P(H('2.2',.38),H('2.3',-.2),lambda c,d:toxina(c,d,150),.9)
P(H('2.3',-.1),H('2.3',2.15),lambda c,d:(toxina(c,d,92,ins='fag',tr=-12,acomp=0),c.n('trem',0,d,[38,50],70),c.n('timp',1.15,.6,38,112)),.95,a=.03)
def puja(c,d):
    s=.0715; k=0; E=[50,53,56,59]
    while k*s<d: c.n('synth' if k%2 else 'git',k*s,s*.9,E[k%4]+12*(k//4%3)+k//12*2,64+min(40,k)); (k%4==0) and c.n('sbaix',k*s,s*2,38+k//12*2,96); (k%4==2) and c.d(k*s,42,60); k+=1
P(H('2.3',2.15),H('2.4',-.45),puja,.95)
def cervell(c,d):
    s=60/112/4; k=0; B=[38,38,41,38,36,36,38,43]
    while k*s<d: (k%2==0) and c.n('sbaix',k*s,s*1.6,B[k//2%8],96); c.d(k*s,42,46 if k%4 else 64); (k%8==4) and c.d(k*s,38,86); (k%8==0) and c.d(k*s,36,98); (k%3==0) and c.n('synth',k*s,s*.8,[74,77,81,84][k//3%4],44); k+=1
    c.n('pad',0,d,[50,57,62],50)
P(H('2.4',-.42),H('2.6',-.1),cervell,.85)
P(F('2.6',-.1),H('3.0',-.22),lambda c,d:(c.n('sbaix',0,.18,38,100),c.n('sbaix',.3,.3,37,96)),.6,cua=.2)
# ───── 3 · l'evacuació
def boca(c,d):
    s=60/132/2; k=0; A=[[62,66,69,74],[61,64,69,73],[59,62,66,71],[59,62,67,71]]
    while k*s<d: a=A[k//8%4]; c.n('harpa',k*s,s*2.5,a[[0,1,2,3,2,1,2,3][k%8]]+12,66); (k%8==0) and c.n('corda',k*s,s*7.6,a[:3],46); (k%8==0) and c.n('baix',k*s,s*6,a[0]-24,70); k+=1
P(H('3.0',-.2),H('3.1',-.16),boca,.8,a=.05); P(H('3.1',-.15),H('3.2',-.25),lambda c,d:vals(c,d,186),.85)
t3=F('3.2',.12)
def redoble(c,d):
    k=0;t=0
    while t<d: c.d(t,38,30+int(70*t/d)); t+=.055; k+=1
    [c.n('timp',d*.0+i*.1,.12,38,40+int(60*i*.1/d)) for i in range(int(d/.1))]
P(H('3.2',.62),t3,redoble,.75)
P(t3,t3+1.12,lambda c,d:([c.n('metalls',i*.07,.09,[62+i,65+i,68+i],108) for i in range(15)],[c.n('tbn',i*.14,.12,38+i,110) for i in range(8)],[c.d(i*.07,49 if i%7==0 else 38,96) for i in range(16)]),1.35,z=.03)
P(H('3.5',-.25),H('3.7',-.05),lambda c,d:groove(c,d,104,1),.72); P(H('3.7',.25),F('3.7',.95),lambda c,d:toxina(c,d,138),.95,cua=.2)
# ───── 4 · d'on ve
P(F('3.7',1.1),H('4.1',-.1),lambda c,d:(c.n('piano',.3,2.6,[38,50,57,62,65],74),c.n('piano',1.9,1.6,[36,48,55,60,64],70),c.n('corda',.3,d-.3,[50,57,65],52)),.85,cua=.1)
P(H('4.1',-.1),H('4.2',1.7),lambda c,d:(groove(c,d,138,lambda t:2 if t<2 else 3)),.85)
def platja(c,d,bpm=126):   # bossa de la toxina al sol
    s=60/bpm; A=[[53,57,60,64],[52,55,58,62],[50,53,57,60],[49,52,55,58]]
    for B in range(int(d/(4*s))+1):
        r=[38,43,48,45][B%4]
        for o,m in((0,r),(1.5,r+7),(2,r+7),(3.5,r)): (B*4+o)*s<d and c.n('baix',(B*4+o)*s,s*.7,m,88)
        for o in(0,1.5,3): (B*4+o)*s<d and c.n('git',(B*4+o)*s,s*.5,A[B%4],66)
        for o in(0,.5,1,1.5,2,2.5,3,3.5): (B*4+o)*s<d and c.d((B*4+o)*s,42,40 if o%1 else 52)
        for o in(0,1.5,3): (B*4+o)*s<d and c.d((B*4+o)*s,37,62)
    [c.n('vib',o*s,l*s,m,74) for o,l,m in((.5,1,81),(1.5,.5,79),(2,1.5,76),(4,.75,77),(4.75,.25,79),(5,1.5,74),(7,.5,76),(7.5,1.5,81)) if o*s<d]
P(H('4.2',1.72),F('4.2',.05),platja,1); P(H('4.4',-.05),F('4.4',.5),lambda c,d:platja(c,d,150),.9,cua=.15)
# ───── 5 · el fetge
P(H('5.0',-.5),H('5.0',2.9),lambda c,d:([c.n('harpa',i*.21,.8,m,66) for i,m in enumerate((62,66,69,74,78,74,69,66,64,67,71,76,79,76,71,67))],c.n('corda',0,d/2,[50,57,66],50),c.n('corda',d/2,d/2,[52,59,67],54)),.72,a=.1)
P(H('5.0',2.95),F('5.0',.05),lambda c,d:(c.n('piano',.05,2.2,[38,53,57,62],60),c.n('cla',.9,1.2,65,58)),.7,cua=.25)
t51=H('5.1',-2.66); P(t51,t51+2.55,lambda c,d:groove(c,d,132,2),1,cinta=(1.42,1.1))
dk=F('5.1',.1); P(H('5.1'),H('5.2',-.35),lambda c,d:(c.n('pad',0,d,[26,38],70),c.n('baix',1.0,.4,38,50),[c.n('baix',dk-H('5.1')+o,.35,m,84) for o,m in((.15,38),(.6,38))],c.n('tpt',dk-H('5.1')+1.02,.28,68,104),c.n('tpt',dk-H('5.1')+1.34,.6,62,96)),.5,a=.4)
def piles(c,d):
    s=60/128/2; k=0; cau=2.85; A=[62,66,69,74,71,69,66,64]
    while k*s<cau: c.n('vib',k*s,s*1.6,A[k%8]+12,74); (k%4==0) and c.n('baix',k*s,s*3,[38,43,40,45][k//4%4],84); (k%2==1) and c.d(k*s,42,40); k+=1
    [c.n('synth',cau+.35+i*.066,.07,84-i*2,82-i*2) for i in range(18)]; c.n('sbaix',cau+.4,1.0,31,96)
P(H('5.2',-.18),H('5.3',-.8),piles,.82)
P(H('5.3',-.3),H('5.3',-.12),lambda c,d:(c.n('metalls',0,.12,[62,65,68],112),c.n('tbn',0,.14,38,112)),1.1,cua=.2)
P(H('5.3',.0),H('5.4',-.15),lambda c,d:groove(c,d,92,0),.5)
P(H('5.4',.15),H('5.5',-.18),lambda c,d:(c.n('corda',0,d,[38,50,57,61,65],84),c.n('trem',.1,d,[62,69,73],76),c.n('timp',.1,.8,38,104)),1,a=.25,cua=.25)
# la bici engega la música
tb0=F('5.5',.12); S_=np.arange(0,4,.002); fb=1.15*S_+.5*S_*S_
P(tb0,H('5.6',-.13),lambda c,d:groove(c,d,0,lambda t:0 if t<.6 else 1 if t<1.15 else 3,tb=lambda b:float(np.interp(b,fb,S_))),1)
def tensio(c,d,a=(38,45,50),p=.62,v=70): c.n('trem',0,d,list(a),v); [(c.n('timp',t,.14,38,86),c.n('timp',t+.2,.14,38,58)) for t in np.arange(.15,d-.1,p)]
P(H('5.6',-.12),H('5.8',-.36),lambda c,d:tensio(c,d),.85,a=.1)
P(H('5.8',-.35),H('5.9',-.15),lambda c,d:(c.n('piano',.1,2.2,[38,50,57,62,65],62),c.n('piano',1.7,1.6,[34,46,53,58,62],60),c.n('corda',0,d,[46,53,58,62],54)),.75,a=.1,cua=.1)
def esgotat(c,d): groove(c,d,0,1,tb=lambda b:b*.52+.011*b*b,tr=-2)
P(H('5.9',-.14),H('5.12',-.1),esgotat,.68); P(F('5.12',-.15),F('5.12',.3),lambda c,d:(c.n('baix',0,.5,36,104),c.n('timp',0,.5,36,100)),.9,cua=.5)
# ───── 6 · la pregunta: detectiu
def misteri(c,d):
    a=H('6.0')-F('5.12',.3); [c.d(t,37,40) for t in np.arange(.05,a+2,.25)]; [c.n('vib',t,1.4,m,62) for t,m in((a,62),(a+.5,65),(a+1.0,69),(a+1.5,68))]; c.n('corda',a+2.1,d-a-2.1,[49,55,58,64],64); c.n('timp',a+2.15,.8,37,84)
P(F('5.12',.3),H('6.1',-.46),misteri,.68)
def detectiu(c,d,bpm=92):
    s=60/bpm; B=[38,45,44,43,41,40,39,37]
    for k in range(int(d/s)+1): t=k*s; c.n('baix',t,s*.95,B[k%8],92); c.d(t,40,40); k%2==1 and c.d(t,38,58); k%2==1 and c.d(t+s*.66,40,30)
    [c.n('tpt',o*s,l*s,m,72) for o,l,m in((1,1.4,69),(2.66,.3,68),(3,1.8,65),(5,.6,64),(5.66,.3,65),(6,1.6,61),(9,1.2,69),(10.6,.3,70),(11,1.6,67)) if o*s<d]; [c.n('ep',(2*k+1)*s,s*.4,ACO[k//2%4],44) for k in range(int(d/s/2))]
P(H('6.1',-.45),H('6.4',2.0),detectiu,.72); P(F('6.4',-.05),F('6.4',.35),lambda c,d:(c.n('piano',0,.5,[38,44,62,68],108),c.n('metalls',0,.25,[56,62],92)),.95,cua=.5)
# ───── 7 · la pista
def mati(c,d):
    s=60/120/2; k=0; A=[[55,59,62,67],[52,55,59,64],[48,55,60,64],[50,57,62,66]]
    while k*s<d: a=A[k//8%4]; c.n('git',k*s,s*1.8,a[[0,2,1,3,2,1,3,2][k%8]]+12,70); (k%8==0) and c.n('baix',k*s,s*3.5,a[0]-12,80); (k%4==2) and c.d(k*s,40,38); k+=1
    [c.n('cla',o*s*2,l*s*2,m,70) for o,l,m in((1,.5,79),(1.5,.5,78),(2,1.5,74),(4,.5,76),(4.5,.5,78),(5,1.5,79)) if o*s*2<d]
P(H('7.0',-.6),H('7.0',3.26),mati,.8,a=.05); P(H('7.0',3.28),H('7.0',4.6),lambda c,d:toxina(c,d,176),.95)
P(H('7.0',4.62),H('7.0',5.9),lambda c,d:(c.n('metalls',0,.3,[59,62,65,68],104),[c.n('fag',.5+i*.06,.07,50+i*2,92) for i in range(12)]),1,cua=.15)
P(H('7.1',-.25),H('7.1',2.6),lambda c,d:([c.n('vib',i*.3,.9,m,58) for i,m in enumerate((79,76,72,76,79,84,81,77,72,79))],[c.n('corda',i*1.45,1.5,a,44) for i,a in enumerate(([48,55,64],[53,57,65]))]),.68,a=.05)
P(H('7.1',2.62),H('7.2',-.36),lambda c,d:(c.n('trem',0,d,[37,49],76),toxina(c,d,120,ins='fag',tr=-12,acomp=0,v=86)),.85)
P(H('7.2',-.3),H('7.3',-.15),lambda c,d:groove(c,d,96,0),.5); P(H('7.4',.15),F('7.4',-.1),lambda c,d:groove(c,d,104,1,b0=4),.55); P(F('7.4',.05),F('7.4',.5),lambda c,d:(c.n('sax',0,.16,38,104),c.n('sax',.22,.3,37,100)),.8,cua=.15)
P(H('7.5',-.25),F('7.5',.3),lambda c,d:([c.n('vib',t,1.5,m,58) for t,m in zip(np.arange(.25,d,.52),(62,65,69,68,62,65,70,69,62,64,68))],c.n('corda',2.0,d-2,[50,56,62],46),[c.d(t,37,34) for t in np.arange(0,d,.26)]),.66,cua=.25)
# ───── 8 · torna la llum
P(H('8.0',-.35),H('8.0',2.05),lambda c,d:([c.n('piano',i*.24,.5,m,54+4*i) for i,m in enumerate((50,57,62,64,65,69,70,74,76,77))],c.n('corda',0,d,[38,50,57],50)),.75,a=.05,cua=.2)
tL=F('8.0',.32); P(tL,F('8.2',.02-.9) if 0 else H('8.2',-.08),lambda c,d:(groove(c,d,138,4,rif='tpt'),c.n('metalls',0,.5,[57,62,65,69],112),c.d(0,49,100)),1.05)
P(F('8.2',.36),F('8.2',.85),lambda c,d:[c.n('tbn',i*.035,.04,62-i,96) for i in range(13)],.8); P(F('8.2',1.1),F('8.2',1.45),lambda c,d:(c.n('baix',0,.2,45,100),c.n('baix',.22,.3,38,104),c.d(.22,36,80)),.8,cua=.15)
def final_(c,d):
    s=60/132; [(c.n('metalls',o*s,l*s,a,98),c.n('corda',o*s,l*s,a,80)) for o,l,a in((0,.5,[57,62,66]),(.66,.3,[57,62,66]),(1,1,[59,64,67]),(2,1,[61,64,69]),(3,2.6,[62,66,69,74]))]; [c.n('baix',o*s,.35,m,96) for o,m in((0,38),(1,43),(2,45),(3,38),(4,45),(5,38))]; [c.d(o*s,38,70) for o in(1,2.5,3,5)]; c.d(3*s,49,90)
P(H('8.3',-.42),H('9.0',-.65),final_,.9,cua=.1)
# ───── 9 · el protocol
def curios(c,d,bpm=108):
    s=60/bpm; B=[43,46,48,49,50,49,48,46]
    for k in range(int(d/s)+1): c.n('baix',k*s,s*.6,B[k%8],88); c.d(k*s+s*.5,42,42); k%2 and c.n('ep',k*s,s*.35,[58,62,65,69] if k%4==1 else [56,60,63,67],54)
    [c.n('cla',o*s,l*s,m,68) for o,l,m in((1,.5,74),(1.5,.5,77),(2,1,79),(3.5,.5,76),(4,1.2,74),(5.5,.5,70),(6,1,72)) if o*s<d]
P(H('9.0',-.55),H('9.1',-.16),curios,.72); 
def regla(c,d):
    groove(c,d,124,2); [(c.n('metalls',x+.14,.2,a,104),c.d(x+.14,49,70)) for x,a in((.95,[57,62,65]),(2.5,[58,62,67]),(4.05,[61,64,69]))]
P(H('9.1',-.14),H('9.2',-.56),regla,.82); P(H('9.2',-.55),H('9.6',-.35),lambda c,d:groove(c,d,108,lambda t:1 if t<2 else 2),.7); P(F('9.6',.0),H('9.7',-.02),lambda c,d:(c.n('vib',0,.3,81,84),c.n('vib',.12,.5,86,88)),.6,cua=.1)
P(H('9.7',-.05),H('9.8',-.37),lambda c,d:[c.n('clave',o*.17,l*.17,m,92) for o,l,m in((0,1,74),(1,.5,76),(1.5,.5,78),(2,1,79),(3,1,78),(4,2,[69,74,78]),(6,2.5,[62,66,69,74]))],.85,cua=.15)
P(H('9.8',-.35),H('9.9',-.32),lambda c,d:groove(c,d,112,2,b0=8),.72)
def avis(c,d):
    s=.43; [(c.n('sbaix',t,s*.8,38,90),c.n('piano',t,s*.6,[50,57],50)) for t in np.arange(0,4.3,s)]; [c.n('piano',.3+x,.7,a,82) for x,a in((0,[62,65]),(1.55,[63,67]),(2.3,[65,68]),(3.1,[68,71]))]; c.n('metalls',4.42,1.2,[50,57,62,65],104); c.n('timp',4.42,1,38,112)
P(H('9.9',-.3),H('9.10',-.32),avis,.8,cua=.1); P(H('9.10',-.3),H('10.0',-.52),lambda c,d:curios(c,d,112),.7)
# ───── 10 · el bucle: torna el groove del principi, i el tema de la toxina s'hi fica
P(H('10.0',-.5),H('10.3',-.1),lambda c,d:groove(c,d,116,lambda t:1 if t<1.9 else 2),.85); P(H('10.4',-.1),H('10.5',-.05),lambda c,d:groove(c,d,116,1,b0=8),.6)
P(H('10.5',.5),H('10.5',.75),lambda c,d:(c.n('metalls',0,.2,[50,56,62],112),c.n('tbn',0,.22,38,112)),1.05,cua=.2)
P(H('10.6',-.95),H('10.6',-.02),lambda c,d:toxina(c,d,150,ins='fag',tr=-12),.8)
def adeu(c,d): toxina(c,d-.9,132); groove(c,d-.9,132,1); s=60/132; e=np.floor((d-1.0)/(s*2))*s*2; c.n('metalls',e,.18,[57,62,65,69],108); c.n('baix',e,.2,38,104); c.n('metalls',e+s,.5,[57,62,65,68],104); c.n('baix',e+s,.5,38,104); c.d(e+s,49,84)
P(F('10.6',.2),DUR-.05,adeu,1.05,z=.3)
OUT=OUT[:,:N]; np.save(D/'musica.npy',OUT.astype(np.float32))
w=int(.5*SR); e=[20*np.log10(np.sqrt((OUT[:,i:i+w]**2).mean())+1e-5) for i in range(0,N-w,w)]; print('trossos',len(LOG),'silenci %',round(100*np.mean(np.array(e)<-50)),'pic',round(float(np.abs(OUT).max()),2)); print(' '.join(str(round(x)) for x in e))
