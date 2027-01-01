"""Banda sonora de la prova del fetge: composta per a l'escena. La música funciona amb la bici.
   ús: python3 prova_fetge_musica.py A|B → /tmp/fetge_A.wav  (A = «atraco»: contrabaix, escombretes i piano elèctric · B = «sintetitzador»)"""
import sys,pathlib,subprocess,re,numpy as np,scipy.io.wavfile as wf,scipy.signal as sg
V=sys.argv[1]; RT=pathlib.Path(__file__).resolve().parents[1]; SR=44100; N=16*SR; rng=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def filt(x,lo=None,hi=None,o=2):
    if lo and hi: s=sg.butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=sg.butter(o,lo,'high',fs=SR,output='sos')
    else: s=sg.butter(o,hi,'low',fs=SR,output='sos')
    return sg.sosfilt(s,x)
def fi(x,a=.002,b=.03):
    a,b=int(a*SR),int(b*SR); x=x.copy(); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
def corda(m,d,br=.5,dec=.996):  # corda pinçada (Karplus-Strong)
    f=hz(m); P=SR/f-.5; p=int(P); n=int(d*SR); y=np.zeros(n+p+2); e=filt(rng.normal(size=p+2),hi=400+5000*br); y[:p+2]=e-e.mean(); fr=P-p
    b=[0]*(p)+[dec*(1-fr)*.5,dec*.5,dec*fr*.5]; ex=np.zeros(n); ex[:p+2]=y[:p+2][:n]; return sg.lfilter([1],[1]+[0]*(p-1)+[-v for v in b[p:]],ex)
def contrabaix(m,d):
    d=max(d,.25); x=corda(m,d,.18,.992); t=T(d)[:len(x)]; x/=np.abs(x).max(); x=x*.75+.5*np.sin(2*np.pi*hz(m)*t)*np.exp(-t*4)+.10*filt(rng.normal(size=len(x)),700,2500)*np.exp(-t*90); return fi(np.tanh(1.3*x),.002,.06)
def epiano(ms,d):
    t=T(d); x=sum(np.sin(2*np.pi*hz(m)*t+1.5*np.exp(-t*6)*np.sin(2*np.pi*hz(m)*t)+.35*np.exp(-t*22)*np.sin(2*np.pi*hz(m)*14*t))*np.exp(-t*(2.2+(m-50)*.03)) for m in ms); return fi(x/len(ms)*(1+.18*np.sin(2*np.pi*5.2*t)),.002,.08)
def metall(ms,d,br=1):  # cop de metalls amb sordina: serres desafinades i filtre que s'obre
    t=T(d); x=0
    for m in ms:
        for c in(-7,0,6): ph=2*np.pi*hz(m+c/100)*t*1+.05*np.sin(2*np.pi*5.5*t)*np.clip(t*3,0,1); x=x+sg.sawtooth(ph+rng.random()*6)
    a=filt(x,hi=700); b=filt(x,350,2600*br); e=np.minimum(t/.018,1)*np.exp(-t*1.6); return fi((a*.5+b*np.clip(t/.05,.2,1))*e/len(ms)/3,.004,.09)
def guitarra(m,d=.12): x=filt(corda(m,max(d,.1),.8,.97),400,3200); return fi(x/np.abs(x).max(),.001,.03)
def lead(m,d): t=T(d); x=sg.square(2*np.pi*hz(m)*t+.12*np.sin(2*np.pi*6*t)*np.clip(t*4-.4,0,1),.28); return fi(filt(x,hi=3800)*np.exp(-t*2.2),.003,.04)
def subb(m,d): t=T(max(d,.16)); x=sg.sawtooth(2*np.pi*hz(m)*t)+.8*np.sin(2*np.pi*hz(m)*t); e=np.exp(-t*7); return fi(np.tanh(1.5*(filt(x,hi=320)*.7+filt(x,hi=1400)*e*.6)),.002,.04)
bombo=lambda g=1:fi(np.tanh(1.6*np.sin(2*np.pi*(47*T(.28)+ (85/32)*(1-np.exp(-32*T(.28)))))*np.exp(-T(.28)*13)),.001,.05)*g
caixa=lambda:fi(filt(rng.normal(size=int(.16*SR)),900,7500)*np.exp(-T(.16)*26)*.5+np.sin(2*np.pi*190*T(.16))*np.exp(-T(.16)*38)*.5,.001,.03)
escombra=lambda:fi(filt(rng.normal(size=int(.2*SR)),1800,8500)*(np.exp(-T(.2)*20)+.25*np.sin(np.pi*T(.2)/.2)**2)*.45,.006,.05)
plat=lambda d=.05:fi(filt(rng.normal(size=int(max(d,.045)*SR)),7000,15000)*np.exp(-T(max(d,.045))*(3/max(d,.045)))*.4,.001,.01)
clic=lambda:fi(filt(rng.normal(size=int(.04*SR)),1700,3600)*np.exp(-T(.04)*120),.0005,.01)
L=np.zeros(N+6*SR); R=np.zeros(N+6*SR)
def posa(t,x,g,pan=0,B=None):
    i=int(t*SR); l,r=(L,R) if B is None else B
    if i<0 or i+len(x)>len(l): x=x[:max(0,len(l)-i)]
    l[i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4); r[i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)
