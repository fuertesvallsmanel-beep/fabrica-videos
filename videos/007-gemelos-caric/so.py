"""So dels bessons: veus (voice.npy) + efectes lligats a cada pla (plans.json) + música. Els efectes es posen per clau de pla: si es mou una frase, el so la segueix."""
import sys,pathlib,subprocess,json,numpy as np,scipy.signal as sg,scipy.io.wavfile as wf
D=pathlib.Path(__file__).resolve().parent; RT=D.parents[1]; sys.path.insert(0,str(RT/'motor3d')); import so3d as Q
SR=Q.SR; nz,T,bp,sw,fade,add,K=Q.nz,Q.T,Q.bp,Q.sw,Q.fade,Q.add,Q.KIND; rng=np.random.default_rng(11)
v=np.load(D/'voice.npy').astype(float); n=len(v); fx=np.zeros(n+8*SR); am=np.zeros(n+8*SR); PL=json.loads((D/'plans.json').read_text()); PT={p[0]:p[1] for p in PL}; DU={p[0]:p[2] for p in PL}
def posa_(t,x,g,b):
    x=x/np.abs(x).max()*g; i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x)]+=x
def s(k,o,x,g=.4):
    if k in PT and o<DU[k]+.6: posa_(PT[k]+o,x,g,fx)   # plans trets: el so també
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

# ───── sons nous
def coet(d,g0=.3): t=np.linspace(0,1,int(d*SR)); return fade((bp(nz(d),35,420)*1.6+bp(nz(d),420,3800)*.45)*(g0+(1-g0)*t)*(1+.35*soroll_lent(d,17)),.05,.25)
def vent(d): return fade(bp(nz(d),250,1500)*(.55+.45*soroll_lent(d,1.1)),.2,.3)
def ding(f=1318,d=.6): return Q.bell(f,d)
def tecla(f,d=.9): t=T(d); return fade(sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(2.6+1.5*k))/k**1.25 for k in range(1,7)),.003,.1)
def geiger(d,r=26): x=np.zeros(int(d*SR)+900); [x.__setitem__(slice(i,i+260),x[i:i+260]+rng.standard_normal(260)*np.exp(-np.arange(260)/40)) for i in rng.integers(0,int(d*SR),int(d*r))]; return bp(x,1200,9000)[:int(d*SR)]
def zumzum(d): return fade(bp(np.sign(np.sin(2*np.pi*np.cumsum(118+5*soroll_lent(d,9))/SR)),90,1400)*.6,.02,.08)
def cop_met(): return add((0,sum(fade(np.sin(2*np.pi*f*T(.4))*np.exp(-T(.4)*a),.001,.05) for f,a in ((1870,16),(2710,22),(4100,30)))),(0,fade(bp(nz(.04),900,7000)*np.exp(-T(.04)*90),.001,.01)))
def cop_os(): return add((0,fade(sw(720,430,.07,.9,40),.001,.02)),(0,fade(bp(nz(.05),800,5000)*np.exp(-T(.05)*80),.001,.01)))
def inflat(d=.33,f=1): return fade(sg.sawtooth(2*np.pi*np.cumsum(np.geomspace(150*f,330*f,int(d*SR))*(1+.05*np.sin(2*np.pi*31*T(d))))/SR)*.25+bp(nz(d),500,3500)*.7,.02,.05)
def beu(): return add(*[(k*.17,fade(sw(230,120,.1,.9,12),.004,.03)) for k in range(3)])
def raspa(): return fade(bp(nz(.26),700,6500)*np.sign(np.sin(2*np.pi*np.cumsum(np.geomspace(90,30,int(.26*SR)))/SR))*np.linspace(1,.2,int(.26*SR)),.004,.05)
def paper(): return fade(bp(nz(.3),1500,9000)*(.4+.6*np.abs(soroll_lent(.3,30))),.02,.1)
def esquinc(): return fade(bp(nz(.34),900,8000)*np.linspace(.5,1,int(.34*SR))*(1+.7*np.sign(np.sin(2*np.pi*70*T(.34)))),.01,.05)
def obturador(): return add((0,K['tick']()),(.05,K['tick']()))
def xiulet(a,b,d): return fade(sw(a,b,d,.5),.03,.05)
def frec(d): return fade(bp(nz(d),40,170)*(1+.2*soroll_lent(d,3))+.12*np.sin(2*np.pi*98*T(d)),.4,.3)
W,Z,PO,TH,SQ,ST,DR=K['whoosh'],K['zoom'],K['pop'],K['thud'],K['squish'],K['stretch'],K['drip']
# ───── ambient segons el lloc (es fon entre plans)
i=0
while i<len(PL):
    j=i
    while j+1<len(PL) and PL[j+1][3]==PL[i][3]: j+=1
    a,b,l=PL[i][1],PL[j][1]+PL[j][2],PL[i][3]; d=max(.4,b-a)
    if l=='nau':
        posa_(a,frec(d),.09,am); t=a+.5+rng.random()
        while t<b-.4: posa_(t,np.sin(2*np.pi*rng.choice([1180,1480,890])*T(.05))*np.hanning(int(.05*SR)),.018,am); t+=1.4+2.4*rng.random()
    if l=='dins':
        posa_(a,fade(bp(nz(d),70,320)*(1+.3*soroll_lent(d,.7)),.1,.1),.05,am); t=a+.3
        while t<b-.3: posa_(t,DR(),.05+.05*rng.random(),am); t+=.6+1.4*rng.random()
    if l=='sala':   # sala de control: ventilador i bips fluixos
        posa_(a,fade(bp(nz(d),120,420)*.6+.15*np.sin(2*np.pi*147*T(d)),.08,.08),.05,am); t=a+.2
        while t<b-.2: posa_(t,np.sin(2*np.pi*rng.choice([660,880,990])*T(.06))*np.hanning(int(.06*SR)),.02,am); t+=.5+1.1*rng.random()
    if l=='sang':
        t=a
        while t<b: posa_(t,Q.heartb(),.3,am); t+=.55
    if l=='vent': posa_(a,vent(d),.07,am)
    if l=='cel': posa_(a,fade(np.sin(2*np.pi*55*T(d))+.5*np.sin(2*np.pi*82.6*T(d))+.4*bp(nz(d),30,120),.2,.2),.07,am)
    i=j+1
