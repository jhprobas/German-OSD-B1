# Points links on the current boards at the current screens and removes the old "locked" look from the Lernpfad.
import json,re,glob
c=json.load(open('canvas.json'))['boards']; changed=[]
for f in sorted(glob.glob('*-MF.dc.html')):
    s0=s=open(f).read(); wide=c[f]['w']>600
    for n in ('Pruefungen','Bibliothek','Profil'): s=s.replace(f'"{n}.dc.html"',f'"{n}{"-Desktop" if wide else ""}-MF.dc.html"')
    home='Heute-v3-Desktop-MF.dc.html' if wide else 'Heute-v2-MF.dc.html'
    for o in ('Heute','Heute-B-Mobil-MF','Heute-B-Desktop-MF'): s=s.replace(f'"{o}.dc.html"',f'"{home}"')
    s=s.replace('"Ergebnis.dc.html"','"Ergebnis-MF.dc.html"')
    if f.startswith('Lernpfad'):
        s=re.sub(r'<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11[^>]*/>','<path d="M8 5l11 7-11 7z"/>',s)
        s=re.sub(r'Öffnet sich nach Teil \d','Jederzeit offen',s)
        s=s.replace('Die nächste öffnet sich, wenn du in der aktuellen 60 % schaffst.','Die Reihenfolge ist empfohlen, alles ist offen.')
    if s!=s0: open(f,'w').write(s); changed.append(f)
print(len(changed)); json.dump(changed,open('/tmp/changed.json','w'))
