import sys; sys.path.insert(0,'.')
from lib import *
import lib
def s3(W=1280,H=720,spp=96):
    """inside the horn, two pigeons on the lip, night sky"""
    s=reset(W,H,spp); world((0.012,0.02,0.045),1)
    metal=mat('m',(.5,.5,.5),.34,1,bump=(1.1,.12,.05),noisecol=(.55,(.34,.35,.36),(.50,.50,.50)))
    rib=mat('rib',(.18,.17,.16),.5,1)
    # tapered square horn from y=-14 (narrow) to y=0 (mouth, 6m)
    a,b=1.1,3.0; y0,y1=-14,0
    def sec(y): 
        t=(y-y0)/(y1-y0); return a+(b-a)*t
    for sgn,ax in((1,'x'),(-1,'x'),(1,'z'),(-1,'z')):
        v=[]
        for y in(y0,y1):
            r=sec(y)
            for k in(-1,1): v.append((sgn*r,y,k*r) if ax=='x' else (k*r,y,sgn*r))
        mesh('wall',v,[(0,1,3,2)],metal)
    y=y0+1
    while y<=0:
        r=sec(y)
        for (cx,cz,sx,sz) in((r,0,.05,r),(-r,0,.05,r),(0,r,r,.05),(0,-r,r,.05)):
            prim('cube',(cx,y,cz),rib,scale=(sx,.035,sz),smooth=False,size=2)
        y+=1.55
    # rivets
    pts=[]
    for i in range(9):
        yy=y0+1+1.55*i+.12; r=sec(yy)
        for k in range(int(r*9)):
            u=-r+2*r*(k+.5)/int(r*9); pts+=[(u,yy,-r+.01),(r-.01,yy,u),(-r+.01,yy,u)]
    instance(pts,sph((0,0,0),.018,rib,12))
    # pigeons
    body=mat('pg',(.10,.11,.14),.6,bump=(18,.4,.02),noisecol=(6,(.06,.065,.08),(.17,.18,.22)))
    neck=mat('nk',(.05,.16,.12),.25,.6); eye=mat('ey',(.02,.01,.01),.1,coat=1); beak=mat('bk',(.12,.10,.09),.5); leg=mat('lg',(.45,.12,.10),.6)
    def pigeon(x,y,z,yaw,head,sc=1.0):
        e=link(bpy.data.objects.new('pe',None)); e.location=(x,y,z); e.rotation_euler=(0,0,yaw); e.scale=(sc,)*3
        K=[(-.98,.03,.055,.010),(-.80,.085,.085,.018),(-.62,.145,.10,.040),(-.44,.215,.15,.105),(-.22,.295,.205,.18),(.02,.365,.225,.225),(.20,.45,.195,.215),(.315,.575,.135,.150),(.365,.69,.098,.108),(.395,.775,.090,.092),(.45,.805,.080,.080),(.505,.80,.050,.050),(.535,.795,.026,.026)]
        def cr(a,b,c,d,u): return .5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3)
        S=[]
        for k in range(len(K)-1):
            q=[K[max(0,k-1)],K[k],K[k+1],K[min(len(K)-1,k+2)]]
            for u in range(6): S.append([cr(*[w[n] for w in q],u/6) for n in range(4)])
        S.append(K[-1]); v=[];f=[];N=28
        for k,(px,pz,rw,rh) in enumerate(S):
            a=S[max(0,k-1)];b=S[min(len(S)-1,k+1)]; T=Vector((b[0]-a[0],0,b[1]-a[1])).normalized(); U=Vector((-T.z,0,T.x))
            for n in range(N):
                th=math.tau*n/N; v.append(tuple(Vector((px,0,pz))+U*rh*math.sin(th)+Vector((0,1,0))*rw*math.cos(th)))
                if k: f.append(((k-1)*N+n,(k-1)*N+(n+1)%N,k*N+(n+1)%N,k*N+n))
        o=mesh('bird',v,f,body,True); o.parent=e
        c=prim('cone',(.585,0,.782),beak,radius1=.024,radius2=.004,depth=.11,rot=(0,math.pi/2+.16,0)); c.parent=e
        nr=sph((.545,0,.808),.017,mat('cere',(.6,.58,.55),.6),16); nr.parent=e
        for q in(-1,1):
            k=sph((.462,q*.066,.822),.015,eye,16); k.parent=e
            wg=sph((-.20,q*.165,.325),1,mat('wing',(.09,.095,.115),.55,bump=(14,.35,.02)),32); wg.scale=(.44,.065,.135); wg.rotation_euler=(0,-.36,0); wg.parent=e
            l=prim('cylinder',(.06,q*.08,.08),leg,radius=.014,depth=.18); l.parent=e
            for d in(-.45,0,.45):
                w=prim('cylinder',(.12,q*.08+d*.05,-.008),leg,radius=.010,depth=.12,rot=(0,math.pi/2,d)); w.parent=e
    pigeon(-.72,-.55,-sec(-.55)+.09,.18,1,1.55); pigeon(1.15,-.75,-sec(-.75)+.09,math.pi-.30,-1,1.42)
    # stars + milky band
    st=[];big=[]
    for i in range(5200):
        x=random.uniform(-70,70); z=random.uniform(-22,60)
        if random.random()<.5: z=16+x*.55+random.gauss(0,7)
        (big if random.random()<.05 else st).append((x,110,z))
    instance(st,prim('ico_sphere',(0,0,0),emi('s',(.75,.85,1),2.6),radius=.034,subdivisions=1),'st')
    instance(big,prim('ico_sphere',(0,0,0),emi('sb',(1,.88,.7),9),radius=.062,subdivisions=1),'sb')
    # hill silhouette
    v=[];f=[];n=80
    for i in range(n+1):
        x=-80+160*i/n; h=-9+2.2*math.sin(i*.13)+.9*math.sin(i*.41)+random.uniform(0,.5); v+=[(x,90,-40),(x,90,h)]
        if i: f.append((2*i-2,2*i,2*i+1,2*i-1))
    mesh('hill',v,f,mat('h',(.004,.006,.01),1))
    # faint warm horizon + moon rim light
    light('AREA',(-5,9,7),(0,-6,-1.5),5200,(.55,.70,1),3); light('AREA',(6,7,.5),(0,-2,-2),420,(1,.60,.30),2.5)
    light('AREA',(0,-13.2,.2),(0,0,-1.5),9,(1,.62,.36),.8)
    cam((-.30,-12.6,-.62),(.05,0,-.80),33,2.4,(0,-.6,-2.2)); return s
