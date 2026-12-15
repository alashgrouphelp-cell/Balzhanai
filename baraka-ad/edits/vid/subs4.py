# Reference-style mixed typography: regular / italic / bold caps / cream box / blue box / big numbers.
import numpy as np, wave
B=[
 [(0.00,"Мұндай санитарлық","N"),(1.26,"ТАЗАЛЫҚТЫ","B")],
 [(1.80,"талап ететін","I"),(2.42,"қай зауытқа келдік","C"),(3.54,"десеңіздер?","N")],
 [(4.20,"Снектер мен құрттарды","N"),(5.78,"ТАБИҒИ","B"),(6.32,"өндіретін,","I")],
 [(7.02,"снектер мен құрттардың","I"),(8.26,"ордасы болған","N")],
 [(9.04,"BARAKA №1","H"),(10.94,"зауытына келдік","N")],
 [(12.40,"Шымкенттен бастау алған,","N")],
 [(13.96,"бүгінде","I"),(14.36,"халықаралық нарыққа","C"),(15.52,"шыққан","N")],
 [(15.86,"отандық өндіріс","N"),(16.82,"2015","BIG"),(17.22,"жылдан бері","H")],
 [(18.50,"жұмыс жасап келеді","I")],
 [(19.58,"Бүгінде зауытта","N"),(20.66,"100-ДЕН АСТАМ","B"),(21.46,"өнім түрі","C")],
 [(22.02,"өндіріледі,","N"),(22.68,"олардың қатарында","I")],
 [(23.60,"ҚҰРТ, ШЕМІШКЕ,","B"),(24.74,"сухарик және","N"),(25.50,"попкорн бар","C")],
 [(26.40,"Шикізатты","N"),(27.00,"қабылдаудан бастап,","C")],
 [(28.02,"дайын өнімді","I"),(28.72,"ҚАПТАУҒА ДЕЙІН","B")],
 [(29.52,"барлық процесс","N"),(30.30,"өз өндірісімізде","H"),(31.58,"жүзеге асырылады","I")],
 [(32.56,"Қазіргі таңда","N"),(33.66,"BARAKA №1","C"),(34.66,"өнімдері","I")],
 [(35.32,"Қазақстан бойынша","N"),(36.14,"20 МЫҢНАН АСТАМ","B"),(37.44,"сауда нүктелерінде","C")],
 [(38.36,"сатылып,","I"),(38.92,"ЛИТВА, ЛАТВИЯ,","B"),(39.92,"ӨЗБЕКСТАН","B")],
 [(40.42,"және Ауғанстан елдеріне","N"),(42.16,"экспортталады","H")],
 [(42.98,"Бүгінде өндірісімізді","N"),(44.12,"кеңейту мақсатында","I")],
 [(45.28,"4,12","BIG"),(46.12,"гектар аумақта","H")],
 [(47.22,"жаңа зауыт кешені","C"),(48.38,"салынып жатыр","I")],
 [(49.22,"Көріп тұрған бұл зауыт","N"),(51.20,"3000","BIG"),(51.78,"шаршы метрді құрайды","H")],
 [(53.28,"Компаниямыз","N"),(54.24,"«Алтын сапа»","C"),(55.12,"байқауында","I")],
 [(55.94,"«Қазақстанда жасалған»","N"),(57.40,"номинациясының","I"),(58.42,"ЖЕҢІМПАЗЫ АТАНДЫ","B")],
 [(59.78,"BARAKA №1","H"),(61.32,"табиғи өндіріс,","N"),(62.32,"отандық бренд,","I")],
 [(63.20,"ЖОҒАРЫ","B"),(63.55,"сапа","C")],
]
ENDS=[b[0][0] for b in B[1:]]+[65.4]
HGT={"N":40,"I":40,"B":54,"C":60,"H":58,"BIG":112}
XOFF=[-22,22,-6]           # gentle stagger like the reference
Y0=760
SFX_ON={"C","H","BIG"}
def ts(t): t=max(0,t); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: N,Onest Medium,38,&H00FFFFFF,&H00FFFFFF,&H78000000,&H90000000,0,0,0,0,100,100,0,0,1,0,1.8,5,20,20,0,1
Style: I,Onest Medium,38,&H00FFFFFF,&H00FFFFFF,&H78000000,&H90000000,0,1,0,0,100,100,0,0,1,0,1.8,5,20,20,0,1
Style: B,Onest ExtraBold,54,&H00FFFFFF,&H00FFFFFF,&H78000000,&H90000000,0,0,0,0,100,100,0,0,1,0,2.4,5,20,20,0,1
Style: BIG,Onest ExtraBold,118,&H00FFFFFF,&H00FFFFFF,&H78000000,&H90000000,0,0,0,0,100,100,-2,0,1,0,3,5,20,20,0,1
Style: H,Onest ExtraBold,44,&H00FFFFFF,&H00FFFFFF,&H00894329,&H00000000,0,1,0,0,100,100,0,0,3,9,0,5,20,20,0,1
Style: C,Onest ExtraBold,48,&H00894329,&H00894329,&H00E6EDF2,&H00000000,0,0,0,0,100,100,0,0,3,9,0,5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]; sfx=[]
for bi,blk in enumerate(B):
    bend=ENDS[bi]-0.03
    y=Y0; prev=None
    for li,(t0,txt,st) in enumerate(blk):
        h=HGT[st]
        if st=="BIG": y-=16
        if prev=="BIG" and st=="H": y-=30     # tuck the box under the big number, like "40 минут"
        cy=y+h/2; y+=h
        x=360+XOFF[li%3]
        if prev=="BIG" and st=="H": x=360+70
        if st=="BIG": x=360-40
        if st in "NI":
            tag=f"\\pos({x},{cy:.0f})\\fad(0,90)\\alpha&HFF&\\blur7\\t(0,240,\\alpha&H00&\\blur0)"
        else:
            rot="\\frz1.2" if st=="C" else ""
            tag=(f"\\pos({x},{cy:.0f}){rot}\\fad(0,90)\\alpha&HFF&\\blur6\\fscx84\\fscy84"
                 f"\\t(0,150,\\alpha&H00&\\blur0\\fscx104\\fscy104)\\t(150,250,\\fscx100\\fscy100)")
        if st in SFX_ON: sfx.append(t0)
        ev.append(f"Dialogue: {li},{ts(t0-0.03)},{ts(bend)},{st},,0,0,0,,{{{tag}}}{txt}")
        prev=st
open('subs4.ass','w').write(hdr+"\n".join(ev)+"\n")
SR=48000; D=69.43; N=int(SR*D); out=np.zeros(N)
def env(n,a,r): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def pop():
    n=int(.15*SR); t=np.arange(n)/SR; f=1100-700*t/t[-1]
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.001,.03)*.55
for t in sfx:
    s=pop(); i=int(t*SR); out[i:i+len(s)]+=s[:max(0,N-i)]
with wave.open('sfx4.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out/max(1,np.abs(out).max()/0.9)*32767).astype('<i2').tobytes())
print(len(ev),'lines',len(sfx),'sounds')
