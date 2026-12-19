import json
exec(open('/home/claude/wf/midfi6.py').read().split('\nF={}\n')[0])
try: dside
except NameError: exec(open('/home/claude/wf/midfi2.py').read().split('# ---- Lernpfad mobile')[0])
def side(active):
    s=dside(active)
    for a,b in [('Pruefungen.dc.html','Pruefungen-Desktop-MF.dc.html'),('Bibliothek.dc.html','Bibliothek-Desktop-MF.dc.html'),('Profil.dc.html','Profil-Desktop-MF.dc.html'),('Lernpfad-Desktop-MF.dc.html','Lernpfad-Desktop-MF.dc.html')]: s=s.replace(a,b)
    return s
def wrap(active,main): return f'<div style="display: flex; flex: 1; min-height: 0">{side(active)}<main style="flex: 1; min-width: 0; padding: 40px 56px; overflow: hidden; display: flex; flex-direction: column; gap: 20px">{main}</main></div>'
def h1(t,sub): return f'<div><h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 44px; line-height: 1.05">{t}</h1><div style="font-size: 16px; color: {MUTE}; margin-top: 6px">{sub}</div></div>'
F={}
# Prüfungen desktop
def prow(i,txt):
    return f'<a href="Generalprobe-MF.dc.html" style="display: flex; align-items: center; gap: 14px; min-height: 64px; border-top: 1px solid {LINE}"><span style="width: 40px; height: 40px; flex: none; border-radius: 12px; background: {FOG}; display: flex; align-items: center; justify-content: center; font-family: {SERIF}; font-size: 19px; font-weight: 600">{i}</span><span style="flex: 1"><b style="display: block; font-size: 16px">Übungssatz {i}</b><span style="font-size: 14px; color: {MUTE}">{txt}</span></span>{ico("chev",18)}</a>'
tx=['Lesen 73 · Hören 67','Lesen 63 · Hören 4/4','Lesen 3/5','offen']
rows=''.join(prow(i,tx[(i-2)%4]) for i in range(2,8))
rows2=''.join(prow(i,tx[(i-2)%4]) for i in range(12,22)).replace('Übungssatz 21','Übungssatz 20') 
rows2=''.join(prow(i,tx[i%4]) for i in range(8,14))
chips=''.join(f'<span style="min-height: 44px; display: inline-flex; align-items: center; padding: 0 16px; border-radius: 999px; border: 1px solid {INK if a else LINE}; background: {INK if a else "#FFFFFF"}; color: {"#FFFFFF" if a else INK}; font-size: 15px; font-weight: {600 if a else 500}">{t}</span>' for t,a in [("Alle 20",True),("Offen",False),("Unter 60",False)])
F['Pruefungen-Desktop-MF.dc.html']=('Prüfungen, Desktop',1440,900,wrap('pruef',f'''{h1("Prüfungen","20 Übungssätze im ÖSD-Format. Alle vier Module sind da.")}
<section style="display: flex; align-items: center; gap: 24px; border-radius: 20px; background: {INK}; color: #FFFFFF; padding: 26px 32px"><div style="flex: 1"><div style="font-size: 13px; opacity: .8">Stufe 4 · Generalprobe</div><div style="font-family: {SERIF}; font-size: 30px; font-weight: 600">Offizieller Modellsatz</div><div style="font-size: 15px; opacity: .85; margin-top: 4px">Alle vier Module der Reihe nach, mit Gesamtergebnis. Am besten erst nach Stufe 3.</div></div><a href="Generalprobe-MF.dc.html" style="min-height: 52px; display: inline-flex; align-items: center; padding: 0 28px; border-radius: 14px; background: #FFFFFF; color: {INK}; font-size: 16px; font-weight: 600">Öffnen</a></section>
<div style="display: flex; gap: 8px">{chips}</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; column-gap: 48px; align-content: start"><div>{rows}</div><div>{rows2}</div></div>'''))
# Bibliothek desktop
def lv(l,n,sub):
    return f'<a href="Bibliothek-Desktop-MF.dc.html" style="flex: 1; min-height: 110px; border-radius: 18px; border: 1.5px solid {LINE}; padding: 18px 20px; display: flex; flex-direction: column; justify-content: space-between"><span style="font-family: {SERIF}; font-size: 34px; font-weight: 600">{l}</span><span style="font-size: 15px"><b>{n} Lektionen</b><span style="color: {MUTE}"> · {sub}</span></span></a>'
