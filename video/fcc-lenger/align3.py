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
        out.append(dict(c=ci,w=w,a=float(pt[i0])-0.07,e=float(pt[i1])+0.12))
    return out
pieces=[]
# (chunks, source, keep-window in source, source->final mapping)
S1=['FCC өнімдері','еліміздің түрлі','құрылыс нысандарында','қолданылып келеді.']
S2a=['Бүгінгі нысанымыз —','Леңгір қаласында','бой көтеріп']
S2b=['жатқан үш қабатты','коммерциялық ғимарат.']
S3=['Бұл нысанның құрылысына','біздің зауытта өндірілген','темірбетон жабын плиталары','сатып алынды.']
S4=['Біз жеке құрылыс','нысандарымен қатар,','ауқымды коммерциялық','және тұрғын үй','жобаларымен де','жұмыс істейміз.']
S5=['Құрылыс нысаныңызға','қажетті жабын плиталарының','өлшемдері мен бағасын','білу үшін','төмендегі номерге','ватсапқа өтіңіз']
NEWREC=U+'917c8992-f536c86b-3304-4ea8-a238-d3a5b6ce607c.mov'
KEEP=[(5.55,10.10),(10.28,15.88),(16.92,18.78),(19.38,19.92),(20.18,22.50)]  # must match voice.sh
def vo_map(t):
    c=0
    for i,(a,b) in enumerate(KEEP):
        if a<=t<b: return t-a+c+VOFF
        c+=b-a+(0.12 if i==1 else 0)
    return None
pk=peaks(U+'163cd83b-IMG_2785.mov'); W1=align(S1,pk[pk<5.4]-0.2)
pk=peaks(U+'d2cef772-IMG_2788.mov'); W2=align(S2a,pk[pk<3.45]+8.25)
pk=peaks(U+'2ebd9681-IMG_2789.mov'); W3=align(S2b,pk[(pk>0.25)&(pk<2.75)]-0.25+11.7)
VOFF=14.3
pk=[vo_map(t) for t in peaks(NEWREC)]; pk=np.array([p for p in pk if p is not None])
print('voiceover peaks used',len(pk),'script syl',sum(syl(w) for c in S3+S4+S5 for w in c.split(' ')))
# sentence anchors = real pauses in the recording (src 11.1 = S3|S4, 15.88 = S4|S5)
b34=vo_map(11.1); b45=vo_map(16.92)-0.06
print('anchors',round(b34,2),round(b45,2),'peaks per sentence',sum(pk<b34),sum((pk>=b34)&(pk<b45)),sum(pk>=b45))
W4=align(S3,pk[pk<b34])+[dict(x,c=x['c']+4) for x in align(S4,pk[(pk>=b34)&(pk<b45)])]+[dict(x,c=x['c']+10) for x in align(S5,pk[pk>=b45])]
subs=[]
for W in (W1,W2,W3,W4):
    for ci in sorted(set(x['c'] for x in W)):
        ws=[x for x in W if x['c']==ci]
        subs.append(dict(a=ws[0]['a'],b=ws[-1]['e']+0.1,ws=[dict(w=x['w'],a=x['a']) for x in ws]))
for s,n in zip(subs,subs[1:]): s['b']=min(s['b'],n['a']-0.02)
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';')
for s in subs: print(f"{s['a']:.2f}-{s['b']:.2f}", ' '.join(w['w'] for w in s['ws']))
