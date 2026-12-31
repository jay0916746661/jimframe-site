"""六弦101 換大字新版：g69–g73。python3 g1.py <集> [s]"""
import sys,os,json,shutil
EPX=sys.argv[1];ST=len(sys.argv)>2;sys.argv=['c1','cf']
sys.path.insert(0,'/tmp/vv')

from phi_batch import *
from caps_g3 import CAP
META=json.load(open('/tmp/w/meta.json'));USED=[]
def ph(k,note=''):
    a,i=k.rsplit('/',1);c=[x for x in META[a] if x['file'].endswith(f'/{i}.jpg')][0];n=k.replace('/','_')
    p=f'/tmp/vv/s/{n}.jpg'
    if not os.path.exists(p):shutil.copy(c['file'],p)
    au=re.sub(r'\s*\(.*?\)|This Photo was taken by |Unknown author.*','',c['artist']).strip()[:26]
    lic='公有領域' if c['license'].lower().startswith(('public','pd')) else c['license']
    USED.append(dict(ep=EPX,key=k,title=c['title'],artist=c['artist'],license=c['license'],page=c['page'],note=note))
    return n,'｜'.join(x for x in (note,au,lic) if x)
def v(k,big,sub='',year='',note='',f=B,**q):
    n,cr=ph(k,note);q.setdefault('color',True);q.setdefault('tint',False);return f(n,big,sub,year,credit=cr,**q)
S={}
if EPX=='g69':S=[
 (0,v('g69_body/0','整片\n金色','第一把 Les Paul，一眼就要看起來很高級','','1952 年 Goldtop',first=True,fx=.4,fy=.4,crop=(0,0,.52,1))),
 (6.58,v('g69_les/0','LES PAUL','用吉他手的名字命名','1952','本人，1947 年',f=V,fx=.5,fy=.35,color=False)),
 (12.6,v('g69_bt/0','對手\n正熱賣','Fender 的 Telecaster','','約 1950 年的早期款',f=V,fx=.5,fy=.4,crop=(.12,0,.5,.62))),
 (18.36,v('g69_mim/0','他指定\n要金色','「這樣才襯得出品質」','','Goldtop，樂器博物館',f=V,fx=.5,fy=.6,crop=(.1,.3,.95,1))),
 (23.1,v('g69_p90/1','會變綠','旁人勸他別選金色','','1973 年改裝 Goldtop',f=V,fx=.5,fy=.6)),
 (28.7,T_('金色\n照用','母公司老闆莫里斯．柏林拍板','acc')),
 (33.1,v('g69_kal/2','藏楓木','另一個說法：不讓對手看出來','','Gibson 工廠，1936 年',f=V,fx=.55,fy=.4,color=False)),
 (39.08,v('g69_burst/2','換成\n紅漸層','舊款後來才被叫 Goldtop','1958','約 1959–60 年，Jimmy Page 的琴',f=V,fx=.42,fy=.6)),
 (45.14,v('g69_body/1','它在\n炫耀什麼','下次看到金色的 Les Paul','','1952 年 Goldtop',f=V,fx=.45,fy=.5))]
if EPX=='g70':S=[
 (0,v('g70_rus/0','不是六根\n是七根','俄羅斯吉他的標準配備','','俄羅斯七弦吉他',first=True,fx=.5,fy=.65,crop=(0,.35,1,1))),
 (5.04,v('g70_spb/1','第一本\n教本','聖彼得堡出版','1798','聖彼得堡，約 1799 年',f=V,fx=.45,fy=.5)),
 (9.84,v('g70_1854/0','開放 G','七根空弦一刷，就是一個和弦','','1854 年，莫斯科製七弦琴',f=V,fx=.5,fy=.45)),
 (14.94,v('g70_syc/0','西赫拉','把它發揚光大，原本是彈豎琴的','','1817 年肖像',f=V,fx=.5,fy=.35,color=False)),
 (20.28,N_(1000,'多首','他寫的七弦曲，很多在模仿豎琴','acc')),
 (24.96,v('g70_rus/1','六弦\n才少見','1917 年革命以前的俄羅斯','1917','七弦吉他',f=V,fx=.5,fy=.72)),
 (30.08,v('g70_vys/0','維索茨基','一直彈七弦，到 1980 年過世','','他的吉他，維索茨基博物館',f=V,fx=.42,fy=.36,crop=(.15,.12,.85,.62))),
 (36.55,v('g70_sev/3','來自\n俄羅斯','下次看到七根弦的木吉他','','俄羅斯吉他',f=V,fx=.5,fy=.5))]
