"""GP1022 節制 | tarot-anim, 1080 x 1920, 30 fps."""
from kit2 import *

WATER=(52,112,168)
modern = ink('T14-Temperance')
print(modern.shape,P9.shape) if (modern.shape!=(1427,865) or P9.shape!=(2808,2000)) else None
card = rgba(modern)
old = frame_card(P9[176:1280,98:912])
# Original page coordinates. Keep both arms and the hair in front.
angel = Fig(P9,98,176,912,1280)
left = [(238,396),(236,181),(367,181),(427,278),(409,309),
        (386,329),(367,366),(307,369),(260,397)]
right = [(564,388),(611,389),(621,302),(658,259),(740,255),
         (825,388),(907,741),(851,747),(728,625),(739,582),
         (732,567),(703,532),(661,499),(622,447)]
for pts,pivot in [(left,(377,354)),(right,(618,426))]:
    angel.part(pts,pivot,False)

def stream(f,a,b,t,reach=1,width=10,bow=0):
    # Moving highlights follow the same curved path as the jet.
    x,y = a
    dx,dy = b[0]-x,b[1]-y
    def point(v):
        return (round(x+dx*v+bow*v*(1-v)+3*sin(25*v-9*t)*sin(pi*v)),
                round(y+dy*v))
    if reach<=0: return
    q = np.array([point(i*reach/64) for i in range(65)],'i4')
    cv2.polylines(f,[q],False,WATER,width,cv2.LINE_AA)
    for j in range(6):
        v = (t*1.2+j/6)%1
        if v<reach:
            cv2.line(f,point(v),point(min(v+.065,reach)),CARD,max(2,width//3))

def s1(f,t,d):
    u = S((t/d-.19)/.47)
    flip(f,old,card,540,884,.70,u)
    for n,v in [('14',-u),('13',1-u)]:
        text(f,n,540,260+130*v,T1(176),RED,1-abs(v))
    ring(f,699,535,69,41,(t/d-.67)*4)

def s2(f,t,d):
    u = S(t/d/.42)
    x,y = 540,776+35*(1-u)
    z = .83
    put(f,card,x,y,z)
    def pos(a,b): return x+(a-432.5)*z,y+(b-713.5)*z
    stream(f,pos(497,473),pos(375,597),t,S(t/d*4),8)
    ring(f,*pos(393,56),81,36,(t/d-.31)*3)
    if t/d>.55:
        cv2.rectangle(f,(788,218),(1004,365),CARD,-1)
        text(f,'14',896,289,T1(112),RED,E((t/d-.55)*5))

def s3(f,t,d):
    p = t/d
    u = S((p-.18)/.43)
    z = .42+.66*u
    x,y = 1000-498*u,1404-712*u
    m = np.float32([[z,0,540-x*z],[0,z,655-y*z]])
    f[110:1440] = cv2.warpAffine(PAGE,m,(1080,1330),borderValue=CARD)
    def pos(a,b): return 540+(a-x)*z,765+(b-y)*z
    stream(f,pos(364,690),pos(561,787),t,S((p-.43)*5),9)
    ring(f,*pos(732,227),92,46,(p-.72)*5)
    cv2.rectangle(f,(36,195),(295,310),CARD,-1)
    text(f,'1781',165,250,T1(88),RED,E(p*7))

# A ceramic pitcher drawn in local coordinates about the lip.
def jug(f,x,y,angle,scale,level=0):
    r = math.radians(angle)
    def pt(a,b):
        return round(x+scale*(a*cos(r)-b*sin(r))),round(y+scale*(a*sin(r)+b*cos(r)))
    def line(points,c,w):
        cv2.polylines(f,[np.array([pt(*p) for p in points],'i4')],False,c,w)
    def oval(a,b,w,h,c,edge=0):
        cv2.ellipse(f,pt(a,b),(round(w*scale),round(h*scale)),angle,0,360,c,edge or -1)
    handle = [(74+105*sin(i*pi/36),52+182*i/36) for i in range(37)]
    line(handle,INK,37)
    line(handle,GOLD,23)
    contour = [(94,0),(72,35),(65,82),(80,106)]
    contour += [(80+57*sin(v*pi)-17*v,106+205*v) for v in np.linspace(0,1,80)]
    contour += [(61,324),(78,339),(78,353)]
    body = contour+[(-a,b) for a,b in contour[::-1]]
    cv2.fillPoly(f,[np.array([pt(*p) for p in body],'i4')],RED)
    line(body+[body[0]],INK,7)
    for h,w in [(45,68),(65,64),(147,108),(237,118),(251,112),(333,68)]:
        line([(-w,h-6),(0,h+3),(w,h-6)],GOLD,7)
    line([(i*23-92,180+24*(i%2)) for i in range(9)],CARD,6)
    for i in range(-3,4):
        oval(i*23,218 if i%2 else 168,4,4,CARD)
    line([(-80,115),(-103,151),(-114,197)],CARD,5)
    oval(0,0,98,27,GOLD)
    oval(0,0,98,27,INK,6)
    oval(0,0,81,16,INK)
    if level>0: oval(0,7-6*level,73,11*level,WATER)

def s4(f,t,d):
    p = t/d
    text(f,'義大利',540,264,T1(92),INK,E(p*6))
    text(f,'15 世紀',540,392,T1(70),RED,E(p*5))
    for i in range(2):
        u = S((p-.0-.27*i)/.36)
        if u>0:
            jug(f,305+445*i,719+140*(1-u)-28*sin(pi*u),(-1)**i*25*(1-u),1.23*u)
    cv2.line(f,(540-round(441*S(p*2)),1170),(540+round(441*S(p*2)),1170),SUB,4)

def s5(f,t,d):
    p = t/d
    u = S(p/.36)
    v = S(p/.24)
    a = (305+135*u+97*sin(pi*u),719-96*u-223*sin(pi*u)+6*sin(t*4))
    b = (750-104*v,719+217*v)
    jug(f,*a,112*u+3*u*sin(t*3),1.23-.23*u)
    jug(f,*b,-8*sin(pi*v),1.23-.03*v,S((p-.44)/.48))
    stream(f,a,b,t,S((p-.29)/.17),23,109)
    if p>.46:
        for i in range(5):
            q = ((p-.46)*4+i/5)%1
            cv2.circle(f,(646+round((i-2)*49*q),936-round(235*q*(1-q))),6,WATER,-1,cv2.LINE_AA)

def s6(f,t,d):
    u = S(t/d/.54)
    body = angel.base()
    for i,sign in enumerate((1,-1)):
        mask,pivot = angel.p[i]
        m = cv2.getRotationMatrix2D(tuple(map(float,pivot)),
                                    sign*(22*(1-u)+6*sin(4*t)*u),.06+.94*u)
        wing = cv2.warpAffine(angel.a*mask,m,(angel.w,angel.h))
        if i == 1:
            # Occlude the moving feathers behind the foreground arm.
            cv2.fillPoly(wing,[np.int32([(466,222),(523,257),(605,357),(639,404),(610,524),(460,524)])],0)
        body = np.maximum(body,wing)
    put(f,frame_card(body),540,773,.99)
    stream(f,(400,735),(595,831),t,1,10)

def s7(f,t,d):
    p = t/d
    u = S((p-.06)/.42)
    z = .82+1.29*u
    x,y = 432.5-16.5*u,713.5+405*u
    m = np.float32([[z,0,540-x*z],[0,z,662-y*z]])
    f[110:1440] = cv2.warpAffine(card,m,(1080,1330),borderValue=CARD)
    cx,cy = round(540+(416-x)*z),round(772+(1152-y)*z)
    if p>.34:
        for i in range(4):
            v = ((p-.34)*1.9+i/4)%1
            if v>(p-.34)*1.9: continue
            rx = round((21+153*v)*z)
            cv2.ellipse(f,(cx,cy),(rx,round(rx*.21)),0,0,360,WATER,max(2,round(11*(1-v))))
    if p>.48:
        f[1140:1440] = BG[1140:1440]
        text(f,'1909',540,1270,T1(114),RED,E((p-.48)*6))

def s8(f,t,d):
    u = S((t/d-.04)/.5)
    put(f,old,540,835,.88)
    # Magnify only the authentic type from the page.
    x,y = 540+200*u,795-401*u
    yy,xx = np.mgrid[-142:143,-142:143].astype('f4')
    a,b = round(x),round(y)
    part = f[b-142:b+143,a-142:a+143]
    lens = cv2.remap(f,a+xx/2.3,b+yy/2.3,cv2.INTER_LINEAR)
    inside = xx**2+yy**2<142**2
    part[inside] = lens[inside]
    cv2.line(f,(a+97,b+97),(a+206,b+206),INK,29)
    cv2.circle(f,(a,b),142,RED,12)
    text(f,'13',253,219,T1(111),RED,E((t/d-.56)*5))

def s9(f,t,d):
    p = t/d
    for i,(label,x) in enumerate([('刻錯了？',282),('故意的？',798)]):
        u = E((p-.04-.32*i)/.22)
        text(f,label,x,1030+92*(1-u),T1(91),INK if i else RED,u)
        if u>0: cv2.line(f,(x-174,1112),(x-174+round(348*u),1112),GOLD,6)
    put(f,frame_card(P9[178:264,645:819],24),540,576,3.55,5*sin(2*pi*p))
    text(f,'你猜猜看',540,1290,T1(78),RED,E((p-.69)*5))

SC=[
    (s1,3.0,'這張塔羅牌，居然少了一號。','This tarot card is one number short.',MB.replace('左 ','').replace('右 ','')),
    (s2,3.1,'現在的節制牌，排第十四張。','Today, Temperance is number 14.',M09+'｜水流為後製'),
    (s3,6.1,'可是翻開一七八一年的書，同一個倒水的人，頭上寫著十三。','In a 1781 book, the same figure bears a 13.',M81+'｜水流為後製'),
    (s4,5.0,'再往前三百年，義大利的畫家，已經畫了兩個水壺。','Three centuries earlier, Italian artists drew two jugs.','示意圖'),
    (s5,2.9,'一個往下倒，另一個接住。','One pours. The other catches the water.','示意圖'),
    (s6,3.2,'後來，這個人還長出了翅膀。','Later, the figure grew wings.',M81+'｜動作與水流為後製'),
    (s7,4.2,'到了一九零九年，一隻腳還踩進了水裡。','By 1909, one foot was in the water.',M09+'｜漣漪為後製'),
    (s8,3.0,'可是那個十三，是怎麼來的？','But where did that 13 come from?',M81),
    (s9,3.8,'是刻錯了，還是故意的？你猜猜看。','An engraving error or a choice? What do you think?',M81)]
_b=[SC]
def draw(k,t): _b[0]=SC;return _d(k,t)
_d=mk(_b)
