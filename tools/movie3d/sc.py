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
def texem(path,e,sc=1,off=None):
    M=bpy.data.materials.new('te');M.use_nodes=True;t=M.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(B+path);i.extension='REPEAT';tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');t.links.new(tc.outputs['UV'],mp.inputs[0]);t.links.new(mp.outputs[0],i.inputs[0]);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e;b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.35
    return M,mp
def posed(loc,rz,clay,arms):
    a_,NN=man(clay=clay);a_.animation_data_clear();a_.location=loc;a_.rotation_euler=(0,0,rz);PB=a_.pose.bones
    def aim(n,d_):
        bpy.context.view_layer.update();b=next(q for q in PB if n in q.name);M=a_.matrix_world@b.matrix;ch=next((q for q in b.children if 'Finger2' in q.name),b.children[0]);cur=((a_.matrix_world@ch.matrix).translation-M.translation).normalized();d=Matrix.Rotation(rz+math.pi/2,3,'Z')@Vector(d_);q=cur.rotation_difference(d.normalized());h_=M.translation.copy();b.matrix=a_.matrix_world.inverted()@(Matrix.Translation(h_)@q.to_matrix().to_4x4()@Matrix.Translation(-h_)@M)
    for n,d in arms:aim(n,d)
    bpy.context.view_layer.update();return a_,NN
if S in('lbox','lin'):
    cl=mat('cl',(.62,.62,.64),.6);fr=mat('fr',(.10,.10,.11),.4,.7);HX,HY,HZ=1.55,1.55,3.0;blk=mat('bk',(.01,.01,.012),.6);P1,m1=texem('ph/earth_1100.jpg',1.5);P2,m2=texem('ph/earth_1892.jpg',1.5)
    N=130
    def wall(o,u,v,nu,nv,M,skip=None):
        # 一片一片的燈板，貼同一張圖的一塊
        V=[];F=[];U=[]
        for i in range(nu):
            for j in range(nv):
                if skip and skip(i,j):continue
                g=.012;n=len(V);V+=[tuple(Vector(o)+Vector(u)*((i+a)/nu+da*g)+Vector(v)*((j+b)/nv+db*g)) for a,b,da,db in((0,0,1,1),(1,0,-1,1),(1,1,-1,-1),(0,1,1,-1))];F.append((n,n+1,n+2,n+3));U+=[(i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv)]
        me=mesh('w',V,F,M);uv=me.data.uv_layers.new();
        for k,l in enumerate(me.data.loops):uv.data[k].uv=U[l.vertex_index]
        return me
    W_=2*HX;wall((-HX,HY,0),(W_,0,0),(0,0,HZ*2),5,10,P1);wall((-HX,-HY,0),(0,W_,0),(0,0,HZ*2),5,10,P2);wall((HX,HY,0),(0,-W_,0),(0,0,HZ*2),5,10,P2);wall((-HX,-HY,HZ*2),(W_,0,0),(0,W_,0),5,5,P1);wall((-HX,-HY,.0),(W_,0,0),(0,W_,0),5,5,P1)
    for f in(0,N):
        for m_,k in((m1,1),(m2,-1)):m_.inputs['Location'].default_value=(k*.9*f/N,.25*f/N,0);m_.inputs['Location'].keyframe_insert('default_value',frame=f)
    for x in(-HX-.06,HX+.06):
        for y in(-HY-.06,0,HY+.06):box('p',.07,.07,HZ*2+.3,fr,(x,y,HZ),.01)
        for z in(-.05,1.5,3,4.5,6.06):box('p',.07,W_+.2,.07,fr,(x,0,z),.01)
    for z in(-.05,1.5,3,4.5,6.06):box('p',W_+.2,.07,.07,fr,(0,HY+.06,z),.01)
    for z in(-.05,6.06):box('p',W_+.2,.07,.07,fr,(0,-HY-.06,z),.01)
    a_,NN=posed((0,0,2.9),0,cl,[('R UpperArm',(.55,-.5,.25)),('R Forearm',(.4,-1,.25)),('L UpperArm',(-.7,-.25,-.2)),('L Forearm',(-.4,-.9,.1)),('R Thigh',(.12,-.35,-1)),('R Calf',(.1,.45,-1)),('L Thigh',(-.1,-.1,-1)),('L Calf',(-.1,.3,-1))])
    for f in range(0,N+1,5):key(a_,f,(0,0,2.9+.05*math.sin(f*.05)),None);a_.rotation_euler=(.10*math.sin(f*.04),.14*math.sin(f*.03),.16*math.sin(f*.025));a_.keyframe_insert('rotation_euler',frame=f)
    for x in(-.16,.16):cyl('wr',.004,3.1,STL if False else fr,(x,.08,4.55),seg=8)
    lathe('hr',[(.20,-.05),(.235,-.05),(.235,.05),(.20,.05),(.20,-.05)],fr,40,(0,.0,2.98))
    if S=='lbox':
        fl=tex('hangar_concrete_floor',.5,(.4,.4,.43),.35);mesh('fl',[(-14,-14,-.1),(14,-14,-.1),(14,14,-.1),(-14,14,-.1)],[(0,1,2,3)],fl);world('hangar_interior',.05)
        for x,y,c_ in((-7,-4,(1,.6,.3)),(7,-3,(.4,.6,1))):area((x,y,6),(0,0,2.5),260,2,c_)
        arm=mat('arm',(.75,.30,.04),.4,coat=.3);box('b',.9,.9,.5,fr,(3.0,-3.7,.15),.05);o=box('a1',.34,.34,2.6,arm,(2.75,-3.5,1.55),.08);o.rotation_euler=(.10,-.22,0);o=box('a2',.26,2.4,.28,arm,(1.55,-3.0,2.95),.07);o.rotation_euler=(.05,0,1.15);box('cm',.34,.5,.36,blk,(.42,-2.45,3.02),.04);o=cyl('ln',.11,.26,blk,(.30,-2.12,3.02),(math.pi/2,0,0))
        c=cam(28)
        for f in range(0,N+1,5):u=f/N;an=math.radians(-118+50*u);look(c,(8.6*math.cos(an),8.6*math.sin(an),2.6+1.4*u),(0,0,2.9),0,f)
    else:
        world(None,.02);area((-1.0,-3.4,4.2),(0,0,3.1),85,1.2,(.85,.92,1));c=cam(30)
        for f in range(0,N+1,5):u=f/N;an=math.radians(-105+40*u);look(c,(2.9*math.cos(an),2.9*math.sin(an),3.0+.5*u),(0,0,3.15),.55*math.sin(u*math.pi)-.1,f)
