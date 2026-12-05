import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import json,glob,sys
SY={}
# batches written before synonyms carried English meanings
OLD={'words/b1_%03d.txt'%i for i in range(1,6)}
D=json.load(open('dict.json'));out={};bad=0
for fn in sorted(glob.glob('words/*.txt')):
    for ln in open(fn,encoding='utf-8'):
        ln=ln.strip()
        if not ln or ln.startswith('#'):continue
        p=ln.split('|')
        if fn.endswith('_syn.txt') or '/syn_' in fn:
            if len(p)!=2 or p[0] not in D:print('BADSYN',ln[:60]);bad+=1;continue
            SY[p[0]]=[a.strip() for a in p[1].split(';') if a.strip()];continue
        syn=None
        if len(p)==6:syn=[a.strip() for a in p[5].split(';') if a.strip()];p=p[:5]
        if fn not in OLD:
            q=[[a.strip() for a in x.split('=',1)] for x in syn or []]
            if not 3<=len(q)<=4 or any(len(x)!=2 or not all(x) for x in q):print('BADSYN',fn,ln[:60]);bad+=1;continue
            syn=q
        if len(p)!=5 or p[0] not in D:print('BAD',fn,ln[:60]);bad+=1;continue
        m=[a.strip() for a in p[1].split(';') if a.strip()]
        s=[[a.strip() for a in q.split('=',1)] for q in p[2:]]
        if len(m)!=3 or any(len(q)!=2 or not q[1] for q in s):print('BAD',fn,ln[:60]);bad+=1;continue
        out[p[0]]=[m,s]+([syn] if syn else [])
for k,v in SY.items():
    if k in out and len(out[k])==2:out[k].append(v)
json.dump(out,open('ex.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(out),'words done,',sum(1 for v in out.values() if len(v)>2),'with synonyms, bad',bad)
