"""輪播換大字版：咖啡 No.14、City Cafe、風味輪；藝術看展名詞。分鏡 Dot DO371"""
import cz;from cz import *
CF,AT='COFFEE 101','ART 101'
cz.CR.update({'n_z14_1':'淺焙、中焙、深焙｜Your Best Digs｜CC BY 2.0','n_z14_2':'黑咖啡｜Jon-Isac Lindberg｜CC0','n_z14_3':'拿鐵｜B adger1｜CC0','n_z14_5':'咖啡豆｜MarkSweep｜公有領域','n_tp13_1':'示意：義式咖啡機｜Chevanon Photography｜CC0','n_tp13_5':'磨豆機｜Shixart1985｜CC BY 2.0','n_terms_1':'Corcoran Gallery of Art｜Daderot｜CC0','n_terms_3':'臺北市立美術館，2011｜玄史生｜CC BY-SA 3.0','n_terms_6':'國立故宮博物院｜Jason Zhang｜CC0','n_b5_2':'咖啡杯測｜Visitor7｜CC BY-SA 3.0','n_citr':'柳橙｜Edithobayaa1｜CC BY-SA 4.0','n_vin':'紅酒與白酒｜André Karwath｜CC BY-SA 2.5','n_honey':'蜂蜜｜Scott Bauer, USDA ARS｜公有領域','n_jas':'茉莉屬｜Didier Descouens｜CC BY-SA 4.0','n_cinn':'肉桂｜formulatehealth｜CC BY 2.0'})
P5=[hx(c) for c in('#E9A9B8','#E2562B','#8FAF3C','#F2B632','#7A4A2A','#9A5A3A')]
def dg(draw,big,l,year='',y0=900):
    """上半自畫圖解、下半大字"""
    def d(F,A):
        bg(F,INK);g=C(F);draw(g,A);y=y0
        if year:g.tx(year,64,y-110,88,A,fam(year));y+=40
        y,_=title(g,9,big,64,y+60,950,150);body(g,l.split('\n'),66,y+88)
    return d
def cup(g,x,y,s,liq,c=CRM):
    q=g.c;g.line([(x+92*s,y+20*s),(x+150*s,y+24*s),(x+150*s,y+90*s),(x+80*s,y+100*s)],c,20*s)
    q.new_path();q.move_to(x-105*s,y);q.line_to(x+105*s,y);q.curve_to(x+100*s,y+130*s,x+70*s,y+170*s,x,y+170*s);q.curve_to(x-70*s,y+170*s,x-100*s,y+130*s,x-105*s,y);q.close_path();g.col(c);q.fill()
    q.save();q.translate(x,y);q.scale(1,.26);g.dot(0,0,105*s,c);g.dot(0,0,88*s,liq);q.restore()
def bean(g,x,y,r,c,a=.5):
    q=g.c;q.save();q.translate(x,y);q.rotate(a);q.save();q.scale(1,.68);g.dot(0,0,r,c);q.restore();q.new_path();q.move_to(-r*.82,0);q.curve_to(-r*.3,-r*.3,r*.3,r*.3,r*.82,0);g.col(INK,.7);q.set_line_width(r*.12);q.stroke();q.restore()
def pick(g,A):
    for i,(n,c,t,l) in enumerate((('淺焙','#B9804A','黑咖啡','#5A3520'),('中焙','#7D4A2A','先從這裡','#3A2114'),('深焙','#3E2519','加奶','#D9B48A'))):
        x=200+i*340;m=i==1;g.rect(x-155,150,310,610,A if m else hx('#CDBB9F'),1,24)
        for j,(dx,dy,a) in enumerate(((-62,300,.5),(48,270,-.4),(0,380,.9))):bean(g,x+dx,dy,62,hx(c),a)
        cup(g,x-14,540,.78,hx(l));g.tx(n,x,215,54,INK,BK,al=.5);g.tx(t,x,738,40,INK,TM,al=.5)
