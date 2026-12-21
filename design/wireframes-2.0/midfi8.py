import json
exec(open('/home/claude/wf/midfi7.py').read().split('\nF={}\n')[0])
F={}
RED='#B3261E'
def stat(l,v,sub,p=None,pass_=None):
    b=f'<div style="margin-top: 8px">{bar(p,pass_,6)}</div>' if p is not None else ''
    return f'<div style="padding: 12px 0; border-top: 1px solid {LINE}"><div style="display: flex; align-items: baseline; gap: 8px"><b style="flex: 1; font-size: 15px">{l}</b><span style="font-size: 15px; font-weight: 600">{v}</span></div><div style="font-size: 13px; color: {MUTE}; margin-top: 2px">{sub}</div>{b}</div>'
# 1 Heute v2
F['Heute-v2-MF.dc.html']=('Heute v2',390,844,f'''<header style="display: flex; align-items: flex-start; gap: 12px; padding: 18px 20px 0"><div style="flex: 1"><h1 style="margin: 0; font-family: {SERIF}; font-size: 30px; font-weight: 600; line-height: 1.1">Hallo Jahid</h1><div style="font-size: 14px; color: {MUTE}; margin-top: 4px">Gestern: Lesen Teil 2 · 4 von 6</div>{en("Yesterday: Reading part 2, 4 of 6")}</div>{pill("25 Tage")}</header>
<main style="flex: 1; min-height: 0; padding: 14px 20px 8px; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<section style="border-radius: 20px; background: {INK}; color: #FFFFFF; padding: 18px 18px 16px; display: flex; flex-direction: column; gap: 10px"><div style="font-size: 13px; opacity: .85">Heute dran · ca. 10 Min.</div><div style="font-family: {SERIF}; font-size: 26px; font-weight: 600; line-height: 1.1">Hören Teil 1</div><div style="font-size: 14px; opacity: .85">5 kurze Durchsagen, du hörst jede zweimal.</div><a href="Lesen-Abgabe-MF.dc.html" style="min-height: 48px; border-radius: 14px; background: {MK}; color: {INK}; font-weight: 600; display: flex; align-items: center; justify-content: center; gap: 8px">Starten{ico("play",16)}</a></section>
<div style="display: flex; align-items: center; gap: 12px; min-height: 52px; border-radius: 16px; background: {FOG}; padding: 0 16px"><span style="flex: 1; font-size: 15px"><b>3 Tage in Folge</b><span style="display: block; font-size: 13px; color: {MUTE}">1 Ruhetag diese Woche noch frei</span></span><span style="font-size: 13px; color: {INK2}">Mo–So</span></div>
<section><div style="display: flex; align-items: baseline"><h2 style="flex: 1; margin: 0; font-size: 17px">Bereit für die Prüfung?</h2><a href="Lernpfad-Hoeren-MF.dc.html" style="font-size: 14px; font-weight: 600; text-decoration: underline; min-height: 44px; display: inline-flex; align-items: center">Lernpfad</a></div>
{stat("Lesen","64 %","Ziel 60 % · aus deinen letzten Ergebnissen",64,60)}{stat("Hören","48 %","Noch 12 Punkte bis zum Ziel",48,60)}{stat("Schreiben","3 von 12 geübt","Die App prüft nur die Form, nicht die Note")}{stat("Sprechen","2 von 12 geübt","Am besten laut und mit Uhr")}</section>
<a href="Erinnerung-MF.dc.html" style="display: flex; align-items: center; gap: 12px; min-height: 52px; border-top: 1px solid {LINE}; font-size: 15px"><span style="flex: 1"><b>Tägliche Erinnerung</b><span style="display: block; font-size: 13px; color: {MUTE}">Aus · Zeit wählen</span></span>{ico("clock",18)}</a>
</main>{mtab("heute")}''')
# 2 Lesen exam mode
def eo(t,on): return f'<a href="Lesen-Abgabe-MF.dc.html" style="min-height: 56px; border-radius: 14px; padding: 0 16px; display: flex; align-items: center; gap: 12px; font-size: 16px; border: 1.5px solid {INK if on else LINE}; background: {FOG if on else "#FFFFFF"}"><span style="width: 20px; height: 20px; border-radius: 999px; border: 1.5px solid {INK}; background: {"radial-gradient(circle, "+INK+" 45%, #FFFFFF 50%)" if on else "#FFFFFF"}"></span>{t}</a>'
pills=''.join(f'<span style="width: 34px; height: 34px; border-radius: 999px; display: inline-flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 600; {s}">{n}</span>' for n,s in [(1,f"background: {INK2}; color: #FFFFFF"),(2,f"background: {INK2}; color: #FFFFFF"),(3,f"border: 1.5px solid {INK}; box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 4px {INK}"),(4,f"border: 1.5px solid {LINE}; color: {MUTE}"),(5,f"border: 1.5px solid {LINE}; color: {MUTE}"),(6,f"border: 1.5px solid {LINE}; color: {MUTE}")])
F['Lesen-Abgabe-MF.dc.html']=('Lesen, Prüfungsmodus',390,844,f'''{top("Lesen · Teil 1 · Blog","Prüfungsmodus · 2 von 6 beantwortet","Heute-v2-MF.dc.html",f'<span style="font-family: {SERIF}; font-size: 22px; font-weight: 600">08:41</span>')}
<main style="flex: 1; min-height: 0; padding: 14px 20px 16px; display: flex; flex-direction: column; gap: 14px; overflow: hidden">
<div style="display: grid; grid-template-columns: 1fr 1fr; border-radius: 12px; background: {FOG}; padding: 4px"><a href="Lesen-Abgabe-MF.dc.html" style="min-height: 44px; display: flex; align-items: center; justify-content: center; color: {MUTE}">Text</a><a href="Lesen-Abgabe-MF.dc.html" style="min-height: 44px; display: flex; align-items: center; justify-content: center; background: #FFFFFF; border-radius: 9px; font-weight: 600">Fragen</a></div>
<div style="display: flex; gap: 8px">{pills}</div>
<h2 style="margin: 0; font-size: 19px; line-height: 1.35"><span style="color: {MUTE}">3.</span> Susanne hat ihre Geldbörse im Restaurant vergessen.</h2>
<div style="display: flex; flex-direction: column; gap: 10px">{eo("Richtig",True)}{eo("Falsch",False)}</div>
<p style="margin: 0; font-size: 14px; color: {INK2}">Du kannst jede Antwort bis zur Abgabe ändern. Die Lösung siehst du danach.</p>{en("You can change any answer until you hand in. You see the solution afterwards.")}
<div style="margin-top: auto; display: flex; gap: 10px">{sbtn("Zurück","Lesen-Abgabe-MF.dc.html",52)}<a href="Lesen-Ergebnis-MF.dc.html" style="flex: 1; min-height: 52px; border-radius: 14px; background: {INK}; color: #FFFFFF; font-weight: 600; display: flex; align-items: center; justify-content: center">Weiter</a></div>
<a href="Lesen-Ergebnis-MF.dc.html" style="min-height: 44px; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 600; text-decoration: underline">Jetzt abgeben (4 offen)</a>
</main>''')
# 3 Ergebnis + review
def rv(n,q,mine,right,why,ok):
    badge=f'background: {INK}; color: #FFFFFF' if ok else f'border: 1.5px solid {RED}; color: {RED}'
    body=f'<div style="font-size: 14px; color: {INK2}; margin-top: 3px">Deine Antwort stimmt: {right}</div>' if ok else f'<div style="font-size: 14px; color: {INK2}; margin-top: 3px">Deine Antwort: {mine} · Richtig: <b>{right}</b></div><div style="font-size: 14px; margin-top: 4px"><span style="color: {MUTE}">Warum: </span><mark style="background: {MK}; color: {INK}">{why}</mark></div>'
    return f'<li style="display: flex; gap: 12px; padding: 12px 0; border-top: 1px solid {LINE}"><span style="width: 28px; height: 28px; flex: none; border-radius: 999px; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; {badge}">{n}</span><div style="font-size: 15px; line-height: 1.35">{q}{body}</div></li>'
