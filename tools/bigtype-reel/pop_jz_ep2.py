from jz import *
def two_(F,t,t1,t2,a,b,txt=''):
    g=C(F);q=g.c;g.rect(538,640,4,520,CRM,.25)
    for x in(290,790):q.new_path();q.arc(x,870,170,0,7);g.col(CRM,.25);q.set_line_width(5);q.set_dash([16,14]);q.stroke();q.set_dash([])
    medal(F,t-t1,290,870,170,a);medal(F,t-t2,790,870,170,b,TEA)
    if txt:C(F).tx(txt,540,1170,48,GOLD,BK,al=.5,a=cl((t-t2+3)*3))
def voices(F,t):
    g=C(F);q=g.c;col=(GOLD,TEA,BUR,SKY)
    for i in range(4):
        x=180+i*240;k=bk((t-.2-i*.22)/.4) if t>.2+i*.22 else 0
        if not k:continue
        q.save();q.translate(x,980);q.scale(k,k);g.rect(-9,0,18,210,CRM,1,6);g.rect(-46,-150,92,160,col[i],1,46)
        for j in range(4):g.rect(-46,-120+j*30,92,5,NAV,.55)
        q.restore();u=(t*1.5+i*.27)%1;w=['Bird','land','♪','♪'][i];g.tx(w if i<2 else 'la la',x,800-170*u,52,col[i],AN,al=.5,a=1-u)
        for r in range(3):
            q.new_path();q.arc(x,905,80+r*34+10*math.sin(t*8+i),-2.4,-.75);g.col(col[i],.55-.15*r);q.set_line_width(7);q.stroke()
def family(F,t):
    g=C(F);q=g.c;L=[('Ellis','鋼琴，爸爸',540,690,GOLD),('Branford','薩克斯風',200,1000,TEA),('Wynton','小號',430,1000,BUR),('Delfeayo','長號',660,1000,SKY),('Jason','鼓',890,1000,TEA)]
    for i,(n,s,x,y,c) in enumerate(L):
        d=.2+i*.42 if i else 0;p=ea((t-d)/.4)
        if p<=0:continue
        if i:q.new_path();q.move_to(540,862);q.line_to(540+(x-540)*p,862+42*p);g.col(CRM,.5);q.set_line_width(6);q.stroke()
        k=bk((t-d)/.4);b=1+.04*math.sin(t*6+i*1.3);g.dot(x,y,96*k*b,c,1);g.tx(n,x,y+14,min(46,300/max(1,len(n))),CRM,AN,al=.5,a=p);g.tx(s,x,y+142,36,CRM,TM,al=.5,a=p)
