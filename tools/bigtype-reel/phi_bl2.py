# 由 phi_bl.py exec：佛洛伊德整集的其餘 3D 場景。每段定義 upd(t)。
import bmesh
HERE=os.path.dirname(os.path.abspath(__file__))+'/bl_assets/'
CJK=next((p for p in('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc') if os.path.exists(p)),None)
def bev(o,w=.02,s=3):m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=s;m.limit_method='ANGLE';return o
def smooth(o):[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
def cyl(r,h,m,loc=(0,0,0),r2=None,n=48,rot=(0,0,0),par=None):
    b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h);me=D.meshes.new('c');b.to_mesh(me);me.materials.append(m);o=obj(me,'c',loc);o.rotation_euler=rot
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    if par:o.parent=par
    return o
def ball(r,m,loc=(0,0,0),s=(1,1,1),sub=4,par=None):
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=sub,radius=r);me=D.meshes.new('s');b.to_mesh(me);me.materials.append(m);o=smooth(obj(me,'s',loc));o.scale=s
    if par:o.parent=par
    return o
def emi(c,e):
    M=D.materials.new('e');M.use_nodes=True;t=M.node_tree;t.nodes.clear();a=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');a.inputs[0].default_value=c;a.inputs[1].default_value=e;t.links.new(a.outputs[0],o.inputs[0]);return M
def empty(loc=(0,0,0)):o=D.objects.new('E',None);o.location=loc;S.collection.objects.link(o);return o
def dust(n,box_,m,r=.006,seed=1):
    R=random.Random(seed);L=[]
    for i in range(n):
        o=ball(r*R.uniform(.5,1.6),m,[R.uniform(a,b) for a,b in box_],sub=1);L.append((o,o.location.copy(),R.uniform(0,6.3),R.uniform(.5,1.3)))
    def f(t):
        for o,l,p,s in L:o.location=l+Vector((.06*math.sin(t*s+p),.03*math.cos(t*s*.8+p),.05*t*s))
    return f
def imgmat(path,alpha=False,e=1.0):
    M=D.materials.new('im');M.use_nodes=True;t=M.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=D.images.load(path);i.extension='EXTEND';a=t.nodes.new('ShaderNodeEmission');a.inputs[1].default_value=e;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(i.outputs[0],a.inputs[0])
    if alpha:tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');t.links.new(i.outputs[1],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(a.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0])
    else:t.links.new(a.outputs[0],o.inputs[0])
    return M
# 照片拆景深：從原機位看完全不變形，鏡頭一動就有前後
CAMD=6.0;TAN=.42       # 垂直半視角 tan
def setcam():cam.sensor_fit='VERTICAL';cam.sensor_height=24;cam.lens=12/TAN;C.location=(0,-CAMD,0);C.rotation_euler=(math.pi/2,0,0)
def photo(path,dep=None,k=.55,alpha=False,dist=None,e=1.0,nx=230,up=1.10,zm=1.24):
    im=D.images.load(path);w,h=im.size;fh=2*TAN;pw=zm*(9/16)*fh;ph=pw*h/w;top=fh/2*up;ny=int(nx*h/w)
    dv=None
    if dep:
        di=D.images.load(dep);di.colorspace_settings.name='Non-Color';W2,H2=di.size;px=np.empty(W2*H2*4,np.float32);di.pixels.foreach_get(px);dv=px.reshape(H2,W2,4)[:,:,0]
    V=[];U=[];F=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u,v=i/nx,j/ny;x=(u-.5)*pw;z=top-ph*(1-v)
            q=(dist or CAMD) if dv is None else CAMD*1.18/(1+k*float(dv[min(H2-1,int(v*H2)),min(W2-1,int(u*W2))]))
            V.append((x*q,-CAMD+q,z*q));U.append((u,v))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    me=D.meshes.new('ph');me.from_pydata(V,[],F);uv=me.uv_layers.new()
    for l in me.loops:uv.data[l.index].uv=U[l.vertex_index]
    me.materials.append(imgmat(path,alpha,e));return obj(me,'ph')
