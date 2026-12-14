"""Daily quality check of the word list and practice sets. Prints problems; exit code 1 if any."""
import os,re,json,glob,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=json.load(open('dict.json',encoding='utf-8'));E=json.load(open('ex.json',encoding='utf-8'))
# Real words that look like extraction errors.
OK={'ausländisch','auflösen','auslösen','durchlässig','variieren','USB-Stick','Stick','Alliierte','leidtun','Paddel','Pudding','Russlanddeutsche','AGB'}
pre='ab|an|auf|aus|bei|dabei|dazu|ein|fest|frei|her|herum|hin|los|mit|nach|vor|vorbei|weg|weiter|zu|zurück|zusammen|durch|rum|um'
PAT={'separable mark read as l':rf'^({pre})l[bcdfgkmnprstvwzäöü]','ü read as ii':r'ii|tick','ß read as B':r'[a-zäöü]B[a-z]|[a-z]B$',
     'article glued on':r'^(der|die|das)[A-Z]','ä read as d':r'dd|Gd|idt|sdu','capital umlaut lost':r'^(Uber|Ubung|Oko|Ol$|Arger|Anderung)'}
P=[]
for k,v in D.items():
    h=v[0]
    if h in OK:continue
    for n,p in PAT.items():
        if re.search(p,h):P.append(f'{n}: {h}')
    if k!=h.lower():P.append(f'key differs from headword: {k} / {h}')
def syn(a):return a if isinstance(a,str) else a[0]
for k,v in E.items():
    if k not in D:P.append(f'entry without dictionary word: {k}');continue
    if len(v)<3:P.append(f'no synonyms: {k}')
    elif any(syn(a).lower()==k for a in v[2]):P.append(f'word is its own synonym: {k}')
    if len(v[0])!=3 or len(v[1])!=3:P.append(f'not 3 meanings/sentences: {k}')
for k in D:
    if k not in E:P.append(f'dictionary word without entry: {k}')
seen={}
for k in D:
    if k.endswith('-') or k.startswith('-'):continue
    n=k.replace('-','')
    if n in seen:P.append(f'duplicate: {seen[n]} / {k}')
    seen[n]=k
for f in sorted(glob.glob('sets/s*.json')):
    try:s=json.load(open(f,encoding='utf-8'))
    except Exception as e:P.append(f'{f}: not valid JSON ({e})');continue
    miss=[x for x in ('name','L1','L2','L3','L4','L5','H1','H2','H3','H4','S1','S2','S3') if x not in s]
    if miss:P.append(f'{f}: missing parts {miss}');continue
    try:
        n=[len(s[k]['it']) for k in ('L1','L2','L3','L4','L5','H2','H3','H4')]+[len(s['H1']),len(s['L3']['ads'])]
        if n!=[6,6,7,7,4,5,7,8,5,10]:P.append(f'{f}: wrong item counts {n} (want 6,6,7,7,4,5,7,8 items, 5 H1 texts, 10 ads)')
    except Exception as e:P.append(f'{f}: bad structure ({e})')
for p in P:print(p)
print(f'{len(D)} words, {len(glob.glob("sets/s*.json"))+1} practice sets, problems {len(P)}')
sys.exit(1 if P else 0)
