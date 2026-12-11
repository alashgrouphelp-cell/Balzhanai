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
('a',29.44,37.08,'Біз жабын плиталарға 250 маркадан бастап 450 маркаға дейін бетон қолданамыз.'),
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
subs=[];qs=[]
for kind,s,e,txt in L:
    ws=txt.split(' ');fs,fe=fmap(s),fmap(e)
    if kind=='q':
        tot=sum(wt(w) for w in ws);acc=0;out=[]
        for w in ws: out.append(dict(w=w,a=round(fs+(fe-fs)*acc/tot-0.05,3)));acc+=wt(w)
        qs.append(dict(a=fs-0.1,b=fe+0.6,ws=out)); continue
    # answers: chunks of ~3 words / <=26 chars
    ch=[];cur=[]
    for w in ws:
        if cur and (len(' '.join(cur+[w]))>24 or len(cur)>=3): ch.append(cur);cur=[]
        cur.append(w)
    ch.append(cur)
    tot=sum(wt(w) for w in ws);acc=0
    for c in ch:
        o=[]
        for w in c: o.append(dict(w=w,a=round(fs+(fe-fs)*acc/tot-0.05,3)));acc+=wt(w)
        subs.append(dict(a=o[0]['a'],b=round(fs+(fe-fs)*acc/tot+0.1,3),ws=o))
for x,y in zip(subs,subs[1:]): x['b']=min(x['b'],y['a']-0.02) if y['a']-x['b']<0.4 else x['b']
for x,y in zip(qs,qs[1:]): x['b']=min(x['b'],y['a']-0.05)
TL=dict(name_a=fmap(3.8),name_b=fmap(13.28),end=round(DUR_CUT,2),dur=DUR)
json.dump(dict(keep=keep,dur=DUR,dur_cut=DUR_CUT),open('build/cuts.json','w'))
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';window.QS='+json.dumps(qs,ensure_ascii=False)+';window.TL='+json.dumps(TL)+';')
print(len(keep),'segments, cut dur',round(DUR_CUT,2),'total',DUR); print(TL)
