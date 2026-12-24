import json,re,difflib
from opencc import OpenCC
cc=OpenCC('t2s');U=json.load(open('units.json'));A={}
for l in open('asr.txt'):
    if l[0]=='#':cur=int(re.search(r'a/(\d+)',l)[1]);dur=float(l.split()[-1]);continue
    if not l.strip():continue
    ch=[]
    for m in re.finditer(r'(\S*?)(\d+\.\d\d)(?= |$)',l):
        for c in m[1].replace('▁',''):ch.append((c.lower(),float(m[2])))
    A[cur]=(ch,dur)
out=[]
for i,u in enumerate(U):
    ch,dur=A[i];P=[]
    for ln in u.split('\n'):
        seg=[s for s in re.split(r'(?<=[，。？：、；])|(?<=，)',ln) if s]
        buf=''
        vis=lambda s:sum(1 if ord(c)>255 else .55 for c in s)
        for s in seg:
            if buf and vis(buf+s)>21:P.append(buf);buf=s
            else:buf+=s
            if s[-1]in'。？' and vis(buf)>5:P.append(buf);buf=''
        if buf:P.append(buf)
    full='';own=[]
    for k,q in enumerate(P):
        for c in cc.convert(q).lower():
            if re.match(r'[\w]',c):full+=c;own.append(k)
    a=''.join(c for c,_ in ch);sm=difflib.SequenceMatcher(None,full,a,autojunk=False);T={}
    for b in sm.get_matching_blocks():
        for z in range(b.size):T.setdefault(own[b.a+z],[]).append((b.a+z,ch[b.b+z][1]))
    st=[]
    for k in range(len(P)):
        f=own.index(k);v=T.get(k)
        if not v:st.append(None);continue
        st.append(max(0,v[0][1]-.0 -.09*(v[0][0]-f)*(.5 if full[f].isascii() else 1.6)))
    for k in range(len(P)):
        if st[k] is None:st[k]=(st[k-1]+(st[k+1] or st[k-1]+3))/2
        if k and st[k]<st[k-1]+.4:st[k]=st[k-1]+.4;print('!!',i,k)
    st[0]=min(st[0],.1)
    out.append(dict(dur=dur,ph=[[P[k].rstrip('，。、'),round(st[k],2),round(st[k+1] if k+1<len(P) else dur,2)] for k in range(len(P))]))
json.dump(out,open('al.json','w'),ensure_ascii=False)
for i,o in enumerate(out):
    print('#',i,o['dur'])
    for q in o['ph']:print(f"{q[1]:6.2f} {q[0]}")
