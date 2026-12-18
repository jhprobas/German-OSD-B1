import json
exec(open('/home/claude/wf/midfi4.py').read().split('\nF={}\n')[0])
RED='#B3261E'
_ico=ico
def ico(name,size=20):
    if name=='down': return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
    return _ico(name,size)
def chk(on,label,h=44):
    box=f'<span style="width: 22px; height: 22px; flex: none; border-radius: 6px; border: 1.5px solid {INK}; background: {INK if on else "#FFFFFF"}; display: flex; align-items: center; justify-content: center; color: #FFFFFF">{ico("check",14) if on else ""}</span>'
    return f'<label style="display: flex; align-items: center; gap: 12px; min-height: {h}px; font-size: 16px">{box}{label}</label>'
def bar(p,pass_=None,h=8):
    mark=f'<div style="position: absolute; left: {pass_}%; top: -3px; width: 2px; height: {h+6}px; background: {INK}"></div>' if pass_ else ''
    return f'<div style="position: relative; height: {h}px; border-radius: 999px; background: {FOG}"><div style="width: {p}%; height: {h}px; border-radius: 999px; background: {INK}"></div>{mark}</div>'
def top(title,sub,href,right=''):
    return f'<header style="display: flex; align-items: center; gap: 12px; padding: 14px 16px 0">{close(href,"Beenden")}<span style="font-size: 14px; line-height: 1.25; flex: 1; min-width: 0"><b style="display: block; font-size: 15px">{title}</b><span style="color: {MUTE}">{sub}</span></span>{right}</header>'