if S in('flag','tren'):
    mud=tex('brown_mud_leaves_01',.35,(.62,.52,.42),.85);gs=tex('leafy_grass',.3,(.95,1.0,.7),.95);N=130 if S=='flag' else 120
    path=lambda y:2.2*math.sin(y*.16)+1.1*math.sin(y*.37+1)
    if S=='flag':
        # 草地上沿路插旗，之後地面沿路陷下去變成戰壕
        of=[-30,-24,-19,-15,-12,-9.5,-7.5,-6,-5,-4,-3.3,-2.8,-2.4,-2.05,-1.95,-1.7,-1.45,-1.2,-1.0,-.85,-.74,-.66,-.4,0];of=of+[-q for q in of[-2::-1]];nx,ny=len(of)-1,300;V=[];F=[];OF=[]
        ys=[-16+80*j/ny for j in range(ny+1)]
        for x in of:
            for y in ys:V.append((path(y)+x,y,.12*math.sin(x*.4)*math.cos(y*.23)));OF.append(x)
        for i in range(nx):
            for j in range(ny):q=i*(ny+1)+j;F.append((q,q+ny+1,q+ny+2,q+1))
        G=mesh('g',V,F,gs,smooth=True);G.data.materials.append(mud);rng_=random.Random(2);base=[v[2] for v in V];D_=[abs(q) for q in OF];rough=[rng_.uniform(-.10,.10) for _ in V]
        for p in G.data.polygons:
            if max(D_[i] for i in p.vertices)<2.0:p.material_index=1
        # 用形變鍵挖開
        G.shape_key_add(name='b');sk=G.shape_key_add(name='dig')
        for i,d in enumerate(D_):
            z=base[i]
            if d<.72:z-=2.1
            elif d<1.9:z+=.42*(1-abs(d-1.3)/.6)+rough[i]
            sk.data[i].co=(V[i][0],V[i][1],z)
        for f,v in((0,0),(66,0),(112,1),(N,1)):sk.value=v;sk.keyframe_insert('value',frame=f)
        # 未挖時中間仍是草：淡入泥土顏色
        t=mud.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');mb=b.inputs['Base Color'].links[0].from_socket;t2=tex('leafy_grass',.3,(.95,1.0,.7),.95);mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';ti=t.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(B+'ph/leafy_grass_d.jpg');ti.projection='BOX';ti.projection_blend=.2;tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.3,.3,.3);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],ti.inputs[0]);hs=t.nodes.new('ShaderNodeMix');hs.data_type='RGBA';hs.blend_type='MULTIPLY';hs.inputs[0].default_value=1;hs.inputs[7].default_value=(.95,1,.7,1);t.links.new(ti.outputs[0],hs.inputs[6]);t.links.new(hs.outputs[2],mx.inputs[6]);t.links.new(mb,mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color'])
        for f,v in((0,0),(64,0),(92,1)):mx.inputs[0].default_value=v;mx.inputs[0].keyframe_insert('default_value',frame=f)
        rf=mat('rf',(.75,.05,.03),.6);po=mat('po',(.8,.8,.78),.5);k=0;y=-9
        while y<46:
            x=path(y)+(.95 if k%2 else -.95);E_=empty('E');cyl('p',.018,1.25,po,(0,0,.62),par=E_,seg=8);fm=mesh('f',[(0,0,1.22),(.5,0,1.05),(0,0,.88)],[(0,1,2)],rf);fm.parent=E_;fm.rotation_euler=(0,0,.3);t0=int(4+k*2.1);key(E_,0,(x,y,-1.6));key(E_,t0,(x,y,-1.6));key(E_,t0+5,(x,y,.02));k+=1;y+=1.9
        gr,GN=ph('grass_bermuda_01',1);src=[o for o in GN if o.type=='MESH']
        for i in range(1500):
            q=R.choice(src);x,y=R.uniform(-11,11),R.uniform(-15,26)
            if abs(x-path(y))<2.1:continue
            o=link(bpy.data.objects.new('gg',q.data));o.location=(x,y,0);o.rotation_euler=(0,0,R.uniform(0,6.3));kk=R.uniform(.35,.8);o.scale=(kk,kk,kk)
        for o in GN:o.hide_render=True
        world('kloofendal_48d_partly_cloudy_puresky',.75,1.0);c=cam(28)
        for f in range(0,N+1,5):u=ss(f/N);look(c,(-1.5+3*u,-15.5+5*u,4.2+3.6*u),(path(4)*.5,8+3*u,0),0,f)
    else:
        wd=tex('dark_wooden_planks',1.0,(1.0,.82,.6),.8);sb=mat('sb',(.27,.21,.13),.95,bump=.6,bs=60);yy=[-4+i*.35 for i in range(150)];prof=[(-9,1.9),(-3.2,2.05),(-1.7,2.35),(-1.15,2.2),(-.95,1.2),(-.85,.15),(-.55,0),(.55,0),(.85,.15),(.95,1.2),(1.15,2.2),(1.7,2.35),(3.2,2.05),(9,1.9)];V=[];F=[];r_=random.Random(5)
        for y in yy:
            for x,z in prof:V.append((path(y)+x+r_.uniform(-.06,.06),y,z+r_.uniform(-.05,.05)))
        m=len(prof)
        for j in range(len(yy)-1):
            for i in range(m-1):q=j*m+i;F.append((q,q+1,q+m+1,q+m))
        mesh('t',V,F,mud,smooth=True);bag=lathe('bag',[(0,-.30),(.10,-.27),(.15,-.15),(.16,0),(.15,.15),(.10,.27),(0,.30)],sb,14);bag.hide_render=True
        for y in[-3+i*.56 for i in range(85)]:
            for sd in(-1,1):
                for l in range(3):
                    o=link(bpy.data.objects.new('b',bag.data));yy_=y+(.28 if l%2 else 0);o.location=(path(yy_)+sd*(1.22+.05*l)+R.uniform(-.03,.03),yy_,2.28+l*.17);o.rotation_euler=(math.pi/2,0,math.atan(.35*math.cos(yy_*.16))*-1+R.uniform(-.12,.12));o.scale=(1.0,.62,1.0)
        for y in[-3+i*1.3 for i in range(38)]:
            for sd in(-1,1):box('po',.1,.1,2.2,wd,(path(y)+sd*.86,y,1.1),.01)
        for y in[-3.5+i*.24 for i in range(200)]:o=box('dk',1.1,.19,.04,wd,(path(y)+R.uniform(-.03,.03),y,.05),.006);o.rotation_euler=(R.uniform(-.03,.03),R.uniform(-.03,.03),R.uniform(-.05,.05))
        for y in[-3+i*.9 for i in range(54)]:
            for sd in(-1,1):
                for z in(.5,.95,1.4):o=box('pl',.03,.92,.2,wd,(path(y)+sd*.93,y,z+R.uniform(-.03,.03)),.006);o.rotation_euler=(0,0,-math.atan(.352*math.cos(y*.16)+.407*math.cos(y*.37+1)))
        world('belfast_sunset',.8,1.4);c=cam(24)
        for f in range(0,N+1,3):y=-2.5+.105*f;look(c,(path(y)+.04*math.sin(f*.25),y,1.62+.035*math.sin(f*.5)),(path(y+3.2),y+3.2,1.45),0,f)
if S in('pl','plc'):
    gy=mat('gy',(.13,.15,.165),.42,.2,coat=.2);dk=mat('dk',(.03,.03,.035),.5);wn=mat('wn',(.02,.03,.04),.05);P_=empty('P');N=130 if S=='pl' else 110
    def part(o):o.parent=P_;return o
    # 機身（原創的四螺旋槳運輸機），長 42 公尺，機頭朝 +y
    Rf=2.6;pr=[(0,21),(.7,20.6),(1.5,19.6),(2.1,18),(2.5,15.5),(Rf,12),(Rf,-6),(2.35,-10),(1.7,-15),(.9,-19.5),(0,-21)];f_=lathe('fu',[(r,y) for r,y in pr],gy,64);f_.rotation_euler=(-math.pi/2,0,0);part(f_)
    for y_,r_ in((15.4,2.5),(12,2.6),(7.6,2.6),(4.6,2.6),(1,2.6),(-3,2.6),(-6,2.6),(-10,2.35)):q_=lathe('rg',[(r_-.01,-.02),(r_+.006,-.02),(r_+.006,.02),(r_-.01,.02)],dk,64);q_.rotation_euler=(-math.pi/2,0,0);q_.location=(0,y_,0);part(q_)
    def wing(ys,xs,z,t,n,mir=True):
        for sd in((-1,1) if mir else (1,)):
            (y0,y1,y2,y3)=ys;v=[(0,y0,z+t),(0,y1,z+t*.5),(0,y0,z-t*.5),(0,y1,z-t*.5),(sd*xs,y2,z+t*.35),(sd*xs,y3,z+t*.2),(sd*xs,y2,z-t*.2),(sd*xs,y3,z-t*.2)];fc=[(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5),(4,5,7,6)];part(mesh(n,v,fc if sd<0 else [q[::-1] for q in fc],gy,.06))
    wing((5,.2,2.3,-.2),21,2.55,.42,'wg');v=[(-.16,-14,2),(.16,-14,2),(.16,-20,1),(-.16,-20,1),(-.1,-18.5,9.2),(.1,-18.5,9.2),(.1,-21.5,9.2),(-.1,-21.5,9.2)];part(mesh('fin',v,[(0,1,2,3)[::-1],(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],gy,.05));wing((-18.2,-21,-20,-21.6),8,9.2,.2,'tp')
    PR=[]
    for x in(-12.2,-6.2,6.2,12.2):
        o=lathe('en',[(0,3.6),(.35,3.4),(.62,2.8),(.68,1.2),(.5,-2),(0,-2.6)],gy,32);o.rotation_euler=(-math.pi/2,0,0);o.location=(x,4.2,2.15);part(o);E_=empty('E');E_.location=(x,7.55,2.15);E_.parent=P_;lathe('sp',[(0,.5),(.2,.25),(.3,-.1),(0,-.12)],dk,20,par=E_).rotation_euler=(-math.pi/2,0,0)
        for k in range(8):b=box('bl',.26,.05,2.35,dk,(1.25*math.sin(k*math.pi/4),0,1.25*math.cos(k*math.pi/4)),.02,E_);b.rotation_euler=(0,k*math.pi/4,.35)
        PR.append(E_)
    for f in range(0,N+1,1):
        for i,e in enumerate(PR):key(e,f,None,(0,f*.47*(1 if i%2 else -1),0))
    for x in(-.9,-.3,.3,.9):part(box('wd',.52,.05,.55,wn,(x,19.0-abs(x)*.5,1.35),.05)).rotation_euler=(-.9,0,-x*.35)
    # 側門與掛著的人：左側 x=-2.6
    part(box('dr',.05,1.3,2.0,mat('dr',(.22,.24,.26),.5),(-2.57,9.5,.15),.06));part(box('hd',.10,.55,.06,dk,(-2.68,9.9,.95),.02));part(box('fr',.07,1.5,.07,dk,(-2.58,9.5,1.2),.02));part(box('fr2',.07,.07,2.1,dk,(-2.58,8.8,.15),.02))
    a_,NN=posed((-2.98,9.05,.05),0,None,[('R UpperArm',(.5,.8,.85)),('R Forearm',(.5,.75,.5)),('L UpperArm',(.15,.9,.9)),('L Forearm',(.35,.9,.45)),('R Thigh',(.02,-.8,-.55)),('R Calf',(0,-1,-.28)),('L Thigh',(-.08,-.95,-.35)),('L Calf',(0,-1,-.1))]) if False else posed((-3.05,8.9,.1),-math.pi/2-math.pi/2,None,[])
    PB=a_.pose.bones
    def aimw(n,d_):
        bpy.context.view_layer.update();b=next(q for q in PB if n in q.name);M=a_.matrix_world@b.matrix;ch=next((q for q in b.children if 'Finger2' in q.name),b.children[0]);cur=((a_.matrix_world@ch.matrix).translation-M.translation).normalized();q=cur.rotation_difference(Vector(d_).normalized());h_=M.translation.copy();b.matrix=a_.matrix_world.inverted()@(Matrix.Translation(h_)@q.to_matrix().to_4x4()@Matrix.Translation(-h_)@M)
    a_.rotation_euler=(.55,0,math.pi/2);bpy.context.view_layer.update()
    print('HEAD',[tuple(round(z,2) for z in (a_.matrix_world@b.matrix).translation) for b in PB if 'Head' in b.name or 'Hand' in b.name])
    for n,d in(('R UpperArm',(.25,.85,.75)),('R Forearm',(.25,.8,.55)),('L UpperArm',(.2,.95,.6)),('L Forearm',(.25,.9,.35)),('R Thigh',(0,-.9,-.5)),('R Calf',(0,-1,-.22)),('L Thigh',(-.05,-1,-.3)),('L Calf',(0,-1,-.05))):aimw(n,d)
    bpy.context.view_layer.update();mw=a_.matrix_world.copy();a_.parent=P_;a_.matrix_world=mw
    legs=[next(q for q in PB if k in q.name) for k in('R Calf','L Calf')]
    for b in legs:b.rotation_mode='QUATERNION'
    bq=[b.rotation_quaternion.copy() for b in legs]
    for f in range(0,N+1,2):
        for b,q,ph_ in zip(legs,bq,(0,1.7)):b.rotation_quaternion=q@Euler((.0,.0,.10*math.sin(f*1.3+ph_))).to_quaternion();b.keyframe_insert('rotation_quaternion',frame=f)
    gd=tex('leafy_grass',.02,(.55,.62,.42),1);world('kloofendal_48d_partly_cloudy_puresky',.9,2.2);su=bpy.data.lights.new('su','SUN');su.energy=3.2;su.color=(1,.9,.75);su.angle=.01;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(.9,-.55,.3)
    # 田地拼布
    fs=[mat('f%d'%i,c_,.95,bump=.3,bs=.3) for i,c_ in enumerate([(.085,.12,.045),(.11,.14,.05),(.16,.14,.07),(.07,.10,.04),(.13,.15,.065)])];V=[[] for _ in fs];F=[[] for _ in fs];g=150
    for i in range(-22,22):
        for j in range(-16,40):
            k=R.randrange(5);n=len(V[k]);x,y=i*g,j*g;V[k]+=[(x+3,y+3,-420),(x+g-3,y+3,-420),(x+g-3,y+g-3,-420),(x+3,y+g-3,-420)];F[k].append((n,n+1,n+2,n+3))
    GR=empty('GR')
    for k in range(5):mesh('fd',V[k],F[k],fs[k]).parent=GR
    mesh('hg',[(-60000,-60000,-421),(60000,-60000,-421),(60000,60000,-421),(-60000,60000,-421)],[(0,1,2,3)],fs[3]).parent=GR;key(GR,0,(0,0,0));key(GR,N,(0,-420,-60))
    for f in range(0,N+1,3):key(P_,f,(0,0,.18*math.sin(f*.09)),(.20+.012*math.sin(f*.13),.015*math.sin(f*.11),0))
    if S=='pl':
        c=cam(30)
        for f in range(0,N+1,5):u=f/N;look(c,(-17+5*u,24-3*u,-1.0+5*u),(-3.0+1*u,7.5,2.0),.06,f)
    else:
        c=cam(30);c.parent=P_
        for f in range(0,N+1,2):u=f/N;look(c,(-5.3+.4*u+.015*math.sin(f*1.9),12.3-.6*u,1.35+.015*math.sin(f*2.3)),(-2.8,8.3,.45),.05,f)
    c.data.clip_end=90000;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
if S in('hse','hse2','room'):
    N=130;cc=mat('cc',(.52,.51,.48),.75,bump=.15,bs=6);wh=mat('wh',(.72,.70,.65),.6);wd=tex('dark_wooden_planks',.9,(1.7,1.25,.85),.45);gl=mat('gl',(.75,.85,.85),.02,tr=.0,coat=1);gl=mat('g2',(1,1,1),.0,tr=1,ior=1.05);lw=tex('leafy_grass',.45,(.55,1.0,.42),.95);st=tex('large_grey_tiles',.5,(.75,.73,.70),.5);gn=mat('gn',(.02,.55,.10),.8);bd=mat('bd',(.05,.045,.04),.6);dt=tex('brown_mud_leaves_01',.2,(.75,.65,.5),.95)
    mesh('gd',[(-80,-60,-.05),(80,-60,-.05),(80,70,-.05),(-80,70,-.05)],[(0,1,2,3)],dt);box('lawn',20,12,.1,lw,(0,-8,0));box('ter',20,3,.2,st,(0,-.6,.02),.01)
    gr,GN=ph('grass_bermuda_01',1);src=[o for o in GN if o.type=='MESH']
    for i in range(2200):o=link(bpy.data.objects.new('gg',R.choice(src).data));o.location=(R.uniform(-9.9,9.9),R.uniform(-13.9,-2.2),.04);o.rotation_euler=(0,0,R.uniform(0,6.3));k=R.uniform(.16,.28);o.scale=(k,k,k)
    for o in GN:o.hide_render=True
    # 一樓：寬、低，整面大窗
    box('fl',18,8,.15,wd,(0,4.6,.12),.01);box('bw',18,.25,3.2,cc,(0,8.5,1.75),.02);box('sw',.25,8,3.2,cc,(-9,4.6,1.75),.02);box('sw',.25,8,3.2,cc,(9,4.6,1.75),.02);box('rf',19.6,10.4,.35,wh,(0,4.0,3.5),.03)
    for x in(-4.5,0,4.5):box('mu',.07,.1,3.1,bd,(x,.75,1.75),.01)
    box('mu',18,.1,.07,bd,(0,.75,.24),.01);box('mu',18,.1,.07,bd,(0,.75,3.28),.01);box('win',17.9,.02,3.0,gl,(0,.75,1.76)).visible_shadow=False
    box('pw',4.6,.12,3.0,wd,(-6.2,5.2,1.75),.01);sf=mat('sf',(.34,.30,.25),.9,bump=.2,bs=90)
    box('so',3.6,1.0,.35,sf,(1.5,4.4,.42),.08);box('sb',3.6,.28,.55,sf,(1.5,4.95,.8),.08);box('so',1.0,2.2,.35,sf,(4.2,3.6,.42),.08);box('ct',1.7,.9,.08,wd,(1.4,2.9,.46),.02);[box('cl',.06,.8,.24,bd,(1.4+x,2.9,.3)) for x in(-.7,.7)];box('dt',2.6,1.0,.06,wd,(-3.0,3.0,.85),.02);[box('dl',.07,.07,.65,bd,(-3+x,3+y,.5)) for x in(-1.2,1.2) for y in(-.42,.42)]
    for x,y in((-8.6,-12),(-4,-13),(8.4,-12.5),(4.5,-13.2),(9.2,-7),(-9.3,-6.5)):
        try:
            T_,TN=ph('pine_sapling_small' if os.path.exists(B+'ph/pine_sapling_small') else 'grass_bermuda_01',1.6)
            T_.location=(x,y,0);T_.rotation_euler=(0,0,R.uniform(0,6))
        except Exception as e:print('T',e)
    for i in range(14):o=lathe('bush',[(0,-.1),(.7,0),(.95,.35),(.8,.75),(.4,1.0),(0,1.08)],mat('bu',(.045,.10,.025),.95,bump=1.,bs=14),24,(R.choice((-1,1))*R.uniform(8.2,9.6),R.uniform(-13,-3),0));k=R.uniform(.45,.8);o.scale=(k,k,k)
    for x in(-6,0,6):area((x,4.2,3.2),(x,4.2,0),60,2.6,(1,.80,.56))
    for x in(-10.1,10.1):box('fw',.2,22,2.2,cc,(x,-3,1.1),.02)
    su=bpy.data.lights.new('su','SUN');su.energy=5;su.angle=.01;O=link(bpy.data.objects.new('su',su))
    U2=empty('U2');m2=[box('u',11,6.4,2.7,wh,(2.2,5,5.05),.04),box('ur',12,7.4,.28,wh,(2.2,4.7,6.55),.03),box('uw',8.6,.06,1.7,mat('uw',(.03,.045,.055),.05,coat=.5),(2.0,1.78,5.1),.01)]+[box('um',.06,.1,1.75,bd,(x,1.76,5.1)) for x in(-.2,2,4.2)]
    for o in m2:o.parent=U2
    if S in('hse','room'):
        world('kloofendal_48d_partly_cloudy_puresky',.55,.6);c=cam(27 if S=='hse' else 21);su.energy=5 if S=='hse' else 9
        for f in range(0,N+1,2):
            u=f/N;az=math.radians(-62+124*u);el=math.radians(18+16*math.sin(math.pi*u));d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));O.rotation_mode='QUATERNION';O.rotation_quaternion=d.to_track_quat('Z','Y');O.keyframe_insert('rotation_quaternion',frame=f);w_=1-math.sin(math.pi*u);su.color=(1,1-.34*w_,1-.62*w_);su.keyframe_insert('color',frame=f)
        for f in(0,N):u=f/N;look(c,(-6.5+2.5*u,-14.5+1.6*u,2.4),(.6,2,2.2),0,f) if S=='hse' else look(c,(-3.6+1.0*u,8.0,1.75),(2.2+.6*u,1.5,1.05),0,f)
    else:
        world('kloofendal_48d_partly_cloudy_puresky',.7,.6);O.rotation_euler=(.85,-.5,.2)
        key(U2,0,(0,0,40));key(U2,66,(0,0,40));key(U2,67,(0,0,0));gb=[box('gb',11.1,.05,2.9,gn,(2.2,1.7,5.1)),box('gb',.05,6.4,2.9,gn,(-3.35,5,5.1)),box('gb',.05,6.4,2.9,gn,(7.75,5,5.1))]+[cyl('gp',.05,3.1,bd,(x,1.9,5.1),seg=10) for x in(-3.3,2.2,7.7)];GE=empty('GE')
        for o in gb:o.parent=GE
        key(GE,0,(0,0,40));key(GE,24,(0,0,40));key(GE,25,(0,0,0));key(GE,66,(0,0,0));key(GE,67,(0,0,60));
        for o in(U2,GE):
            try:
                an=o.animation_data.action;cu=an.fcurves if hasattr(an,'fcurves') and len(getattr(an,'fcurves')) else [q for l in an.layers for st_ in l.strips for cb in st_.channelbags for q in cb.fcurves]
                for q in cu:
                    for kp in q.keyframe_points:kp.interpolation='CONSTANT'
            except Exception as e:print('FC',e)
        c=cam(27)
        for f in range(0,N+1,5):u=f/N;an=math.radians(-128+52*u);look(c,(22*math.cos(an),4+22*math.sin(an),7.5+1.5*u),(.8,2.5,2.8),0,f)
