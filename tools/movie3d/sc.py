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
s.frame_start=1;s.frame_end=N
if TEST:
    s.render.resolution_percentage=60;import time
    for i,f in enumerate([int(N*x) for x in(.12,.45,.7,.97)]):
        t=time.time();s.frame_set(f);s.render.filepath=B+f'rd/t_{S}_{i}.'+('png' if S=='sink' else 'jpg');bpy.ops.render.render(write_still=True);print('T',S,f,round(time.time()-t,1))
else:
    a,n=int(sys.argv[2]),int(sys.argv[3]);s.frame_start=1+a;s.frame_step=n;C.samples=20;C.threads=0
    os.makedirs(B+f'rd/{S}',exist_ok=True);s.render.use_overwrite=False;s.render.use_placeholder=True;s.render.filepath=B+f'rd/{S}/';bpy.ops.render.render(animation=True)