def tline(g,A):
    L=((1985,'自助現煮',0),(2001,'街角咖啡館',0),(2004,'CITY CAFE',1));g.line([(110,470),(970,470)],CRM,8,.5)
    for i,(y,n,ok) in enumerate(L):
        x=190+i*350;g.dot(x,470,74 if ok else 62,A if ok else hx('#4A3F38'))
        if ok:g.line([(x-32,472),(x-8,500),(x+36,438)],INK,16)
        else:g.line([(x-24,446),(x+24,494)],CRM,14);g.line([(x+24,446),(x-24,494)],CRM,14)
        g.tx(str(y),x,340,96,A if ok else CRM,AN,al=.5);g.tx(n,x,620,50 if ok else 44,CRM,BK if ok else TM,al=.5,mw=330)
def ten(g,A):
    g.tx('1 秒',64,240,90,A,BK)
    for i in range(10):
        x=150+(i%5)*195;y=310+(i//5)*240;q=g.c;q.new_path();q.move_to(x-66,y+24);q.line_to(x+66,y+24);q.line_to(x+48,y+190);q.line_to(x-48,y+190);q.close_path();g.col(CRM);q.fill();g.rect(x-76,y,152,30,hx('#5A3A28'),1,8);g.rect(x-59,y+72,118,58,A);bean(g,x,y+101,24,INK,.4)
def tries(big,l,y,n,ok=0):
    def draw(g,A):
        g.tx(y,540,470,330,A if ok else CRM,AN,al=.5);g.tx(n,540,640,92,INK if 0 else CRM,BK,al=.5,mw=900)
        if not ok:g.line([(150,360),(930,360)],hx('#E2562B'),22)
    return dg(draw,big,l)
def frame(g,x,y,w,h,c,k):
    g.rect(x-10,y-10,w+20,h+20,CRM);g.rect(x,y,w,h,c);q=g.c;q.save();q.rectangle(x,y,w,h);q.clip()
    if k==0:g.dot(x+w*.5,y+h*.62,w*.3,INK,.75);g.dot(x+w*.5,y+h*.3,w*.17,INK,.75)
    if k==1:q.new_path();q.move_to(x,y+h);q.line_to(x+w*.35,y+h*.4);q.line_to(x+w*.6,y+h*.75);q.line_to(x+w*.8,y+h*.5);q.line_to(x+w,y+h);q.close_path();g.col(INK,.75);q.fill()
    if k==2:g.ring(x+w*.4,y+h*.5,w*.24,INK,14,.75);g.line([(x+w*.1,y+h*.15),(x+w*.9,y+h*.85)],INK,14,.75)
    q.restore()
def walls(g,A):
    for i,(n,d) in enumerate((('個展','一位藝術家'),('聯展','很多位藝術家'),('回顧展','一個人，很多年'))):
        y=130+i*220;g.rect(64,y,952,200,hx('#2A211B'),1,14);g.tx(n,96,y+96,68,A,BK);g.tx(d,96,y+156,36,CRM,TM,mw=280)
        for j in range(4):
            x=420+j*146
            if i==0:frame(g,x,y+48,108,104,A,0)
            elif i==1:frame(g,x,y+48,108,104,[A,hx('#1E8A8F'),hx('#F2B632'),hx('#7E5AA2')][j],[0,1,2,1][j])
            else:s=.55+j*.17;frame(g,x+54-54*s,y+96-52*s,108*s,104*s,A,0);g.dot(x+54,y+182,8,CRM)
        if i==2:g.line([(474,y+182),(912,y+182)],CRM,5)
def borrow(g,A):
    TE=hx('#1E8A8F')
    for x,n,c in((64,'自己的館',A),(646,'別的館',TE)):
        q=g.c;q.new_path();q.move_to(x-10,330);q.line_to(x+185,210);q.line_to(x+380,330);q.close_path();g.col(CRM);q.fill();g.rect(x,340,370,380,hx('#2A211B'))
        for k in range(4):g.rect(x+16+k*104,350,26,350,CRM,.9)
        g.rect(x-10,700,390,26,CRM);frame(g,x+122,430,126,150,c,1);g.tx(n,x+185,660,46,CRM,BK,al=.5)
        g.rect(x+90,612,190,60,INK,1,8);g.tx(n,x+185,656,40,CRM,BK,al=.5)
    g.line([(470,440),(610,440)],CRM,12);g.line([(500,412),(470,440),(500,468)],CRM,12);g.tx('借展',540,400,44,CRM,BK,al=.5);g.line([(470,560),(610,560)],A,12);g.line([(580,532),(610,560),(580,588)],A,12);g.tx('歸還',540,634,44,A,BK,al=.5)
def rows(big,L):
    def d(F,A):
        bg(F,INK);g=C(F);title(g,9,big,64,250,950,140)
        for i,(a,b) in enumerate(L):y=310+i*186;g.rect(64,y,952,168,A if i%2==0 else CRM,1,14);c=CRM if i%2==0 and A[0]*.3+A[1]*.59+A[2]*.11<.5 else INK;g.tx(a,96,y+108,68,c,BK,mw=290);g.tx(b,420,y+102,46,c,TM,mw=570)
    return d
def wheel(F,A):
    bg(F,INK);g=C(F);title(g,9,'咖啡風味輪',64,250,950,140);L=('花香','水果','酸與發酵','甜','堅果可可','烘烤香料');D=('茉莉 玫瑰 紅茶','莓果 柑橘 熱帶','醋酸 酒香','焦糖 蜂蜜 紅糖','杏仁 巧克力','煙燻 肉桂 胡椒');q=g.c;x,y=540,745
    for i in range(6):
        a=-M.pi/2-M.pi/6+i*M.pi/3;q.new_path();q.move_to(x,y);q.arc(x,y,440,a+.012,a+M.pi/3-.012);q.close_path();g.col(P5[i]);q.fill();m=a+M.pi/6;c=CRM if i in(1,4,5) else INK;px,py=x+300*M.cos(m),y+300*M.sin(m);g.tx(L[i],px,py+4,50,c,BK,al=.5,mw=250);g.tx(D[i],px,py+54,30,c,TM,al=.5,mw=250)
    g.dot(x,y,132,INK);cup(g,x-14,y-64,.82,hx('#5A3520'));g.tx('先選大類，再找細味',540,1262,50,CRM,BK,al=.5);g.tx('這些不是加進咖啡裡的東西',540,1318,34,CRM,TM,al=.5,a=.8)
def choc(g,A):
    c=hx('#6B3F24');d=hx('#8A5534')
    for i in range(3):
        for j in range(4):x=90+i*150;y=130+j*152;g.rect(x,y,142,144,c,1,12);g.rect(x+20,y+20,102,104,d,1,8)
    q=g.c
    for x,y,a,s in((680,260,.6,1),(880,360,-.5,.95),(700,500,1.3,.9),(890,610,.3,1)):
        q.save();q.translate(x,y);q.rotate(a);q.scale(s,s);q.new_path();q.move_to(0,-120);q.curve_to(95,-60,85,90,0,110);q.curve_to(-85,90,-95,-60,0,-120);q.close_path();g.col(hx('#C98A4B'));q.fill()
        for k in(-34,0,34):g.line([(k*.4,-80),(k,0),(k*.7,80)],hx('#9A6330'),6)
        q.restore()
D4={'z14':('#DB8A55',CF,[cv('n_z14_1','淺焙還是\n深焙？','先問自己：加不加奶',color=True,fx=.55,fy=.5),
 pc('n_z14_2','','只喝黑咖啡','淺焙：花香、果酸\n中焙：堅果、可可',h=720,fx=.45,fy=.45),
 pc('n_z14_3','','加奶又加糖','選中深焙或深焙，苦甜厚度撐得住牛奶\n淺焙的酸遇到奶，常會打架',h=720,color=True,fx=.5,fy=.42),
 dg(pick,'三秒選豆','不確定就從中焙開始\n買小包先試'),
 lk('n_z14_5','你喝哪種？','咖啡圖鑑 No.14\n收藏起來，站在豆架前用得到','黑咖啡，還是加奶？',color=True)]),
'tp13':('#DB8A55',CF,[cv('n_tp13_1','超商咖啡\n失敗過兩次','第三次才成功',color=True,fx=.55,fy=.5),
 dg(tline,'三次出手','統一超商前兩次都沒成功\n2004 年推出 CITY CAFE'),
 dg(ten,'一年 3.2 億杯','2019 年的報導：平均每秒 10 杯\n2023 年營收超過 170 億元'),
 rows('前兩次碰壁',(('1985','門市放咖啡讓客人自己倒'),('結果','倒掉的比賣出去的還多'),('2001','再推「街角咖啡館」'),('結果','反應還是不好，很快收掉'),('2004','CITY CAFE，第三次出手'))),
 pc('n_tp13_5','','先磨再萃取','全自動咖啡機，一個鍵從磨豆做到萃取\n豆子磨成粉後，香氣很快就散掉',h=720,color=True,fx=.6,fy=.45),
 lk('n_tp13_1','美式或拿鐵？','你超商咖啡最常點哪一杯？\n下次按下按鍵，想想它失敗過兩次','留言告訴我',fx=.55,fy=.5)]),
'terms':('#D9472B',AT,[cv('n_terms_1','看展名詞\n一次看懂','個展、聯展、回顧展差在哪？',color=True,fx=.3,fy=.6),
 dg(walls,'三種展覽','看牆上掛誰的作品\n就知道是哪一種'),
 pc('n_terms_3','','雙年展','兩年辦一次的大型國際展\n台北雙年展在北美館',h=720,color=True,fx=.6,fy=.4),
 dg(borrow,'典藏和借展','典藏是館裡自己的\n借展是借來的，展完就還'),
 rows('截圖存起來',(('個展','只展一位藝術家'),('聯展','很多位藝術家一起展'),('回顧展','整理一個人多年的作品'),('雙年展','兩年辦一次的大型國際展'),('策展人','決定展什麼的人'))),
 lk('n_terms_6','你最常去哪種？','看展指南 No.15\n收藏起來，看展時翻出來','留言告訴我',color=True,fx=.5,fy=.5)]),
'b5':('#DB8A55',CF,[wheel,cv('n_b5_2','咖啡風味\n一次看懂','2016 年 SCA 和 WCR 一起做的',color=True,fx=.45,fy=.5),
 pc('n_jas','','花香','茉莉、玫瑰、紅茶',h=800,color=True,fx=.5,fy=.55),pc('n_citr','','水果','莓果、柑橘、熱帶水果',h=800,color=True),pc('n_vin','','酸與發酵','醋酸、酒香',h=800,color=True,fx=.3,fy=.35),pc('n_honey','','甜','焦糖、蜂蜜、紅糖',h=800,color=True,fx=.5,fy=.55),
 dg(choc,'堅果可可','杏仁、巧克力',y0=930),pc('n_cinn','','烘烤與香料','煙燻、肉桂、胡椒',h=800,color=True,fx=.6,fy=.6),
 lk('n_z14_2','今天喝到什麼？','收藏起來，下次喝咖啡玩玩看','留言告訴我你喝到的味道',fx=.45,fy=.45)])}
if __name__=='__main__':
    for k in sys.argv[1:] or D4:
        A,t,S=D4[k];slides('/tmp/cv/n/'+k,hx(A),t,S);X=[cv2.resize(cv2.imread(f'/tmp/cv/n/{k}_{i+1}.jpg'),(400,500),interpolation=3) for i in range(len(S))]
        while len(X)%5:X.append(np.zeros_like(X[0]))
        cv2.imwrite(f'/tmp/cv/{k}_new.jpg',np.vstack([np.hstack(X[i:i+5]) for i in range(0,len(X),5)]))
