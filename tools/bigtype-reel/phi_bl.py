"""哲學101 Blender 動畫鏡頭（Cycles，CPU）。python3 phi_bl.py <scene> <outdir> <秒數> <fps> <寬> [單格編號...]
畫面主體放上半部，下半留給大字和字幕。配色 A：黑、米白、暗金。"""
import bpy,sys,math,random,os,time
from mathutils import Vector,noise
sc,out,T,FPS,WD=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);only=[int(x) for x in sys.argv[6:]]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(1,3,5))+(1,)
INK,CRM,GLD,WAL,NAV=[lin(x) for x in('#131110','#EFE2C8','#C9A25E','#4A3526','#1C2A36')]
cl=lambda x,a=0,b=1:max(a,min(b,x));sm=lambda x:(lambda y:y*y*(3-2*y))(cl(x));eo=lambda x:1-(1-cl(x))**3
def mat(n,c,r=.55,m=0,**k):
    M=D.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return M
def obj(me,n='o',loc=(0,0,0),col=S.collection):o=D.objects.new(n,me);o.location=loc;col.objects.link(o);return o
def box(x,y,z,ms,bev=.0,parts=None):
    import bmesh;b=bmesh.new()
    for (cx,cy,cz,sx,sy,sz,mi) in parts or [(0,0,0,x,y,z,0)]:
        r=bmesh.ops.create_cube(b,size=1)
        for v in r['verts']:v.co=Vector((v.co.x*sx+cx,v.co.y*sy+cy,v.co.z*sz+cz))
        for f in {f for v in r['verts'] for f in v.link_faces}:f.material_index=mi
    me=D.meshes.new('b');b.to_mesh(me);[me.materials.append(m) for m in ms];return me
def area(loc,to,sz,e,c=(1,.93,.82)):
    l=D.lights.new('l','AREA');l.size=sz;l.energy=e;l.color=c;o=obj(l,'l',loc);o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
cam=D.cameras.new('c');C=obj(cam,'c');S.camera=C
def look(loc,to):C.location=loc;C.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
S.world=D.worlds.new('w');S.world.use_nodes=True
def world(c,e):n=S.world.node_tree.nodes['Background'];n.inputs[0].default_value=c;n.inputs[1].default_value=e
world(CRM,.05)
def floor(c=INK,r=.35):
    me=box(1,1,1,[mat('fl',c,r)],parts=[(0,0,-.05,60,60,.1,0)]);return obj(me)
def text(s,sz,m,loc,rot=(0,0,0),par=None,ex=.004):
    f=D.curves.new('t','FONT');f.body=s;f.size=sz;f.align_x='CENTER';f.align_y='CENTER';f.extrude=ex;f.materials.append(m)
    f.font=D.fonts.load(os.environ.get('ANTON','/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'));o=obj(f,'t',loc);o.rotation_euler=rot
    if par:o.parent=par
    return o
if sc=='books':        # 600 本書，八年慢慢賣完
    floor();pg=mat('pg',CRM,.8);cv=[mat('c%d'%i,c,.45) for i,c in enumerate((GLD,WAL,lin('#7A6A55'),lin('#2B2622'),lin('#D9CBB0')))]
    ME=[box(1,1,1,[c,pg],parts=[(0,0,.0145,.17,.24,.004,0),(0,0,-.0145,.17,.24,.004,0),(-.083,0,0,.004,.24,.033,0),(.0,0,0,.158,.228,.027,1)]) for c in cv]
    R=random.Random(4);B=[]
    for i in range(5):
        for j in range(4):
            for k in range(30):
                o=obj(R.choice(ME),'bk',((i-2)*.27+R.uniform(-.008,.008),j*.36,.02+k*.0335));o.rotation_euler[2]=R.uniform(-.07,.07)+(math.pi if R.random()<.5 else 0);B.append([o,k,i,j,o.location.copy()])
    # 每疊從上往下賣
    seq=[];h={(i,j):30 for i in range(5) for j in range(4)}
    bias={k:R.uniform(.55,1.5) for k in h}
    while h:
        k=R.choices(list(h),[bias[x]*h[x] for x in h])[0];h[k]-=1;seq.append((k,h[k]))
        if not h[k]:del h[k]
    idx={(k[0],k[1],n):s for s,(k,n) in enumerate(seq)}
    area((-2.2,-2.2,3.2),(0,.4,.5),1.6,120);area((2.6,1.8,2.2),(0,.5,.4),1.2,90,(1,.78,.5));area((0,-3,1),(0,.5,.5),2,10)
    cam.lens=50;cam.shift_y=-.24
    def upd(t):
        n=600*(.02+.95*sm((t-.1)/(T*.93)))
        for o,k,i,j,l in B:
            a=cl((n-idx[(i,j,k)])/22);o.location=l+Vector((0,0,.32*a*a));s=1-sm((a-.35)/.65);o.scale=(max(s,.0001),)*3;o.hide_render=a>=1
        q=t/T;look((-1.15+.5*q,-3.55+.25*q,2.0-.12*q),(0,.45,.42))