def pill(t): return f'<span style="min-height: 32px; display: inline-flex; align-items: center; gap: 6px; padding: 0 12px; border-radius: 999px; background: {FOG}; font-size: 13px; font-weight: 600">{ico("clock",13)}{t}</span>'
F={}
# --- Schreiben: write
F['Schreiben-Schreiben-MF.dc.html']=('Schreiben Teil 2, Text schreiben',390,844,f'''{top("Schreiben Teil 2 · Meinung im Gästebuch","Neu in der Stadt · ca. 80 Wörter","Pruefungen-MF.dc.html",pill("25:00"))}
<main style="flex: 1; min-height: 0; padding: 14px 20px 0; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<p style="margin: 0; font-size: 16px; line-height: 1.5">Im Online-Gästebuch der Sendung finden Sie folgende Meinung:</p>
<div style="border-radius: 16px; background: {FOG}; padding: 12px 14px"><div style="font-size: 12px; color: {MUTE}"><b style="color: {INK}">Bernd</b> · 03.03. · 20:14 Uhr</div><p style="margin: 4px 0 0; font-size: 15px; line-height: 1.45">Ich verstehe nicht, warum alle in die Stadt ziehen. Die Mieten sind viel zu hoch …</p></div>
<div><div style="font-size: 15px; font-weight: 600">Inhaltspunkte <span style="font-size: 12px; font-weight: 400; color: {MUTE}">abhaken, wenn geschrieben</span></div>{chk(True,"Meinung sagen")}{chk(True,"Begründen")}{chk(False,"Beispiel oder eigene Erfahrung")}</div>
<div style="font-size: 15px; font-weight: 600">Dein Text</div>
<div style="flex: 1; min-height: 120px; border-radius: 16px; border: 1.5px solid {INK}; padding: 12px 14px; font-size: 16px; line-height: 1.5">Hallo Bernd, ich bin nicht deiner Meinung, weil die Stadt viele Vorteile hat. Zum Beispiel …</div>
<div style="display: flex; align-items: center; gap: 12px; font-size: 14px"><span><b>31</b> von ca. 80 Wörtern</span><div style="flex: 1">{bar(39,80,6)}</div></div>
<a href="Schreiben-Schreiben-MF.dc.html" style="display: flex; align-items: center; gap: 6px; min-height: 44px; font-size: 15px; font-weight: 600">{ico("down",16)} Bausteine zum Einfügen</a></main>
<div style="padding: 12px 16px 16px; border-top: 1px solid {LINE}">{pbtn("Prüfen","Schreiben-Check-MF.dc.html",54)}</div>''')
# --- Schreiben: check
crit=[(True,"Meinung klar gesagt"),(True,"Begründung (weil, denn, deshalb)"),(True,"Beispiel oder Erfahrung"),(True,"Schluss"),(False,"Länge: mindestens 64 Wörter (du hast 31)")]
rows=''.join(f'<div style="display: flex; align-items: center; gap: 12px; padding: 10px 14px; border-top: 1px solid {LINE}"><span style="width: 24px; height: 24px; flex: none; border-radius: 999px; display: flex; align-items: center; justify-content: center; {"background: "+INK+"; color: #FFFFFF" if ok else "border: 1px solid "+LINE+"; color: "+MUTE}">{ico("check",13) if ok else ico("close",12)}</span><span style="font-size: 15px; color: {INK if ok else INK2}">{t}</span></div>' for ok,t in crit)
F['Schreiben-Check-MF.dc.html']=('Schreiben Teil 2, Selbstcheck',390,844,f'''{top("Schreiben Teil 2 · Meinung im Gästebuch","Selbstcheck","Pruefungen-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 14px 20px 20px; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<div><div style="font-size: 13px; color: {MUTE}">Dein Selbstcheck</div><div style="font-family: {SERIF}; font-size: 56px; font-weight: 600; line-height: 1">8 von 9</div>
<div style="font-size: 15px; margin-top: 4px">Gut gelöst. Vergleiche jetzt mit dem Mustertext.{en("This checks structure and key phrases, not grammar. Ask your teacher to read your text.",12)}</div></div>
<section style="border-radius: 16px; border: 1px solid {LINE}; overflow: hidden">{rows.replace("border-top: 1px solid "+LINE,"border-top: 1px solid "+LINE,1)}</section>
<div style="border-radius: 16px; background: {MK}; padding: 12px 14px"><div style="font-size: 14px; font-weight: 600">Mustertext</div><p style="margin: 4px 0 0; font-size: 15px; line-height: 1.45">Hallo Bernd, ich bin nur teilweise deiner Meinung. Natürlich sind die Mieten in der Stadt hoch …</p></div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px">{sbtn("Text überarbeiten","Schreiben-Schreiben-MF.dc.html",48)}{pbtn("Weiter mit Teil 3","Schreiben-Schreiben-MF.dc.html",54)}</div></main>''')
# --- Sprechen Teil 1
def bub(t,me=False,cur=False):
    return f'<div style="max-width: 88%; align-self: {"flex-end" if me else "flex-start"}; border-radius: 16px; padding: 10px 14px; font-size: 15px; line-height: 1.4; background: {INK if me else FOG}; color: {"#FFFFFF" if me else INK}; {"box-shadow: 0 0 0 2px "+INK if cur else ""}"><span style="display: block; font-size: 11px; opacity: .7">{"Du" if me else "Partner"}</span>{t}</div>'
def step(q,v,on):
    return f'<div style="border-radius: 12px; border: 1px solid {INK if (on or v) else LINE}; background: {MK if on else "#FFFFFF"}; padding: 8px 10px"><div style="font-size: 11px; color: {MUTE}">{q}</div><div style="font-size: 13px; font-weight: 600">{v or "…"}</div></div>'
