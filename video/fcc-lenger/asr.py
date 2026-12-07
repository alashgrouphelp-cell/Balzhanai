# Whisper (faster-whisper, kk) word timestamps for the voice sources -> build/asr.json. Run: HF_HUB_DISABLE_XET=1 python3 asr.py medium
import sys,json
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device='cpu',compute_type='int8')
U='/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/'
out={}
for f in ['72454a46-f536c86b-3304-4ea8-a238-d3a5b6ce607c.mov','163cd83b-IMG_2785.mov','d2cef772-IMG_2788.mov']:
    import subprocess,numpy as np
    au=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',U+f,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(au,language='kk',word_timestamps=True,beam_size=5)
    ws=[dict(w=w.word.strip(),a=round(w.start,2),e=round(w.end,2)) for s in segs for w in s.words]
    out[f]=ws; print(f,' '.join(f"{w['w']}[{w['a']}]" for w in ws),flush=True)
json.dump(out,open('build/asr.json','w'),ensure_ascii=False)
