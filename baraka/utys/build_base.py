# Cut + punch-in zoom + upscale to 1080x1920@30 + light grade, per edit.json. usage: python build_base.py src.mp4 out.mp4
import json,subprocess,sys
E=json.load(open(__file__.rsplit('/',1)[0]+'/edit.json'));src,out=sys.argv[1:3]
fc=[];cat=''
for i,(a,b,z) in enumerate(E["segs"]):
    a,b=round(a*30)/30,round(b*30)/30  # whole frames: no audio/video drift across cuts
    w=round(720/z/2)*2;h=round(1280/z/2)*2;x=(720-w)//2;y=int((1280-h)*0.35)
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.015:.3f}:d=0.015[a{i}]")
    cat+=f"[v{i}][a{i}]"
n=len(E['segs'])
fc.append(f"{cat}concat=n={n}:v=1:a=1[vc][ac]")
fc.append("[vc]unsharp=5:5:0.7:5:5:0,eq=contrast=1.04:saturation=1.08:gamma=1.02[vo]")
fc.append("[ac]highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=5:release=120[ao]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-filter_complex',';'.join(fc),'-map','[vo]','-map','[ao]',
  '-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',out],check=True)
