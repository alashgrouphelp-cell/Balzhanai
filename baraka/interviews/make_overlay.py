# python3 make_overlay.py cfg.json subs.json out.html : fill the overlay template with question, name and subtitles
import json,re,sys
c=json.load(open(sys.argv[1]));subs=json.load(open(sys.argv[2]))
K=json.load(open('keep.json'))
def m(t):  # source time -> output time via keep.json
    o=0
    for a,b in K:
        if t<=a: return o
        if t<b: return o+t-a
        o+=b-a
    return o
qs=[[round(m(t),3),q] for t,q in c['qs']] if 'qs' in c else [[0,c['question']]]
qs[0][0]=0
s=open(__file__.rsplit('/',1)[0]+'/overlay_tpl.html').read()
s=re.sub(r'<div id="n">.*?</div>','<div id="n">'+c['name']+'</div>',s)
s=re.sub(r'const SUB=\[.*?\];\nconst QS=\[.*?\];','const SUB='+json.dumps(subs,ensure_ascii=False)+';\nconst QS='+json.dumps(qs,ensure_ascii=False)+';',s,flags=re.S)
s=s.replace('src:url(fonts/','src:url(/home/user/Balzhanai/baraka/interviews/fonts/')
open(sys.argv[3],'w').write(s)
