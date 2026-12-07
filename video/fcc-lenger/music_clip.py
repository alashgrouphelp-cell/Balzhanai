# Music from the user's own clip (d673543c ... .mov, ~98.6 BPM): 4-bar loop, downbeat placed on the first montage cut (5.25 s).
import numpy as np, subprocess, wave, json
U='/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/'
SR=48000; DUR=33.31; N=int(SR*DUR)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',U+'d673543c-copy_0A35F26C-43BD-4DD6-85AE-A9A52BE790E6.mov','-vn','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
BAR=4*60/98.58; L0=0.19; LL=4*BAR
loop=x[int(L0*SR):int((L0+LL)*SR)]; n=len(loop); xf=int(0.03*SR)
loop[:xf]=loop[:xf]*np.linspace(0,1,xf)+x[int((L0+LL)*SR):int((L0+LL)*SR)+xf]*np.linspace(1,0,xf)  # seamless wrap
off=int(((BAR-(5.25%BAR))%BAR)*SR)
out=loop[(np.arange(N)+off)%n]
t=np.arange(N)/SR
out*=np.where(t<5.25,0.55,1.0)*np.clip((DUR-t)/1.5,0,1)  # quieter under the opening line, fade at the end
out/=np.abs(out).max()/0.9
with wave.open('build/music.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok',N/SR)
