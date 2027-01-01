"""Banda sonora del 010, versió 2 (Manel, 1/01, 21:24: la v1 era «massa estrident amb aquests synths»; vol «cool jazz d'ambient»).
Trio de cool jazz: contrabaix, escombretes, Rhodes i vibràfon; guitarra de niló per a la bossa de la toxina; piano i coixí càlid als moments tranquils. CAP metall, CAP sintetitzador. Tot suau i filtrat (< 5 kHz).
Instruments mostrejats FluidR3 (MIT) amb fluidsynth, 0 crèdits. Surt musica.npy. La v1 és a musica_v1.py."""
import json,pathlib,subprocess,numpy as np,mido,scipy.signal as sg
D=pathlib.Path(__file__).resolve().parent; SR=44100; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'; Q=json.loads((D/'seq.json').read_text()); TT={s['k']:s for s in Q['seq']}; DUR=Q['dur']; N=int(DUR*SR); OUT=np.zeros((2,N+SR*4))
H=lambda k,d=0:TT[k]['t0']+d; F=lambda k,d=0:TT[k]['t1']+d
PRG={'baix':32,'ep':4,'vib':11,'piano':0,'pad':89,'corda':49,'niló':24,'git':26}
rng=np.random.default_rng(4)
class Cue:
    def __init__(s): s.ev=[]; s.ch={}
    def n(s,ins,t,d,p,v=80,pan=None):
        if ins not in s.ch: s.ch[ins]=[c for c in range(16) if c!=9][len(s.ch)]
        for q in (p if isinstance(p,(list,tuple)) else [p]): s.ev+= [(max(0,t),1,s.ch[ins],int(q),int(np.clip(v+rng.integers(-5,6),1,127))),(max(0,t)+max(.03,d),0,s.ch[ins],int(q),0)]
    def d(s,t,p,v=80): s.ev+=[(max(0,t),1,9,p,int(np.clip(v+rng.integers(-6,7),1,127))),(max(0,t)+.12,0,9,p,0)]
    def so(s,dur):
        m=mido.MidiFile(ticks_per_beat=1000); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=1000000)); PAN={'baix':64,'ep':46,'vib':84,'piano':58,'niló':40,'git':82}
        for i,c in s.ch.items(): tr.append(mido.Message('program_change',channel=c,program=PRG[i])); tr.append(mido.Message('control_change',channel=c,control=10,value=PAN.get(i,64)))
        tr.append(mido.Message('program_change',channel=9,program=40)); t=0
        for e in sorted(s.ev,key=lambda e:(round(e[0]*1000),e[1])):
            k=round(e[0]*1000); tr.append(mido.Message('note_on' if e[1] else 'note_off',channel=e[2],note=e[3],velocity=e[4],time=k-t)); t=k
        tr.append(mido.Message('note_off',channel=0,note=0,time=int(1500))); m.save('/tmp/cue.mid')
        subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-o','synth.reverb.room-size=.7','-o','synth.reverb.level=.55','-o','synth.chorus.active=0','-F','/tmp/cue.wav','-T','wav',SF,'/tmp/cue.mid'],check=True,capture_output=True)
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/cue.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T.astype(float); n=int(dur*SR); return np.pad(x,((0,0),(0,max(0,n-x.shape[1]))))[:,:n]
LOG=[]
def posa(t0,t1,f,g=1,a=.03,z=.06,cinta=None,niv=.1,cua=.5):
    """toca f(c, durada) de t0 a t1; tall sec (z) o cua que ressona; cinta=(segon,durada): s'atura com una cinta sense corrent"""
    c=Cue(); d=t1-t0; f(c,d); x=c.so(d+cua+.2)
    if cinta: n1=int(cinta[0]*SR); u=np.linspace(0,1,int(cinta[1]*SR)); ph=n1+np.cumsum((1-u)**1.5); y=np.zeros_like(x); y[:,:n1]=x[:,:n1]; L=min(len(ph),x.shape[1]-n1); y[:,n1:n1+L]=np.stack([np.interp(ph[:L],np.arange(x.shape[1]),x[i]) for i in(0,1)])*(1-u[:L]*.3); x=y
    n=int((d+cua)*SR); x=x[:,:n]; A,Z=max(8,int(a*SR)),max(8,int((z if not cua else cua)*SR)); x[:,:A]*=np.linspace(0,1,A); x[:,-Z:]*=np.linspace(1,0,Z)**(1 if not cua else 1.5)
    w=np.sqrt((x**2).mean(0)); r=np.sqrt((w[w>w.max()*.05]**2).mean())+1e-9; x=x/r*niv*g; i=int(t0*SR); x=x[:,:OUT.shape[1]-i]; OUT[:,i:i+x.shape[1]]+=x; LOG.append((round(t0,1),round(t1,1)))

