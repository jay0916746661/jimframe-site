"""jf13 三集改用「愛搜」新配音：把舊時間對到新時間（鏡頭、字幕、音效一起換）"""
import sys;sys.path.insert(0,'/tmp/vv')
import numpy as np,jf13
from jf13 import render,A
# 每集：新配音各句字幕起點（順序同 jf13 的字幕）、新長度
NT={'e03':([0,1.96,4.40,6.86,8.78,11.04,13.66,15.04,17.30,18.72,21.04,22.92,26.0,27.6,30.1,32.7,34.86,36.28,38.84],42.0),
'h01':([0,3.10,3.56,7.42,9.05,10.92,12.92,14.56,17.42,20.36,23.0,25.34,28.28,31.14,34.18,36.96,39.44,40.80],44.3)}
try:NT.update(__import__('h02t').T)
except ImportError:pass
def mp(k):
    old=[c[0] for c in jf13.EP[k][1]]+[jf13.EP[k][2]];new=NT[k][0]+[NT[k][1]];assert len(old)==len(new),(k,len(old),len(new));return lambda t:float(np.interp(t,old,new))
EP={}
for k in NT:
    S,C,d=jf13.EP[k];f=mp(k);EP[k]=([(round(f(s[0]),2),s[1]) for s in S],[(n,c[1],c[2]) for n,c in zip(NT[k][0],C)],NT[k][1])
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg')