def s4(W=1280,H=720,spp=96):
    """a sea of burnt-out marbles, one lit"""
    s=reset(W,H,spp); world((.006,.008,.014),1)
    dark=mat('d',(.012,.013,.017),.12,0,coat=1,bump=(2,.05,.02)); ash=mat('a',(.10,.10,.11),.75,noisecol=(3,(.03,.03,.035),(.16,.155,.15)))
    g1=[];g2=[]
    R=.5
    for j in range(150):
        for i in range(-90,91):
            x=(i+.5*(j%2))*1.0+random.gauss(0,.05); y=j*.87+random.gauss(0,.05); z=.55*math.sin(x*.16+1)*math.cos(y*.13)+random.uniform(-.10,.10)
            if abs(x)>10+y*.75: continue
            if abs(x-.0)<.6 and abs(y-7.8)<.5: continue
            (g1 if random.random()<.72 else g2).append((x,y,z))
    instance(g1,sph((0,0,0),R,dark,40),'g1'); instance(g2,sph((0,0,0),R,ash,40),'g2')
    core=sph((0,7.8,.62),.5,mat('glass',(1,.75,.45),.04,trans=1,ior=1.3)); sph((0,7.8,.62),.24,emi('core',(1,.45,.11),6)).visible_shadow=False
    light('POINT',(0,7.8,1.35),(0,0,0),260,AMB,.25)
    light('AREA',(-24,60,26),(0,18,0),14000,(.35,.5,1),22)
    volbox((120,130,16),(0,62,4),.010,(.7,.8,1),.4)
    cam((1.6,-3.2,2.9),(-.6,8.6,1.05),50,1.0,(0,7.8,.62)); return s
