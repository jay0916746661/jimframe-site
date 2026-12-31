import bpy,sys,math,random,os
from mathutils import Vector,Matrix,Euler
S=sys.argv[1];TEST=len(sys.argv)==3 and sys.argv[2]=='t';B=os.path.dirname(os.path.abspath(__file__))+'/';RB=B+'rb/'
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.preferences.addon_enable(module='cycles')
for m in('io_scene_gltf2','io_scene_fbx'):
    try:bpy.ops.preferences.addon_enable(module=m)
    except Exception as e:print(e)
s=bpy.context.scene;s.render.engine='CYCLES';C=s.cycles;C.samples=14;C.use_denoising=True;C.max_bounces=5;C.caustics_reflective=C.caustics_refractive=False;s.render.use_persistent_data=True;C.use_adaptive_sampling=True;C.adaptive_threshold=.05
s.render.resolution_x=720;s.render.resolution_y=672;s.render.fps=30;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - High Contrast' if 'AgX - High Contrast' in [i.identifier for i in bpy.types.ColorManagedViewSettings.bl_rna.properties['look'].enum_items] else 'None'
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=93
R=random.Random(4);col=s.collection
def link(o):col.objects.link(o);return o
def mat(n,c,r=.5,m=0,em=None,e=0,tr=0,ior=1.45,bump=0,bs=40,coat=0,sss=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;t=M.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Transmission Weight'].default_value=tr;b.inputs['IOR'].default_value=ior;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=sss
    if sss:b.inputs['Subsurface Radius'].default_value=(.02,.01,.006)
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=e
    if bump:
        z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bs;z.inputs['Detail'].default_value=6;q=t.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.01;t.links.new(z.outputs[0],q.inputs['Height']);t.links.new(q.outputs[0],b.inputs['Normal'])
    return M
def tex(n,sc=1,tint=None,rough=None,metal=0,disp=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;t=M.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);t.links.new(tc.outputs['Object'],mp.inputs[0])
    def im(k,cs):
        i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(B+f'ph/{n}_{k}.jpg');i.image.colorspace_settings.name=cs;i.projection='BOX';i.projection_blend=.2;t.links.new(mp.outputs[0],i.inputs[0]);return i
    d=im('d','sRGB').outputs[0]
    if tint:x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[7].default_value=(*tint,1);t.links.new(d,x.inputs[6]);d=x.outputs[2]
    t.links.new(d,b.inputs['Base Color'])
    if rough is None and os.path.exists(B+f'ph/{n}_r.jpg'):t.links.new(im('r','Non-Color').outputs[0],b.inputs['Roughness'])
    else:b.inputs['Roughness'].default_value=rough or .7
    b.inputs['Metallic'].default_value=metal
    if os.path.exists(B+f'ph/{n}_h.jpg'):q=t.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.6;q.inputs['Distance'].default_value=.03;t.links.new(im('h','Non-Color').outputs[0],q.inputs['Height']);t.links.new(q.outputs[0],b.inputs['Normal'])
    return M
def mesh(n,v,f,M=None,bev=0,smooth=False):
    m=bpy.data.meshes.new(n);m.from_pydata(v,[],f);m.update();o=link(bpy.data.objects.new(n,m))
    if M:m.materials.append(M)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE';smooth=True
    if smooth:
        for p in m.polygons:p.use_smooth=True
    return o
def box(n,sx,sy,sz,M,loc=(0,0,0),bev=0,par=None):
    x,y,z=sx/2,sy/2,sz/2;o=mesh(n,[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],M,bev);o.location=loc
    if bev:m=o.modifiers.new('w','WEIGHTED_NORMAL')
    if par:o.parent=par
    return o
def lathe(n,prof,M,seg=48,loc=(0,0,0),par=None,smooth=True):
    v=[];f=[];k=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in prof:v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(seg):
        for j in range(k-1):a,b=i*k+j,((i+1)%seg)*k+j;f.append((a,b,b+1,a+1))
    o=mesh(n,v,f,M,smooth=smooth);o.location=loc
    if par:o.parent=par
    return o
def cyl(n,r,h,M,loc=(0,0,0),rot=(0,0,0),par=None,seg=32,b=.0):
    b=b or min(r,h)*.06;o=lathe(n,[(0,-h/2),(r-b,-h/2),(r,-h/2+b),(r,h/2-b),(r-b,h/2),(0,h/2)],M,seg,loc,par);o.rotation_euler=rot;return o
def empty(n='e',loc=(0,0,0),par=None):o=link(bpy.data.objects.new(n,None));o.location=loc;o.parent=par;return o
def area(loc,to,e,sz,c=(1,1,1),sy=None):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=c
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=link(bpy.data.objects.new('l',l));o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def world(h=None,e=1,rot=0,c=(0,0,0),hide=False):
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;t=w.node_tree;b=next(x for x in t.nodes if x.type=='BACKGROUND');b.inputs[1].default_value=e;b.inputs[0].default_value=(*c,1)
    if h:
        i=t.nodes.new('ShaderNodeTexEnvironment');i.image=bpy.data.images.load(B+f'ph/{h}.hdr');tc=t.nodes.new('ShaderNodeTexCoord');m=t.nodes.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,0,rot);t.links.new(tc.outputs['Generated'],m.inputs[0]);t.links.new(m.outputs[0],i.inputs[0]);t.links.new(i.outputs[0],b.inputs[0])
def cam(lens=50,f=None,foc=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_width=36;o=link(bpy.data.objects.new('c',c));s.camera=o
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=foc
    return o
def look(o,p,t,roll=0,fr=None):
    q=(Vector(t)-Vector(p)).to_track_quat('-Z','Y')
    if roll:q=q@Euler((0,0,roll)).to_quaternion()
    o.location=p;o.rotation_mode='QUATERNION';o.rotation_quaternion=q
    if fr is not None:o.keyframe_insert('location',frame=fr);o.keyframe_insert('rotation_quaternion',frame=fr)
def key(o,fr,loc=None,rot=None):
    if loc is not None:o.location=loc;o.keyframe_insert('location',frame=fr)
    if rot is not None:o.rotation_euler=rot;o.keyframe_insert('rotation_euler',frame=fr)
def ph(n,sc=1):
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=B+f'ph/{n}/{n}.gltf');N=[o for o in bpy.data.objects if o not in old];r=empty(n)
    for o in N:
        if o.parent is None:o.parent=r
    r.scale=(sc,)*3;return r,N
ss=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def man(anim=None,clay=None):
    old=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=RB+'Business_Male_03.fbx');N=[o for o in bpy.data.objects if o not in old];arm=next(o for o in N if o.type=='ARMATURE')
    for o in N:
        if o.type=='MESH' and clay:o.data.materials.clear();o.data.materials.append(clay);[setattr(p,'material_index',0) for p in o.data.polygons]
    if not clay:
        TX=RB
        for o in N:
            if o.type!='MESH':continue
            for M in o.data.materials:
                M.use_nodes=True;tr=M.node_tree;b=next(x for x in tr.nodes if x.type=='BSDF_PRINCIPLED');k='head' if 'head' in M.name.lower() else 'opacity' if 'opac' in M.name.lower() else 'body'
                print('MAT',M.name,k)
                for x in list(tr.nodes):
                    if x.type not in('BSDF_PRINCIPLED','OUTPUT_MATERIAL'):tr.nodes.remove(x)
                i=tr.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(TX+f'm020_{k}_color.png');tr.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62;b.inputs['Metallic'].default_value=0;b.inputs['Alpha'].default_value=1
                if k=='opacity':tr.links.new(i.outputs[1],b.inputs['Alpha'])
                elif k!='opacity':
                    q=tr.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(TX+f'm020_{k}_normal.png');q.image.colorspace_settings.name='Non-Color';w=tr.nodes.new('ShaderNodeNormalMap');tr.links.new(q.outputs[0],w.inputs['Color']);tr.links.new(w.outputs[0],b.inputs['Normal'])
    if anim:
        old=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=RB+'Animations/'+anim);A=[o for o in bpy.data.objects if o not in old];a2=next(o for o in A if o.type=='ARMATURE');act=a2.animation_data.action;arm.animation_data_create();arm.animation_data.action=act
        try:arm.animation_data.action_slot=act.slots[0]
        except Exception as e:print('slot',e)
        [bpy.data.objects.remove(o) for o in A]
    print([b.name for b in arm.data.bones][:80]);return arm,N
def tray(M):
    # 圓角托盤：同心圓角矩形往外往上
    def rr(w,h,r,z,k=8):
        p=[]
        for cx,cy,a0 in((w-r,h-r,0),(-w+r,h-r,90),(-w+r,-h+r,180),(w-r,-h+r,270)):
            for i in range(k+1):a=math.radians(a0+90*i/k);p.append((cx+r*math.cos(a),cy+r*math.sin(a),z))
        return p
    L=[rr(.19,.135,.03,0),rr(.205,.15,.04,.002),rr(.222,.166,.05,.02),rr(.228,.172,.055,.023),rr(.236,.18,.06,.022),rr(.236,.18,.06,.018),rr(.226,.17,.053,.017),rr(.206,.15,.042,-.004),rr(.19,.135,.03,-.006)];n=len(L[0]);v=[p for l in L for p in l];f=[tuple(range(n))]
    for a in range(len(L)-1):
        for i in range(n):j=(i+1)%n;f.append((a*n+i,(a+1)*n+i,(a+1)*n+j,a*n+j)[::-1])
    f.append(tuple(range((len(L)-1)*n,len(L)*n))[::-1]);return mesh('tray',v,f,M,smooth=True)
def food(par=None):
    W=mat('plate',(.82,.8,.76),.25,coat=.4);bread=mat('bread',(.62,.38,.17),.85,bump=.5,bs=160);soft=mat('soft',(.86,.74,.52),.95,bump=.6,bs=220);let=mat('let',(.16,.42,.06),.5,bump=.5,bs=60);ham=mat('ham',(.75,.27,.22),.45);ch=mat('ch',(.95,.6,.08),.4)
    P=empty('sand');lathe('pl',[(0,0),(.05,0),(.078,.012),(.08,.014),(.078,.0155),(.05,.004),(0,.004)],W,64,par=P)
    def tri(M,z,h,g=0,wob=0):
        o=[(-.062-g,-.03-g),(.062+g,-.03-g),(0,.04+g)];m=14;v=[];top=[];
        pts=[]
        for i in range(3):
            a,b=o[i],o[(i+1)%3]
            for k in range(m):u=k/m;pts.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,wob*math.sin(k*1.9+i)))
        n=len(pts);v=[(x,y,z+w) for x,y,w in pts]+[(x,y,z+h+w) for x,y,w in pts];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        q=mesh('t',v,f,M,.0015);q.parent=P
    tri(soft,.006,.012);tri(let,.018,.003,.005,.0022);tri(ham,.0215,.004,.002);tri(ch,.0258,.0025,.003);tri(let,.0287,.003,.004,.0018);tri(soft,.032,.012)
    A,_=ph('food_apple_01',.88)
    K=empty('milk');paper=mat('pap',(.86,.88,.9),.35,coat=.3);blue=mat('blu',(.05,.2,.55),.35,coat=.3);box('mb',.058,.058,.075,paper,(0,0,.0375),.002,K);box('ms',.0586,.0586,.03,blue,(0,0,.03),.002,K)
    q=.029;o=mesh('gab',[(-q,-q,.075),(q,-q,.075),(q,q,.075),(-q,q,.075),(-q,0,.098),(q,0,.098),(-q,0,.112),(q,0,.112)],[(0,1,5,4),(2,3,4,5),(4,5,7,6),(0,4,3),(1,2,5)],paper);o.parent=K;sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.0015
    J=empty('jel');gl=mat('gls',(.95,.97,1),.02,tr=1);jm=mat('jm',(.85,.015,.02),.06,tr=.75,ior=1.35);lathe('bowl',[(0,0),(.022,0),(.024,.004),(.04,.03),(.044,.046),(.0415,.046),(.037,.03),(.02,.007),(0,.006)],gl,64,par=J);r=random.Random(3)
    for i in range(16):c=box('j',.017,.017,.017,jm,(r.uniform(-.02,.02),r.uniform(-.02,.02),.02+i*.0024),.002,J);c.rotation_euler=[r.uniform(0,1.5) for _ in 'xyz']
    return P,A,K,J
