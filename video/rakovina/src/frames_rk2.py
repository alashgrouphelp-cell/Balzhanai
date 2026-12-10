import subprocess, os, json
N='/tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/new3/src'
OUT='/tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit/rkframes'
b=60/105.5; P0=0.22; F=lambda k: 0 if k==0 else round((P0+k*b)*30)
order=[('3200',5,0.5),('3203',2,None),('3202',3,0.4),('3204',3,0.5),('3205',3,0.4),('3206',2,None),('3209',2,None),('3210',2,None),
 ('3212',2,None),('3213',2,None),('3211',2,None),('3207',2,None),('3208',3,None),('3214',3,None),('3215',2,None),('3196',2,None),('3216',2,0.05),('3217',2,None),('3201',3,0.5)]
k=0; segs=[]
for name,L,ss in order:
    f=f'{N}/IMG_{name}.mov'
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    n=F(k+L)-F(k); T=n/30
    if ss is None: ss=max(0.1,(d-T)/2)
    ss=min(ss,max(0,d-T-0.05))
    p=0.06
    vf=(f"fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,"
        f"scale=w='trunc(1080*(1+{p}*t/{T})/2)*2':h=-2:eval=frame:flags=lanczos,crop=1080:1920,eq=contrast=1.05:saturation=1.05:brightness=0.01,colorbalance=rm=0.02:bm=-0.015")
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f,'-frames:v',str(n),'-vf',vf,'-start_number',str(F(k)+1),f'{OUT}/%04d.png'],check=True)
    segs.append((name,k,k+L,F(k)+1,F(k+L),round(d,2),round(ss,2))); k+=L
print(json.dumps(segs)); print('beats',k,'frames',F(k))
