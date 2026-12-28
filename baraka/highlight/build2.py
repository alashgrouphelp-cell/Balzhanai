# python3 build2.py segs.json out.mp4 : like build.py, but each chosen phrase is cut from the ORIGINAL clip (fillers/pauses inside kept, natural speech);
# times in segs.json are on the edited timeline and are mapped back through keep.json; question+name card is laid on as a still overlay.
import json,subprocess,sys,os,tempfile
S=json.load(open(sys.argv[1]));out=sys.argv[2];B='/home/user/Balzhanai/baraka';SC='/tmp/claude-0/s/123072612281/scratchpad'
U='/root/.claude/uploads/ab50588e-01ee-5570-8ed3-43bbe76dfb4d/';q=lambda x:round(x*30)/30
SRC={'sardor':[(U+'0aad3a4f-IMG_3362.mp4',f'{B}/sardor/edit.json')],
 'legal':[(U+'1e89fd3c-IMG_3363.mp4',f'{B}/legal/keep_3363.json'),(U+'8ce2d325-IMG_3364.mp4',f'{B}/legal/keep_3364.json')]}
for k in 'igor gairat zamir erlan samandar iroda navruzbek murodjon'.split():
    SRC[k]=[(U+{'igor':'e496b2fe-IMG_3365','gairat':'7cc183ea-IMG_3377','zamir':'401b8155-IMG_3368','erlan':'c8cda164-IMG_3387','samandar':'58427150-IMG_3367',
     'iroda':'13b6b401-IMG_3366','navruzbek':'a2fa5562-IMG_3370','murodjon':'30c75860-IMG_3369'}[k]+'.mp4',f'{B}/interviews/{k}/keep.json')]
def pieces(k):                         # [(src, s_a, s_b, base_a)] in edited-timeline order, quantized like build_base
    P=[];t=0
    for src,kf in SRC[k]:
        K=json.load(open(kf));K=K['segs'] if isinstance(K,dict) else K
        for n,(a,b) in enumerate(K):
            a,b=q(a),q(b);P.append((src,a,b,t,len(P)));t+=b-a
    return P
def inv(k,t,end):
    P=pieces(k)
    for src,a,b,t0,n in P:
        if t0-1e-6<=t<=t0+(b-a)+1e-6 and not (end and t<=t0+1e-6 and n>0): return src,a+(t-t0),n
    src,a,b,t0,n=P[-1];return src,b,n
HTML={'sardor':f'{B}/sardor/overlay_nosub.html','legal':f'{B}/legal/overlay_nosub.html'}
tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out)))
# still overlay per piece (card at the edited time of that piece)
SS=[]
for k,a,b,*_ in S:                    # merge touching/overlapping pieces of one speaker
    if SS and SS[-1][0]==k and a-SS[-1][2]<0.3: SS[-1][2]=max(SS[-1][2],b)
    else: SS.append([k,a,b])
jobs=[];M=[]
GAP=1.3                                 # keep short cut gaps (fillers, breaths) in the original; longer ones stay cut
for k,a,b in SS:
    sub=[]
    for src,pa,pb,t0,n in pieces(k):
        lo=max(a,t0);hi=min(b,t0+(pb-pa))
        if hi-lo<0.4: continue
        r=[src,pa+(lo-t0),pa+(hi-t0)]
        if sub and sub[-1][0]==src and -0.5<=r[1]-sub[-1][2]<=GAP: sub[-1][2]=max(sub[-1][2],r[2])
        else: sub.append(r)
    for src,s0,s1 in sub: M.append([k,src,s0,s1,a])
OV=json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'raw_override.json')))
for k,R in OV.items():                  # whole sentences taken straight from the original for slow / drawn-out speakers
    idx=[i for i,m in enumerate(M) if m[0]==k];src=M[idx[0]][1];a=M[idx[0]][4]
    M=M[:idx[0]]+[[k,src,x,y,a] for x,y in R]+M[idx[-1]+1:]
for i,m in enumerate(M): jobs.append({'html':HTML.get(m[0],f'{SC}/iv/{m[0]}/overlay_ns.html'),'t':max(m[4],1.0),'png':f'{tmp}/c{i:03d}.png'})
json.dump(jobs,open(f'{tmp}/jobs.json','w'))
subprocess.run(['node','-e',"""const {chromium}=require('playwright');const J=require(process.argv[1]);(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of J){await p.goto('file://'+j.html);await p.evaluate(()=>window.ready);await p.waitForTimeout(150);await p.evaluate(t=>render(t),j.t);await p.screenshot({path:j.png,omitBackground:true});}await b.close();})();""",f'{tmp}/jobs.json'],check=True)
L=[];F=0.25
for i,(k,src,s0,s1,_) in enumerate(M):
    first=i==0 or M[i-1][0]!=k;last=i==len(M)-1 or M[i+1][0]!=k
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]));s1=min(s1,dur);d=s1-s0
    vf=f"[0:v]scale=1080:1920:flags=lanczos,setsar=1,fps=30[b];[1:v]format=rgba[o];[b][o]overlay=0:0,format=yuv420p"
    vf+= f",fade=t=in:d={F}" if first and i>0 else '';vf+= f",fade=t=out:st={d-F:.3f}:d={F}" if last and i<len(M)-1 else ''
    af=f"[0:a]highpass=f=70,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150,afade=t=in:d=0.03,afade=t=out:st={d-0.05:.3f}:d=0.05,aresample=48000"
    o=f'{tmp}/p{i:03d}.mov'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',f'{s0:.3f}','-to',f'{s1:.3f}','-i',src,'-i',f'{tmp}/c{i:03d}.png','-filter_complex',vf+'[v];'+af+'[a]',
      '-map','[v]','-map','[a]','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le',o],check=True);L.append(f"file '{o}'")
open(f'{tmp}/l.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{tmp}/l.txt','-af','loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000','-c:v','libx264','-crf','19','-preset','medium','-tune','film',
 '-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
subprocess.run(['rm','-rf',tmp]);print('pieces',len(M))
for m in M: print(m[0],round(m[2],2),round(m[3],2))
