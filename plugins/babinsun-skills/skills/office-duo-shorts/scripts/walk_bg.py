"""Render the looping 3D office walk (black and white, soft fade). Office style "A".
usage: python3 walk_bg.py [--samples 24] [--percent 100]      needs: pip install bpy
Renders 56 frames into assets/bg/. Frames already there are skipped, so it can be restarted."""
import bpy, math, random, argparse, os, sys
from mathutils import Vector
ap=argparse.ArgumentParser(); ap.add_argument('--samples',type=int,default=24); ap.add_argument('--percent',type=int,default=100)
ap.add_argument('--frames',default=None,help='e.g. 0 or 0,14 (default all)')
a,_=ap.parse_known_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:])
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','bg'); os.makedirs(OUT,exist_ok=True)
P=1.68; LOOP=56          # one module of office = what the camera travels in one loop
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
FOG=.80
def fogged(name,col,emit=False,rough=.85):
    """surface that fades into pale grey with distance from the camera"""
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    N=nt.nodes.new
    if emit: s=N('ShaderNodeEmission'); s.inputs[0].default_value=(col,col,col,1)
    else: s=N('ShaderNodeBsdfPrincipled'); s.inputs['Base Color'].default_value=(col,col,col,1); s.inputs['Roughness'].default_value=rough
    f=N('ShaderNodeEmission'); f.inputs[0].default_value=(FOG,FOG,FOG,1)
    cd=N('ShaderNodeCameraData'); r=N('ShaderNodeMapRange')
    r.inputs['From Min'].default_value=5; r.inputs['From Max'].default_value=24; r.inputs['To Min'].default_value=0; r.inputs['To Max'].default_value=1
    mx=N('ShaderNodeMixShader'); o=N('ShaderNodeOutputMaterial')
    nt.links.new(cd.outputs['View Distance'],r.inputs['Value']); nt.links.new(r.outputs['Result'],mx.inputs[0])
    nt.links.new(s.outputs[0],mx.inputs[1]); nt.links.new(f.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    return m
clay=fogged('clay',.72); clay2=fogged('clay2',.52); mid=fogged('mid',.40); dark=fogged('dark',.22)
scr=fogged('scr',.03,True); lit=fogged('lit',.80,True); g1=fogged('g1',.42,True); g2=fogged('g2',.18,True)
module=bpy.data.collections.new('module')
def add(me,m):
    me.materials.append(m); o=bpy.data.objects.new('o',me); module.objects.link(o); return o
def box(x,y,z,sx,sy,sz,m=clay,bev=.012,rz=0):
    v=[(i*sx/2,j*sy/2,k*sz/2) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f); o=add(me,m); o.location=(x,y,z); o.rotation_euler.z=rz
    if bev: md=o.modifiers.new('bv','BEVEL'); md.width=min(bev,min(sx,sy,sz)*.3); md.segments=2
    return o
def cyl(x,y,z,r,h,m=clay,n=24,r2=None):
    r2=r if r2 is None else r2
    v=[(r*math.cos(t),r*math.sin(t),-h/2) for t in [2*math.pi*i/n for i in range(n)]]
    v+=[(r2*math.cos(t),r2*math.sin(t),h/2) for t in [2*math.pi*i/n for i in range(n)]]
    f=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    me=bpy.data.meshes.new('c'); me.from_pydata(v,[],f); o=add(me,m); o.location=(x,y,z); return o
def ball(x,y,z,r,m=clay,sc=(1,1,1)):
    n,k=20,12; v=[];f=[]
    for j in range(k+1):
        t=math.pi*j/k
        for i in range(n):
            u=2*math.pi*i/n; v.append((r*sc[0]*math.sin(t)*math.cos(u),r*sc[1]*math.sin(t)*math.sin(u),r*sc[2]*math.cos(t)))
    for j in range(k):
        for i in range(n): f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    me=bpy.data.meshes.new('s'); me.from_pydata(v,[],f); o=add(me,m); o.location=(x,y,z)
    for p in me.polygons: p.use_smooth=True
    return o
def screen(x,y,z,w,h):
    box(x,y,z,w,.01,h,scr,bev=0); f=y-.008
    box(x,f,z+h*.39,w*.92,.004,h*.09,g1,bev=0); box(x-w*.2,f,z-h*.05,w*.46,.004,h*.6,g2,bev=0)
    for k in range(4):
        L=random.uniform(.2,.4)*w; box(x+w*.08+L/2,f,z+h*.2-k*h*.16,L,.004,h*.06,lit if k%2 else g1,bev=0)
def station(x,y,busy):
    box(x,y,.76,1.24,.66,.055)
    for dx in (-.57,.57): box(x+dx,y,.37,.05,.6,.74)
    box(x,y+.16,.81,.22,.16,.025); box(x,y+.2,.92,.05,.04,.22)
    box(x,y+.19,1.14,.66,.045,.42,mid); screen(x,y+.16,1.14,.61,.37)
    box(x-.04,y-.16,.80,.44,.15,.022)
    for r in range(3):
        for c in range(11): box(x-.23+c*.038,y-.205+r*.042,.816,.028,.03,.012,clay2,bev=0)
    box(x+.27,y-.16,.805,.07,.1,.035,bev=.02); cyl(x-.46,y-.05,.85,.045,.12,mid)
    for i in range(random.randint(1,4)): box(x+.45,y+.05,.795+i*.018,.24,.3,.016,rz=random.uniform(-.2,.2))
    cy=y-.58
    cyl(x,cy,.05,.28,.04,mid,n=5); cyl(x,cy,.25,.035,.4,mid); box(x,cy,.47,.48,.46,.08,bev=.04)
    box(x,cy-.24,.82,.44,.07,.56,clay2,bev=.035)
    if busy:
        ball(x,cy+.02,.88,.2,sc=(1,.7,1.55)); ball(x,cy+.06,1.36,.14)
        for s in (-1,1):
            q=box(x+s*.21,cy+.2,.93,.08,.4,.08,bev=.035); q.rotation_euler.x=-.18
            ball(x+s*.19,cy+.41,.85,.047); box(x+s*.11,cy+.18,.55,.13,.42,.13,bev=.06)
# ---- one module, y in [0,P): everything here repeats ----
box(0,P/2,-.05,16,P,.1,bev=0)
box(0,0,.001,16,.012,.002,clay2,bev=0)
for i in range(-8,9): box(i*.9,P/2,.001,.012,P,.002,clay2,bev=0)
for x,busy in ((-1.5,True),(1.5,False),(-2.95,False),(2.95,True)): station(x,.95,busy)
for sx in (-4.3,4.3):
    box(sx,P/2,1.9,.2,P,3.8)
    xx=sx-math.copysign(.12,sx)
    box(xx,P/2,2.2,.04,1.2,1.5,lit,bev=0)
    for dy in (-.6,0,.6): box(xx-math.copysign(.03,sx),P/2+dy,2.2,.06,.06,1.55,mid)
    box(xx-math.copysign(.1,sx),P/2,1.35,.24,1.45,.07,clay2)
for x in (-1.9,1.9):
    cyl(x,.4,3.6,.008,1.0,mid); cyl(x,.4,3.0,.28,.2,r2=.07); ball(x,.4,2.9,.085,lit)
# plant in the gap between desk columns
cyl(-2.22,.2,.22,.13,.44,r2=.19)
for i in range(60): ball(-2.22+random.gauss(0,.09),.2+random.gauss(0,.09),.72+random.gauss(0,.15),random.uniform(.04,.085),clay,sc=(1,1,.6))
for k in range(-3,19):
    e=bpy.data.objects.new('m%d'%k,None); e.instance_type='COLLECTION'; e.instance_collection=module; e.location=(0,k*P,0); C.objects.link(e)
# only light that does not change while the camera moves
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True
bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=.55
l=bpy.data.lights.new('s','SUN'); l.energy=1.5; l.angle=math.radians(8)
o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(math.radians(32),math.radians(-30),0)
cam=bpy.data.cameras.new('cam'); cam.lens=34; cam.sensor_fit='VERTICAL'; cam.sensor_height=36
co=bpy.data.objects.new('cam',cam); C.objects.link(co); S.camera=co
eye=Vector((0,-1.35,2.12)); tgt=Vector((0,3.0,.93)); co.rotation_euler=(tgt-eye).to_track_quat('-Z','Y').to_euler()
cam.dof.use_dof=True; cam.dof.focus_distance=(Vector((0,2.02,1.0))-eye).length; cam.dof.aperture_fstop=2.8
S.render.engine='CYCLES'; S.cycles.samples=a.samples; S.cycles.use_denoising=True; S.cycles.max_bounces=4
S.render.use_persistent_data=True
try:   # use the graphics card when there is one (RTX: OptiX)
    pr=bpy.context.preferences.addons['cycles'].preferences
    for kind in ('OPTIX','CUDA','HIP','METAL'):
        try: pr.compute_device_type=kind
        except TypeError: continue
        pr.get_devices()
        if any(d.type==kind for d in pr.devices):
            for d in pr.devices: d.use=d.type==kind
            S.cycles.device='GPU'; print('rendering on',kind); break
except Exception as err: print('GPU not used:',err)
S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=a.percent
S.view_settings.view_transform='Standard'; S.view_settings.exposure=-.34
S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=94; S.render.image_settings.color_mode='BW'
for i in ([int(x) for x in a.frames.split(',')] if a.frames else range(LOOP)):
    path=os.path.join(OUT,'f_%02d.jpg'%i)
    if os.path.exists(path): continue
    co.location=eye+Vector((0,-P*i/LOOP,0))     # camera backs away as the friends walk forward
    S.render.filepath=path; bpy.ops.render.render(write_still=True); print('frame',i,flush=True)
