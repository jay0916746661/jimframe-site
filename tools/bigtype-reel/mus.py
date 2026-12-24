import mido,random,subprocess,json,numpy as np
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def p(s):
    if isinstance(s,int):return s
    a=0;i=1
    while s[i] in'#b':a+=1 if s[i]=='#' else -1;i+=1
    return 12*(int(s[i:])+1)+N[s[0]]+a
class T:
    def __init__(s,bpm,sw=.14,seed=7):s.b=bpm;s.e=[];s.sw=sw;s.R=random.Random(seed);s.bend=[]
    def t(s,x):
        f=x%1;return int(x)+(.5+s.sw if abs(f-.5)<.01 else f)
    def n(s,ch,x,d,k,v,h=.014):
        x0=s.t(x)+s.R.uniform(-h,h);k=p(k);s.e.append((max(0,x0),d*.94,ch,k,max(1,min(127,int(v+s.R.randint(-6,6))))))
    def mel(s,ch,x,seq,v=84,scoop=0):
        for q in seq:
            k,d=q[0],q[1];vv=q[2] if len(q)>2 else v
            if k!='r':
                s.n(ch,x,d,k,vv)
                if scoop and d>=1:s.bend.append((s.t(x),ch,d))
            x+=d
        return x
    def ch(s,c,x,d,ns,v=50):
        for k in ns.split():s.n(c,x,d,k,v)
    def ride(s,x0,bars,v=46,brush=False):
        for i in range(bars*4):
            x=x0+i;s.n(9,x,.3,51,v+(6 if i%2 else 0))
            if i%2:s.n(9,x+.5,.2,51,v-12);s.n(9,x,.2,44,v+4)
            if not i%4 and s.R.random()<.5:s.n(9,x+2.5,.2,38,22)
    def walk(s,x,ws,v=84,c=1):
        for w in ws:
            for k in w.split():s.n(c,x,.96,k,v);x+=1
    def save(s,f,prog,gain=.8,af='',pan={}):
        m=mido.MidiFile(ticks_per_beat=480);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s.b)));E=[]
        for x,d,c,k,v in s.e:E+=[(x,1,mido.Message('note_on',channel=c,note=k,velocity=v)),(x+d,0,mido.Message('note_off',channel=c,note=k))]
        for x,c,d in s.bend:
            for i in range(6):E.append((x+i*.03,0,mido.Message('pitchwheel',channel=c,pitch=int(-2200*(1-i/5)))))
            for i in range(int(d*8)):
                if i/8>.5:E.append((x+i/8,0,mido.Message('control_change',channel=c,control=1,value=min(60,18+i*4))))
            E.append((x+d,0,mido.Message('control_change',channel=c,control=1,value=0)))
        for c,g in prog.items():
            t.append(mido.Message('program_change',channel=c,program=g))
            t.append(mido.Message('control_change',channel=c,control=91,value=70));t.append(mido.Message('control_change',channel=c,control=10,value=pan.get(c,64)))
        L=0
        for x,o,ms in sorted(E,key=lambda e:(e[0],e[1])):
            q=max(L,int(x*480));t.append(ms.copy(time=q-L));L=q
        m.save(f'm/{f}.mid');subprocess.run(['fluidsynth','-ni','-g',str(gain),'-r','48000','-F',f'm/{f}_r.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'm/{f}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'm/{f}_r.wav','-af',(af+',' if af else '')+'aecho=.9:.5:37|61:.16|.1,acompressor=threshold=-18dB:ratio=2.5,loudnorm=I=-17:TP=-2','-ar','48000','-ac','2',f'm/{f}.wav'],check=True)
        json.dump([(round(x*60/s.b,3),round(d*60/s.b,3),c,k,v) for x,d,c,k,v in sorted(s.e)],open(f'm/{f}.json','w'))
        print(f,round(max(x+d for x,d,*_ in s.e)*60/s.b,1))
