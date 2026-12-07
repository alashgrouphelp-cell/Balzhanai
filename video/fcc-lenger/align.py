# Syllable-nucleus alignment of the known script to build/voice_cut.wav (no ASR available).
# Detect intensity peaks (300-3000 Hz band) separated by >=2.5 dB dips, then map script syllables to peaks in order.
import numpy as np, wave, json, re, sys
w=wave.open('build/voice_cut.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
hop=int(sr*0.01); win=int(sr*0.03)
frames=np.lib.stride_tricks.sliding_window_view(x,win)[::hop]
F=np.abs(np.fft.rfft(frames*np.hanning(win),axis=1))**2; f=np.fft.rfftfreq(win,1/sr)
band=F[:,(f>300)&(f<3000)].sum(1); db=10*np.log10(band+1e-12)
db=np.convolve(db,np.ones(5)/5,'same'); T=np.arange(len(db))*0.01+win/2/sr
floor=np.percentile(db,15); thr=max(db)-28
peaks=[]
for i in range(3,len(db)-3):
    if db[i]==max(db[i-3:i+4]) and db[i]>thr:
        if peaks:
            j=peaks[-1]; dip=min(db[j:i+1])
            if min(db[j],db[i])-dip<2.5:
                if db[i]>db[j]: peaks[-1]=i
                continue
        peaks.append(i)
pt=T[peaks]
print('peaks',len(pt))
V='аәеёиоөуұүыіэюяАӘЕЁИОӨУҰҮЫІЭЮЯ'
segs=json.load(open('subs_text.json'))
words=[]; 
for chunks in segs:
    for ci,c in enumerate(chunks):
        for wd in c.split(' '):
            words.append(dict(w=wd,n=max(1,sum(ch in V for ch in wd)),chunk=c))
tot=sum(wd['n'] for wd in words); print('syllables',tot)
# map syllable k (0..tot-1) -> peak index proportionally (handles count mismatch)
k=0
for wd in words:
    i0=int(round(k*(len(pt)-1)/(tot-1))); k+=wd['n']
    wd['a']=float(pt[i0])-0.08
for a,b in zip(words,words[1:]): a['b']=b['a']
words[-1]['b']=float(pt[-1])+0.25
json.dump(words,open('build/word_times.json','w'),ensure_ascii=False,indent=0)
for wd in words[:12]+words[-8:]: print(f"{wd['a']:.2f} {wd['w']}")
