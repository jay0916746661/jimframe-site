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
from bpy.app.handlers import frame_change_pre as FC
def text(t,size,M,loc,rot,par=None,ext=.03,mir=False,al='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=size;c.extrude=ext;c.align_x=al;c.align_y='CENTER';o=link(bpy.data.objects.new('t',c));o.data.materials.append(M);o.location=loc;o.rotation_euler=rot;o.parent=par;return o
def waves(x0,x1,y0,y1,nx,ny,M,amp,comp,edge=None):
    P=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for i in range(nx+1) for j in range(ny+1)];F=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]
    import numpy as np
    me=mesh('wv',[(x,y,0) for x,y in P],F,M,smooth=True);A=np.array(P)
    def hf(f,X,Y):
        t=f/30;z=0;dx=0;dy=0
        for L_,a_,dr,sp in comp:
            k=2*math.pi/L_;cx,cy=math.cos(dr),math.sin(dr);ph_=k*(X*cx+Y*cy)-sp*math.sqrt(9.8*k)*t+L_*3.1;z=z+a_*np.sin(ph_);dx=dx+cx*a_*.75*np.cos(ph_);dy=dy+cy*a_*.75*np.cos(ph_)
        return z,dx,dy
    def h(sc_,*a):
        z,dx,dy=hf(sc_.frame_current,A[:,0],A[:,1]);w=1
        if edge:w=np.clip(np.minimum(np.minimum(A[:,0]-x0,x1-A[:,0]),np.minimum(A[:,1]-y0,y1-A[:,1]))/edge,0,1)
        co=np.stack([A[:,0]+dx*w*amp,A[:,1]+dy*w*amp,z*amp],1).astype(np.float32);me.data.vertices.foreach_set('co',co.ravel());me.data.update()
    FC.append(h);h(s);return me,lambda f,x,y:float(hf(f,np.array([x]),np.array([y]))[0][0])*amp
def boat(par):
    wh=mat('bw',(.78,.77,.72),.5);orr=mat('bo',(.75,.20,.03),.55);wd=tex('dark_wooden_planks',1.6,(1.4,1.05,.7),.6);V=[];F=[];n=28;m=8;L_=8.2
    for i in range(n+1):
        u=i/n;w=1.25*max(0,math.sin(math.pi*min(1,max(0,u*.94+.03))))**.55;sh=.35*abs(2*u-1)**2.4
        for j in range(m+1):a_=j/m*math.pi/2;V.append((w*math.sin(a_)**.8,-L_/2+L_*u,-.45+(1.05+sh)*(1-math.cos(a_))**.9))
    for i in range(n):
        for j in range(m):q=i*(m+1)+j;F.append((q,q+m+1,q+m+2,q+1))
    for sg_ in(1,-1):
        o=mesh('hu',[(x*sg_,y,z) for x,y,z in V],F if sg_>0 else [f[::-1] for f in F],wh,smooth=True);o.parent=par;k=o.modifiers.new('s','SOLIDIFY');k.thickness=.07;k.offset=0
    for i in range(n+1):
        if i<n:
            for sg_ in(1,-1):
                a=Vector(V[i*(m+1)+m]);b=Vector(V[(i+1)*(m+1)+m]);a.x*=sg_;b.x*=sg_;c_=(a+b)/2;o=cyl('gw',.055,(b-a).length*1.08,orr,c_,seg=10,par=par);o.rotation_mode='QUATERNION';o.rotation_quaternion=(b-a).to_track_quat('Z','Y')
    for y in(-2.4,-.9,.7,2.3):box('th',2.1,.34,.06,wd,(0,y,.28),.01,par)
    cv=mesh('cv',[(-1.1,2.1,.62),(1.1,2.1,.62),(.75,3.7,.85),(-.75,3.7,.85),(0,2.1,.95),(0,3.8,1.1)],[(0,4,5,3),(4,1,2,5)],mat('tp',(.72,.24,.05),.85,bump=.4,bs=8),smooth=True);cv.parent=par
def car(c_,par=None,sc=1):
    E_=empty('CAR');E_.parent=par;bm=mat('cr',c_,.28,.15,coat=.8);gl=mat('cg',(.015,.02,.025),.05,coat=.5);tr=mat('ct',(.015,.015,.016),.7);ch=mat('cc',(.7,.7,.72),.2,1);hl=mat('hl',(.9,.9,.85),.15);rl=mat('rl',(.5,.02,.01),.25)
    sd=[(-2.2,.42),(-2.25,.75),(-2.1,.95),(-1.35,1.0),(-.75,1.42),(.35,1.45),(1.0,1.02),(2.0,.88),(2.22,.68),(2.2,.42)];V=[];n=len(sd)
    for x,k in((-.88,0),(-.80,1),(.80,1),(.88,0)):
        for y,z in sd:V.append(((x if not(z>1.1) else x*.78),y,z+(0 if k else -.0)))
    F=[]
    for r_ in range(3):
        for i in range(n-1):F.append((r_*n+i,(r_+1)*n+i,(r_+1)*n+i+1,r_*n+i+1))
        F.append((r_*n+n-1,(r_+1)*n+n-1,(r_+1)*n,r_*n))
    F.append(tuple(range(n))[::-1]);F.append(tuple(range(3*n,4*n)));o=mesh('bd',V,F,bm,.05);o.parent=E_
    for sg_ in(-1,1):o=mesh('sw',[(sg_*.855,-1.15,1.03),(sg_*.855,.82,1.03),(sg_*.70,.32,1.39),(sg_*.70,-.70,1.37)],[(0,1,2,3) if sg_>0 else (3,2,1,0)],gl);o.parent=E_;box('pl',.03,.07,.4,bm,(sg_*.79,-.2,1.2),0,E_)
    for q in([(-.72,1.0,1.045),(.72,1.0,1.045),(.58,.40,1.44),(-.58,.40,1.44)],[(.72,-1.33,1.03),(-.72,-1.33,1.03),(-.58,-.78,1.425),(.58,-.78,1.425)]):o=mesh('ws',[(x,y+(.02 if y>0 else -.02),z+.012) for x,y,z in q],[(0,1,2,3)],gl);o.parent=E_
    for x in(-1,1):
        for y in(-1.38,1.38):cyl('ty',.34,.24,tr,(x*.82,y,.34),(0,math.pi/2,0),E_,28);cyl('rm',.20,.26,ch,(x*.82,y,.34),(0,math.pi/2,0),E_,18)
        box('hl',.36,.06,.14,hl,(x*.62,2.17,.72),.03,E_);box('rl',.34,.06,.14,rl,(x*.64,-2.2,.80),.03,E_)
    E_.scale=(sc,)*3;return E_
