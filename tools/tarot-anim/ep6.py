from kit2 import *

# GP1021. Plate coordinates are relative to (1030,125). T00 is unscaled.
class Rig:
    def __init__(self, a):
        self.paper = a.copy()
        self.layers = {}

    def cut(self, name, pivot, points):
        q = np.int32(points).reshape(-1,2)
        x,y,w,h = cv2.boundingRect(q)
        m = np.zeros((h,w),'u1')
        cv2.fillPoly(m,[q-(x,y)],1)
        src = self.paper[y:y+h,x:x+w]
        self.layers[name] = (pivot,x,y,src*m,m)
        src[m>0] = 0

    def move(self, a, name, angle, dx=0, dy=0, solid=False, art=None):
        p,x,y,line,m = self.layers[name]
        if art is not None:
            line,m = art
        M = cv2.getRotationMatrix2D(p,float(angle),1)
        M[:,2] += M[:,:2] @ (x,y) + (dx,dy)
        h,w = m.shape
        corners = M @ np.float32([[0,w,w,0],[0,0,h,h],[1,1,1,1]])
        l,b = np.maximum(0,np.floor(corners.min(1)).astype(int)-2)
        r,c = np.minimum(a.shape[::-1],np.ceil(corners.max(1)).astype(int)+2)
        M[:,2] -= (l,b)
        dst = a[b:c,l:r]
        size = (int(r-l),int(c-b))
        if solid:
            dst *= 1-cv2.warpAffine(m.astype('f4'),M,size)
        np.maximum(dst,cv2.warpAffine(line,M,size),out=dst)

A = Rig(e1.P5[125:1325,1030:1830])
A.paper[:40] = A.paper[1156:] = A.paper[:,773:] = 0
A.cut('bag',(567,301),[521,220,614,223,610,278,646,241,680,268,670,330,
    611,325,645,384,604,420,538,412,513,365,540,314,549,292,530,266])
A.cut('arm',(225,463),[208,438,236,442,235,479,266,475,266,506,170,583,
    115,598,425,1082,395,1102,103,607,119,636,43,610,50,540,126,538,180,489])
A.cut('pawHead',(585,767),[504,700,563,674,594,652,603,653,622,657,
    642,747,618,777,553,767,546,752,516,741])
A.cut('hind',(677,922),[647,922,697,901,720,935,696,1053,668,1119,
    629,1114,672,1042,647,983])
# Restore the shin outlines crossed by the cane.
cv2.line(A.paper,(284,880),(278,916),1.,3)
cv2.polylines(A.paper,[np.int32([(351,932),(350,969),(341,985),(331,1000)])],False,1.,3)
A.cut('boot',(309,868),[287,853,356,883,354,991,307,1046,310,1111,
    278,1112,245,1099,167,1108,163,1072,206,1070,245,1048,259,1014,272,944,274,896])
A.cut('stride',(487,834),[440,796,505,828,572,890,595,988,645,1054,
    636,1074,609,1078,566,1111,510,1113,511,1091,548,1078,560,1037,439,868])
Z = Rig(ink('T00-Fool'))
Z.cut('rose',(669,464),[663,450,682,436,699,430,724,410,697,398,
    709,368,726,373,722,335,790,334,798,401,765,411,791,423,774,469,
    699,463,683,485,670,472])
Z.cut('face',(418,347),[373,286,407,216,452,209,503,260,521,341,
    473,355,444,341,440,357,391,361,383,326])
Z.cut('heel',(393,956),[365,960,425,957,437,1058,327,1102,
    312,1092,319,1077,356,1050,370,1030])
Z.cut('dog',(711,1065),[643,913,658,884,722,903,742,943,716,957,
    715,985,752,1033,772,1052,780,1042,799,1054,803,1076,783,1083,
    797,1185,751,1196,753,1171,724,1176,718,1157,739,1157,708,1077,
    672,1074,626,1047,596,1053,560,1051,559,1032,604,1016,575,985,
    532,971,542,952,598,966,622,986,641,978,649,949,668,942])
_,ox,oy,dogline,dogmask = Z.layers['dog']
D = Rig(dogline)
D.cut('muzzle',(688-ox,960-oy),np.int32([
    (642,917),(654,884),(742,884),(742,953),(716,965),(647,960)])-(ox,oy))
# Continue the boot and rock contours hidden by the jumping dog.
for path in [[(562,956),(563,983),(556,1003)],[(598,968),(586,986),(587,1012)],
             [(564,1046),(602,1041),(646,1037)],[(712,1079),(773,1079),(798,1075)],
             [(715,1160),(756,1158),(794,1151)]]:
    cv2.polylines(Z.paper,[np.int32(path)],False,1.,4)

def antique(q, bite=0):
    a = A.paper.copy()
    g = sin(q)
    A.move(a,'boot',-6*g,0,-5*max(g,0))
    A.move(a,'stride',4*g,0,6*min(g,0),True)
    A.move(a,'hind',-7*g)
    A.move(a,'arm',3.3*g,solid=True)
    A.move(a,'bag',12*sin(q-.7))
    A.move(a,'pawHead',-5*g-14*bite,-31*bite,6*bite,True)
    return a

