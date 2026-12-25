# python3 make_subs_seg.py segs.json keep.json subs.json : translated subtitles from [[src_t0,src_t1,text],...]; lines (<=24 chars) spread over each segment by length, mapped through keep.json
import json,sys
S=json.load(open(sys.argv[1]));K=json.load(open(sys.argv[2]))
def m(t):
    o=0
    for a,b in K:
        if t<=a: return o
        if t<b: return o+t-a
        o+=b-a
    return o
caps=[]
for t0,t1,txt in S:
    lines=[];cur=''
    for w in txt.split():
        if cur and (len(cur)+1+len(w)>24 or cur[-1] in '.?!,' and len(cur)>=10): lines.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
    lines.append(cur);a,b=m(t0),m(t1);tot=sum(len(l) for l in lines);x=a
    for l in lines: caps.append([round(x,2),l]);x+=(b-a)*len(l)/tot
    caps.append([round(b,2),''])
json.dump(caps,open(sys.argv[3],'w'),ensure_ascii=False)