F['Sprechen-Plan-MF.dc.html']=('Sprechen Teil 1, gemeinsam planen',390,844,f'''{top("Sprechen Teil 1 · Gemeinsam planen","Aufgabe 2 von 21 · Übungsaufgabe","Pruefungen-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 14px 20px 16px; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<div style="min-height: 44px; border-radius: 12px; border: 1px solid {LINE}; padding: 0 12px; display: flex; align-items: center; justify-content: space-between; font-size: 15px">2. DVD-Abend mit Mitschülern {ico("down",16)}</div>
<h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 26px; line-height: 1.1">DVD-Abend mit Mitschülern</h1>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px">{step("Welcher Film?","Komödie",False)}{step("Wo und wann?","",True)}{step("Was mitbringen?","",False)}{step("Aufräumen?","",False)}</div>
<div style="font-size: 15px; font-weight: 600">Gespräch mit Übungspartner</div>
<div style="display: flex; flex-direction: column; gap: 8px">{bub("Welchen Film sollen wir zeigen? Ich dachte an eine deutsche Komödie.")}{bub("Gute Idee, eine Komödie passt gut.",True)}{bub("Wo und wann machen wir den Abend? Bei mir ist die Wohnung zu klein.",False,True)}</div>
<a href="Sprechen-Plan-MF.dc.html" style="display: inline-flex; align-self: flex-start; align-items: center; gap: 8px; min-height: 44px; padding: 0 16px; border-radius: 14px; border: 1.5px solid {INK}; font-size: 15px; font-weight: 600">{ico("speaker",17)} Partner hören</a>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 8px">
<a href="Sprechen-Plan-MF.dc.html" style="min-height: 56px; border-radius: 16px; border: 1.5px solid {LINE}; padding: 8px 14px; font-size: 15px"><span style="display: block; font-size: 12px; font-weight: 600; color: {MUTE}">Zustimmen</span>Gern, am Samstag bei mir. Wie wäre es um sieben?</a>
<a href="Sprechen-Plan-MF.dc.html" style="min-height: 56px; border-radius: 16px; border: 1.5px solid {LINE}; padding: 8px 14px; font-size: 15px"><span style="display: block; font-size: 12px; font-weight: 600; color: {MUTE}">Anderer Vorschlag</span>Wie wäre es im Kursraum? Dort gibt es einen Beamer.</a></div></main>''')
# --- Sprechen Teil 2
tabs=''.join(f'<span style="min-height: 48px; border-radius: 12px; border: 1px solid {INK if i<2 else LINE}; background: {MK if i==0 else "#FFFFFF"}; display: flex; flex-direction: column; align-items: center; justify-content: center; font-size: 11px; line-height: 1.15"><b style="font-family: {SERIF}; font-size: 15px">{i+1}</b>{n}</span>' for i,n in enumerate(["Thema","Erfahrung","Heimat","Pro/Contra","Schluss"]))
F['Sprechen-Praesentation-MF.dc.html']=('Sprechen Teil 2, Präsentation',390,844,f'''{top("Sprechen Teil 2 · Präsentation","Thema 3 von 36","Pruefungen-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 14px 20px 16px; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<div style="display: flex; gap: 8px; flex-wrap: wrap"><div style="flex: 1; min-width: 150px; min-height: 44px; border-radius: 12px; border: 1px solid {LINE}; padding: 0 12px; display: flex; align-items: center; justify-content: space-between; font-size: 15px">3. Ohne Auto leben {ico("down",16)}</div>
<a href="Sprechen-Praesentation-MF.dc.html" style="min-height: 44px; display: inline-flex; align-items: center; padding: 0 14px; border-radius: 999px; border: 1px solid {LINE}; font-size: 14px; font-weight: 600">Vorbereitung 15:00</a><a href="Sprechen-Praesentation-MF.dc.html" style="min-height: 44px; display: inline-flex; align-items: center; padding: 0 14px; border-radius: 999px; border: 1px solid {LINE}; font-size: 14px; font-weight: 600">Präsentation 3:00</a></div>
<h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 30px; line-height: 1.1">Ohne Auto leben</h1>
<div style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px">{tabs}</div>
<div style="border-radius: 16px; background: {FOG}; padding: 14px; text-align: center"><div style="font-size: 12px; color: {MUTE}">Folie 1</div><div style="font-family: {SERIF}; font-size: 24px; font-weight: 600">Thema und Aufbau</div><div style="font-size: 14px; color: {INK2}; margin-top: 4px">Stellen Sie Ihr Thema vor. Erklären Sie den Inhalt und die Struktur Ihrer Präsentation.</div></div>
<div style="font-size: 15px; font-weight: 600">Meine Stichpunkte für Folie 1</div>
<div style="min-height: 84px; border-radius: 16px; border: 1.5px solid {LINE}; padding: 12px 14px; font-size: 16px; color: {MUTE}">Stichpunkte, keine ganzen Sätze</div>
<div style="font-size: 13px; color: {INK2}">Im Test: mindestens zwei Sätze pro Folie, frei sprechen, nicht ablesen.{en("In the exam: at least two sentences per slide, speak freely, don’t read.",12)}</div>
<div style="margin-top: auto">{pbtn("Weiter zu Folie 2","Sprechen-Praesentation-MF.dc.html",54)}</div></main>''')
# --- Konjugation
def vrow(inf,e): return f'<div style="display: flex; align-items: center; gap: 12px; min-height: 56px; border-bottom: 1px solid {LINE}"><span style="flex: 1"><b style="display: block; font-size: 18px">{inf}</b><span lang="en" style="font-size: 13px; color: {MUTE}">{e}</span></span>{ico("down",18)}</div>'
forms=[("ich","fahre",False),("du","fährst",True),("er/sie/es","fährt",True),("wir","fahren",False),("ihr","fahrt",False),("sie/Sie","fahren",False)]
fr=''.join(f'<div style="display: flex; align-items: center; gap: 12px; padding: 4px 0; border-bottom: 1px solid {LINE}"><span style="width: 78px; font-size: 14px; color: {MUTE}">{p}</span><span style="flex: 1; font-size: 17px"><span style="{"background: "+MK+"; border-radius: 4px; padding: 0 4px" if y else ""}">{f}</span></span><span style="width: 40px; height: 40px; border-radius: 999px; border: 1px solid {LINE}; display: flex; align-items: center; justify-content: center">{ico("speaker",16)}</span></div>' for p,f,y in forms)
chips=''.join(f'<a href="Konjugation-Quiz-MF.dc.html" style="min-height: 44px; display: inline-flex; align-items: center; padding: 0 14px; border-radius: 12px; border: 1px solid {INK}; background: #FFFFFF; font-size: 14px; font-weight: 600">{c}</a>' for c in ["Alle Verben","Regelmäßig","Unregelmäßig","Trennbar"])
F['Konjugation-MF.dc.html']=('Konjugation, Regeln und Verben',390,844,f'''<main style="flex: 1; min-height: 0; padding: 16px 20px 0; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<a href="Bibliothek-MF.dc.html" style="display: inline-flex; align-items: center; gap: 6px; min-height: 44px; font-size: 14px; font-weight: 600; color: {INK2}">{ico("back",16)} Bibliothek</a>
<div><h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 34px; line-height: 1.05">Konjugation</h1><div style="font-size: 14px; color: {MUTE}">68 Verben im Präsens mit allen Regeln</div></div>
<section style="border-radius: 16px; background: {MK}; padding: 12px 14px"><div style="font-size: 16px; font-weight: 600">Quiz · 10 Fragen</div>{en("Pick the right form. You see the rule after every answer.",12)}<div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px">{chips}</div></section>
<div style="display: flex; gap: 18px; border-bottom: 1px solid {LINE}; font-size: 15px"><span style="min-height: 44px; display: flex; align-items: center; color: {MUTE}">Regeln</span><span style="min-height: 44px; display: flex; align-items: center; color: {MUTE}">Regelmäßig</span><span style="min-height: 44px; display: flex; align-items: center; font-weight: 600; border-bottom: 2px solid {INK}; margin-bottom: -1px">Unregelmäßig</span><span style="min-height: 44px; display: flex; align-items: center; color: {MUTE}">Trennbar</span></div>
<div style="border-bottom: 1px solid {LINE}">{vrow("sein","to be")}{vrow("gehen","to go")}<div style="padding: 10px 0 4px; display: flex; align-items: center; gap: 12px"><span style="flex: 1"><b style="display: block; font-size: 18px">fahren</b><span lang="en" style="font-size: 13px; color: {MUTE}">to drive, go</span></span>{ico("down",18)}</div><div style="border-radius: 14px; background: {FOG}; padding: 4px 14px 2px">{fr}</div></div></main>
<nav style="height: 64px; border-top: 1px solid {LINE}"></nav>''')
opts=[("fährst",False,False),("fahrst",False,False),("fährt",False,False)]
def qo(t,state):
    st={"ok":f"border: 1.5px solid {OK}; background: #E8F5EC","bad":f"border: 1.5px solid {RED}; background: #FCEBEA","off":f"border: 1.5px solid {LINE}; opacity: .5","": f"border: 1.5px solid {LINE}"}[state]
    return f'<a href="Konjugation-Quiz-MF.dc.html" style="min-height: 56px; border-radius: 16px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-size: 18px; {st}">{t}{ico("check",18) if state=="ok" else ""}</a>'
