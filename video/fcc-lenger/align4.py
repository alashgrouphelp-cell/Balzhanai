# Subtitle timing v4: sentence anchors from align3 (real pauses), then words spread by syllable count
# over the *voiced* time of each sentence (silences skipped). Peak counts drifted up to +-20% per sentence,
# voiced-time spreading is steadier. Whole 2-3 word phrase shown, current word highlighted.
import numpy as np, json, wave
exec(open('align3.py').read().split("W1=snapW(W1")[0])
w=wave.open('build/speech.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
h=sr//100; n=len(x)//h; db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)
voiced=db>np.percentile(db[db>-100],90)-22
def spread(chunks,lo,hi,base):
    i0,i1=int(lo*100),int(hi*100); v=voiced[i0:i1].copy()
    on=np.argmax(v); off=len(v)-np.argmax(v[::-1]); idx=np.arange(on,off)
    cum=np.cumsum(v[on:off]); tot=cum[-1]
    words=[(ci,wd) for ci,c in enumerate(chunks) for wd in c.split(' ')]
    S=sum(max(syl(wd),0) for _,wd in words); k=0; out=[]
    for ci,wd in words:
        nsy=syl(wd)
        if nsy==0: out[-1]['w']+=' '+wd; continue
        a=(i0+idx[np.searchsorted(cum,tot*k/S)])/100; k+=nsy
        e=(i0+idx[min(len(idx)-1,np.searchsorted(cum,tot*k/S))])/100
        out.append(dict(c=ci+base,w=wd,a=round(a-0.05,3),e=round(e,3)))
    return out
vend=vo_map(22.59)
W=spread(S1,0.25,5.45,0)
# voiceover S2 as actually spoken (user: "Бүгін біз Леңгір қаласындамыз"); 10 + 19 syllables = the 29 peaks, break at the dip src 2.45 s
S2a=['Бүгін біз','Леңгір қаласындамыз.']; S2b=['Бүгінгі нысанымыз —','үш қабатты','коммерциялық ғимарат.']
b2=vo_map(2.45)
W+=spread(S2a,TL['s2']-0.05,b2,10)+spread(S2b,b2,TL['s3'],12)
for k,(S,lo,hi) in enumerate([(S3,TL['s3'],TL['s4']),(S4,TL['s4'],TL['s5']),(S5,TL['s5'],vend+0.1)]):
    W+=spread(S,lo,hi,[15,19,25][k])
SL=spread(['FCC — берік ғимараттардың сенімді негізі!'],TL['end'],33.3,50)
subs=[]
for ci in sorted(set(x['c'] for x in W)):
    ws=[x for x in W if x['c']==ci]
    subs.append(dict(a=ws[0]['a'],b=ws[-1]['e']+0.15,ws=[dict(w=x['w'],a=x['a']) for x in ws]))
for s,nx in zip(subs,subs[1:]): s['b']=min(s['b'],nx['a']-0.02)
SLOG=[dict(w=x['w'],a=x['a']) for x in SL]
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';window.TL='+json.dumps(TL)+';window.SLOG='+json.dumps(SLOG,ensure_ascii=False)+';')
for s in subs: print(f"{s['a']:.2f}-{s['b']:.2f}", ' | '.join(f"{w['w']}@{w['a']:.2f}" for w in s['ws']))
print(SLOG)