# ───── material: 8 compassos en re menor, tot amb swing
SW=.64
CH=[(38,[53,57,60,64],3),(36,[53,57,60,64],4),(46,[53,57,60,62],4),(45,[55,58,61,65],4),(43,[53,57,58,62],3),(36,[52,57,58,62],4),(41,[52,55,57,60],4),(45,[55,58,61,64],4)]
MV=[(1,.6,69),(1.64,1.6,72),(4.64,.5,69),(5.2,.4,67),(5.64,2,65),(9,.6,69),(9.64,.5,70),(10.2,1.6,65),(13,.5,64),(13.64,2.2,61),(17,.6,65),(17.64,1.2,70),(19.64,.5,69),(20.2,.4,67),(20.64,2,64),(24.64,.5,65),(25.2,.5,67),(25.64,1.8,69),(29,.5,67),(29.64,.5,65),(30.2,1.6,64)]
def cool(c,d,bpm=100,cap=2,b0=0,tb=None,v=1,rnd=7):
    """cap: 0 baix · 1 +escombretes · 2 +Rhodes · 3 +vibràfon (nombre o funció del temps)"""
    T=tb or (lambda b:b*60/bpm); f=cap if callable(cap) else (lambda t:cap); r=np.random.default_rng(rnd+b0); k=0
    while T(k)<d:
        t=T(k); s=T(k+1)-t; q=(k+b0)%4; B=(k+b0)//4; R,A,m3=CH[B%8]; R2=CH[(B+1)%8][0]; n=f(t)
        w=[R,R+m3 if B%2 else R+7,R+7 if B%2 else R+12 if R<41 else R+m3,R2+(1 if R2<R+7 else -1)][q]
        c.n('baix',t,s*.96,w,int((92 if q%2==0 else 84)*v))
        if q==3 and B%2: c.n('baix',t+s*SW,s*.3,w,58)
        if n>=1:
            c.d(t,40 if q%2==0 else 38,int((34 if q%2==0 else 46)*v)); c.d(t,51,int((30 if q%2==0 else 40)*v))
            if q%2: c.d(t+s*SW,51,26); c.d(t,44,34)
        if n>=2:
            pat=B%4
            if q==0 and pat in(0,2): c.n('ep',t+.01,s*1.5,A,int(56*v))
            if q==1 and pat in(0,1,3): c.n('ep',t+s*SW,s*(1.9 if pat==1 else .5),A,int(50*v))
            if q==3 and pat==2: c.n('ep',t+s*SW,s*.9,CH[(B+1)%8][1],int(48*v))
        if n>=3:
            for o,l,m in MV:
                x=o-((k+b0)%32)
                if 0<=x<1: c.n('vib',t+x*s,l*s,m,int((60+r.integers(0,8))*v))
        k+=1
