"""Print the next N dictionary words that still need meanings/sentences/synonyms (B1, then A2, then A1)."""
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n=int(sys.argv[1]) if len(sys.argv)>1 else 40
D=json.load(open('dict.json',encoding='utf-8'));done=set(json.load(open('ex.json',encoding='utf-8')))
todo=[k for lv in ('B1','A2','A1') for k,v in D.items() if v[3]==lv and k not in done]
print(f'{len(done)} done, {len(todo)} left')
for k in todo[:n]:v=D[k];print(f"{k}|{v[1]}|{v[0]}|{v[3]}|{'; '.join(v[2][:3])}")
