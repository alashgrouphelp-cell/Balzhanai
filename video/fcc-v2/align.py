# Subtitles from the Whisper transcript (build/asr.json, large-v3, ru) of what is actually said.
import json
A=json.load(open('build/asr.json'))
# Whisper merged the false start into the retake: re-transcribed src 19.9-23.3 gives the retake's timings
V=A['9e0382e2-a267efed-3804-4a27-aadc-52ce030f4f01.mov']
i=[k for k,w in enumerate(V) if w['w']=='Для' and w['a']>18][0]
for k,(a,e) in enumerate([(19.9,20.18),(20.18,20.4),(20.4,20.7),(20.7,21.36)]): V[i+k]['a'],V[i+k]['e']=a,e
KEEP=[(2.38,9.45),(9.98,14.35),(14.65,18.25),(19.98,28.35)]  # must match audio.sh
VOFF=8.6; END=32.15
def vmap(t):
    c=0
    for a,b in KEEP:
        if t<a: return c+VOFF
        if t<b: return t-a+c+VOFF
        c+=b-a
    return c+VOFF
def fix(ws,repl,tmap):
    assert len(ws)==len(repl),(len(ws),len(repl)); out=[]
    for w,r in zip(ws,repl):
        if r is None: continue
        if r=='+': out[-1]['e']=w['e']; continue
        out.append(dict(w=r,a=w['a'],e=w['e']))
    for x in out: x['a']=round(tmap(x['a']),3); x['e']=round(tmap(x['e']),3)
    return out
cam=fix(A['7386b2a8-IMG_2794.mov'],['Продукция','FCC','применяется','на','различных','строительных','объектах.','Сегодня','мы','находимся','в','городе','Ленгер.'],lambda t:t)
cam[0]['a']=max(cam[0]['a'],0.1)
vo=fix(A['9e0382e2-a267efed-3804-4a27-aadc-52ce030f4f01.mov'],[None]*6+
 ['Для','строительства','данного','объекта','были','приобретены','железобетонные','плиты','перекрытия','производства','FCC.',
  'На','нашем','заводе','производятся','плиты','перекрытия','различных','размеров,','что','позволяет','заказчикам','подобрать','необходимую','продукцию','в','соответствии','с','проектом.',
  'Для','нас','каждый','строительный','проект —','это','большая','ответственность.','Именно','поэтому','мы','уделяем','особое','внимание','+','качеству','и','прочности','нашей','продукции.'],vmap)
out=fix(A['c23e0aa9-IMG_2797.mov'],['FIRST','CONCRETE','COMPANY','—','надёжная','основа','вашего','строительства!'],lambda t:t+END)
out[2]['w']+=' —'; out.pop(3)
# merge tiny words into the next word so phrases read naturally
def glue(W):
    res=[]
    for x in W:
        if res and res[-1]['w'].lower() in ('на','в','с','мы','и'): res[-1]=dict(w=res[-1]['w']+' '+x['w'],a=res[-1]['a'],e=x['e'])
        else: res.append(dict(x))
    return res
cam,vo=glue(cam),glue(vo)
def chunks(W,sizes):
    r=[];i=0
    for n in sizes: r.append(W[i:i+n]); i+=n
    assert i==len(W),(i,len(W),[x['w'] for x in W]); return r
print([x['w'] for x in cam]); print([x['w'] for x in vo])
C=chunks(cam,[2,2,2,2,2])+chunks(vo,[2,2,2,3,2, 3,2,2,2,2,2,2, 2,2,2,2,2,2,2,3])
subs=[dict(a=c[0]['a']-0.05,b=c[-1]['e']+0.15,ws=[dict(w=x['w'],a=x['a']-0.05) for x in c]) for c in C]
for s,nx in zip(subs,subs[1:]): s['b']=min(s['b'],nx['a']-0.02)
TL=dict(s2=VOFF,s3=VOFF,s4=round(vmap(8.5),2),s5=round(vmap(18.5),2),end=END)
TL['wa']=round(TL['end']-3.2,2)
SLOG=[dict(w=x['w'],a=x['a']-0.05) for x in out]
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';window.TL='+json.dumps(TL)+';window.SLOG='+json.dumps(SLOG,ensure_ascii=False)+';')
for s in subs: print(f"{s['a']:.2f}-{s['b']:.2f}",' | '.join(f"{w['w']}@{w['a']:.2f}" for w in s['ws']))
print(TL,SLOG)
