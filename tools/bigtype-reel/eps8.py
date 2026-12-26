from cutp import *
eps4.LC.update({'tele':'','rm4':'Rocky 彩繪琴近照｜Lorenzo Tagliaferro｜CC BY-SA 4.0'})
def sub(S,m):
    return [(a,m.get(a,f)) for a,f in S]
S66=sub(eps6.S66 if 0 else __import__('eps6').S66,{15.5:N(mirrors,'acc'),20.0:N(paint),29.5:N(cover,'acc'),34.45:N(ruined),36.5:N(neckonly)})
S67=sub(__import__('eps7').S67,{11.2:N(two_g,'acc'),21.0:N(psy),25.95:N(headz('用指甲油畫','琴頭上的部分花紋',INK),'acc'),30.15:N(sat),35.7:N(headz('寫上名字','1969 年底',INK),'acc')})
S68=sub(__import__('eps7').S68,{11.3:N(wolfst,'acc'),16.05:P('wolf','WOLF','Doug Irwin 把狼做成鑲嵌','',WF,color=True,tint=False,fx=.52,fy=.8,z=2.1),22.0:N(fancy),26.4:N(hours,'acc'),29.5:P('jg','TIGER','老虎交到他手上','1979',JGN,color=True,tint=False,fx=.42,fy=.3,z=1.15),31.75:N(auction,'acc')})
e6=__import__('eps6');e7=__import__('eps7')
E8={'m43':(e7.E7['m43'],sub(e7.M43,{13.2:N(hands,'acc'),19.5:N(nosale),25.9:N(jail,'acc'),29.75:N(pawn)})),'m56':(e7.E7['m56'],sub(e7.M56,{7.45:N(fake),28.95:N(verdict,'acc'),38.45:N(cell)})),
'j83':(e6.E6['j83'],sub(e6.J83,{0:N(line5(0)),16.55:N(drum,'acc'),22.6:N(improv),33.05:N(line5(1),'acc')})),'s17':(e6.E6['s17'],sub(e6.S17,{3.0:N(jd('JITTERBUG','原文是這個字'),'acc'),15.15:N(jd('又快又抖','據說，一開始是笑人用的',shake=1.7),'acc'),24.1:N(talk2),27.95:N(relay2)})),'g66':(__import__('eps6').E6['g66'],S66),'g67':(__import__('eps7').E7['g67'],S67),'g68':(__import__('eps7').E7['g68'],S68)}
if __name__=='__main__':
    k=sys.argv[1];e,s=E8[k];a,_,c,src,tag,du=e;a=hx(a) if isinstance(a,str) else a;src=src if src.startswith('/') else R_+src+'.mp4'
    render(k,a,s,c,src,f'out_{k}.mp4',tag,du,stills=f'st_{k}.jpg' if len(sys.argv)>2 else None)
