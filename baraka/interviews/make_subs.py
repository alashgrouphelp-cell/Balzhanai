# python3 make_subs.py words.json subs.json fixes.json : group word timings into short subtitle lines (break at punctuation, max ~28 chars)
import json,re,sys
W=json.load(open(sys.argv[1]));fix={'27':'2027','27-й':'2027','27-го':'2027'}
if len(sys.argv)>3: fix.update(json.load(open(sys.argv[3])))
words=[]
for s,e,t in W:
    t=t.strip();t=fix.get(t,t)
    if not t: continue
    if t.startswith('-') and words: words[-1][2]+=t;words[-1][1]=e;continue
    words.append([s,e,t])
for i in range(len(words)):   # capital letter after a sentence end
    if i==0 or re.search(r'[.?!]$',words[i-1][2]): words[i][2]=words[i][2][:1].upper()+words[i][2][1:]
if not re.search(r'[.?!]$',words[-1][2]): words[-1][2]=words[-1][2].rstrip(',')+'.'
caps=[];cur=[]
for i,w in enumerate(words):
    cur.append(w);txt=' '.join(x[2] for x in cur)
    nxt=words[i+1][2] if i+1<len(words) else ''
    if re.search(r'[.?!]$',w[2]) or (re.search(r',$',w[2]) and len(txt)>=9) or len(txt)+1+len(nxt)>24:
        caps.append([round(cur[0][0],2),txt]);cur=[]
if cur: caps.append([round(cur[0][0],2),' '.join(x[2] for x in cur)])
caps.append([round(words[-1][1]+0.3,2),''])
json.dump(caps,open(sys.argv[2],'w'),ensure_ascii=False)
