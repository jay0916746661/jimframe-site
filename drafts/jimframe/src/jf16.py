import sys;sys.path.insert(0,'/tmp/vv')
import allep,jf2
from jf10 import render,A
FT={'19':'p8207 mx1294 mx4437 p8207b','02':'mx2371 mx2373 mx41282 mx44061 mx4401 mx44051'}
EP={}
for k,L in FT.items():
    S,Cp,du=jf2.EP[k];L=L.split();i=0
    for s in S:
        if hasattr(s[1],'card'):s[1].clip=L[i%len(L)];i+=1
    print(k,'cards',i,file=sys.stderr);EP[k]=(S,Cp,du)
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/a{k}.jpg')