elif sc=='iceberg':    # 水面上一小塊，下面一大塊
    import bmesh
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=6,radius=1)
    for v in b.verts:
        p=v.co.copy();n=p.normalized();q=n*1.5
        r=1+.42*noise.noise(q*1.1+Vector((3,1,7)))+.2*noise.noise(q*2.6)+.07*noise.noise(q*6)
        c=noise.cell(q*2.3)*.10+noise.cell(q*4.7)*.05;r+=c
        z=n.z;w=1.25*(1-.35*max(0,z)) ;v.co=Vector((n.x*r*w*(1-.55*max(0,z)),n.y*r*w*.85*(1-.5*max(0,z)),(z*r*(1.05 if z>0 else 2.35))-.42))
    me=D.meshes.new('ice');b.to_mesh(me);ice=obj(me,'ice');mo=ice.modifiers.new('d','DECIMATE');mo.ratio=.035
    M=D.materials.new('ice');M.use_nodes=True;nt=M.node_tree;bs=nt.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=.38
    g=nt.nodes.new('ShaderNodeNewGeometry');x=nt.nodes.new('ShaderNodeSeparateXYZ');r=nt.nodes.new('ShaderNodeMapRange');cr=nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(g.outputs['Position'],x.inputs[0]);nt.links.new(x.outputs['Z'],r.inputs['Value']);r.inputs['From Min'].default_value=-3.2;r.inputs['From Max'].default_value=.8;nt.links.new(r.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],bs.inputs['Base Color'])
    e=cr.color_ramp.elements;e[0].position=0;e[0].color=lin('#3E5563');e[1].position=1;e[1].color=lin('#FBF6EA')
    for p,c in((.45,'#6E8896'),(.79,'#9FB4BD'),(.803,'#F6EFE0')):z=e.new(p);z.color=lin(c)
    me.materials.append(M)
    # 顯露深度：水下從暗到亮往下掃
    rv=nt.nodes.new('ShaderNodeMapRange');rv.interpolation_type='SMOOTHSTEP';nt.links.new(x.outputs['Z'],rv.inputs['Value']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA'
    nt.links.new(rv.outputs[0],mx.inputs['Factor']);mx.inputs['A'].default_value=(.0012,.0016,.002,1);nt.links.new(cr.outputs[0],mx.inputs['B']);nt.links.new(mx.outputs['Result'],bs.inputs['Base Color'])
    sp=nt.nodes.new('ShaderNodeMath');sp.operation='MULTIPLY';sp.inputs[1].default_value=.35;nt.links.new(rv.outputs[0],sp.inputs[0]);nt.links.new(sp.outputs[0],bs.inputs['Specular IOR Level'])
    # 水面只鋪在冰山後方到前緣，像水族箱剖面
    b=bmesh.new();bmesh.ops.create_grid(b,x_segments=150,y_segments=90,size=1)
    for v in b.verts:v.co=Vector((v.co.x*13,(v.co.y+1)*4.4-1.25,0))
    wm=D.meshes.new('w');b.to_mesh(wm);W_=obj(wm,'w')
    base=[v.co.copy() for v in wm.vertices];m=mat('wa',lin('#7F98A3'),.06,0,Alpha=.5);wm.materials.append(m);[setattr(p,'use_smooth',True) for p in wm.polygons]
    bm_=D.materials.new('bg');bm_.use_nodes=True;t2=bm_.node_tree;t2.nodes.clear();ou=t2.nodes.new('ShaderNodeOutputMaterial');em=t2.nodes.new('ShaderNodeEmission');g2=t2.nodes.new('ShaderNodeNewGeometry');x2=t2.nodes.new('ShaderNodeSeparateXYZ');m2=t2.nodes.new('ShaderNodeMapRange');c2=t2.nodes.new('ShaderNodeValToRGB')
    t2.links.new(g2.outputs['Position'],x2.inputs[0]);t2.links.new(x2.outputs['Z'],m2.inputs['Value']);m2.inputs['From Min'].default_value=-6;m2.inputs['From Max'].default_value=4;t2.links.new(m2.outputs[0],c2.inputs[0]);t2.links.new(c2.outputs[0],em.inputs[0]);t2.links.new(em.outputs[0],ou.inputs[0]);em.inputs[1].default_value=.8
    e=c2.color_ramp.elements;e[0].position=0;e[0].color=lin('#0E1012');e[1].position=1;e[1].color=lin('#1A1613')
    for p,c in((.35,'#16222A'),(.585,'#2C434F'),(.605,'#6B5C48'),(.75,'#2E2720')):z=e.new(p);z.color=lin(c)
    obj(box(1,1,1,[bm_],parts=[(0,8.5,0,60,.1,40,0)]))
    world(lin('#5A5550'),.25);area((-4,-4,5),(0,0,.2),2.5,520);area((4,-2,-.5),(0,0,-1.6),2.5,330,(1,.80,.52));area((-5,-4,-1.5),(0,0,-1.8),3,260,(.78,.88,1))
    cam.lens=46;cam.shift_y=-.19
    def upd(t):
        for v,p in zip(wm.vertices,base):v.co.z=.028*math.sin(p.x*2.3+t*1.8)+.02*math.sin(p.y*3.1-t*1.5+p.x)+.012*math.sin(p.x*6-t*2.5)
        q=sm((t-.45)/(T*.62));ice.rotation_euler=(0,.02*math.sin(t*1.1),.5+.10*t);ice.location.z=.03*math.sin(t*1.4)
        d=.05-4.1*q;rv.inputs['From Min'].default_value=d-.45;rv.inputs['From Max'].default_value=d+.02
        zc=.22-1.62*q;look((0,-6.6-3.6*q,zc),(0,0,zc))
elif sc=='book':       # 《夢的解析》，封面打開
    floor(lin('#1B1714'),.3);pg=mat('pg',lin('#E9DCC0'),.85);cv=mat('cv',lin('#3B2A20'),.5);gd=mat('gd',GLD,.28,1);ik=mat('ik',INK,.7)
    w,h,d=1.5,2.2,.34
    bod=obj(box(1,1,1,[pg,cv],parts=[(0,0,d/2,w-.05,h-.08,d-.05,0),(0,0,.012,w,h,.024,1),(-w/2,0,d/2,.03,h,d,1)]))
    ln=mat('ln',lin('#CDBD9C'),.9)
    for k in range(16):obj(box(1,1,1,[ln],parts=[(.0,0,.03+k*(d-.06)/16,w-.046,h-.076,.004,0)]))
    tp=[text('DIE',.10,ik,(0,.72,d-.022),ex=.0005),text('TRAUMDEUTUNG',.19,ik,(0,.5,d-.022),ex=.0005),text('VON DR. SIGM. FREUD',.085,ik,(0,.18,d-.022),ex=.0005),text('1900',.17,ik,(0,-.72,d-.022),ex=.0005)]
    H=D.objects.new('H',None);H.location=(-w/2,0,d);S.collection.objects.link(H)
    co=obj(box(1,1,1,[cv,gd],parts=[(w/2,0,.013,w,h,.026,0)]+[(w/2+sx*(w/2-.09),0,.027,.012,h-.18,.004,1) for sx in(-1,1)]+[(w/2,sy*(h/2-.09),.027,w-.18,.012,.004,1) for sy in(-1,1)]));co.parent=H
    for s,z,y in(('TRAUM-',.27,.36),('DEUTUNG',.27,.08),('FREUD',.13,-.62)):text(s,z,gd,(w/2,y,.029),par=H)
    area((-2.4,1.2,3.4),(0,0,0),1.3,150);area((2.6,-2.2,2.0),(0,0,0),1.6,45,(1,.8,.55));area((0,3.4,1.6),(0,0,.2),1.6,80,(1,.82,.58))
    cam.lens=50;cam.shift_y=-.2
    def upd(t):
        q=sm((t-T*.30)/(T*.42));H.rotation_euler=(0,-math.radians(158)*q,0);p=t/T
        look((-.35+.55*p,-3.7+.45*p,4.2-.1*p),(-.18*q+.05,-.05,.1))
else:exec(compile(open(os.path.dirname(os.path.abspath(__file__))+'/phi_bl2.py').read(),'phi_bl2','exec'))
R_=S.render;R_.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=int(os.environ.get('SPP',20));cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=4;cy.transparent_max_bounces=6;cy.caustics_reflective=cy.caustics_refractive=False
R_.use_persistent_data=True;R_.resolution_x=WD;R_.resolution_y=WD*16//9;R_.resolution_percentage=100;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EXP',.35));R_.image_settings.file_format='PNG'
if sc in('cover','couch','salon'):S.view_settings.view_transform='Standard';S.view_settings.look='None';S.view_settings.exposure=0   # 照片原色
if os.environ.get('CH'):a,b=map(int,os.environ['CH'].split('/'));n_=int(round(T*FPS));only=list(range(n_*a//b,n_*(a+1)//b))
os.makedirs(out,exist_ok=True);n=int(round(T*FPS))
for f in only or range(n):
    p=f'{out}/{f:04d}.png'
    if os.path.exists(p) and not only:continue
    a=time.time();upd(f/FPS);bpy.context.view_layer.update();R_.filepath=p;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-a,1),flush=True)