CC=[(.55,.03,.02),(.75,.45,.02),(.02,.16,.42),(.02,.30,.20),(.62,.62,.60),(.08,.08,.09),(.65,.18,.02),(.30,.50,.62),(.45,.05,.16)]
if S in('tank','tank2'):
    N=130;wt=mat('wt',(.01,.10,.12),.06,bump=.25,bs=1.6);con=mat('con',(.30,.285,.26),.9,bump=.3,bs=.5);bl=mat('bl',(.01,.10,.62),.8);st=mat('st',(.35,.36,.38),.45,.6);sf=mat('sf',(.55,.40,.18),.6,.2)
    HX,HY=15,35;M_,zf=waves(-HX,HX,-HY,HY,110,240,wt,1.0,[(17,.55,1.5,1),(9,.25,1.9,1),(5.2,.12,1.1,1),(2.9,.06,2.3,1),(1.7,.03,.7,1)],1.0)
    M_.location=(0,0,1.9);mesh('gr',[(-3000,-3000,-.0),(3000,-3000,0),(3000,3000,0),(-3000,3000,0)],[(0,1,2,3)],con).location=(0,0,-.35)
    for x,y,sx,sy in((0,HY+.6,2*HX+2.4,1.2),(0,-HY-.6,2*HX+2.4,1.2),(HX+.6,0,1.2,2*HY),(-HX-.6,0,1.2,2*HY)):box('rim',sx,sy,3.6,con,(x,y,1.5),.05)
    for x in(-1,1):box('bs',.25,2*HY+6,13,bl,(x*(HX+4.2),0,6.5)) if x<0 else None
    box('bs',2*HX+9,.25,13,bl,(0,HY+4.6,6.5))
    for i in range(18):
        y=-HY-3+i*4.3;cyl('p',.07,13.4,sf,(-HX-5.0,y,6.7),seg=8);cyl('p',.07,13.4,sf,(-HX-7.0,y,6.7),seg=8);o=cyl('p',.06,6.5,sf,(-HX-6.0,y,3.2),(0,.32,0),seg=8)
    for i in range(8):x=-HX-3+i*5;cyl('p',.07,13.4,sf,(x,HY+5.6,6.7),seg=8);cyl('p',.07,13.4,sf,(x,HY+7.6,6.7),seg=8)
    for z in(2,5,8,11):cyl('h',.06,2*HY+6,sf,(-HX-5,0,z),(math.pi/2,0,0),seg=8);cyl('h',.06,2*HX+9,sf,(0,HY+5.6,z),(0,math.pi/2,0),seg=8)
    for i in range(6):box('wm',3.6,1.6,3.4,st,(-12.5+i*5,-HY-2.4,1.7),.1);box('wd',3.2,.2,2.4,mat('wd',(.10,.10,.11),.6),(-12.5+i*5,-HY-1.5,1.6),.05)
    cr=mat('cr',(.72,.50,.03),.45,.2);box('cb',2.2,3.4,2.0,cr,(HX+7,2,1.1),.1);o=box('ca',.45,19,.5,cr,(HX-.5,0,9.6),.06);o.rotation_euler=(0,0,1.45);o=box('ca',.5,.5,9.0,cr,(HX+7,2,5.2),.06);box('cm',.7,.9,.7,mat('bk',(.02,.02,.022),.5),(HX-9.2,-1.0,8.9),.06)
    Bt=empty('B');boat(Bt)
    for f in range(0,N+1,1):
        x,y=-.5+.3*math.sin(f*.02),0;z=zf(f,x,y);e=1.6;key(Bt,f,(x,y,z+2.02),(math.atan((zf(f,x,y+e)-zf(f,x,y-e))/(2*e)),-math.atan((zf(f,x+1,y)-zf(f,x-1,y))/2),.12*math.sin(f*.015)))
    world('kloofendal_48d_partly_cloudy_puresky',.8,1.0);su=bpy.data.lights.new('su','SUN');su.energy=2.4;su.angle=.02;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(.8,.35,.4);c=cam(26)
    for f in range(0,N+1,2):
        u=ss(f/N)
        if S=='tank':an=math.radians(-62+38*u);r=52-4*u;look(c,(r*math.cos(an),r*math.sin(an),19+5*u),(0,2,1.5),0,f)
        else:
            # 先只看到海和船，再往後拉，看到藍幕與水池
            look(c,(3.4+27*u,-9.5-36*u,4.1+16*u),(-.5-1*u,1+2*u,2.9),0,f)
