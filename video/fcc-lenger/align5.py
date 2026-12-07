# Subtitle timing v5: words and times from Whisper (build/asr.json, see asr.py), spelling corrected to the script.
# Subtitles follow what is actually said on camera / in the voiceover.
import json
exec(open('align3.py').read().split("W1=snapW(W1")[0])   # TL, KEEP, vo_map
A=json.load(open('build/asr.json'))
def fix(ws,repl,off,tmap=lambda t:t):
    # repl: one entry per ASR word; text replaces it, '+' merges it into the previous word
    assert len(ws)==len(repl),(len(ws),len(repl))
    out=[]
    for w,r in zip(ws,repl):
        if r=='+': out[-1]['e']=w['e']; continue
        out.append(dict(w=r,a=w['a'],e=w['e']))
    for x in out: x['a']=tmap(x['a'])+off; x['e']=tmap(x['e'])+off
    return out
def vmap(t):  # source time -> final, clamped into kept segments
    for a,b in KEEP:
        if t<a: return vo_map(a)-VOFF
        if t<b: return vo_map(t)-VOFF
    return vo_map(KEEP[-1][1]-0.01)-VOFF
cam=fix(A['163cd83b-IMG_2785.mov'],['FCC','зауытының','өнімдері','түрлі','нысандарда','қолданылуда.','Бүгін','біз','Леңгір','қаласындамыз.','+'],0)
vo=fix(A['72454a46-f536c86b-3304-4ea8-a238-d3a5b6ce607c.mov'],
 ['Бүгінгі','нысанымыз —','Леңгір','қаласында','бой','көтеріп','жатқан','коммерциялық','ғимарат.',
  'Бұл','нысанның','құрылысына','біздің','зауытта','өндірілген','темірбетон','+','жабын','плиталары','сатып','алынды.',
  'Біз','жеке','құрылыс','нысандарымен','қатар,','ауқымды','коммерциялық','және','тұрғын','+','үй','жобаларымен','де','жұмыс','істейміз.',
  'Құрылыс','нысаныңызға','қажетті','жабын','плиталарының','өлшемдері мен','бағасын','білу','үшін','төмендегі','ватсапқа','+','өтіңіз.'],VOFF,vmap)
vo[0]['a']=max(vo[0]['a'],VOFF+0.05); cam[0]['a']=max(cam[0]['a'],0.25)
out=fix(A['d2cef772-IMG_2788.mov'],['FIRST','CONCRETE','COMPANY —','сенімді','құрылыс','негізі.'],TL['end'])
def chunks(W,sizes):
    res=[];i=0
    for n in sizes: res.append(W[i:i+n]); i+=n
    assert i==len(W),(i,len(W)); return res
C=chunks(cam,[3,3,2,2])+chunks(vo,[2,2,3,2, 3,3,3,2, 3,2,2,3,2,2, 2,3,2,2,3])
subs=[dict(a=c[0]['a']-0.05,b=c[-1]['e']+0.15,ws=[dict(w=x['w'],a=x['a']-0.05) for x in c]) for c in C]
for s,nx in zip(subs,subs[1:]): s['b']=min(s['b'],nx['a']-0.02)
SLOG=[dict(w=x['w'],a=x['a']-0.05) for x in out]
open('build/subs.js','w').write('window.SUBS='+json.dumps(subs,ensure_ascii=False)+';window.TL='+json.dumps(TL)+';window.SLOG='+json.dumps(SLOG,ensure_ascii=False)+';')
for s in subs: print(f"{s['a']:.2f}-{s['b']:.2f}",' | '.join(f"{w['w']}@{w['a']:.2f}" for w in s['ws']))
print(SLOG)
