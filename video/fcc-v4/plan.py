# Interview #2 (sales dept): cut pauses (>0.35 s between Whisper words) and sustained fillers (fillers.py),
# subtitles as spoken (light spelling fixes), word times from Whisper (aligned), questions on top, answers bottom.
import json,numpy as np,difflib,re
W=json.load(open('build/words.json'))
# words Whisper dropped in the long pass (re-transcribed separately): the end of question 2
W+=[dict(w='құрылыс',a=20.18,e=20.64),dict(w='компаниялары',a=20.64,e=21.22),dict(w='ма?',a=21.22,e=21.38)]
for w in W:
    if w['w']=='Біздің' and 21.0<w['a']<21.5: w['a']=21.45
W=sorted(W,key=lambda w:w['a'])
END_SRC=W[-1]['e']+0.35
keep=[];a=0.0
for p,q in zip(W,W[1:]):
    s,e=p['e']+0.12,q['a']-0.08
    if q['a']-p['e']>0.35 and e-s>0.15: keep.append((a,s)); a=e
keep.append((a,END_SRC))
F=[(x,y) for x,y in json.load(open('build/fillers.json')) if not (26.7<x<27.2 or 60.1<x<60.6)]  # skip two inside words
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
# (kind, src start, src end, text) — kind: i=intro (top), q=question (top), a=answer (bottom)
L=[('i',0.0,4.98,'Бүгін біз FCC зауытында сату бөліміне жиі қойылатын сұрақтарды қоятын боламыз.'),
('q',5.14,9.5,'Аға, есіміңіз кім? Және FCC зауытында қандай лауазымдасыз?'),
('a',9.76,16.1,'Саламатсыздар ма? Есімім — Есболат. Осы FCC компаниясының сату бөлімінің маманымын.'),
('q',16.18,21.0,'Сіздердің өнімдеріңізді көбіне кімдер алады? Жеке тұлғалар ма, әлде құрылыс компаниялары ма?'),
('a',21.2,31.64,'Біздің негізгі клиенттеріміз — құрылыс компаниялары, мердігерлік ұйымдар және жеке тұлғалардан да клиенттеріміз аз емес.'),
('q',31.84,37.06,'Лотоктар мен плиталардың беріктігі мен ұзақ қызмет етуін қалай қамтамасыз етесіздер?'),
('a',38.62,55.24,'Бізде сапалы шикізат, бетон және арматура. Сонымен қатар бізде өндірісте 8 сағат технологиялық парлық кептіруден өтеді. Ол парлық дегеніміз — оның сапалы кебуіне септігін тигізеді.'),
('q',55.4,58.26,'Жеткізу қызметі бар ма? Қай қалаларға жеткізесіздер?'),
('a',59.23,71.62,'Иә, бізде жеткізу қызметі қарастырылған. Ол жеткізу қызметі бізде бірінші объектіңіздің көлемімен, орналасқан локациясы, орналасқан жеріне байланысты, оны жеке келісеміз.'),
('q',71.84,75.0,'Өнімдеріңізге жеке өлшеммен тапсырыс беруге бола ма?'),
('a',75.78,80.26,'Иә, стандарттан тыс өлшемдерді жеке өндіруге тапсырыс қабылдаймыз.'),
('q',80.32,82.64,'Сіздер қатысқан ірі нысандар қандай?'),
('a',84.48,99.68,'Біз ірі компаниялармен жұмыс істейміз. Оларды атап айтатын болсақ, бізде Integra Construction, Data Network, Hydralife, Строй Лидер және тағы басқа ірі компаниялармен жұмыс жасаймыз.')]
P=[dict(w=w['w'],a=fmap(w['a'])) for w in W]
norm=lambda w:re.sub(r'[^0-9a-zа-яёәғқңөұүһі]','',w.lower())
def sim(a,b):
    a,b=norm(a),norm(b); return difflib.SequenceMatcher(None,a,b).ratio() if a and b else 0
