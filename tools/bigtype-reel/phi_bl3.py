# 哲學101 共用 3D 場景庫（由 phi_bl2.py 之後 exec）。主角是一顆有眼睛的球 dude()。每段定義 upd(t)。
_bc={}
def B_(r,m,loc=(0,0,0),s=(1,1,1),sub=4,par=None):     # 共用網格的球
    k=(round(r,4),m.name,sub)
    if k not in _bc:o=ball(r,m,loc,s,sub);_bc[k]=o.data
    else:o=obj(_bc[k],'s',loc);o.scale=s
    if par:o.parent=par
    return o
EW,EK=mat('ew',lin('#F7F1E4'),.3),mat('ek',lin('#0E0C0B'),.15);MG=mat('mg',GLD,.35);MC=mat('mc',lin('#E6D8BC'),.5);MD=mat('md',lin('#5B5148'),.6);MW=mat('mw',lin('#6B4A2E'),.42);MK_=mat('mk_',lin('#1E1915'),.35);GO=mat('go',GLD,.25,1)
def dude(loc,m=MG,r=.42,rz=0):
    E=empty(loc);E.rotation_euler=(0,0,rz);k=r/.42;B_(r,m,(0,0,r),par=E,sub=4 if r>.2 else 3)
    for s in(-1,1):B_(.075*k,EW,(s*.13*k,-.37*k,.52*k),(1,.55,1.2),3,E);B_(.034*k,EK,(s*.13*k,-.425*k,.52*k),(1,.5,1.1),2,E)
    return E
def lights(k=260,f=70,r=140):area((-2.6,-3.6,4),(0,0,1),1.8,k);area((3,-2,2),(0,0,1),1.6,f,(1,.8,.5));area((0,3,3.4),(0,0,1.2),2,r,(1,.84,.6))
def FL():return floor(lin('#171311'),.3)
def cq(t,a=1.2,d=8.3,z=2.4,tz=1.1,lens=45,sh=-.18):cam.lens=lens;cam.shift_y=sh;q=t/T;look((-a+1.15*a*q,-d+.6*q,z-.2*q),(0,0,tz))
def grid(nx,ny,f,m):
    V=[f(i/nx,j/ny) for j in range(ny+1) for i in range(nx+1)];F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];me=D.meshes.new('g');me.from_pydata(V,[],F);me.materials.append(m);return smooth(obj(me,'g'))
def torus(R,r,m,loc=(0,0,0),rot=(0,0,0),sx=1,par=None):
    o=grid(48,14,lambda u,v:((R+r*math.cos(v*math.tau))*math.cos(u*math.tau)*sx,(R+r*math.cos(v*math.tau))*math.sin(u*math.tau),r*math.sin(v*math.tau)),m);o.location=loc;o.rotation_euler=rot
    if par:o.parent=par
    return o
def curve(P,r,m):
    c=D.curves.new('c','CURVE');c.dimensions='3D';s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True
    for p,q in zip(s.points,P):p.co=(*q,1)
    c.bevel_depth=r;c.bevel_resolution=4;c.materials.append(m);return obj(c,'c')
def bx(w,d,h,m,loc=(0,0,0),par=None,bv=.02):
    o=bev(obj(box(1,1,1,[m],parts=[(0,0,0,w,d,h,0)]),'b',loc),bv)
    if par:o.parent=par
    return o
hop=lambda x,h=.2:abs(math.sin(x*math.pi))*h
R=random.Random(sum(map(ord,sc)))
if sc=='cave':       # 牆上的影子
    wl=mat('wl',lin('#6A5440'),.95);w=grid(60,50,lambda u,v:((u-.5)*9,2.1+.22*noise.noise(Vector((u*7,v*6,1))),v*7.5-.6),wl);FL();ds=[dude((x,.1,0),MD if x else MG,.36,math.pi) for x in(-.95,0,.95)]
    F_=D.lights.new('f','POINT');F_.color=(1,.58,.24);F_.shadow_soft_size=.05;fo=obj(F_,'f',(0,-3.2,.55));P=[bx(.16,.05,.5,MK_,(0,-1.7,.9)),torus(.2,.05,MK_,(0,-1.7,1)),bx(.34,.05,.16,MK_,(0,-1.7,1.1))]
    def upd(t):
        F_.energy=330*(1+.18*math.sin(t*9)+.12*math.sin(t*23));fo.location.x=.06*math.sin(t*7)
        for i,p in enumerate(P):p.location=(-1.5+(t*.42+i*1.05)%3.2,-1.6,.88+.07*math.sin(t*4+i));p.rotation_euler=(math.pi/2 if i==1 else 0,.25*math.sin(t*3+i),0)
        for i,d in enumerate(ds):d.rotation_euler=(0,.04*math.sin(t*2+i),math.pi+.15*math.sin(t+i*2))
        cq(t,.7,8.4,2.3,1.35)