def s5(W=1280,H=720,spp=128):
    """scale + glass box holding a storm"""
    s=reset(W,H,spp); world((.01,.012,.018),1)
    floor=mat('f',(.035,.035,.04),.35,noisecol=(1.2,(.02,.02,.024),(.055,.053,.052)),bump=(1.5,.05,.03)); prim('plane',(0,0,0),floor,size=60,smooth=False)
    enamel=mat('en',(.75,.72,.64),.28,coat=.6,noisecol=(2.5,(.62,.58,.50),(.80,.77,.70))); chrome=mat('ch',(.8,.8,.8),.15,1); rub=mat('rb',(.02,.02,.02),.7,bump=(40,.3,.01))
    def rbox(loc,sc,m,bev=.08):
        o=prim('cube',loc,m,size=2,smooth=True); o.scale=sc; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=6; return o
    rbox((0,0,.22),(1.35,1.45,.17),enamel,.14); rbox((0,.36,.41),(1.12,.92,.03),rub,.03); rbox((0,0,.05),(1.2,1.3,.05),chrome,.03)
    prim('torus',(0,-1.02,.415),chrome,major_radius=.30,minor_radius=.035,major_segments=64); prim('cylinder',(0,-1.02,.405),mat('dl',(.9,.88,.82),.4),radius=.29,depth=.02)
    tick=mat('tk',(.05,.05,.05),.5)
    for k in range(40):
        a=k*math.tau/40; L=.05 if k%5==0 else .028; prim('cube',(.24*math.sin(a),-1.02+.24*math.cos(a),.418),tick,scale=(.004,L/2,.003),rot=(0,0,-a),size=2,smooth=False)
    prim('cube',(.07,-.96,.424),mat('nd',(.75,.06,.03),.4),scale=(.008,.13,.004),rot=(0,0,-.85),size=2,smooth=False)
    gl=mat('gl',(.97,.99,1),.0,trans=1,ior=1.12); c=(0,.34,1.30); h=.80
    rbox(c,(h,h,h),gl,.05)
    edge=mat('ed',(.05,.05,.055),.3,1)
    for a in(-1,1):
        for b in(-1,1):
            prim('cube',(c[0],c[1]+a*h,c[2]+b*h),edge,scale=(h,.018,.018),size=2,smooth=False); prim('cube',(c[0]+a*h,c[1],c[2]+b*h),edge,scale=(.018,h,.018),size=2,smooth=False); prim('cube',(c[0]+a*h,c[1]+b*h,c[2]),edge,scale=(.018,.018,h),size=2,smooth=False)
    # storm filaments: chaotic trajectories
    def fil(n,m,r,seed,sc):
        random.seed(seed); cu=bpy.data.curves.new('cu','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=2
        for _ in range(n):
            p=Vector([random.gauss(0,.3) for _ in range(3)]); b=random.uniform(.05,.085); P=[]
            for t in range(420):
                x,y,z=p; p=p+Vector((math.sin(y*3.1)-b*x*3,math.sin(z*3.1)-b*y*3,math.sin(x*3.1)-b*z*3))*.055; P.append(p.copy())
            P=P[60:]; M=max(max(abs(k) for k in q) for q in P)
            sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
            for i,q in enumerate(P): sp.points[i].co=(c[0]+q.x/M*sc,c[1]+q.y/M*sc,c[2]+q.z/M*sc,1); sp.points[i].radius=.35+.65*math.sin(math.pi*i/len(P))
        o=link(bpy.data.objects.new('fil',cu)); cu.materials.append(m)
    fil(26,emi('f1',(1,.36,.06),1.5),.0026,3,.78); fil(9,emi('f2',(1,.62,.25),5),.0022,9,.70); fil(16,emi('f3',(.16,.34,1),1.3),.0022,21,.80)
    for k in range(3): 
        random.seed(40+k); sph((c[0]+random.uniform(-.28,.28),c[1]+random.uniform(-.25,.2),c[2]+random.uniform(-.25,.3)),.045,emi('q',(1,.78,.45),14),24)
    light('POINT',c,(0,0,0),70,AMB,.3)
    light('AREA',(-4.5,3.5,5),(0,0,.8),420,(.55,.70,1),2.6); light('AREA',(3,-5,4),(0,-.9,.4),110,(1,.86,.7),1.5)
    cam((2.1,-7.2,3.6),(0,-.1,.98),58,2.0,(0,-.75,1)); return s
def s7(W=1280,H=720,spp=96):
    """phosphor screen: single hits become fringes"""
    s=reset(W,H,spp); world((.004,.005,.008),1)
    hall=mat('fl',(.02,.021,.024),.16,noisecol=(.8,(.012,.012,.014),(.035,.034,.036))); prim('plane',(0,0,0),hall,size=80,smooth=False)
    prim('cube',(0,6,3.0),mat('sc',(.012,.014,.016),.35),scale=(6.2,.08,2.7),size=2,smooth=False)
    fr=mat('fr',(.10,.10,.11),.35,1)
    for (x,z,sx,sz) in((0,5.75,6.3,.07),(0,.25,6.3,.07),(6.25,3,.07,2.8),(-6.25,3,.07,2.8)): prim('cube',(x,5.95,z),fr,scale=(sx,.16,sz),size=2,smooth=False)
    pts=[]
    while len(pts)<16000:
        x=random.uniform(-6,6); 
        if random.random()<(math.cos(x*math.pi/1.05)**2)*math.exp(-(x/3.6)**2): pts.append((x,5.90,random.uniform(.42,5.58)))
    instance(pts,prim('ico_sphere',(0,0,0),emi('d',(.35,1,.66),2.4),radius=.0125,subdivisions=1),'dots')
    instance(random.sample(pts,260),prim('ico_sphere',(0,0,0),emi('d2',(.75,1,.88),12),radius=.018,subdivisions=1),'hot')
    # one incoming electron
    sph((1.3,1.0,2.55),.05,emi('e',(.55,.8,1),90),24)
    # viewer figure silhouette
    blk=mat('b',(.012,.012,.014),.8); X=.95; Y=2.2
    mb=bpy.data.metaballs.new('p'); mb.resolution=.06; mb.render_resolution=.03; mb.threshold=.3; o=link(bpy.data.objects.new('person',mb)); mb.materials.append(blk)
    def el(p,r,sz): q=mb.elements.new(type='ELLIPSOID'); q.co=p; q.radius=r; q.size_x,q.size_y,q.size_z=sz
    el((X,Y,1.62),.19,(.8,.9,1.05)); el((X,Y,1.42),.13,(.8,.8,1)); el((X,Y,1.18),.34,(1.02,.55,.85)); el((X,Y,.85),.33,(.85,.5,1.25)); el((X-.25,Y,1.0),.15,(.55,.6,2.1)); el((X+.25,Y,1.0),.15,(.55,.6,2.1)); el((X-.10,Y,.42),.20,(.62,.6,2.3)); el((X+.10,Y,.42),.20,(.62,.6,2.3)); el((X-.11,Y-.05,.05),.13,(.7,1.2,.5)); el((X+.11,Y-.05,.05),.13,(.7,1.2,.5))
    light('AREA',(-7,3.5,6),(.9,2.2,1),160,(.5,.65,1),2)
    cam((-.6,-6.6,1.25),(-.2,6,2.35),36); return s
def s8(W=1280,H=720,spp=160):
    """fog breaks: light escaping between free electrons"""
    s=reset(W,H,spp); world((.003,.005,.010),1); s.cycles.volume_bounces=1
    core=(0,13,2.6); sph(core,.22,emi('c',(1,.66,.30),30)).visible_shadow=False; light('POINT',core,(0,0,0),1250,(1,.48,.15),.05)
    m=mat('e',(.02,.022,.03),.3,coat=1); pts=[]
    while len(pts)<120:
        a=random.uniform(0,math.tau); u=random.uniform(-1,1); r=random.uniform(1.5,3.3); q=math.sqrt(1-u*u)
        P=(core[0]+r*q*math.cos(a),core[1]+r*q*math.sin(a),core[2]+r*u)
        if all((Vector(P)-Vector(o)).length>.42 for o in pts): pts.append(P)
        elif random.random()<.02: break
    instance(pts,sph((0,0,0),.20,m,32),'el')
    volbox((44,30,16),(0,15,5.7),.042,(1,.92,.84),.35)
    prim('plane',(0,10,-2.0),mat('w',(.008,.010,.014),.10,bump=(1.2,.35,.15)),size=160,smooth=False)
    light('AREA',(-18,26,12),(0,13,2),500,(.30,.48,1),8)
    cam((-1.2,-1.8,.9),(.2,13,2.9),38); return s
def emi_h():
    m=bpy.data.materials.new('halo'); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    lw=t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; inv=t.nodes.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1
    pw=t.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=4.6; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.33,.05,1)
    ml=t.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=1.6
    tr=t.nodes.new('ShaderNodeBsdfTransparent'); ad=t.nodes.new('ShaderNodeAddShader'); o=t.nodes.new('ShaderNodeOutputMaterial'); L=t.links.new
    L(lw.outputs['Facing'],inv.inputs[1]); L(inv.outputs[0],pw.inputs[0]); L(pw.outputs[0],ml.inputs[0]); L(ml.outputs[0],e.inputs[1]); L(e.outputs[0],ad.inputs[0]); L(tr.outputs[0],ad.inputs[1]); L(ad.outputs[0],o.inputs[0]); return m