# re menor, baix que camina amb cromatismes. Compàs de 4 en pulsacions
BAIX=[[38,41,44,45],[46,45,44,43],[41,43,44,45],[46,40,45,37]]; ACORD=[[53,57,60,64],[53,56,60,62],[53,57,60,64],[55,58,61,64]]
RIF=[(0,74),(.67,77),(1,80),(1.67,81),(2.67,77),(3,74)]; RIF2=[(0,77),(.67,76),(1,73),(2,76),(2.67,79),(3.33,82)]
def groove(b0,b1,temps,cap,B=None,g=1):  # temps(beat)→s · cap(t)→capes actives 0..4
    for k in range(int(np.ceil(b0)),int(b1)):
        t=temps(k); d=temps(k+1)-t; c=k//4; q=k%4; n=cap(t); ba=BAIX[c%4][q]
        if V=='A':
            posa(t,contrabaix(ba,d*.98),(.30 if n==0 else .36)*g,0,B)
            if q%2==1: posa(t+d*.67,contrabaix(ba+(1 if q==3 else 0),d*.3),.2*g,0,B)
            posa(t,plat(.05),.16*g,.3,B); posa(t+d*.67,plat(.04),.11*g,.3,B)
            if n>=1 and q%2==1: posa(t,escombra(),.75*g,.1,B); posa(t,clic(),.18*g,-.25,B)
            if n>=2:
                if q in(1,3): posa(t+(d*.67 if q==3 else 0),epiano(ACORD[c%4],d*.9),.55*g,-.3,B)
                if q%2==0: posa(t,bombo(),.34*g,0,B)
            if n>=3:
                for o,m in(RIF if c%2==0 else RIF2):
                    if int(o)==q: posa(t+(o-q)*d,guitarra(m-12,.16),.34*g,.45,B); posa(t+(o-q)*d,metall([m-12],max(.16,d*.6),.9),.60*g,.2,B)
            if n>=4 and q==3: posa(t+d*.67,metall([57,61,64],.18),.6*g,.1,B)
        else:
            posa(t,subb(ba-0,d*.45),.42*g,0,B); posa(t+d*.5,subb(ba+12,d*.3),.24*g,0,B)
            for j in range(4): posa(t+d*j/4,plat(.03),(.12 if j%2==0 else .06)*g,.3,B)
            if n>=1:
                if q%2==0: posa(t,bombo(),.55*g,0,B)
                else: posa(t,caixa(),.42*g,.05,B)
            if n>=2:
                for j,m in enumerate([0,2,1,3]): posa(t+d*j/4,lead(ACORD[c%4][m]+12,d*.24),.10*g,(-.4,.4)[j%2],B)
            if n>=3:
                for o,m in(RIF if c%2==0 else RIF2):
                    if int(o)==q: posa(t+(o-q)*d,lead(m,max(.14,d*.55)),.28*g,.1,B)
