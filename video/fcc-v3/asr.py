# Whisper large-v3 transcript (auto language) of the interview -> build/asr.json
# Run: HF_HUB_DISABLE_XET=1 python3 asr.py <video>
import sys,subprocess,numpy as np,json
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
au=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
segs,info=m.transcribe(au,word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=False)
print('lang',info.language,info.language_probability,flush=True)
S=[]
for s in segs:
    S.append(dict(a=round(s.start,2),e=round(s.end,2),t=s.text.strip(),ws=[dict(w=w.word.strip(),a=round(w.start,2),e=round(w.end,2)) for w in s.words]))
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}",flush=True)
json.dump(S,open('build/asr.json','w'),ensure_ascii=False)