def tool(ic,t,sub,href):
    return f'<a href="{href}" style="display: flex; align-items: center; gap: 14px; min-height: 76px; border-radius: 16px; border: 1px solid {LINE}; padding: 0 18px"><span style="width: 44px; height: 44px; border-radius: 12px; background: {FOG}; display: flex; align-items: center; justify-content: center">{ico(ic,20)}</span><span style="flex: 1"><b style="display: block; font-size: 16px">{t}</b><span style="font-size: 14px; color: {MUTE}">{sub}</span></span>{ico("chev",18)}</a>'
F['Bibliothek-Desktop-MF.dc.html']=('Bibliothek, Desktop',1440,900,wrap('bib',f'''{h1("Bibliothek","5544 Wörter in Lektionen, dazu Karteikarten, Verben und feste Ausdrücke.")}
<label style="display: flex; align-items: center; gap: 12px; min-height: 56px; border-radius: 16px; border: 1.5px solid {LINE}; padding: 0 18px">{ico("search",20)}<input placeholder="Wort suchen, Deutsch oder Englisch" style="flex: 1; min-height: 44px; border: none; background: transparent; font: inherit; font-size: 17px; color: {INK}"></label>
<a href="Bibliothek-Desktop-MF.dc.html" style="display: flex; align-items: center; gap: 16px; min-height: 84px; border-radius: 18px; background: {MK}; padding: 0 24px"><span style="flex: 1"><span style="font-size: 13px">Weiter mit</span><b style="display: block; font-family: {SERIF}; font-size: 24px">B1 · Lektion 3</b></span><span style="font-size: 15px; font-weight: 600">10 Wörter · ca. 6 Min.</span>{ico("chev",18)}</a>
<div style="display: flex; gap: 16px">{lv("A1",154,"Grundwortschatz")}{lv("A2",260,"Alltag")}{lv("B1",172,"Prüfungsniveau")}</div>
<div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px">{tool("bib","Karteikarten","24 fällig · ca. 5 Min.","Karteikarten-MF.dc.html")}{tool("pen","Konjugation","68 Verben, Regeln und Quiz","Konjugation-MF.dc.html")}{tool("pfad","Redemittel","Fertige Sätze für Sprechen und Schreiben","Bibliothek-Desktop-MF.dc.html")}{tool("check","Wendungen","743 feste Ausdrücke","Bibliothek-Desktop-MF.dc.html")}{tool("pruef","Grammatik","Kurze Regeln mit Beispielen","Bibliothek-Desktop-MF.dc.html")}</div>'''))
# Profil desktop
def prow2(t,sub,right,href='Profil-Desktop-MF.dc.html'):
    return f'<a href="{href}" style="display: flex; align-items: center; gap: 16px; min-height: 68px; border-top: 1px solid {LINE}"><span style="flex: 1"><b style="display: block; font-size: 16px">{t}</b><span style="font-size: 14px; color: {MUTE}">{sub}</span></span><span style="font-size: 15px; font-weight: 600">{right}</span></a>'
