# Phrase-anchored alignment: proportional syllable estimate snapped to the deepest energy dip nearby.
import numpy as np, wave
w=wave.open('build/voice_cut.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
h=int(sr*.01); n=len(x)//h; db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)
db=np.convolve(db,np.ones(3)/3,'same')
V='аәеёиоөуұүыіэюяАӘЕЁИОӨУҰҮЫІЭЮЯ'
syl=lambda s:sum(c in V for c in s)
OFF=3.0
# voice_cut segments (seconds in cut file): B 0-10.5, C 10.5-12.81, D 12.81-16.36
def bounds(a,b):
    i=int(a*100); j=int(b*100)
    on=i+np.argmax(db[i:j]>db[i:j].max()-25); off=j-np.argmax(db[i:j][::-1]>db[i:j].max()-25)
    return on/100,off/100
def snap(t,lo,hi,r=.5):
    i=int(max(lo,t-r)*100); j=int(min(hi,t+r)*100); k=i+np.argmin(db[i:j]+0.02*np.abs(np.arange(i,j)/100-t)*100)
    return k/100, round(float(db[k]),1)
phr=[['Бүгінгі нысанымыз —'],['Леңгір қаласында','бой көтеріп жатқан','үш қабатты','коммерциялық ғимарат.'],
     ['Бұл нысанның құрылысына','біздің зауытта өндірілген','темірбетон жабын плиталары','сатып алынды.'],
     ['Біз жеке құрылыс','нысандарымен қатар,'],['ауқымды коммерциялық','және тұрғын үй','жобаларымен де','жұмыс істейміз.']]
out=[]
for group,(a,b) in [(phr,(0,10.5))]:
    on,off=bounds(a,b); tot=sum(syl(' '.join(p)) for p in group); acc=0; prev=on
    for k,p in enumerate(group):
        acc+=syl(' '.join(p))
        if k<len(group)-1:
            est=on+(off-on)*acc/tot; t,d=snap(est,on,off); print('boundary est',round(est,2),'->',t,d)
        else: t=off
        out.append([prev,t,p]); prev=t
for chunks,(a,b) in [(['Құрылыс нысаныңызға','қажетті жабын плиталарының'],(10.5,12.81)),(['өлшемдері мен бағасын','білу үшін','төмендегі номерге','ватсапқа өтіңіз'],(12.81,16.36))]:
    on,off=bounds(a,b); out.append([on,off,chunks])
import json
res=[[round(a+OFF,2),round(b+OFF,2),c] for a,b,c in out]
for r in res: print(r[0],r[1],r[2][0],'...')
json.dump(res,open('build/segs.json','w'),ensure_ascii=False)
