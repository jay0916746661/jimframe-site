"""百科全書新 Look 樣張：產品攝影棚。apl.py <scale|proton|macro|cubes|emc> <out.png> <W> <H> <spp>"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import random,math
FB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts/InterDisplay-SemiBold.otf')
def P(m): return [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
def setp(m,**k):
    p=P(m)
    for a,v in k.items():
        n=a.replace('_',' ')
        if n in p.inputs: p.inputs[n].default_value=v
    return m
def alu(n='alu',c=(.62,.63,.65),r=.30): return setp(mat(n,c,r,metal=1),Anisotropic=.35)
def softbox(loc,to,size,power,col=(1,1,1),sy=None):
    l=light('AREA',loc,to,power,col,size)
    if sy: l.data.shape='RECTANGLE'; l.data.size=size; l.data.size_y=sy
    return l
def glass(n='gl',ior=1.18,rough=0,film=420,col=(1,1,1)):
    return setp(mat(n,col,rough,trans=1,ior=ior),Thin_Film_Thickness=film,Thin_Film_IOR=1.38,Coat_Weight=1.0)
def bevelbox(sz,loc,m,r=.1,seg=8):
    o=prim('cube',loc,m,scale=(sz[0]/2,sz[1]/2,sz[2]/2)); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); b=o.modifiers.new('b','BEVEL'); b.width=r; b.segments=seg; o.select_set(False); return o
def text(s,size,loc,m,rot=(0,0,0),ext=0,bev=0,font=FB,align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=bpy.data.fonts.load(font); c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=4; c.align_x=align; c.align_y='CENTER'; o=link(bpy.data.objects.new('t',c)); o.location=loc; o.rotation_euler=rot; c.materials.append(m); return o
def tube(pts,r,m):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=2; sp=c.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True
    for q,p in zip(sp.points,pts): q.co=(*p,1)
    o=link(bpy.data.objects.new('c',c)); c.materials.append(m); return o
def cyc(c=(.80,.81,.83)):
    """無縫背景"""
    v=[];f=[];n=40
    prof=[(-30+i*2.2,0) for i in range(16)]; x0=prof[-1][0]; prof+=[(x0+6*math.sin(a),6-6*math.cos(a)) for a in [i*math.pi/2/14 for i in range(1,15)]]+[(x0+6,6+i*3) for i in range(1,9)]
    for y,z in prof: v+=[(-60,y,z),(60,y,z)]
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]; return mesh('cyc',v,f,mat('cyc',c,.55),True)
def proton(c,R,spp=1,kind='dark',seed=4):
    """玻璃質子：外層薄膜玻璃，裡面三顆核心與力線"""
    cx,cy,cz=c; o=sph(c,R,glass(film=460,ior=1.06),128); o.name='shell'
    cols=[(.10,.38,1.0),(.75,.86,1.0),(.05,.80,.62)]; q=[]
    for i in range(3):
        a=i*2.0944+.5; p=(cx+R*.46*math.cos(a),cy+R*.20*math.sin(a*1.7),cz+R*.46*math.sin(a)); q.append(p); sph(p,R*.105,core(f'k{i}',cols[i],(3.2 if kind=='dark' else 1.6)),48).visible_shadow=False; sph(p,R*.185,glass(f'kg{i}',1.12,0,300),64); light('POINT',p,(0,0,0),(26 if kind=='dark' else 9)*R*R,cols[i],R*.1).visible_camera=False
    r=random.Random(seed); fms=[emi(f'fil{z}',(.35+.4*(z==2),.66+.2*(z==2),1),(.35,.9,2.6)[z]*(1 if kind=='dark' else .5)) for z in range(3)]
    for i in range(3):
        A,B=q[i],q[(i+1)%3]
        for k in range(26):
            ph=[r.uniform(0,6.28) for _ in range(6)]; am=R*.21*(k/26+.05); pts=[]
            for j in range(26):
                u=j/25; e=math.sin(math.pi*u); pts.append(tuple(A[d]+(B[d]-A[d])*u+e*am*(math.sin(u*4.2+ph[d])+.32*math.sin(u*9+ph[d+3])) for d in range(3)))
            tube(pts,R*(.0009,.0013,.0021)[k%3],fms[k%3]).visible_shadow=False
    return q
def core(n,col,st):
    """核心：中間亮、邊緣深，看得出是球"""
    m=emi(n,col,1); T=m.node_tree; e=[k for k in T.nodes if k.type=='EMISSION'][0]; lw=T.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.42; r=T.nodes.new('ShaderNodeValToRGB'); q=r.color_ramp.elements
    q[0].position=0; q[0].color=(*[min(1,c*.5+.5) for c in col],1); q[1].position=.85; q[1].color=(*[c*.10 for c in col],1); z=r.color_ramp.elements.new(.32); z.color=(*col,1); T.links.new(lw.outputs['Facing'],r.inputs[0]); T.links.new(r.outputs[0],e.inputs['Color']); e.inputs['Strength'].default_value=st; return m
def scale_(W,H,spp):
    s=reset(W,H,spp); world((.86,.88,.92),.55); cyc()
    softbox((-6,-5,9),(0,0,0),7,1100); softbox((7,-1,6),(0,0,1),5,420,(.92,.96,1)); softbox((0,2,13),(0,0,1),6,500)
    A=alu(); b=bevelbox((4.6,4.6,.34),(0,0,.27),A,.16,12); bevelbox((4.36,4.36,.05),(0,0,.455),setp(mat('gt',(.012,.013,.016),.05),Coat_Weight=1.0),.12,12)
    bevelbox((4.0,4.0,.10),(0,0,.05),mat('ft',(.03,.03,.035),.6),.1)
    text('99%',.62,(0,-1.62,.484),emi('d',(.85,.95,1),3.2)); proton((0,.35,1.86),1.36,kind='light')
    cam((-3.6,-12.2,5.3) if H>W else (-3.4,-11.5,4.2),(0,0,1.45) if H>W else (1.0,0,1.2),44 if H>W else 50,2.8,(0,-.6,1.4)); return s
def proton_(W,H,spp,macro=False):
    s=reset(W,H,spp); world((.010,.013,.018),1)
    prim('plane',(0,0,-2.1),mat('fl',(.010,.011,.013),.09),size=80,smooth=False)
    proton((0,0,0),1.75)
    softbox((-5.5,1.6,2.4),(0,0,0),.5,300,(.80,.90,1),6); softbox((5.6,1.2,1.6),(0,0,0),.4,240,(1,1,1),6); softbox((0,3.5,6),(0,0,0),5,150,(.75,.87,1),1.0); softbox((0,9,-1),(0,6,4),9,14,(.25,.45,.75),9).visible_camera=False
    prim('plane',(0,13,4),mat('bk',(.03,.045,.07),.6),size=60,rot=(math.pi/2,0,0),smooth=False)
    if macro: cam((-1.5,-3.0,.9),(.32,.1,-.05),50,1.1,(-.35,-.1,.5))
    else: cam((0,-10.6,.55),(0,0,-.10) if H>W else (-1.7,0,-.05),58 if H>W else 56,2.8,(0,-1.0,0))
    return s
def cubes_(W,H,spp):
    s=reset(W,H,spp); world((.86,.88,.92),.42); cyc((.72,.74,.77))
    softbox((-7,-3,10),(0,0,0),6,1000); softbox((8,3,5),(0,0,0),5,600,(.9,.95,1)); g=setp(mat('cg',(.96,.98,1.0),.16,trans=1,ior=1.22),Thin_Film_Thickness=380,Thin_Film_IOR=1.36); ti=alu('ti',(.055,.057,.062),.26); r=random.Random(1)
    for i in range(10):
        for j in range(10):
            last=(i,j)==(6,2); o=bevelbox((.80,.80,.80),((i-4.5)*.94,(j-4.5)*.94,.42),ti if last else g,.10,6)
    cam((-5.5,-15.5,12.5) if H>W else (-6,-13,8.6),(0,.2,.2),37 if H>W else 46,4,(.9,-2.2,.6)); return s
def emc_(W,H,spp):
    s=reset(W,H,spp); world((.012,.014,.018),1); prim('plane',(0,0,-1.05),mat('fl',(.008,.009,.010),.12),size=80,smooth=False)
    m=alu('ts',(.80,.81,.83),.27); g=2.05 if W>H else .98
    text('E',g,(-1.95*g/1.42,0,0),m,(math.pi/2,0,0),.16,.022); text('=',g*.9,(-.98*g/1.42,0,0),m,(math.pi/2,0,0),.16,.022); text('mc',g,(.42*g/1.42,0,0),m,(math.pi/2,0,0),.16,.022); text('2',g*.52,(1.66*g/1.42,0,.40*g/1.42),m,(math.pi/2,0,0),.16,.018)
    softbox((-3.5,-8,3.5),(0,0,0),3.2,520,(.86,.93,1),6); softbox((5.5,-3,2.0),(0,0,0),1.2,420,(1,1,1),6); softbox((0,1,6),(0,0,0),6,260,(.9,.95,1),1.2); softbox((0,8,0),(0,12,3),10,160,(.20,.38,.62),3); prim('plane',(0,14,4),mat('bk',(.03,.045,.07),.6),size=60,rot=(math.pi/2,0,0),smooth=False)
    cam((-1.6,-10.5,.45),(-.02,0,-.02),50 if W>H else 62,3,(-.3,0,0)); return s
def box_(W,H,spp):
    """很輕的玻璃盒，裡面關著停不下來的風暴（黑棚）"""
    s=reset(W,H,spp); world((.010,.013,.018),1); prim('plane',(0,0,0),mat('fl',(.010,.011,.013),.12),size=80,smooth=False); prim('plane',(0,16,8),mat('bk',(.03,.045,.07),.6),size=70,rot=(math.pi/2,0,0),smooth=False)
    softbox((-6,1.5,5),(0,0,1.6),.6,420,(.80,.90,1),7); softbox((6,1.0,4),(0,0,1.6),.5,320,(1,1,1),7); softbox((0,3,8),(0,0,1),5,260,(.75,.87,1),1.2); softbox((-2,-8,6),(0,0,.5),2.5,120,(.9,.95,1)).visible_glossy=False
    bevelbox((4.6,4.6,.34),(0,0,.27),alu(),.16,12); bevelbox((4.36,4.36,.05),(0,0,.455),setp(mat('gt',(.012,.013,.016),.05),Coat_Weight=1.0),.12,12); bevelbox((4.0,4.0,.10),(0,0,.05),mat('ft',(.03,.03,.035),.6),.1)
    bevelbox((2.7,2.7,2.7),(0,.25,1.86),glass('bx',1.06,0,420),.14,10); d=text('99%',.62,(0,-1.62,.484),emi('d',(.85,.95,1),3.2)); d.name='disp'
    r=random.Random(11); ms=[emi(f's{i}',c,e) for i,(c,e) in enumerate([((.30,.62,1),.55),((.45,.78,1),1.1),((.85,.95,1),2.6),((.12,.90,.70),1.4)])]
    for g in range(3):
        for k in range(17):
            ph=[r.uniform(0,6.28) for _ in range(6)]; f=[r.uniform(.8,1.9) for _ in range(3)]; R=r.uniform(.30,1.10); pts=[]
            for j in range(44):
                u=j/43*6.0; pts.append(tuple(R*(.80*math.sin(u*f[q]+ph[q])+.18*math.sin(u*f[q]*2.1+ph[q+3])) for q in range(3)))
            o=tube(pts,(.0022,.0034,.0055,.004)[k%4],ms[k%4]); o.name=f'st{g}_{k}'; o.visible_shadow=False
    light('POINT',(0,.25,1.86),(0,0,0),45,(.55,.80,1),.5).visible_camera=False
    cam((-3.6,-12.2,5.3) if H>W else (-3.4,-11.5,4.2),(0,0,1.45) if H>W else (1.0,0,1.2),45 if H>W else 50,2.8,(0,-.8,1.6)); return s
def look(o,to): o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
def anim(sc,W,H,spp,T):
    """回傳 upd(t)。sc：a1 秤 a2 質子 a3 方塊 a4 特寫 a5 金屬字 a6 盒 a7 孤單一顆"""
    V=H>W; ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); ou=lambda x:1-(1-min(1,max(0,x)))**4
    if sc in('a1','a2','a4','a7','a8'):
        s=scale_(W,H,spp) if sc=='a1' else proton_(W,H,spp,sc in('a4','a8')); c=s.camera; D=c.data.dof; C0=Vector((0,.35,1.86)) if sc=='a1' else Vector((0,0,0))
        inn=[o for o in bpy.data.objects if o.name.startswith(('Sphere','c','Point','UV','Light','Curve')) or o.type=='CURVE' or (o.type=='LIGHT' and o.data.type=='POINT') or (o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('k0','k1','k2','kg')))]
        inn=[o for o in inn if o.name!='shell' and (o.type=='CURVE' or (o.type=='LIGHT' and o.data.type=='POINT') or (o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('k')))]
        e=link(bpy.data.objects.new('spin',None)); e.location=C0; bpy.context.view_layer.update()
        for o in inn: o.parent=e; o.matrix_parent_inverse=e.matrix_world.inverted()
        sh=bpy.data.objects['shell']; sh0=sh.location.copy(); tx=[o for o in bpy.data.objects if o.type=='FONT']; lens=c.data.lens
        def upd(t):
            u=t/T; q=ez(u)*.4+u*.6
            if sc=='a1':
                e.rotation_euler=(.10*math.sin(t*1.1),0,t*.75); dz=1.5*(1-ou(t/.95)) ; b=.05*math.exp(-3.2*max(0,t-.7))*math.sin(max(0,t-.7)*13); sh.location=sh0+Vector((0,0,dz+b)); e.location=C0+Vector((0,0,dz+b)); n=round(99*ou((t-.55)/1.5))
                for o in tx: o.data.body=f'{n}%'
                a=-.30+.20*q; r=13.1-1.5*q; to=(0,0,1.45) if V else (1.0,0,1.2); c.location=(r*math.sin(a),-r*math.cos(a),(5.5 if V else 4.4)-.9*q); look(c,to); D.focus_distance=(Vector((0,-.6,1.4))-c.location).length
            elif sc=='a2':
                e.rotation_euler=(.18*math.sin(t*.9),.12*math.sin(t*1.3),t*.10); e.rotation_euler.y+=t*.42; a=-.34+.44*q; r=11.8-1.7*q; c.location=(r*math.sin(a),-r*math.cos(a),.9-.5*q); look(c,(0,0,-.10) if V else (-1.7,0,-.05)); D.focus_distance=r-1.0
            elif sc=='a4':
                e.rotation_euler=(.35*math.sin(t*2.3),t*2.1,.30*math.sin(t*1.9)); k=1+.05*math.sin(t*7.1); e.scale=(k,)*3; a=-.46+.55*q; r=3.5-.35*q; c.location=(r*math.sin(a),-r*math.cos(a),.9-.5*q); look(c,(.10,.1,-.05)); D.focus_distance=r-.35
            elif sc=='a8':
                e.rotation_euler=(.20*math.sin(t*1.7),1.1+t*1.5,.16*math.sin(t*1.3)); r=3.2+7.2*ez(u)**1.1; a=.10-.40*q; c.location=(r*math.sin(a),-r*math.cos(a),.4); look(c,(0,0,-.05) if V else (-1.7*ez(u),0,-.05)); D.focus_distance=max(1.5,r-.8)
            else:
                e.rotation_euler=(0,t*.25,0); r=12.5+7.5*ez(u); c.location=(0,-r,.55+.6*u); look(c,(0,0,-.10) if V else (-2.6,0,-.05)); D.focus_distance=r-1
        return s,upd
    if sc=='a3':
        s=cubes_(W,H,spp); c=s.camera; bs=[o for o in bpy.data.objects if o.type=='MESH' and o.modifiers.get('b')]; p0=[o.location.copy() for o in bs]; dk=[o.data.materials[0].name.startswith('ti') for o in bs]; g=bpy.data.materials['cg']; p=P(g); p.inputs['Emission Color'].default_value=(.45,.74,1,1)
        def upd(t):
            u=t/T; q=ez(u)*.4+u*.6; w=2.55
            for o,l,d in zip(bs,p0,dk):
                dd=math.hypot(l.x+4,l.y+4)*.045; f=ou((t-dd*.9)/.6); z=(1-f)*2.6
                if d: z+=.62*ez((t-1.1)/.5)*(1-ez((t-w)/.5))
                else: z+=.16*math.exp(-((t-w-dd*1.3)/.16)**2)
                o.location=l+Vector((0,0,z)); o.scale=(max(.001,min(1,f*1.4)),)*3
            p.inputs['Emission Strength'].default_value=.05+.50*ez((t-w)/.7); a=-.42+.30*q; r=19.5-1.6*q; h=12.8-.8*q
            if not V: r*=.80; h*=.74
            c.location=(r*.86*math.sin(a),-r*.86*math.cos(a),h); look(c,(0,.2,.2) if V else (-3.0,.2,.2)); c.data.dof.focus_distance=(Vector((.9,-2.2,.6))-c.location).length
        return s,upd
    if sc=='a5':
        s=emc_(W,H,spp); c=s.camera; L=[o for o in bpy.data.objects if o.type=='LIGHT']; k=softbox((-7,-6,2.2),(0,0,0),.5,0,(.9,.96,1),5); base=[l.data.energy for l in L]
        def upd(t):
            u=t/T; q=ez(u)*.4+u*.6; f=ez(t/1.1)
            for l,b in zip(L,base): l.data.energy=b*(.12+.88*f)
            x=-9+18*min(1,t/2.6); k.location=(x,-6.5,2.2); look(k,(x*.35,0,0)); k.data.energy=900*math.sin(math.pi*min(1,t/2.6)); a=-.22+.26*q; r=10.9-1.1*q; c.location=(r*math.sin(a),-r*math.cos(a),.45+.25*(1-q)); look(c,(-.02,0,-.02)); c.data.dof.focus_distance=r-.15
        return s,upd
    if sc=='a6':
        s=box_(W,H,spp); c=s.camera; G=[]
        for g in range(3):
            e=link(bpy.data.objects.new(f'e{g}',None)); e.location=(0,.25,1.86); G.append(e)
            for o in bpy.data.objects:
                if o.name.startswith(f'st{g}_'): o.parent=e
        d=bpy.data.objects['disp']
        def upd(t):
            u=t/T; q=ez(u)*.4+u*.6
            for i,e in enumerate(G): j=(1,-1,1)[i]; e.rotation_euler=(t*(1.1+.3*i)*j,t*(.8+.25*i),t*(1.5-.4*i)*j); k=.96+.05*math.sin(t*(4+i)+i); e.scale=(k,)*3
            d.data.body=f'{99+(1 if math.sin(t*9)>.93 else 0) if False else 99}%'; a=.34-.62*q; r=13.4-2.6*q; to=(0,0,1.45) if V else (1.0,0,1.3); c.location=(r*math.sin(a),-r*math.cos(a),5.2-1.3*q); look(c,to); c.data.dof.focus_distance=(Vector((0,-.6,1.7))-c.location).length
        return s,upd
if __name__=='__main__':
    n,o,W,H,spp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); dict(scale=scale_,proton=proton_,macro=lambda *a:proton_(*a,macro=True),cubes=cubes_,emc=emc_,box=box_)[n](W,H,spp); bpy.context.scene.cycles.max_bounces=14; bpy.context.scene.cycles.transmission_bounces=12; go(os.path.abspath(o))
