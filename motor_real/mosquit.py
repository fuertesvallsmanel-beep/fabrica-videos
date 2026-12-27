# prova: la trompa del mosquit dins la pell. z amunt = superfície. python mosquit.py sortida.png t [w mostres]
import sys;sys.path.insert(0,'/home/claude/fabrica-videos/motor_real')
from real import *
def munta():
    s=neta();mon((.55,.20,.20),.22)
    derm=carn('derm',(.86,.36,.29),sss=.55,esc=.22,bump=.35,bs=3.2,vetes=((.74,.20,.19),.62,.09),rug=.36)
    epi=carn('epi',(.94,.52,.38),sss=.6,esc=.18,bump=.3,bs=6,bs2=9,rug=.4,coat=.3)
    greix=carn('greix',(.98,.70,.30),sss=.7,rad=(1,.6,.2),esc=.3,bump=.14,bs=2.2,rug=.25,coat=.9,var=.18)
    col=carn('col',(.95,.60,.52),sss=.7,esc=.2,bump=.4,bs=9,rug=.3,coat=.7)
    gl=carn('gl',(.70,.028,.022),sss=.5,rad=(1,.12,.08),esc=.1,bump=.05,bs=3,rug=.28,coat=.6,var=.15)
    paret=membrana('paret',(.86,.16,.15),.10,.95)
    trompa=carn('trompa',(.30,.12,.06),sss=.15,esc=.05,bump=.4,bs=8,bs2=40,rug=.3,coat=.8);ambre=membrana('ambre',(.86,.48,.18),.30,.95);fina=carn('fina',(.62,.34,.17),sss=.2,esc=.05,bump=.1,rug=.22,coat=1)
    saltub=membrana('saltub',(.45,.80,.62),.55,1)
    saliva=membrana('saliva',(.45,.95,.70),.30,.95,.08);_i=saliva.node_tree.nodes['Principled BSDF'].inputs;_i['Emission Color'].default_value=(.25,1,.55,1);_i['Emission Strength'].default_value=.10
    # paret del fons: dermis
    graella(150,150,lambda u,v:((u-.5)*22,5.2+1.1*ns(u*5,v*5,1)+.35*ns(u*16,v*16,4),-9+v*12.4),derm,'fons')
    nit=bpy.data.materials.new('nit');nit.use_nodes=True;I=nit.node_tree.nodes['Principled BSDF'].inputs;I['Base Color'].default_value=(0,0,0,1);I['Emission Color'].default_value=(.035,.05,.20,1);I['Emission Strength'].default_value=1.0;graella(2,2,lambda u,v:((u-.5)*60,14,v*30-2),nit,'nit')
    # epidermis en secció: la cara del tall passa just darrere de l'agulla (y=.05); la superfície queda a dalt
    def tall(u,v):
        x=(u-.5)*16;k=v*1.6
        base=2.75+.34*math.sin(x*1.9+1.3*ns(x*.4,0,2))+.16*ns(x*1.7,1,5);dalt=4.15+.10*ns(x*.9,2,8)+.05*math.sin(x*5)
        if k<=1:return(x,.05+.05*ns(x*4,k*5,3)+.10*(4*(k-.5)**4)+.1*(k<.06),base+(dalt-base)*k)
        q=(k-1)/.6;return(x,.13+q*7,dalt+.12*ns(x*.9,q*7,8)*min(1,q*4)+.05*math.sin(q*3))
    S_epi=graella(240,110,tall,epi,'epi');S_epi.shape_key_add(name='Basis');K=S_epi.shape_key_add(name='forat')
    for v in K.data:
        c=v.co;g=math.exp(-((c.x+.10)/.26)**2);h=max(0,(c.z-2.6)/1.55);c.z-=.30*math.exp(-(c.x/.75)**2)*h;c.y+=.30*g*math.exp(-((c.y-.05)/.8)**2)
    capa=carn('capa',(.96,.72,.56),sss=.5,esc=.12,bump=.2,bs=7,rug=.5,coat=.15)
    s['x']=1
    # greix a baix
    for i in range(46):
        x=R.uniform(-6,6);y=R.uniform(-1.6,4.6);r=R.uniform(.62,1.15);k=R.random()*9
        esfera(r,44,greix,(x,y,-4.15+R.uniform(-.5,.45)-.12*max(0,1.5-y)),lambda v,k=k:v*(1+.10*ns(v.x*1.1+k,v.y*1.1,v.z*1.1)))
    # fibres de col·lagen
    for i in range(52):
        a=R.choice((-.35,.3,.9,-1.0))+R.uniform(-.25,.25);x=R.uniform(-5,5);y=1.9+3.2*R.random()**.7;z=R.uniform(-3.4,3.0);w=R.uniform(.014,.055)*(1.7 if R.random()<.12 else 1);L=R.uniform(13,17);f=R.random()*6;A=R.uniform(.12,.4)
        tub([(x+(k-4)*L/8*math.cos(a)-A*math.sin(a)*math.sin(k*1.4+f),y+.3*math.sin(k*1.1+f),min(2.75,z+(k-4)*L/8*math.sin(a)+A*math.cos(a)*math.sin(k*1.4+f))) for k in range(9)],w,col,'fib',3)
    # capil·lar
    V=[(-8,1.3,-1.55),(-4.5,.5,-.75),(-1.5,.05,-1.25),(1.5,.05,-1.35),(4.5,.6,-.7),(8,1.6,-1.2)]
    s['vas']=1;c=tub(V,.86,paret,'vas',12,False);c.data.resolution_u=30
    for (p,r) in(((( 1.6,.75,-1.0),(2.6,1.5,.3),(2.3,2.2,1.6),(3.2,2.9,2.8)),.3),(((-2.6,.8,-1.0),(-3.4,1.7,.2),(-3.0,2.4,1.5),(-4.2,3.2,2.6)),.26)):tub(p,r,paret,'br',8,False)
    G=[globul(gl,.215)]
    for i in range(1,120):o=G[0].copy();bpy.context.collection.objects.link(o);G.append(o)
    # trompa: feix de 6 estilets. L'origen és la punta
    e=bpy.data.objects.new('feix',None);bpy.context.collection.objects.link(e);T={}
    acer=carn('acer',(.30,.13,.07),sss=.1,esc=.05,bump=.12,bs=8,rug=.22,coat=1);acer.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.35
    T['lab']=tub([(0,0,-.05),(0,0,.25),(0,0,1.2),(0,0,4),(0,0,9)],.15,ambre,'lab',8,False,[.45,.8,1,1,1.05]);T['sang']=tub([(0,0,.0),(0,0,1.2),(0,0,4),(0,0,9)],.095,gl,'sang',6)
    for i,sg in enumerate((-1,1)):
        # serres: fulla amb dents cap enfora
        def fulla(u,v,sg=sg):
            z=-.42+v**1.4*9.4;a=u*2*math.pi;w=.085*sm(-.46,.35,z)+.008;cx=sg*(.05+.15*sm(-.42,.7,z));fr=((z+.42)/.135)%1;d=.075*fr*sm(-.38,-.1,z)*(1-sm(1.5,1.9,z));X=math.cos(a);return(cx+X*w+(sg*d if X*sg>0 else 0)*abs(X),-.13+math.sin(a)*w*.55*(1-.5*max(0,X*sg)*(d>0)),z)
        o=T['s%d'%i]=graella(20,900,fulla,acer,'s%d'%i)
        T['o%d'%i]=tub([(sg*.02,.10,-.12),(sg*.10,.10,.4),(sg*.13,.10,1.4),(sg*.13,.10,9)],.062,fina,'o%d'%i,5,True,[.4,1,1,1])
    T['hip']=tub([(.0,-.18,-.2),(.0,-.21,.5),(0,-.21,4),(0,-.2,9)],.05,saltub,'hip',6,False,[.45,1,1,1])
    for o in T.values():o.parent=e
    # beina: es queda fora, a dalt; plegada
    sal=[esfera(.1,28,saliva,nom='sal') for _ in range(16)]
    llum('clau',(-4.8,-6,6),(0,.4,-.8),1050,3.2,(1,.88,.76));llum('contra',(5,3.2,.9),(0,.3,-1),780,2.0,(1,.40,.28));llum('fred',(6.5,-5,-2.5),(0,0,-1.2),330,2.4,(.50,.74,1));llum('dalt',(-.6,1.2,2.3),(0,.4,-1.2),150,1.4,(1,.74,.58))
    cam=camera((0,-11,-.2),(0,0,-.4),58,.42);return dict(s=s,G=G,e=e,sal=sal,cam=cam,V=V,T=T)