G='William P. Gottlieb｜公有領域'
S2={'j87':[(0,P('j87_st/0',H('寫給俱樂部\n的曲子','',y=430,mx=150),'紐約 52 街，1948 年｜'+G,fx=.62,fy=.55,z0=1.0,z1=1.25,tone=.15)),
(3.94,P('j87_wr/0',H('它叫 Birdland','樂團 Weather Report','1977',y=535,mx=165),'Weather Report，1981 年新宿｜Jun Tendo｜公有領域',fx=.5,fy=.62,z0=1.0,z1=1.2,tone=.15)),
(8.62,P('j87_zaw/1',H('JOE ZAWINUL','鍵盤手，來自奧地利',y=430,mx=155),'Joe Zawinul，2007 年｜Alex Ex｜CC BY 2.5',fx=.4,fy=.35,z0=1.0,z1=1.15,tone=.25)),
(12.1,P('j87_bird/0',H('紐約的俱樂部','',y=430,mx=165),'Birdland，紐約｜Americasroof｜CC BY-SA 3.0',fx=.5,fy=.6,z0=1.15,z1=1.0,tone=.3)),
(14.72,P('j87_park/1',H('名字來自 Bird','Charlie Parker 的綽號',y=430,mx=165),'右：Charlie Parker，1947 年｜'+G,fx=.74,fy=.4,z0=1.05,z1=1.3)),
(17.88,P('j87_basie/0',H('他常去聽這團','Count Basie 的樂團',y=430,mx=165),'Count Basie｜'+G,fx=.45,fy=.3,z0=1.0,z1=1.15,dx=.1)),
(22.04,D(harmonic,H('像口哨的旋律','手指輕碰弦的等分點',y=430,mx=165))),
(24.22,P('j87_jaco/0',H('貝斯的泛音','Jaco Pastorius',y=430,mx=175),'Jaco Pastorius，1980 年｜Chris Hakkens｜CC BY 2.0',fx=.45,fy=.4,z0=1.0,z1=1.15,tone=.15)),
(27.02,D(voices,H('填上歌詞來唱','Manhattan Transfer','1979',y=535,mx=165))),
(31.4,D(lambda F,t:two_(F,t,.7,4.5,'人聲版\n葛萊美','再翻唱\n又一座'),H('唱成葛萊美','後來 Quincy Jones 也拿下',y=430,mx=170))),
(37.04,P('j87_jaco/1',H('聽開頭\n那段貝斯','',y=430,mx=160),'Jaco Pastorius，1982 年｜Brianmcmillen｜CC BY-SA 4.0',fx=.45,fy=.3,z0=1.0,z1=1.12))],
'j88':[(0,P('j88_wm/0',H('同一年\n兩座葛萊美','',y=430,mx=150),'Wynton Marsalis，2023 年｜The White House｜公有領域',fx=.72,fy=.4,z0=1.05,z1=1.25,tone=.3)),
(4.46,P('j88_wm/1',H('WYNTON MARSALIS','小號手',y=430,mx=150),'Wynton Marsalis，2009 年｜Larry Johnson｜CC BY 2.0',fx=.36,fy=.4,z0=1.0,z1=1.1,tone=.35)),
(6.4,P('j88_no/1',H('生在紐奧良','','1961',y=535,mx=175),'紐奧良法國區｜Jeff Futo｜CC BY 2.0',fx=.45,fy=.5,z0=1.0,z1=1.12,tone=.2)),
(8.7,D(family,H('一家都是樂手','',y=430,mx=165))),
(12.74,D(daynight,H('兩邊都練','',y=430,mx=180))),
(17.12,D(lambda F,t:two_(F,t,1.3,6.6,'爵士\n獨奏獎','','同一個晚上'),H('第一座','用爵士唱片拿下','1984',y=535,mx=180))),
(22.02,P('j88_hay/0',H('再吹海頓','小號協奏曲，也得獎',y=430,mx=180),'海頓肖像，Thomas Hardy 畫，1791 年｜公有領域',fx=.5,fy=.35,z0=1.0,z1=1.12,tone=.15,post=lambda F,t:medal(F,t-2.2,850,1000,125,'古典\n獨奏獎',TEA))),
(25.58,D(lambda F,t:two_(F,t,.3,2.8,'1984\n兩座','1985\n再兩座'),H('史上第一人','隔年還又做了一次',y=430,mx=170))),
(29.86,P('j88_tp/1',H('普立茲音樂獎','第一首得獎的爵士樂','1997',y=535,mx=160),'小號｜Faizul Latif Chowdhury｜CC BY-SA 4.0',fx=.5,fy=.5,z0=1.0,z1=1.2,dx=.12,tone=.4)),
(34.7,P('j88_lc/1',H('林肯中心','他是爵士樂團的藝術總監',y=430,mx=180),'林肯中心爵士樂團，2026 年｜KingGreenbean｜CC BY-SA 4.0',fx=.45,fy=.5,z0=1.25,z1=1.0,dx=-.2,tone=.2)),
(38.24,P('j88_wm/0',H('不必\n二選一','',y=430,mx=170),'Wynton Marsalis，2023 年｜The White House｜公有領域',fx=.72,fy=.4,z0=1.35,z1=1.1,tone=.3))]}
S2['j91']=[(0,P('j91_nj/1',H('安靜的唱片\n八座葛萊美','',y=430,mx=145),'Norah Jones，2010 年｜Jeroen Breeschoten｜公有領域',fx=.5,fy=.42,z0=1.0,z1=1.12,tone=.4,post=rain)),
(4.64,P('j91_nj/0',H('第一張專輯','Come Away with Me',y=430,mx=175),'Norah Jones｜Yaffa Phillips｜CC BY-SA 2.0',fx=.42,fy=.4,z0=1.0,z1=1.2,tone=.25)),
(8.02,P('j91_nj/2',H('老牌爵士廠牌','由 Blue Note 發行','2002',y=535,mx=155),'Norah Jones，羅馬｜Giulia Ciappa｜CC BY 2.0',fx=.45,fy=.33,z0=1.0,z1=1.15,tone=.15)),
(12.34,P('j91_bn/0',H('以前出的是','Art Blakey',y=430,mx=175),'Art Blakey，1973 年｜Heinrich Klaffs｜CC BY-SA 2.0',fx=.52,fy=.4,z0=1.0,z1=1.15,tone=.3)),
(14.9,P('j91_monk/0',H('以前出的是','Thelonious Monk',y=430,mx=175),'Thelonious Monk，1947 年｜William P. Gottlieb｜公有領域',fx=.4,fy=.3,z0=1.0,z1=1.12)),
(17.0,D(genres,H('這張卻很輕','三種音樂混在一起',y=430,mx=170))),
(21.32,D(lambda F,t:stack(F,min(t,3)),H('沒想到會賣','第一批只印了不多',y=430,mx=170))),
(25.1,D(lambda F,t:stack(F,t+3.7),H('幾千萬張','Blue Note 最暢銷的唱片之一',y=430,mx=180))),
(30.46,D(eight,H('八座葛萊美','整張唱片合計，她自己五座','2003',y=535,mx=165))),
(37.02,P('j91_rain/1',H('下雨的晚上\n放這張','',y=430,mx=150),'塔林的雨夜｜Marrik｜CC BY-SA 4.0',fx=.5,fy=.5,z0=1.0,z1=1.15,tone=.2,post=rain))]