def drift(t,ax=.30,az=.10,ay=.55,tx=0):
    q=t/T;s=sm(q)*.6+q*.4;C.location=(ax*(2*s-1),-CAMD+ay*s,az*(1-2*s));d=Vector((tx,.2,.35))-C.location;C.rotation_euler=(math.pi/2+math.atan2(C.location.z*-.6,CAMD),0,math.atan2(C.location.x*.75,CAMD))
import numpy as np
gold=lambda:mat('gold',GLD,.25,1);
if sc=='cover':      # 佛洛伊德去背，書在他前後落下
    setcam();world(lin('#0B0908'),.35);S.view_settings.view_transform='Standard';S.view_settings.look='None';S.view_settings.exposure=0
    photo(HERE+'psy13_0_b.jpg',dist=8.2,nx=30,up=1.25,zm=1.7);photo(HERE+'psy13_0_c.png',alpha=True,dist=6.0,nx=30,up=.70)
    pg=mat('pg',CRM,.8);ME=[box(1,1,1,[mat('c%d'%i,c,.45),pg],parts=[(0,0,.0145,.17,.24,.004,0),(0,0,-.0145,.17,.24,.004,0),(-.083,0,0,.004,.24,.033,0),(0,0,0,.158,.228,.027,1)]) for i,c in enumerate((GLD,WAL,lin('#2B2622')))]
    R=random.Random(11);B=[]
    for i in range(34):
        fr=i%3==0;y=R.uniform(-3.4,-1.8) if fr else R.uniform(.7,1.9);wd=(CAMD+y)*TAN*.5625
        x=R.choice((-1,1))*R.uniform(.62,1.02)*wd if fr else R.uniform(-1.1,1.1)*wd
        o=obj(R.choice(ME),'b');o.scale=(R.uniform(1.5,1.9) if fr else R.uniform(2.2,2.8),)*3;B.append((o,x,y,R.uniform(-1,1.7),Vector((R.uniform(0,6),R.uniform(0,6),R.uniform(0,6))),Vector((R.uniform(-.8,.8),R.uniform(-.8,.8),R.uniform(-.5,.5))),R.uniform(.28,.5)))
    area((-3,-5,4),(0,0,0),2,320);area((4,-2,2),(0,0,0),2,160,(1,.8,.5));df=dust(60,((-1.6,1.6),(-3,1.5),(-1.2,2.2)),emi(CRM,.8))
    def upd(t):
        df(t);drift(t,.34,.06,.7)
        for o,x,y,z,r,w,v in B:h=(CAMD+y)*TAN*1.25;o.location=(x,y,((z*h-v*t+h)%(2*h))-h);o.rotation_euler=r+w*t
elif sc in('couch','salon'):
    setcam();world(lin('#0B0908'),.35);S.view_settings.view_transform='Standard';S.view_settings.look='None';S.view_settings.exposure=0;k={'couch':'psy13_6','salon':'psy13_8'}[sc]
    photo(HERE+k+'.jpg',HERE+k+'_d.png',.62 if sc=='couch' else .8);df=dust(80 if sc=='couch' else 0,((-1.6,1.6),(-3.6,-.6),(-.8,2.0)),emi(lin('#F3DDB0'),1.0),.005)
    if sc=='salon':  # 前景一盞街燈
        im=mat('iron',lin('#141210'),.4,.7);x=.72;y=-2.3;cyl(.028,4,im,(x,y,-.95));cyl(.05,.06,im,(x,y,1.02));cyl(.075,.2,emi(lin('#FFD693'),3.2),(x,y,1.16),.11,6);cyl(.125,.09,im,(x,y,1.305),.02,6)
        for a in range(6):cyl(.006,.21,im,(x+.095*math.cos(a*math.pi/3),y+.095*math.sin(a*math.pi/3),1.16))
        area((x-1,-4,2),(x,y,.6),1,25)
    def upd(t):df(t);drift(t,.36 if sc=='couch' else .30,.05,.9 if sc=='couch' else .75)
