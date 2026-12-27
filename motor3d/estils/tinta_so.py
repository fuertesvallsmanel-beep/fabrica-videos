# so de «estornudo» en estil tinta: veu + efectes nous quadrats amb els plans + música de la casa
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
 'glup':lambda:fade(add((0,sw(260,110,.14,.9,8)),(.13,sw(130,320,.12,.8,8))),.004,.03),
 'fuita':lambda:fade(bp(nz(2.3),700,5200)*(.55+.45*np.sin(2*np.pi*13*T(2.3)))*np.linspace(1,.35,int(2.3*SR))*.7,.03,.3),
 'cric':lambda:fade(add(*[(.018*i+.006*(i%3),bp(nz(.02),1800,8500)*np.exp(-T(.02)*260)*(1-.09*i)) for i in range(7)]),.001,.02),
 'peta':lambda:fade(add((0,bp(nz(.05),900,7000)*np.exp(-T(.05)*120)*1.3),(0,sw(620,210,.06,.9,40))),.001,.02),
 'mos':lambda:fade(add((0,bp(nz(.09),500,5200)*np.exp(-T(.09)*40)),(.02,bp(nz(.1),1400,7000)*np.exp(-T(.1)*34)*.7)),.002,.04),
 'paper':lambda:fade(bp(nz(.55),2200,9000)*(.4+.6*np.abs(np.sin(2*np.pi*9*T(.55))))*np.exp(-T(.55)*3),.01,.15),
 'ah':lambda:fade(bp(nz(.42),700,3000)*np.linspace(.2,1,int(.42*SR))**1.3*1.1,.05,.05)})
SFX=[('boom',0,.85),('stretch',.02,.6),('cric',.12,.7),('cric',.3,.8),('zap',.7,.6),('ah',.74,.6),('ah',.84,.85),('zoom',1.3,.5),('fuita',1.42,.35),('whoosh',1.8,.35),('thud',2.62,.8),('squish',2.64,.4),('infla',3.5,.55),('riser',4.4,.5),('boom',5.6,1),('whoosh',5.6,.6),('glup',5.9,.6),('boom',6.24,.7),('wind',6.24,.8),
 ('bubble',7.05,.4),('zap',8.14,.5),('boom',8.36,.85),('wind',8.36,.75),('leak',9.2,.7),('squish',9.2,.45),('inhala',10.4,.6),('stretch',11.65,.5),('squish',12.2,.5),('achis',13.24,1),('splash',13.3,.45),('clang',14.83,.95),('clang',15.13,1),
 ('xiula',15.9,.4),('thud',18.38,.5),('stretch',18.5,.5),('thud',19.4,.5),('heart',19.7,.5),('heart',20.2,.55),('thud',20.86,.5),('stretch',20.95,.6),('squish',21.05,.55),('prrr',21.95,.7),('ding',22.9,.4),('tick',23.45,.5),('bad',24.05,.5),('pluja',24.96,.4),('whoosh',25.0,.4),('glup',25.85,.5),('ding',26.3,.35),('pop',26.64,.45),
 ('squish',27.74,.5),('infla',27.8,.5),('crack',29.0,1),('thud',29.0,.9),('glup',29.72,.7),
 ('thud',16.95,.45),('thud',17.44,.55),('thud',17.93,.65),
 ('stretch',30.15,.4),('boom',30.68,.95),('squish',30.7,.5),('fuita',30.75,.6),('zoom',32.68,.4),('leak',32.75,.5),('bubble',33.4,.45),('bubble',34.2,.4),
 ('cric',35.95,.9),('cric',36.2,.9),('cric',36.45,.9),('cric',36.7,.9)]+[('peta',37.12+.205*i,.8) for i in range(8)]+[('cut',38.74,.5)]+[('paper',38.95+.21*i,.28) for i in range(1,7)]+[
 ('bubble',39.4,.3),('mos',40.62,.7),('mos',41.0,.6),('mos',41.4,.5),('zoom',40.5,.35),('ding',41.98,.4),('mos',42.24,1),('mos',42.62,.6),('mos',42.9,.5),('zoom',43.1,.4),('ding',43.95,.45),
 ('squish',44.98,.4),('infla',45.14,.5),('thud',45.79,1),('bad',45.82,.45),('whoosh',46.4,.45),('ah',46.5,.5),('inhala_c',47.08,.5),('inhala_c',47.6,.55),('whoosh',47.72,.35),('achis',48.34,1),('ding',48.95,.35),
 ('zoom',49.42,.4),('tick',49.78,.4),('zoom',50.84,.4),('achis',51.3,.9),('squish',51.54,.6),('paper',51.34,.6),('zoom',52.02,.35),('tick',52.25,.35),('tick',52.75,.35),('tick',53.2,.35),('achis',53.36,1),('boom',53.36,.8),('pluja',53.45,.3),
 ('zoom',53.86,.35),('ah',53.86,.6),('ah',54.14,.8),('squish',54.48,.6),('infla',54.54,.6),('bad',54.5,.5)]
D=55.3667;d=pathlib.Path('/tmp/tinta');d.mkdir(exist_ok=True)
src=R/'videos/S02-aguanta/estornudo';v=np.load(src/'voice.npy')[:int(round(D*SR))];np.save(d/'voice.npy',v)
J=json.loads((src/'short.json').read_text());o,i=s.mix(R,d,J,{'sfx':SFX,'mut':[[24.0,24.9],[52.05,53.34]]},D);print(o,i)
