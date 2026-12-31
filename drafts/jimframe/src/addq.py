import csv,io,sys,json,shutil,subprocess as sp,os
R='/home/claude/jimframe-site/';e,src,when,ytw,title,cap,credit,tags,note,name=json.load(open(sys.argv[1]))
B='/home/claude/jimframe_batch9/';os.makedirs(B,exist_ok=True);os.makedirs(R+'social/media/jimframe/trial',exist_ok=True)
a=f'{B}jimframe_{e.upper()}_{name}_配音配樂版.mp4';b=a.replace('配音配樂版','人聲音效版')
sp.run(['ffmpeg','-v','error','-y','-i',src,'-c','copy','-movflags','+faststart',a],check=True)
sp.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'/tmp/w/s{e}.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',b],check=True)
m=f'social/media/jimframe/trial/jf_{e}.mp4';c=m.replace('.mp4','_cover.jpg');shutil.copy(a,R+m);sp.run(['ffmpeg','-v','error','-y','-ss','1','-i',src,'-frames:v','1','-q:v','3',R+c],check=True)
def add(f,row,q):
    raw=open(R+f,'rb').read();assert (row[0]).encode() not in raw,row[0]
    nl='\r\n' if raw.endswith(b'\r\n') else '\n';s=io.StringIO();csv.writer(s,quoting=q,lineterminator=nl).writerow(row);open(R+f,'ab').write((b'' if raw.endswith(b'\n') else nl.encode())+s.getvalue().encode())
T=' '.join('#'+t for t in tags)
add('tools/meta-poster/ig_queue.csv',[f'jf-{e}-t','jimframe',when,'reel',m+' '+c,f'{cap}\n\n{credit}\n\n{T}','待發','',note,'','MANUAL',''],csv.QUOTE_ALL)
add('tools/yt-poster/yt_queue.csv',[f'yt-jf-{e}-t','photo',ytw,m,title+' #Shorts',f'{cap}\n\n{credit}\n\n攝影這件事｜IG @jimframe\n\n{T} #Shorts','|'.join(tags+['攝影這件事','Shorts']),'public','待發','',note],csv.QUOTE_MINIMAL)
print(a,b)
