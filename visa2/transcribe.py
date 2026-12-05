import sys, json
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
import wave, numpy as np
w=wave.open(src); audio=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
segs, info = m.transcribe(audio, language="kk", word_timestamps=True, vad_filter=False, beam_size=5, condition_on_previous_text=False, no_speech_threshold=0.3, hallucination_silence_threshold=1.0)
res = []
for s in segs:
    res.append({"s": round(s.start,2), "e": round(s.end,2), "text": s.text.strip(),
                "words": [{"w": w.word.strip(), "s": round(w.start,2), "e": round(w.end,2), "p": round(w.probability,2)} for w in s.words]})
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}", flush=True)
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