F['Profil-Desktop-MF.dc.html']=('Profil, Desktop',1440,900,wrap('user',f'''{h1("Profil","Jahid · 27 Tage bis zur Prüfung · 12 Lerntage · 48 Übungen")}
<div style="display: grid; grid-template-columns: 1fr 1fr; column-gap: 64px; align-content: start"><div>{prow2("Name","So sprechen wir dich an","Jahid")}{prow2("Einstufung","15 Fragen zu Wortschatz und Verbformen, ca. 8 Minuten","Starten","Einstufung-MF.dc.html")}{prow2("Prüfung","Jupiter GSD, Dhaka","15. Jan. 2027")}{prow2("Zeit pro Tag","Der Plan richtet sich danach","30 Minuten")}</div><div>{prow2("Stimme","Für Hören, Wörter und Sprechen","Männlich · Tempo 0,95")}{prow2("Englisch unter Texten","Kleine englische Zeile unter dem Deutschen","An")}{prow2("Dunkles Design","Heller Text auf dunklem Grund","Aus","Heute-Dunkel-MF.dc.html")}{prow2("Konto","Fortschritt auf allen Geräten sichern","Anmelden","Onboarding-3-MF.dc.html")}</div></div>'''))
# Einstufung mobile board
def ob(t,s=''): return f'<a href="Einstufung-MF.dc.html" style="min-height: 56px; border-radius: 16px; border: 1.5px solid {LINE}; padding: 0 16px; display: flex; align-items: center; font-size: 18px; {s}">{t}</a>'
F['Einstufung-MF.dc.html']=('Einstufung',390,844,f'''{top("Einstufung","Frage 7 von 15","Profil-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 18px 20px 16px; display: flex; flex-direction: column; gap: 16px; overflow: hidden">{bar(44,None,6)}
<div><div style="font-size: 14px; color: {MUTE}">Was bedeutet das Wort?</div><p style="margin: 8px 0 0; font-family: {SERIF}; font-size: 36px; font-weight: 600; line-height: 1.1">die Armut</p></div>
<div style="display: flex; flex-direction: column; gap: 10px">{ob("poverty",f"border-color: {OK}; background: #E8F5EC")}{ob("suddenly")}{ob("to separate")}{ob("to structure")}<a href="Einstufung-MF.dc.html" style="min-height: 48px; display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 600; color: {INK2}">Ich weiß es nicht<span lang="en" style="margin-left: 8px; font-weight: 400; color: {MUTE}">I don’t know</span></a></div>
<p style="margin: 0; font-size: 14px; color: {INK2}">Richtig.</p>
<div style="margin-top: auto">{pbtn("Weiter","Einstufung-MF.dc.html",54)}</div></main>''')
for f,(t,w,h,b) in F.items(): open(f'{OUT}/{f}','w').write(mdoc(t,w,h,b))
c=json.load(open(f'{OUT}/canvas.json'))
y=16876
spec=[('Pruefungen-Desktop-MF.dc.html','Prüfungen · Desktop',0,1440,900),('Bibliothek-Desktop-MF.dc.html','Bibliothek · Desktop',1520,1440,900),('Profil-Desktop-MF.dc.html','Profil · Desktop',3040,1440,900),('Einstufung-MF.dc.html','Einstufung',4560,390,844)]
for f,t,x,w,h in spec:
    c['boards'][f]={'x':x,'y':y,'w':w,'h':h,'title':t}
    if f not in c['order']: c['order'].append(f)
c['notes']['row13']={'x':0,'y':y-300,'text':'Desktop: Prüfungen, Bibliothek, Profil · Einstufung','kind':'title1','maxW':4950}
c['notes']['ux13']={'x':5030,'y':y,'text':'Mid-fidelity notes\n\n• Desktop keeps the phone order and adds width, not new ideas: the sidebar replaces the tab bar, lists become two columns (Prüfungen) or a grid of tools (Bibliothek).\n\n• Generalprobe is the only dark band, so the one big exam action stands out (Von Restorff).\n\n• Profil rows are whole-row targets, 68 px high (Fitts); Einstufung sits next to the exam date, where learners plan.\n\n• Einstufung: one word per screen, an honest \"Ich weiß es nicht\" instead of guessing, result shows A1, A2, B1 and verbs apart so the learner sees where the gap is.','w':380,'size':'m'}
json.dump(c,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
print('ok')