if S in('tower','fp'):
    N=130;st=mat('st',(.16,.15,.15),.5,.7);wd=tex('dark_wooden_planks',.8,(.9,.7,.5),.8);des=mat('ds',(.30,.20,.12),.95,bump=.9,bs=.35)
    mesh('g',[(-900,-900,0),(900,-900,0),(900,900,0),(-900,900,0)],[(0,1,2,3)],des);sh=[(R.uniform(-60,60),R.uniform(-20,190)) for _ in range(900)];bu=mat('bu',(.10,.11,.05),.95,bump=1,bs=9);src=lathe('b',[(0,0),(.4,.05),(.55,.3),(.35,.6),(0,.7)],bu,9,smooth=False);src.hide_render=True
    for x,y in sh:o=link(bpy.data.objects.new('b',src.data));k=R.uniform(.4,1.5);o.location=(x,y,0);o.scale=(k,k,k*R.uniform(.6,1));o.rotation_euler=(0,0,R.uniform(0,6))
    def tow(loc,H=30,w=5.4):
        T=empty('T');T.location=loc
        def bar(a,b,r):a,b=Vector(a),Vector(b);o=cyl('b',r,(b-a).length,st,(a+b)/2,seg=8,par=T);o.rotation_mode='QUATERNION';o.rotation_quaternion=(b-a).to_track_quat('Z','Y')
        P=lambda k,z:((w/2-(w/2-1.5)*z/H*.35)*(1 if k in(0,1) else -1),(w/2-(w/2-1.5)*z/H*.35)*(1 if k in(1,2) else -1),z);nl=8
        for k in range(4):bar(P(k,0),P(k,H),.13)
        for i in range(nl):
            z0,z1=H*i/nl,H*(i+1)/nl
            for k in range(4):bar(P(k,z1),P((k+1)%4,z1),.07);bar(P(k,z0),P((k+1)%4,z1),.05);bar(P((k+1)%4,z0),P(k,z1),.05)
        box('fl',5.2,5.2,.2,wd,(0,0,H+.1),.02,T);box('hs',3.6,3.6,2.4,mat('tin',(.34,.35,.36),.5,.5,bump=.3,bs=3),(0,0,H+1.5),.03,T);o=box('rf',4.2,4.2,.15,st,(0,0,H+2.8),.02,T);return T
    mn=mat('mn',(.13,.10,.11),1);from mathutils import noise
    V=[];F=[];n=180;m=24
    for i in range(n+1):
        for j in range(m+1):x=-850+1700*i/n;y=620+j*10;e=max(0,1-abs(j-m*.5)/(m*.5));V.append((x,y,-2+e*(26+70*abs(noise.fractal((x*.006,y*.008,2.2),.9,2,6)))))
    for i in range(n):
        for j in range(m):a_=i*(m+1)+j;F.append((a_,a_+m+1,a_+m+2,a_+1))
    mesh('mn',V,F,mn,smooth=True)
    if S=='tower':
        tow((0,40,0));world('belfast_sunset',.55,4.2);su=bpy.data.lights.new('su','SUN');su.energy=2.2;su.color=(1,.62,.35);su.angle=.02;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(-1.35,0,.55);c=cam(28)
        for f in range(0,N+1,5):u=ss(f/N);look(c,(-11+9*u,4+6*u,1.5+1.2*u),(0,40,12+5*u),0,f)
    else:
        # 從側面看：小火球離攝影機近、鐵塔離得遠；再繞到攝影機後面，火球看起來比塔大
        tow((45,120,0));fx,fy=0,16;cmB=mat('cb',(.02,.02,.022),.5);CM=empty('CM');box('b',.55,1.1,.6,cmB,(0,0,1.75),.05,CM);cyl('l',.17,.6,cmB,(0,.8,1.75),(math.pi/2,0,0),CM);cyl('mg',.34,.18,cmB,(-.0,-.1,2.35),(0,math.pi/2,0),CM);cyl('mg',.34,.18,cmB,(0,-.7,2.3),(0,math.pi/2,0),CM)
        for a_ in(.4,2.5,4.6):o=cyl('lg',.04,1.7,cmB,(.35*math.cos(a_),.35*math.sin(a_),.75),(.38*math.sin(a_),-.38*math.cos(a_),0),CM,10)
        box('tr',1.6,1.6,.06,st,(fx,fy,.05),.02)
        m=bpy.data.materials.new('fire');m.use_nodes=True;t=m.node_tree;t.nodes.clear();ti=t.nodes.new('ShaderNodeTexImage');im=bpy.data.images.load(os.path.abspath('fb/0000.jpg'));im.source='SEQUENCE';ti.image=im;ti.image_user.frame_duration=131;ti.image_user.frame_start=0;ti.image_user.frame_offset=-1;ti.image_user.use_auto_refresh=True;ti.extension='CLIP'
        em=t.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=3.2;tr_=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');bw=t.nodes.new('ShaderNodeRGBToBW');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.004;mr.inputs['From Max'].default_value=.11;ou=t.nodes.new('ShaderNodeOutputMaterial')
        sa=t.nodes.new('ShaderNodeHueSaturation');sa.inputs['Saturation'].default_value=1.25
        for a_,b_ in((ti.outputs[0],sa.inputs['Color']),(sa.outputs[0],em.inputs[0]),(ti.outputs[0],bw.inputs[0]),(bw.outputs[0],mr.inputs[0]),(mr.outputs[0],mx.inputs[0]),(tr_.outputs[0],mx.inputs[1]),(em.outputs[0],mx.inputs[2]),(mx.outputs[0],ou.inputs[0])):t.links.new(a_,b_)
        PW=13.5;PHH=PW*9/16;pl_=mesh('fp',[(-PW/2,0,0),(PW/2,0,0),(PW/2,0,PHH),(-PW/2,0,PHH)],[(0,1,2,3)],m);uv=pl_.data.uv_layers.new(name='UVMap')
        for l_,q in zip(pl_.data.loops,((0,0),(1,0),(1,1),(0,1))):uv.data[l_.index].uv=q
        area((fx,fy-4,4),(0,-2,1),2600,3,(1,.5,.18));area((fx,fy,7),(fx,fy,0),1800,3,(1,.5,.18))
        world('belfast_sunset',.16,4.2);c=cam(30)
        for f in range(0,N+1,3):
            u=ss((f-26)/(N-50));an=math.radians(0);x=30*(1-u)+.0;cx_,cy_=30*(1-u)**1.2,-2+6*(1-u)-1.5*u;key(pl_,f,(fx,fy,-.55),(0,0,math.atan2(fy-cy_,fx-cx_)-math.pi/2));look(c,(cx_,cy_,4.5*(1-u)+1.9),(0,26*(1-u)+30*u,4.0*(1-u)+5.2*u),0,f)
        key(CM,0,(0,0,0));key(CM,62,(0,0,0));key(CM,92,(0,-9,0))