def vas(S,u):
    'punt de l eix real del vas (el NURBS avaluat), no una aproximació'
    if 'eix' not in S:
        o=[o for o in bpy.data.objects if o.name=='vas'][0];c=o.data;b=c.bevel_depth;c.bevel_depth=0;d=bpy.context.evaluated_depsgraph_get();d.update();me=o.evaluated_get(d).to_mesh();S['eix']=[v.co.copy() for v in me.vertices];c.bevel_depth=b;bpy.context.view_layer.update()
    E=S['eix'];x=max(0,min(.9999,u))*(len(E)-1);i=int(x);return E[i].lerp(E[i+1],x-i)
def bez(V,u):
    # mostreja el vas (aprox. Catmull)
    n=len(V)-1;x=max(0,min(.9999,u))*n;i=int(x);f=x-i;P=[Vector(V[max(0,min(n,i+k))]) for k in(-1,0,1,2)];return .5*((2*P[1])+(-P[0]+P[2])*f+(2*P[0]-5*P[1]+4*P[2]-P[3])*f*f+(-P[0]+3*P[1]-3*P[2]+P[3])*f**3)
def estat(S,t):
    'segons dins de l interior: 0.3 tallen · 2.2 obren · 3.85 xucla · 5.5 escup (7.1)'
    e=S['e'];tz=4.55-5.6*(.12*sm(-.2,.35,t)+.63*sm(.3,1.8,t)+.25*sm(1.75,2.25,t));vib=(1-sm(1.9,2.3,t))
    e.location=(.05+.035*math.sin(t*31)*vib,-.05,tz+.05*math.sin(t*27)*vib);e.rotation_euler=(.06,-.10,0)
    bpy.data.objects['epi'].data.shape_keys.key_blocks['forat'].value=sm(.05,.45,t)
    ob=sm(2.2,2.9,t)*(1+.12*math.sin((t-2.9)*13)*math.exp(-3*max(0,t-2.9)))
    for i,sg in enumerate((-1,1)):
        S['T']['s%d'%i].location=(sg*.10*ob,0,.24*math.sin(t*27+i*3.14)*vib+.55*ob);S['T']['s%d'%i].rotation_euler=(0,sg*.03*ob,0)
        S['T']['o%d'%i].location=(sg*.30*ob,0,.0);S['T']['o%d'%i].rotation_euler=(0,-sg*.055*ob,0)
    chu=sm(3.9,4.6,t);q=S['T']['sang'];q.hide_render=chu<.03;q.scale=(1+.12*math.sin(t*14),)*2+(1,);q.location=(0,0,0);q.data.bevel_factor_end=max(.01,chu*.8);S['T']['lab'].location=(0,0,.35-.35*sm(3.2,3.7,t))
    h=sm(5.2,5.75,t);S['T']['hip'].location=(.0,-.03,.5-.5*h)
    tip=Vector((e.location.x,e.location.y,-1.05))
    for i,o in enumerate(S['G']):
        rr=random.Random(i*13+1);u=(((i*.6180339)%1)+t*.032*(1+.12*rr.random()))%1;p=vas(S,u);a=6.2832*((i*.7548776)%1);q=.62*math.sqrt(((i*.5698402)%1));p=p+Vector((0,q*math.cos(a),q*math.sin(a)))
        d=p-tip;L=max(.01,d.length);p=p+Vector((d.x,d.y*.5,d.z))/L*.34*math.exp(-(L/.42)**2)*sm(1.8,2.3,t)*(1-chu)
        k=chu*math.exp(-(L/.95)**2)*(.5+.5*math.sin(t*5+i*2.1));p=p.lerp(tip+Vector((0,-.02,-.12)),k*.55);o.location=p;o.rotation_euler=(rr.random()*6+t*(.4+.6*rr.random()),rr.random()*6+t*.6,rr.random()*6);o.scale=(1-.45*k*sm(.6,1,k),)*3
    for i,o in enumerate(S['sal']):
        t0=5.75+i*.075;v=(t-t0)/1.5;o.hide_render=v<=0;v=max(0,min(1.2,v));w=1-math.exp(-2.6*v);an=i*2.39996;rq=.25+.75*((i*.569)%1);o.location=(e.location.x+.03+1.05*w*math.cos(an)*rq,-.55-.25*w,tz-.22+.52*w*math.sin(an)*rq-.10*w);o.scale=(sm(0,.18,v)*(.38+.5*((i*5)%7)/6),)*3
    a=sm(.9,2.2,t);b=sm(3.0,4.1,t);c=sm(5.1,6.0,t);f=max(-1.0,tz)
    loc=lerp3((.9,-7.0,f+.55),(-.5,-9.2,-.1),a);loc=lerp3(loc,(-.8,-6.3,-.75),b);loc=lerp3(loc,(.55,-5.3,-1.15),c)
    mi=lerp3((.05,0,f+.25),(.05,0,-.55),a);mi=lerp3(mi,(.05,0,-.85),b);mi=lerp3(mi,(.05,0,-.98),c)
    posa(S['cam'],loc,mi,(e.location.x,-.15,mi[2]),.035*math.sin(t*.9))
def lerp3(a,b,k):return tuple(x+(y-x)*k for x,y in zip(a,b))
if __name__=='__main__':
    a=sys.argv;S=munta();s=S['s'];w=int(a[3]) if len(a)>3 else 540;s.render.resolution_x=w;s.render.resolution_y=w*16//9;s.cycles.samples=int(a[4]) if len(a)>4 else 32
    import time
    for q in a[2].split(','):
        t=float(q);estat(S,t);s.render.filepath=f'{a[1]}_{q}.png';t0=time.time();bpy.ops.render.render(write_still=True);print('FET',q,round(time.time()-t0,1),flush=True)