elif sc=='river':    # 水一直換
    wm=mat('wm',lin('#1C4450'),.12);w=grid(70,170,lambda u,v:((u-.5)*3.0,-7+v*22,0),wm);bs=[v.co.copy() for v in w.data.vertices];bk=mat('bk',lin('#4A3E30'),.95)
    for s in(-1,1):grid(30,120,lambda u,v:(s*(1.15+u*7)+.35*math.sin(v*16+s),-7+v*22,-.35+.75*min(1,u*7)+.25*noise.noise(Vector((u*9,v*22,s)))),bk)
    RK=[(.5,-1.2,.3),(-.75,.8,.36),(.3,3,.3),(-.35,-3,.2)];[B_(r,mat('rk%d'%i,lin('#6E665B'),.8),(x,y,0),(1.2,1,.7),3) for i,(x,y,r) in enumerate(RK)]
    bt=empty();o=obj(D.meshes.new('b'),'b');o.data.from_pydata([(-.5,0,.2),(.5,0,.2),(0,-.17,.16),(0,.17,.16),(0,0,0),(0,0,.42)],[],[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(0,5,1)]);o.data.materials.append(mat('pp',lin('#F1E4C6'),.7));o.parent=bt;o.rotation_euler=(0,0,1.2)
    area((-3,-2,5),(0,0,0),2.5,420);area((1,9,4),(0,1,0),3,800,(1,.8,.5));world(lin('#1A2028'),.4)
    def h(x,y,t):return .045*math.sin(y*2.6+t*5+x*1.5)+.03*math.sin(y*5.1+t*7.5-x*3)+.02*math.sin(x*7+t*3)+sum(.10*math.exp(-((x-a)**2+(y-b-.1)**2)/(r*r*1.6)) for a,b,r in RK)
    def upd(t):
        for v,p in zip(w.data.vertices,bs):v.co.z=h(p.x,p.y,t)
        y=3.6-t*.95;x=-.05+.35*math.sin(y*.9);bt.location=(x,y,h(x,y,t)+.02);bt.rotation_euler=(.1*math.sin(t*3),.08*math.sin(t*2.3),.3*math.cos(y*.9));cam.lens=40;cam.shift_y=-.16;q=t/T;look((-.8+1.1*q,-6.6+.6*q,3.0),(0,.4,.1))
elif sc=='domino':
    FL();lights();N_=19;ps=[]
    for i in range(N_):
        u=i/(N_-1);ps.append((1.25*math.sin(u*5.2+.6),-1.3+3.9*u))
    ps=ps[::-1];O=[]
    for i,(x,y) in enumerate(ps):
        a,b=ps[max(0,i-1)],ps[min(N_-1,i+1)];z=math.atan2(b[1]-a[1],b[0]-a[0]);E=empty((x,y,0));E.rotation_euler=(0,0,z);H_=empty((.04,0,0));H_.parent=E;k=1+(i==N_-1)*.5;bx(.085,.40*k,.78*k,MG if i==N_-1 else(MC if i%2 else MW),(-.04,0,.39*k),H_,.015);O.append(H_)
    def upd(t):
        for i,o in enumerate(O):x=cl((t-.5-i*.23)/.42);o.rotation_euler=(0,math.radians(66 if i<N_-1 else 88)*x*x,0)
        cq(t,1.3,8.2,3.7,.75)
elif sc=='pendulum':
    FL();lights();[bx(.09,.09,2.7,MW,(s*1.35,0,1.35)) for s in(-1,1)];bx(3.0,.12,.12,MW,(0,0,2.72));A_=empty((0,0,2.66));cyl(.012,1.85,GO,(0,0,-.93),par=A_);B_(.3,GO,(0,0,-2.0),par=A_);[bx(.5,.5,.05,m,(s*1.0,-.0,.03)) for s,m in((-1,MK_),(1,MC))]
    def upd(t):A_.rotation_euler=(0,math.radians(33)*math.cos(t*2.35),0);cq(t,1.4,8.6,2.2,1.35)
elif sc=='maze':
    n=8;c=.42;FL();lights(320,80,120);W_={((x,y),d) for x in range(n) for y in range(n) for d in((1,0),(0,1))};see={(0,0)};st=[(0,0)];pr={}
    while st:
        x,y=st[-1];N=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+a<n and 0<=y+b<n and (x+a,y+b) not in see]
        if not N:st.pop();continue
        q=R.choice(N);see.add(q);pr[q]=(x,y);st.append(q);W_.discard((min((x,y),q),(abs(q[0]-x),abs(q[1]-y))))
    pos=lambda p:Vector(((p[0]-n/2+.5)*c,(p[1]-n/2+.5)*c+.4,0));pt=[]
    for (x,y),(a,b) in W_:
        p=pos((x,y));pt.append((p.x+a*c/2,p.y+b*c/2,.17,.05 if a else c+.05,.05 if b else c+.05,.34,0))
    m0=pos((0,0));pt+=[(m0.x-c/2,m0.y+c*(n-1)/2,.17,.05,c*n,.34,0),(m0.x+c*(n-1)/2,m0.y-c/2,.17,c*n,.05,.34,0)];obj(box(1,1,1,[mat('wz',lin('#D9C9A6'),.6)],parts=pt))
    P=[(n-1,n-1)]
    while P[-1]!=(0,0):P.append(pr[P[-1]])
    P=[pos(p) for p in P[::-1]];d=dude((0,0,0),MG,.14);bx(.3,.3,.03,emi(lin('#FFD48A'),3),(P[-1].x,P[-1].y,.02))
    def upd(t):
        f=cl((t-.2)/(T-.9))*(len(P)-1);i=min(len(P)-2,int(f));v=P[i].lerp(P[i+1],f-i);d.location=(v.x,v.y,hop(f*2,.04));dv=P[i+1]-P[i];d.rotation_euler=(0,0,math.atan2(dv.y,dv.x)+math.pi/2);cam.lens=45;cam.shift_y=-.15;q=t/T;look((-.8+q,-6.6+.4*q,6.4),(0,.3,0))
