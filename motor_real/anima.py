# render d'una escena real per fotogrames, reprenible: python anima.py mosquit /tmp/bl/f 0 7.1 15 540 6
import sys,os,importlib,time,bpy;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
m,d,a,b,fps,w,k=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]);os.makedirs(d,exist_ok=True)
M=importlib.import_module(m);X=M.munta();s=X['s'];s.render.resolution_x=w;s.render.resolution_y=w*16//9;s.cycles.samples=k;t0=time.time()
for i in range(round((b-a)*fps)):
    f=f'{d}/{i:04d}.png'
    if os.path.exists(f):continue
    M.estat(X,a+i/fps);s.render.filepath=f;bpy.ops.render.render(write_still=True);print('FET',i,round(time.time()-t0),flush=True)
print('FINAL',flush=True)