if S in('ramp','toy','under'):
    N=130
    if S=='toy':
        wd=tex('dark_wooden_planks',1.2,(1.4,1.0,.65),.45);mesh('tb',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[(0,1,2,3)],wd);pp=mat('pp',(.82,.81,.77),.85);rd=mat('rd',(.13,.13,.14),.8);wl=mat('wl',(.9,.9,.88),.7);cr=mat('cr',(.55,.38,.2),.9)
        pa=lambda y:.22*math.sin(y*1.9+.4);V=[];F=[];ys=[-1.3+i*.04 for i in range(66)]
        mesh('pa',[(-.95,-1.25,.003),(.95,-1.25,.003),(.95,1.25,.003),(-.95,1.25,.003)],[(0,1,2,3)],pp)
        for y in ys:V+=[(pa(y)-.15,y,.012),(pa(y)+.15,y,.012)]
        mesh('rd',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ys)-1)],rd)
        for y in ys[::2]:
            for x in(-.15,.15):box('bb',.012,.085,.03,cr,(pa(y)+x,y,.022),.002)
            box('ln',.004,.035,.001,wl,(pa(y),y,.0128))
        k=0
        for i in range(13):
            for sd in(-.072,.072):
                y=-.95+i*.155;E_=car(CC[(i*3+(sd>0)*4)%9]);E_.scale=(.030,)*3;sl=.418*math.cos(y*1.9+.4);rz=-math.atan(sl);t0=6+k*3.4;k+=1;p=(pa(y)+sd,y,.0125)
                key(E_,0,(p[0]+.03,p[1]-.05,.9),(0,0,rz+.3));key(E_,t0,(p[0]+.03,p[1]-.05,.9),(0,0,rz+.3));key(E_,t0+9,(p[0],p[1],.0125),(0,0,rz))
        pc=mat('pc',(.85,.55,.05),.5);o=cyl('pn',.006,.24,pc,(.62,-.55,.012),(0,math.pi/2,0),seg=6);o.rotation_euler=(0,math.pi/2,.7)
        for i in range(9):text('X' if i%2 else 'O',.05,mat('ik',(.02,.05,.3),.7),(R.choice((-1,1))*R.uniform(.45,.85),-1.1+i*.25,.0045),(0,0,R.uniform(-.3,.3)),ext=.0003)
        world('bush_restaurant',.35,1.2);area((-.9,-.6,1.3),(0,0,0),22,.5,(1,.85,.62));area((1.0,.8,1.1),(0,0,0),12,.5,(.6,.78,1));c=cam(45,3.2,1.05)
        for f in range(0,N+1,5):u=f/N;look(c,(-.45+.55*u,-1.55+.35*u,.62-.1*u),(0,-.25+.35*u,.0),0,f)
    else:
        con=tex('hangar_concrete_floor',.3,(.8,.77,.72),.85);wl=mat('wl',(.85,.85,.82),.7);yl=mat('yl',(.8,.5,.04),.7);pa=lambda y:16*math.sin(y*.012)+.0;W2=5.6;ys=[-60+i*3 for i in range(120)];V=[];Z=lambda y:14+5*math.exp(-((y-90)/90)**2)
        for y in ys:x=pa(y);z=Z(y);V+=[(x-W2-.5,y,z+1.0),(x-W2-.15,y,z+1.0),(x-W2,y,z),(x+W2,y,z),(x+W2+.15,y,z+1.0),(x+W2+.5,y,z+1.0),(x+W2+.5,y,z-1.2),(x-W2-.5,y,z-1.2)]
        mesh('rp',V,[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(len(ys)-1) for j in range(8)],con)
        for y in range(-58,290,6):
            sl=.192*math.cos(y*.012);o=box('ln',.14,2.6,.01,wl,(pa(y),y,Z(y)+.012));o.rotation_euler=(0,0,-math.atan(sl))
        for y in range(-50,290,34):box('pi',2.2,2.2,Z(y)-1,con,(pa(y),y,(Z(y)-1)/2),.1)
        gd=mat('gd',(.07,.075,.045),.95,bump=.4,bs=.05);mesh('gd',[(-6000,-6000,0),(6000,-6000,0),(6000,6000,0),(-6000,6000,0)],[(0,1,2,3)],gd);rd=mat('r2',(.16,.16,.17),.85)
        for k,(x,w) in enumerate(((60,16),(84,16),(-95,14))):o=mesh('hw',[(-w/2,-900,.1),(w/2,-900,.1),(w/2,2500,.1),(-w/2,2500,.1)],[(0,1,2,3)],rd);o.location=(x,0,0)
        # 城市：遠處高樓與近處矮房
        bm=[mat('b%d'%i,c_,.7) for i,c_ in enumerate([(.12,.14,.17),(.24,.20,.16),(.09,.11,.14),(.26,.17,.12)])]
        for i in range(520):
            x,y=R.uniform(-700,700),R.uniform(60,1500)
            if abs(x-pa(min(y,290)))<45 or 40<x<110 or -110<x<-80:continue
            box('h',R.uniform(10,26),R.uniform(10,26),R.uniform(4,11),R.choice(bm),(x,y,4))
        for i in range(70):x,y=R.gauss(60,90),R.gauss(1750,90);h_=R.uniform(60,140)+150*math.exp(-((x-60)/70)**2)*R.random();box('tw',R.uniform(22,40),R.uniform(22,40),h_,R.choice(bm),(x,y,h_/2))
        cars=[]
        for i in range(34):
            for sd in(-2.9,2.9):
                y=-44+i*6.4+R.uniform(-.5,.5)+(2.6 if sd>0 else 0);sl=.192*math.cos(y*.012);rz=-math.atan(sl);dz=(Z(y+1)-Z(y-1))/2;E_=car(CC[0 if S=='under' and sd<0 and i%2 else 1 if S=='under' and sd<0 else R.randrange(9)]);E_.location=(pa(y)+sd*math.cos(rz),y,Z(y));E_.rotation_euler=(math.atan(dz),0,rz);cars.append(E_)
        world('kloofendal_48d_partly_cloudy_puresky',.6,2.4);su=bpy.data.lights.new('su','SUN');su.energy=3;su.color=(1,.86,.66);su.angle=.01;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(.55,.35,.2)
        if S=='ramp':
            c=cam(26);c.data.clip_end=9000
            for f in range(0,N+1,3):u=ss(f/N);y=-22+46*u;look(c,(pa(y)+7.5-5*u,y,Z(y)+2.6+8.5*u),(pa(y+34),y+34,Z(y+34)+1.5-1.0*u),0,f)
        else:
            # 躺在車子底下往外看：地面、輪子、走來走去的腿
            y0=18;bx=pa(y0)+2.9;zz=Z(y0);sh=mat('sh',(.6,.04,.03),.5);lg=[]
            for i in range(0):
                E_=empty('L');c1=CC[(i*2)%9];tm_=mat('tl',c1,.8);sk=mat('sk',R.choice([(.55,.34,.22),(.30,.17,.10),(.70,.48,.35)]),.55)
                for sd in(-1,1):
                    G=empty('l',par=E_);cyl('lg',.062,.5,tm_ if i%3 else sk,(sd*.11,0,.40),seg=16,par=G);box('sh',.10,.27,.10,mat('s2',R.choice([(.8,.8,.78),(.5,.03,.03),(.03,.03,.04),(.75,.5,.05)]),.5),(sd*.11,.05,.06),.03,G)
                    for f in range(0,N+1,2):p=math.sin(f*.33+i*1.3+(0 if sd>0 else math.pi));key(G,f,(0,.10*p,max(0,p)*.16),(-.45*max(0,p),0,0))
                x0=bx-1.9-R.uniform(.2,3.6);y_=y0+R.uniform(-3.4,4.2);E_.location=(x0,y_,Z(y_)+.01);d_=R.choice((-1,1))*R.uniform(.3,.9)
                for f in(0,N):key(E_,f,(x0+.5*math.sin(f+i),y_+d_*(f/N-.5)*2.2,Z(y_)+.01),(0,0,R.uniform(-1,1)+(0 if d_>0 else math.pi)))
            c=cam(20,3,2.2);c.data.clip_start=.02
            for f in(0,N):u=f/N;look(c,(bx+.45,y0-.55+.3*u,zz+.13),(bx-3.2,y0+.4+.2*u,zz+.34),.03,f)
            area((bx+.3,y0+.2,zz+.33),(bx-2,y0,zz),14,1.0,(1,.9,.8))
