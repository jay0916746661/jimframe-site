"""python3 jz_ep.py j87|j88|j89|j90|j91 [s]"""
import sys
EPX=sys.argv[1];ST=len(sys.argv)>2;sys.argv=['c1','cf'];sys.path.insert(0,'/tmp/vv')
from jz import *
from caps_j import CAP
def strings(F,t):
    g=C(F);q=g.c;ph=t%1.3
    for i in range(4):
        am=(34-i*5)*math.exp(-max(0,ph-i*.1)*1.6)*math.cos(t*38+i);q.new_path()
        for x in range(0,1081,16):(q.move_to if x==0 else q.line_to)(x,1010+i*44+am*math.sin(math.pi*x/1080))
        g.col(GOLD,.92);q.set_line_width(11-i*2);q.stroke()
def solenoid(F,t):
    g=C(F);q=g.c;b=t%.9;h=max(0,1-abs(b-.25)/.14)
    g.rect(150,800,330,190,hx('#2A3442'),1,14)
    for i in range(9):g.rect(172+i*34,786,18,218,GOLD if h>.2 else hx('#8A6A2A'),1,8)
    x=480+95*h;g.rect(300,874,x-300,42,CRM,1,8);g.dot(x+20,895,44,BUR,1)
    if h>.2:
        for i in range(3):q.new_path();q.arc(760,895,170+i*46,-.8,.8);g.col(GOLD,h*(.8-i*.22));q.set_line_width(9);q.stroke()
    s=1+.05*h;q.save();q.translate(745+6*h*math.sin(t*60),900);q.scale(s,s);poly_(q,[(-105,130),(-70,-60),(-34,-120),(34,-120),(70,-60),(105,130)]);g.col(TEA,1);q.fill();g.rect(-125,118,250,30,TEA,1,14);g.dot(0,170,24,CRM,1);q.restore()
    g.tx('線圈通電',315,1080,46,GOLD,BK,al=.5);g.tx('小槌敲下去',700,1130,46,CRM,BK,al=.5)
def pluck(F,t):
    wall(F,t)
NR='Ron Carter，2009 年｜Marek Lazarski｜CC BY-SA 4.0'
J89=[(0,P('j89_rc/0',H('貝斯大師\n走進嘻哈','',y=430,mx=150),NR,fx=.45,fy=.2,z0=1.0,z1=1.14)),
(3.68,P('j89_rc/1',H('RON CARTER','曾在 Miles Davis 五重奏',y=430,mx=160),'Ron Carter 三重奏，2019 年｜U.S. Embassy Brasilia｜公有領域',fx=.55,fy=.27,z0=1.1,z1=1.4)),
(7.98,P('j89_tcq/3',H('嘻哈團找上他','A Tribe Called Quest','1991',y=535,mx=150),'A Tribe Called Quest 現場｜Charice L.｜CC BY-SA 2.0',fx=.42,fy=.4,z0=1.0,z1=1.15,dx=.08)),
(12.56,D(lowend,H('第二張專輯','The Low End Theory',y=430,mx=170))),
(17.76,D(fader,H('重心在貝斯','',y=430,mx=170))),
(20.44,D(beep,H('他的條件','據說，只限他彈的那首歌',y=430,mx=180))),
(24.86,P('j89_rc/0',H('真的大貝斯','不是取樣，是現場彈',y=430,mx=165),NR,fx=.62,fy=.5,z0=1.35,z1=1.15,post=strings)),
(28.38,P('j89_tcq/0',H('爵士嘻哈經典','',y=430,mx=150),'A Tribe Called Quest，Berkeley｜man pikin｜CC BY 2.0',fx=.5,fy=.5,z0=1.2,z1=1.0)),
(31.76,D(lambda F,t:stack(F,t+3.4),H('錄音最多','金氏世界紀錄，爵士貝斯手',y=430,mx=180))),
(36.4,P('j89_mic/1',H('聽嘻哈時\n留意貝斯','',y=430,mx=150),'錄音室麥克風｜Shixart1985｜CC BY 2.0',fx=.45,fy=.55,z0=1.15,z1=1.0,post=strings))]
NO='Orchestrion，2010 年巴塞隆納｜Dennis AB｜CC BY-SA 2.0';NT='Orchestrion，2010 年德州｜Steve Rainwater｜CC BY-SA 2.0'
J90=[(0,P('j90_orc/0',H('一把吉他\n一整團機器','',y=430,mx=145),NO,fx=.48,fy=.5,z0=1.35,z1=1.0,tone=.2)),
(3.92,P('j90_orc/1',H('PAT METHENY','美國爵士吉他手',y=430,mx=155),NT,fx=.44,fy=.36,z0=1.1,z1=1.35,tone=.25)),
(8.34,D(roll,H('會自己彈的琴','小時候在外公家看到',y=430,mx=155))),
(12.62,P('j90_pp/0',H('童年的記憶','做成了 Orchestrion','2010',y=535,mx=170),'自動鋼琴紙捲｜Draconichiaro｜CC BY-SA 4.0',fx=.5,fy=.5,z0=1.3,z1=1.0)),
(17.14,P('j90_orc/0',H('但沒有樂手','全是真的樂器',y=430,mx=170),NO,fx=.5,fy=.35,z0=1.4,z1=1.4,dx=.6,tone=.15)),
(22.54,D(solenoid,H('電磁和氣動','由他的吉他控制',y=430,mx=165))),
(26.7,D(pluck,H('彈一個音','整面牆跟著響',y=430,mx=180))),
(30.66,P('j90_orc/1',H('世界巡迴','',y=430,mx=180),NT,fx=.6,fy=.45,z0=1.0,z1=1.12,dx=-.3,tone=.25)),
(33.84,D(lambda F,t:[medal(F,t-.2-i*.17,150+(i%4)*250,690+(i//4)*200,72,str(i+1),(GOLD,TEA,SKY)[i%3]) for i in range(12)],H('十二種類別','他拿過的葛萊美獎',y=430,mx=165))),
(37.76,P('j90_pm/0',H('想起這支\n機器樂團','',y=430,mx=150),'Pat Metheny｜PaulCHebert｜CC BY-SA 4.0',fx=.42,fy=.3,z0=1.0,z1=1.15))]
S={'j89':J89,'j90':J90}
try:from jz_ep2 import S2;S.update(S2)
except ImportError:pass
from jz_ep3 import S3,DU3
S.update(S3);S=S[EPX];DU={'j87':42.333333,'j88':46.066667,'j89':43.6,'j90':43.9,'j91':43.3,**DU3}[EPX];N_={'j87':87,'j88':88,'j89':89,'j90':90,'j91':91,'j93':93,'j95':95,'j98':98}[EPX]
if __name__=='__main__':render('x',GOLD,S,CAP[EPX],f'/tmp/w/q_jazz_ep{N_}.mp4',f'/tmp/w/out_{EPX}.mp4','JAZZ 101',DU,stills=f'/tmp/w/st_{EPX}.jpg' if ST else None)