def s1(W=1280,H=720,spp=128):
    """macro drop with the oldest light inside"""
    s=reset(W,H,spp); world((.006,.009,.014),1)
    leaf=mat('lf',(.02,.10,.03),.55,bump=(5,.25,.05),noisecol=(1.4,(.010,.070,.012),(.035,.17,.03)))
    n=90;v=[];f=[]
    for j in range(n+1):
        for i in range(n+1):
            x=-7+14*i/n; y=-4+16*j/n; vein=-.13*math.exp(-((x-.12*y)/.10)**2)
            side=sum(-.05*math.exp(-(((y-abs(x-.12*y)*.75)-k*1.5)/.07)**2) for k in range(-4,9))
            v.append((x,y,vein+side+.035*x*x*.35-.012*(y-2)**2+.05*math.sin(x*1.3+y)))
            if i and j: a=(j-1)*(n+1)+i-1; f.append((a,a+1,a+n+2,a+n+1))
    o=mesh('leaf',v,f,leaf,True); o.modifiers.new('s','SUBSURF').render_levels=1
    water=mat('wt',(1,1,1),0,trans=1,ior=1.333)
    def drop(x,y,r,h=.62):
        d=sph((x,y,.035*x*x*.35-.012*(y-2)**2+r*h*.55),r,water,72); d.scale=(1,1,h+.12); return d
    drop(.75,2.2,1.0); 
    for x,y,r in((-1.5,3.6,.42),(-.9,1.1,.20),(2.4,3.9,.55),(-2.6,5.6,.62),(2.05,1.0,.16),(-.35,4.9,.3),(1.1,5.9,.5),(-1.9,1.9,.13),(3.4,6.2,.6),(.1,.55,.10)): drop(x,y,r)
    p=(.75,2.15,.52); sph(p,.034,emi('p',(1,.42,.09),7),32).visible_shadow=False; sph(p,.20,emi_h(),48).visible_shadow=False; light('POINT',p,(0,0,0),70,(1,.40,.08),.05)
    light('AREA',(-6,11,6),(0,3,0),150,(.55,.75,1),7); light('AREA',(6,12,3),(0,3,.3),70,(.8,.95,1),5)
    cam((-.5,-4.6,2.0),(.55,2.4,.50),72,1.4,(.75,1.5,.55)); return s