def align_times(words,fs,fe):
    cand=[w for w in P if fs-0.3<=w['a']<=fe+0.2]; n,m=len(words),len(cand)
    D=np.full((n+1,m+1),-1e9); D[0,:]=np.arange(m+1)*-0.05; D[:,0]=np.arange(n+1)*-0.3; B={}
    for i in range(1,n+1):
        for j in range(1,m+1):
            o=[(D[i-1,j-1]+sim(words[i-1],cand[j-1]['w'])-0.35,(i-1,j-1,1)),(D[i-1,j]-0.3,(i-1,j,0)),(D[i,j-1]-0.05,(i,j-1,0))]
            D[i,j],B[i,j]=max(o,key=lambda z:z[0])
    i,j=n,int(np.argmax(D[n]));T=[None]*n
    while i>0 and j>0:
        pi,pj,mt=B[i,j]
        if mt: T[i-1]=cand[j-1]['a']
        i,j=pi,pj
    if T[0] is None: T[0]=fs
    anc=[(k,t) for k,t in enumerate(T) if t is not None]+[(n,fe)]
    for (k0,t0),(k1,t1) in zip(anc,anc[1:]):
        for k in range(k0+1,k1): T[k]=t0+(t1-t0)*(k-k0)/(k1-k0)
    for k in range(1,n): T[k]=max(T[k],T[k-1]+0.08)
    return T
subs=[];qs=[]
for kind,s,e,txt in L:
    ws=txt.split(' ');fs,fe=fmap(s),fmap(e);TT=align_times(ws,fs,fe)
    if kind in 'iq':
        qs.append(dict(a=fs-0.1,b=fe+0.6,pill='FCC ЗАУЫТЫ' if kind=='i' else 'СҰРАҚ',ws=[dict(w=w,a=round(TT[k]-0.05,3)) for k,w in enumerate(ws)]))
        continue
    ch=[];cur=[]
    for w in ws:
        if cur and (len(' '.join(cur+[w]))>24 or len(cur)>=3): ch.append(cur);cur=[]
        cur.append(w)
    ch.append(cur);k=0
    for c in ch:
        o=[]
        for w in c: o.append(dict(w=w,a=round(TT[k]-0.05,3)));k+=1
        subs.append(dict(a=o[0]['a'],b=round(TT[k]-0.07 if k<len(ws) else fe+0.15,3),ws=o))
for x,y in zip(subs,subs[1:]): x['b']=min(x['b'],y['a']-0.02)
for x,y in zip(qs,qs[1:]): x['b']=min(x['b'],y['a']-0.05)
# b-roll: topic cutaways in the answers (the host is shown on camera in the intro)
BR=[(40.2,43.2,'167cff02-IMG_7020.mov',0.3),(47.0,50.2,'b436ee99-IMG_7022.mov',0.0),(51.4,54.0,'580b56ec-IMG_7021.mov',0.5),
(63.0,66.5,'b18d8a79-IMG_7033.mov',0.0),(76.5,79.7,'377e1857-IMG_7007.mov',0.0),(90.0,93.5,'baa4cfc8-IMG_7026.mov',0.0),(94.5,97.0,'540331e7-IMG_7015.mov',0.0)]
broll=[dict(a=round(fmap(a),3),b=round(fmap(b),3),f=f,o=o) for a,b,f,o in BR]
TL=dict(name_a=fmap(10.86),name_b=fmap(16.1),end=round(DUR_CUT,2),dur=DUR)
json.dump(dict(keep=keep,dur=DUR,dur_cut=DUR_CUT,broll=broll),open('build/cuts.json','w'))
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';window.QS='+json.dumps(qs,ensure_ascii=False)+';window.TL='+json.dumps(TL)+';')
print(len(keep),'segments, cut',round(DUR_CUT,2),'total',DUR,TL)