# ───── ganxo i cas real
s('0.0',.5,salt(480),.2); s('0.0',.56,salt(520),.2); s('0.1',0,coet(1.4),.75); s('0.1+1.3',.1,W(),.35); s('0.1+1.3',.12,Q.boom(),.35); s('0.2',.6,SQ(.2),.4); [s('0.2',.8+k*.16,fade(bp(nz(.07),900,5000)*np.exp(-T(.07)*40),.002,.02),.14) for k in range(3)]
s('0.3',.15,fade(bp(sg.sawtooth(2*np.pi*np.cumsum(np.linspace(75,130,int(.8*SR)))/SR),200,1600)*(.6+.4*soroll_lent(.8,20)),.05,.2),.2); s('0.4',.02,Q.boom(),.55); s('0.4',.04,PO(),.4)
s('1.0',.1,TH(),.6); s('1.0',.5,add((0,TH()),(0,cop_os()*.5)),.8); s('1.1',.1,W(),.35); s('1.1',.5,W(),.35); s('1.2',.15,fade(sw(300,900,.28,.4),.01,.05),.22); s('1.2',.43,clac(),.35); s('1.3',.35,ding(1175),.3)
s('1.4',.85,W(),.2); [s('1.4',o,TH(),.45) for o in (1.27,2.02,2.82)]; s('1.4',1.7,W(),.2); s('1.4',2.6,W(),.2)
s('2.0',.1,fade(sw(220,330,1.4,.4)*(.6+.4*np.sin(2*np.pi*9*T(1.4))),.1,.3),.16); s('2.0+1.7',.3,PO(),.4); s('2.1',0,paper(),.35); s('2.1',.95,add((0,ding(330,.8)),(0,ding(311,.8))),.3)
s('3.0',.14,TH(),.75); s('3.0',.14,clac(),.4); s('3.1',.25,PO(),.35); s('3.1',.7,PO(),.35); s('3.2',0,coet(1.0,.6),.95); s('3.3',.15,add(*[(k*.06,ding(f,.5)*.6) for k,f in enumerate((784,988,1175,1568))]),.35); s('pizza',.1,coet(2.2,.9)[::-1],.1); s('pizza',1.2,fade(bp(nz(.09),900,5000)*np.exp(-T(.09)*30),.002,.02),.16)
# ───── líquids
s('4.0',0,xiulet(700,1100,.5),.14); s('4.1',.7,fade(sw(500,180,.8,.4),.05,.1),.22); s('4.1',.8,K['pour'](),.22); s('4.3',.1,fade(sw(200,620,1.1,.4),.1,.2),.2); s('4.4',.05,K['pour'](),.4); s('4.4',.1,fade(sw(170,640,1.5,.35),.1,.1),.2); [s('4.4+1.8',o,inflat(.33,1+k*.18),.5) for k,o in enumerate((.02,.4,.78))]; s('4.4+1.8',.15,PO(),.3)
s('5.1',1.15,PO(),.55); s('5.1',1.17,boing(.6),.45); [s('5.2',.3+k*.5,SQ(.15),.14) for k in range(3)]; s('sientes',.02,fade(bp(nz(.12),1200,3500),.005,.03),.2); s('sientes',2.05,fade(bp(nz(.1),1200,3500),.005,.03),.16)
s('6.0',.0,W(),.2); s('6.2',.2,ST(),.4); s('6.2',.45,TH(),.55); s('6.2+0.9',0,fade(sw(300,900,.16,.4),.005,.03),.2); s('6.3',.55,boing(.8),.45); s('6.3',.55,ST(),.25); s('6.4',.4,xiulet(420,900,.3),.25); s('6.4',1.3,PO(),.3); s('7.0',.93,boing(.8),.6); s('7.0',.95,TH(),.35); s('7.2',.5,SQ(.3),.45); s('7.2',1.4,ding(1318),.28)
# ───── aigua
s('8.0',.9,fade(bp(nz(.4),500,2500)*np.hanning(int(.4*SR)),.02,.1),.2); s('8.2',.1,xiulet(500,760,.7),.14); s('8.2',1.1,K['bubble'](),.2); s('8.3',0,zumzum(.85),.3); s('8.3',.1,K['bubble'](),.3); [s('8.4',.1+2.3*k/22,PO(),.12+.004*k) for k in range(23)]; s('8.4',.3,fade(sw(180,900,2.3,.3),.1,.1),.12); s('8.5',.05,W(),.18); s('8.5',.72,raspa(),.35)
s('9.0',.0,PO(),.35); s('9.2',.15,add((0,ding(2093,.35)),(.05,ding(2349,.35))),.3); s('9.2',.62,beu(),.4); s('lunes',.0,beu(),.35)
# ───── dia i nit
s('10.0',.1,fade(sw(140,300,2.2,.3),.4,.4),.12); [s('10.1',1.7*k/16,add((0,K['tick']()),(0,ding(1568 if k%2 else 1175,.12)*.4)),.24) for k in range(16)]; [s('10.2',o,clac(),.35) for o in (.02,.52,.9,1.38,1.77,2.25)]; [s('10.3',k*.125,clac(),.3) for k in range(11)]
[s('dias',o,clac(),.5) for o in (0,1.12,2.33)]; s('dias',.02,ding(1568,.5),.2); s('dias',2.35,ding(1568,.5),.2); s('dias',1.2,fade(np.sin(2*np.pi*2400*T(.8))*(np.sin(2*np.pi*13*T(.8))>.2),.05,.1),.04)
# ───── ossos
s('11.0',.05,TH(),.35); s('11.2',1.75,W(),.18); [s('desmontar',1.55+k*.35,cop_os(),.45) for k in range(4)]; [s('11.4',.1+k*.13+.03*rng.random(),cop_os(),.12+.18*rng.random()) for k in range(38)]; [s('11.4',.4+k*.5,K['crack'](),.2) for k in range(9)]; s('11.4',2.6,add((0,Q.boom()),(0,PO())),.5)
s('12.0',0,fade(np.sign(np.sin(2*np.pi*620*T(.7)))*(np.sin(2*np.pi*4*T(.7))>0)*.3,.01,.05),.13); [s('12.1',k*.09,pas(),.3) for k in range(4)]; s('12.1',.3,xiulet(400,1300,.3),.3); s('12.2',.0,xiulet(1300,300,.26),.3); s('12.2',.28,add((0,clac()),(0,TH())),.7); [s('12.2',.4+k*.092,pas(),.24) for k in range(24)]; s('12.2',.4,zumzum(2.2),.08)
s('13.0',1.0,fade(sw(520,260,.6,.4),.03,.08),.2); s('13.0',1.4,TH(),.4); s('13.1',.2,fade(bp(nz(1.0),90,420)*np.hanning(int(1.0*SR)),.05,.1),.25); s('13.2',.35,add((0,boing(.6)),(0,TH())),.55); s('felicidad',1.0,fade(bp(nz(.1),900,5000)*np.exp(-T(.1)*30),.002,.02),.16)
# ───── radiació
[s('14.0',.1+k*.21,fade(sw(1900,700,.12,.4),.004,.04),.13) for k in range(3)]; s('14.1',0,geiger(1.7,20),.3); [s('14.1',.15+k*.3,K['zap'](),.13) for k in range(5)]; s('14.2',.18,add((0,K['zap']()),(.3,K['zap']())),.5); s('14.2',0,geiger(1.3,50),.35); s('14.3',.02,Q.boom(),.75); s('14.3',.0,geiger(.9,70),.35)
s('15.0',.5,add((0,ding(523,.8)),(.3,ding(784,.8))),.32); [s('15.0',.7+k*.27,add((0,ding(1900+200*k,.2))),.09) for k in range(5)]; s('15.1',.1,PO(),.3); s('15.1',.65,PO(),.3); s('15.2',.75,K['crack'](),.7); s('15.2',.75,fade(bp(nz(.8),2500,9000)*np.exp(-T(.8)*5),.003,.2),.35); s('15.4',0,geiger(2.3,30),.25); s('15.4',.1,PO(),.3); [s('15.4+2.3',1.5*k/24,K['tick'](),.22) for k in range(24)]; s('15.4+2.3',1.5,ding(1046,.8),.3)
[s('16.1',.02+k*.3,K['zap'](),.16) for k in range(4)]; s('luz',.02,K['zap'](),.12); [s('luz',o,salt(500),.12) for o in (.15,.72)]; [s('16.2',.35+k*.62,K['zap'](),.3) for k in range(4)]; s('17.0',.05,ST(),.2); s('17.1',.9,ST(),.45); s('17.1',.95,inflat(.5,.8),.35); s('17.1',1.6,PO(),.28); s('17.2',.1,fade(bp(nz(.2),1500,6000)*np.hanning(int(.2*SR)),.01,.05),.12)
# ───── telòmers
s('18.1',0,add(*[(k*.045,fade(bp(nz(.05),180,3800)*np.exp(-T(.05)*50),.001,.01)*(.4+.6*k/36)) for k in range(37)]),.42); s('18.1',1.72,add((0,Q.boom()),(0,K['good']())),.5); s('18.2',.75,add((0,ding(1568,.5)),(.08,ding(2093,.5))),.28); s('18.2+2.1',.85,PO(),.4); s('18.3',.3,PO(),.4); s('19.0',.25,fade(sw(900,240,.8,.4),.03,.1),.25); [s('19.1',k*.25,K['tick'](),.4 if k%2 else .3) for k in range(10)]; s('19.2',0,geiger(1.9,30),.25); s('19.2+1.9',.7,TH(),.35)
s('20.0',.08,boing(.95),.85); s('20.0',.1,xiulet(260,1300,.25),.45); s('20.1',.5,PO(),.4); s('encoger',.7,fade(bp(nz(.2),700,3500)*np.hanning(int(.2*SR)),.01,.05),.12); s('20.2',.3,fade(bp(nz(1.0),90,420)*np.hanning(int(1.0*SR)),.05,.1),.25)
s('21.0',.15,add(*[(k*.05,ding(f,.6)) for k,f in enumerate((1046,1318,1568,2093,2637))]),.35); [s('21.1',k*.294,add((0,W()*.4),(.2,TH()*.6)),.3) for k in range(9)]; s('apunto',.02,ding(660,.3),.2); s('22.0',0,raspa(),.9); s('22.1',.3,fade(bp(nz(.5),200,2500)*np.exp(-T(.5)*4),.01,.2),.35); s('22.1',.3,clac(),.4); s('22.2',0,coet(1.45,.7),.95)
# ───── tornada
s('23.0+2.1',.9,xiulet(1500,260,.15),.4); s('23.0+2.1',1.05,add((0,TH()),(0,boing(.5))),.7); [s('23.1',.05+k*.06,PO(),.13) for k in range(8)]; [s('23.1',.9+k*.06,PO(),.16) for k in range(8)]; s('24.0',.53,PO(),.75); s('24.0',.55,fade(sw(700,180,.6,.4),.01,.1),.25)
s('perfecto',.9,DR(),.2); s('23.0',.1,espurna(1.2,20),.12); s('25.0',.3,fade(bp(sg.sawtooth(2*np.pi*np.cumsum(70+30*np.abs(soroll_lent(.7,8)))/SR),300,2000),.05,.1),.12); s('25.0',.95,xiulet(900,300,.33),.3); s('25.0',1.3,add((0,TH()),(0,Q.boom()*.6)),.95); s('25.1',.45,fade(sw(620,150,.5,.4),.02,.05),.3); s('25.1',.5,K['splash'](),.45); [s('25.2',o,inflat(.3,.9+k*.15),.5) for k,o in enumerate((.2,.53,.86))]
s('26.0',.2,add(*[(k*.3,ding(f,1.0)) for k,f in enumerate((523,659,784,659))]),.12); s('26.1',.48,fade(bp(nz(.9),2500,9000)*np.exp(-T(.9)*3),.005,.2),.45); s('26.1',.5,boing(.7),.4); [s('26.2',.1+k*.046,PO(),.2) for k in range(13)]; [s('26.2',.75+k*.09,fade(bp(nz(.06),1800,7000),.01,.02),.12) for k in range(6)]
s('27.0',.5,ding(233,.6),.3); s('27.0+2.0',0,K['siren'](),.35); [s('27.0+2.0',.1+k*.17,add((0,PO()),(0,K['zap']()*.4)),.35) for k in range(8)]; s('27.1',.6,DR(),.15)
# ───── v2: els de dins
def alarma(d): return fade(np.sign(np.sin(2*np.pi*620*T(d)))*(np.sin(2*np.pi*3.4*T(d))>0)*.3,.01,.05)
s('jefe',.0,tro(1.1),.3); s('jefe',.05,clac(),.3); s('jefe+1.0',0,tro(1.9),.25); s('jefe+2.85',.08,add((0,TH()),(0,paper()*.6)),.5); s('igual',.05,salt(420),.15); s('igual2',.02,ding(233,.6),.25)
s('agua',0,add((0,K['splash']()),(0,K['pour']()*.5)),.45); s('agua',0,alarma(1.2),.1); s('abajo',.1,K['bubble'](),.25); s('abajo',1.15,K['bubble'](),.2)
s('hueso',0,add((0,W()),(.12,TH())),.5); s('volver',.1,DR(),.2); s('correr',.42,add((0,clac()),(0,TH()),(0,Q.boom()*.5)),.9); s('correr',.75,alarma(.7),.13)
s('llamada',0,alarma(2.6),.07); [s('llamada',.2+k*.55,paper(),.1) for k in range(5)]; s('martes',.02,ding(392,.7),.18); [s('martes',.2+k*1.1,fade(sw(190,230,.4,.3),.1,.1),.1) for k in range(2)]
[s('pared',.1+k*.5,K['zap'](),.13) for k in range(4)]; s('cual',.22,W(),.25); s('todas',0,alarma(1.3),.1); [s('todas',.04+k*.13,K['zap'](),.18) for k in range(9)]; s('esto',.3,SQ(.2),.25); s('esto',.8,SQ(.2),.2); s('nosabe',.38,fade(bp(nz(.25),2500,8000)*np.hanning(int(.25*SR)),.01,.05),.2)
s('joven',.0,K['good'](),.4); s('joven',.0,fade(bp(nz(1.2),900,6000)*np.exp(-T(1.2)*1.8)*(.7+.3*soroll_lent(1.2,22)),.02,.4),.22); s('joven+1.95',.75,ding(1760,.4),.2)
s('control',.1,beu(),.2); s('control',0,tro(1.9),.12); s('gravedad',0,tro(2.0),.3); s('gravedad',.9,fade(bp(nz(.7),1500,5000)*np.linspace(.2,1,int(.7*SR)),.05,.02),.12); s('que',0,tro(1.1),.5); s('que',.35,W(),.15)
s('que+0.85',0,coet(.5,.9),.7); s('que+0.85',.5,add((0,Q.boom()),(0,TH()),(.05,K['crack']()*.5)),1.0); s('que+1.8',0,add((0,TH()),(.09,cop_met()*.5),(.2,TH()*.6),(.33,cop_os()*.6)),.7); s('que+1.8',.45,paper(),.15)
s('yahay',.1,K['pour'](),.35); s('yahay',1.0,K['bubble'](),.2); s('suelo',0,K['siren'](),.25); s('suelo',.1,K['zap'](),.2); s('hermano',.05,fade(bp(nz(.25),300,1800)*np.hanning(int(.25*SR)),.02,.05),.15); s('desgracia',.68,ding(1046,.3),.1)
s('lista',.02,paper(),.3); [s('lista',o,add((0,raspa()*.35),(0,ding(f,.4))),.3) for o,f in ((.85,1175),(2.4,1318))]; s('lista+3.1',1.05,add((0,raspa()*.35),(0,ding(622,.5))),.3); s('casi',.0,ding(1568,.9),.18); s('jubilo',.1,clac(),.3); [s('jubilo',.35+k*.3,pas(),.35) for k in range(5)]
# ───── la notícia
[s('28.0',.02+k*.13,fade(sw(210,150,.09,.9,40),.001,.02),.4) for k in range(3)]; s('28.0',.5,paper(),.5); s('28.1',0,TH(),.5); s('28.2',.33,esquinc(),.75); s('28.2',.36,Q.boom(),.4); [s('28.3',k*.06,add((0,PO()),(0,K['tick']())),.18) for k in range(15)]; s('28.4',.38,add((0,TH()),(0,cop_os()),(0,Q.boom()*.6)),1.0)
s('29.0',1.7,fade(sg.sawtooth(2*np.pi*np.cumsum(np.geomspace(90,420,int(.45*SR))*(1+.1*np.sin(2*np.pi*38*T(.45))))/SR)*.4,.02,.03),.3); s('29.0',1.93,add((0,PO()),(0,K['splash']()*.5)),.6); s('29.0',2.05,boing(.6),.3)
C=lambda m:440*2**((m-69)/12)
[s('30.0',.02+k*.165,tecla(C(m)),.34) for k,m in enumerate((60,64,67,72,67,64,65,69,72,69,67))]; [s('30.1',.05+k*.25,tecla(C(m)),.26) for k,m in enumerate((60,62,64,65,67,69,71))]; [s('30.2',.0+k*.13,tecla(C(m)),.34) for k,m in enumerate((57,60,64,68,65,60,56))]; s('30.3',.0,add(*[(0,tecla(C(m),1.3)) for m in (45,57,64,69)]),.75); s('30.3',.5,add(*[(0,tecla(C(m),1.0)) for m in (45,57,65,69)]),.7); [s('30.3',1.35+k*.4,tecla(C(m),.6),.07) for k,m in enumerate((76,72,69))]
[s('30.4',1.0+2.0*k/30,ding(900+30*k,.12),.12) for k in range(30)]; s('30.4',2.6,add(*[(k*.05,tecla(C(m),1.4)) for k,m in enumerate((60,64,67,72))]),.5)
[s('30.4+3.35',.02+k*.165,tecla(C(m)),.3) for k,m in enumerate((60,64,67,72,67,64,65,69,72))]; s('2.1+1.9',0,W(),.3); [s('2.1+1.9',.06*k,paper(),.12) for k in range(10)]; s('4.1+1.75',0,K['pour'](),.25); s('28.1+1.6',.04,Q.boom(),.5); s('36.1+2.45',0,add((0,PO()),(0,ding(1760,.4))),.35); s('39.3+1.5',.68,fade(sw(230,120,.1,.9,12),.004,.03),.35)
s('31.0',.75,ding(880,.4),.25); [s('31.2',.35+k*.7,add((0,TH()),(0,cop_met()*.4)),.4) for k in range(3)]; s('34.0+1.7',0,W(),.12); [s('31.2+2.4',k*.5,K['tick'](),.32) for k in range(5)]; [s('presiones',k*.33,K['tick'](),.32) for k in range(5)]
# ───── qui és més jove
s('32.0',1.0,add((0,Q.boom()),(0,PO())),.45); s('32.2',1.05,K['no'](),.4); s('32.2',1.05,TH(),.4); s('32.3',.02,W(),.25); s('32.3',.7,K['no'](),.4); s('32.3',.7,TH(),.4); s('32.4',1.2,coet(1.2,.9),.5); s('32.4',1.18,Z(),.5); [s('33.0',o,PO(),.28) for o in (.1,.6,.8)]; [s('33.1',.02+k*.8,add((0,K['tick']()),(0,ding(700,.1)*.3)),.45) for k in range(5)]; [s('33.1',.02+k*.17,K['tick'](),.2) for k in range(20)]; s('33.2',0,coet(3.2,.8),.4); s('33.2',.7,TH(),.4)
[s('34.0',k*.385,K['tick'](),.32) for k in range(14)]; s('34.1',.0,add(*[(o,sum(fade(sg.sawtooth(2*np.pi*C(m)*T(l))*.2,.01,.05) for m in ch)) for o,ch,l in ((0,(60,64,67),.13),(.16,(60,64,67),.13),(.32,(64,67,72),.55))]),.3); s('34.1',.0,fade(bp(nz(1.4),900,6000)*np.exp(-T(1.4)*1.6)*(.7+.3*soroll_lent(1.4,22)),.02,.4),.25)
s('35.0',.02,PO(),.45); s('35.1',.1,K['tick'](),.5); s('35.1',.3,PO(),.3); s('35.2',1.0,add((0,SQ(.12)),(.18,SQ(.1))),.35); s('36.0',.1,PO(),.3); s('36.0',1.3,PO(),.3); [s('36.0',.4+k*.2,K['tick'](),.25) for k in range(5)]; s('36.1',1.9,PO(),.3); s('37.0',.1,DR(),.2); s('pena',.0,beu(),.4)
s('38.0',.0,fade(sw(190,260,1.7,.25),.2,.3),.12); [s('38.1',.98+k*.3,add((.2,PO()),(0,W()*.4)),.4) for k in range(6)]; s('38.1',2.75,K['good'](),.45); [s('38.3',1.15+k*.04,PO(),.1) for k in range(32)]; s('38.5',.0,fade(bp(nz(1.9),700,5500)*(.7+.3*soroll_lent(1.9,20)),.05,.4),.28); s('38.5',0,K['good'](),.35)
# ───── Mart i final
s('39.0',.0,Q.boom(),.6); s('39.1',.0,coet(.9,.8),.25); s('39.1',.9,coet(.9,.8),.25); s('39.1',1.0,TH(),.4); s('39.3',.1,tro(2.9),.35); s('marte',.02,fade(bp(nz(.12),1200,3500),.005,.03),.2); s('marte',.74,add((0,salt(700)),(.05,salt(740))),.25)
s('40.0',.14,add((0,TH()),(0,clac())),.7); s('40.1',1.0,ding(1318,.7),.35); s('40.1',1.1,PO(),.25); s('40.1',1.9,PO(),.25); s('40.3',1.0,add((0,boing(.6)),(0,TH())),.5); [s('40.3',2.4+k*.07,TH(),.22) for k in range(13)]; s('borde',.1,SQ(.12),.15)
s('41.1',0,coet(.85,.8),.35); s('41.2',.4,fade(bp(nz(.09),900,5000)*np.exp(-T(.09)*30),.002,.02),.16); [s('41.3',.05+k*.037,K['tick'](),.28) for k in range(11)]; s('41.3',.5,ding(1760,.3),.25); s('41.4',.1,PO(),.35)
# ───── v4: plans estrella
_d=DU['pizza+1.62']; s('pizza+1.62',.05,W(),.35); [s('pizza+1.62',.66+k*.075,add((0,clac()),(0,cop_met()*.25)),.2+.004*k) for k in range(int((_d-1.35)/.075))]; s('pizza+1.62',.6,fade(sw(70,170,_d-1.1,.5)*(.6+.4*np.sin(2*np.pi*13*T(_d-1.1))),.05,.12),.2); [s('pizza+1.62',.95+k*.42,Q.heartb(),.4) for k in range(5)]; s('pizza+1.62',1.0,K['bubble'](),.25); s('pizza+1.62',1.35,K['bubble'](),.25); s('pizza+1.62',_d-.75,add((0,W()),(.35,TH())),.5)
_d=DU['18.0+0.82']; s('18.0+0.82',0,fade(sw(90,900,_d-.1,.5),.1,.08),.22); s('18.0+0.82',0,fade(bp(nz(_d),400,4000)*np.linspace(.2,1,int(_d*SR)),.1,.1),.2); [s('18.0+0.82',.25+k*.3,add((0,W()*.5),(0,K['bubble']())),.3) for k in range(5)]; s('18.0+0.82',_d-.2,add((0,Q.boom()),(0,ding(1568,.7)*.4)),.5)
_d=DU['22.2']; s('22.2',0,coet(_d,.75),.85); s('22.2',.0,tro(_d),.5); s('22.2',.9,add((0,Q.boom()),(0,K['crack']()*.4)),.6)
s('10.0',.5,add(*[(k*.09,ding(f,1.6)) for k,f in enumerate((523,659,784,1046,1318))]),.28); s('10.0',.3,fade(bp(nz(1.7),2500,9000)*np.hanning(int(1.7*SR)),.1,.3),.08)
s('39.3',.0,vent(DU['39.3']),.3); s('33.2',0,coet(DU['33.2'],.5),.4); s('1.0',.28,W(),.2)
fx=fx[:n]; am=am[:n]; act=sg.fftconvolve((np.abs(v)>.012).astype(float),np.ones(int(.2*SR))/int(.2*SR),'same'); du=np.clip(act*2,0,1)
# ───── música: les dues pistes que agraden al Manel (fondo_v2 i espai); només calla als cops de gràcia
LL={}
def mus(f):
    if f not in LL: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(RT/'marca'/f),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).astype(float); LL[f]=x/np.sqrt((x**2).mean())
    return LL[f]
