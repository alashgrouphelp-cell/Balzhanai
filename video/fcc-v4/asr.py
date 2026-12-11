# Whisper large-v3 (kk) in overlapping 20 s windows (whole-file decoding skipped passages) -> build/words.json
# Run: HF_HUB_DISABLE_XET=1 python3 asr.py <audio/video>
import sys,subprocess,numpy as np,json
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
D=len(x)/16000; W=[]; t=0.0; STEP=18; WIN=22
while t<D:
    seg=x[int(t*16000):int(min(D,t+WIN)*16000)]
    ss,_=m.transcribe(seg,language='kk',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    ws=[dict(w=w.word.strip(),a=round(w.start+t,2),e=round(w.end+t,2)) for s in ss for w in s.words]
    lo=t+(2 if t>0 else 0); hi=t+STEP+2 if t+WIN<D else 1e9
    W+=[w for w in ws if lo<=w['a']<hi]
    print(f"[{t:.0f}] "+' '.join(w['w'] for w in ws if lo<=w['a']<hi),flush=True)
    t+=STEP
json.dump(W,open(sys.argv[2] if len(sys.argv)>2 else 'build/words.json','w'),ensure_ascii=False)
