"""百科全書新 Look 樣張：產品攝影棚。apl.py <scale|proton|macro|cubes|emc> <out.png> <W> <H> <spp>"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import random,math
FB='/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'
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
    cam((-3.6,-12.2,5.3) if H>W else (-3.4,-11.5,4.2),(0,0,1.45) if H>W else (1.0,0,1.2),39 if H>W else 50,2.8,(0,-.6,1.4)); return s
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
if __name__=='__main__':
    n,o,W,H,spp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); dict(scale=scale_,proton=proton_,macro=lambda *a:proton_(*a,macro=True),cubes=cubes_,emc=emc_)[n](W,H,spp); bpy.context.scene.cycles.max_bounces=14; bpy.context.scene.cycles.transmission_bounces=12; go(os.path.abspath(o))