F['Lesen-Ergebnis-MF.dc.html']=('Lesen, Ergebnis mit Auswertung',390,844,f'''{top("Lesen · Teil 1 · Ergebnis","Übungssatz 2","Heute-v2-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 14px 20px 16px; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<div style="font-size: 15px; font-weight: 600">Teil 1 geschafft!</div>
<div style="display: flex; align-items: baseline; gap: 10px"><span style="font-family: {SERIF}; font-size: 64px; font-weight: 600; line-height: .9">4</span><span style="font-size: 17px; color: {INK2}">von 6 richtig · 67 %</span></div>
{bar(67,60,8)}
<div style="border-radius: 16px; background: {FOG}; padding: 14px 16px; font-size: 14px; line-height: 1.45"><b>Stark:</b> Fragen zu Fakten im Text.<br><b>Üben:</b> Aussagen mit „nicht“ und „kein“ genau lesen.<br><b>Nächster Schritt:</b> Teil 2, dann 2 Fehler im Fehlerheft.</div>
<ol style="margin: 0; padding: 0; list-style: none">{rv(1,"Susanne war im Restaurant.","","Richtig","",True)}{rv(2,"Sie hatte ihre Geldbörse nicht dabei.","Richtig","Falsch","„… die Geldbörse war doch in der Jackentasche.“",False)}{rv(3,"Die Kellnerin hat ihr geholfen.","Falsch","Richtig","„Die Kellnerin brachte mir die Karte zurück.“",False)}</ol>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 8px">{pbtn("Weiter mit Teil 2","Lesen-Abgabe-MF.dc.html",52)}<a href="Lesen-Abgabe-MF.dc.html" style="min-height: 44px; display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 600; text-decoration: underline">Nochmal üben</a></div>
</main>''')
# 4 Lernpfad Hören
def st(n,t,sub,state):
    c={'done':f'background: {INK}; color: #FFFFFF','now':f'border: 2px solid {INK}','later':f'border: 1.5px solid {LINE}; color: {MUTE}'}[state]
    return f'<a href="Lernpfad-Hoeren-MF.dc.html" style="display: flex; gap: 14px; min-height: 64px; align-items: center; border-top: 1px solid {LINE}"><span style="width: 36px; height: 36px; flex: none; border-radius: 999px; display: flex; align-items: center; justify-content: center; font-weight: 600; {c}">{ico("check",16) if state=="done" else n}</span><span style="flex: 1"><b style="display: block; font-size: 16px">{t}</b><span style="font-size: 13px; color: {MUTE}">{sub}</span></span></a>'