elif sc=='metro':
    FL();lights();b=empty();me=D.meshes.new('m');me.from_pydata([(-.75,-.5,0),(.75,-.5,0),(.75,.5,0),(-.75,.5,0),(-.24,-.2,2.1),(.24,-.2,2.1),(.24,.2,2.1),(-.24,.2,2.1)],[],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.materials.append(MW);bm_=bmesh.new();bm_.from_mesh(me);bmesh.ops.recalc_face_normals(bm_,faces=bm_.faces);bm_.to_mesh(me);bev(obj(me),.04,4);p=bx(.62,.02,1.45,MK_,(0,-.375,.98));p.rotation_euler=(-.15,0,0);A_=empty((0,-.52,.32));cyl(.016,1.9,GO,(0,0,.95),par=A_);w=bx(.26,.07,.2,GO,(0,0,1.45),A_)
    def upd(t):A_.rotation_euler=(.14,math.radians(27)*math.sin(t*math.tau*.85),0);cq(t,1.3,7.6,1.9,1.15)
elif sc=='cage':     # 迷籠
    FL();lights();[bx(2.2,1.7,.09,MW,(0,.3,z)) for z in(.05,1.95)]
    for i in range(9):cyl(.022,1.85,GO,(-1.05+i*.2625,1.1,1),n=12)
    for y in range(1,7):[cyl(.022,1.85,GO,(s*1.05,-.5+y*.266,1),n=12) for s in(-1,1)]
    for i in(0,1,7,8):cyl(.022,1.85,GO,(-1.05+i*.2625,-.5,1),n=12)
    G_=empty();[cyl(.022,1.75,GO,(-.5+i*.25,-.5,1),n=12,par=G_) for i in range(5)];bx(1.1,.05,.06,GO,(0,-.5,.2),G_)
    d=dude((0,.35,.1),MG,.4);[cyl(.12,.26,MG,(s*.2,0,.83),.01,rot=(0,s*.3,0),par=d) for s in(-1,1)];lv=cyl(.03,.5,MC,(.72,.3,.35),rot=(0,.5,0))
    def upd(t):
        a=t-.2;x=.5*math.sin(a*1.7) if t<3 else .5*math.sin(2.8*1.7)*(1-sm((t-3)/.5));G_.location.z=1.55*sm((t-3.1)/.6);g=sm((t-3.7)/1.5);d.location=(x,.35-2.0*g,.1*(1-g)+hop(t*2.2,.07)*(t<3 or 0<g<1));d.rotation_euler=(0,0,.9*math.cos(a*1.7)*(1-sm((t-2.8)/.5)));lv.rotation_euler=(0,.5-1.0*sm((t-2.8)/.2),0);cq(t,1.4,8.4,2.3,1.05)
elif sc=='chain':
    FL();bx(9,.2,9,mat('bw',lin('#2A221C'),.85),(0,1.6,1));lights(330,120,200);L=[]
    for i in range(12):
        a=empty();torus(.24,.062,GO if i==11 else mat('ir',lin('#8C8378'),.32,1),rot=(math.pi/2,0,0),sx=1,par=a).scale=(.72,1.25,1);L.append(a)
    def upd(t):
        for i,a in enumerate(L):
            u=(i-5.5);g=eo((t-.15-i*.28)/.5);sg=.10*math.sin(t*1.3+i*.25);a.location=(u*.40+.0,(1-g)*-1.5,1.35-.032*(30-u*u)*.55+sg*.3+(1-g)*2.2+.35);a.rotation_euler=(i%2*math.pi/2+.12*math.sin(t+i),math.pi/2-u*.075,0);a.hide_render=False
            for c_ in a.children:c_.hide_render=g<=0
        cq(t,1.0,11.4,1.8,1.35)
elif sc=='sprout':
    so=mat('so',lin('#3A2A1D'),1);gr=mat('gr',lin('#7C8B4A'),.6);FL();lights();S_=[]
    grid(60,40,lambda u,v:((u-.5)*4,(v-.5)*2.4+.2,max(-.02,.30*(1-(2*u-1)**4)*(1-(2*v-1)**4)+.05*noise.noise(Vector((u*22,v*16,2))))),so)
    for x,y,h_,d0 in((0,.0,1.75,.2),(-.95,.25,.95,1.0),(.95,.3,1.1,.7),(-.5,.7,.7,1.6),(.55,.75,.8,1.4)):
        c=curve([(x,y,.2),(x+.05,y,.2+h_*.35),(x-.07,y,.2+h_*.7),(x+.03,y,.2+h_)],.024*(.7+h_*.35),gr);lf=[]
        for j in range(2+int(h_*3)):
            u=.35+.65*(j+1)/(2+int(h_*3));s=1 if j%2 else -1;E=empty((x+(.05 if u<.5 else -.03),y,.2+h_*u));l=grid(10,6,lambda a,b_:(.52*a*h_**.4,(b_-.5)*.30*math.sin(math.pi*min(1,a*.97+.03))**.8*h_**.3,.16*math.sin(a*2.2)-.04*(1-abs(2*b_-1))),MG if h_>1.5 and j==4 else gr);l.parent=E;E.rotation_euler=(0,-.25,(0 if s>0 else math.pi)+R.uniform(-.7,.7));lf.append((E,u))
        S_.append((c,lf,d0))
    def upd(t):
        for c,lf,d0 in S_:
            g=eo((t-d0)/3.6);c.data.bevel_factor_end=max(.001,g)
            for E,u in lf:E.scale=(max(.001,sm((g-u+.02)/.25)),)*3
        cq(t,1.3,8.0,2.0,1.1)
elif sc in('spot','crowd'):
    FL();O=[]
    for j in range(7):
        for i in range(-3,4):
            me_=(i,j)==(0,2);O.append((dude((i*.62+(j%2)*.31-.15,j*.72-1.3,0),MG if me_ else MD if sc=='spot' else MC,.23),me_,R.random(),R.uniform(0,6)))
    g=[o for o in O if o[1]][0][0].location.copy()
    if sc=='spot':
        l=D.lights.new('s','SPOT');l.energy=1500;l.spot_size=.30;l.spot_blend=.35;l.color=(1,.9,.7);l.shadow_soft_size=.1;o=obj(l,'s',(g.x,g.y-1.2,6.5));o.rotation_euler=(g-o.location).to_track_quat('-Z','Y').to_euler();area((-3,-3,4),(0,0,0),3,70,(.7,.8,1));area((0,5,3),(0,0,.5),3,150,(1,.84,.6))
    else:lights(300,90,170)
    def upd(t):
        for d,m,r,p in O:
            l=d.location
            if sc=='spot':
                a=math.atan2(g.y-l.y,g.x-l.x)+math.pi/2
                if m:d.rotation_euler=(0,.05*math.sin(t*13),.5*math.sin(t*2.6));l.z=hop(t*1.6,.05)
                else:d.rotation_euler=(0,0,a*sm((t-1-r*2)/.7) if r<.27 else .35*math.sin(t*.7+p))
            else:
                if m:l.z=hop(max(0,t-2)*1.5,.34);d.rotation_euler=(0,0,math.pi*2*sm((t-2)/1.2))
                else:l.z=hop(t*1.0,.04);d.rotation_euler=(0,0,.65*math.sin(t*1.57))
        cam.lens=45;cam.shift_y=-.17;q=t/T;look((-.9+q,-7.6+.7*q,3.7),(0,.6,.3))
elif sc=='pyramid':
    FL();lights();cs=['#4A3526','#7A5636','#A8875A','#D9C9A6'];L=[]
    for i in range(5):
        w=2.7-i*.52;L.append(cyl(w/2*1.41,.40,MG if i==4 else mat('p%d'%i,lin(cs[i]),.5),(0,0,0),(w-.46)/2*1.41 if i<4 else .02,4))
        for p in L[-1].data.polygons:p.use_smooth=False
    d=dude((0,0,0),MC,.2)
    def upd(t):
        for i,o in enumerate(L):g=eo((t-.2-i*.55)/.55);o.location=(0,0,.2+i*.43+2.6*(1-g));o.rotation_euler=(0,0,math.pi/4+.25*t+1.2*(1-g));o.hide_render=g<=0
        a=t*.9+3.6;d.location=(1.75*math.cos(a),1.5*math.sin(a),hop(t*2,.12));d.rotation_euler=(0,0,a+math.pi);cq(t,1.2,8.6,2.5,1.15)
elif sc=='hourglass':
    FL();lights();gl=mat('gl',lin('#DDE6E4'),.06);gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.13;sd=mat('sd',GLD,.8);f=lambda z:.06+.62*(1-(1-abs(z))**2.4) if abs(z)<.86 else .68*max(.0,1-((abs(z)-.86)/.14)**2)**.5+.0
    grid(48,60,lambda u,v:(f(2*v-1)*math.cos(u*math.tau),f(2*v-1)*math.sin(u*math.tau),1.35+(2*v-1)*1.05),gl);[cyl(.86,.12,MW,(0,0,z),n=64) for z in(.22,2.48)];[cyl(.045,2.2,MW,(.76*math.cos(a),.76*math.sin(a),1.35),n=16) for a in(.5,2.6,4.7)]
    up=grid(48,24,lambda u,v:(0,0,0),sd);dn=grid(48,24,lambda u,v:(0,0,0),sd);sr=cyl(.018,1.0,sd,(0,0,.85),n=10)
    def upd(t):
        q=t/T;zt=.72-.45*q;zb=-.93+.42*q
        for k,v in enumerate(up.data.vertices):u=(k%49)/48*math.tau;j=k//49/24;z=.02+(zt-.02)*min(1,j/.7);r=(f(z)-.02)*(1 if j<=.7 else 1-(j-.7)/.3);zz=z-(.16*(j-.7)/.3 if j>.7 else 0);v.co=(r*math.cos(u),r*math.sin(u),1.35+zz*1.05)
        for k,v in enumerate(dn.data.vertices):u=(k%49)/48*math.tau;j=k//49/24;z=-.985+(zb+.985)*min(1,j/.6);r=(f(z)-.02)*(1 if j<=.6 else 1-(j-.6)/.4);zz=z+(.26*(j-.6)/.4 if j>.6 else 0);v.co=(r*math.cos(u),r*math.sin(u),1.35+zz*1.05)
        up.data.update();dn.data.update();cq(t,1.4,8.2,2.2,1.3)
elif sc=='atoms':
    FL();lights();n=6;L=[]
    for i in range(n**3):
        x,y,z=i%n,i//n%n,i//n//n
        if 0<x<n-1 and 0<y<n-1 and 0<z<n-1:continue
        L.append((B_(.145,(MG,MC,MW)[(x+y+z)%3],sub=3),Vector(((x-2.5)*.29,(y-2.5)*.29,.75+z*.29)),Vector((R.uniform(-2,2),R.uniform(-1.6,2.5),R.uniform(.2,3.3))),R.uniform(0,6),R.uniform(0,.9)))
    def upd(t):
        a=.5*t+.4;c,s=math.cos(a),math.sin(a)
        for o,p,q,f_,d0 in L:
            g=sm((t-.9-d0*1.6)/1.7);w=Vector((c*p.x-s*p.y,s*p.x+c*p.y,p.z));o.location=(q+Vector((.12*math.sin(t+f_),.1*math.cos(t*1.2+f_),.12*math.sin(t*.8+f_)))).lerp(w,g)
        cq(t,.9,8.6,2.3,1.45)
elif sc=='twins':    # 兩顆星其實是同一顆
    world(lin('#121A26'),.5);st=emi(lin('#FFF3D6'),2.2);[B_(R.choice((.012,.02,.028)),st,(R.uniform(-5,5),7,R.uniform(-3,8)),sub=1) for _ in range(150)];M=mat('vn',lin('#E7C98C'),.6);n_=M.node_tree;z=n_.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=2.5;z.inputs['Distortion'].default_value=2.2;r_=n_.nodes.new('ShaderNodeValToRGB');r_.color_ramp.elements[0].color=lin('#A9793A');r_.color_ramp.elements[0].position=.35;r_.color_ramp.elements[1].color=lin('#FFE9BC');r_.color_ramp.elements[1].position=.65;tc=n_.nodes.new('ShaderNodeTexCoord');n_.links.new(tc.outputs['Object'],z.inputs[0]);n_.links.new(z.outputs[0],r_.inputs[0]);n_.links.new(r_.outputs[0],n_.nodes['Principled BSDF'].inputs[0])
    V=[ball(.62,M,sub=5) for _ in(0,1)];ls=[area((s*5,-4,3.5),(0,0,1.4),1.5,500,c) for s,c in((-1,(1,.72,.45)),(1,(.65,.8,1)))]
    def upd(t):
        g=sm((t-1.6)/2.2)
        for s,o in zip((-1,1),V):o.location=(s*.95*(1-g),0,1.45+.25*s*(1-g)*math.sin(t*.8+1));o.rotation_euler=(.3,0,t*.35);k=1+.45*g;o.scale=(k,k,k)
        cq(t,.5,8.4,1.5,1.35)
elif sc=='gears':
    world(INK,.06);lights(380,150,240);bw=mat('bw',lin('#2A221C'),.8);bx(9,.2,9,bw,(0,1.1,1))
    def gear(r,n,m,loc):
        E=empty(loc);cyl(r,.24,m,rot=(math.pi/2,0,0),n=72,par=E);cyl(r*.72,.30,MK_,rot=(math.pi/2,0,0),n=64,par=E);cyl(r*.24,.42,GO,rot=(math.pi/2,0,0),n=32,par=E);p=[]
        for k in range(n):a=k*math.tau/n;o=bx(.115,.24,.17,m,(math.sin(a)*(r+.06),0,math.cos(a)*(r+.06)),E,.012);o.rotation_euler=(0,a,0)
        for k in range(5):a=k*math.tau/5;o=bx(.13,.32,r*.75,m,(math.sin(a)*r*.42,0,math.cos(a)*r*.42),E,.01);o.rotation_euler=(0,a,0)
        return E,n
    G=[(gear(.80,24,GO,(-.62,.4,1.95)),1),(gear(.47,14,mat('g2',lin('#D9C9A6'),.45),(.80,.4,1.78)),-1),(gear(.60,18,mat('g3',lin('#8B5E3A'),.35,.6),(-.02,.4,.52)),-1),(gear(.34,10,GO,(1.02,.4,.72)),1)]
    def upd(t):
        for (E,n),s in G:E.rotation_euler=(0,s*(t+.4)*.75*24/n,0)
        cq(t,1.2,7.6,1.7,1.2)
elif sc=='phone':    # 滑不完
    FL();P=empty((0,.5,1.42));P.rotation_euler=(-.10,0,0);bx(1.32,.09,2.6,MK_,par=P,bv=.09);sc_=emi(lin('#F3E3C0'),.85);bx(1.2,.01,2.44,sc_,(0,-.047,0),P,.0);cm=[emi(lin(c),1.1) for c in('#C9A25E','#5B4632','#8FA0A0','#D8B98A')];K=[]
    for i in range(6):K.append([bx(1.04,.012,.5,cm[i%4],(0,-.055,0),P,.0),bx(.7,.012,.05,cm[1],(-.17,-.055,0),P,.0)])
    d=dude((-.12,-1.15,0),MG,.34,math.pi*.93);N=[]
    for i in range(9):E=empty();B_(.13,emi(lin('#FFC66B'),1.6),par=E,sub=3);bx(.03,.02,.09,EK,(0,-.13,.02),E,.0);N.append((E,R.uniform(-1,1),i*.62+.6))
    area((-3,-3,4),(0,0,1),2,110);area((0,3.4,3),(0,0,1.4),2,150,(1,.8,.5));area((0,.2,1.5),(0,-2,.4),1.2,45,(1,.9,.72))
    def upd(t):
        s=t*.55+.10*math.sin(t*4)
        for i,(a,b) in enumerate(K):
            z=(i*.72+s)%(4.32)-2.16
            for o,dz in((a,0),(b,-.32)):o.location.z=z+dz;h_=1.22-abs(z+dz);k=.25 if o is a else .025;o.scale.z=cl((h_+k)/(2*k),.0001,1);o.location.z-=math.copysign((1-o.scale.z)*k,z) if o.scale.z<1 else 0;o.hide_render=o.scale.z<.02
        for E,x,t0 in N:u=(t-t0)/1.6;E.location=(x*(.35+.75*cl(u)),.2-.8*cl(u),1.6+1.2*cl(u));k=sm(u/.2)*(1-sm((u-.75)/.25));E.scale=(max(k,.001),)*3
        d.rotation_euler=(.10+.05*math.sin(t*4),0,math.pi*.93);cq(t,1.5,8.2,2.2,1.25)
elif sc=='eyes':     # 一整面眼睛盯著你
    world(INK,.05);lights(420,120,60);bx(9,.2,9,mat('ew2',lin('#1B1613'),.8),(0,1.2,1));ir=mat('ir',GLD,.3);O=[]
    for i in range(-2,3):
        for j in range(5):
            E=empty((i*.70+(j%2)*.35-.17,.75,-.25+j*.66));B_(.30,EW,par=E,sub=4);B_(.165,ir,(0,-.178,0),(1,.80,1),4,E);B_(.09,EK,(0,-.262,0),(1,.6,1),3,E);O.append((E,R.uniform(0,.25)))
    d=dude((0,-1.6,0),MC,.26)
    def upd(t):
        p=lambda t:Vector((1.05*math.sin(t*1.25-1.2),-2.0,.15));x=p(t);d.location=(x.x,-2.0,hop(t*2.6,.09)-.15);d.rotation_euler=(0,0,.6*math.cos(t*1.25-1.2))
        for E,l in O:E.rotation_euler=(p(t-l)-E.location).to_track_quat('-Y','Z').to_euler()
        cq(t,.7,8.4,1.8,1.15)
elif sc in('talk','fight'):
    FL();lights();a=dude((-.78,0,0),MG,.42,.95);b=dude((.78,0,0),MC,.42,-.95);BB=[]
    def bub(x,s,m,k):
        E=empty((x,-.05,1.55));o=bx(1.0,.16,.56,m,par=E,bv=.16);c=cyl(.0,.26,m,(-s*.22,0,-.36),.12,16,par=E);[B_(.055,MK_ if m is not MK_ else MC,(i*.22,-.1,0),(1,.5,1),2,E) for i in(-1,0,1)] if k==0 else [bx(.62-.2*i,.02,.05,MK_,(-.1*i,-.09,.09-.18*i),E,.0) for i in(0,1)];return E
    A1=bub(-.62,1,MG,1);B1=bub(.62,-1,MC,0 if sc=='talk' else 1)
    def upd(t):
        p=(t%2.8)/2.8;f=sc=='fight';ga=sm(p/.10)*(1-sm((p-.44)/.08)) if not f else sm(t/.4);gb=sm((p-.5)/.1)*(1-sm((p-.92)/.07)) if not f else sm((t-.5)/.4);sh=.05*math.sin(t*31) if f else 0
        A1.scale=(max(.001,ga)*(1+(.12*sm(t/T*1.2) if f else 0)),)*3;B1.scale=(max(.001,gb)*(1+(.12*sm(t/T*1.2) if f else 0)),)*3;A1.location=(-.62+(.12*abs(math.sin(t*5)) if f else 0),-.05,1.55+sh);B1.location=(.62-(.12*abs(math.sin(t*5+1)) if f else 0),.05,1.55-sh+(.35 if f else 0))
        a.location.z=hop(t*3.2,.07)*(ga>.5);b.location.z=hop(t*3.2+.4,.07)*(gb>.5);a.rotation_euler=(0,.08*math.sin(t*6)*(ga>.5),.95);b.rotation_euler=(0,.08*math.sin(t*6)*(gb>.5),-.95);cq(t,1.0,8.3,2.0,1.15)
elif sc=='chunks':   # 零碎的東西打包成三塊
    FL();lights();O=[];cs=(MG,MC,MW)
    for i in range(10):
        k=0 if i<4 else 1 if i<7 else 2;j=i-(0,4,7)[k];O.append((bx(.34,.34,.34,cs[k],bv=.05),Vector((R.uniform(-1.5,1.5),R.uniform(-1.2,1.6),R.uniform(.5,2.9))),Vector(((k-1)*1.02+(j%2-.5)*.37,0,.62+(j//2)*.37)),Vector((R.uniform(0,6),R.uniform(0,6),R.uniform(0,6))),k))
    TR=[bx(.98,.62,.09,MK_,((k-1)*1.02,0,.38),bv=.03) for k in range(3)]
    def upd(t):
        for o,a,b,r,k in O:g=sm((t-1.3-k*.7)/1.0);o.location=(a+Vector((0,0,.12*math.sin(t*1.5+r.x)))).lerp(b,g);o.rotation_euler=(r+Vector((.4,.3,.5))*t)*(1-g)
        for k,o in enumerate(TR):o.location.z=.38*sm((t-.9-k*.7)/.6)-.06
        cq(t,1.1,8.6,2.4,1.3)
elif sc=='shatter':
    world(lin('#1A2028'),.35);lights(420,200,420);FL();gl=mat('gs',lin('#BFD3D6'),.08);gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.42;n=(9,10);J={(i,j):(((i+(R.uniform(-.38,.38) if 0<i<n[0] else 0))/n[0]-.5)*2.7,((j+(R.uniform(-.38,.38) if 0<j<n[1] else 0))/n[1])*2.9+.15) for i in range(n[0]+1) for j in range(n[1]+1)};O=[]
    for i in range(n[0]):
        for j in range(n[1]):
            q=[J[i,j],J[i+1,j],J[i+1,j+1],J[i,j+1]]
            for tr in((q[0],q[1],q[2]),(q[0],q[2],q[3])):
                cx=sum(p[0] for p in tr)/3;cz=sum(p[1] for p in tr)/3;me=D.meshes.new('s');V=[(p[0]-cx,y,p[1]-cz) for y in(-.02,.02) for p in tr];me.from_pydata(V,[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);me.materials.append(gl);o=obj(me);d_=Vector((cx-.1,0,cz-1.7));O.append((o,Vector((cx,0,cz)),d_,Vector((R.uniform(-2,2),R.uniform(-2,2),R.uniform(-2,2))),R.uniform(.6,1.4)))
    bl=B_(.2,GO)
    def upd(t):
        t1=1.0;bl.location=(-.1,2.4*(t1-t)*1.6,1.7+.05*math.sin(t)) if t<t1 else (-.1,-(t-t1)*.75,1.7-.05*(t-t1)**2)
        for o,p,d_,w,v in O:
            u=max(0,t-t1-d_.length*.16);k=1-math.exp(-u*1.2);o.location=p+Vector((d_.x*k*.9*v,-1.5*k*v/(1+d_.length),d_.z*k*.7*v-.10*u*u));o.location.z=max(.03,o.location.z);o.rotation_euler=w*u*.55
        cq(t,1.2,8.6,2.1,1.35)
elif sc=='stairs':
    FL();lights();n=15;P=[]
    for i in range(n):
        a=-1.9+i*.42;x,y,z=1.12*math.cos(a),1.12*math.sin(a)+.3,.12+i*.155;o=bx(.62,.46,.13,GO if i==n-1 else (MC if i%2 else MW),(x,y,z));o.rotation_euler=(0,0,a);P.append(Vector((x,y,z+.065)))
    cyl(.10,2.9,MK_,(0,.3,1.45));d=dude((0,0,0),MG,.2)
    def upd(t):
        f=cl((t-.2)/(T-.8))*(n-1);i=min(n-2,int(f));u=sm((f-i)*1.25);v=P[i].lerp(P[i+1],u);d.location=(v.x,v.y,v.z+.22*math.sin(math.pi*u));w=P[i+1]-P[i];d.rotation_euler=(0,0,math.atan2(w.y,w.x)+math.pi/2);cq(t,1.4,8.6,2.9,1.35)
elif sc=='veil':     # 無知之幕
    FL();lights(200,40,330);cm=mat('cm',lin('#8C6A3C'),.7,0,Sheen_Weight=.6);H_=[grid(90,16,lambda u,v:(0,0,0),cm) for _ in(0,1)];cyl(.04,3.8,GO,(0,-.9,2.85),rot=(0,math.pi/2,0));ds=[]
    for i,(m,r) in enumerate(((MC,.30),(MG,.42),(MW,.34),(MD,.26))):
        d=dude((-1.05+i*.70,.45,0),m,r);ds.append(d)
        if i==1:cyl(.17,.22,GO,(0,0,.88),.23,8,par=d)
        if i==0:cyl(.27,.03,MW,(0,0,.60),par=d);cyl(.16,.18,MW,(0,0,.69),par=d)
        if i==2:bx(.3,.3,.05,MK_,(0,0,.70),d)
    def upd(t):
        g=sm((t-1.3)/2.4);
        for s,o in zip((-1,1),H_):
            w=1.75*(1-.74*g)
            for k,v in enumerate(o.data.vertices):u=(k%91)/90;j=k//91/16;v.co=(s*(1.75-w*u),-.9+(.07+.07*g)*math.sin(u*46+j*.8+.5*math.sin(t*1.4))*(.5+.5*(1-j)),.04+j*2.78)
            o.data.update()
        for i,d in enumerate(ds):d.location.z=hop(max(0,t-3+i*.1)*1.6,.08);d.rotation_euler=(0,0,.25*math.sin(t*1.5+i))
        cq(t,.9,8.3,2.0,1.25)
elif sc=='sculpt':   # 把多餘的削掉
    FL();lights();n=9;s=.235;O=[];B_(.93,GO,(0,0,1.35),sub=5);mb_=mat('st',lin('#D9CDB8'),.85);cy_=box(1,1,1,[mb_],parts=[(0,0,0,s*.985,s*.985,s*.985,0)]);bx(1.5,1.5,.42,MW,(0,0,.21))
    for i in range(n**3):
        p=Vector((i%n-4,i//n%n-4,i//n//n-4))*s
        if p.length>.86 and (p.length<1.35 or max(map(abs,p))>.9):
            o=obj(cy_,'c',p+Vector((0,0,1.35)));O.append((o,o.location.copy(),.4+(1.05-p.z)*1.75+R.uniform(0,.7)-.35*(p.y<0),R.uniform(-1,1),Vector((R.uniform(-3,3),R.uniform(-3,3),0)),p))
    def upd(t):
        for o,l,t0,x,w,p in O:
            u=max(0,t-t0);o.location=l+Vector((p.x*.9*u+x*.3*u,p.y*.9*u,.6*u-2.6*u*u));o.rotation_euler=w*u;o.hide_render=o.location.z<-.2
        cq(t,1.4,8.4,2.4,1.25)
elif sc=='candle':
    w_=grid(30,30,lambda u,v:((u-.5)*9,2.2,v*8-1),mat('wl',lin('#3A2E24'),.95));FL();cyl(.30,1.35,mat('wx',lin('#EFE2C8'),.6,0,Subsurface_Weight=.0),(0,0,.80),n=64);cyl(.62,.07,GO,(0,0,.06),.55,64);cyl(.33,.12,GO,(0,0,.14),n=48);cyl(.014,.14,MK_,(0,0,1.53),n=8);f0=grid(24,24,lambda u,v:(0,0,0),emi(lin('#FFC463'),6));f1=grid(16,16,lambda u,v:(0,0,0),emi(lin('#FFF0C8'),11));l=D.lights.new('p','POINT');l.color=(1,.66,.32);l.shadow_soft_size=.09;lo=obj(l,'p');d=dude((-1.05,.25,0),MG,.3,-.9);area((-2.4,-4,2.4),(0,0,.8),1.5,60,(1,.82,.6));df=dust(40,((-1.6,1.6),(-1,1),(1.4,3)),emi(lin('#FFB65C'),3),.008)
    def upd(t):
        df(t*3);k=1+.10*math.sin(t*8.3)+.06*math.sin(t*19)
        for o,r,h_,n in((f0,.115,.52*k,24),(f1,.055,.27*k,16)):
            for i,v in enumerate(o.data.vertices):u=(i%(n+1))/n*math.tau;j=i//(n+1)/n;q=r*math.sin(math.pi*j**.62)**1.0*(1-.25*j);sw=.10*j*j*(math.sin(t*4.1)+.5*math.sin(t*9.7));v.co=(q*math.cos(u)+sw,q*math.sin(u),1.55+j*h_)
            o.data.update()
        l.energy=95*k;lo.location=(.03*math.sin(t*6),-.2,1.95);d.rotation_euler=(0,.03*math.sin(t*2),-.9);cq(t,1.0,8.0,2.0,1.3)
elif sc=='pages':    # 紙頁飄落（也當文字底）
    world(INK,.08);area((-3,-4,5),(0,0,1),3,480);area((3,2,2),(0,0,1),2,380,(1,.78,.45));pm=mat('pm',lin('#E9DCC0'),.85);ln=mat('ln',lin('#8A7B63'),.9);ME=[]
    for k in range(3):
        o=grid(10,12,lambda u,v:((u-.5)*.62,(v-.5)*.86,.09*math.sin(u*3+k)+.05*math.cos(v*4+k)),pm);ME.append(o.data);S.collection.objects.unlink(o)
        o=obj(D.meshes.new('l'));V=[];F=[]
        for r_ in range(9):
            y=.34-r_*.08;n=len(V)
            for i in range(9):u=.12+.76*i/8*(1 if r_%4<3 else .6);x=(u-.5)*.62;v=y/.86+.5;z=.09*math.sin(u*3+k)+.05*math.cos(v*4+k)+.004;V+=[(x,y,z),(x,y+.018,z)]
            F+=[(n+2*i,n+2*i+2,n+2*i+3,n+2*i+1) for i in range(8)]
        o.data.from_pydata(V,[],F);o.data.materials.append(ln);ME[-1]=(ME[-1],o.data);S.collection.objects.unlink(o)
    O=[]
    for i in range(46):E=empty();a,b=R.choice(ME);[setattr(obj(x),'parent',E) for x in(a,b)];y=R.uniform(-3.5,5);O.append((E,R.uniform(-1,1)*(8.5+y)*.24,y,R.uniform(0,1),R.uniform(.35,.7),R.uniform(0,6),Vector((R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(-.4,.4)))))
    def upd(t):
        for E,x,y,z,v,f_,w in O:h_=(8.5+y)*.46+.6;E.location=(x+.22*math.sin(t*1.1+f_),y,1+h_-((z*2*h_+v*t)%(2*h_)));E.rotation_euler=(1.2+f_+w.x*t,w.y*t+.5*math.sin(t+f_),w.z*t+f_)
        cam.lens=45;cam.shift_y=0;look((-.3+.6*t/T,-8.5,1),(0,0,1))
elif sc=='silk':     # 暗金絲綢（文字底）
    world(INK,.05);area((-3,-2,4),(0,0,0),2,330);area((3,3,2.5),(0,0,0),1.6,520,(1,.76,.4));sk=mat('sk',lin('#3B2C1B'),.32,.55);g=grid(150,190,lambda u,v:((u-.5)*8,(v-.5)*11,0),sk);bs=[v.co.copy() for v in g.data.vertices]
    def upd(t):
        for v,p in zip(g.data.vertices,bs):x,y=p.x,p.y;a=x*.9+y*.55+.6*math.sin(y*.7+t*.5);v.co.z=.30*math.sin(a*1.6+t*.9)+.12*math.sin(a*3.7-t*.7+x)+.16*math.sin(y*1.3-t*.5+x*.4)
        g.data.update();cam.lens=45;cam.shift_y=0;look((0,-3.2,7.2),(0,0,0))
elif sc=='anomaly':  # 一片方塊裡有一個不一樣
    FL();lights(330,110,170);O=[];cb=box(1,1,1,[MC],parts=[(0,0,0,.27,.27,.9,0)]);cg=box(1,1,1,[GO],parts=[(0,0,0,.27,.27,.9,0)])
    for i in range(-5,6):
        for j in range(13):g_=(i,j)==(1,4);O.append((bev(obj(cg if g_ else cb,'c',(i*.31,j*.31-1.6,0)),.025,2),g_,i,j))
    def upd(t):
        for o,g_,i,j in O:o.location.z=.05+.13*math.sin(i*.55+t*1.7)+.13*math.sin(j*.45+t*1.3) if not g_ else .1+1.05*sm((t-1.6)/1.5)+.04*math.sin(t*3)
        for o,g_,i,j in O:
            if g_:o.rotation_euler=(0,0,1.57*sm((t-1.6)/1.5))
        cam.lens=45;cam.shift_y=-.17;q=t/T;look((-1.4+1.3*q,-7.2+.5*q,4.2),(0,.2,.4))
elif sc=='coins':
    FL();lights();cm=cyl(.21,.055,GO,n=40);bv_=bev(cm,.008,2);cd=cm.data;S.collection.objects.unlink(cm);O=[];hs=(5,9,14,21,30);sq=[]
    for k,h_ in enumerate(hs):
        for j in range(h_):sq.append((j/h_+k*.10+R.uniform(0,.05),k,j))
    for r,(q,k,j) in enumerate(sorted(sq)):o=bev(obj(cd,'c'),.008,2);O.append((o,Vector(((k-2)*.55+R.uniform(-.014,.014),0,.03+j*.058)),.25+q*3.6,R.uniform(0,6)))
    d=dude((-1.0,-1.1,0),MC,.26,.0)
    def upd(t):
        for o,l,t0,r in O:u=cl((t-t0)/.38);o.location=l+Vector((0,0,2.4*(1-u*u)));o.rotation_euler=((1-u)*r*.5,(1-u)*r*.4,r);o.hide_render=u<=0
        d.location.x=-1.0+1.6*sm(t/T);d.location.z=hop(t*1.8,.06);d.rotation_euler=(-.15,0,math.pi+.4);cq(t,1.3,8.4,2.3,1.1)
elif sc=='float':    # 什麼都沒有，只剩「我在」
    world(lin('#0E1218'),.3);d=dude((0,0,0),MG,.42);rg=torus(1.15,.022,emi(lin('#FFD48A'),4),(0,.3,1.5),(math.pi/2,0,0));r2=torus(1.5,.008,emi(lin('#C9A25E'),2),(0,.5,1.5),(math.pi/2,0,0));area((-3,-3,3.5),(0,0,1.4),1.5,220);area((2,3,2),(0,0,1.4),2,320,(1,.78,.5));df=dust(130,((-2.2,2.2),(-3,3),(-1.5,4)),emi(CRM,1.4),.011)
    def upd(t):df(t);d.location=(.08*math.sin(t*.7),0,1.12+.13*math.sin(t*1.1));d.rotation_euler=(.22*math.sin(t*.6),.35*math.sin(t*.5),.9*math.sin(t*.45));k=1+.05*math.sin(t*1.6);rg.scale=(k,k,k);r2.rotation_euler=(math.pi/2+.35*math.sin(t*.5),.35*math.cos(t*.4),0);cq(t,.8,8.2,1.8,1.4)
elif sc=='mirror':
    FL();lights(200,120,170);mr=mat('mr',lin('#F2EEE4'),.015,1);E=empty((.45,1.0,1.35));E.rotation_euler=(0,0,-.38);bx(1.72,.09,2.5,MW,par=E,bv=.06);bx(1.5,.02,2.28,mr,(0,-.055,0),E,.0);d=dude((-.42,-.75,0),MG,.42,math.pi+.35);area((-1.2,-1.2,3.4),(-.2,-.2,.4),1.2,90)
    def upd(t):d.location=(-.42+.10*math.sin(t*.9),-.75,hop(max(0,t-2)*1.2,.10)*(2<t<5.3));d.rotation_euler=(0,.10*math.sin(t*1.3),math.pi*.86-.35+.25*math.sin(t*.8));cq(t,.9,8.2,2.1,1.2)
