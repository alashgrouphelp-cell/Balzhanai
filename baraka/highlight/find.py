# python3 find.py sel.json scratch_dir -> segs.json: [[clip, t0, t1], ...] times in each clip's no-subtitle video
import json,re,sys
SEL=json.load(open(sys.argv[1]));SC=sys.argv[2];B='/home/user/Balzhanai/baraka'
n=lambda w:re.sub(r'[^\wё0-9]','',w.lower()).replace('ё','е')
def mp(K,t):
    o=0
    for a,b in K:
        if t<=a: return o
        if t<b: return o+t-a
        o+=b-a
    return o
out=[]
for row in SEL:
    k=row[0]
    if row[1]=='MAN':
        out+= [[k]+x for x in row[2]];continue
    if row[1]=='SEG':
        S=json.load(open(f'{B}/interviews/{k}/segs.json'));K=json.load(open(f'{B}/interviews/{k}/keep.json'))
        for i in row[2]: out.append([k,round(mp(K,S[i][0])-0.05,2),round(mp(K,S[i][1])+0.1,2),S[i][2]])
        continue
    W=json.load(open(f'{SC}/{row[1]}'))
    if row[2]: W=[[s+.53 if s>80.1 else s,e+.53 if s>80.1 else e,t] for s,e,t in W]
    toks=[];
    for s,e,t in W:
        for p in re.split(r'[\s-]+',t.strip()):
            if n(p): toks.append((s,e,n(p),t))
    pos=0
    for a,b in row[3]:
        A=[n(x) for x in a.split()];Bw=[n(x) for x in b.split()]
        i=next(i for i in range(pos,len(toks)) if [x[2] for x in toks[i:i+len(A)]]==A)
        j=next(j for j in range(i,len(toks)) if [x[2] for x in toks[j:j+len(Bw)]]==Bw)+len(Bw)-1
        nx=toks[j+1][0] if j+1<len(toks) else toks[j][1]+0.6;pv=toks[i-1][1] if i>0 else 0
        out.append([k,round(max(pv+0.02,toks[i][0]-0.2),2),round(min(nx-0.03,toks[j][1]+0.45),2),' '.join(x[3] for x in toks[i:j+1])]);pos=j+1
json.dump(out,open(sys.argv[1].replace('sel.json','segs.json'),'w'),ensure_ascii=False,indent=0)
for o in out: print('%-9s %6.2f %6.2f %s'%tuple(o))
print('total %.1f s'%sum(o[2]-o[1] for o in out))