if S in('vball','cal'):
    if S=='vball':
        N=130;sd=mat('sd',(.36,.25,.14),.95,bump=.8,bs=30);wt=mat('wt',(.01,.12,.17),.05,bump=.3,bs=3);wl=mat('vw',(.80,.77,.68),.55,bump=.25,bs=160);sm=mat('sm',(.25,.22,.17),.8)
        V=[];F=[];n=120;rr_=random.Random(8)
        from mathutils import noise
        for i in range(n+1):
            for j in range(n+1):x=-5+10*i/n;y=-3+9*j/n;V.append((x,y,.05*noise.noise((x*.9,y*.9,0))+.018*noise.noise((x*5,y*5,1))-.10*max(0,y-1.2)))
        for i in range(n):
            for j in range(n):q=i*(n+1)+j;F.append((q,q+n+1,q+n+2,q+1))
        mesh('sand',V,F,sd,smooth=True);me,zf=waves(-40,40,1.6,70,160,170,wt,.5,[(9,.22,-1.57,.8),(4.2,.09,-1.2,.9),(2.1,.04,-1.9,1),(1.1,.018,-1.0,1)]);me.location=(0,0,-.22)
        for f in range(0,N+1,4):key(me,f,(0,-.5+.55*math.sin(f*.045),-.21+.05*math.sin(f*.045)))
        BL=empty('BL');lathe('vb',[(.105*math.sin(i*math.pi/48),-.105*math.cos(i*math.pi/48)) for i in range(49)],wl,96,par=BL)
        # 排球的縫線：六個面，每面三條（一般排球，不畫臉）
        def arc(ax,off,rot):
            pts=[];r_=.1056;c_=math.sqrt(r_*r_-off*off)
            for k in range(33):t=-math.pi/4+k*math.pi/2/32;p=Vector((off,c_*math.sin(t),c_*math.cos(t)));pts.append(rot@p)
            for a,b in zip(pts,pts[1:]):o=cyl('sm',.0011,(b-a).length*1.15,sm,(a+b)/2,seg=6,par=BL);o.rotation_mode='QUATERNION';o.rotation_quaternion=(b-a).to_track_quat('Z','Y')
        for rot in(Matrix.Identity(3),Matrix.Rotation(math.pi,3,'X'),Matrix.Rotation(math.pi/2,3,'Y')@Matrix.Rotation(math.pi/2,3,'Z'),Matrix.Rotation(-math.pi/2,3,'Y')@Matrix.Rotation(math.pi/2,3,'Z'),Matrix.Rotation(math.pi/2,3,'X')@Matrix.Rotation(math.pi/2,3,'Z'),Matrix.Rotation(-math.pi/2,3,'X')@Matrix.Rotation(math.pi/2,3,'Z')):
            for off in(-.0725,-.026,.026,.0725):arc(0,off,rot)
        for f in range(0,N+1,3):u=f/N;key(BL,f,(.0+.05*u,.1-.06*u,.095),(.3+.55*u,.35,.25+.1*u))
        for i in range(26):k=R.uniform(.01,.04);o=lathe('pb',[(0,-k*.5),(k,-k*.1),(k*.8,k*.4),(0,k*.55)],mat('pb',(R.uniform(.2,.5),R.uniform(.18,.4),R.uniform(.12,.3)),.7),10,(R.uniform(-1.6,1.6),R.uniform(-.7,1.0),.03))
        world('belfast_sunset',.5,4.44);su=bpy.data.lights.new('su','SUN');su.energy=2.4;su.color=(1,.60,.30);su.angle=.02;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(-1.2,0,.6);area((-.7,-.9,.9),(0,.1,.1),5,.5,(.75,.85,1));c=cam(42,3.2,1.2)
        for f in(0,N):u=f/N;look(c,(-.35+.25*u,-1.1+.12*u,.26),(.02,.3,.13),0,f)
    else:
        N=130;pw=mat('pw',(.85,.83,.77),.8);rd=mat('rd',(.60,.03,.02),.6);ik=mat('ik',(.04,.04,.05),.7);wl=mat('wl',(.33,.30,.26),.9,bump=.2,bs=8);mesh('w',[(-4,0,-3),(4,0,-3),(4,0,3),(-4,0,3)],[(0,1,2,3)],wl)
        for m_ in range(12):
            # 每個月一張，翻上去掀走
            H_=empty('M');H_.location=(0,-.05-.0016*(12-m_),.62);p=mesh('p',[(-.55,0,-1.25),(.55,0,-1.25),(.55,0,0),(-.55,0,0)],[(0,1,2,3)],pw);p.parent=H_;text(str(m_+1),.34,rd,(0,-.0012,-.27),(math.pi/2,0,0),H_,.0002)
            for d_ in range(30):x=-.42+(d_%7)*.14;z=-.56-(d_//7)*.13;text(str(d_+1),.062,ik,(x,-.0012,z),(math.pi/2,0,0),H_,.0002)
            t0=8+m_*9.2
            if m_<11:
                for f in range(0,N+1,2):w=ss((f-t0)/15);key(H_,f,(0,-.05-.0016*(12-m_)-.25*w,.62+1.9*w*w),(-2.5*w,.35*w*(1 if m_%2 else -1),0))
        box('bar',1.16,.07,.05,mat('br',(.25,.12,.05),.5),(0,-.06,.64),.01);cyl('nl',.012,.05,mat('nl',(.5,.5,.5),.3,1),(0,-.02,.80),(math.pi/2,0,0))
        area((-1.6,-2.2,1.6),(0,0,0),70,.8,(1,.84,.62));area((1.8,-1.6,.6),(0,0,0),22,.6,(.6,.78,1));world(None,.1,c=(.3,.3,.35));c=cam(45,4,2.5)
        for f in(0,N):u=f/N;look(c,(-.5+.6*u,-2.6+.25*u,.12),(0,0,.0),0,f)
if S in('col','arena','cut'):
    N=130;stn=tex('large_grey_tiles',.16,(1.15,.98,.76),.85);sn=mat('sn',(.52,.40,.25),.95,bump=.6,bs=1.2);ply=tex('dark_wooden_planks',.5,(1.7,1.4,1.0),.8);sf=mat('sf',(.50,.38,.20),.6,.2);cg=mat('cg',(.05,.35,.9),.4,em=(.03,.25,1),e=.35)
    A_,B_=47,38;el=lambda t,k=1:(A_*k*math.cos(t),B_*k*math.sin(t))
    mesh('ar',[(0,0,0)]+[(*el(i*2*math.pi/96,.80),0) for i in range(96)],[(0,1+i,1+(i+1)%96) for i in range(96)],sn);gd=mat('gd',(.27,.20,.12),.95,bump=.5,bs=.12);mesh('gd',[(-4000,-4000,-.06),(4000,-4000,-.06),(4000,4000,-.06),(-4000,4000,-.06)],[(0,1,2,3)],gd)
    def tier(nb,a0,a1,z0,H,k0,k1,M,par,col_=None,step=0):
        out=[]
        for i in range(nb):
            t=a0+(a1-a0)*(i+.5)/nb;dt=(a1-a0)/nb;x,y=el(t,k1);nrm=math.atan2(y*A_*A_,x*B_*B_);wd_=math.dist(el(t-dt/2,k1),el(t+dt/2,k1))
            E_=empty('b',par=par);E_.location=(x,y,z0);E_.rotation_euler=(0,0,nrm-math.pi/2);pw=.24*wd_
            for sg_ in(-1,1):box('pi',pw,2.6,H,M,(sg_*(wd_/2-pw/2),-1.3,H/2),.06,E_)
            r_=wd_/2-pw;zc=H*.60
            V=[];F=[];n=10
            for q in range(n+1):a_=math.pi*q/n;V+=[(-r_*math.cos(a_),0,zc+r_*math.sin(a_)),(-r_*math.cos(a_),0,H),(-r_*math.cos(a_),-2.6,zc+r_*math.sin(a_)),(-r_*math.cos(a_),-2.6,H)]
            for q in range(n):b=q*4;F+=[(b,b+4,b+5,b+1),(b+2,b+3,b+7,b+6),(b,b+2,b+6,b+4)]
            mesh('ac',V,F,M).parent=E_;box('co',wd_*1.03,3.0,.55,M,(0,-1.25,H+.15),.08,E_);cyl('cl',.34,H*.92,M,(-wd_/2,.12,H*.46),seg=14,par=E_);out.append(E_)
        return out
    def seats(a0,a1,nb,M,par,rows=13,k0=.80,k1=.965,zt=13.5,zb=3.2):
        V=[];F=[]
        for i in range(nb+1):
            t=a0+(a1-a0)*i/nb;x,y=el(t,k0);V+=[(x,y,0),(x,y,zb)]
            for r_ in range(rows):k=k0+(k1-k0)*(r_+1)/rows;z=zb+(zt-zb)*(r_+1)/rows;x0,y0=el(t,k0+(k1-k0)*r_/rows);V+=[(x0,y0,z),(*el(t,k),z)]
        m=2+2*rows
        for i in range(nb):
            for j in range(m-1):q=i*m+j;F.append((q,q+1,q+m+1,q+m))
        mesh('se',V,F,M).parent=par
    a0,a1=math.radians(35),math.radians(155);RL=empty('RL');tier(14,a0,a1,0,15.2,.8,1.0,stn,RL);seats(a0,a1,60,stn,RL)
    # 背後的鷹架：只有蓋好的那一段才有
    for i in range(15):
        t=a0+(a1-a0)*i/14;x,y=el(t,1.02);nrm=math.atan2(y*A_*A_,x*B_*B_)
        for k in(1.1,1.14):X,Y=el(t,k);cyl('sc',.07,15,sf,(X,Y,7.5),seg=6)
        X,Y=el(t,1.12);o=box('sd',.1,4,.1,sf,(X,Y,5));o=box('sd',.1,4,.1,sf,(X,Y,10))
    if S=='col':
        G1=[];CGm=[]
        G=empty('CG')
        # 電腦加上去的部分：先藍色，之後換成石頭
        b0,b1=a1,a0+2*math.pi
        for M,t0,t1 in((cg,34,86),(stn,86,999)):
            P=empty('P');tier(28,b0,b1,0,15.2,.8,1.0,M,P);seats(b0,b1,90,M,P);z=15.8
            for H in(13.2,12.8):tier(42,0,2*math.pi,z,H,.8,.985,M,P);z+=H+.6
            V=[];F=[];n=120
            for i in range(n+1):t=i*2*math.pi/n;V+=[(*el(t,.965),z),(*el(t,.985),z),(*el(t,.985),z+10.5),(*el(t,.965),z+10.5)]
            for i in range(n):
                for j in range(4):q=i*4;F.append((q+j,q+(j+1)%4,q+4+(j+1)%4,q+4+j))
            mesh('at',V,F,M).parent=P;seats(0,2*math.pi,140,M,P,18,.90,.97,z+8,15.5)
            key(P,0,(0,0,-300));key(P,t0-1,(0,0,-300));key(P,t0,(0,0,0))
            if t1<900:key(P,t1-1,(0,0,0));key(P,t1,(0,0,-300))
            try:
                an=P.animation_data.action;cu=[q for l in an.layers for st_ in l.strips for cb in st_.channelbags for q in cb.fcurves]
                for q in cu:
                    for kp in q.keyframe_points:kp.interpolation='CONSTANT'
            except Exception as e:print('FC',e)
        world('kloofendal_48d_partly_cloudy_puresky',.6,.3);su=bpy.data.lights.new('su','SUN');su.energy=3;su.color=(1,.85,.62);su.angle=.01;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(.85,-.35,.4);c=cam(25);c.data.clip_end=3000
        for f in range(0,N+1,5):u=f/N;an=math.radians(-78+44*u);look(c,((84+30*ss(u*3.2))*math.cos(an),(76+26*ss(u*3.2))*math.sin(an),40+30*ss(u*3.2)),(0,8-4*u,4+6*ss(u*3.2)),0,f)
    elif S=='arena':
        cm=[mat('pc%d'%i,c_,.9) for i,c_ in enumerate([(.42,.30,.18),(.36,.08,.05),(.50,.42,.30),(.10,.14,.20),(.34,.25,.08),(.20,.10,.07)])];sk=mat('sk',(.42,.24,.14),.7);pr=[]
        for M in cm:
            b_=lathe('pp',[(0,0),(.26,0),(.24,.5),(.10,.72),(0,.74)],M,10);h_=lathe('hd',[(.115*math.sin(i*math.pi/8),.86-.14*math.cos(i*math.pi/8)) for i in range(9)],sk,10);pr.append((b_.data,h_.data));b_.hide_render=h_.hide_render=True
        for r_ in range(13):
            for i in range(150):
                if R.random()<.18:continue
                t=a0+(a1-a0)*(i+.5+R.uniform(-.3,.3))/150;k=.80+.165*(r_+.5)/13;x,y=el(t,k);z=3.2+10.3*(r_+1)/13
                for d_ in R.choice(pr):o=link(bpy.data.objects.new('p',d_));o.location=(x,y,z);o.rotation_euler=(0,0,t)
        world('kloofendal_48d_partly_cloudy_puresky',.55,.3);su=bpy.data.lights.new('su','SUN');su.energy=3;su.color=(1,.85,.62);su.angle=.01;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(.85,-.35,.4);c=cam(21)
        for i in range(40):x,y=R.uniform(-60,60),-B_*R.uniform(1.15,1.9);box('cr',R.uniform(1,3),R.uniform(1,3),R.uniform(1,2.4),ply,(x,y,1),.03)
        for x in(-30,-8,16,38):cyl('m',.18,11,sf,(x,-60,5.5),seg=8);box('lt',3,.6,2,sf,(x,-60,11.5),.05)
        for f in range(0,N+1,4):u=ss(f/N);an=math.radians(100-160*u);look(c,(6*math.cos(an),4+6*math.sin(an),1.75),(40*math.cos(an),-4+40*math.sin(an),8.5-3*u),0,f)
    else:
        # 看台近看：紙板人，側面看就是一片
        cd=[mat('c%d'%i,c_,.9) for i,c_ in enumerate([(.30,.19,.10),(.30,.05,.03),(.38,.30,.19),(.07,.11,.19),(.24,.16,.04),(.15,.07,.04)])];br=mat('bk',(.45,.32,.18),.9);sk=[mat('k%d'%i,c_,.8) for i,c_ in enumerate([(.36,.19,.10),(.18,.08,.04),(.46,.27,.16)])]
        for o in list(col.objects):
            if o.name.split('.')[0]!='':o.hide_render=True
        for r_ in range(9):box('st',30,1.1,.5,stn,(0,r_*1.1,.25+r_*.5),.02)
        for r_ in range(9):
            for i in range(34):
                x=-13+i*.78+R.uniform(-.1,.1)+(.39 if r_%2 else 0);y=r_*1.1-.1;z=.5+r_*.5;M=R.choice(cd);h_=R.uniform(.92,1.12);E_=empty('p');E_.location=(x,y,z);E_.rotation_euler=(R.uniform(-.06,.06),0,R.uniform(-.1,.1));V=[(-.24,0,0),(.24,0,0),(.27,0,.55),(.22,0,.78),(.08,0,.84),(-.08,0,.84),(-.22,0,.78),(-.27,0,.55)];V=[(a*h_,b,c_*h_) for a,b,c_ in V];n=len(V)
                mesh('b',V,[tuple(range(n))],M).parent=E_;mesh('bb',[(a,.018,c_) for a,_,c_ in V],[tuple(range(n))[::-1]],br).parent=E_;hd=[(.115*h_*math.cos(t*math.pi/8),0,.98*h_+.14*h_*math.sin(t*math.pi/8)) for t in range(16)];mesh('h',hd,[tuple(range(16))],R.choice(sk)).parent=E_;mesh('hb',[(a,.018,c_) for a,_,c_ in hd],[tuple(range(16))[::-1]],br).parent=E_;hr=[(.125*h_*math.cos(t*math.pi/8),-.002,1.0*h_+.145*h_*math.sin(t*math.pi/8)) for t in range(0,9)];mesh('hr',hr,[tuple(range(9))],mat('ha',R.choice([(.04,.025,.015),(.12,.06,.03),(.3,.28,.26)]),.9)).parent=E_;o=box('sp',.03,.03,.55,br,(0,.16,.26),0,E_);o.rotation_euler=(.55,0,0)
        world('kloofendal_48d_partly_cloudy_puresky',.55,.3);su=bpy.data.lights.new('su','SUN');su.energy=2.6;su.color=(1,.85,.62);su.angle=.01;o=link(bpy.data.objects.new('su',su));o.rotation_euler=(.75,-.45,.2);c=cam(32)
        for f in range(0,N+1,4):u=ss(f/N);an=math.radians(-95+88*u);look(c,(.0+ (7.5-2*u)*math.cos(an),3.2+(8.5-4*u)*math.sin(an),3.6+1.4*u),(0,3.4,2.9),0,f)
s.frame_start=1;s.frame_end=N
if TEST:
    s.render.resolution_percentage=60;import time
    for i,f in enumerate([int(N*x) for x in(.12,.45,.7,.97)]):
        t=time.time();s.frame_set(f);s.render.filepath=B+f'rd/t_{S}_{i}.'+('png' if S=='sink' else 'jpg');bpy.ops.render.render(write_still=True);print('T',S,f,round(time.time()-t,1))
else:
    a,n=int(sys.argv[2]),int(sys.argv[3]);s.frame_start=1+a;s.frame_step=n;C.samples=20
    os.makedirs(B+f'rd/{S}',exist_ok=True);s.render.use_overwrite=False;s.render.use_placeholder=True;s.render.filepath=B+f'rd/{S}/';bpy.ops.render.render(animation=True)