F['Konjugation-Quiz-MF.dc.html']=('Konjugation, Quiz mit Regel',390,844,f'''{top("Konjugation · Unregelmäßig","Frage 4 von 10","Konjugation-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 18px 20px 20px; display: flex; flex-direction: column; gap: 16px; overflow: hidden">
<div><div style="font-size: 14px; color: {MUTE}">fahren · <span lang="en">to drive, go</span></div><p style="margin: 8px 0 0; font-family: {SERIF}; font-size: 34px; font-weight: 600; line-height: 1.1">du <span style="border-bottom: 2px solid {INK}; padding: 0 12px">fährst</span></p></div>
<div style="display: flex; flex-direction: column; gap: 10px">{qo("fährst","ok")}{qo("fahrst","bad")}{qo("fährt","off")}{qo("fahren","off")}</div>
<div style="border-radius: 16px; background: {FOG}; padding: 14px 16px"><div style="font-size: 15px; font-weight: 600">Nicht ganz.</div><p style="margin: 4px 0 0; font-size: 15px; line-height: 1.45">Vokalwechsel bei du und er/sie/es: fahren → fährst, fährt.</p>{en("Vowel change for du and er/sie/es only.",13)}</div>
<div style="margin-top: auto">{pbtn("Weiter","Konjugation-Quiz-MF.dc.html",54)}</div></main>''')
for f,(t,w,h,b) in F.items(): open(f'{OUT}/{f}','w').write(mdoc(t,w,h,b))
c=json.load(open(f'{OUT}/canvas.json'))
y=14276
T={'Schreiben-Schreiben-MF.dc.html':'Schreiben: Text schreiben','Schreiben-Check-MF.dc.html':'Schreiben: Selbstcheck','Sprechen-Plan-MF.dc.html':'Sprechen Teil 1','Sprechen-Praesentation-MF.dc.html':'Sprechen Teil 2','Konjugation-MF.dc.html':'Konjugation: Regeln und Verben','Konjugation-Quiz-MF.dc.html':'Konjugation: Quiz'}
for i,f in enumerate(F):
    c['boards'][f]={'x':i*470,'y':y,'w':390,'h':844,'title':T[f]}
    if f not in c['order']: c['order'].append(f)
c['notes']['row11']={'x':0,'y':y-300,'text':'Schreiben, Sprechen, Konjugation · mittlere Detailstufe','kind':'title1','maxW':2850}
c['notes']['ux11']={'x':2870,'y':y,'text':'Mid-fidelity notes\n\n• Schreiben: task, content points and text live on one screen, so nothing needs remembering (Miller). Points are ticked by the learner, because only they know what they wrote; keyword checks add a second opinion.\n\n• Selbstcheck states its limit in one line (no grammar judgement) and offers the model text side by side: the learner learns by comparing (peak-end: finish on a clear result).\n\n• Sprechen: the partner speaks first and the learner picks a reply, so the exam rhythm is trained without pressure. Timers only guide, they never lock.\n\n• Konjugation: tap-rows on the phone (table on desktop), irregular forms highlighted, the rule shown after every quiz answer.','kind':'text','maxW':520}
json.dump(c,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
print('ok',len(F))
