# so de la prova «tinta»: veu (30,12 s) + efectes nous quadrats amb els plans + música de la casa
import sys,json,pathlib,numpy as np,scipy.signal as sg
R=pathlib.Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'motor3d'))
import so3d as s
from so3d import SR,T,nz,bp,sw,fade,add,fsweep,KIND
KIND.update({
 'clang':lambda:fade(add((0,sum(np.sin(2*np.pi*f*T(.9))*np.exp(-T(.9)*d)*g for f,d,g in((212,6,.9),(517,8,.6),(823,9,.5),(1311,12,.35),(2070,16,.25)))),(0,bp(nz(.12),500,7000)*np.exp(-T(.12)*45)*1.2),(0,sw(130,48,.25,1,14))),.001,.2),
 'inhala':lambda:fade(fsweep(nz(1.0),500,2600,1.6)*np.linspace(.25,1,int(SR*1.0))**1.4*1.5,.06,.05),
 'inhala_c':lambda:fade(fsweep(nz(.26),600,2600,1.6)*1.4,.04,.04),
 'achis':lambda:fade(add((0,bp(nz(.75),900,7500)*np.exp(-T(.75)*6)*1.3),(0,sw(190,60,.35,1,8)),(.02,bp(nz(.3),200,1200)*np.exp(-T(.3)*12))),.002,.2),
 'infla':lambda:fade(bp(sg.sawtooth(2*np.pi*np.cumsum(np.geomspace(190,520,int(.34*SR)))/SR)*(.7+.3*np.sin(2*np.pi*31*T(.34))),200,2600)*.6,.01,.05),
 'prrr':lambda:fade(bp(np.sign(np.sin(2*np.pi*np.cumsum(np.geomspace(92,46,int(.85*SR))*(1+.12*np.sin(2*np.pi*7*T(.85))))/SR))*(.55+.45*np.abs(nz(.85))),70,1500)*np.linspace(1,.35,int(.85*SR)),.01,.12),
 'xiula':lambda:fade(bp(nz(3.2),2600,8000)*np.linspace(.1,1,int(3.2*SR))**2*.6+np.sin(2*np.pi*np.cumsum(np.geomspace(900,2300,int(3.2*SR)))/SR)*np.linspace(0,.12,int(3.2*SR)),.1,.08),
 'pluja':lambda:fade(bp(nz(3.2),1500,8000)*.35,.2,.5),
 'glup':lambda:fade(add((0,sw(260,110,.14,.9,8)),(.13,sw(130,320,.12,.8,8))),.004,.03)})
SFX=[('inhala_c',.02,.5),('inhala_c',.62,.55),('zoom',1.3,.5),('tick',1.36,.5),('thud',2.62,.8),('squish',2.64,.4),('infla',3.5,.55),('riser',4.4,.5),('boom',5.6,1),('whoosh',5.6,.6),('glup',5.95,.7),('pop',6.75,.4),
 ('bubble',7.05,.4),('zap',8.14,.5),('boom',8.36,.85),('wind',8.36,.75),('leak',9.2,.7),('squish',9.2,.45),('inhala',10.4,.6),('stretch',11.65,.5),('squish',12.2,.5),('achis',13.24,1),('splash',13.3,.45),('clang',14.83,.95),('clang',15.13,1),
 ('xiula',15.9,.5),('zoom',18.36,.5),('heart',18.6,.35),('zoom',19.3,.45),('zoom',20.78,.45),('squish',21.05,.55),('prrr',21.95,.7),('ding',22.9,.4),('tick',23.45,.5),('bad',24.05,.5),('pluja',24.96,.4),('whoosh',25.0,.4),('ding',26.3,.35),('pop',26.64,.45),
 ('squish',27.74,.5),('infla',27.8,.5),('riser',27.9,.0001),('crack',29.0,1),('thud',29.0,.9),('bad',29.35,.4)]
D=30.12;d=pathlib.Path('/tmp/tinta');d.mkdir(exist_ok=True)
src=R/'videos/S02-aguanta/estornudo';v=np.load(src/'voice.npy')[:int(D*SR)];np.save(d/'voice.npy',v)
J=json.loads((src/'short.json').read_text());o,i=s.mix(R,d,J,{'sfx':SFX},D);print(o,i)
