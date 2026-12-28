# python3 build.py segs.json out.mp4 : cut chosen phrases from the no-subtitle clips (../all/nosub/<id>.mp4) and join; dip to black between speakers
import json,subprocess,sys,os,tempfile
S=json.load(open(sys.argv[1]));out=sys.argv[2];q=lambda x:round(max(0,x)*30)/30
M=[]                                   # merge touching pieces of the same speaker
for k,a,b,_ in S:
    if M and M[-1][0]==k and a-M[-1][2]<0.3: M[-1][2]=max(M[-1][2],b)
    else: M.append([k,a,b])
tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out)));L=[];F=0.25
for i,(k,a,b) in enumerate(M):
    a,b=q(a),q(b);d=b-a;first=i==0 or M[i-1][0]!=k;last=i==len(M)-1 or M[i+1][0]!=k
    vf=['fps=30'];af=[]
    vf+= [f'fade=t=in:d={F}'] if first and i>0 else [];vf+= [f'fade=t=out:st={d-F:.3f}:d={F}'] if last and i<len(M)-1 else []
    af=[f'afade=t=in:d={F if first and i>0 else 0.04}',f'afade=t=out:st={d-(F if last else 0.06):.3f}:d={F if last else 0.06}']
    o=f'{tmp}/p{i:03d}.mov'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(a),'-to',str(b),'-i',f'../all/nosub/{k}.mp4','-vf',','.join(vf),'-af',','.join(af),
      '-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o],check=True);L.append(f"file '{o}'")
open(f'{tmp}/l.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{tmp}/l.txt','-c:v','libx264','-crf','19','-preset','medium','-tune','film',
 '-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
subprocess.run(['rm','-rf',tmp]);print('pieces',len(M))