elif sc=='notebook':  # 夜裡寫夢的筆記
    ds=obj(box(1,1,1,[mat('dk',lin('#2A1C13'),.42)],parts=[(0,0,-.06,14,14,.1,0)]));pp=mat('pp',lin('#EADFC6'),.85);ik=mat('ik',lin('#1D1A24'),.6)
    for s in(-1,1):
        b=bmesh.new();bmesh.ops.create_grid(b,x_segments=40,y_segments=2,size=.5)
        for v in b.verts:u=v.co.x+.5;v.co=Vector((s*(.02+u*1.42),v.co.y*2.05,.05+.13*math.sin(min(1,u*1.25)*math.pi)**.8*(1-u*.55)))
        me=D.meshes.new('p');b.to_mesh(me);me.materials.append(pp);smooth(obj(me,'p'))
        obj(box(1,1,1,[mat('cv',lin('#3B2A20'),.5)],parts=[(s*.75,0,.005,1.5,2.13,.02,0)]))
    zf=lambda x:.05+.13*math.sin(min(1,max(0,(x-.02)/1.42)*1.25)*math.pi)**.8*(1-(x-.02)/1.42*.55)+.006 if .02<x<1.44 else .06
    R=random.Random(5);LN=[]
    for r in range(13):
        for s in(-1,1):
            y=.86-r*.135;x0=s*.15 if s>0 else -1.33;x1=1.33 if s>0 else -.16
            if r==12:x1=x0+(x1-x0)*.5
            pts=[];x=x0;ph_=R.uniform(0,9)
            while x<x1:
                g=.5+.5*math.sin(x*23+ph_*3);w=(.018+.022*noise.noise(Vector((x*30,r,s))))*(1 if g>.12 else 0)
                pts.append((x+.010*math.cos(x*150),y+w*math.sin(x*150+ph_)+.012*noise.noise(Vector((x*7,r*3,1))),zf(abs(x))));x+=.0035
            cu=D.curves.new('l','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
            for p,q in zip(sp.points,pts):p.co=(*q,1)
            cu.bevel_depth=.0042;cu.bevel_resolution=0;cu.materials.append(ik);o=obj(cu,'l');LN.append([s,r,cu,pts])
    P=empty();bl=mat('bl',lin('#14110F'),.18);gd=gold();cyl(.034,1.15,bl,(0,0,.78),.045,par=P);cyl(.004,.2,gd,(0,0,.1),.032,par=P);cyl(.037,.03,gd,(0,0,.24),par=P)
    area((-1.9,1.9,2.3),(.2,.0,0),.35,75,(1,.80,.52));area((2.5,-2,3),(0,0,0),2,12,(.6,.75,1));cam.lens=44;cam.shift_y=-.17
    W1=[l for l in LN if l[0]<0];W2=[l for l in LN if l[0]>0]
    def upd(t):
        for l in W1:l[2].bevel_factor_end=1
        n=2.2+t*1.55;tip=None
        for s,r,cu,pts in W2:
            a=cl(n-r);cu.bevel_factor_end=max(a,.0001);cu.bevel_factor_mapping_end='SPLINE'
            if 0<a<1 or(r==int(n)):tip=pts[min(len(pts)-1,int(a*len(pts)))]
        P.location=tip or (.7,.2,.1);P.rotation_euler=(math.radians(-38),math.radians(34),.05*math.sin(t*9));q=t/T;look((.75-.45*q,-3.3+.35*q,3.35-.25*q),(.34-.06*q,-.02,.05))
elif sc=='moon':      # 床浮在雲上，金月升起
    world(lin('#141B26'),.6);R=random.Random(3);cm=mat('cl',lin('#C9CEDA'),1);cm.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.0
    mb=D.metaballs.new('m');mb.resolution=.11;mb.render_resolution=.075;mb.threshold=.35;mb.materials.append(cm);mo=obj(mb,'m')
    for i in range(150):
        a=R.uniform(0,6.3);d=R.uniform(0,1)**.6;e=mb.elements.new();e.co=(3.6*d*math.cos(a),1.7*d*math.sin(a)+.4,-.75+.42*R.random()*(1-d*.5));e.radius=R.uniform(.35,.85)*(1.1-.35*d)
    for i in range(230):
        a=R.uniform(0,6.3);d=.45+.6*R.random();e=mb.elements.new();e.co=(3.5*d*math.cos(a),1.75*d*math.sin(a)+.35,-.55+.45*R.random()-.25*d);e.radius=R.uniform(.2,.42)
    K=empty((0,-.2,0));wd=mat('wd',lin('#5A3B25'),.4);sh=mat('sh',lin('#F2E9D8'),.8);bk=mat('bk',GLD,.75)
    for p,s,m,w in(((0,0,.12),(1.05,1.75,.13),wd,.03),((0,.86,.45),(1.12,.08,.82),wd,.05),((0,-.86,.28),(1.12,.08,.42),wd,.04),((0,0,.28),(.98,1.66,.22),sh,.08),((0,.56,.43),(.62,.36,.14),sh,.065),((0,-.22,.37),(1.04,1.2,.16),bk,.075)):
        o=bev(obj(box(1,1,1,[m],parts=[(*p,*s,0)])),w,5);smooth(o);o.parent=K
    MN=D.materials.new('mn');MN.use_nodes=True;n=MN.node_tree;b_=n.nodes['Principled BSDF'];nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.6;nz.inputs['Detail'].default_value=8;rp=n.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.36;rp.color_ramp.elements[0].color=lin('#B98A3F');rp.color_ramp.elements[1].position=.62;rp.color_ramp.elements[1].color=lin('#FFE7B3');tc=n.nodes.new('ShaderNodeTexCoord');n.links.new(tc.outputs['Object'],nz.inputs[0]);n.links.new(nz.outputs[0],rp.inputs[0]);n.links.new(rp.outputs[0],b_.inputs['Emission Color']);n.links.new(rp.outputs[0],b_.inputs['Base Color']);b_.inputs['Emission Strength'].default_value=1.0
    MO=ball(1.25,MN,(0,6,0),sub=5);se=emi(lin('#FFF3D6'),2.5);[ball(R.uniform(.012,.03),se,(R.uniform(-6,6),9,R.uniform(-.2,8)),sub=1) for _ in range(130)]
    area((-3,-3,4),(0,0,0),2.5,170,(.72,.83,1));ML=area((0,3.6,2),(0,-.3,.2),1.6,260,(1,.78,.45));cam.lens=40;cam.shift_y=-.14
    def upd(t):
        q=t/T;z=.25+1.55*eo(q*1.05);MO.location=(.35,6,z);MO.rotation_euler=(0,0,.12*t);K.location=(0,-.2,.04*math.sin(t*1.6));K.rotation_euler=(.018*math.sin(t*1.3),.025*math.sin(t*1.1),-.42+.10*q);mo.location=(.10*t-.2,0,0);ML.location.z=.6+z;look((-.7+.6*q,-5.6+.5*q,2.05-.15*q),(0,0,.62))
elif sc in('mask','door'):      # 白天的慾望，晚上戴上面具溜進門裡
    wl=mat('wl',lin('#2B2521'),.85);fl_=floor(lin('#1A1613'),.32);Y=1.6
    obj(box(1,1,1,[wl],parts=[(-5.55,Y,3,10,.2,8,0),(5.55,Y,3,10,.2,8,0),(0,Y,4.75,1.2,.2,4.3,0)]));fr=mat('fr',lin('#6B4A2E'),.4);bev(obj(box(1,1,1,[fr],parts=[(-.62,Y-.12,1.3,.13,.1,2.65,0),(.62,Y-.12,1.3,.13,.1,2.65,0),(0,Y-.12,2.65,1.37,.1,.13,0)])),.015)
    H=empty((-.55,Y-.05,0));dr=bev(obj(box(1,1,1,[mat('dr',lin('#4A3322'),.42),gold()],parts=[(.55,0,1.29,1.1,.07,2.56,0),(.55,-.045,1.95,.72,.03,.95,0),(.55,-.045,.7,.72,.03,.95,0)])),.012);dr.parent=H;ball(.045,gold(),(.98,-.09,1.25),par=H)
    obj(box(1,1,1,[emi(lin('#FFD48A'),2.2)],parts=[(0,Y+2.6,1.5,5,.05,5,0)]));DL=area((0,Y+1.6,1.5),(0,-1,.4),1.1,0,(1,.80,.48))
    A_=empty();ball(.42,mat('bb',GLD,.35),(0,0,.42),par=A_);ew=mat('ew',lin('#F7F1E4'),.3);ek=mat('ek',lin('#0E0C0B'),.15)
    for s in(-1,1):ball(.075,ew,(s*.13,-.37,.52),(1,.55,1.2),par=A_);ball(.034,ek,(s*.13,-.425,.52),(1,.5,1.1),par=A_)
    # 面具：貼著球面的眼罩，兩個眼洞
    b=bmesh.new();NX,NZ=90,40;g={}
    for i in range(NX+1):
        for j in range(NZ+1):
            a=(i/NX-.5)*2;c=(j/NZ-.5)*2;th=a*1.12;hh=.30*(1-.45*abs(a)**2.2)+.05*math.sin(abs(a)*3.1);ph_=c*hh+.24+.10*a*a
            r=.47;g[i,j]=b.verts.new((r*math.sin(th)*math.cos(ph_),-r*math.cos(th)*math.cos(ph_),.42+r*math.sin(ph_)))
    for i in range(NX):
        for j in range(NZ):
            v=(g[i,j].co+g[i+1,j+1].co)/2;hole=any(((v.x-s*.13)/.085)**2+((v.z-.535)/.062)**2<1 for s in(-1,1))
            if not hole:b.faces.new((g[i,j],g[i+1,j],g[i+1,j+1],g[i,j+1]))
    me=D.meshes.new('mk');b.to_mesh(me);me.materials.append(mat('mk',lin('#17130F'),.3));MK=smooth(obj(me,'mk'));so=MK.modifiers.new('s','SOLIDIFY');so.thickness=.022;MK.parent=A_;rm=cyl(.0,.001,gold(),(0,0,-5))
    SUN=area((-2.6,-3.4,3.4),(0,-.6,.4),1.4,330,(1,.93,.80));cam.lens=48;cam.shift_y=-.19
    def upd(t):
        n=sm((t-1.5)/.8);SUN.data.energy=330*(1-n)+95*n;SUN.data.color=[a*(1-n)+b*n for a,b in zip((1,.93,.80),(.55,.70,1))]
        o_=sm((t-2.1)/.9);H.rotation_euler=(0,0,math.radians(100)*o_);DL.data.energy=230*o_
        MK.location=(0,0,1.9*(1-eo((t-1.45)/.55))) if t<2.05 else (0,0,0);MK.hide_render=t<1.45 or sc=='door'
        g=sm((t-2.75)/1.35);hop=abs(math.sin(max(0,t-2.75)*math.pi*2.3))*.13*(1 if 0<g<1 else 0);bt=.03*math.sin(t*5) if t<1.4 else 0
        A_.location=(0,-.9+3.4*g,hop+abs(bt));A_.rotation_euler=(0,.10*math.sin(t*7)*(1 if g>0 else .25),.35*math.sin(t*1.7)*(1-n));q=t/T;look((.75-.6*q,-5.3+.7*q,1.75-.2*q),(0,0,.95))
elif sc=='count':     # 年份滾輪 1900→1909
    floor(lin('#171311'),.3);dm=mat('dm',lin('#EFE2C8'),.5);dk=mat('dk',INK,.5);gd=gold();r=.62;DR=[]
    for i in range(4):
        E_=empty(((i-1.5)*.74,0,.95));cyl(r-.012,.68,dm,n=120,rot=(0,math.pi/2,0),par=E_);DR.append(E_)
        for k in range(10):
            a=k*math.tau/10;t_=text(str(k),.62,dk,(0,-r*math.cos(a)-0,-r*math.sin(a)),(math.pi/2+a,0,0),par=E_,ex=.004)
        for s in(-1,1):cyl(r+.02,.02,gd,(s*.345,0,0),n=120,rot=(0,math.pi/2,0),par=E_)
    cs=mat('cs',lin('#2A1F18'),.32);bev(obj(box(1,1,1,[cs],parts=[(0,.05,1.72,3.3,1.5,.16,0),(0,.05,.18,3.3,1.5,.16,0),(-1.6,.05,.95,.16,1.5,1.7,0),(1.6,.05,.95,.16,1.5,1.7,0)])),.03,4);obj(box(1,1,1,[gd],parts=[(0,-.72,1.62,3.1,.02,.02,0),(0,-.72,.28,3.1,.02,.02,0)]))
    area((-2.4,-3.6,3.6),(0,0,.9),1.6,230);area((3,-2,1.4),(0,0,.9),1.4,70,(1,.8,.5));area((0,2.5,3.5),(0,0,1),2,120,(1,.85,.6));cam.lens=46;cam.shift_y=-.17
    def upd(t):
        x=9*sm((t-.12)/1.35);f=x%1;k=int(x)+(sm((f-.35)/.6) if x<9 else 0)
        for E_,v in zip(DR,(1,9,0,k)):E_.rotation_euler=(-v*math.tau/10,0,0)
        q=t/T;look((-1.5+1.2*q,-9.0+.6*q,2.5-.3*q),(0,0,.95))
elif sc=='corridor':  # 同一扇門，一直重來
    wl=mat('wl',lin('#3A3029'),.9);fr=mat('fr',lin('#6B4A2E'),.45);fm=mat('fm',lin('#1C1714'),.22);G=2.6;n=14
    for i in range(n):
        y=i*G;obj(box(1,1,1,[wl,fr,fm],parts=[(-1.32,y+G/2,1.5,.1,G,3.2,0),(1.32,y+G/2,1.5,.1,G,3.2,0),(0,y+G/2,3.05,2.7,G,.1,0),(0,y+G/2,-.05,2.7,G,.1,2),(-1.0,y,1.5,.55,.12,3.1,0),(1.0,y,1.5,.55,.12,3.1,0),(0,y,2.75,1.6,.12,.6,0),(-.72,y-.02,1.22,.09,.2,2.44,1),(.72,y-.02,1.22,.09,.2,2.44,1),(0,y-.02,2.47,1.53,.2,.09,1)]))
        o=ball(.07,emi(lin('#FFCF85'),6),(0,y+G/2,2.55),sub=3);l=D.lights.new('p','POINT');l.energy=26;l.color=(1,.74,.42);l.shadow_soft_size=.08;obj(l,'p',(0,y+G/2,2.42))
    ww=empty();st=mat('st',lin('#7A5636'),.45)
    for i in range(n):   # 每一間都是同一張椅子
        y=i*G+1.55;bev(obj(box(1,1,1,[st],parts=[(.72,y,.46,.42,.42,.05,0),(.92,y,.85,.045,.42,.8,0)]+[(.72+a*.18,y+b*.18,.22,.045,.045,.44,0) for a in(-1,1) for b in(-1,1)])),.01)
    world(INK,.02);cam.lens=24;cam.shift_y=-.03
    def upd(t):
        y=-1.0+t*2.15+.0;C.location=(.07*math.sin(t*2.1),y,1.42+.03*math.sin(t*6.5));C.rotation_euler=(math.pi/2-.02,.035*math.sin(t*1.25),.03*math.sin(t*1.6))
elif sc=='scale':     # 天平：一邊站得住，一邊很輕
    floor(lin('#171311'),.28);gd=gold();dk=mat('dk',lin('#2A1F18'),.35);cyl(.55,.09,dk,(0,0,.045));cyl(.4,.07,gd,(0,0,.12));cyl(.045,2.1,gd,(0,0,1.15),.03);ball(.09,gd,(0,0,2.25))
    BM=empty((0,0,2.12));cyl(.028,2.3,gd,rot=(0,math.pi/2,0),par=BM);[ball(.05,gd,(s*1.15,0,0),par=BM) for s in(-1,1)];PN=[]
    for s in(-1,1):
        E_=empty();cyl(.44,.035,gd,(0,0,-1.12),.47,64,par=E_)
        for a in range(3):
            an=a*math.tau/3+.5;p=Vector((.43*math.cos(an),.43*math.sin(an),-1.1));L=p.length;o=cyl(.008,L,gd,p/2,n=8,par=E_);o.rotation_euler=p.to_track_quat('Z','Y').to_euler()
        PN.append(E_)
    WT=[]
    for i,(x,y,r_,h_) in enumerate(((-.14,.05,.17,.34),(.16,-.08,.13,.25),(.05,.2,.10,.19))):
        w=empty();w.parent=PN[0];cyl(r_,h_,mat('ws',lin('#C9A25E'),.3,1),(x,y,h_/2-1.10),par=w);cyl(r_*.35,h_*.25,gd,(x,y,h_*1.1-1.10),par=w);ball(r_*.42,gd,(x,y,h_*1.33-1.10),par=w);WT.append(w)
    # 羽毛
    b=bmesh.new();N_=60;v0=[]
    for i in range(N_+1):
        u=i/N_;w=.10*math.sin(min(1,u*1.05)*math.pi)**.6*(1-.3*u);c=.09*math.sin(u*2.6);j=.006*math.sin(i*2.7)
        v0.append([b.verts.new((s*(w+j)*(s!=0),u*.78-.39,.02+c+.02*abs(s))) for s in(-1,0,1)])
    for i in range(N_):
        for k in(0,1):b.faces.new((v0[i][k],v0[i][k+1],v0[i+1][k+1],v0[i+1][k]))
    me=D.meshes.new('f');b.to_mesh(me);me.materials.append(mat('fe',lin('#F6EFE0'),.8));FT=smooth(obj(me,'f'));FT.parent=PN[1]
    area((-2.6,-3.4,4),(0,0,1.2),1.8,300);area((3,-1.5,2),(0,0,1.2),1.6,110,(1,.8,.5));area((0,3,3),(0,0,1.4),2,150,(1,.84,.6));cam.lens=45;cam.shift_y=-.19
    def upd(t):
        dr=[eo((t-.35-i*.32)/.42) for i in range(3)]
        for w,d in zip(WT,dr):w.location=(0,0,1.7*(1-d));
        for w,d in zip(WT,dr):
            for c in w.children:c.hide_render=d<=.02
        a=-.0+.24*sm((t-.6)/1.3)+.05*math.exp(-max(0,t-1.7)*1.3)*math.sin((t-1.7)*5)*(t>1.7);BM.rotation_euler=(0,-a,0)
        for s,E_ in zip((-1,1),PN):E_.location=(s*1.15*math.cos(a),0,2.12+s*1.15*math.sin(a));E_.rotation_euler=(0,.04*math.sin(t*2.2+s),0)
        f=eo((t-2.9)/1.9);FT.location=(.12*math.sin(t*3.2)*(1-f),-.05,-1.06+1.9*(1-f));FT.rotation_euler=(.25*math.sin(t*2.6)*(1-f),.45*math.sin(t*3.2)*(1-f),.7);FT.hide_render=t<2.8
        q=t/T;look((-1.2+1.4*q,-8.3+.6*q,2.5-.2*q),(0,0,1.2))
elif sc=='ship':      # 開往美國的船
    world(lin('#1A2430'),.5);hl=mat('hl',lin('#15130F'),.4);wh=mat('wh',lin('#EFE6D4'),.6);gd=mat('fg',lin('#C9A25E'),.5);dk=mat('dk',lin('#1A1613'),.6);lt=emi(lin('#FFD690'),5);K=empty()
    b=bmesh.new();rows=[]
    for i in range(41):
        u=i/40;x=(u-.5)*7.4;w=.52*min(1,(1-abs(2*u-1)**5.0))**.7*(1 if u<.78 else (1-((u-.78)/.22)**1.8*.97));sh_=.18*(2*u-1)**2*(1.5 if u>.5 else .7)
        rows.append([b.verts.new((x+(.22*(z/1.0) if u>.9 else 0),s*max(w,.012)*f,z*(.92+sh_) -.32)) for s,z,f in((-1,1,1),(-1,.45,.95),(-1,0,.6),(1,0,.6),(1,.45,.95),(1,1,1))])
    for i in range(40):
        for k in range(5):b.faces.new((rows[i][k],rows[i+1][k],rows[i+1][k+1],rows[i][k+1]))
        b.faces.new((rows[i][5],rows[i+1][5],rows[i+1][0],rows[i][0]))
    b.faces.new(rows[0]);b.faces.new(rows[40][::-1]);bmesh.ops.recalc_face_normals(b,faces=b.faces);me=D.meshes.new('h');b.to_mesh(me);me.materials.append(hl);o=obj(me,'h');o.parent=K
    for p,s,m in(((-.1,0,.74),(4.6,.82,.24),wh),((-.05,0,.96),(3.7,.7,.2),wh),((.1,0,1.14),(2.7,.56,.16),wh),((1.25,0,1.3),(.4,.5,.2),wh)):o=bev(obj(box(1,1,1,[m],parts=[(*p,*s,0)])),.015);o.parent=K
    for x in(-.55,.55):cyl(.17,.95,gd,(x,0,1.62),rot=(0,-.10,0),par=K);cyl(.173,.16,dk,(x-.045,0,2.06),rot=(0,-.10,0),par=K)
    for x in(-2.5,2.3):cyl(.022,2.3,dk,(x,0,1.7),.012,n=10,rot=(0,-.05,0),par=K)
    for z,n_,l_,y in((.30,34,5.6,.512),(.76,26,4.2,.415),(.97,20,3.3,.355),(1.15,13,2.3,.285)):
        for i in range(n_):
            o=ball(.022,lt,((i/(n_-1)-.5)*l_-.05,-y,z),(1,.5,1),sub=1);o.parent=K
    R=random.Random(2);SM=[];sm_=mat('sm',lin('#4B4844'),1);sm_.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.16
    for f_ in(-.6,.5):
        for i in range(26):SM.append((ball(.16,sm_,sub=2),f_,i/26,R.uniform(-1,1),R.uniform(-1,1)))
    b=bmesh.new();bmesh.ops.create_grid(b,x_segments=290,y_segments=250,size=1);
    for v in b.verts:v.co=Vector((v.co.x*20,v.co.y*17+4,0))
    wm=D.meshes.new('w');b.to_mesh(wm);sea=obj(wm,'w');base=[v.co.copy() for v in wm.vertices];wm.materials.append(mat('sea',lin('#0F1D26'),.16));smooth(sea)
    ball(.75,emi(lin('#FFE3AC'),1.5),(-14.5,17,7.2),sub=4);area((-5,9,5),(0,0,.4),2.5,900,(1,.80,.5));area((-3,-6,5),(0,0,.6),3,900,(.72,.84,1));[setattr(o,'visible_glossy',False) for o in D.objects if o.type=='LIGHT'];se=emi(lin('#FFF3D6'),2);[ball(R.uniform(.015,.035),se,(R.uniform(-26,8),18,R.uniform(1.5,13)),sub=1) for _ in range(150)]
    cam.lens=36;cam.shift_y=-.16
    def wave(x,y,t):return .085*math.sin(x*1.1+t*1.5+y*.35)+.055*math.sin(y*1.7-t*1.3+x*.6)+.03*math.sin(x*3.1-t*2.4+y*2.2)+.018*math.sin(x*5.3+y*4.1+t*3.1)
    def upd(t):
        for v,p in zip(wm.vertices,base):
            z=wave(p.x+.5*t,p.y,t);d=abs(abs(p.y)-.55-max(0,2.6-p.x+.35*t)*.16);
            if p.x<3.6:z+=.10*math.exp(-(d/.16)**2)*math.exp(-max(0,2.8-p.x)*.35)*(1+.5*math.sin(p.x*5+t*6))
            v.co.z=z
        K.location=(-.75+.22*t,0,.05*math.sin(t*1.2));K.rotation_euler=(.03*math.sin(t*1.0),.022*math.sin(t*1.25+.6),0)
        for o,x,p,a,c in SM:u=(p+t*.16)%1;o.location=(K.location.x+x-.08-2.5*u,.35*a*u+.25*u,2.1+1.15*u**.7+.22*c*u);o.scale=(.55+2.4*u,)*3;o.hide_render=u>.93
        q=t/T;look((8.6-1.6*q,-8.6-.3*q,1.5+.25*q),(.35,0,.9))
else:_ns=dict(globals());exec(compile(open(os.path.dirname(os.path.abspath(__file__))+'/phi_bl3.py').read(),'phi_bl3','exec'),_ns);upd=_ns['upd']   # 自己的命名空間，不被主迴圈的變數蓋掉
