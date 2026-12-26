"""輪播換大字版：咖啡 tp12、一次看懂 No.4 研磨粗細"""
import cz,random;from cz import *
CF='COFFEE 101'
cz.CR.update({'k_c1':'示意：猴硐的貓｜Sun Taro｜CC BY-SA 2.0','k_c4':'示意：猴硐的貓｜Sun Taro｜CC BY-SA 2.0','k_zs2':'芝山站，2009｜玄史生｜公有領域','k_osaka':'大阪的貓咖啡，2006｜akaitori｜CC BY-SA 2.0','k_froth':'打奶泡｜Daniel Case｜CC BY-SA 3.0','k_bloom':'濾杯裡的咖啡粉｜Indigo.udm｜CC BY 4.0','k_beans':'咖啡豆｜Daniel Ruswick｜CC0'})
def grain(g,x0,y0,w,h,r,seed,step):
    """把一塊區域鋪滿咖啡粉顆粒，r 是顆粒半徑"""
    q=g.c;rd=random.Random(seed);q.save();q.rectangle(x0,y0,w,h);q.clip();g.rect(x0,y0,w,h,hx('#24160E'))
    P=[(x0+i*step+rd.uniform(-.35,.35)*step,y0+j*step+rd.uniform(-.35,.35)*step) for j in range(int(h/step)+2) for i in range(int(w/step)+2)];rd.shuffle(P)
    for x,y in P:
        n=7 if r>5 else 5;a0=rd.random()*6.3;s=r*rd.uniform(.72,1.15);p=[(x+s*rd.uniform(.78,1.1)*M.cos(a0+k*6.283/n),y+s*rd.uniform(.78,1.1)*M.sin(a0+k*6.283/n)) for k in range(n)]
        c=hx(rd.choice(['#6B4026','#7D4C2D','#5A3520','#8C5935','#4A2B1A']));q.set_source_rgba(c[2],c[1],c[0],1) if BGR else q.set_source_rgba(*c,1);q.move_to(*p[0]);[q.line_to(*v) for v in p[1:]];q.close_path();q.fill()
        if r>9:
            c=hx('#B07A4E');q.set_source_rgba(c[2],c[1],c[0],.55) if BGR else q.set_source_rgba(*c,.55);q.arc(x-s*.3,y-s*.3,s*.24,0,6.3);q.fill()
    q.restore()
BGR=False
LV=[('極細','像麵粉','土耳其咖啡',2.4,3.4),('細','像細鹽','義式濃縮、摩卡壺',5,7),('中細','像細砂糖','手沖、愛樂壓',9,13),('中粗','像粗砂糖','Chemex、聰明濾杯',16,23),('粗','像海鹽','法式濾壓、冷泡',28,40)]
def level(i):
    a,b,c,r,st=LV[i]
    def d(F,A):
        bg(F,INK);g=C(F);grain(g,0,0,1080,690,r,i+5,st);g.grad(0,0,0,200,.55,0);g.rect(0,690,W,14,A)
        for k in range(5):g.rect(64+k*194,748,176,12,A if k<=i else CRM,1 if k<=i else .25,6)
        title(g,9,a,64,960,620,210);g.tx(b,1016,950,76,A,BK,al=1);g.rect(64,1030,952,190,CRM,1,16);g.tx('適合',104,1096,40,INK,TM);g.tx(c,104,1180,66,INK,BK,mw=870);g.tx('顆粒大小為示意',64,1290,28,CRM,TM,a=.7)
    return d
def table(F,A):
    bg(F,INK);g=C(F);title(g,9,'截圖存起來',64,250,950,140)
    for i,(a,b,c,r,st) in enumerate(LV):
        y=310+i*160;g.rect(64,y,952,144,A if i%2==0 else CRM,1,14);grain(g,84,y+18,130,108,r,i+5,st);g.tx(a,244,y+94,66,INK,BK);g.tx(b,440,y+90,42,INK,TM);g.tx(c,992,y+90,40,INK,BK,al=1,mw=345)
    g.tx('泡得越久，磨得越粗',64,1192,60,A,BK,mw=950);g.tx('太苦磨粗一點；太酸太水磨細一點',64,1264,44,CRM,TM,mw=950)
D3={'tp12':('#DB8A55',CF,[cv('k_c1','最老的\n貓咖啡','不在日本，在台北士林',fx=.72,fy=.4,color=True),
 pc('k_zs2','1998','小貓花園','在芝山站附近開張，店家把街上救回來的貓帶進店裡\n一開始只有五隻',h=640,fx=.5,fy=.4),
 pc('k_osaka','2004','大阪','2003 年，日本旅遊網站做了台北貓咪專題\n隔年，大阪開了日本第一家貓咖啡',h=640,fx=.2,fy=.45),
 pc('k_c4','2022','金氏世界紀錄','認證時，它是還在營業、最老的貓咖啡\n店裡有 12 隻貓、2 隻狗和 1 隻鳥',h=640,fx=.55,fy=.42),
 pc('k_froth','','55–65°C','熱奶泡建議打到這個溫度\n太高，風味和質地都會變，拉花也不漂亮',h=740,fx=.45,fy=.6),
 lk('k_c4','小貓花園','台北市士林區福華路 129 號 1 樓\n收藏起來，下次經過去坐坐','去喝咖啡，還是去看貓？',fx=.55,fy=.5)]),
'b4':('#DB8A55',CF,[cv('k_bloom','研磨粗細\n一次看懂','你家的咖啡粉，磨得對嗎？',fx=.5,fy=.5,color=True)]+[level(i) for i in range(5)]+[table,lk('k_beans','下次用得到','八張表都在咖啡101 網站\ncoffeestory101.github.io/basics','你家磨哪一種？留言告訴我',fx=.5,fy=.5)])}
if __name__=='__main__':
    os.makedirs('/tmp/cv/n',exist_ok=True)
    for k in sys.argv[1:] or D3:
        A,t,S=D3[k];slides('/tmp/cv/n/'+k,hx(A),t,S)
        X=[cv2.resize(cv2.imread(f'/tmp/cv/n/{k}_{i+1}.jpg'),(432,540),interpolation=3) for i in range(len(S))];cv2.imwrite(f'/tmp/cv/{k}_new.jpg',np.hstack(X))
