# python3 make_subs.py words.json subs.json : group word timings into short subtitle lines (break at punctuation, max ~28 chars)
import json,re,sys
W=json.load(open(sys.argv[1]));fix={'барака':'Baraka','групп,':'Group,','групп':'Group','менеджмент':'Management','смотрите,':'Смотрите,'}
words=[]
for s,e,t in W:
    t=fix.get(t.strip(),t.strip())
    if s>80.1: s+=0.53;e+=0.53            # base was re-cut after transcription: +0.53 s from here
    if t.startswith('-'): words[-1][2]+=t;words[-1][1]=e;continue
    words.append([s,e,t])
    if t=='эти.': words[-1][2]='эти';words.append([80.22,80.7,'моменты.'])
caps=[];cur=[]
for i,w in enumerate(words):
    cur.append(w);txt=' '.join(x[2] for x in cur)
    nxt=words[i+1][2] if i+1<len(words) else ''
    if (re.search(r'[.,?!]$',w[2]) and len(txt)>=9) or len(txt)+1+len(nxt)>28:
        caps.append([round(cur[0][0],2),txt]);cur=[]
if cur: caps.append([round(cur[0][0],2),' '.join(x[2] for x in cur)])
caps.append([round(words[-1][1]+0.3,2),''])
json.dump(caps,open(sys.argv[2],'w'),ensure_ascii=False)
print(len(caps));[print('%.1f %s'%tuple(c)) for c in caps]
