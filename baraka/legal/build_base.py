# python3 build_base.py out.mov src1 keep1.json src2 keep2.json ... : render kept pieces one by one (low memory), alternate punch-in, then concat + audio cleanup
import json,subprocess,sys,os,tempfile
out=sys.argv[1];P=sys.argv[2:];q=lambda x:round(x*30)/30
tmp=tempfile.mkdtemp(dir=os.path.dirname(out));lst=[];n=0;t=0;bounds=[]
for s in range(0,len(P),2):
    bounds.append(round(t,3))
    for a,b in json.load(open(P[s+1])):
        a,b=q(a),q(b);z=1.0 if n%2==0 else 1.07;o=f'{tmp}/p{n:03d}.mov'
        vf=f"scale={round(1080*z)}:{round(1920*z)}:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.35,setsar=1,fps=30"
        af=f"afade=t=in:d=0.015,afade=t=out:st={b-a-0.02:.3f}:d=0.02"
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(a),'-to',str(b),'-i',P[s],'-vf',vf,'-af',af,'-c:v','libx264','-crf','10','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o],check=True)
        lst.append(f"file '{o}'");n+=1;t+=b-a
open(f'{tmp}/l.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{tmp}/l.txt','-c:v','copy',
 '-af','highpass=f=70,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000','-c:a','pcm_s16le',out],check=True)
subprocess.run(['rm','-rf',tmp]);print('clip starts',bounds,'total %.2f'%t)
