import re
D="零一二三四五六七八九"
dg=lambda s:"".join(D[int(c)] for c in s)
def cn(n):
    n=int(n)
    if n<10:return D[n]
    if n<20:return "十"+(D[n%10] if n%10 else "")
    if n<100:return D[n//10]+"十"+(D[n%10] if n%10 else "")
    if n<1000:
        r=n%100;return D[n//100]+"百"+("" if r==0 else ("零"+D[r] if r<10 else (D[r//10]+"十"+(D[r%10] if r%10 else ""))))
    return dg(str(n))
def norm(t):
    t=t.replace("【新】","").replace("〇","零").replace("．","").replace("\\","")
    t=re.sub(r"[《》〈〉「」]","",t)
    t=re.sub(r"(?<=[A-Za-z])-?(\d+)",lambda m:" "+(cn(m[1]) if len(m[1])<3 else dg(m[1])),t)
    t=re.sub(r"(1[89]|20)\d\d",lambda m:dg(m[0]),t)
    t=re.sub(r"\d+",lambda m:cn(m[0]),t)
    t=re.sub(r"(?<=[\u4e00-\u9fff]) (?=[\u4e00-\u9fff])","",t)
    return t.strip()
def chunks(par,lo=30,hi=72):
    s=[x for x in re.findall(r"[^。？！]+[。？！]?",par) if x.strip()]
    u=[]
    for x in s:
        x=x.strip()
        while len(x)>hi:
            c=[m.end() for m in re.finditer(r"[，；：]",x) if 15<m.end()<hi]
            if not c:break
            k=min(c,key=lambda k:abs(k-min(len(x)/2,hi-12)));u.append(x[:k]);x=x[k:].strip()
        u.append(x)
    o=[]
    for x in u:
        if o and (len(o[-1])<lo or len(x)<12) and len(o[-1])+len(x)<=hi:o[-1]+=x
        else:o.append(x)
    return o