def s9(W=1280,H=720,spp=96):
    """電子雲（3d z2），公式移植自 Jim 的「深題目 3D 實驗室」SIMS.orbital"""
    s=reset(W,H,spp); world((.003,.004,.008),1); random.seed(5)
    f=lambda r,c:r**4*(3*c*c-1)**2*math.exp(-2*r/3); Rm=22; mx=0
    for i in range(40000):
        x,y,z=[random.uniform(-Rm,Rm) for _ in range(3)]; r=math.sqrt(x*x+y*y+z*z)+1e-6; mx=max(mx,f(r,z/r))
    A=[];B=[];S=.15
    while len(A)+len(B)<110000:
        x,y,z=[random.uniform(-Rm,Rm) for _ in range(3)]; r=math.sqrt(x*x+y*y+z*z)+1e-6
        if random.random()*mx<f(r,z/r): (A if 3*(z/r)**2>1 else B).append((x*S,y*S,z*S))
    # 每顆亮度不同：多數很暗，少數很亮，才有塵埃光感
    def pm(n,c1,c2):
        m=emi(n,c1,1); T=m.node_tree; e=[k for k in T.nodes if k.type=='EMISSION'][0]; o=T.nodes.new('ShaderNodeObjectInfo'); pw=T.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=9
        mu=T.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=7; mu.inputs[2].default_value=.16
        mxn=T.nodes.new('ShaderNodeMix'); mxn.data_type='RGBA'; q=[k for k in mxn.inputs if k.type=='RGBA']; q[0].default_value=(*c1,1); q[1].default_value=(*c2,1)
        L=T.links.new; L(o.outputs['Random'],pw.inputs[0]); L(pw.outputs[0],mu.inputs[0]); L(mu.outputs[0],e.inputs['Strength']); L(pw.outputs[0],mxn.inputs[0]); L([k for k in mxn.outputs if k.type=='RGBA'][0],e.inputs['Color']); return m
    instance(A,prim('ico_sphere',(0,0,0),pm('oa',(1,.20,.02),(1,.55,.2)),radius=.0075,subdivisions=1),'cA')
    instance(B,prim('ico_sphere',(0,0,0),pm('ob',(.04,.16,1),(.3,.6,1)),radius=.0075,subdivisions=1),'cB')
    sph((0,0,0),.05,emi('nuc',(1,.75,.45),20),32); light('POINT',(0,0,0),(0,0,1),60,(1,.6,.3),.1)
    prim('plane',(0,0,-3.5),mat('fl',(.012,.013,.017),.10),size=120,smooth=False)
    cam((0,-9.5,1.6),(0,0,0),42,1.6,(0,-.6,0)); return s