# 1) entra xiulant: groove a 132; quan la llum peta, la cinta s'atura amb ella
bp=132; A1=(np.zeros(5*SR),np.zeros(5*SR)); groove(0,7,lambda b:b*60/bp,lambda t:2 if t>.9 else 1,A1)
n1=int(1.45*SR); u=np.linspace(0,1,int(1.0*SR)); ph=n1+np.cumsum((1-u)**1.5)
for src,dst in((A1[0],L),(A1[1],R)): dst[:n1]+=src[:n1]; dst[n1:n1+len(ph)]+=np.interp(ph,np.arange(len(src)),src)*(1-u*.35)
# 2) a les fosques: gairebé res. Nota greu i dues pulsacions; cop sec quan es veu la toxina
t=T(2.5); dr=filt(sg.sawtooth(2*np.pi*hz(26)*t)+sg.sawtooth(2*np.pi*hz(26.08)*t),hi=170)*np.clip(t/1.2,0,1); posa(2.55,fi(dr,.3,.25),.10)
for tt in(3.0,3.72): posa(tt,(contrabaix if V=='A' else subb)(38,.5),.26)
posa(4.52,metall([50,56,59],.55,.8) if V=='A' else lead(68,.5)+lead(74,.5),.5 if V=='A' else .16); posa(4.52,bombo(),.5)
# 3) ensurt i derrapada: un sol cop; la resposta del cap d'obra va en silenci
posa(5.12,metall([62,65,68,71],.42,1.3),.62) if V=='A' else [posa(5.12+i*.03,lead(74+i*3,.35),.13) for i in range(4)]
posa(5.9,bombo(),.55)
for i in range(3): posa(6.3+i*.5,clic(),.10+.02*i,(-.3,.3)[i%2])
# 4) la bici engega la música: arrenca a 66 i accelera amb el pedaleig; les capes entren amb la llum
fb=lambda s:1.1*s+.235*s*s                 # pulsacions fins al segon s (66→≈150/min en 3,1 s; després constant)
s1=3.1; v1=1.1+.47*s1; beats=lambda s:fb(s) if s<s1 else fb(s1)+v1*(s-s1); S_=np.arange(0,9,.002); BB=np.array([beats(s) for s in S_]); tb=lambda b:7.2+float(np.interp(b,BB,S_))
def capes(t): return (0 if t<8.0 else 1 if t<8.8 else 2 if t<9.6 else 3) if t<10.3 else (1 if t<11.15 else 0) if t<12.5 else 4
fi_b=beats(13.86-7.2); G=(np.zeros(20*SR),np.zeros(20*SR)); groove(0,int(np.ceil(fi_b))+1,tb,capes,G); tall=int(13.86*SR)  # «Desde ayer.»: la música es talla en sec
for src,dst in((G[0],L),(G[1],R)): y=src[:tall].copy(); y[-int(.012*SR):]*=np.linspace(1,0,int(.012*SR)); dst[:tall]+=y
posa(12.5,metall([57,62,65,69],.5,1.4),.5) if V=='A' else posa(12.5,sum(lead(m,.5) for m in(74,77,81)),.13)
# 5) caiguda i remat de dues notes
g=T(.38); gl=sg.sawtooth(2*np.pi*np.cumsum(np.linspace(hz(69),hz(45),len(g)))/SR); posa(14.88,fi(filt(gl,300,1800),.01,.03),.16)
for tt,m in((15.50,45),(15.72,38)): posa(tt,(contrabaix if V=='A' else subb)(m,.28),.5); posa(tt,bombo(),.25)
mus=np.stack([L[:N],R[:N]])
# sala curta
ir=np.stack([filt(rng.normal(size=int(.5*SR)),250,5000)*np.exp(-T(.5)*9) for _ in range(2)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); mus=mus+.13*np.stack([sg.fftconvolve(mus[i],ir[i])[:N] for i in range(2)])
mus=np.tanh(mus/np.percentile(np.abs(mus),99.7)*.9)
# efectes de sempre, sense la música vella
src=(RT/'caricatura/prova_fetge_so.py').read_text(); src=src.split("m=subprocess.run(")[0]; ns={'__file__':str(RT/'caricatura/prova_fetge_so.py')}; exec(src,ns); fx=sg.resample_poly(ns['fx'][:16*ns['SR']],SR,ns['SR'])[:N]; fx=np.pad(fx,(0,N-len(fx)))
x=mus*.34+fx[None]*.95; x*=.92/np.abs(x).max(); wf.write(f'/tmp/fetge_{V}.wav',SR,(x.T*32767).astype(np.int16)); wf.write(f'/tmp/mus_{V}.wav',SR,(mus.T*32767*.8).astype(np.int16))
e=[round(20*np.log10(np.sqrt((mus[:,int(i*.5*SR):int((i+1)*.5*SR)]**2).mean())+1e-5)) for i in range(32)]; print(V,'pic',round(float(np.abs(x).max()),2),'RMS música cada 0,5 s',e)
