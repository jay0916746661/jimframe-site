import json,glob,csv,io,subprocess as s,collections as C
D='/tmp/claude-tool-results/cc246c09-7f09-589e-877d-c3230771af79/'
F=dict(DO371='toolu_01WZ7sTzC2mBEYfMVcxTZAdG-38f09978',DO372='toolu_01SdL3rgTBSm8pfF8yZagv66-5cfdf464',DO421='toolu_019AXhQhp4JN7PJtwLY91aMC-c85b5a3e',DO422='toolu_014N1GrR8XFjbpASfPozc85s-0386a4c0')
def load():
    out=C.OrderedDict()
    for k,f in F.items():
        V=json.load(open(D+f+'.txt'))['values'];h=V[0]
        for r in V[1:]:
            r=r+['']*(len(h)-len(r));d=dict(zip(h,r))
            if d['第幾張'].strip().isdigit():d['src']=k;out.setdefault(d['貼文編號'].strip(),[]).append(d)
    return out
Q={r['id']:r for r in csv.DictReader(io.StringIO(s.run(['git','-C','/home/claude/jimframe-site','show','origin/main:tools/meta-poster/ig_queue.csv'],capture_output=True).stdout.decode('utf-8-sig')))}
