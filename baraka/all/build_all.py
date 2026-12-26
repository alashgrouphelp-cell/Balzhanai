# python3 build_all.py out.mp4 clip1.mp4 clip2.mp4 ... : join interview clips with short dip-to-black between them
import subprocess,sys
out=sys.argv[1];C=sys.argv[2:];ins=[];f=[];F=0.25
for i,c in enumerate(C):
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',c]))
    ins+=['-i',c]
    vi=f"fade=t=in:d={F}," if i else ''
    ai=f"afade=t=in:d={F}," if i else ''
    vo=f",fade=t=out:st={d-F:.3f}:d={F}" if i<len(C)-1 else ''
    ao=f",afade=t=out:st={d-F:.3f}:d={F}" if i<len(C)-1 else ''
    f.append(f"[{i}:v]{vi}setsar=1,format=yuv420p{vo}[v{i}]");f.append(f"[{i}:a]{ai}aresample=48000{ao}[a{i}]")
f.append(''.join(f'[v{i}][a{i}]' for i in range(len(C)))+f'concat=n={len(C)}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','21','-tune','film',
 '-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True);print('ok')