tabs=''.join(f'<a href="Lernpfad-Hoeren-MF.dc.html" style="min-height: 44px; min-width: 44px; justify-content: center; display: inline-flex; align-items: center; font-size: 15px; {"font-weight: 600; border-bottom: 2px solid "+INK if a else "color: "+MUTE}">{t}</a>' for t,a in [("Lesen",0),("Hören",1),("Schreiben",0),("Sprechen",0)])
F['Lernpfad-Hoeren-MF.dc.html']=('Lernpfad Hören',390,844,f'''<header style="padding: 18px 20px 0"><h1 style="margin: 0; font-family: {SERIF}; font-size: 30px; font-weight: 600">Lernpfad</h1></header>
<main style="flex: 1; min-height: 0; padding: 8px 20px 8px; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<nav style="display: flex; gap: 20px; border-bottom: 1px solid {LINE}">{tabs}</nav>
<div style="border-radius: 16px; background: {MK}; padding: 14px 16px"><div style="font-size: 13px">Nächster Meilenstein</div><b style="display: block; font-size: 17px; margin-top: 2px">Stufe 1 fertig · noch 2 Einheiten</b><div style="margin-top: 10px">{bar(60,None,6)}</div></div>
{st(1,"Grundlagen","Strategiekarten: Durchsagen, Gespräche, Radio · 3 von 5","now")}{st(2,"Teil für Teil","Teil 1 bis 4 einzeln, ohne Zeitdruck","later")}{st(3,"Unter Zeit","Ein ganzes Hören-Modul im Prüfungstempo","later")}{st(4,"Generalprobe","Alle vier Module am Stück","later")}
<a href="Lesen-Abgabe-MF.dc.html" style="min-height: 52px; border-radius: 14px; background: {INK}; color: #FFFFFF; font-weight: 600; display: flex; align-items: center; justify-content: center; margin-top: 4px">Weiter: Strategiekarte 4</a>
<p style="margin: 0; font-size: 14px; color: {INK2}">Jeder Teil ist auch direkt in Prüfungen offen, jederzeit.</p>
</main>{mtab("pfad")}''')
# 5 Erinnerung
times=''.join(f'<a href="Erinnerung-MF.dc.html" style="min-height: 48px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-weight: 600; {"background: "+INK+"; color: #FFFFFF" if a else "border: 1.5px solid "+LINE}">{t}</a>' for t,a in [("07:00",0),("13:00",0),("19:00",1),("21:00",0)])
F['Erinnerung-MF.dc.html']=('Tägliche Erinnerung',390,844,f'''{top("Tägliche Erinnerung","Profil · Einstellungen","Heute-v2-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 18px 20px 16px; display: flex; flex-direction: column; gap: 14px; overflow: hidden">
<h1 style="margin: 0; font-family: {SERIF}; font-size: 30px; font-weight: 600; line-height: 1.1">Wann lernst du?</h1>
<p style="margin: 0; font-size: 15px; color: {INK2}">Wir legen einen täglichen Termin in deinem Kalender an. Er erinnert dich mit dem Ton deines Handys.</p>{en("We add a daily event to your phone calendar. It reminds you with your phone's own alert.")}
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px">{times}</div>
<label style="display: flex; align-items: center; gap: 12px; min-height: 52px; border-radius: 12px; border: 1.5px solid {LINE}; padding: 0 16px; font-size: 16px"><span style="flex: 1">Andere Uhrzeit</span><b>19:30</b></label>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 8px">{pbtn("In Kalender eintragen","Heute-v2-MF.dc.html",52)}<p style="margin: 0; font-size: 13px; color: {MUTE}; text-align: center">Ausschalten: den Termin „B1 Praxis“ im Kalender löschen.</p></div>
</main>''')
for f,(t,w,h,b) in F.items(): open(f'{OUT}/{f}','w').write(mdoc(t,w,h,b))
c=json.load(open(f'{OUT}/canvas.json'))
y=18176
for i,(f,(t,w,h,b)) in enumerate(F.items()):
    c['boards'][f]={'x':i*470,'y':y,'w':w,'h':h,'title':t}
    if f not in c['order']: c['order'].append(f)
c['notes']['row14']={'x':0,'y':y-300,'text':'After the first learner test: Heute v2, exam mode, result review, paths for all modules, reminder','kind':'title1','maxW':4950}
c['notes']['ux14']={'x':2400,'y':y,'text':'Notes from the friend test (21 Dec)\n\n• Heute: one ready task with its time, greeting by name plus yesterday, streak with a free rest day, honest readiness: % only where the app can score (Lesen, Hören), "geübt x von y" for Schreiben and Sprechen.\n\n• Exam mode is the default: answers stay open to change, nothing is marked until you hand in. Pills show answered (dark) or open (outline), never right/wrong.\n\n• The result opens with a short win line, the score against 60 %, one strong point, one thing to practise and the next step, then every question with your answer, the right answer and the text line that proves it.\n\n• Lernpfad has the same four stages for every module and a yellow "next milestone" card, so the next step always feels close. No "bald" anywhere.\n\n• Reminder: a daily calendar event, because a web app cannot ring reliably on its own. Turning it off is deleting the event.','kind':'note','maxW':560}
json.dump(c,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
print('ok')
