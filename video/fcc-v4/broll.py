# Assemble build/base.mp4: build/main.mp4 with b-roll cutaways (cuts.json 'broll', output times) replacing the picture.
import json,subprocess
U='/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/'
c=json.load(open('build/cuts.json'));dur=c['dur'];B=sorted(c['broll'],key=lambda x:x['a'])
G="eq=contrast=1.1:saturation=1.22:brightness=0.005,colorbalance=rs=0.02:bs=-0.02,vignette=PI/5"
pieces=[];t=0.0
for x in B:
    if x['a']>t: pieces.append(('main',t,x['a'],None))
    pieces.append((x['f'],x['a'],x['b'],x['o'])); t=x['b']
pieces.append(('main',t,dur,None))
lst=[]
for i,(f,a,b,o) in enumerate(pieces):
    n=f'build/p{i:02d}.mp4'; d=round(b-a,3)
    if f=='main': cmd=['ffmpeg','-v','error','-y','-ss',str(a),'-i','build/main.mp4','-t',str(d),'-an','-vf','fps=30']
    else:
        L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',U+f],capture_output=True,text=True).stdout)
        o=max(0,min(o,L-d-0.05)); sp=max(1.0,d/(L-o-0.05))   # slow down if the clip is too short
        cmd=['ffmpeg','-v','error','-y','-ss',str(o),'-i',U+f,'-an','-vf',f'setpts={sp:.3f}*PTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,{G}','-t',str(d)]
    subprocess.run(cmd+['-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p',n],check=True); lst.append(f"file '{n.split('/')[1]}'")
open('build/plist.txt','w').write('\n'.join(lst)+'\n')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','build/plist.txt','-c','copy','build/base.mp4'],check=True)
print(len(pieces),'pieces')
