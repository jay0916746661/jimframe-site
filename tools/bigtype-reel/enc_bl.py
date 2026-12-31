"""百科全書《舞台出現》3D 鏡頭（直式）。用法同 phi_bl.py：enc_bl.py <e1|e3|e4|e5|e7|e8，橫式加 h> <資料夾> <秒> <fps> <寬>；環境變數 SPP、CH=i/n"""
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/enc'); os.chdir(H+'/enc')
OUT=sys.argv[2] if os.path.isabs(sys.argv[2]) else os.path.join(os.environ.get('GITHUB_WORKSPACE',os.getcwd()),sys.argv[2])
from lib import *; import scenes
sc,T,fps,W=sys.argv[1],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); LAND=sc.endswith('h'); sc=sc.rstrip('h'); Hh=int(W*(9/16 if LAND else 16/9))//2*2
spp=int(os.environ.get('SPP',16)); i,n=map(int,os.environ.get('CH','0/1').split('/')); N=round(T*fps)
ease=lambda x:x*x*(3-2*x)
def look(o,to): o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
if sc[0]=='a':
    import apl; s,upd=apl.anim(sc,W,Hh,spp,T); s.cycles.use_animated_seed=True; s.cycles.max_bounces=10; s.cycles.transmission_bounces=10; s.render.use_persistent_data=True; os.makedirs(OUT,exist_ok=True)
    only=os.environ.get('ONLY'); fr=[int(float(k)*fps) for k in only.split(',')] if only else range(N*i//n,N*(i+1)//n)
    for k in fr: upd(k/fps); s.frame_set(k+1); go(f'{OUT}/{k:05d}.png'); print('F',k,flush=True)
    sys.exit()
s=getattr(scenes,{'e3':'s3','e4':'s4','e5':'s5','e7':'s7','e8':'s8','e1':'s1','e9':'s9','e6':'s6'}[sc])(W,Hh,spp)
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
if sc=='e7':
    # 電子一顆一顆落下：點雲依序出現，先慢後快
    P=[bpy.data.objects['dots'],bpy.data.objects['hot']]; allp=[[tuple(v.co) for v in o.data.vertices] for o in P]; ball=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0].name=='e'][0]
    random.seed(3); [random.shuffle(a) for a in allp]; c.data.lens=20
    def upd(t):
        x=min(1,t/(T*.9)); f=min(1,.0006*(math.exp(7.45*x)-1)/1.03+.0002*x*10)
        for o,a in zip(P,allp):
            k=max(1,int(len(a)*f)); me=o.data; me.clear_geometry(); me.from_pydata(a[:k],[],[]); me.update()
        q=(t*1.6)%1; tx,ty,tz=allp[1][int(t*1.6)%200]; ball.location=(tx*.25+(tx-tx*.25)*q,-3+8.8*q,2.2+(tz-2.2)*q)
        u=ease(t/T); c.location=(-.6+.9*u,-7.4+2.0*u,1.35+.2*u); look(c,(-.1,6,2.45))
elif sc=='e8':
    e=bpy.data.objects['el']; P0=[v.co.copy() for v in e.data.vertices]; core=Vector((0,13,2.6)); c.data.lens=30
    fog=[n for m in bpy.data.materials if m.name=='vol' for n in m.node_tree.nodes if n.type=='PRINCIPLED_VOLUME'][0]
    def upd(t):
        u=ease(t/T); esc=ease(min(1,max(0,(t-T*.35)/(T*.55))))
        c.location=(-1.2+1.2*u,-3.0+3.2*u,.9+.7*u); look(c,(.1,13,2.7))
        for v,p in zip(e.data.vertices,P0):
            d=p-core; a=t*.35/max(1,d.length*.5); r=d.length*(1-.0*esc); q=Vector((d.x*math.cos(a)-d.y*math.sin(a),d.x*math.sin(a)+d.y*math.cos(a),d.z)); w=core+q*(1+1.9*esc); d2=w-c.location; v.co=w if d2.length>3.2 else Vector((0,-60,0))
        e.data.update(); fog.inputs['Density'].default_value=.050*(1-.88*esc)
        c.location=(-1.2+1.2*u,-3.0+3.2*u,.9+.7*u); look(c,(.1,13,2.7))
elif sc=='e6':
    c.data.lens=36; O={k:bpy.data.objects[k] for k in('p1','n1','p2','n2')}; fl=[o for o in bpy.data.objects if o.type=='LIGHT' and o.name.startswith('flash')][0]
    e_=lambda t,a,d:ease(min(1,max(0,(t/T-a)/d)))
    def upd(t):
        j1,j2=e_(t,.08,.24),e_(t,.48,.22); R=.5
        for g,(a,b) in ((-1,('p1','n1')),(1,('p2','n2'))):
            cx=g*(1.75*(1-j2)+R*.62*j2); cz=g*.35*(1-j2); th=t*(.5+1.1*j1)*g+(0 if g<0 else 1.2)
            sp=1.25*(1-j1)+R*.86*j1; v=Vector((math.cos(th)*sp,math.sin(th)*sp*.55,math.sin(th)*sp*.8))
            if j2>0: w=Vector((0,.5*R*1.0*g,R*.86)); w.rotate(__import__('mathutils').Euler((t*.9,t*.5,0))); v=v*(1-j2)+w*j2
            for k,q in((a,1),(b,-1)): O[k].location=Vector((cx,0,cz))+v*q; O[k].rotation_euler=(t*.8*q,t*.6,g*t*.5)
        f=math.exp(-((t/T-.31)/.018)**2)*.55+math.exp(-((t/T-.695)/.024)**2)*1.5; fl.data.energy=2600*f+30
        u=ease(t/T); an=-.35+.75*t/T; r=9.2-3.6*u; c.location=(r*math.sin(an),-r*math.cos(an),1.3-.9*u); look(c,(0,0,0)); c.data.dof.focus_distance=r-.5
elif sc=='e9':
    c.data.lens=30
    def upd(t):
        u=ease(t/T); a=-.5+1.5*t/T; r=13.5-7.5*u; c.location=(r*math.sin(a),-r*math.cos(a),2.9-2.0*u); look(c,(0,0,0)); c.data.dof.focus_distance=max(.5,r-.7)
elif sc=='e1':
    c.data.lens=46
    def upd(t):
        u=ease(t/T); c.location=(-.9+1.35*u,-5.8+4.2*u,2.4-1.45*u); look(c,(.45+.28*u,2.4-.2*u,.45+.10*u)); c.data.dof.focus_distance=(Vector((.75,1.7,.52))-c.location).length
if LAND: c.data.lens={'e3':27,'e4':40,'e5':33,'e9':38,'e6':44,'e7':36,'e8':38,'e1':70}[sc]
os.makedirs(OUT,exist_ok=True)
only=os.environ.get('ONLY'); fr=[int(float(k)*fps) for k in only.split(',')] if only else range(N*i//n,N*(i+1)//n)
for k in fr:
    upd(k/fps); s.frame_set(k+1); go(f'{OUT}/{k:05d}.png'); print('F',k,flush=True)
