import bpy,math,random,sys
from mathutils import Vector
random.seed(7)
AMB=(1.0,0.42,0.09)
def reset(w=1280,h=720,spp=96):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=0.03
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=10; c.transmission_bounces=10; c.sample_clamp_indirect=6
    c.caustics_reflective=False; c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True
    world((0.004,0.006,0.012),1); return s
def world(col,st):
    b=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'][0]
    b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=st
def link(o):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    return o
def mat(name,col=(.5,.5,.5),rough=.5,metal=0,trans=0,ior=1.45,emit=None,es=0,coat=0,bump=None,noisecol=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree
    p=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]; I=p.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat
    if emit: I['Emission Color'].default_value=(*emit,1); I['Emission Strength'].default_value=es
    if bump or noisecol:
        tc=t.nodes.new('ShaderNodeTexCoord')
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=(bump or noisecol)[0]; n.inputs['Detail'].default_value=8
        t.links.new(tc.outputs['Object'],n.inputs['Vector'])
        if bump:
            b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump[1]; b.inputs['Distance'].default_value=bump[2]
            t.links.new(n.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],I['Normal'])
        if noisecol:
            r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
            e[0].position=.38; e[1].position=.62; e[0].color=(*noisecol[1],1); e[1].color=(*noisecol[2],1)
            t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],I['Base Color'])
            mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=max(.05,rough-.15); mr.inputs['To Max'].default_value=min(1,rough+.25)
            t.links.new(n.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],I['Roughness'])
    return m
def emi(name,col,s):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    e=t.nodes.new('ShaderNodeEmission'); o=t.nodes.new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=s; t.links.new(e.outputs[0],o.inputs[0]); return m
def mesh(name,v,f,m=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update()
    o=link(bpy.data.objects.new(name,me))
    if m: me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def prim(kind,loc=(0,0,0),m=None,scale=(1,1,1),rot=(0,0,0),smooth=True,**k):
    getattr(bpy.ops.mesh,'primitive_'+kind+'_add')(location=loc,rotation=rot,**k)
    o=bpy.context.object; o.scale=scale
    if m: o.data.materials.append(m)
    if smooth: o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    return o
def sph(loc,r,m,seg=48): return prim('uv_sphere',loc,m,radius=r,segments=seg,ring_count=seg//2)
def light(kind,loc,to,power,col=(1,1,1),size=1):
    l=bpy.data.lights.new(kind,kind); l.energy=power; l.color=col
    if kind=='AREA': l.size=size
    elif kind in('POINT','SPOT'): l.shadow_soft_size=size
    o=link(bpy.data.objects.new(kind,l)); o.location=loc
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    o.visible_camera=False; o.visible_transmission=False
    if kind=='POINT': o.visible_glossy=False
    return o
def cam(loc,to,lens=50,f=None,focus=None):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=link(bpy.data.objects.new('c',c)); o.location=loc
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length
    return o
def volbox(size,loc,dens,col=(1,1,1),aniso=.3,noise=None):
    o=prim('cube',loc,None,size=1); o.scale=size
    m=bpy.data.materials.new('vol'); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    v=t.nodes.new('ShaderNodeVolumePrincipled'); q=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(v.outputs[0],q.inputs['Volume'])
    v.inputs['Color'].default_value=(*col,1); v.inputs['Density'].default_value=dens; v.inputs['Anisotropy'].default_value=aniso
    if noise:
        tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=noise[0]; n.inputs['Detail'].default_value=5
        g=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'],n.inputs['Vector'])
        r=t.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=noise[1]; r.inputs['From Max'].default_value=noise[2]; r.inputs['To Max'].default_value=dens
        t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],v.inputs['Density'])
    o.data.materials.append(m); return o
def instance(points,src,name='inst',scales=None):
    me=bpy.data.meshes.new(name); me.from_pydata(points,[],[]); p=link(bpy.data.objects.new(name,me))
    p.instance_type='VERTS'; src.parent=p; return p
def go(path):
    s=bpy.context.scene; s.render.filepath=path; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