if S in('can','canf','wire'):
    wx=mat('wx',(.86,.78,.62),.5,sss=.25);fm=mat('fm',(1,.6,.2),.5,em=(1,.47,.10),e=26);fi=mat('fi',(1,.8,.4),.5,em=(1,.75,.35),e=60);wr=mat('wr',(.5,.5,.52),.3,1)
    def candle(r=.03,h=.34):
        E_=empty('C');lathe('cb',[(0,0),(r,0),(r,h-.012),(r*.88,h),(r*.6,h-.008),(0,h-.014)],wx,18,par=E_);cyl('wk',.003,.02,wr,(0,0,h),par=E_,seg=6);fl=lathe('fl',[(0,0),(.007,.008),(.0105,.022),(.008,.045),(.003,.07),(0,.082)],fm,14,(0,0,h+.006),E_);lathe('f2',[(0,0),(.004,.008),(.005,.02),(.002,.04),(0,.045)],fi,10,(0,0,h+.008),E_);return E_,fl
    if S!='wire':
        N=130 if S=='can' else 120;stn=tex('large_grey_tiles',.35,(.62,.52,.42),.8);wd=tex('dark_wooden_planks',.9,(1.1,.75,.5),.45);mesh('fl',[(-9,-6,0),(9,-6,0),(9,46,0),(-9,46,0)],[(0,1,2,3)],tex('large_grey_tiles',.6,(.5,.44,.38),.4))
        for sd in(-1,1):
            box('w',.5,54,11,stn,(sd*7.2,20,5.5))
            for k in range(8):y=-1+k*6;box('pl',.8,1.0,9.5,stn,(sd*6.8,y,4.75),.05);W1=mat('wi',(.05,.08,.14),.3,em=(.14,.22,.42),e=.7);box('wi',.06,1.7,5.0,W1,(sd*6.94,y+3,5.6))
            for k in range(8):
                y=-1+k*6
                for q in range(9):a_=q/8*math.pi/2;o=box('ar',.35,.55,1.25,stn,(sd*6.8*math.cos(a_),y,9.2+3.0*math.sin(a_)),.03);o.rotation_euler=(0,-sd*(a_)*.9,0)
        for x in(-4.2,-1.5,1.5,4.2):
            box('tb',1.0,38,.09,wd,(x,19,.78),.02)
            for k in range(13):box('tl',.8,.12,.74,wd,(x,1+k*3,.37),.01)
            for sd in(-.85,.85):box('bn',.32,38,.06,wd,(x+sd,19,.46),.02)
            for k in range(34):
                y=1+k*1.1;lathe('pt',[(0,0),(.12,.0),(.15,.018),(.145,.022),(0,.008)],mat('gp',(.75,.52,.18),.25,1),20,(x+R.choice((-.28,.28)),y,.83));lathe('gb',[(0,0),(.04,0),(.012,.02),(.012,.08),(.045,.12),(.05,.19),(.046,.19),(.0,.10)],mat('gp',(.75,.52,.18),.25,1),16,(x+R.uniform(-.1,.1),y+.35,.83))
        P0,Pf=candle();kids=[o for o in bpy.data.objects if o.parent==P0];cc=bpy.data.collections.new('cc')
        for o in[P0]+kids:col.objects.unlink(o);cc.objects.link(o)
        fall=[]
        for i in range(400 if S=='can' else 260):
            x,y,z=R.uniform(-5.6,5.6),R.uniform(1.5,36),R.uniform(3.0,6.6)
            if S=='canf' and i<60:x,y,z=R.uniform(-3.6,3.6),R.uniform(1.8,11),R.uniform(2.6,4.6)
            E_=link(bpy.data.objects.new('i',None));E_.instance_type='COLLECTION';E_.instance_collection=cc;ph_=R.uniform(0,6.3);drop=S=='canf' and i<60 and i%2==0;t0=R.randrange(12,88);k=R.uniform(.9,1.25);E_.scale=(k,k,k)
            for f in range(0,N+1,8 if not drop else 2):
                zz=z+.06*math.sin(f*.05+ph_);rt=(0,0,0)
                if drop and f>t0:
                    w=(f-t0)/30*.55;zz=zz-4.9*w*w;tb_=min(abs(x-q) for q in(-4.2,-1.5,1.5,4.2))<.5;fl_=.88 if tb_ else .05;rt=(min(1.55,w*2.6+.1),w*1.3,ph_)
                    if zz<fl_:zz=fl_;rt=(1.57,.0,ph_)
                key(E_,f,(x,y,zz),rt)
            if S=='canf' or i<130:
                for q in(0,):cyl('wr',.0011,9-z,wr,(x,y,(9+z+.4)/2),seg=5) if not drop else None
        for y in range(3,36,6):area((0,y,4.6),(0,y,0),150,3.2,(1,.62,.28));area((0,y,4.2),(0,y,9),60,3.5,(1,.58,.25))
        world(None,.05,c=(.10,.14,.28));c=cam(24)
        if S=='can':
            for f in range(0,N+1,5):u=f/N;look(c,(.0+.6*math.sin(u*2),-3.6+5*u,1.9+.9*u),(0,10+5*u,3.7),0,f)
        else:
            for f in range(0,N+1,5):u=f/N;look(c,(-.2+.3*u,-3.4+1.2*u,1.55),(.2,6,2.1),0,f)
            s.render.use_motion_blur=True;s.render.motion_blur_shutter=.4
    else:
        N=110;E_,fl=candle(.03,.30);t0=66;hot=mat('hot',(.3,.1,.05),.4,1,em=(1,.22,.03),e=0);b=next(x for x in hot.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
        for f,v in((0,0),(18,2),(t0,38),(t0+14,4)):b.inputs['Emission Strength'].default_value=v;b.inputs['Emission Strength'].keyframe_insert('default_value',frame=f)
        cyl('w1',.0011,.9,wr,(.0,0,.30+.14+.45+.02),seg=8);lo=cyl('w2',.0012,.045,hot,(0,0,.44),seg=8);wl=cyl('w3',.0011,.10,wr,(0,0,.368),par=E_,seg=8)
        for f in range(0,N+1):
            j=.0006*math.sin(f*2.1);w=max(0,f-t0)/30*.35;key(E_,f,(j,0,-4.9*w*w),(min(.9,w*3.2),w*1.0,0));fl.scale=(1+.08*math.sin(f*1.7),1,1+.12*math.sin(f*1.1+1)+.1);fl.keyframe_insert('scale',frame=f);key(lo,f,(j*.5,0,.44),(0,0,0))
        for i in range(60):x=R.uniform(-1.6,1.6);o=lathe('bk',[(0,-.02),(.014,0),(0,.05)],fm,10,(x,R.uniform(1.6,3.4),R.uniform(-.7,1.5)))
        world(None,.06,c=(.14,.10,.10));area((-.5,-.4,.7),(0,0,.25),5,.3,(1,.7,.4));area((.5,.3,.5),(0,0,.3),4,.2,(.5,.65,1));area((0,-.02,.36),(0,-.3,.2),.6,.03,(1,.55,.2));c=cam(55,2.8,.75);c.data.dof.focus_distance=.72
        for f in(0,N):u=f/N;look(c,(-.10+.12*u,-.72,.40),(0,0,.36),0,f)
s.frame_start=1;s.frame_end=N
if TEST:
    s.render.resolution_percentage=60;import time
    for i,f in enumerate([int(N*x) for x in(.12,.45,.7,.97)]):
        t=time.time();s.frame_set(f);s.render.filepath=B+f'rd/t_{S}_{i}.'+('png' if S=='sink' else 'jpg');bpy.ops.render.render(write_still=True);print('T',S,f,round(time.time()-t,1))
else:
    a,n=int(sys.argv[2]),int(sys.argv[3]);s.frame_start=1+a;s.frame_step=n;C.samples=20
    os.makedirs(B+f'rd/{S}',exist_ok=True);s.render.use_overwrite=False;s.render.use_placeholder=True;s.render.filepath=B+f'rd/{S}/';bpy.ops.render.render(animation=True)