def modern(jump=0, look=0, step=0, nod=0, flower=None):
    a = Z.paper.copy()
    Z.move(a,'rose',-17+25*(look if flower is None else flower))
    Z.move(a,'face',7-12*look)
    Z.move(a,'heel',-10*step,-9*step,-4*step,True)
    dog = D.paper.copy()
    D.move(dog,'muzzle',nod-6*jump)
    Z.move(a,'dog',-7*jump,-16*jump,-94*jump,True,(dog,dogmask))
    return a

def detail(f,a,x,y,z,cy=790):
    M = np.float32([[z,0,540-x*z],[0,z,cy-110-y*z]])
    f[110:1440] = rgba(cv2.warpAffine(a,M,(W,1330)))

def leap(u):
    return max(0,sin(4*pi*u-.35))**2

def s1(f,t,d):
    u=t/d
    detail(f,antique(4*pi*u,leap(u)),582,831,2.42,760)
    ring(f,520,483,207,188,(u-.12)*5)
    stamp(f,'老虎？',300,1160,113,8,(u-.69)*9)

def s2(f,t,d):
    u=t/d
    a=frame_card(antique(2*pi*u))
    put(f,a,540,844,.83,-8*(1-S(u*2.6)))
    text(f,'1781',540,222,T1(116),RED,E(u*4))
    ring(f,605,400,39,34,(u-.48)*5)

def s3(f,t,d):
    u=t/d
    q=6*pi*u
    put(f,frame_card(antique(q)),620-160*S(u),764+8*cos(2*q),.95,0)

def s4(f,t,d):
    u=t/d
    snap=S((u-.16)*6)-S((u-.46)*6)+S((u-.7)*7)
    detail(f,antique(4*pi*u,snap),502,785,2.05)
    ring(f,503,659,112,105,(u-.74)*6)

def s5(f,t,d):
    u=t/d
    a=antique(3*pi*u,leap(u))
    put(f,frame_card(a[627:1150,276:771]),540,812,1.42,-2)
    text(f,'老虎',540,234,T1(118),INK,E((u-.12)*5))
    stamp(f,'後悔',540,1266,94,-5,(u-.62)*11)

def s6(f,t,d):
    u=t/d
    v=S((u-.27)*2)
    z=.72+1.04*v
    a=modern(leap(u-.15),1,0,4*sin(6*pi*u))
    detail(f,a,423+178*v,701+239*v,z,844)
    text(f,'1909',540,223,T1(108),RED,1-min(1,v*7))
    ring(f,696,844-166*leap(u-.15),155,174,(u-.77)*6)

def s7(f,t,d):
    u=t/d
    rise=S((u-.08)*2.7)
    sky=S((u-.46)*2.5)
    a=modern(0,sky,flower=rise)
    detail(f,a,578-113*sky,358,1.31)
    ring(f,540+(735-578+113*sky)*1.31,775,92,100,(u-.35)*6)

def s8(f,t,d):
    u=t/d
    v=S((u-.38)*2)
    detail(f,modern(leap(u),1,v),516-87*v,836,1.40)
    ring(f,540+(154-516+87*v)*1.40,1041,95,85,(u-.76)*6)

def s9(f,t,d):
    u=t/d
    v=S((u-.48)*4)
    a=modern(leap(u)*(1-v),1,.65,10*v*sin(8*pi*u))
    put(f,frame_card(a[663:1265,38:815]),540,850,1.1,0)
    text(f,'陪他？',300,302,T1(99),INK,E(u*5))
    text(f,'警告他？',758,302,T1(99),RED,v)
    ring(f,825,818,88,94,(u-.71)*6)

SC=[(s1,4.8,'愚者牌上的這隻動物，兩百多年前，有人說牠是老虎。','Over 200 years ago, someone called it a tiger.',M81),
(s2,2.8,'你看這張一七八一年的版畫。','Look at this 1781 engraving.',M81),
(s3,3.0,'男人背著包袱，正拚命往前走。','Bundle on his shoulder, he hurries on.',M81),
(s4,3.2,'後面有隻動物，直接往他身上咬。','An animal bites him from behind.',M81),
(s5,4.2,'書的作者說，那是一隻老虎，代表他的後悔。','The author called it a tiger, a sign of remorse.',M81),
(s6,3.8,'在一九零九年的版本裡，牠是一隻小狗。',"In the 1909 design, it's a little dog.",M09),
(s7,3.8,'男人手上多了一朵玫瑰，抬頭看著天空。','Now he holds a rose and looks up at the sky.',M09),
(s8,3.6,'小狗在旁邊跳，他卻快走到懸崖邊了。','The dog leaps as he nears the cliff edge.',M09),
(s9,3.8,'你覺得牠是在陪他，還是在警告他？','Keeping him company or warning him?',M09)]
_b=[SC]
def draw(k,t): _b[0]=SC;return _d(k,t)
_d=mk(_b)