TX=[(0,.75,69),(.75,.25,70),(1,.5,69),(1.5,.5,68),(2,1.4,65),(3.5,.5,62),(4,.75,64),(4.75,.25,65),(5,.5,64),(5.5,.5,61),(6,1.8,62),(8,.75,69),(8.75,.25,72),(9,.5,70),(9.5,.5,67),(10,1.4,65),(11.5,.5,64),(12,.75,61),(12.75,.25,64),(13,.5,70),(13.5,.5,69),(14,1.8,62)]
HB=[(38,45,[53,57,60,64]),(37,45,[52,55,58,61]),(43,38,[53,58,62,65]),(38,45,[53,57,60,64])]
def bossa(c,d,bpm=112,mel='vib',b0=0,v=1,tr=0,perc=1):
    """la toxina: bossa amb guitarra de niló; el mateix motiu de sempre, ara a cau d'orella"""
    s=60/bpm
    for B in range(int(d/(4*s))+1):
        a,b,A=HB[(B+b0//4)%4]
        for o,m,w in((0,a,84),(1.5,b,66),(2,b,76),(3.5,a,60)): (B*4+o)*s<d and c.n('baix',(B*4+o)*s,s*(1.3 if o in(0,2) else .45),m+tr,int(w*v))
        for o in(0,1.5,2.5): (B*4+o)*s<d and c.n('niló',(B*4+o)*s,s*.7,[x+tr for x in A],int(54*v))
        if perc:
            for o in np.arange(0,4,.5): (B*4+o)*s<d and c.d((B*4+o)*s,42 if o%1 else 40,int((22 if o%1 else 28)*v))
            for o in(0,1.5,3): (B*4+o)*s<d and c.d((B*4+o)*s,37,int(30*v))
    if mel:
        for o,l,m in TX:
            if b0<=o and (o-b0)*s<d: c.n(mel,(o-b0)*s,l*s*1.1,m+tr+(0 if mel=='vib' else -12),int(66*v))
FOSC=[[38,45,53,60,64],[34,46,53,57,62],[43,50,58,62,64],[33,45,55,58,61]]; CLAR=[[41,48,57,60,64,67],[38,45,57,60,65],[34,46,57,62,65],[36,48,58,62,64]]
def ambient(c,d,mood=FOSC,comp=3.4,notes=1,v=1,b0=0,piano='piano'):
    """coixí càlid, acords que respiren i notes soltes de piano o vibràfon"""
    r=np.random.default_rng(int(d*10)+b0); k=0
    while k*comp<d:
        t=k*comp; A=mood[(k+b0)%4]; l=min(comp*1.15,d-t+.6); c.n('pad',t,l,A[1:],int(46*v)); c.n('ep',t+.02,l,A[1:],int(44*v)); c.n('baix',t,l*.8,A[0],int(62*v))
        if notes:
            for o in(.28,.52,.78): 
                x=t+comp*(o+r.uniform(-.03,.03)); x<d-.15 and c.n(piano,x,1.6,int(A[2+r.integers(0,len(A)-2)])+12,int((52+r.integers(-6,8))*v))
        k+=1
def pols(c,d,bpm=118,v=1,tr=0,ac=1):
    """tensió sense estridències: contrabaix repetit, escombretes i un Rhodes greu"""
    s=60/bpm/2; L=[38,38,45,38,41,38,44,43]; k=0
    while k*s<d:
        c.n('baix',k*s,s*.8,L[k%8]+tr,int((90 if k%4==0 else 70)*v)); c.d(k*s,42,int((34 if k%2==0 else 22)*v)); (k%4==2) and c.d(k*s,38,int(46*v)); (k%8 in(0,3)) and ac and c.n('ep',k*s,s*1.6,[x+tr for x in(53,56,60,64)],int(50*v)); k+=1
def nota(L): return lambda c,d:[c.n(i,t,l,m,v) for i,t,l,m,v in L]
P=posa; CO,AM=.85,.62
# ───── 0
P(0,H('0.0',4.75),lambda c,d:cool(c,d,104,lambda t:2 if t<.5 else 3),CO,cinta=(H('0.0',2.9),1.75),cua=.1)
P(H('0.1',-.05),H('0.1',1.15),nota([('ep',0,1.1,[57,60,64,67],58),('vib',.1,.7,76,56),('vib',.34,.7,79,56)]),.6)
P(H('0.1',1.15),H('0.2',-.1),lambda c,d:ambient(c,d,FOSC,3,0),AM,a=.08)
P(F('0.3',.35),F('0.3',1.25),nota([('ep',0,1.2,[53,57,60,64],50),('vib',.3,.5,69,54),('vib',.62,.7,65,48)]),.45)
# ───── 1 · la duana
g0=F('0.3',1.35); P(g0,F('1.3',.1),lambda c,d:cool(c,d,104,lambda t:1 if t<2.6 else 2 if t<H('1.0')-g0 else 3 if t<H('1.0')-g0+1.9 else 2),CO,a=.2)
P(F('1.3',.2),H('1.4',.5),lambda c,d:bossa(c,d,118),.9)
P(H('1.5'),H('1.9'),lambda c,d:[c.n('baix',H(k)-H('1.5')+.45,.8,m,80) for k,m in(('1.5',38),('1.6',44),('1.7',41),('1.8',45))],.42)
P(H('1.9',-.02),H('1.10',-.35),lambda c,d:cool(c,d,108,2,b0=4),CO,cua=.12)
P(H('1.10',-.02),H('1.10',.7),nota([('piano',0,1.4,[33,45,55,61,64],72),('baix',0,1.2,33,86)]),.62,cua=.6)
# ───── 2 · l'alarma i el cervell
P(F('1.10',.3),H('2.2',-.05),lambda c,d:pols(c,d,132),.72); P(H('2.2',.38),H('2.3',-.2),lambda c,d:bossa(c,d,132),.78)
P(H('2.3',-.1),H('2.3',2.15),lambda c,d:ambient(c,d,FOSC,2.4,1,b0=3),AM,a=.06); P(H('2.3',2.15),H('2.4',-.45),lambda c,d:(pols(c,d,144),[c.n('vib',i*.21,.4,m,48+i) for i,m in enumerate((62,65,69,72,65,69,72,76,69,72,76,79)) if i*.21<d]),.72)
P(H('2.4',-.42),H('3.0a',-.1),lambda c,d:cool(c,d,112,2,b0=12),.72); P(H('3.0a',.7),H('3.0',-.25),nota([('piano',0,1,[38,50,56,60],64),('baix',0,.9,38,80)]),.5)
# ───── 3 · l'evacuació
def saliva(c,d):
    ambient(c,d,CLAR,2.1,0); [c.n('vib',i*.262,.9,[65,69,72,76,79,76,72,69][i%8]-(2 if i//8%2 else 0),44) for i in range(int(d/.262))]
P(H('3.0',-.2),H('3.1',-.16),saliva,AM,a=.1); P(H('3.1',-.15),H('3.2',-.25),lambda c,d:cool(c,d,104,3,b0=16),CO)
t3=F('3.2',.12); P(H('3.2',.62),t3,lambda c,d:[c.d(t,38,16+int(40*t/d)) for t in np.arange(0,d,.06)],.45,cua=.05)
P(t3,t3+1.12,lambda c,d:([c.n('baix',i*.09,.1,38+i,88) for i in range(12)],[c.n('ep',i*.18,.2,[53+i,57+i,60+i],58) for i in range(6)],[c.d(i*.09,38,44) for i in range(12)]),.8,z=.05,cua=.1)
P(H('3.5',-.25),H('3.7',-.05),lambda c,d:cool(c,d,96,2,b0=8),.72); P(H('3.7',.25),H('4.0',-.42),lambda c,d:bossa(c,d,112),.82)
# ───── 4 · d'on ve
P(H('4.0',-.38),H('4.1a',-.3),lambda c,d:ambient(c,d,CLAR,2.3,1),AM+.05,a=.1); P(H('4.1a',-.25),H('4.1',-.2),lambda c,d:bossa(c,d,104,mel='git',b0=0),.74)
P(H('4.1',-.1),H('4.2',1.7),lambda c,d:cool(c,d,120,2),.8); P(H('4.2',1.72),F('4.2',.05),lambda c,d:bossa(c,d,120,b0=8),.85); P(H('4.4',-.05),F('4.4',.5),lambda c,d:bossa(c,d,120,b0=4),.72)
# ───── 5 · el fetge
P(H('5.0',-.5),H('5.0',2.9),lambda c,d:ambient(c,d,CLAR,1.8,1,piano='vib'),AM+.05,a=.12); P(H('5.0',2.95),F('5.0',.1),lambda c,d:ambient(c,d,FOSC,3,1),AM,a=.1,cua=.4)
t51=H('5.1',-2.66); P(H('5.1a',-.3),t51-.08,lambda c,d:bossa(c,d,96,mel='vib',v=.9),.74,a=.15)
P(t51,t51+2.55,lambda c,d:cool(c,d,120,2,b0=4),CO,cinta=(1.42,1.1),cua=.1)
P(H('5.1'),H('5.2',-.35),lambda c,d:(c.n('pad',0,d,[38,45,50],44),[c.n('baix',x,1.1,38,62) for x in np.arange(.6,d,1.25)],c.n('vib',F('5.1')-H('5.1')+1.1,1.4,68,46)),.42,a=.5)
def piles(c,d):
    cau=2.85; [c.n('vib',i*.26,.7,[65,69,72,76,74,72,69,67][i%8],52) for i in range(int(cau/.26))]; [c.n('ep',i*1.04,1.1,a,48) for i,a in enumerate(([53,57,60,64],[50,53,57,62],[52,55,58,62]))]; [c.n('baix',i*1.04,.95,m,74) for i,m in enumerate((38,46,45))]
    [c.n('ep',cau+.35+i*.11,.3,72-i*2,50-i*2) for i in range(12)]; c.n('baix',cau+.4,1.8,33,70)
P(H('5.2',-.18),H('5.3',-.8),piles,.62); P(H('5.3',.0),H('5.4',-.15),lambda c,d:cool(c,d,88,1),.55)
P(H('5.4',.15),H('5.5',-.18),lambda c,d:(c.n('pad',0,d,[38,50,57,60,64],66),c.n('corda',.1,d,[50,57,65],50),c.n('piano',.1,1.5,[38,45],64)),.72,a=.3)
tb0=F('5.5',.12); S_=np.arange(0,4,.002); fb=1.05*S_+.36*S_*S_
P(tb0,H('5.6',-.13),lambda c,d:cool(c,d,0,lambda t:0 if t<.6 else 1 if t<1.15 else 3,tb=lambda b:float(np.interp(b,fb,S_))),CO)
P(H('5.6',-.12),H('5.8',-.36),lambda c,d:(c.n('pad',0,d,[38,45,53,56],48),[(c.n('baix',t,.2,38,80),c.n('baix',t+.22,.2,38,58)) for t in np.arange(.15,d-.1,.82)]),.5,a=.15)
P(H('5.8',-.35),H('5.9',-.15),lambda c,d:ambient(c,d,FOSC,1.6,1,b0=1),AM,a=.15)
P(H('5.9',-.14),H('5.12',-.1),lambda c,d:cool(c,d,0,2,tb=lambda b:b*.56+.014*b*b),.62); P(F('5.12',-.15),F('5.12',.3),nota([('baix',0,1.2,33,84),('piano',0,1.2,[33,45],56)]),.5,cua=.8)
# ───── 6 · la pregunta
def misteri(c,d):
    a=H('6.0')-F('5.12',.3); c.n('pad',0,d,[38,45,53],40); [c.n('vib',t,1.5,m,52) for t,m in((a,62),(a+.6,65),(a+1.2,69),(a+1.8,68))]; c.n('ep',a+2.2,d-a-2,[49,55,58,64],54); c.n('baix',a+2.2,1.6,45,74); [c.d(t,37,24) for t in np.arange(.3,a+2,.5)]
P(F('5.12',.3),H('6.1',-.46),misteri,.52,a=.2); P(H('6.1',-.45),H('6.4',2.0),lambda c,d:cool(c,d,84,3,b0=0),.72); P(F('6.4',-.05),F('6.4',.4),nota([('piano',0,1.5,[38,50,57,61,64],66),('baix',0,1.3,38,80)]),.55,cua=.8)
# ───── 7 · la pista
P(H('7.0',-.6),H('7.0',4.6),lambda c,d:bossa(c,d,108,mel=None),.68,a=.12); P(H('7.0',3.28),H('7.0',4.6),lambda c,d:[c.n('vib',o*.52,l*.55,m,62) for o,l,m in TX if o*.52<d],.5)
P(H('7.0',4.62),H('7.0',5.9),nota([('piano',0,1.3,[33,45,55,58,61],66),('baix',0,.9,33,84)]),.55)
P(H('7.1',-.25),H('7.1',2.6),lambda c,d:ambient(c,d,CLAR,1.7,1,piano='vib'),AM,a=.1); P(H('7.1',2.62),H('7.2',-.36),lambda c,d:bossa(c,d,92,mel='git',v=.9),.66)
P(H('7.2',-.3),H('7.3',-.15),lambda c,d:cool(c,d,88,0),.45); P(H('7.4',-.1),F('7.4',-.1),lambda c,d:cool(c,d,92,2,b0=4),.5); P(H('7.5',-.25),F('7.5',.3),lambda c,d:ambient(c,d,FOSC,2.1,1,piano='vib'),AM,a=.1)
# ───── 8 · torna la llum
P(H('8.0',-.35),H('8.0',2.05),lambda c,d:(c.n('pad',0,d,[38,50,57,64],50),[c.n('piano',i*.27,.9,m,46+3*i) for i,m in enumerate((50,57,62,64,69,72,74,76,81))]),.6,a=.1)
tL=F('8.0',.32); P(tL,H('8.2',-.08),lambda c,d:cool(c,d,126,3),.95); P(F('8.2',1.1),F('8.2',1.45),nota([('baix',0,.25,45,84),('baix',.24,.5,38,86)]),.5)
P(H('8.3a',-.1),H('9.0',-.65),lambda c,d:(cool(c,d,108,3,b0=24),c.n('pad',0,d,[53,57,60,65],40)),.8,a=.1)
# ───── 9 · el protocol: un sol tema, sense talls, perquè se senti la regla
P(H('9.0',-.55),H('9.1',-.16),lambda c,d:cool(c,d,96,2,b0=16),.66); z0=H('9.1',-.14); P(z0,H('9.9',-.32),lambda c,d:cool(c,d,104,lambda t:2 if t<H('9.2')-z0 else 1 if t<H('9.4')-z0 else 2 if t<H('9.7')-z0 else 3 if t<H('9.8')-z0 else 2),.7)
P(H('9.9',-.3),H('9.10',-.32),lambda c,d:(ambient(c,d,FOSC,2.2,1),[c.n('baix',t,.5,38,62) for t in np.arange(0,4.3,.86)]),AM,a=.1); P(H('9.10',-.3),H('10.0',-.52),lambda c,d:cool(c,d,96,2,b0=8),.66)
# ───── 10 · el bucle
P(H('10.0',-.5),H('10.3',-.1),lambda c,d:cool(c,d,104,lambda t:1 if t<1.9 else 2),.78); P(H('10.4',-.1),H('10.5',-.05),lambda c,d:cool(c,d,104,1,b0=8),.6); P(H('10.5',.5),H('10.5',.9),nota([('piano',0,1,[38,45,56],70),('baix',0,.8,38,86)]),.6)
P(H('10.6',-.95),H('10.6',-.02),lambda c,d:bossa(c,d,120,mel='git'),.7)
def adeu(c,d): cool(c,d-1.7,112,3); [c.n(i,d-1.65,1.6,m,v) for i,m,v in(('ep',[53,57,60,64],58),('vib',[76,81],52),('baix',38,84),('pad',[50,57,64],44))]
P(F('10.6',.2),DUR-.05,adeu,.9,z=.6,cua=0)
OUT=OUT[:,:N]; OUT=sg.sosfilt(sg.butter(2,5000/(SR/2),'low',output='sos'),sg.sosfilt(sg.butter(2,45/(SR/2),'high',output='sos'),OUT,axis=1),axis=1); np.save(D/'musica.npy',OUT.astype(np.float32))
x=OUT.mean(0); X=np.abs(np.fft.rfft(x[:SR*120])); fr=np.fft.rfftfreq(SR*120,1/SR); w=int(.5*SR); e=[20*np.log10(np.sqrt((OUT[:,i:i+w]**2).mean())+1e-5) for i in range(0,N-w,w)]
print('trossos',len(LOG),'· silenci %',round(100*np.mean(np.array(e)<-50)),'· centre espectral',round((X*fr).sum()/X.sum()),'Hz · energia > 2 kHz %',round(100*(X[fr>2000]**2).sum()/(X**2).sum(),2),'· pic',round(float(np.abs(OUT).max()),2))
