# Cut breaths/pauses in the voice; keep K s of each gap. Writes vo/voice_tight.wav and prints the gap list.
import numpy as np, wave, json
SR=48000; K=0.14
GAPS=[(7.65,7.98),(8.52,8.90),(9.71,10.09),(16.93,17.22),(21.12,21.99),(27.97,28.25),(34.97,35.35)]
w=wave.open('vo/voice_clean.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)
assert sr==SR, sr
xf=int(.01*SR); out=x[:0]; pos=0
for s,e in GAPS:
    a=int((s+K/2)*SR); b=int((e-K/2)*SR)
    seg=x[pos:a]
    if len(out): r=np.linspace(0,1,xf); seg=seg.copy(); seg[:xf]=seg[:xf]*r+out[-xf:]*(1-r); out=out[:-xf]
    out=np.concatenate([out,seg]); pos=b
seg=x[pos:].copy(); r=np.linspace(0,1,xf); seg[:xf]=seg[:xf]*r+out[-xf:]*(1-r); out=np.concatenate([out[:-xf],seg])
with wave.open('vo/voice_tight.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(out.astype('<i2').tobytes())
json.dump({'K':K,'GAPS':GAPS},open('vo/gaps.json','w'))
print('old',len(x)/SR,'new',len(out)/SR)
