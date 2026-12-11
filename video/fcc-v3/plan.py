# Interview reel: cut pauses and "ыы/аа" fillers (gaps > 0.35 s between Whisper words), corrected Kazakh
# subtitles (questions on top, answers at the bottom), output build/cuts.json + build/subs.js.
import json,numpy as np,subprocess
SRC='/tmp/claude-0/s/883168474685/scratchpad/dl3/v.mov'
A=json.load(open('build/asr.json')); G=json.load(open('build/asr_gaps.json'))
W=[w for s in A for w in s['ws'] if not (16.3<w['a']<26.6 or 54.5<w['a']<84.2)]
W+=[w for s in G for w in s['ws']]
W+=[dict(w='Плиталардың',a=56.2,e=57.25),dict(w='арматурасы,',a=57.32,e=58.0),dict(w='Плитаның',a=66.12,e=66.9),dict(w='размеріне',a=67.02,e=67.85),dict(w='байланысты.',a=67.9,e=68.6)]
W=sorted(W,key=lambda w:w['a'])
TAIL=1.0; END_SRC=116.2+0.35
keep=[];a=0.0
for p,q in zip(W,W[1:]):
    s,e=p['e']+0.12,q['a']-0.08
    if q['a']-p['e']>0.35 and e-s>0.15: keep.append((a,s)); a=e
keep.append((a,END_SRC))
# acoustic fillers (fillers.py): sustained "ыыы/ааа/ммм"; skip the two that sit inside the name and "FCC"
F=[(x,y) for x,y in json.load(open('build/fillers.json')) if not (4.8<x<5.4 or 17.0<x<17.8)]
def subtract(keep,cuts):
    out=[]
    for a,b in keep:
        segs=[(a,b)]
        for x,y in cuts:
            x,y=x+0.1,y-0.06
            if y-x<0.15: continue
            nxt=[]
            for p,q in segs:
                if y<=p or x>=q: nxt.append((p,q)); continue
                if x-p>0.05: nxt.append((p,x))
                if q-y>0.05: nxt.append((y,q))
            segs=nxt
        out+=segs
    return out
keep=subtract(keep,F)
def fmap(t):
    c=0
    for s,e in keep:
        if t<s: return c
        if t<e: return c+t-s
        c+=e-s
    return c
DUR_CUT=fmap(1e9); OUTRO=3.2; DUR=round(DUR_CUT+OUTRO,2)
# corrected lines: (kind, src start, src end, text)
L=[('q',0.0,3.58,'Аға, есіміңіз кім? FCC компаниясында қандай қызмет атқарасыз?'),
('a',3.8,6.48,'Менің есімім — Лалиев Сардар Сабиржанович.'),
('a',6.9,13.28,'Осы FCC зауытында жабын плиталар өндіру цехының бастығы болып жұмыс істеймін.'),
('q',13.7,15.92,'Плиталарыңыздың өлшемдері қандай?'),
('a',16.4,26.58,'Біздің FCC зауытында ең қысқасы 1,80-нен бастап 7,60-қа дейін, ортасындағы барлық өлшемдегі плиталар бар.'),
('q',26.62,29.44,'Қандай бетон маркасын қолданасыздар?'),
('a',29.44,37.08,'Біз жабын плиталарға 250 маркадан бастап 450 маркаға дейін бетон маркасын қолданамыз.'),
('a',37.52,46.72,'Бетон маркасы плитаның ұзындығына қарай 250, 300, 350, 400 марка болып бөлінеді.'),
('a',47.1,50.04,'Сол маркадағы бетондарды плитаның ұзындығына қарай қолданамыз.'),
('q',50.42,54.76,'Плиталардың арматурасы қалай жасалады, беріктігі неге байланысты?'),
('a',56.2,64.7,'Плиталардың арматурасы — біз қолданатын плитаның ішіндегі арматуралар диаметрі 14-тік және 16-лық.'),
('a',66.12,68.6,'Плитаның размеріне байланысты.'),
('a',69.5,72.38,'Плита ішіндегі арматураның саны өзгеріп тұрады.'),
('a',72.95,76.16,'5 арматура, 6 арматура, 7 арматура болып өзгеріп тұрады.'),
('a',76.18,80.28,'Сол сияқты 14-тік, 16-лығы да өзгеріп тұрады.'),
('a',80.6,84.06,'7,20-дан ұзын плиталарда 16-лық арматура қолданамыз.'),
('q',84.76,86.52,'Плита неше уақытта дайын болады?'),
('a',86.96,93.42,'Бір плитаны құю үшін бірнеше кезеңнен өтіп, арматурасы дайындалады.'),
('a',93.44,95.3,'Одан кейін бетоны құйылады.'),
('a',95.32,101.28,'Бетон құйылып болған соң, плита құйылып болған соң, арнайы пар камерасына салынады.'),
('a',101.92,106.26,'Парда 6 сағаттан 8 сағатқа дейін пар беріліп тұрады.'),
('a',108.04,116.2,'Сегіз сағаттан кейін ертесіне шығып, кесіліп, плитаның дайын өнімін шығарып, склад ішінде қалауын бастаймыз.')]
VOW='аәеёиоөуұүыіэюяАӘЕЁИОӨУҰҮЫІЭЮЯ'
def wt(w): return max(1,sum(c in VOW for c in w)+sum(c.isdigit() for c in w))
# word timings: Whisper on the cut speech (build/words_out*.json), aligned to the corrected words
import difflib,re
P=[w for w in json.load(open('build/words_out.json')) if not (21.0<w['a']<25.4 or 27.3<w['a']<46.7)]
g=json.load(open('build/words_out_gaps.json'))
P+=[w for w in g[0] if w['a']>=21.5]+[w for w in g[4] if w['a']<33.5]+g[2]+[w for w in g[3] if w['a']>=39.4]
P=sorted(P,key=lambda w:w['a'])
norm=lambda w:re.sub(r'[^0-9a-zа-яёәғқңөұүһі]','',w.lower())
def sim(a,b):
    a,b=norm(a),norm(b)
    return difflib.SequenceMatcher(None,a,b).ratio() if a and b else 0
