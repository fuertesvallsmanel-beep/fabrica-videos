# Motor real (Blender/Cycles): materials i peces per a l'interior semirealista. Vegeu GUIA.md
import bpy, math, random
from mathutils import Vector, noise, Matrix, Euler
R=random.Random(7)
def neta():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.transmission_bounces=3;s.cycles.transparent_max_bounces=6;s.cycles.use_light_tree=False;s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False
    s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.08;s.render.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    s.render.resolution_percentage=100;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;return s
def mon(c=(.5,.2,.18),k=.4):
    n=bpy.context.scene.world.node_tree.nodes;b=n.get('Background') or n.new('ShaderNodeBackground');b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=k
def carn(nom,col,sss=.35,rad=(1,.32,.2),esc=.12,rug=.32,bump=.25,bs=5.,vetes=None,coat=.5,tr=0,alpha=1,bs2=26.,var=.35):
    m=bpy.data.materials.new(nom);m.use_nodes=True;N=m.node_tree.nodes;K=m.node_tree.links;p=N['Principled BSDF'];p.subsurface_method='BURLEY';I=p.inputs
    tc=N.new('ShaderNodeTexCoord');n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=bs*.35;n1.inputs['Detail'].default_value=5;K.new(tc.outputs['Object'],n1.inputs['Vector'])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*[c*(1-var) for c in col],1);mx.inputs[7].default_value=(*[min(1,c*(1+var*.5)) for c in col],1);K.new(n1.outputs[0],mx.inputs[0]);out=mx.outputs[2]
    if vetes:
        v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=vetes[1];dn=N.new('ShaderNodeTexNoise');dn.inputs['Scale'].default_value=vetes[1]*.8;add=N.new('ShaderNodeVectorMath');add.operation='ADD';K.new(tc.outputs['Object'],add.inputs[0]);K.new(dn.outputs[1],add.inputs[1]);K.new(add.outputs[0],v.inputs['Vector'])
        cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=0;cr.color_ramp.elements[0].color=(1,1,1,1);cr.color_ramp.elements[1].position=vetes[2];cr.color_ramp.elements[1].color=(0,0,0,1);K.new(v.outputs[0],cr.inputs[0])
        m2=N.new('ShaderNodeMix');m2.data_type='RGBA';K.new(cr.outputs[0],m2.inputs[0]);K.new(out,m2.inputs[6]);m2.inputs[7].default_value=(*vetes[0],1);out=m2.outputs[2]
    K.new(out,I['Base Color']);I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=rad;I['Subsurface Scale'].default_value=esc;I['Roughness'].default_value=rug;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12;I['Transmission Weight'].default_value=tr;I['Alpha'].default_value=alpha
    b1=N.new('ShaderNodeTexNoise');b1.inputs['Scale'].default_value=bs;b1.inputs['Detail'].default_value=6;b2=N.new('ShaderNodeTexVoronoi');b2.inputs['Scale'].default_value=bs2
    for q in(b1,b2):K.new(tc.outputs['Object'],q.inputs['Vector'])
    a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';K.new(b2.outputs[0],a.inputs[0]);a.inputs[1].default_value=.22;K.new(b1.outputs[0],a.inputs[2]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.1;K.new(a.outputs[0],bp.inputs['Height']);K.new(bp.outputs[0],I['Normal']);return m
def vidre(nom,col,rug=.08,ior=1.34,alpha=1):
    m=bpy.data.materials.new(nom);m.use_nodes=True;I=m.node_tree.nodes['Principled BSDF'].inputs;I['Base Color'].default_value=(*col,1);I['Transmission Weight'].default_value=1;I['Roughness'].default_value=rug;I['IOR'].default_value=ior;I['Alpha'].default_value=alpha;return m
def membrana(nom,col,centre=.16,vora=.92,rug=.18):
    'membrana humida: gairebé transparent de cara i opaca de costat'
    m=bpy.data.materials.new(nom);m.use_nodes=True;N=m.node_tree.nodes;K=m.node_tree.links;N['Principled BSDF'].subsurface_method='BURLEY';I=N['Principled BSDF'].inputs;I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=rug;I['Coat Weight'].default_value=1;I['Coat Roughness'].default_value=.06;I['Subsurface Weight'].default_value=.3;I['Subsurface Scale'].default_value=.08
    lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.42;mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=centre;mr.inputs[4].default_value=vora;K.new(lw.outputs[1],mr.inputs[0]);K.new(mr.outputs[0],I['Alpha']);return m
def pla_mat(nom,img=None):
    m=bpy.data.materials.new(nom);return m
def ob(nom,me,mat=None,loc=(0,0,0)):
    o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);o.location=loc
    if mat:o.data.materials.append(mat)
    return o
def suau(o):
    for p in o.data.polygons:p.use_smooth=True
    return o
def esfera(r=1,seg=48,mat=None,loc=(0,0,0),f=None,nom='e'):
    import bmesh
    me=bpy.data.meshes.new(nom);b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=r)
    if f:
        for v in b.verts:v.co=Vector(f(v.co.copy()))
    b.to_mesh(me);b.free();return suau(ob(nom,me,mat,loc))
def tub(pts,r,mat,nom='t',res=6,cap=True,radis=None):
    c=bpy.data.curves.new(nom,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res;c.resolution_u=14;c.use_fill_caps=cap;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for i,(p,q) in enumerate(zip(s.points,pts)):p.co=(*q,1);p.radius=radis[i] if radis else 1
    s.order_u=4;s.use_endpoint_u=True;o=bpy.data.objects.new(nom,c);bpy.context.collection.objects.link(o);c.materials.append(mat);return o
def graella(nx,ny,f,mat,nom='g'):
    me=bpy.data.meshes.new(nom);V=[f(i/(nx-1),j/(ny-1)) for j in range(ny) for i in range(nx)];P=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)];me.from_pydata(V,[],P);return suau(ob(nom,me,mat))
def globul(mat,r=.2,nom='gr'):
    def f(v):
        d=math.hypot(v.x,v.y)/r;g=.32*(.42+1.35*min(d,1)**2-.9*min(d,1)**4);return(v.x,v.y,(1 if v.z>0 else -1)*g*r*math.sqrt(max(0,1-min(1,d*d)))*1.35)
    return esfera(r,40,mat,f=f,nom=nom)
def llum(nom,loc,cap_a,e,mida,col=(1,1,1)):
    l=bpy.data.lights.new(nom,'AREA');l.shape='DISK';l.energy=e;l.size=mida;l.color=col;o=bpy.data.objects.new(nom,l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(cap_a)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(loc,mira,lent=50,f=1.2,focus=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);bpy.context.scene.camera=o;c.lens=lent;c.sensor_fit='VERTICAL';c.dof.use_dof=True;c.dof.aperture_fstop=f;posa(o,loc,mira,focus);return o
def posa(o,loc,mira,focus=None,roll=0):
    o.location=loc;q=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')).to_euler();o.data.dof.focus_distance=(Vector(focus or mira)-Vector(loc)).length
def sm(a,b,x):
    x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def ns(x,y,z):return noise.noise(Vector((x,y,z)))
