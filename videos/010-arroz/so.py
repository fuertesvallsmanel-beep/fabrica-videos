"""So del 010: veus + efectes lligats als plans i a les frases + ambient + música composta (musica.py). Surt mix_n.wav (−14 LUFS)."""
import sys,pathlib,subprocess,json,numpy as np,scipy.signal as sg,scipy.io.wavfile as wf
D=pathlib.Path(__file__).resolve().parent; RT=D.parents[1]; sys.path.insert(0,str(RT/'motor3d')); import so3d as Q
SR=Q.SR; nz,T,bp,sw,fade,add,K=Q.nz,Q.T,Q.bp,Q.sw,Q.fade,Q.add,Q.KIND; rng=np.random.default_rng(11)
# generadors d'efectes del 007 (només les funcions)
src=(D.parent/'007-gemelos-caric/so.py').read_text(); a=src.index('def soroll_lent'); b=src.index('W,Z,PO,TH'); exec(src[a:b]); exec(src[src.index('W,Z,PO,TH'):src.index('# ───── ambient')])
v=np.load(D/'voice.npy').astype(float); SV=44100
if SR!=SV: v=sg.resample_poly(v,SR,SV)
n=len(v); fx=np.zeros(n+8*SR); am=np.zeros(n+8*SR); PL=json.loads((D/'plans.json').read_text()); PT={p[0]:p[1] for p in PL}; DU={p[0]:p[2] for p in PL}; TT={s_['k']:s_ for s_ in json.loads((D/'seq.json').read_text())['seq']}
H=lambda k,d=0:TT[k]['t0']+d; F=lambda k,d=0:TT[k]['t1']+d
def posa_(t,x,g,b):
    x=np.asarray(x,float); m=np.abs(x).max()
    if m==0: return
    x=x/m*g; i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x)]+=x