def align_times(words,fs,fe):
    cand=[w for w in P if fs-0.5<=w['a']<=fe+0.3]
    n,m=len(words),len(cand); D=np.full((n+1,m+1),-1e9); D[0,:]=0; D[:,0]=np.arange(n+1)*-0.3; B={}
    D[0,:]=np.arange(m+1)*-0.05
    for i in range(1,n+1):
        for j in range(1,m+1):
            opts=[(D[i-1,j-1]+sim(words[i-1],cand[j-1]['w'])-0.35,(i-1,j-1,1)),(D[i-1,j]-0.3,(i-1,j,0)),(D[i,j-1]-0.05,(i,j-1,0))]
            D[i,j],B[i,j]=max(opts,key=lambda o:o[0])
    i,j=n,int(np.argmax(D[n]));T=[None]*n
    while i>0 and j>0:
        pi,pj,mt=B[i,j]
        if mt: T[i-1]=cand[j-1]['a']
        i,j=pi,pj
    # fill gaps by interpolation (syllable weighted)
    known=[(k,t) for k,t in enumerate(T) if t is not None]
    if not known: return [fs+(fe-fs)*k/n for k in range(n)]
    anchors=[(-1,fs)]+known+[(n,fe)]
    for (k0,t0),(k1,t1) in zip(anchors,anchors[1:]):
        for k in range(k0+1,k1): T[k]=t0+(t1-t0)*(k-k0)/(k1-k0)
    for k in range(1,n): T[k]=max(T[k],T[k-1]+0.08)
    return T
subs=[];qs=[]
for kind,s,e,txt in L:
    ws=txt.split(' ');fs,fe=fmap(s),fmap(e); TT=align_times(ws,fs,fe)
    if kind=='q':
        tot=sum(wt(w) for w in ws);acc=0;out=[]
        for k,w in enumerate(ws): out.append(dict(w=w,a=round(TT[k]-0.05,3)))
        qs.append(dict(a=fs-0.1,b=fe+0.6,ws=out)); continue
    # answers: chunks of ~3 words / <=26 chars
    ch=[];cur=[]
    for w in ws:
        if cur and (len(' '.join(cur+[w]))>24 or len(cur)>=3): ch.append(cur);cur=[]
        cur.append(w)
    ch.append(cur)
    k=0
    for ci,c in enumerate(ch):
        o=[]
        for w in c: o.append(dict(w=w,a=round(TT[k]-0.05,3)));k+=1
        nb=TT[k]-0.07 if k<len(ws) else fe+0.15
        subs.append(dict(a=o[0]['a'],b=round(nb,3),ws=o))
for x,y in zip(subs,subs[1:]): x['b']=min(x['b'],y['a']-0.02) if y['a']-x['b']<0.4 else x['b']
for x,y in zip(qs,qs[1:]): x['b']=min(x['b'],y['a']-0.05)
TL=dict(name_a=fmap(3.8),name_b=fmap(13.28),end=round(DUR_CUT,2),dur=DUR)
BR=[(50.34,54.88,'0d6c3d38-IMG_2367.mov',2.0),   # covers the host reading from paper
(31.0,34.5,'edd30af3-IMG_7017.mov',0.5),(41.6,44.6,'167cff02-IMG_7020.mov',0.3),
(60.0,61.6,'540331e7-IMG_7015.mov',0.0),(73.0,76.0,'377e1857-IMG_7007.mov',0.0),
(89.0,92.6,'ee3f302b-IMG_7016.mov',0.2),(93.4,95.3,'580b56ec-IMG_7021.mov',0.5),(96.6,99.8,'b436ee99-IMG_7022.mov',0.0),
(102.4,105.6,'baa4cfc8-IMG_7026.mov',0.0),(110.2,113.2,'1cc14f0c-IMG_7025.mov',0.0),(113.4,115.0,'b18d8a79-IMG_7033.mov',0.0)]
broll=[dict(a=round(fmap(a),3),b=round(fmap(b),3),f=f,o=o) for a,b,f,o in BR]
json.dump(dict(keep=keep,dur=DUR,dur_cut=DUR_CUT,broll=broll),open('build/cuts.json','w'))
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';window.QS='+json.dumps(qs,ensure_ascii=False)+';window.TL='+json.dumps(TL)+';')
print(len(keep),'segments, cut dur',round(DUR_CUT,2),'total',DUR); print(TL)
