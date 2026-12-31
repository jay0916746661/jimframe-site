"""稿子逐句對時：al(mp3, [(中文,英文),...]) -> [(t,zh,en)], 總長"""
import subprocess as sp,re,difflib
def al(mp3,L):
    D=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True).stdout)
    o=sp.run(['python3','/tmp/w/asr.py',mp3],capture_output=True,text=True).stdout;A=[]
    for l in o.split('\n'):
        if l.startswith('    '):
            for w in l.split():
                m=re.match(r'^(.*?)(\d{1,2}\.\d\d)$',w)
                if m:
                    for i,c in enumerate(re.sub(r'[\W_]','',m[1]).lower()):A.append((c,float(m[2])+i*.12))
    S=[];st=[]
    for z,e in L:st.append(len(S));S+=list(re.sub(r'[\W_]','',z).lower())
    sm=difflib.SequenceMatcher(None,S,[x[0] for x in A],autojunk=False);mp={}
    for a,b,n in sm.get_matching_blocks():
        for k in range(n):mp[a+k]=A[b+k][1]
    ks=sorted(mp);R=[]
    for i,(z,e) in zip(st,L):
        lo=[k for k in ks if k<=i];hi=[k for k in ks if k>=i]
        if i in mp:t=mp[i]
        elif not lo:t=0
        elif not hi:t=mp[lo[-1]]
        else:a,b=lo[-1],hi[0];t=mp[a]+(mp[b]-mp[a])*(i-a)/(b-a)
        R.append((round(t,2),z,e))
    R[0]=(0,)+R[0][1:];return R,round(D+.7,1)