s=lambda t,x,g=.3: posa_(t,x,g,fx)
p=lambda k,o,x,g=.3: posa_(PT[k]+o,x,g,fx)
# ───── sons propis
def segell(): return add((0,TH()),(0,cop_os()*.6),(.05,paper()*.25))
def gra(): return fade(sw(900,500,.03,.6,60)+bp(nz(.03),2000,8000)*np.exp(-T(.03)*120),.001,.005)
def arcada(d=.5): t=T(d); f=np.interp(t,[0,d*.3,d],[120,190,80]); return fade(bp(sg.sawtooth(2*np.pi*np.cumsum(f*(1+.06*np.sin(2*np.pi*23*t)))/SR),150,1400)*np.hanning(len(t))+.3*bp(nz(d),200,1500)*np.hanning(len(t)),.02,.08)
def persiana(d=.3): return fade(bp(nz(d),400,5000)*(.5+.5*np.sign(np.sin(2*np.pi*34*T(d))))+.5*bp(nz(d),60,300),.01,.03)
def xip(): return fade(sw(1500,2200,.07,.5,20),.003,.02)
def cla2(f=1760): return fade(np.sin(2*np.pi*f*T(.09))*np.exp(-T(.09)*30),.002,.02)
def timbre(f,d=.7): t=T(d); return fade((np.sin(2*np.pi*f*t)+.22*np.sin(2*np.pi*2*f*t)*np.exp(-t*9)+.06*np.sin(2*np.pi*3.9*f*t)*np.exp(-t*22))*np.exp(-t*5.5),.006,.1)
# alarma: dues notes suaus de vibràfon, com un avís d'ascensor (Manel, 1/01, 22:01: «quan sona l'alarma molesta»). Mai ona quadrada ni sirena
def alarma_(d,pas_=.571): return add(*[(k*pas_,timbre((523.25,440)[k%2])) for k in range(max(1,int(d/pas_)))])
def espurna_s(f=900): return timbre(f,.16)
def foc(d): return fade(bp(nz(d),200,1200)*(.6+.4*soroll_lent(d,8))+espurna(d,40)*1.2,.1,.15)
def pop(): return fade(bp(nz(.06),1500,8000)*np.exp(-T(.06)*70)+sw(900,300,.06,.5,40),.001,.02)
def xiula(f0,f1,d): return fade(np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,int(d*SR))*(1+.012*np.sin(2*np.pi*6*T(d))))/SR),.02,.05)
def vomit(d): return fade(bp(nz(d),150,2600)*(.6+.4*np.abs(soroll_lent(d,22)))+.5*K['splash']()[:int(d*SR)] if len(K['splash']())>=int(d*SR) else bp(nz(d),150,2600)*(.6+.4*np.abs(soroll_lent(d,22))),.03,.1)
def roda(d,f): t=T(d); Fq=np.array([f(x) for x in t[::400]]); Fq=np.interp(t,t[::400],Fq); ph=np.cumsum(Fq)/SR; return fade(np.sin(2*np.pi*ph*22)*.35+bp(nz(d),800,4000)[:len(t)]*(.5+.5*np.sin(2*np.pi*ph*2))**4,.05,.1)
# ───── ambient per lloc
i=0
while i<len(PL):
    j=i
    while j+1<len(PL) and PL[j+1][3]==PL[i][3]: j+=1
    a_,b_,l=PL[i][1],PL[j][1]+PL[j][2],PL[i][3]; d=max(.4,b_-a_)
    if l in('dins','alarma','fetge','bici','tempesta'):
        posa_(a_,fade(bp(nz(d),60,260)*(1+.3*soroll_lent(d,.7)),.1,.1),.045,am); t=a_+.4
        while t<b_-.3: posa_(t,DR(),.035+.04*rng.random(),am); t+=.7+1.6*rng.random()
        if d>3 and l=='dins': posa_(a_+d*.45,budells(1.1),.07,am)
    if l=='casa': posa_(a_,fade(bp(nz(d),150,700)*.5,.1,.1),.02,am)
    if l=='hosp':
        posa_(a_,fade(bp(nz(d),120,420),.1,.1),.03,am); t=a_+.3
        while t<b_-.1: posa_(t,cla2(988),.06,am); t+=.82
    if l=='sala': posa_(a_,fade(bp(nz(d),120,420)*.6+.15*np.sin(2*np.pi*147*T(d)),.08,.08),.05,am)
    if l=='sang':
        t=a_
        while t<b_: posa_(t,Q.heartb(),.3,am); t+=.5
    if l=='vent': posa_(a_,vent(d),.08,am)
    if l=='foc': posa_(a_,foc(d),.15,am)
    if l=='fosc': posa_(a_,fade(bp(nz(d),40,140),.2,.1),.05,am)
    if l=='nervi': posa_(a_,fade(bp(nz(d),300,2500)*np.linspace(.3,1,int(d*SR)),.1,.05),.07,am)
    i=j+1