N=60
if S in('catch','under'):
    N=150;world('bush_restaurant',.8,1.2);T=tray(mat('tr',(.42,.05,.03),.38,coat=.25,bump=.08,bs=500));P,A,K,J=food()
    fin={0:(P,(-.095,.02,.004),.4),1:(A,(.055,.075,.006),1.2),2:(K,(.13,-.02,.004),-.35),3:(J,(.025,-.075,.004),.2)}
    for i,(o,p,rz) in fin.items():
        t0=18+i*27;H=.62;
        for f in range(0,N+1):
            u=(f-(t0-26))/26
            if u<0:z=H;k=1
            elif u<1:z=H*(1-u*u);k=1-u
            else:
                w=f-t0;z=.022*abs(math.sin(w*.33))*math.exp(-w*.16);k=0
            tilt=.5*k+(.10*math.sin((f-t0)*.55)*math.exp(-(f-t0)*.14) if u>=1 else 0)
            key(o,f,(p[0]+.05*k*(1 if i%2 else -1),p[1]+.03*k,p[2]+z),(tilt*(1,-1,1,-1)[i],tilt*.7*(1,1,-1,-1)[i],rz+k*1.6*(1,-1,1,-1)[i]))
    hit=[18+i*27 for i in range(4)]
    for f in range(N+1):d=sum(-.016*math.exp(-(f-h)*.16)*math.sin((f-h)*.42) for h in hit if f>h);key(T,f,(0,0,d));
    for o in(P,A,K,J):o.parent=T
    area((-1.2,-.8,1.6),(0,0,0),34,.9,(1,.9,.76));area((1.4,.9,1.1),(0,0,.05),30,.5,(.7,.85,1))
    c=cam(52,2.2,.72)
    for f in(0,75,150):u=f/150;look(c,(.30-.34*u,-.66+.03*u,.30+.06*u),(0,0,.075-.02*u),0,f)
if S=='miss':
    N=96;world('bush_restaurant',.9,1.2);fl=box('fl',8,8,.1,tex('large_grey_tiles',.55),(0,0,-.05));P,A,K,J=food()
    bpy.ops.rigidbody.world_add();s.rigidbody_world.time_scale=.42;s.rigidbody_world.substeps_per_frame=30;s.rigidbody_world.solver_iterations=30;s.gravity=(0,0,-9.8)
    def rb(o,t,sh,m=.2,b=.25):
        bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.rigidbody.object_add();q=o.rigid_body;q.type=t;q.collision_shape=sh;q.mass=m;q.restitution=b;q.friction=.6;q.use_margin=True;q.collision_margin=.001
    rb(fl,'PASSIVE','BOX')
    # 用看不見的代理物理體帶著食物掉
    inv=mat('inv',(0,0,0))
    def prox(o,sz,off,loc,rot,sph=0):
        p=box('px',*sz,inv,loc);p.rotation_euler=rot;p.hide_render=True;bpy.context.view_layer.update();rb(p,'ACTIVE','SPHERE' if sph else 'BOX',.2,.35 if sph else .12);o.parent=p;o.location=(0,0,off);o.rotation_euler=(0,0,0);return p
    prox(P,(.13,.09,.045),-.022,(-.13,.05,.55),(.5,.3,.4));prox(A,(.085,.085,.085),-.04,(.08,-.02,.72),(.4,.8,0),1);prox(K,(.058,.058,.11),-.055,(.2,.12,.62),(.9,.5,.3));prox(J,(.086,.086,.046),-.023,(-.01,-.12,.8),(-.5,.4,0))
    T=tray(mat('tr',(.42,.05,.03),.38,coat=.25,bump=.08,bs=500));Tp=prox(T,(.46,.35,.03),-.008,(.02,.2,.95),(.5,.2,.3))
    area((-1.2,-.8,1.8),(0,0,0),50,.8,(1,.9,.78));area((1.5,1,1),(0,0,0),26,.5,(.7,.85,1));c=cam(35,2.8,.95)
    for f in(1,96):u=f/96;look(c,(.12-.2*u,-.80,.34),(.02,.0,.12-.07*u),0,f)
    bpy.ops.ptcache.bake_all(bake=True)
if S=='glue':
    N=72;world('bush_restaurant',.7,1.2);T=tray(mat('tr',(.42,.05,.03),.3,coat=.3,bump=.08,bs=500));T.rotation_euler=(math.pi,0,0);T.location=(0,0,0);g=mat('gl',(.95,.9,.74),.08,tr=.35,coat=1)
    mb=bpy.data.metaballs.new('m');mo=link(bpy.data.objects.new('m',mb));mb.resolution=.004;mb.render_resolution=.0022;mb.threshold=.35;mb.materials.append(g);E_=[]
    # 螺旋擠膠
    n=300
    for i in range(n):
        a=i*.066;r=.05-.04*i/n;e=mb.elements.new();e.radius=.006;e.co=(r*math.cos(a),r*math.sin(a),.006);f0=int(i/n*62)
        e.radius=.0005;e.keyframe_insert('radius',frame=max(0,f0-1));e.radius=.0085;e.keyframe_insert('radius',frame=f0+5)
    noz=lathe('nz',[(.0018,0),(.003,.0),(.012,.05),(.012,.12),(0,.12)],mat('nzl',(.9,.9,.88),.3),32);
    for f in range(0,73,1):
        i=min(n-1,f/62*n);a=i*.066;r=.05-.04*i/n;key(noz,f,(r*math.cos(a),r*math.sin(a),.02+(max(0,f-62)*.006)),(.25,.2,0))
    area((-.5,-.3,.6),(0,0,0),7,.3,(1,.92,.8));area((.5,.5,.35),(0,0,0),5,.25,(.7,.85,1));c=cam(60,2.8,.33)
    for f in(0,72):u=f/72;look(c,(.05-.08*u,-.27,.2),(0,0,.01),0,f)