if EPX=='g71':S=[
 (0,v('g71_dyer/1','多長\n一根手臂','豎琴吉他','','2010 年 NAMM 展',first=True,fx=.55,fy=.4,crop=(.15,0,.95,1))),
 (6.04,v('g71_hg/3','只能\n空彈','那排弦沒有琴格，專門負責低音','','豎琴吉他，1827 年',f=V,fx=.6,fy=.5)),
 (10.76,T_('克努森','挪威移民，拿到加低音弦的專利','acc','1898')),
 (17.98,v('g71_dyer/2','DYER','看上這個設計，賣到全美國','','左上：豎琴吉他，南達科他博物館',f=V,fx=.2,fy=.2,crop=(0,0,.55,.75))),
 (23.0,T_('LARSON\n兄弟','真正動手做的人，廣告從沒提過','ink')),
 (28.12,v('g71_hg/1','幾乎\n消失','紅了 20 多年','1930','豎琴吉他，加州樂器博物館',f=V,fx=.55,fy=.6)),
 (32.8,v('g71_sf/1','舊金山\n琴行','麥可．赫吉斯看到一把 1920 年代的 Dyer','1984','舊金山，1984 年',f=V,fx=.45,fy=.6)),
 (40.72,N_(350,'美元','用它寫出代表作 Because It\'s There','acc')),
 (45.42,v('g71_dyer/0','HARP\nGUITAR','下次看到吉他多一排弦','','2010 年 NAMM 展',f=V,fx=.5,fy=.45))]
if EPX=='g72':S=[
 (0,v('g72_65/0','消失\n50 年','最後在閣樓裡找到','','同型號，1965 年 Höfner',first=True,fx=.5,fy=.5)),
 (5.2,v('g72_ham/0','在漢堡\n買的','保羅．麥卡尼，小提琴形貝斯','1961','漢堡大自由街，約 1968 年',f=V,fx=.5,fy=.45,color=False)),
 (12.18,N_(30,'英鎊','這把貝斯很便宜，大約','acc')),
 (16.12,v('g72_btl/3','用它\n錄的','Love Me Do、She Loves You','','披頭四，1964 年 6 月',f=V,fx=.5,fy=.4,color=False)),
 (20.82,T_('被偷','倫敦，一台廂型車後面','ink','1972')),
 (25.74,v('g72_hof2/0','全球\n尋找','Lost Bass Project','2018','左：同型 Höfner 500/1',f=V,fx=.18,fy=.55)),
 (31.14,v('g72_hast/2','HASTINGS','英格蘭南岸，一戶人家的閣樓','','Hastings，1981 年',f=V,fx=.5,fy=.5)),
 (36.66,v('g72_attic/3','躺了\n約 20 年','連原本的琴盒都還在','','閣樓｜示意',f=V,fx=.5,fy=.45)),
 (41.86,v('g72_bw/0','差點\n找不回來','下次看到小提琴形的貝斯','','保羅與另一把 Höfner，2010 年',f=V,fx=.5,fy=.45,color=False))]
if EPX=='g73':S=[
 (0,v('g73_salon/1','本來\n只是展示品','結果被經銷商逼著量產','','White Falcon',first=True,fx=.5,fy=.55)),
 (5.3,T_('帶到\n樂器展','設計師吉米．韋伯斯特，芝加哥','ink','1954')),
 (12.5,v('g73_wf/3','全身\n白色','','','White Falcon',f=V,fx=.75,fy=.65,crop=(.4,.2,1,1))),
 (14.36,N_(24,'K 金','五金全部鍍上，邊條鑲金色亮片','acc')),
 (18.78,v('g73_rev/0','琴頭\n像翅膀','','','1995 年 White Falcon',f=V,fx=.5,fy=.25,crop=(.28,0,.72,.7))),
 (20.9,v('g73_cad/0','車頭\n裝飾','尾座的造型，像凱迪拉克','','Cadillac 車頭飾',f=V,fx=.42,fy=.5)),
 (24.1,T_('未來的\n吉他','他只想拿來當招牌','acc')),
 (28.1,v('g73_gr/2','反應\n太熱烈','Gretsch 決定真的生產','','NAMM 展，2007 年',f=V,fx=.45,fy=.4)),
 (32.02,N_(600,'美元','1955 年正式開賣，一把','acc')),
 (36.72,v('g73_wf/0','白色\n配金','下次看到，就知道它的身世','','White Falcon',f=V,fx=.5,fy=.5))]
D={k:(f'/tmp/w/{k}.mp4',d) for k,d in dict(g69=51.867,g72=49.8,g73=44.5).items()}
D['g70']=('/tmp/w/g70_a.m4a',43.65);D['g71']=('/tmp/w/g71_a.m4a',52.78)
if __name__=='__main__':
    src,du=D[EPX]
    render(EPX,hx('#D99A2B'),S,CAP[EPX],src,f'/tmp/w/out_{EPX}.mp4','THE GUITAR STORY 101',du,stills=f'/tmp/w/st_{EPX}.jpg' if ST else None)
    json.dump(USED,open(f'/tmp/w/src_{EPX}.json','w'),ensure_ascii=False,indent=1)