m=np.zeros(n)
def M(f,ini,a,b,g=1,e=.05,s_=.05):
    x=mus('musica_'+f+'.mp3')[int(ini*SR):int((ini+b-a)*SR)]; x=fade(x,e,s_)*g; i=int(a*SR); x=x[:n-i]; m[i:i+len(x)]+=x
P=PT; fi=n/SR
M('fondo_v2',8,0,P['igual']+.05,1,.02,.1); M('fondo_v2',34,P['4.0']-.05,P['abajo']+.05,1,.1,.05); M('espai',4,P['5.0']-.1,P['redondo'],1,.3,.04); M('espai',30,P['6.0'],P['8.5']+.72,1,.1,.03); M('espai',68,P['10.0'],P['hueso']+.05,1,.2,.04); M('shorts_epica',14,P['correr']+.42,P['felicidad']+.1,.9,.03,.05); M('espai',84,P['llamada'],P['martes']+.05,1,.05,.02); M('espai',40,P['14.0'],P['14.3'],1,.2,.04); M('fondo_v2',46,P['15.0'],P['esto']+.05,1,.15,.1); M('fondo_v2',76,P['18.0'],P['20.0']+.08,1,.2,.03); M('shorts_epica',2,P['20.1'],P['20.2']-.05,.95,.05,.04); M('espai',108,P['20.2'],P['22.0'],1,.1,.02)
M('shorts_epica',30,P['22.1'],P['control']+.05,1.05,.1,.1); M('espai',112,P['control'],P['gravedad']+.85,.9,.1,.03); M('fondo_v2',100,P['23.0'],P['perfecto'],1,.5,.04); M('fondo_v2',24,P['25.1'],P['yahay']+.05,1,.1,.03); M('fondo_v2',28,P['25.2'],P['28.4'],1,.1,.03); M('fondo_v2',72,P['29.0'],P['30.0']+.05,.9,.1,.25); M('espai',12,P['30.4'],P['31.0'],.7,.2,.2); M('espai',20,P['31.0'],P['dosmas'],.9,.2,.04); M('fondo_v2',8,P['32.0'],P['34.1'],1,.1,.05); M('shorts_epica',14,P['34.1'],P['notar'],1.0,.03,.02)
M('espai',60,P['35.0'],P['37.1'],1,.1,.05); M('espai',100,P['38.0'],P['iguales']+.05,1,.25,.1); M('fondo_v2',88,P['38.3']-.1,P['39.3']+.2,1,.2,.3); M('fondo_v2',140,P['39.3'],P['marte'],1,.2,.03); M('fondo_v2',8,P['40.0'],fi-.02,1,.04,1.6)
vl=np.sqrt((v[np.abs(v)>.01]**2).mean()); m*=vl*10**(-17/20)*(1.35-.45*du); fx*=vl*3.0*10**(-4/20)*(1-.42*du); am*=vl*3.0*10**(-4/20)*(1-.3*du)
y=np.tanh((v+fx+m+am)/.75)*.75; y*=.9/np.abs(y).max(); wf.write(D/'mix.wav',SR,(np.stack([y,y],1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-y','-v','error','-i',str(D/'mix.wav'),'-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar',str(SR),str(D/'mix_n.wav')],check=True)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); o=np.abs(v)>.012
print('veu',db(v[o]),'efectes sota la veu',round(db(v[o])-db(fx[o]),1),'música',round(db(v[o])-db(m[o]),1),'ambient',round(db(v[o])-db(am[o]),1))
R=[]   # trossos on el fons s'acosta massa a la veu
for q in json.loads((D/'seq.json').read_text())['seq']:
    a,b=int(q['t0']*SR),int(q['t1']*SR); r=db(v[a:b])-db((fx+m+am)[a:b])
    if r<7: R.append((q['k'],round(r,1)))
print('< 7 dB:',R)