if S in('ring','shut','orbit','key'):
    world(None,.25,0,(.5,.6,.55));gm=mat('gm',(.02,.42,.07),.75);lathe('cyc',[(0,0),(5.2,0),(6,.25),(6.4,.9),(6.5,6)],gm,96);cl=mat('clay',(.62,.62,.6),.6,bump=.05);blk=mat('blk',(.015,.015,.018),.4,bump=.1,bs=300);met=mat('met',(.5,.5,.52),.3,1);len_=mat('len',(.02,.03,.06),.03,coat=1);ring=mat('rg',(.12,.12,.13),.4,.8)
    arm,NN=man(None);bpy.context.view_layer.update();pb=arm.pose.bones
    piv=empty('pv',(0,0,0));
    def rot(b,ax,d):
        for x in pb:
            if x.name.replace(' ','').lower().endswith(b.lower()):
                bpy.context.view_layer.update();W=arm.matrix_world@x.matrix;q=Matrix.Rotation(math.radians(d),4,ax);h=W.translation.copy();x.matrix=arm.matrix_world.inverted()@Matrix.Translation(h)@q@Matrix.Translation(-h)@W;bpy.context.view_layer.update();return
        print('NO',b)
    globals()['rot']=rot
    # 往後倒：骨盆以上整個後仰，膝蓋彎，手臂張開
    rot('Pelvis','X',-58);rot('LThigh','X',58+26);rot('RThigh','X',58+34);rot('LCalf','X',-62);rot('RCalf','X',-58);rot('Spine1','X',-10);rot('Spine2','X',-10);rot('Neck','X',16);rot('LUpperArm','Y',-46);rot('RUpperArm','Y',46);rot('LUpperArm','X',-38);rot('RUpperArm','X',-30);rot('LForearm','X',-20);rot('RForearm','X',-34)
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();zs=[]
    for o in NN:
        if o.type=='MESH':e=o.evaluated_get(dg);zs+=[(o.matrix_world@v.co) for v in e.to_mesh().vertices]
    mn=min(z.z for z in zs);cx=sum(z.x for z in zs)/len(zs);cy=sum(z.y for z in zs)/len(zs);print('man',mn,cx,cy,max(z.z for z in zs));arm.location.z-=mn;arm.location.x-=cx;arm.location.y-=cy
    for x in(-.17,.17):cyl('w',.004,5,met,(x,.05,3.45))
    n=120;Rr=2.55;body=[];cams=[]
    b0=box('cb',.135,.07,.09,blk,bev=.008);b1=box('ch',.05,.05,.03,blk,(0,0,.055),.006,b0);l0=cyl('cl',.032,.07,blk,(0,.065,0),(math.pi/2,0,0),b0);l1=cyl('cg',.027,.004,len_,(0,.101,0),(math.pi/2,0,0),b0);p0=cyl('cp',.009,1.6,met,(0,0,-.84),par=b0);r0=lathe('rg',[(Rr-.03,-.09),(Rr+.03,-.09),(Rr+.03,-.06),(Rr-.03,-.06),(Rr-.03,-.09)],ring,160,smooth=False)
    A0,A1=(math.radians(-90+14),math.radians(270-14)) if S not in('orbit','key') else (0,2*math.pi)
    N=130
    for i in range(n):
        a=A0+(A1-A0)*i/(n-1);z=1.12+.28*math.sin((a)*1.0);e=empty('e',(Rr*math.cos(a),Rr*math.sin(a),z));e.rotation_euler=(0,0,a+math.pi/2)
        for q in(b0,b1,l0,l1,p0):
            d=link(bpy.data.objects.new('i',q.data));[d.modifiers.new('b','BEVEL') for m in q.modifiers if m.type=='BEVEL'];
            for m in d.modifiers:m.width=.006;m.segments=2
            d.matrix_local=q.matrix_local if q is not b0 else Matrix();d.parent=e
            if q is not b0:d.location=q.location;d.rotation_euler=q.rotation_euler
        fm=mat('f%d'%i,(1,1,1),.3,em=(1,.95,.85),e=0);u=box('fl',.04,.012,.02,fm,(0,.034,.068),0,e);inp=next(x for x in fm.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Emission Strength'];t0=12+(i*.85 if S!='shut' else i*1.1)
        for f,v in((t0-1,0),(t0,60),(t0+2,14),(t0+7,0)):inp.default_value=v;inp.keyframe_insert('default_value',frame=f)
    for q in(b0,b1,l0,l1,p0):q.hide_render=True
    r0.hide_render=True;area((0,-1,5.6),(0,0,1),520,2.6);area((-4,-3,4),(0,0,1),240,1.6,(1,.95,.88));area((4,3,3.4),(0,0,1.2),200,1.4,(.8,.9,1))
    if S=='ring':
        c=cam(24,None)
        for f in(0,65,130):u=f/130;a=math.radians(-172+52*u);look(c,(4.3*math.cos(a),4.3*math.sin(a),2.7-.5*u),(0,0,.82),0,f)
    if S=='key':
        for o in bpy.data.objects:
            if o.type=='MESH' and (o.name.split('.')[0] in('i','fl','w')):o.hide_render=True
    if S in('orbit','key'):
        N=120;c=cam(27,None)
        for f in range(0,121,4):u=f/120;a=math.radians(-90+150*u);look(c,(1.95*math.cos(a),1.95*math.sin(a),1.0+.35*math.sin(u*3.1)),(0,0,.92),0,f)
    if S=='shut':
        N=80;c=cam(42,2.0,.62)
        for f in range(0,81,4):u=f/80;a=A0+(A1-A0)*(f+4)/1.1/119;r=1.98;b=a+.13;look(c,(r*math.cos(b-.3),r*math.sin(b-.3),1.3+.28*math.sin(a)),(Rr*math.cos(a),Rr*math.sin(a),1.1+.28*math.sin(a)),0,f)
if S in('iext','ifix','iwld'):
    N=120;a=1.18;L=15. if S=='iext' else 16;W=empty('set');wall=mat('wa',(.42,.27,.15),.55,bump=.05,bs=80);cp=tex('dirty_carpet',1.1,(.8,.3,.22),.95);wood=tex('dark_wooden_planks',1.2,(.7,.42,.26),.4);gold=mat('go',(.8,.55,.22),.28,1);cei=mat('cei',(.72,.62,.48),.7);ply=mat('ply',(.42,.30,.17),.8,bump=.2,bs=30);st=mat('st',(.16,.17,.19),.42,.9,bump=.1,bs=60);glow=mat('gw',(1,.7,.4),.5,em=(1,.62,.3),e=9)
    t=.06
    box('f',2*a,L,t,cp,(0,0,-a-t/2),par=W);box('c',2*a,L,t,cei,(0,0,a+t/2),par=W);box('l',t,L,2*a,wall,(-a-t/2,0,0),par=W);box('r',t,L,2*a,wall,(a+t/2,0,0),par=W)
    for sx in(-1,1):
        box('wn',.03,L,.62,wood,(sx*(a-.015),0,-a+.31),.004,W);box('wr',.05,L,.05,gold if 0 else wood,(sx*(a-.02),0,-a+.64),.008,W);box('cr',.09,L,.09,wood,(sx*(a-.045),0,a-.045),.01,W)
        k=-L/2+1.1
        while k<L/2-.5:
            box('df',.07,1.0,2.02,wood,(sx*(a-.02),k,-a+1.0),.012,W);box('dd',.05,.84,1.9,mat('d',(.2,.075,.03),.3,coat=.5),(sx*(a-.05),k,-a+.95),.01,W)
            for zz in(.45,1.35):box('dp',.02,.6,.62,mat('d2',(.24,.09,.04),.3,coat=.5),(sx*(a-.078),k,-a+zz),.012,W)
            h=cyl('kn',.025,.05,gold,(sx*(a-.11),k+.33,-a+.95),(0,math.pi/2,0),W);y=k+1.05
            box('sb',.03,.09,.16,gold,(sx*(a-.02),y,.32),.008,W);cyl('sg',.065,.17,glow,(sx*(a-.12),y,.40),par=W);l=bpy.data.lights.new('p','POINT');l.energy=11;l.color=(1,.66,.36);l.shadow_soft_size=.09;o=link(bpy.data.objects.new('p',l));o.location=(sx*(a-.28),y,.42);o.parent=W;k+=2.1
    k=-L/2+1.6
    while k<L/2:cyl('cl',.17,.05,glow,(0,k,a-.03),par=W);k+=2.1
    spin=lambda f:math.radians(150)*f/120*1.6
    for f in range(0,N+1,2):key(W,f,None,(0,spin(f),0))
    if W.animation_data:
        pass
    if S=='iext':
        world('hangar_interior',.55,1.2);fl=box('fl',60,60,.1,tex('hangar_concrete_floor',.28),(0,0,-2.72));Rr=2.3
        for sx,sz,w,h in((1,0,.02,2*a+.2),(-1,0,.02,2*a+.2)):box('pl',.03,L,h,ply,(sx*(a+.1),0,0),par=W)
        for z in(1,-1):box('pl',2*a+.2,L,.03,ply,(0,0,z*(a+.1)),par=W)
        for i in range(8):
            y=-L/2+.45+i*(L-.9)/7;r=lathe('R',[(Rr-.16,-.13),(Rr,-.13),(Rr,-.1),(Rr-.05,-.1),(Rr-.05,.1),(Rr,.1),(Rr,.13),(Rr-.16,.13),(Rr-.16,.1),(Rr-.11,.1),(Rr-.11,-.1),(Rr-.16,-.1),(Rr-.16,-.13)],st,96,(0,y,0),W,False);r.rotation_euler=(math.pi/2,0,0)
            for q in range(8):an=q*math.pi/4;m=box('sp',Rr-.16-1.25,.1,.1,st,((Rr+1.2)/2*math.cos(an)*.97,y,(Rr+1.2)/2*math.sin(an)*.97),.01,W);m.rotation_euler=(0,-an,0)
            for sx in(-1,1):
                w=cyl('dw',.22,.3,mat('rub',(.02,.02,.02),.8),(sx*1.25,y,-2.17),(math.pi/2,0,0),seg=40)
                for f in range(0,N+1,4):key(w,f,None,(math.pi/2,-spin(f)*Rr/.22,0))
                box('mt',.5,.5,.42,mat('yel',(.75,.42,.03),.4,bump=.05),(sx*1.55,y,-2.5),.03)
        area((-6,-9,6),(0,0,0),900,3,(1,.86,.7));area((7,-3,6),(0,0,0),700,3,(.65,.8,1));c=cam(26)
        for f in range(0,121,10):u=f/120;look(c,(-6.6+3.2*u,-L/2-5.0+.5*u,1.2-.5*u),(.1,-L/2+3.2,-.15),0,f)
    else:
        world(None,.05,0,(1,.7,.45));arm,NN=man(None);P=empty('mp');
        old=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=RB+'m_run_fast_01.max.fbx');A=[o for o in bpy.data.objects if o not in old];a2=next(o for o in A if o.type=='ARMATURE');act=a2.animation_data.action;fr=act.frame_range;print('run',fr[:]);nb=0
        # 逐格把跑步姿勢拷到人身上，原地跑
        poses=[]
        per=int(fr[1]-fr[0])
        for f in range(0,N+1):
            s.frame_set(int(fr[0]+(f*.8)%per));bpy.context.view_layer.update();poses.append({b.name:(b.location.copy(),b.rotation_quaternion.copy() if b.rotation_mode=='QUATERNION' else b.rotation_euler.to_quaternion()) for b in a2.pose.bones})
        rootn=a2.pose.bones[0].name
        for f,p in enumerate(poses):
            for b in arm.pose.bones:
                if b.name in p:
                    b.rotation_mode='QUATERNION';b.rotation_quaternion=p[b.name][1];b.keyframe_insert('rotation_quaternion',frame=f)
        [bpy.data.objects.remove(o) for o in A];bpy.context.view_layer.update()
        arm.parent=P;arm.rotation_euler.z+=math.pi
        for f in range(0,N+1,2):
            th=spin(f);d=a/max(abs(math.cos(th)),abs(math.sin(th)));key(P,f,(0,-3.3+1.2*f/N,-d+.02))
        c=cam(20)
        if S=='ifix':
            c.parent=W;look(c,(0,-6.2,-.25),(0,0,-.12))
        else:
            for f in(0,120):look(c,(0,-6.0,-.1),(0,0,-.1),0,f)
if S=='sink':
    N=110;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';world(None,.35,0,(.05,.3,.42));bk=mat('bk',(.03,.032,.036),.38,.2,bump=.12,bs=220,coat=.2);al=mat('al',(.45,.47,.5),.32,1,bump=.05);gl=mat('gg',(.02,.05,.09),.02,coat=1);O=empty('cam')
    box('b',.36,.52,.4,bk,(0,0,0),.02,O);box('p',.01,.4,.28,al,(.186,0,0),.004,O)
    for sy in(-.2,.2):cyl('mg',.24,.2,bk,(0,sy,.42),(0,math.pi/2,0),O,64,.02);cyl('mc',.2,.21,al,(0,sy,.42),(0,math.pi/2,0),O,64,.01);cyl('mn',.05,.24,bk,(0,sy,.42),(0,math.pi/2,0),O,32)
    cyl('l1',.11,.2,bk,(0,-.35,.02),(math.pi/2,0,0),O,64,.01);cyl('l2',.135,.1,al,(0,-.46,.02),(math.pi/2,0,0),O,64,.008);cyl('l3',.115,.02,gl,(0,-.512,.02),(math.pi/2,0,0),O,64)
    for x in(-.19,.19):cyl('rl',.014,1.0,al,(x*.7,-.15,-.24),(math.pi/2,0,0),O)
    box('hd',.05,.5,.03,bk,(0,0,.74),.012,O);box('h1',.04,.04,.1,bk,(0,-.2,.69),.01,O);box('h2',.04,.04,.1,bk,(0,.2,.69),.01,O);box('vf',.1,.22,.1,bk,(.22,.18,.1),.02,O)
    # 籠子
    y=mat('cg',(.5,.3,.03),.45,.3,bump=.2,bs=60)
    for x in(-.42,.42):
        for z in(-.36,.86):cyl('c',.018,1.5,y,(x,-.05,z),(math.pi/2,0,0),O)
        for yy in(-.8,.7):cyl('c',.018,1.22,y,(x,yy,.25),(0,0,0),O)
    for z in(-.36,.86):
        for yy in(-.8,.7):cyl('c',.018,.84,y,(0,yy,z),(0,math.pi/2,0),O)
    for f in range(0,111,5):u=f/110;key(O,f,(.12*math.sin(u*3),0,1.0-1.75*u),(.35+.5*u,.25*math.sin(u*4),-.75+.9*u))
    area((.5,-.6,4.5),(0,0,0),230,1.6,(.55,.9,1));area((-3,-2.5,-1.5),(0,0,0),26,2,(.1,.45,.6));c=cam(32);look(c,(0,-3.1,.1),(0,0,.12))
