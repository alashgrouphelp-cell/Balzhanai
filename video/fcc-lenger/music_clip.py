# Background music: the track from the user's clip bae2275d (first 33 s, short fade in/out).
import numpy as np, subprocess, wave, json
U='/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/'
SR=48000; DUR=33.31; N=int(SR*DUR)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',U+'bae2275d-v1c044g50000d57b7mvog65rqqk2gir0.mov','-vn','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
out=x[:N].copy()
t=np.arange(N)/SR
out*=np.clip(t/0.3,0,1)*np.clip((DUR-t)/1.5,0,1)  # quieter under the opening line, fade at the end
out/=np.abs(out).max()/0.9
with wave.open('build/music.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok',N/SR)
