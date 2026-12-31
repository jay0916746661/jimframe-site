"""百科全書《舞台出現》3D 鏡頭（直式）。用法同 phi_bl.py：enc_bl.py <e3|e4|e5> <資料夾> <秒> <fps> <寬>；環境變數 SPP、CH=i/n"""
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/enc'); os.chdir(H+'/enc')
OUT=sys.argv[2] if os.path.isabs(sys.argv[2]) else os.path.join(os.environ.get('GITHUB_WORKSPACE',os.getcwd()),sys.argv[2])
from lib import *; import scenes
sc,T,fps,W=sys.argv[1],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); Hh=int(W*16/9)//2*2
spp=int(os.environ.get('SPP',16)); i,n=map(int,os.environ.get('CH','0/1').split('/')); N=round(T*fps)
ease=lambda x:x*x*(3-2*x)
def look(o,to): o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
s=getattr(scenes,{'e3':'s3','e4':'s4','e5':'s5'}[sc])(W,Hh,spp)
c=s.camera; s.cycles.use_animated_seed=True
if sc=='e3':
    c.data.lens=24; birds=[o for o in bpy.data.objects if o.name.startswith('pe')]; z0=[b.rotation_euler.z for b in birds]; p0=[b.location.copy() for b in birds]
    def upd(t):
        u=ease(t/T); c.location=(-.30+.25*u,-13.1+3.4*u,-.55-.55*u); look(c,(.05,0,-.55-.35*u)); c.data.dof.focus_distance=abs(c.location.y+.6)
        for k,b in enumerate(birds):
            q=lambda a,d:ease(min(1,max(0,(t-a)/d)))
            b.rotation_euler.z=z0[k]+(.30 if k else -.26)*(q(1.6+k*1.5,.22)-q(3.1+k*1.6,.25))
            b.location.z=p0[k].z+.05*abs(math.sin(math.pi*q(1.6+k*1.5,.22)))+.012*math.sin(t*2.1+k)
            b.rotation_euler.y=.05*math.sin(t*3.0+k*2)*(1 if int(t*1.3+k)%3==0 else .25)
elif sc=='e4':
    v=[]
    for m in (bpy.data.materials['d'],bpy.data.materials['a']):
        t_=m.node_tree; L=t_.links.new; p=[x for x in t_.nodes if x.type=='BSDF_PRINCIPLED'][0]
        oi=t_.nodes.new('ShaderNodeObjectInfo'); val=t_.nodes.new('ShaderNodeValue'); v.append(val)
        mr=t_.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; sub=t_.nodes.new('ShaderNodeMath'); sub.operation='SUBTRACT'
        L(oi.outputs['Random'],sub.inputs[0]); L(val.outputs[0],sub.inputs[1]); L(sub.outputs[0],mr.inputs[0]); mr.inputs['From Min'].default_value=0; mr.inputs['From Max'].default_value=.03; mr.inputs['To Max'].default_value=1.15
        L(mr.outputs[0],p.inputs['Emission Strength'])
        r=t_.nodes.new('ShaderNodeMath'); r.operation='MULTIPLY'; r.inputs[1].default_value=37.0; f=t_.nodes.new('ShaderNodeMath'); f.operation='FRACT'; g=t_.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.5
        mx=t_.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; col=[k for k in mx.inputs if k.type=='RGBA']; col[0].default_value=(1,.36,.07,1); col[1].default_value=(.16,.42,1,1)
        L(oi.outputs['Random'],r.inputs[0]); L(r.outputs[0],f.inputs[0]); L(f.outputs[0],g.inputs[0]); L(g.outputs[0],mx.inputs[0]); L([k for k in mx.outputs if k.type=='RGBA'][0],p.inputs['Emission Color'])
    c.data.lens=36
    def upd(t):
        x=min(1,max(0,(t-.9)/(T*.55))); 
        for k in v: k.outputs[0].default_value=-.05+1.06*(1-(1-x)**2.2)
        u=ease(t/T); c.location=(1.9-1.2*u,-4.6+3.6*u,4.6-2.0*u); look(c,(-.1,8.2,.75)); c.data.dof.focus_distance=(Vector((0,7.8,.62))-c.location).length
elif sc=='e5':
    [o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0].name=='f'][0].scale=(8,8,1)
    e=link(bpy.data.objects.new('spin',None)); e.location=(0,.34,1.30); bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.name.startswith('fil') or (o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('q')): o.parent=e; o.matrix_parent_inverse=e.matrix_world.inverted()
    # 彈簧量到的是風暴：指針抖動
    nd=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0].name=='nd'][0]; c.data.lens=36
    def upd(t):
        e.rotation_euler=(.35*math.sin(t*1.3),.30*math.sin(t*1.7+1),t*1.15); e.scale=(1,)*3 if False else (.80+.03*math.sin(t*5),)*3
        a=-.85+.10*math.sin(t*9)*math.sin(t*2.3)-.5*(1-ease(min(1,t/.8))); nd.rotation_euler.z=a; nd.location.x=-.13*math.sin(a)*.72; nd.location.y=-1.02+.13*math.cos(a)*.72
        u=ease(t/T); g=.42-.62*u; r=6.3-1.1*u; c.location=(r*math.sin(g),-r*math.cos(g),3.5-.8*u); look(c,(0,-.10,.80)); c.data.dof.focus_distance=(Vector((0,-.6,1))-c.location).length
os.makedirs(OUT,exist_ok=True)
only=os.environ.get('ONLY'); fr=[int(float(k)*fps) for k in only.split(',')] if only else range(N*i//n,N*(i+1)//n)
for k in fr:
    upd(k/fps); s.frame_set(k+1); go(f'{OUT}/{k:05d}.png'); print('F',k,flush=True)