if S in('kick','helm'):
    world('belfast_sunset',.42,2.4);G=tex('leafy_grass',.5,(.55,.5,.4),.95);v=[];f=[];n=90
    for i in range(n+1):
        for j in range(n+1):x=(i/n-.5)*14;y=(j/n)*16-4;v.append((x,y,.05*math.sin(x*1.7+y)*math.cos(y*1.3)+.02*math.sin(x*7)*math.sin(y*6.1)))
    for i in range(n):
        for j in range(n):a_=i*(n+1)+j;f.append((a_,a_+n+1,a_+n+2,a_+1))
    mesh('g',v,f,G,smooth=True);iron=tex('rusty_metal_02',2.2,(.30,.33,.38),.34,.9);dk=mat('dk',(.004,.004,.004),1)
    H=empty('H');lathe('dome',[(.128,-.05),(.134,.0),(.134,.05),(.118,.105),(.085,.145),(.045,.168),(.012,.178),(0,.18)],iron,56,par=H);lathe('in',[(.12,-.05),(.126,0),(.126,.05),(.11,.1),(.08,.137),(0,.17)],dk,48,par=H);lathe('rim',[(.128,-.052),(.142,-.05),(.144,-.03),(.142,-.012),(.13,-.01)],iron,56,par=H);cyl('sp',.02,.02,iron,(0,0,.185),par=H)
    for i in range(20):an=i*math.pi/10;cyl('rv',.0065,.008,iron,(.144*math.cos(an),.144*math.sin(an),-.03),(0,math.pi/2,an),H,12)
    box('ns',.03,.016,.15,iron,(0,-.137,-.075),.004,H);cr=box('cr',.016,.27,.05,iron,(0,0,.135),.004,H)
    for sx in(-1,1):o=box('br',.105,.016,.022,iron,(sx*.056,-.137,.004),.006,H);o.rotation_euler=(0,sx*.28,-sx*.32)
    lathe('nk',[(.131,-.05),(.14,-.09),(.155,-.14),(.151,-.14),(.13,-.06)],iron,56,par=H)
    gr,GN=ph('grass_bermuda_01',1);src=[o for o in GN if o.type=='MESH']
    for i in range(260):
        q=R.choice(src);o=link(bpy.data.objects.new('gg',q.data));x,y=R.uniform(-3.2,3.2),R.uniform(-1.6,7)
        if abs(x)<.3 and abs(y)<.35:x+=.6
        if S=='kick' and y<0 and abs(x)<.35:continue
        o.location=(x,y,.05*math.sin(x*1.7+y)*math.cos(y*1.3)-.01);o.rotation_euler=(0,0,R.uniform(0,6.3));k=R.uniform(.22,.42);o.scale=(k,k,k)
    for o in GN:o.hide_render=True
    rk,RN=ph('rock_moss_set_01',.16);rk.location=(1.6,2.8,-.05)
    area((-3,5,2.2),(0,0,.2),260,1.6,(1,.55,.28));area((2.2,-2.4,1.6),(0,0,.1),75,1.4,(.6,.75,1))
    if S=='helm':
        N=70;H.location=(0,0,.16);H.rotation_euler=(.18,.32,.35);c=cam(50,2.2,1.0)
        for f_ in(0,70):u=f_/70;look(c,(-.42+.2*u,-1.0+.12*u,.2),(0,0,.13),0,f_)
    else:
        N=84;t0=16
        for f_ in range(0,N+1):
            w=max(0,f_-t0)/30*.62
            if f_<t0:key(H,f_,(0,0,.16),(.18,.32,.35))
            else:key(H,f_,(.10*w,-1.62*w*1.0,.16+1.25*w-.5*2.1*w*w),(.18-6.5*w,.32+1.8*w,.35+3.2*w))
        dm=tex('brown_mud_leaves_01',6,(.5,.42,.34))
        for i in range(70):
            r_=R.uniform(.006,.024);o=lathe('dt',[(0,-r_),(r_*.8,-r_*.5),(r_,r_*.1),(r_*.5,r_*.8),(0,r_)],dm,7,smooth=False);vx,vy,vz=R.uniform(-.9,.9),R.uniform(-2.2,.1),R.uniform(.4,2.3);x0,y0=R.uniform(-.12,.12),R.uniform(-.08,.12)
            for f_ in(0,t0):key(o,f_,(x0,y0,-.05))
            for f_ in range(t0+1,N+1,3):w=(f_-t0)/30*.62;key(o,f_,(x0+vx*w,y0+vy*w,max(-.05,.02+vz*w-2.6*w*w)),(w*9,w*7,0))
        c=cam(30,2.8,1.2);c.data.dof.focus_object=H
        for f_ in(0,16,84):u=f_/84;look(c,(-.12+.1*u,-1.62,.24+.1*u),(0,0,.2+.17*u),0,f_)
from bpy.app.handlers import frame_change_pre as FC
def wheel(par,x,y,z,r=.52,w=.3):
    cyl('ty',r,w,RUB,(x,y,z),(0,math.pi/2,0),par,40);cyl('ri',r*.56,w+.03,CHR,(x,y,z),(0,math.pi/2,0),par,24);cyl('hb',r*.2,w+.1,STL,(x,y,z),(0,math.pi/2,0),par,16)
