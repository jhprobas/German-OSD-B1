"""Apply fixes.tsv to dict.json and words/*.txt (rename keys, drop duplicates). Writes renames.json. Safe to re-run."""
import os,json,glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=json.load(open('dict.json',encoding='utf-8'))
R=json.load(open('renames.json',encoding='utf-8')) if os.path.exists('renames.json') else {}
FIX=[l.rstrip('\n').split('\t') for l in open('fixes.tsv',encoding='utf-8') if l.strip() and not l.startswith('#')]
ART={'Birne':'die'}
drop=set();ren={}
for old,new in FIX:
    ok,nk=old.lower(),new.lower()
    if ok not in D:continue
    if nk in D:drop.add(ok)
    else:ren[ok]=nk
    R[ok]=nk
out={}
for k,v in D.items():
    if k in drop:continue
    if k in ren:
        v=list(v);v[0]=next(n for o,n in FIX if o.lower()==k)
        if v[0] in ART and not v[1]:v[1]=ART[v[0]]
        k=ren[k]
    out[k]=v
json.dump(out,open('dict.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
for fn in glob.glob('words/*.txt'):
    L=open(fn,encoding='utf-8').read().split('\n');N=[]
    for ln in L:
        k=ln.split('|',1)[0]
        if k in drop:continue
        if k in ren:ln=ren[k]+ln[len(k):]
        N.append(ln)
    open(fn,'w',encoding='utf-8').write('\n'.join(N))
json.dump(R,open('renames.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(f'renamed {len(ren)}, dropped duplicates {len(drop)}, dict now {len(out)}')