def s6(W=1280,H=720,spp=96):
    """第一道菜：質子與中子先兩兩相黏，再黏成氦核"""
    s=reset(W,H,spp); world((.010,.007,.006),1); random.seed(6)
    def ball(n,c1,c2,es):
        m=mat('m'+n,c1,.22,coat=1,noisecol=(3.2,c1,c2),bump=(6,.10,.03)); p=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]; p.inputs['Emission Color'].default_value=(*c2,1); p.inputs['Emission Strength'].default_value=es
        o=sph((0,0,0),.5,m,64); o.name=n; return o
    ball('p1',(.70,.13,.015),(1,.28,.03),.60); ball('n1',(.035,.055,.10),(.12,.22,.45),.10); ball('p2',(.70,.13,.015),(1,.28,.03),.60); ball('n2',(.035,.055,.10),(.12,.22,.45),.10)
    P=[(random.uniform(-9,9),random.uniform(-2,14),random.uniform(-6,6)) for _ in range(2600)]
    instance(P,prim('ico_sphere',(0,0,0),emi('emb',(1,.30,.05),5),radius=.010,subdivisions=1),'em')
    volbox((30,30,20),(0,5,0),.007,(1,.75,.55),.35,noise=None)
    L=light('POINT',(0,-.3,0),(0,0,0),0,(1,.62,.30),.4); L.name='flash'
    light('AREA',(-5,-3,5),(0,0,0),170,(1,.55,.25),2); light('AREA',(6,2,2),(0,0,0),300,(.35,.55,1),3); light('AREA',(0,7,-4),(0,0,0),110,(1,.35,.10),5)
    cam((0,-8,1.0),(0,0,0),50,1.8,(0,-.5,0)); return s
if __name__=='__main__':
    n=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else 1; spp=int(sys.argv[3]) if len(sys.argv)>3 else 96
    globals()[n](int(1280*k),int(720*k),spp); go(f'/home/claude/enc/b3d/{n}.png')