def text(t,size,M,loc,rot,par=None,ext=.03,mir=False,al='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=size;c.extrude=ext;c.align_x=al;c.align_y='CENTER';c.bevel_depth=ext*.12;o=link(bpy.data.objects.new('t',c));o.data.materials.append(M);o.location=loc;o.rotation_euler=rot;o.scale=(-1 if mir else 1,1,1);o.parent=par;return o
if S in('flip','side','ram'):
    RUB=mat('rub',(.012,.012,.013),.85);CHR=mat('chr',(.7,.72,.75),.18,1);STL=mat('stl',(.25,.26,.28),.4,1);RED=mat('red',(.20,.018,.014),.32,coat=.6);WHT=mat('wh',(.30,.31,.33),.42,.2);BLK=mat('bk',(.015,.015,.017),.5);GLS=mat('gl',(.02,.03,.04),.06);HL=mat('hl',(1,1,1),.3,em=(1,.93,.8),e=60);TL=mat('tl',(1,0,0),.3,em=(1,.05,.02),e=14);OR=mat('or',(1,.4,0),.3,em=(1,.35,.03),e=9)
    A=empty('trac');T=empty('trail')
    # 車頭：y=0 是保險桿，往 -y 是車尾
    box('fr',.9,6.6,.22,BLK,(0,-3.4,.85),.02,A);box('bp',2.4,.28,.5,CHR,(0,-.14,.75),.06,A);box('hood',1.75,2.0,1.15,RED,(0,-1.25,1.62),.16,A);box('gr',1.25,.08,1.0,CHR,(0,-.24,1.6),.04,A)
    for i in range(9):box('g',.05,.06,.9,BLK,(-.52+i*.13,-.19,1.6),0,A)
    for x in(-1,1):
        box('fd',.55,1.5,.5,RED,(x*.98,-1.2,1.12),.16,A);box('hl',.3,.06,.24,HL,(x*.98,-.43,1.2),.04,A);cyl('ex',.085,3.0,CHR,(x*1.16,-4.35,2.5),(0,0,0),A,24);cyl('tk',.34,1.6,CHR,(x*.98,-3.6,.82),(math.pi/2,0,0),A,32);wheel(A,x*1.05,-1.2,.52)
        for y in(-5.1,-6.3):wheel(A,x*.95,y,.52,w=.55)
        box('mr',.1,.18,.7,CHR,(x*1.42,-2.3,2.35),.03,A);box('sw',.03,.8,.6,GLS,(x*1.175,-2.85,2.45),.02,A)
    box('cab',2.32,2.1,2.05,RED,(0,-3.2,2.1),.14,A);w=box('ws',1.95,.05,.75,GLS,(0,-2.12,2.55),.03,A);w.rotation_euler=(-.12,0,0);box('vz',2.2,.35,.08,RED,(0,-2.02,3.02),.03,A)
    for i in range(5):box('ml',.16,.08,.08,OR,(-.8+i*.4,-2.25,3.2),.02,A)
    KP=Vector((0,-5.4,1.2))
    def tb(n,sx,sy,sz,M,loc,bev=0):return box(n,sx,sy,sz,M,Vector(loc)-KP,bev,T)
    tb('bx',2.55,13.2,2.75,WHT,(0,-11.0,2.68),.05);tb('ch',1.0,13,.2,BLK,(0,-11.0,1.18))
    for i in range(27):
        for x in(-1,1):tb('rb',.035,.06,2.6,STL,(x*1.29,-4.7-i*.485,2.68))
    for x in(-1,1):
        tb('rl',.06,13.2,.12,STL,(x*1.29,-11,1.36));tb('rl',.06,13.2,.1,STL,(x*1.29,-11,4.03));tb('tl',.35,.06,.16,TL,(x*.95,-17.63,1.4),.02);tb('dr',1.2,.05,2.5,STL,(x*.62,-17.62,2.7),.02);tb('lg',.14,.14,1.0,STL,(x*.8,-7.6,.72))
        for i in range(6):tb('mk',.04,.14,.08,OR,(x*1.33,-5-i*2.4,1.36))
        for y in(-15.2,-16.4):wheel(T,x*.95,y-KP.y,.52-KP.z,w=.55)
    RAM=cyl('ram',.27,1.7,CHR,Vector((0,-13.4,1.95))-KP,(0,0,0),T,40);RF=cyl('rf',.42,.12,STL,Vector((0,-13.4,1.1))-KP,(0,0,0),T,40)
    # 街道
    gm=tex('hangar_concrete_floor',.35,(.16,.17,.19),.33);mesh('st',[(-7.2,-140,0),(7.2,-140,0),(7.2,120,0),(-7.2,120,0)],[(0,1,2,3)],gm);wk=tex('large_grey_tiles',.6,(.42,.42,.44),.6);YL=mat('yl',(.65,.42,.05),.6)
    for x in(-1,1):box('sw',4,260,.16,wk,(x*9.2,-10,.08),.02)
    for i in range(44):box('ln',.13,2.6,.006,YL,(0,-130+i*6,.004))
    st=[mat('s%d'%i,c,.8,bump=.2,bs=3) for i,c in enumerate([(.30,.27,.23),(.22,.21,.20),(.34,.31,.27),(.17,.17,.18)])];wm=[mat('w0',(.02,.03,.04),.1),mat('w1',(1,.8,.5),.4,em=(1,.70,.36),e=2.6),mat('w2',(.8,.9,1),.4,em=(.7,.85,1),e=1.4),mat('w3',(.02,.02,.03),.15)]
    for x in(-1,1):
        y=-135
        while y<118:
            L_=R.uniform(13,22);H_=R.uniform(26,62);m_=R.choice(st);box('bd',14,L_-.3,H_,m_,(x*18.3,y+L_/2,H_/2),.05);nw=int(L_/1.9);fx=x*11.28
            for k in range(nw+1):box('pl',.5,.55,9.2 if H_>30 else H_,m_,(x*11.2,y+.5+k*(L_-1.3)/nw,4.7),.08)
            box('cn',1.0,L_-.2,.6,m_,(x*11.2,y+L_/2,9.6),.08);V=[[] for _ in wm]
            for a_ in range(nw):
                for z_ in range(int((H_-2)/3.1)):
                    yy=y+.5+(a_+.5)*(L_-1.3)/nw;zz=1.2+z_*3.1+(.0 if z_<3 else 1);V[R.choices(range(4),(4,2.4,1,2))[0]].append((yy,zz))
            for q,M in zip(V,wm):
                vs=[];fs=[]
                for yy,zz in q:n=len(vs);vs+=[(fx,yy-.5,zz),(fx,yy+.5,zz),(fx,yy+.5,zz+1.9),(fx,yy-.5,zz+1.9)];fs.append((n,n+1,n+2,n+3))
                if vs:mesh('wn',vs,fs,M)
            y+=L_
    lm=mat('lm',(1,1,1),.3,em=(1,.78,.48),e=45)
    for y in range(-120,110,20):
        for x in(-1,1):cyl('po',.07,6,BLK,(x*7.7,y,3),seg=16);lathe('lb',[(0,-.2),(.2,-.1),(.24,.05),(.1,.25),(0,.28)],lm,20,(x*7.7,y,6.15))
    for y in(-40,-16,8,32):
        for x in(-1,1):area((x*6.6,y,7.4),(x*2,y,0),900,2.2,(1,.76,.48))
    world(None,.05,c=(.10,.16,.3));area((0,45,34),(0,0,0),6000,16,(.45,.6,1))
    N=130 if S!='ram' else 48;t0=38 if S!='ram' else 30;v=11/30
    bx=lambda a,b,c,d,e,f:[Vector((x,y,z)) for x in(a,b) for y in(c,d) for z in(e,f)]
    PA=bx(-1.2,1.2,-6.8,0,0,3.2);PT=[p-KP for p in bx(-1.27,1.27,-17.6,-4.4,0,4.06)];hist=[]
    for f in range(0,N+1):
        w=(f-t0)/62;th=0 if w<0 else math.pi*min(1,(w*1.0)**1.5/(1+.0));th=math.pi*(1-(1-min(1,max(0,w)))**1.0) if False else math.pi*min(1,max(0,w)**1.55);wa=(f-t0-14)/50;fi=math.pi*min(1,max(0,wa)**1.7)
        y0=-34+v*min(f,t0)+(0 if f<t0 else v*.55*min(f-t0,62)+max(0,min(f-t0-62,22))*.10)
        MA=Matrix.Rotation(-fi,4,'X');PV=Vector((0,-.6,.4));a0=PV-MA@PV
        kp=MA@KP+a0;MT=Matrix.Rotation(-th,4,'X');lo=min([(MA@p+a0).z for p in PA]+[(MT@p+kp).z for p in PT]);lift=-lo
        bo=.10*math.sin(max(0,f-t0-64)*.8)*math.exp(-max(0,f-t0-64)*.12) if f>t0+64 else 0
        key(A,f,a0+Vector((0,y0,lift+abs(bo))),(-fi,0,0));key(T,f,kp+Vector((0,y0,lift+abs(bo))),(-th,0,0))
        d=0 if f<t0-3 else min(1.5,(f-t0+3)*.42);
        for o,z in((RAM,1.95),(RF,1.1)):key(o,f,Vector((0,-13.4,z-d*.72))-KP)
    if S=='flip':
        c=cam(33)
        for f in range(0,N+1,5):u=f/N;look(c,(2.9-.5*u,15.5-1.5*u,1.05),(-.3,-8+9*u,2.6+3.4*math.sin(math.pi*min(1,max(0,(f-t0)/70)))),0,f)
    elif S=='side':
        c=cam(24)
        for f in range(0,N+1,5):u=f/N;look(c,(-6.6,6.5,1.5),(1.2,-13+15*u,3.2+4.0*math.sin(math.pi*min(1,max(0,(f-t0)/70)))),0,f)
    else:
        c=cam(24)
        for f in range(0,N+1,2):y=-34+v*min(f,t0)-13.4;g=max(0,f-t0);look(c,(-3.6-.02*g,y+4.0+.10*g,.62),(0,y-.2+.17*g,.95+.0032*g*g),.05,f)
        area((-2.5,-30,1.0),(0,-34,1),220,1.2,(1,.85,.6))
        SP=mat('sp',(1,.6,.2),.4,em=(1,.55,.15),e=40);yy=-34+v*t0-13.4
        for i in range(90):
            o=box('sp',.012,.07,.012,SP,(0,0,-9));vx,vy,vz=R.uniform(-4,4),R.uniform(-1,5),R.uniform(.5,4.5);key(o,t0-1,(0,0,-9))
            for f in range(t0,N+1,2):w=(f-t0)/30;key(o,f,(vx*w,yy+vy*w,.05+vz*w-4.9*w*w),(math.atan2(vz-9.8*w,abs(vy)+.1),0,-math.atan2(vx,vy)))
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
if S in('cup','gstr','gui'):
    gl=mat('cg',(1,1,1),.02,tr=1,ior=1.45);wt=mat('wt',(.93,.98,1),.0,tr=1,ior=1.33);RI=.036;HC=.105;lv=.078;C.max_bounces=14;C.transmission_bounces=12;C.transparent_max_bounces=16;C.glossy_bounces=6
    gt=gl.node_tree;[gt.nodes.remove(x) for x in list(gt.nodes) if x.type!='OUTPUT_MATERIAL'];ou=gt.nodes[0];mx=gt.nodes.new('ShaderNodeMixShader');fr_=gt.nodes.new('ShaderNodeLayerWeight');fr_.inputs[0].default_value=.22;ts=gt.nodes.new('ShaderNodeBsdfTransparent');ts.inputs[0].default_value=(.93,.95,.95,1);gs=gt.nodes.new('ShaderNodeBsdfGlossy');gs.inputs['Roughness'].default_value=.04;gt.links.new(fr_.outputs[1],mx.inputs[0]);gt.links.new(ts.outputs[0],mx.inputs[1]);gt.links.new(gs.outputs[0],mx.inputs[2]);gt.links.new(mx.outputs[0],ou.inputs[0])
    def cup(loc,par=None):
        G=empty('G');G.location=loc;lathe('gl',[(0,0),(.029,0),(.031,.003),(.0395,HC),(.0382,HC+.001),(.0298,.006),(0,.005)],gl,96,par=G);rr=lambda z:.0299+.0084*(z-.006)/(HC-.006)-.0002
        K=70;Q=96;vs=[(0,0,lv)];fs=[]
        for a_ in range(1,K+1):
            for b_ in range(Q):t=b_*2*math.pi/Q;r=rr(lv)*a_/K;vs.append((r*math.cos(t),r*math.sin(t),lv))
        for b_ in range(Q):fs.append((0,1+b_,1+(b_+1)%Q))
        for a_ in range(K-1):
            for b_ in range(Q):fs.append((1+a_*Q+b_,1+(a_+1)*Q+b_,1+(a_+1)*Q+(b_+1)%Q,1+a_*Q+(b_+1)%Q))
        n0=len(vs);r=rr(.0062);vs+=[(r*math.cos(b_*2*math.pi/Q),r*math.sin(b_*2*math.pi/Q),.0062) for b_ in range(Q)];e=1+(K-1)*Q
        for b_ in range(Q):fs.append((e+b_,n0+b_,n0+(b_+1)%Q,e+(b_+1)%Q))
        fs.append(tuple(range(n0,n0+Q))[::-1]);W_=mesh('wa',vs,fs,wt,smooth=True);W_.parent=G;return G,W_,K,Q
    def ripple(W_,K,Q,hits,amp):
        RR=.0354
        def h(sc_,*a):
            f=sc_.frame_current;me=W_.data;H=[]
            for a_ in range(K+1):
                r=a_/K;z=0
                for t0,am in hits:
                    t=(f-t0)/30
                    if t<=0:continue
                    env=math.exp(-t*2.6)*am;fr=min(1,t*6)
                    z+=env*fr*math.cos(2*math.pi*(r*5.2-0*t))*math.cos(2*math.pi*4.6*t)*(.35+.65*r**.5)*(1 if r<.97 else (1-r)/.03)
                H.append(lv+z*amp)
            me.vertices[0].co.z=H[0]
            for a_ in range(1,K+1):
                for b_ in range(Q):me.vertices[1+(a_-1)*Q+b_].co.z=H[a_]
            me.update()
        FC.append(h);h(s)
    if S=='cup':
        N=120;db=mat('db',(.035,.034,.033),.55,bump=.35,bs=900);G,W_,K,Q=cup((0,0,0));ripple(W_,K,Q,[(14,1),(50,1.25),(86,1.6)],.0011)
        mesh('ds',[(-.6,-.35,0),(.6,-.35,0),(.6,.16,0),(-.6,.16,0),(.6,.32,-.05),(-.6,.32,-.05)],[(0,1,2,3),(3,2,4,5)],db,.006);box('lip',1.2,.03,.02,db,(0,-.2,.0),.008)
        wd=mat('wd',(.004,.008,.012),.05);W2=mesh('wb',[(-1.5,1.2,-.6),(1.5,1.2,-.6),(1.5,1.0,1.2),(-1.5,1.0,1.2)],[(0,1,2,3)],wd);dr=mat('dr',(1,1,1),.0,tr=1,ior=1.33)
        sp=[lathe('d',[(0,-1),(.6,-.8),(1,-.1),(.8,.6),(0,1)],dr,12)];sp[0].hide_render=True
        for i in range(420):
            o=link(bpy.data.objects.new('d',sp[0].data));k=R.uniform(.0015,.006);x=R.uniform(-.55,.55);z=R.uniform(-.03,.45);y=.42-.12*z
            o.scale=(k,k*.4,k*R.uniform(1,2.2));zz=z
            if i%4==0:
                for f in(0,N):key(o,f,(x,y,z-(f/N)*R.uniform(.05,.3)))
            else:o.location=(x,y,z)
        for i in range(16):
            c_=R.choice([(1,.55,.2),(.25,.8,.6),(.4,.7,1)]);lathe('bk',[(0,-.012),(.012,0),(0,.012)],mat('bk',c_,.5,em=c_,e=R.uniform(3,14)),12,(R.uniform(-.9,.9),1.1,R.uniform(-.1,.55)))
        world(None,.12,c=(.10,.22,.28));area((-.05,.42,.40),(0,0,.07),6,.42,(.55,.85,1));area((-.4,-.1,.25),(0,0,.05),1.5,.15,(.6,.8,1));area((.45,-.1,.35),(0,0,.05),2.2,.12,(1,.72,.42));c=cam(70,3.2,.33);c.data.dof.focus_object=G;c.data.dof.focus_object=None;c.data.dof.focus_distance=.292;c.data.dof.aperture_fstop=7
        for f in(0,N):u=f/N;look(c,(.02-.05*u,-.235+.015*u,.262-.012*u),(0,.0,.07),0,f)
    if S=='gstr':
        N=96;db=mat('db',(.05,.048,.045),.6,bump=.3,bs=700);cut=mat('ct',(.32,.24,.15),.8,bump=.3,bs=200);G,W_,K,Q=cup((0,0,.0));H_=[(12,1),(42,1.2),(70,1.4)];ripple(W_,K,Q,H_,.0012)
        box('b1',.9,.36,.004,db,(0,.12,-.002),.001);box('b2',.9,.36,.03,cut,(0,.12,-.0195),.002);pass
        br=mat('br',(.75,.50,.22),.25,1);nz=61;vs=[]
        me=mesh('st',[(0.0021*math.cos(a_*math.pi/3),0.0021*math.sin(a_*math.pi/3)-.066,-.0-.20*i/(nz-1)) for i in range(nz) for a_ in range(6)],[(i*6+a_,i*6+(a_+1)%6,(i+1)*6+(a_+1)%6,(i+1)*6+a_) for i in range(nz-1) for a_ in range(6)],br,smooth=True)
        base=[v.co.copy() for v in me.data.vertices]
        def hs(sc_,*a):
            f=sc_.frame_current;x=0
            for t0,am in H_:
                t=(f-t0)/30
                if t>0:x+=am*math.exp(-t*3)*math.cos(2*math.pi*9.3*t)
            for i,v in enumerate(me.data.vertices):q=(i//6)/(nz-1);v.co.x=base[i].x+x*.011*math.sin(math.pi*q)
            me.data.update()
        FC.append(hs);cyl('pg',.008,.02,mat('pg',(.7,.7,.72),.3,1),(0,-.066,-.203));box('bs',.9,.36,.02,mat('bs',(.03,.03,.032),.7),(0,.12,-.222),.003);cyl('pt',.005,.004,mat('pt',(.8,.8,.82),.3,1),(0,-.066,.001))
        G.location=(0,-.045,0);world(None,.25,c=(.12,.16,.2));area((-.4,-.5,.3),(0,0,-.05),9,.25,(1,.8,.55));area((.35,.3,.4),(0,0,.05),6,.25,(.5,.8,1));mesh('bg',[(-2,.9,-1),(2,.9,-1),(2,.9,1),(-2,.9,1)],[(0,1,2,3)],mat('bg',(.03,.045,.055),.9))
        c=cam(45,4,.5)
        for f in(0,N):u=f/N;look(c,(-.13+.07*u,-.52,.05),(0,0,-.045),0,f)
    if S=='gui':
        N=96;wd=tex('dark_wooden_planks',2.0,(1.5,1.0,.55),.32);pts=[]
        for i in range(120):
            t=i*2*math.pi/120;x=math.cos(t);y=math.sin(t);w=.19 if x<0 else .145;w-=.045*math.exp(-((x-.12)/.28)**2);pts.append((x*.25,y*w*1.0))
        n=len(pts);tp=mat('tp',(.55,.30,.12),.28,bump=.12,bs=60,coat=.5);sd=mat('sd',(.12,.045,.02),.3,coat=.5)
        mesh('top',[(x,y,0) for x,y in pts],[tuple(range(n))],tp);mesh('sid',[(x,y,z) for z in(0,-.1) for x,y in pts],[(i,(i+1)%n,n+(i+1)%n,n+i)[::-1] for i in range(n)],sd,smooth=True);BK=mat('bk',(.004,.003,.002),.9);cyl('ho',.05,.0008,BK,(.07,0,.0003),seg=64)
        for r_,c_ in((.054,(.75,.65,.45)),(.058,(.05,.03,.02)),(.061,(.7,.55,.3))):lathe('rs',[(r_-.0012,.0003),(r_-.0012,.0011),(r_+.0012,.0011),(r_+.0012,.0003)],mat('rs',c_,.5),96,(.07,0,0))
        box('bdg',.022,.13,.009,sd,(-.115,0,.0045),.003);box('sdl',.003,.075,.005,mat('bn',(.85,.8,.7),.4),(-.112,0,.011),.001);box('fb',.28,.056,.008,BK,(.275,0,.006),.002)
        SM=mat('sm',(.8,.62,.35),.22,1);H_=[(14,1),(50,1.2)];STR=[]
        for q in range(6):
            y=-.026+q*.0104;r_=.0005+.00012*(5-q);nz=61;me=mesh('st',[(-.112+.5*i/(nz-1),y+r_*math.cos(a_*math.pi/3),.0145+r_*math.sin(a_*math.pi/3)) for i in range(nz) for a_ in range(6)],[(i*6+a_,i*6+(a_+1)%6,(i+1)*6+(a_+1)%6,(i+1)*6+a_) for i in range(nz-1) for a_ in range(6)],SM,smooth=True);STR.append((me,[v.co.copy() for v in me.data.vertices],q))
        def hs(sc_,*a):
            f=sc_.frame_current
            for me,b,q in STR:
                if q not in(1,2):continue
                x=0
                for t0,am in H_:
                    t=(f-t0)/30
                    if t>0:x+=am*math.exp(-t*2.4)*math.cos(2*math.pi*9.3*t+q)
                for i,v in enumerate(me.data.vertices):v.co.y=b[i].y+x*.0035*math.sin(math.pi*(i//6)/(nz-1))
                me.data.update()
        FC.append(hs);G,W_,K,Q=cup((-.055,.098,.0));ripple(W_,K,Q,H_,.0013)
        world('bush_restaurant',.35,1.2);tb=tex('dark_wooden_planks',1.4,(.5,.36,.26));mesh('tb',[(-2,-2,-.1),(2,-2,-.1),(2,2,-.1),(-2,2,-.1)],[(0,1,2,3)],tb);area((-.15,.62,.55),(-.05,.05,.05),9,.45,(1,.85,.65));area((.6,-.2,.35),(0,0,.05),4,.2,(.6,.8,1))
        c=cam(50,3.5,.42)
        for f in(0,N):u=f/N;look(c,(-.05+.06*u,-.20,.30-.02*u),(-.03,.06,.05),0,f)
if S in('dock','sign','crate'):
    if S=='dock':
        N=130;hb=mat('hb',(.012,.012,.014),.45,bump=.1,bs=4);hr=mat('hr',(.22,.03,.02),.5);wh=mat('wh',(.75,.74,.70),.5);bf=mat('bf',(.62,.36,.12),.45);bk=mat('bk',(.02,.02,.022),.5);sf=mat('sf',(.55,.40,.18),.6,.2);wl=mat('wl',(1,.8,.5),.4,em=(1,.72,.38),e=2.2);dk=tex('dark_wooden_planks',.5,(1.5,1.1,.7))
        L_=120;nx=60;nz=9
        def hw(u):return 7*(1-max(0,(u-.72)/.28)**2.2)*(1-.35*max(0,(.18-u)/.18)**2)
        V=[];F=[];Fm=[]
        for i in range(nx+1):
            u=i/nx
            for j in range(nz+1):z=-1+j*1.55;fl=(.55+.45*min(1,(j+1)/5));V.append((hw(u)*(fl if u>.6 else min(1,.8+.05*j)),-L_/2+L_*u+ (0 if u<.98 else j*.12),z))
        for i in range(nx):
            for j in range(nz):F.append((i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1))
        h=mesh('hull',V,F,hb,smooth=True);h.data.materials.append(hr);h.data.materials.append(wh)
        for k,p in enumerate(h.data.polygons):j=k%nz;p.material_index=1 if j==0 else 2 if j==nz-1 else 0
        so=h.modifiers.new('s','SOLIDIFY');so.thickness=.18
        top=-1+nz*1.55;DV=[];DF=[]
        for i in range(nx+1):u=i/nx;DV+=[(0,-L_/2+L_*u,top),(hw(u),-L_/2+L_*u,top)]
        for i in range(nx):DF.append((2*i,2*i+1,2*i+3,2*i+2))
        mesh('deck',DV,DF,dk)
        pv=[];pf=[]
        for j in(2.2,4.0,5.8,7.6,9.6):
            for i in range(70):
                u=.05+.86*i/69;x=hw(u)*(1 if u<.6 else .55+.45*min(1,(j/1.55+2)/5))+.12;y=-L_/2+L_*u;n=len(pv);pv+=[(x,y-.18,j),(x,y+.18,j),(x,y+.18,j+.36),(x,y-.18,j+.36)];pf.append((n,n+1,n+2,n+3))
        mesh('pt',pv,pf,wl)
        for lv_,(a_,b_,wd) in enumerate([(-42,34,5.6),(-38,30,5.2),(-34,26,4.6)]):
            z=top+1.3+lv_*2.6;box('ss',wd,b_-a_,2.4,wh,(wd/2,(a_+b_)/2,z),.05);box('ov',wd+.7,b_-a_+1,.14,wh,((wd+.7)/2,(a_+b_)/2,z+1.28));q=[];qf=[]
            for i in range(int((b_-a_)/1.5)):y=a_+.8+i*1.5;n=len(q);x=wd+.02;q+=[(x,y,z-.5),(x,y+.8,z-.5),(x,y+.8,z+.6),(x,y,z+.6)];qf.append((n,n+1,n+2,n+3))
            mesh('wn',q,qf,wl)
        for y in(-26,-9,8,24):
            f_=cyl('fn',2.1,13,bf,(1.6,y,top+13.5),(.12*-1,0,0),seg=40);cyl('ft',2.15,3,bk,(1.6,y-.12*8*-1*-1,top+21.2),(-.12,0,0),seg=40)
        for i in range(12):box('lb',1.5,5.0,1.1,wh,(4.6,-30+i*5.6,top+8.6),.4)
        # 背面：沒有船殼，只有鷹架
        for i in range(31):
            y=-58+i*3.8
            for x in(-.2,-2.8,-5.4):cyl('v',.09,22 if x>-3 else 17,sf,(x,y,11 if x>-3 else 8.5),seg=8)
        for z in range(0,22,3):
            for x in(-.2,-2.8,-5.4):
                if x<-3 and z>16:continue
                cyl('h',.08,114,sf,(x,-1,z+.6),(math.pi/2,0,0),seg=8)
            for i in range(31):cyl('c',.07,5.2 if z<=16 else 2.6,sf,(-2.8 if z<=16 else -1.5,-58+i*3.8,z+.6),(0,math.pi/2,0),seg=8)
        for i in range(30):o=cyl('d',.07,6.1,sf,(-5.4,-56.1+i*3.8,3+6*(i%2)),(.9 if i%2 else -.9,0,0),seg=8)
        for z in(3.6,9.6,15.6):box('pk',2.4,112,.1,dk,(-1.5,-1,z))
        wa=mat('wa',(.012,.05,.065),.07,bump=.5,bs=.55);mesh('sea',[(-300,-300,0),(300,-300,0),(300,300,0),(-300,300,0)],[(0,1,2,3)],wa);world('belfast_sunset',.9,2.0)
        su=bpy.data.lights.new('su','SUN');su.energy=2.6;su.color=(1,.8,.55);su.angle=.03;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(1.0,.25,1.2)
        for x,y in((-24,-30),(-24,10),(-24,40)):area((x,y,16),(0,y,8),9000,5,(1,.86,.66))
        c=cam(27)
        for f in range(0,N+1,5):
            u=ss(f/N);an=math.radians(48+ 92*u);r=92-14*math.sin(math.pi*u);look(c,(r*math.sin(math.radians(118)-1.9*u*1.0)*1.0 if False else r*math.cos(math.radians(38+104*u)),r*math.sin(math.radians(38+104*u)),12+9*math.sin(math.pi*u)),(0,2,10),0,f)
    else:
        N=90;bk=bpy.data;wa=tex('dark_wooden_planks',.45,(.55,.62,.58),.75);wt=mat('wt',(.80,.76,.64),.55);gd=mat('gd',(.80,.52,.16),.35,.6);rd=mat('rd',(.30,.025,.02),.5);W_=empty('W')
        mesh('wl',[(-9,0,0),(9,0,0),(9,0,8),(-9,0,8)],[(0,1,2,3)],wa);fl=tex('large_grey_tiles',.7,(.55,.5,.45),.45);mesh('fl',[(-12,-14,0),(12,-14,0),(12,0,0),(-12,0,0)],[(0,1,2,3)],fl);box('bd',9.4,.16,1.7,rd,(0,-.1,3.9),.04);[box('tr',9.6,.22,.1,gd,(0,-.12,z),.02) for z in(3.02,4.78)];text('WHITE STAR LINE',1.05,wt,(0,-.24,3.88),(math.pi/2,0,0),mir=True,ext=.05)
        cr=tex('dark_wooden_planks',2.2,(1.5,1.1,.72),.7);ir=mat('ir',(.05,.05,.055),.5,.8);dkp=mat('dkp',(.03,.02,.015),.7)
        for x,y,z,w,d,h,t,r in((-2.3,-1.7,0,1.7,1.1,1.1,'SOUTHAMPTON',.12),(-2.15,-1.65,1.1,1.25,.9,.8,'WHITE STAR',-.1),(.1,-2.1,0,1.3,.9,.75,'FRAGILE',-.18),(2.4,-1.6,0,1.9,1.2,1.25,'TITANIC',-.08),(2.5,-1.6,1.25,1.2,.8,.7,'WHITE STAR',.14)):
            E_=empty('E');E_.location=(x,y,z);E_.rotation_euler=(0,0,r);box('bx',w,d,h,cr,(0,0,h/2),.02,E_)
            for q in(-1,1):box('st',.05,d+.03,h+.02,ir,(q*w*.42,0,h/2),.008,E_)
            text(t,h*.27 if len(t)<9 else w*.108,dkp,(0,-d/2-.006,h*.52),(math.pi/2,0,0),E_,.002,True)
        world('belfast_sunset',.25,.5);area((-4,-6,6.5),(0,0,3),900,2.5,(1,.8,.55));area((6,-5,4),(1,0,1.5),350,2,(.6,.78,1))
        c=cam(32 if S=='sign' else 50,5,6)
        for f in(0,N):
            u=f/N
            if S=='sign':look(c,(-1.0+2*u,-8.6+.7*u,1.7),(0,0,3.1),0,f)
            else:look(c,(-1.4+2.4*u,-6.6,1.25),(-1.0+2.2*u,-1.6,.95),0,f)
if S in('pong','air','pongc','met','ball'):
    wd=tex('dark_wooden_planks',1.2,(1.2,.85,.55),.35);gr=mat('gr',(.012,.10,.07),.42,bump=.04,bs=300);wl=mat('wl',(.85,.85,.82),.5);rb=mat('rb',(.32,.02,.015),.7,bump=.15,bs=2500);hd=tex('dark_wooden_planks',6,(1.6,1.1,.7),.4);bl=mat('bl',(.92,.90,.85),.38,sss=.1)
    def table():
        box('tp',1.525,2.74,.03,gr,(0,0,.745),.004)
        for x in(-1,0,1):box('l',.02 if x else .004,2.74,.001,wl,(x*.752,0,.7606))
        for y in(-1,1):box('l',1.525,.02,.001,wl,(0,y*1.36,.7607));[box('lg',.06,.06,.73,mat('lg',(.05,.05,.055),.5,.6),(x*.6,y*1.0,.365),.008) for x in(-1,1)]
        nt=mat('nt',(.02,.025,.03),.9)
        for i in range(62):box('nv',.0012,.0012,.14,nt,(-.9+i*.0295,0,.832))
        for i in range(7):box('nh',1.82,.0012,.0012,nt,(0,0,.765+i*.021))
        box('nb',1.83,.004,.014,wl,(0,0,.908),.001);[cyl('np',.012,.17,mat('np',(.1,.1,.11),.4,.8),(x*.915,0,.835)) for x in(-1,1)]
    def paddle(par=None):
        P=empty('P');P.parent=par;v=[];m=48
        for z in(-.006,.006):v+=[(.076*math.cos(i*2*math.pi/m),.082*math.sin(i*2*math.pi/m),z) for i in range(m)]
        mesh('pb',v,[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)],rb,.001).parent=P;box('ph',.028,.11,.024,hd,(0,-.125,0),.008,P);return P
    if S in('pong','air','pongc'):
        N=130;table();fl=tex('dark_wooden_planks',.7,(.9,.62,.42),.4);mesh('fl',[(-7,-7,0),(7,-7,0),(7,7,0),(-7,7,0)],[(0,1,2,3)],fl);bg=mat('bg',(.10,.13,.15),.9)
        mesh('bw',[(-7,6,0),(7,6,0),(7,6,9),(-7,6,9)],[(0,1,2,3)],bg);mesh('bw2',[(-6,-7,0),(-6,7,0),(-6,7,9),(-6,-7,9)],[(0,1,2,3)],bg)
        per=22;Yh=1.62;ph0=-4
        def ball(f):
            k=(f-ph0)/per;n=int(math.floor(k));u=k-n;d=1 if n%2==0 else -1;R2=random.Random(n+50);xa=.28*(1 if n%2 else -1)*random.Random(n).uniform(.3,1);xb=.28*(-1 if n%2 else 1)*random.Random(n+1).uniform(.3,1);y=-Yh+2*Yh*u;y*=d;x=xa+(xb-xa)*u;tb=.72;zb=.782;z0=.98
            z=(z0+(zb-z0)*(u/tb)+4*.16*(u/tb)*(1-u/tb)*1.0) if u<tb else zb+(z0-zb)*((u-tb)/(1-tb))+4*.06*((u-tb)/(1-tb))*(1-(u-tb)/(1-tb))
            return x,y,z
        if S!='air':
            B_=lathe('ball',[(.02*math.sin(i*math.pi/16),-.02*math.cos(i*math.pi/16)) for i in range(17)],bl,32)
            for f in range(-2,N+3):key(B_,f,ball(f))
        from mathutils import Quaternion
        for side in(-1,1):
            a_,NN=man();a_.animation_data_clear();a_.location=(0,side*1.84,.945);a_.rotation_euler=(a_.rotation_euler.x,a_.rotation_euler.y,(0 if side>0 else math.pi)-math.pi/2)
            bpy.context.view_layer.update();PB=a_.pose.bones;P=paddle()
            nm=lambda q:next(b for b in PB if q in b.name)
            print('ROT',a_.rotation_euler,a_.scale)
            UA,FA,HD=nm('R UpperArm'),nm('R Forearm'),nm('R Hand');LU,LF=nm('L UpperArm'),nm('L Forearm')
            def aim(b,d_):
                bpy.context.view_layer.update();M=a_.matrix_world@b.matrix;ch=next((q for q in b.children if 'Finger2' in q.name),b.children[0]);cur=((a_.matrix_world@ch.matrix).translation-M.translation).normalized();q=cur.rotation_difference(Vector(d_).normalized());W=q.to_matrix().to_4x4();h_=M.translation.copy();b.matrix=a_.matrix_world.inverted()@(Matrix.Translation(h_)@W@Matrix.Translation(-h_)@M)
            aim(LU,(-side*.0+(.22 if side<0 else -.22)*-1,-side*.25,-1));aim(LF,(0,-side*1,-.15));fw=-side
            for f in range(0,N+1,2):
                k=(f-ph0)/per;n=round(k);
                if (n%2==0)!=(side<0):n+=1 if k>n else -1
                dt=k-n;x,y,z=ball(ph0+n*per);sw=max(-1,min(1,dt*2.4));tx=x;ty=side*(1.62+.10)-side*.26*math.sin(sw*1.57);tz=z-.04+.13*math.sin(sw*1.57)
                if abs(dt)>.55:tx=x*.5
                tgt=Vector((tx,ty,tz));bpy.context.view_layer.update();sh=(a_.matrix_world@UA.matrix).translation
                rx=1 if side<0 else -1;hnd=tgt+Vector((rx*.15,-0*side,-.03));L1=.28;L2=.27;v_=hnd-sh;D=min(v_.length,L1+L2-.01);v_.normalize();ca=(L1*L1+D*D-L2*L2)/(2*L1*D);an=math.acos(max(-1,min(1,ca)));dn=Vector((rx*.5,side*.35,-1));ax=v_.cross(dn).normalized();ud=Matrix.Rotation(an,3,ax)@v_;aim(UA,ud);el=sh+ud*L1;aim(FA,(sh+v_*D)-el);aim(HD,Vector((-rx,0,.12)))
                for b in(UA,FA,HD):b.rotation_mode='QUATERNION';b.keyframe_insert('rotation_quaternion',frame=f)
                bpy.context.view_layer.update();hw_=(a_.matrix_world@HD.matrix).translation;pc=hw_+Vector((-rx*.21,0,.03));key(P,f,pc,None);zax=Vector((0,-side,.25)).normalized();yax=Vector((-rx,0,.1)).normalized();xax=yax.cross(zax).normalized();yax=zax.cross(xax);P.rotation_mode='QUATERNION';P.rotation_quaternion=Matrix((xax,yax,zax)).transposed().to_quaternion();P.keyframe_insert('rotation_quaternion',frame=f)
        world('bush_restaurant',.16,.4);area((0,0,3.4),(0,0,0),190,1.8,(1,.93,.8));area((3.5,-2.5,2.6),(0,0,1),120,1.2,(1,.75,.5));area((-3.5,3,2.6),(0,0,1),110,1.2,(.55,.75,1));c=cam(30)
        for f in(0,N):u=f/N;look(c,(3.75-.25*u,-1.15+.7*u,1.6),(-.1,-.12,.95),0,f) if S!='pongc' else look(c,(1.15-.2*u,-1.35+.15*u,1.38),(-.12,1.5,1.12),0,f)
        s.render.use_motion_blur=True;s.render.motion_blur_shutter=.4
    if S=='met':
        N=90;br=mat('br',(.75,.5,.2),.25,1);bx=tex('dark_wooden_planks',5,(1.3,.7,.42),.3);v=[(-.055,-.055,0),(.055,-.055,0),(.055,.055,0),(-.055,.055,0),(-.027,-.02,.2),(.027,-.02,.2),(.027,.035,.2),(-.027,.035,.2)];mesh('mb',v,[(0,3,2,1),(4,5,6,7),(1,2,6,5),(2,3,7,6),(3,0,4,7)],bx);mesh('mf',[(-.055,-.055,0),(.055,-.055,0),(.0505,-.05,.03),(-.0505,-.05,.03)],[(0,1,2,3)],bx);mesh('mi',[(-.048,-.036,.03),(.048,-.036,.03),(.026,-.008,.19),(-.026,-.008,.19)],[(0,1,2,3)],mat('iv',(.7,.62,.45),.6))
        for i in range(12):box('tk',.018,.0006,.0008,mat('tk',(.05,.03,.02),.7),(0,-.0335+i*.0021,.045+i*.0121))
        A_=empty('A');A_.location=(0,-.058,.03);A_.rotation_mode='XYZ';rod=box('rd',.003,.0016,.18,br,(0,0,.09),.0005,A_);box('wt',.02,.008,.017,br,(0,-.002,.125),.003,A_);cyl('pv',.006,.01,br,(0,0,0),(math.pi/2,0,0),A_)
        for f in range(0,N+1):key(A_,f,(0,-.058,.03),(-.15,.55*math.cos(math.pi*f/22+math.pi/2*0),0))
        cyl('ky',.004,.02,br,(.055,0,.05),(0,math.pi/2,0));box('kh',.004,.022,.014,br,(.068,0,.05),.003);table();[setattr(o,'location',(o.location.x+.35,o.location.y-.9,o.location.z-.7606)) for o in list(col.objects) if o.name.split('.')[0] in('tp','l','lg','nv','nh','nb','np')]
        world('bush_restaurant',.4,1.6);area((-.5,-.6,.6),(0,0,.1),9,.25,(1,.85,.62));area((.6,.4,.5),(0,0,.1),7,.3,(.55,.78,1));c=cam(62,3.2,.52)
        for f in(0,N):u=f/N;look(c,(-.13+.1*u,-.5,.17),(.0,0,.1),0,f)
        s.render.use_motion_blur=True;s.render.motion_blur_shutter=.4
    if S=='ball':
        N=96;table();B_=lathe('ball',[(.02*math.sin(i*math.pi/24),-.02*math.cos(i*math.pi/24)) for i in range(25)],bl,48);T_=26
        for f in range(-1,N+2):
            k=f/T_+.35;n=int(math.floor(k));u=k-n;z=.7806+4*.13*u*(1-u);key(B_,f,(.05-.0010*f*1.0,-.62+.001*f,z),(f*.11,f*.05,0))
        world('bush_restaurant',.22,.4);area((0,-.4,2.0),(0,-.6,.8),45,.6,(1,.92,.8));area((1.2,-1.2,1.4),(0,-.6,.8),22,.4,(1,.7,.42));area((-1.2,.3,1.3),(0,-.6,.8),18,.5,(.5,.75,1));c=cam(60,2.8,.62)
        for f in(0,N):u=f/N;look(c,(.30-.06*u,-1.16,.90),(0,-.58,.835),0,f)
        s.render.use_motion_blur=True;s.render.motion_blur_shutter=.45
if S in('corn','corna'):
    N=130;gm=[mat('g%d'%i,c,.55,sss=.0) for i,c in enumerate([(.10,.20,.03),(.14,.24,.045),(.20,.25,.05)])];stk=mat('sk',(.22,.27,.07),.6);tsl=mat('ts',(.55,.40,.16),.8);ear=mat('er',(.24,.32,.08),.6);slk=mat('sl',(.35,.16,.05),.8)
    for M in gm:b=next(x for x in M.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Transmission Weight'].default_value=0
    def plant(q):
        r=random.Random(q);V=[];F=[];mi=[];H_=r.uniform(2.0,2.4)
        def tube(p,q_,ra,rb_,m,n=6):
            a=len(V);d=(q_-p).normalized();u=d.orthogonal().normalized();w=d.cross(u)
            for c_,rr in((p,ra),(q_,rb_)):
                for i in range(n):t=i*2*math.pi/n;V.append(c_+u*math.cos(t)*rr+w*math.sin(t)*rr)
            for i in range(n):F.append((a+i,a+(i+1)%n,a+n+(i+1)%n,a+n+i));mi.append(m)
        tube(Vector((0,0,0)),Vector((.03,0,H_)),.016,.007,3);an=r.uniform(0,6.3)
        for k in range(11):
            z=.25+k*(H_-.35)/11;an+=math.pi+r.uniform(-.45,.45);L_=r.uniform(.6,.88)*(1-.35*abs(k-5)/6);W0=r.uniform(.035,.05);d=Vector((math.cos(an),math.sin(an),0));sd=Vector((-d.y,d.x,0));a=len(V);n=8;dr=r.uniform(.5,1.0);m=r.randrange(3) if k>1 else 2
            for i in range(n+1):
                u=i/n;c_=d*(L_*u*(1-.18*u))+Vector((0,0,z+L_*(.62*u-dr*u*u)));w_=W0*(1-u**2.6)*(.7+.3*min(1,u*5));tw=sd*math.cos(u*.8)+Vector((0,0,math.sin(u*.8)))*.5
                V.append(c_-tw*w_);V.append(c_+Vector((0,0,-.014*(1-u))));V.append(c_+tw*w_)
            for i in range(n):
                for j in(0,1):F.append((a+i*3+j,a+i*3+j+1,a+i*3+j+4,a+i*3+j+3));mi.append(m)
        for k in range(9):t=k*.7;p=Vector((.03,0,H_-.02+.02*k));tube(p,p+Vector((.13*math.cos(t),.13*math.sin(t),.2-.012*k)),.0045,.003,4,4)
        for k in range(2):
            t=r.uniform(0,6.3);p=Vector((.01,0,.85+.2*k));d=Vector((math.cos(t)*.45,math.sin(t)*.45,1)).normalized();tube(p,p+d*.1,.012,.028,5);tube(p+d*.1,p+d*.2,.028,.013,5);tube(p+d*.2,p+d*.25,.012,.004,6)
        me=bpy.data.meshes.new('pl');me.from_pydata([tuple(v) for v in V],[],F)
        for M in gm+[stk,tsl,ear,slk]:me.materials.append(M)
        for p,m in zip(me.polygons,mi):p.material_index=m;p.use_smooth=True
        me.update();return me
    PL=[plant(i) for i in range(7)];PC=[]
    for q in range(3):
        cc=bpy.data.collections.new('p%d'%q)
        for i in range(8):
            for j in range(24):
                o=bpy.data.objects.new('c',PL[R.randrange(7)]);k=R.uniform(.88,1.12);o.location=((i+.5)*.76-3.04+R.uniform(-.04,.04),(j+.5)*.25-3+R.uniform(-.05,.05),0);o.rotation_euler=(R.uniform(-.06,.06),R.uniform(-.06,.06),R.uniform(0,6.3));o.scale=(k,k,k);cc.objects.link(o)
        PC.append(cc)
    rg=range(-13,14) if S=='corna' else range(-4,5);rh=range(-3,62) if S=='corna' else range(-2,16)
    hgt=lambda x,y:.9*math.sin(x*.021+.4)*math.cos(y*.017)+.0
    for i in rg:
        for j in rh:
            x,y=i*6.08,j*6.0;o=link(bpy.data.objects.new('i',None));o.instance_type='COLLECTION';o.instance_collection=R.choice(PC);o.location=(x,y,hgt(x,y) if S=='corna' else 0);o.rotation_euler=(0,0,math.pi*R.randrange(2))
    so=tex('brown_mud_leaves_01',.6,(.62,.5,.36),.9);n=60;Q=1400;v=[(-Q/2+Q*i/n,-60+Q*j/n,hgt(-Q/2+Q*i/n,-60+Q*j/n)*(1 if S=='corna' else 0)-.02) for i in range(n+1) for j in range(n+1)];mesh('so',v,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],so if S=='corn' else mat('fg',(.11,.105,.035),.9,bump=.6,bs=2),smooth=True)
    from mathutils import noise
    mt=mat('mt',(.16,.19,.25),.9);sn=mat('sn',(.72,.76,.84),.7);n=440;m=100;v=[];f=[]
    for i in range(n+1):
        for j in range(m+1):x=-1100+2200*i/n;y=640+j*4.4;e=max(0,1-abs(j-m*.55)/(m*.55));z=-4+e*(95+230*abs(noise.fractal((x*.0042,y*.005,1.7),.9,2.1,7)))+e*30*noise.noise((x*.02,y*.02,0));v.append((x,y,z))
    for i in range(n):
        for j in range(m):a_=i*(m+1)+j;f.append((a_,a_+m+1,a_+m+2,a_+1))
    M_=mesh('mn',v,f,mt);M_.data.materials.append(sn)
    for p in M_.data.polygons:
        if p.center.z>105+22*noise.noise(p.center*.03) and p.normal.z>.45:p.material_index=1
    world('belfast_sunset',.9,4.44);su=bpy.data.lights.new('su','SUN');su.energy=5;su.color=(1,.66,.34);su.angle=.03;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(-1.22,0,.5)
    c=cam(28 if S=='corn' else 30,3.5 if S=='corn' else None,3.2)
    for f_ in range(0,N+1,5):
        u=f_/N
        if S=='corn':look(c,(.0+.05*math.sin(u*5),-6+10*u,1.35+.1*math.sin(u*3)),(.05,4+10*u,1.75),0,f_)
        else:e=ss(u);look(c,(0,-10+26*u,2.9+22*e),(0,120+30*u,2+6*e),0,f_)


s.frame_start=1;s.frame_end=N
if TEST:
    s.render.resolution_percentage=60;import time
    for i,f in enumerate([int(N*x) for x in(.12,.45,.7,.97)]):
        t=time.time();s.frame_set(f);s.render.filepath=B+f'rd/t_{S}_{i}.'+('png' if S=='sink' else 'jpg');bpy.ops.render.render(write_still=True);print('T',S,f,round(time.time()-t,1))
else:
    a,n=int(sys.argv[2]),int(sys.argv[3]);s.frame_start=1+a;s.frame_step=n;C.samples=20
    os.makedirs(B+f'rd/{S}',exist_ok=True);s.render.use_overwrite=False;s.render.use_placeholder=True;s.render.filepath=B+f'rd/{S}/';bpy.ops.render.render(animation=True)
