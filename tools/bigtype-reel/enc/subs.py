"""把原稿字幕對到語音辨識的字時間。字用原稿，時間用辨識。"""
import json,re,difflib
def align(words,chunks,dur):
    A=[];T=[]
    for a,b,w in words:
        c=re.sub(r'[\s，。、：？！,.:?!・·]','',w)
        for i,x in enumerate(c): A.append(x); T.append(a+(b-a)*i/len(c))
    S=[];I=[]
    for k,(zh,en) in enumerate(chunks):
        I.append(len(S)); S+=list(re.sub(r'[\s，。、：？！,.:?!・·「」]','',zh))
    M={}
    for t in difflib.SequenceMatcher(None,S,A,autojunk=False).get_matching_blocks():
        for j in range(t.size): M[t.a+j]=T[t.b+j]
    ks=sorted(M); st=[]
    for i in I:
        if i in M: st.append(M[i]); continue
        lo=[k for k in ks if k<i]; hi=[k for k in ks if k>i]
        if not lo: st.append(0.0)
        elif not hi: st.append(M[lo[-1]]+.2*(i-lo[-1]))
        else: a,b=lo[-1],hi[0]; st.append(M[a]+(M[b]-M[a])*(i-a)/(b-a))
    st[0]=0.0; st=[max(0,x-.06) for x in st]+[dur]
    return [(st[k],st[k+1],zh,en) for k,(zh,en) in enumerate(chunks)]
