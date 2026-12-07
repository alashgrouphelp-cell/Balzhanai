# Whisper large-v3 (ru) word timestamps for the three voice sources -> build/asr.json
# Run: HF_HUB_DISABLE_XET=1 python3 asr.py
import subprocess,numpy as np,json
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
U='/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/'
out={}
for f in ['7386b2a8-IMG_2794.mov','c23e0aa9-IMG_2797.mov','9e0382e2-a267efed-3804-4a27-aadc-52ce030f4f01.mov']:
    au=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',U+f,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(au,language='ru',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    out[f]=[dict(w=w.word.strip(),a=round(w.start,2),e=round(w.end,2)) for s in segs for w in s.words]
    print(f,' '.join(w['w'] for w in out[f]),flush=True)
json.dump(out,open('build/asr.json','w'),ensure_ascii=False)
