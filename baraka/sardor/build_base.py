# python3 build_base.py src.mp4 out.mov : cut fillers/pauses (edit.json), alternate a gentle punch-in to hide jump cuts, 1080x1920 30fps
import json,subprocess,sys
src,out=sys.argv[1:3];E=json.load(open(__file__.rsplit('/',1)[0]+'/edit.json'))
q=lambda x:round(x*30)/30
f=[];n=len(E['segs'])
for i,(a,b) in enumerate(E['segs']):
    a,b=q(a),q(b);z=1.0 if i%2==0 else 1.07
    f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={round(1080*z)}:{round(1920*z)}:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.35,setsar=1,fps=30[v{i}]")
    f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.02:.3f}:d=0.02[a{i}]")
f.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[vc][ac]')
f.append('[ac]highpass=f=70,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[ao]')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',src,'-filter_complex',';'.join(f),'-map','[vc]','-map','[ao]',
 '-c:v','libx264','-crf','10','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le',out],check=True)
print('ok')
