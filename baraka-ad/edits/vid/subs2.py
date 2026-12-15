# Animated Kazakh captions in the reference style + sfx track
import json, numpy as np, wave
B=[
 [(0.00,"Мұндай санитарлық тазалықты","N"),(1.80,"талап ететін қай зауытқа","N"),(3.20,"КЕЛДІК ДЕСЕҢІЗДЕР?","B")],
 [(4.20,"Снектер мен құрттарды","N"),(5.78,"ТАБИҒИ ӨНДІРЕТІН,","B")],
 [(7.02,"снектер мен құрттардың","N"),(8.26,"ордасы болған","N")],
 [(9.04,"BARAKA №1","H"),(10.94,"зауытына келдік","N")],
 [(12.40,"Шымкенттен бастау алған,","N"),(13.96,"бүгінде халықаралық","N"),(15.04,"НАРЫҚҚА ШЫҚҚАН","B")],
 [(15.86,"отандық өндіріс","N"),(16.82,"2015 ЖЫЛДАН БЕРІ","H"),(18.50,"жұмыс жасап келеді","N")],
 [(19.58,"Бүгінде зауытта","N"),(20.66,"100-ДЕН АСТАМ","H"),(21.46,"өнім түрі өндіріледі,","N")],
 [(22.68,"олардың қатарында","N"),(23.60,"ҚҰРТ, ШЕМІШКЕ,","B"),(24.74,"сухарик және попкорн бар","N")],
 [(26.40,"Шикізатты қабылдаудан бастап,","N"),(28.02,"дайын өнімді қаптауға дейін","N")],
 [(29.52,"барлық процесс","N"),(30.30,"ӨЗ ӨНДІРІСІМІЗДЕ","H"),(31.58,"жүзеге асырылады","N")],
 [(32.56,"Қазіргі таңда","N"),(33.66,"BARAKA №1 ӨНІМДЕРІ","B")],
 [(35.32,"Қазақстан бойынша","N"),(36.14,"20 МЫҢНАН АСТАМ","H"),(37.44,"сауда нүктелерінде сатылып,","N")],
 [(38.92,"Литва, Латвия, Өзбекстан","N"),(40.42,"және Ауғанстан елдеріне","N"),(42.16,"ЭКСПОРТТАЛАДЫ","H")],
 [(42.98,"Бүгінде өндірісімізді","N"),(44.12,"кеңейту мақсатында","N"),(45.28,"4,12 ГЕКТАР АУМАҚТА","B")],
 [(47.22,"ЖАҢА ЗАУЫТ КЕШЕНІ","H"),(48.38,"салынып жатыр","N")],
 [(49.22,"Көріп тұрған бұл зауыт","N"),(51.20,"3 МЫҢ ШАРШЫ МЕТРДІ","H"),(52.72,"құрайды","N")],
 [(53.28,"Компаниямыз","N"),(54.24,"«АЛТЫН САПА»","H"),(55.12,"байқауында","N")],
 [(55.94,"«Қазақстанда жасалған»","N"),(57.40,"номинациясының","N"),(58.42,"ЖЕҢІМПАЗЫ АТАНДЫ","H")],
 [(59.78,"BARAKA №1","H"),(61.32,"табиғи өндіріс,","N"),(62.32,"отандық бренд,","N"),(63.20,"ЖОҒАРЫ САПА","B")],
]
ENDS=[b[0][0] for b in B[1:]]+[66.0]
H_OF={"N":50,"B":62,"H":70}
TOP=760
def ts(t): t=max(0,t); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: N,Montserrat SemiBold,36,&H00FFFFFF,&H00FFFFFF,&H5A000000,&H8C000000,0,0,0,0,100,100,0,0,1,1.4,2.6,5,20,20,0,1
Style: B,Montserrat ExtraBold,48,&H00FFFFFF,&H00FFFFFF,&H5A000000,&H8C000000,0,0,0,0,100,100,0.5,0,1,1.6,3,5,20,20,0,1
Style: H,Montserrat ExtraBold,44,&H00FFFFFF,&H00FFFFFF,&H00894329,&H00000000,0,0,0,0,100,100,0.5,0,3,10,0,5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]; sfx=[]
for bi,blk in enumerate(B):
    bend=ENDS[bi]-0.03
    y=TOP
    for li,(t0,txt,st) in enumerate(blk):
        h=H_OF[st]; cy=y+h/2; y+=h+(6 if st!="N" else 0)
        nxt=blk[li+1][0] if li+1<len(blk) else bend
        dur=int((bend-t0)*1000)
        out=f"\\t({dur-140},{dur},\\alpha&HFF&\\blur6)"
        if st=="N":
            words=txt.split(); n=len(words)
            span=min((nxt-t0)*0.75, 0.26*n); step=span/n*1000
            parts=[]
            for k,w in enumerate(words):
                a=int(k*step); b=a+170
                parts.append(f"{{\\alpha&HFF&\\blur8\\t({a},{b},\\alpha&H00&\\blur0)}}{w}")
            text=f"{{\\pos(360,{cy:.0f})\\fad(0,0)}}"+" ".join(parts)
            # re-apply fade-out to whole line via separate tag on each word is heavy; use \fad out instead
            text=f"{{\\pos(360,{cy:.0f})\\fad(0,140)}}"+" ".join(parts)
            sfx.append((t0,"tick"))
        else:
            text=(f"{{\\pos(360,{cy:.0f})\\fad(0,140)\\blur6\\fscx60\\fscy60\\alpha&HFF&"
                  f"\\t(0,90,\\alpha&H00&\\blur0\\fscx108\\fscy108)\\t(90,190,\\fscx100\\fscy100)}}{txt}")
            sfx.append((t0,"pop" if st=="H" else "whoosh"))
        ev.append(f"Dialogue: 0,{ts(t0-0.02)},{ts(bend)},{st},,0,0,0,,{text}")
open('subs2.ass','w').write(hdr+"\n".join(ev)+"\n")
# ---- sfx
SR=48000; D=69.43; N=int(SR*D); out=np.zeros(N); rng=np.random.default_rng(5)
def env(n,a,r): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def tick():
    n=int(.06*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*2400*t)*.5+np.sin(2*np.pi*3600*t)*.25)*env(n,.0008,.012)*.35
def pop():
    n=int(.16*SR); t=np.arange(n)/SR; f=1300-900*t/t[-1]
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.001,.035)*.6
def whoosh():
    n=int(.28*SR); x=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same'); tt=np.linspace(0,1,n)
    s=x*np.sin(np.pi*tt)**2*1.4
    return s+np.pad(pop()*.5,(int(.17*SR),0))[:n]
G={"tick":tick,"pop":pop,"whoosh":whoosh}
for t,k in sfx:
    s=G[k](); i=int(max(0,t-(0.12 if k=="whoosh" else 0))*SR); out[i:i+len(s)]+=s[:max(0,N-i)]
out=out/max(1,np.abs(out).max()/0.9)
with wave.open('sfx.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
print(len(ev),'events',len(sfx),'sfx')