# ───── 0 sopar
for k in range(11): s(.25+k*.24+.05*rng.random(),cla2(2300+900*rng.random()),.05)
s(H('0.0',1.55),segell(),.55); p('verds',.02,xip(),.1); [p('verds',.1+k*.085,K['tick'](),.16) for k in range(12)]; [p('verds',.28+.2*k,inflat(.22,.8+.12*k),.22) for k in range(5)]; [p('verds',1.42+.07*k,arcada(.42),.24) for k in range(5)]; [p('verds',1.5+.09*k,K['tick'](),.3) for k in range(11)]; [p('verds',1.55+o,W(),.2) for o in(0,.12,.35)]
[p('quatre',.1+o,salt(420+60*k),.24) for k,o in enumerate((0,.12,.22,.32))]; [p('escaner',.1+k*.35,cla2(1320),.09) for k in range(5)]; [p('escaner',.55+k*.07,K['zap'](),.08) for k in range(5)]; p('escaner',1.05,add((0,Q.boom()),(0,fade(sw(500,60,.7,.5,3),.01,.2))),.45)
s(H('0.2',.02),W(),.12); s(F('0.3',.45),W(),.16); s(F('0.3',1.0),paper(),.16)
# ───── 1 duana
t0=PT['pluja']-.15; [s(t0+k*.07+.42,gra(),.05+.07*rng.random()) for k in range(34)]; s(H('1.0',-.05),pas(),.15)
[s(H('1.2')+o,SQ(.12),.3) for o in(-.3,-.02)]; s(H('1.3',.22),segell(),.75); s(H('1.3',.35),ding(1568,.5),.12)
p('paraigua',.05,xiula(1500,700,1.3),.06); p('paraigua',1.35,TH(),.25); p('paraigua',1.55,add((0,W()*.5),(.05,clac()*.6)),.16)
s(H('1.6',-.32),W(),.2); s(H('1.6',.34),W(),.12); s(H('1.7'),fade(bp(nz(.4),400,2500)*np.hanning(int(.4*SR)),.05,.1),.13); s(H('1.8',-.32),W(),.2); s(H('1.8',.5),fade(bp(nz(.35),400,2500)*np.hanning(int(.35*SR))[::-1],.01,.1),.14)
s(H('1.9',.5),W(),.16); s(H('1.9',.62),segell(),.85); s(H('1.10',-.02),add((0,Q.boom()),(0,K['no']()*.6)),.5)
# ───── 2 alarma
s(PT['alarma']+.14,alarma_(H('2.0',.1)-PT['alarma']),.15); [s(PT['alarma']+.14+k*.571,clac(),.05) for k in range(3)]; [p('alarma',k*.11,pas(),.22) for k in range(7)]
s(H('2.2',.35),W(),.12); p('toxina',.5,esquinc(),.26); p('toxina',1.2,segell(),.35); p('nervi',0,sw(200,800,1.9,.5),.07); [p('nervi',k*.26,espurna_s(620+55*k),.07) for k in range(7)]; p('al cervell',.33,add((0,timbre(784)*.8),(0,Q.boom()*.6)),.5)
s(H('2.4',-.38),alarma_(.58),.06); s(H('2.4',1.55),W(),.15); s(H('2.4',1.62),add((0,TH()),(0,clac()),(0,Q.boom()*.5)),.75); s(H('2.5',-.1),fade(bp(nz(.12),1200,3500),.005,.03),.14); s(H('2.6',.0),fade(bp(nz(.1),1200,3500),.005,.03),.1)
# ───── 3 evacuació
[p('boca',.5+k*.17,DR(),.14) for k in range(9)]; p('boca',.9,K['pour'](),.3); p('boca',1.9,K['bubble'](),.2); p('boca',2.55,ding(1318,.7),.16); p('que be cocino',.2,K['pour'](),.16); [p('que be cocino',.6+k*.5,DR(),.16) for k in range(5)]
s(H('3.2',.9),tro(1.1),.45); s(F('3.2',.1),add((0,Q.boom()),(0,vomit(1.1))),.85); s(F('3.2',.1),fade(sw(160,900,1.1,.6),.03,.1),.22); [s(F('3.2',.15)+k*.05,gra(),.14) for k in range(20)]; p('y el dos',.0,TH(),.5); [p('y el dos',.58+k*.28,gra(),.22) for k in range(3)]
[p('salio todo',.1+k*.45,fade(bp(nz(.28),1500,7000)*np.hanning(int(.28*SR)),.02,.05),.14) for k in range(4)]; s(H('3.7',-.25),SQ(.3),.3); s(H('3.7',.95),add((0,SQ(.35)),(.25,TH()*.6)),.4)
# ───── 4
p('austria',.28,segell(),.8); [p('estava fregit',k*.8,add((0,cop_met()*.5),(.1,fade(bp(nz(.4),2500,9000)*np.exp(-T(.4)*5),.01,.1))),.16) for k in range(3)]
[p('bacteris',.75+o,add((0,pop()),(0,PO()*.7)),.42) for o in(0,.1,.3,.45,.6)]; p('bacteris',.1,foc(1.6),.25); p('toxina al sol',.3,beu(),.2); s(H('4.2',2.8),W(),.18); [s(H('4.2',3.05)+k*.15,K['tick'](),.14) for k in range(12)]; s(H('4.2',4.7),ding(1760,.5),.2)
p('dues vegades',.55,add((0,W()),(0,xiula(600,1200,.35)*.3)),.25); p('dues vegades',1.33,add((0,cop_met()),(0,TH()*.6)),.35); s(H('4.4',.15),cla2(2637),.14)
# ───── 5 fetge
[s(H('5.0',1.1)+.16*k+.4,pas(),.18) for k in range(4)]; [s(H('5.0',2.3)+k*.09,pas(),.13) for k in range(13)]
t1=PT['entra xiulant']; [s(t1+.1+k*.31,pas(),.2) for k in range(5)]; [s(t1+a_,xiula(f,g_,d_),.10) for a_,f,g_,d_ in((.1,1150,1400,.22),(.4,1400,1200,.18),(.66,1200,1600,.25),(1.0,1600,1350,.25))]; [s(t1+1.45+k*.085,pop(),.3) for k in range(11)]; s(t1+2.08,add((0,TH()),(0,cop_met()*.6)),.45)
dk=F('5.1',.09); s(dk,clac(),.35); s(dk+.1,W(),.12); s(dk+.75,W(),.18); s(dk+1.2,ding(660,.5),.08)
p('piles',.1,xip(),.08); [p('piles',.1+k*.19,xip(),.05) for k in range(13)]; c=H('5.2',2.95); s(c+.2,add((0,clac()),(0,K['zap']()),(0,PO())),.5); [s(c+.35+k*.055,fade(sw(1200-50*k,500-20*k,.09,.5,10),.003,.03),.13) for k in range(15)]; s(c+.4,fade(sw(300,40,1.0,.5,2),.01,.3),.35)
[p('derrapa',.05+k*.09,pas(),.28) for k in range(5)]; p('derrapa',.48,fade(bp(nz(.35),1800,6000)*(1+np.sign(np.sin(2*np.pi*60*T(.35)))),.01,.15),.28); p('quantes',.25,add((0,fade(sw(400,70,1.0,.5),.05,.3)),(0,W())),.35)
p('tu pedalea',.16,add((0,TH()),(0,cop_met())),.5); p('tu pedalea',.2,roda(.45,lambda x:3*(1-x*2)+.3),.2); d=DU['pedaleja']; p('pedaleja',0,roda(d,lambda x:1.2+1.1*x),.24); [p('pedaleja',.1+k*.476,TH(),.16) for k in range(5)]; p('pedaleja',0,zumzum(d),.05)
p('sang',0,K['pour'](),.3); p('sang',.35,SQ(.2),.3); p('sang',.75,segell(),.35); [p('sang',1.5+.1*k,fade(sw(600,200,.3,.4),.02,.05),.15) for k in range(3)]; [p('que ningu punxi',k*.38,ST(),.16) for k in range(4)]; p('metges',.5,paper(),.16); [p('metges',k*.15,pas(),.1) for k in range(3)]
for k in('desallotjar','no sento les cames'): p(k,0,roda(DU[k],lambda x:1.75 if k[0]=='d' else 2.3),.13)
[p('no sento les cames',.2+o,arcada(.28),.07) for o in(0,2.0)]; s(H('5.12',-.3),W(),.2)
# ───── 6
t6=PT['per que ell']; a_=H('6.0',1.15); [s(a_+k/8.5,K['tick'](),.28) for k in range(int((H('6.0',2.15)-a_)*8.5))]; s(H('6.0',2.2),add((0,clac()),(0,Q.boom()*.8)),.5); s(H('6.0',2.28),TH(),.3)
p('dijiste algo',0,roda(DU['dijiste algo'],lambda x:1.2),.09); [p('dijiste algo',k*.13,pas(),.18) for k in range(4)]; s(H('6.3',.3),W(),.18); s(F('6.4',-.12),Q.boom(),.5)
# ───── 7
p('al mati',.1,add((0,ding(784,.6)),(.18,ding(988,.6))),.07); s(H('7.0',2.3),beu(),.14); p('cucharadita',.0,cop_met(),.2); p('cucharadita',.45,W(),.14); p('i va vomitar',0,inflat(.35,1.1),.3); [p('i va vomitar',.5+k*.085,pas(),.28) for k in range(8)]; s(H('7.0',5.6),add((0,clac()),(.15,arcada(.6))),.22)
[p('descansa',.2+k*.1,K['tick'](),.14) for k in range(14)]; s(H('7.1',1.5),ding(1568,.5),.14); p('i sopa',.75,add((0,PO()),(.1,W()*.4)),.3); s(F('7.4',.1),add((0,clac()),(.1,fade(np.sin(2*np.pi*2100*T(.25)),.01,.1)*.25)),.25)
s(H('7.5',.78),W(),.16); [s(H('7.5',.78+o),PO(),.26) for o in(.08,.16)]; s(H('7.5',4.05),W(),.14); s(H('7.5',1.2),add((0,PO()),(0,cla2(2000))),.35); s(H('7.5',2.75),segell(),.5); s(H('7.5',4.15),ding(440,.8),.14)
# ───── 8
[p('cinc dies',k*.47,add((0,clac()*.6),(0,ding(880+110*k,.3)*.5)),.24) for k in range(5)]; t8=H('8.0',2.5); [s(t8+o,K['zap'](),.22) for o in(0,.2,.4)]; [s(t8+o,zumzum(.1),.14) for o in(0,.2,.4)]
tL=F('8.0',.32); [s(tL+.1+k*.06,add((0,pop()*.5),(0,ding(784+70*k,.25)*.4)),.2) for k in range(12)]; s(tL,roda(H('8.2')-tL,lambda x:1.7),.14); s(H('8.2',.8),beu(),.14); c8=F('8.2',.32); s(c8,W(),.3); s(c8+.42,add((0,TH()),(0,Q.boom()*.7),(.1,cop_met()*.5)),.8); [s(c8+.55+k*.11,cop_met(),.12-.03*k) for k in range(3)]; s(c8+.9,TH(),.2)
p('recuperat',.1,fade(bp(nz(2.6),900,6000)*(.7+.3*soroll_lent(2.6,22))*np.exp(-T(2.6)*.8),.05,.5),.16); [p('recuperat',k*.15,TH(),.1) for k in range(14)]; s(H('8.3',.95),ding(1318,.9),.2)
# ───── 9
p('la nevera',0,add((0,K['stretch']()*.4),(.05,fade(bp(nz(.3),300,2000)*np.hanning(int(.3*SR)),.03,.1))),.24); p('la nevera',0,zumzum(DU['la nevera']),.04); s(H('9.0',-.25),PO(),.22); [s(H('9.0',o),paper(),.3) for o in(.95,1.4)]; s(H('9.0',.95),TH(),.3); s(H('9.0',2.2),W(),.2); s(H('9.0',2.4),K['no'](),.14)
[s(H('9.1',o+.1),add((0,TH()),(0,paper()*.5),(0,cop_os()*.5)),.5) for o in(.95,2.5,4.05)]; [s(H('9.1')+o+k*.12,pas(),.1) for o in(.1,1.75,3.3) for k in range(4)]
p('arriba arros',.48,add((0,gra()),(0,TH())),.4); [p('arriba arros',.48+o,gra(),.2) for o in(.35,.6)]; s(H('9.6',-.05),add((0,cla2(1760)),(.1,cla2(2200))),.18); s(H('9.7'),W(),.16); s(H('9.8',1.35),PO(),.25); [s(H('9.8',.75)+k*.16,fade(bp(nz(.09),2500,8000)*np.hanning(int(.09*SR)),.01,.02),.07) for k in range(20)]; s(H('9.8',3.1),segell(),.35)
[s(H('9.9',o-.12),add((0,W()),(.12,TH())),.35) for o in(0,1.55,2.3,3.1)]; s(H('9.9',4.12),segell(),.7); s(H('9.9',4.25),alarma_(1.2,.42),.12); s(H('9.9',4.62),W(),.22); [s(H('9.9',4.9+o),TH(),.34) for o in(0,.3,.6)]; p('el meu frigorific',.3,W(),.1); s(H('9.11',.95),add((0,PO()),(0,cla2(1568))),.3)
# ───── plans nous (narrador afegit)
p('entrada',.12,W(),.22); p('entrada',.5,W(),.16); s(H('1.0a',2.95),segell(),.4); s(H('1.0a',3.67),segell(),.4); s(H('3.0a',.75),segell(),.5)
[p('es queda',.15+.34*k,pas(),.13) for k in range(4)]; p('es queda',1.6,W(),.14); [p('fabrica',.25+.16*k,PO(),.2) for k in range(3)]; [s(H('4.1a',2.4+.2*k),K['tick'](),.16) for k in range(9)]; s(H('4.1a',4.1),add((0,PO()),(0,cla2(1400))),.34)
p('per la sang',0,K['bubble'](),.16); p('per la sang',1.6,K['bubble'](),.12); s(H('5.1a',2.5),add((0,W()),(.1,TH())),.3)
# ───── 10
p('pasta',.05,add((0,SQ(.4)),(.2,SQ(.3))),.3); [p('pasta',.5+k*.3,SQ(.15),.1) for k in range(6)]; p('dimarts',.2,SQ(.15),.18); s(H('10.4',-.08),paper(),.28); s(H('10.5',.4),add((0,clac()),(0,cop_met())),.35); s(H('10.5',.5),persiana(.22),.55); s(H('10.5',.7),add((0,Q.boom()),(0,TH()),(0,cop_met())),.95)
[p('ha tornat',.08+k*.24,pas(),.16) for k in range(4)]; s(F('10.6',.4),add((0,persiana(.2)*.5),(.15,TH())),.3); s(F('10.6',.6),W(),.14); s(F('10.6',1.35),arcada(.3)*.5,.05)
fx=fx[:n]; am=am[:n]
m=np.load(D/'musica.npy').astype(float)
if SR!=44100: m=np.stack([sg.resample_poly(c_,SR,44100) for c_ in m])
m=m[:,:n]; m=np.pad(m,((0,0),(0,n-m.shape[1])))
act=sg.fftconvolve((np.abs(v)>.012).astype(float),np.ones(int(.24*SR))/int(.24*SR),'same'); du=np.clip(act*2,0,1)
vl=np.sqrt((v[np.abs(v)>.01]**2).mean()); w=int(.5*SR); mm=np.sqrt((m**2).mean(0)); mr=np.sqrt((mm[mm>.02]**2).mean()); MUS=-9.5
m*=vl/mr*10**(MUS/20)*(1.0-.52*du); fx*=vl*3.1*10**(-.5/20)*(1-.38*du); am*=vl*3.0*10**(-5/20)*(1-.3*du)
y=np.stack([v+fx+am,v+fx+am])+m; y=np.tanh(y/.75)*.75; y*=.9/np.abs(y).max(); wf.write(D/'mix.wav',SR,(y.T*32767).astype(np.int16))
subprocess.run(['ffmpeg','-y','-v','error','-i',str(D/'mix.wav'),'-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar',str(SR),str(D/'mix_n.wav')],check=True)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); o=np.abs(v)>.012; mo=m.mean(0)
print('SR',SR,'veu',db(v[o]),'· sota la veu: efectes',round(db(v[o])-db(fx[o]),1),'música',round(db(v[o])-db(mo[o]),1),'ambient',round(db(v[o])-db(am[o]),1),'· música sense veu',round(db(v[o])-db(mo[~o]),1))
R=[]
for q in TT.values():
    a_,b_=int(q['t0']*SR),int(q['t1']*SR); r=db(v[a_:b_])-db((fx+mo+am)[a_:b_])
    if r<7: R.append((q['k'],round(r,1)))
print('< 7 dB:',R)
