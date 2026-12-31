"""咖啡101 換大字新版 第三批：ep58 ep75。python3 c3.py <集> [s]"""
import sys,os,json,shutil
EPX=sys.argv[1];ST=len(sys.argv)>2;sys.argv=['c1','cf']
sys.path.insert(0,'/tmp/vv')

from phi_batch import *
from caps_c3 import CAP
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
if EPX=='ep58':S=[
 (0,v('ep58_min/1','沒去挖金\n的少年','超市那罐 Folgers 的起點','','加州淘金客，約 1850 年代',first=True,fx=.45,fy=.5)),
 (4.74,v('ep58_nan/0','三兄弟\n去加州','從捕鯨小島南塔基特出發','1849','南塔基特，2004 年',f=V,fx=.35,fy=.5)),
 (10.18,v('ep58_sf/3','船到\n舊金山','隔年 5 月','1850','1850 年的舊金山，1878 年畫',f=V,fx=.45,fy=.5)),
 (13.14,N_(14,'歲','老么詹姆斯，留在城裡找工作','acc')),
 (18.86,T_('蒸汽\n咖啡廠','波維剛開的，請他來幫忙蓋','ink')),
 (23.32,v('ep58_fol/1','烘好\n磨好','不用自己炒豆磨粉','','福爵報紙廣告，1904 年',f=V,fx=.5,fy=.08,color=False)),
 (28.12,v('ep58_min/3','賺得比\n哥哥多','帶樣品到礦區推銷','','加州淘金客肖像，1850 年代',f=V,fx=.5,fy=.45,crop=(.14,.13,.86,.82))),
 (32.82,T_('破產','他說服債主，買下股份','ink','1865')),
 (37.1,v('ep58_fold/1','改成\n自己的名字','FOLGER','','舊金山，福爵咖啡大樓',f=V,fx=.5,fy=.4)),
 (39.54,v('ep75_dark/0','最怕\n氧氣','專業點：磨好的咖啡粉','','咖啡豆｜示意',f=V,fx=.5,fy=.5)),
 (42.74,T_('香氣\n散得快','研磨後，表面積暴增','acc')),
 (46.86,v('ep58_vac/0','真空\n包裝','就是為了擋住氧氣','','加拿大紅十字會咖啡罐',f=V,fx=.5,fy=.45)),
 (51.4,v('ep58_fol/3','別放\n太久','下次買預磨咖啡粉，開封之後','','福爵咖啡罐做的藝術品',f=V,fx=.25,fy=.5,crop=(0,.05,.62,1)))]
if EPX=='ep75':S=[
 (0,v('ep75_ota/1','日本第一則\n咖啡心得','難喝','','大田南畝肖像',first=True,fx=.6,fy=.3)),
 (4.24,v('ep75_nag/2','長崎\n出島','荷蘭人被集中到這座人工島','1641','長崎港圖',f=V,fx=.42,fy=.7)),
 (10.86,v('ep75_dej2/3','唯一的\n窗口','鎖國 200 多年','','出島眺望荷蘭船，川原慶賀畫',f=V,fx=.55,fy=.5,crop=(.03,.03,.97,.97))),
 (14.64,N_(20,'個荷蘭人','島上大約只住','acc')),
 (16.86,v('ep75_dej2/2','咖啡\n跟著來','只有通譯和官員碰得到','','出島荷蘭商館，18 世紀',f=V,fx=.3,fy=.5)),
 (22.44,v('ep75_ota/2','大田南畝','江戶文人，喝到荷蘭人的咖啡','1804','大田南畝肖像',f=V,fx=.65,fy=.35)),
 (27.68,T_('有焦味\n難以入口','他在隨筆裡這樣寫','ink')),
 (31.04,v('ep75_ota/3','最早的\n咖啡紀錄','一般認為，這是日本第一則','','大田南畝手跡，1819 年',f=V,fx=.5,fy=.5,crop=(.3,.45,.72,.75))),
 (34.18,v('ep75_nag/3','正式進口\n咖啡豆','要等到這一年以後','1858','長崎，水彩畫',f=V,fx=.5,fy=.5)),
 (37.92,T_('可否茶館','東京第一家咖啡館，四年就倒了','acc','1888')),
 (42.7,N_(196,'度','專業點：第一爆，大約','acc')),
 (46.64,N_(224,'度','第二爆，大約','ink')),
 (48.8,v('ep75_dark/2','焦味\n變明顯','酸幾乎消失，產地風味被蓋掉','','深焙豆',f=V,fx=.5,fy=.55)),
 (53.94,v('ep75_dark/3','可能是\n深焙','大田南畝嫌的那個焦味','','淺、中、深焙咖啡豆',f=V,fx=.75,fy=.5))]
D=dict(ep58=('/tmp/w/ep58.mp4',57.067),ep75=('/tmp/w/ep75.mp4',59.533))
if __name__=='__main__':
    src,du=D[EPX]
    render(EPX,hx('#C8553D'),S,CAP[EPX],src,f'/tmp/w/out_{EPX}.mp4','COFFEE 101',du,stills=f'/tmp/w/st_{EPX}.jpg' if ST else None)
    json.dump(USED,open(f'/tmp/w/src_{EPX}.json','w'),ensure_ascii=False,indent=1)
