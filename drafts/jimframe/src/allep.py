import sys;sys.path.insert(0,'/tmp/vv')
import importlib
SRC={}
for m in('jf3','jf4','jf5','jf10','jf8','jf9'):
    M_=importlib.import_module(m)
    for k,v in getattr(M_,'EP',{}).items():
        if m=='jf8' and k in('g03','g16'):continue
        SRC[k]=(m,v)
import jf10
A=jf10.A;render=jf10.render
FT=dict(
b01='mx34408 mx4401 mx41282 p8207 mx44061',b02='mx44054 mx34408 p8297 mx34562',b03='p8207 p6271 p5168 p7206a',b04='mx42031 mx44069 mx50635 mx452',
b05='p8207b mx44054 mx34408 mx1294',b06='p8084 mx4437 mx2378',b07='mx2372 mx4331',b08='p4463',b09='p3659 mx34562 mx1247',b10='mx991 mx44054 p8207',
c01='mx2373 mx41282 mx4437 p8207b mx1294',c02='mx50635 mx2482 mx44054 mx452 mx44076',c03='p5168 mx2377 mx452 mx34408 mx1247',c04='p4463 p8207 mx41282 mx44054',
c05='mx41282 p6271 mx2371 mx2378 mx44061 mx2377 mx2374',c07='p6271 mx44061 mx34408 p1027b mx41282 mx2482 p8084',
d01='p1199 p4890 mx43935',d02='p5168 p1199 mx4401',d03='p4890 mx4437 mx50989',d04='mx2374 mx4992 p7206b p1027 p8297',
e01='mx2374 mx2371 mx50989 mx50990',e02='mx2374',e03='p8207 mx44054 mx2374',e04='mx44069 mx44076',e06='p8207b mx4401 mx1294',e09='mx4437 mx50635 mx1247',
f01='mx2378 mx41282 mx44061',f02='mx2377 mx44061 mx1247',g01='p1027',g03='p7728 mx1512 p4463 p8207 mx1294',g09='mx810 p7206a',g16='p7206a p1199 p8297',g19='p8084 mx4401 mx1247')
def ready(k):
    m,(S,Cp,du)=SRC[k];L=FT[k].split();i=0
    for s in S:
        if hasattr(s[1],'card'):s[1].clip=L[i%len(L)];i+=1
    assert i<=len(L)+0,(k,i,len(L));return S,Cp,du
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=ready(k)
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}.jpg')
