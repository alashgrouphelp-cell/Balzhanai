# Word timing by mapping script syllables onto detected syllable peaks (counts match the script within ~3%).
import numpy as np, subprocess, json
U='/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/'
VOW='аәеёиоөуұүыіэюяАӘЕЁИОӨУҰҮЫІЭЮЯ'
def peaks(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
    hop=480;win=1440;fr=np.lib.stride_tricks.sliding_window_view(x,win)[::hop]
    F=np.abs(np.fft.rfft(fr*np.hanning(win),axis=1))**2;fq=np.fft.rfftfreq(win,1/48000)
    db=10*np.log10(F[:,(fq>300)&(fq<3000)].sum(1)+1e-12);thr=db.max()-28;pk=[]
    for i in range(3,len(db)-3):
        if db[i]==max(db[i-3:i+4]) and db[i]>thr:
            if pk and min(db[pk[-1]],db[i])-min(db[pk[-1]:i+1])<1.0:
                if db[i]>db[pk[-1]]: pk[-1]=i
                continue
            pk.append(i)
    return np.array(pk)/100+0.015
def syl(w): return 3 if w.startswith('FCC') else sum(c in VOW for c in w)
def align(chunks,pt):
    words=[(ci,w) for ci,c in enumerate(chunks) for w in c.split(' ')]
    S=sum(syl(w) for _,w in words); k=0; out=[]
    for ci,w in words:
        n=syl(w)
        if n==0: out[-1]['w']+=' '+w; continue
        i0=int(round(k*(len(pt)-1)/(S-1))); i1=int(round((k+n-1)*(len(pt)-1)/(S-1))); k+=n
        out.append(dict(c=ci,w=w,a=float(pt[i0])-0.12,e=float(pt[i1])+0.12))
    return out
pieces=[]
# (chunks, source, keep-window in source, source->final mapping)
S1=['FCC өнімдері','еліміздің түрлі','құрылыс нысандарында','қолданылып келеді.']
S2a=['Бүгінгі нысанымыз —','Леңгір қаласында','бой көтеріп']
S2b=['жатқан үш қабатты','коммерциялық ғимарат.']
S3=['Бұл нысанның құрылысына','біздің зауытта өндірілген','темірбетон жабын плиталары','сатып алынды.']
S4=['Біз жеке құрылыс','нысандарымен қатар,','ауқымды коммерциялық','және тұрғын үй','жобаларымен де','жұмыс істейміз.']
S5=['Құрылыс нысаныңызға','қажетті жабын плиталарының','өлшемдері мен бағасын','білу үшін','төмендегі номерге','ватсапқа өтіңіз']
NEWREC=U+'72454a46-f536c86b-3304-4ea8-a238-d3a5b6ce607c.mov'
KEEP=[(0.78,10.18),(10.25,15.98),(16.90,20.02),(20.15,22.60)]  # must match voice.sh
def vo_map(t):
    c=0
    for i,(a,b) in enumerate(KEEP):
        if a<=t<b: return t-a+c+VOFF
        c+=b-a+(0.12 if i==1 else 0)
    return None
pk=peaks(U+'163cd83b-IMG_2785.mov'); W1=align(S1,pk[pk<5.4])
VOFF=8.25
pk=[vo_map(t) for t in peaks(NEWREC)]; pk=np.array([p for p in pk if p is not None])
print('voiceover peaks used',len(pk),'script syl',sum(syl(w) for c in S3+S4+S5 for w in c.split(' ')))
# sentence anchors = the real pauses in the recording: src 5.5 = S2|S3, 10.06-10.28 = S3|S4 (longest mid pause), 15.9-16.9 = S4|S5
b23=vo_map(5.5); b34=vo_map(10.25)-0.05; b45=vo_map(16.90)-0.06
sel=lambda lo,hi: pk[(pk>=lo)&(pk<hi)]
print('anchors',round(b23,2),round(b34,2),round(b45,2))
W4=[]
for k,(S,lo,hi) in enumerate([(S2a+S2b,0,b23),(S3,b23,b34),(S4,b34,b45),(S5,b45,99)]):
    base=[0,5,9,15][k]; W4+=[dict(x,c=x['c']+base) for x in align(S,sel(lo,hi))]
vend=vo_map(22.59)
TL=dict(s2=VOFF,s3=round(b23,2),s4=round(b34,2),s5=round(b45,2),wa=round([x for x in W4 if x['w']=='төмендегі'][0]['a'],2),end=round(vend+0.15,2))
json.dump(TL,open('build/tl.json','w'))
print('TL',TL)
import wave as _w
sw=_w.open('build/speech.wav'); _x=np.frombuffer(sw.readframes(sw.getnframes()),np.int16).astype(float)/32768
_h=sw.getframerate()//100; _n=len(_x)//_h; _db=np.convolve(20*np.log10(np.sqrt((_x[:_n*_h].reshape(_n,_h)**2).mean(1))+1e-6),np.ones(3)/3,'same')
DIPS=[i/100 for i in range(12,_n-12) if _db[i]==_db[i-6:i+7].min() and _db[i-12:i].max()-_db[i]>8 and _db[i+1:i+13].max()-_db[i]>8]
def snapW(W,keep=()):  # keep: chunks whose start stays on the sentence anchor
    chunks=sorted(set(x['c'] for x in W)); starts={}
    for c in chunks:
        ws=[x for x in W if x['c']==c]; t=ws[0]['a']
        near=[] if c in keep else [d for d in DIPS if abs(d+0.03-t)<0.3]
        starts[c]=min(near,key=lambda d:abs(d+0.03-t))+0.03 if near else t
    for k,c in enumerate(chunks):
        ws=[x for x in W if x['c']==c]; a=starts[c]
        b=starts[chunks[k+1]] if k+1<len(chunks) else ws[-1]['e']
        tot=sum(syl(x['w'].split(' ')[0]) or 1 for x in ws); acc=0
        for x in ws:
            x['a']=a+(b-a)*acc/tot; acc+=syl(x['w'].split(' ')[0]) or 1
        ws[-1]['e']=max(ws[-1]['e'],ws[-1]['a']+0.3)
    return W
W1=snapW(W1,keep=(0,)); W4=snapW(W4,keep=(0,5,9,15))
subs=[]
for W in (W1,W4):
    for ci in sorted(set(x['c'] for x in W)):
        ws=[x for x in W if x['c']==ci]
        subs.append(dict(a=ws[0]['a'],b=ws[-1]['e']+0.1,ws=[dict(w=x['w'],a=x['a']) for x in ws]))
for s,n in zip(subs,subs[1:]): s['b']=min(s['b'],n['a']-0.02)
# outro slogan spoken on camera (IMG_2788, in-point 0 at TL.end)
pk5=peaks(U+'d2cef772-IMG_2788.mov'); W5=align(['FCC — берік ғимараттардың сенімді негізі!'],pk5)
SLOG=[dict(w=x['w'],a=round(x['a']+TL['end'],3)) for x in W5]; print('slogan',SLOG)
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';window.TL='+json.dumps(TL)+';window.SLOG='+json.dumps(SLOG,ensure_ascii=False)+';')
for s in subs: print(f"{s['a']:.2f}-{s['b']:.2f}", ' '.join(w['w'] for w in s['ws']))
