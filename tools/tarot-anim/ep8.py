from kit2 import *

R = rgba(ink('T04-Emperor'))
back = cv2.resize(BK,(862,1420))
heads = [(177,818,105,104),(728,806,102,99),(181,176,75,99),(709,177,72,97)]

# Coordinates below are relative to (0,1450) on the 2000 px plate.
a81 = e1.P5
king = Fig(a81[1450:],82,0,912,1148)
king.part([(131,936),(138,895),(131,830),(143,788),(165,771),(190,781),
           (222,833),(235,839),(252,829),(249,891),(208,897),(173,925)],(245,855),False)
king.part([(305,828),(325,851),(343,846),(355,807),(381,789),(407,797),
           (421,830),(425,897),(444,941),(400,928),(358,911),(322,909)],(321,858),False)
king.part([(740,54),(851,54),(852,249),(803,257),(784,518),(765,498),
           (778,251),(739,243)],(774,537),False)
king.part([(755,577),(780,576),(784,680),(744,680)],(774,537),False)
king.part([(458,892),(469,871),(515,868),(520,895),(547,923),(524,986),
           (535,1016),(494,998),(486,980),(484,928)],(513,895),False)

def old(w=0,r=0,b=0):
    a = king.base()
    for i,angle in enumerate((w,-w,r,r,b)):
        a = king.draw(a,i,angle)
    return frame_card(a)

still = old()
def trim(f):
    f[:110] = BG[:110]
    f[1440:] = BG[1440:]

def s1(f,t,d):
    u = t/d
    flip(f,R,back,540,775,.85,S(u/.57))
    for i in range(4):
        a = E((u-.54-i*.092)/.12)
        if a:
            cv2.circle(f,(450+60*i,1410),int(12*a),RED,-1)
    trim(f)

def s2(f,t,d):
    u = t/d
    g = S((u-.13)/.62)
    crop_zoom(f,R,431,315+497*g,1.43-.23*g)
    y = int(800+98*sin(pi*g))
    h = int(128+47*g)
    for p in (f[110:y-h],f[y+h:1440]):
        p[:] = .26*p+.74*np.array(CARD,'f4')
    for k in (-1,1):
        cv2.line(f,(0,y+k*h),(1079,y+k*h),GOLD,5)
    trim(f)

def find_heads(f,y,z,times):
    crop_zoom(f,R,431,y,z)
    for i,(x0,y0,rx,ry) in enumerate(heads):
        a = times[i]
        if a<=0:
            continue
        x,y1 = 540+(x0-431)*z,800+(y0-y)*z
        ring(f,x,y1,rx*z,ry*z,S(a))
        q = E((a-.65)/.35)
        if q:
            cx = int(x+(1 if i%2==0 else -1)*rx*z)
            cy = int(y1-ry*z*.83)
            cv2.circle(f,(cx,cy),int(39*q),RED,-1)
            text(f,str(i+1),cx,cy,B(53),CARD,q)
    trim(f)

def s3(f,t,d):
    u = t/d
    find_heads(f,812,1.2,[(u-.03)/.32,(u-.51)/.32,0,0])

def s4(f,t,d):
    u = t/d
    g = S(u/.39)
    find_heads(f,812-340*g,1.2-.12*g,[1,1,(u-.38)/.22,(u-.69)/.22])

def s5(f,t,d):
    u = t/d
    g = S(u/.34)
    if g<.5:
        flip(f,still,R,540,830,.83,g)
    else:
        flip(f,old(r=6*sin(4*pi*u)),R,540,830,.89,g)
    text(f,'1781',540,193,T1(108),RED,E((u-.17)/.2))
    trim(f)

def s6(f,t,d):
    u = t/d
    g = S(u/.31)
    im = old(w=18*sin(6*pi*u)*sin(pi*u))
    crop_zoom(f,im,461-211*g,620+279*g,.89+1.38*g)
    trim(f)

def s7(f,t,d):
    u = t/d
    g = S((u-.27)/.39)
    b = 21*sin(pi*S((u-.44)/.54))**2
    im = old(r=4*sin(2*pi*u),b=b)
    crop_zoom(f,im,500+42*g,282+585*g,1.68+.16*g)
    trim(f)

def s8(f,t,d):
    u = t/d
    g = S((u-.16)/.53)
    flip(f,R,still,540,815,.94-.12*g,g)
    text(f,'1909',540,161,T1(83),RED,E((g-.5)*2))
    trim(f)

def s9(f,t,d):
    u = t/d
    for i,(im,year,z) in enumerate(((still,'1781',.53),(R,'1909',.55))):
        k = 2*i-1
        a = E((u-.17*i)/.42)
        x = 540+k*(256+560*(1-a))
        put(f,im,x,785,z,12*k*(1-a))
        text(f,year,x,294,T1(82),INK,a)
    text(f,'？',540,1327,T1(123),RED,E((u-.57)/.23))
    trim(f)

SC=[
(s1,3.2,'這張塔羅牌，藏了四隻公羊。','Four rams are hiding in this card.',M09),
(s2,3.7,'先別看他的臉，看看兩邊的扶手。','Skip his face. Look at the armrests.',M09),
(s3,2.8,'左邊一顆，右邊一顆。','One on the left, one on the right.',M09),
(s4,3.6,'再往上看，椅背還藏了兩顆。','Look up. Two more on the throne.',M09),
(s5,5.0,'但是一七八一年的皇帝，身邊是另一種動物。','In 1781, a different animal kept him company.','1909 設計 Pamela Colman Smith → 1781 Monde primitif（Wellcome Collection）｜公有領域'),
(s6,3.8,'他的盾牌上，有一隻展翅的老鷹。','An eagle spreads its wings on his shield.',M81),
(s7,3.5,'而且他側著身，還翹著腳。','He sits sideways with his legs crossed.',M81),
(s8,4.6,'到了一九零九年，他整個人轉過來面對你。','By 1909, he turns to face you.','1781 Monde primitif（Wellcome Collection）→ 1909 設計 Pamela Colman Smith｜公有領域'),
(s9,3.9,'你覺得哪一個，看起來比較有威嚴？','Which one looks more commanding?',MB)]
_b=[SC]
def draw(k,t): _b[0]=SC;return _d(k,t)
_d=mk(_b)
