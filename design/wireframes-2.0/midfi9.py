import json
exec(open('/home/claude/wf/midfi7.py').read().split('\nF={}\n')[0])
F={}
def tile(t,state,score='',href='Modul-Lesen-Desktop-MF.dc.html'):
    st={'done':f'background: {INK}; color: #FFFFFF','try':f'background: {MK}; color: {INK}','open':f'border: 1.5px dashed {LINE}; color: {INK2}'}[state]
    sc=f'<span style="font-size: 12px; font-weight: 500; opacity: .8">{score}</span>' if score else ''
    return f'<a href="{href}" style="flex: 1; min-height: 52px; border-radius: 12px; display: flex; align-items: center; justify-content: center; gap: 8px; font-weight: 600; font-size: 15px; {st}">{t}{sc}</a>'
def grow(m,tiles):
    return f'<div style="display: flex; align-items: center; gap: 10px"><b style="width: 110px; flex: none; font-size: 15px">{m}</b>{tiles}</div>'
grid=(grow("Lesen",tile("Teil 1","done","5/6")+tile("Teil 2","try","3/6")+tile("Teil 3","open")+tile("Teil 4","open")+tile("Teil 5","open"))+
      grow("Hören",tile("Teil 1","done","8/10")+tile("Teil 2","open")+tile("Teil 3","open")+tile("Teil 4","open")+'<span style="flex: 1"></span>')+
      grow("Schreiben",tile("Teil 1","try","geübt")+tile("Teil 2","open")+tile("Teil 3","open")+'<span style="flex: 1"></span>'*2)+
      grow("Sprechen",tile("Teil 1","open")+tile("Teil 2","open")+tile("Teil 3","open")+'<span style="flex: 1"></span>'*2))
def step(n,t,sub,on):
    c=f'background: {INK}; color: #FFFFFF' if on else f'background: {FOG}; color: {INK}'
    return f'<div style="display: flex; align-items: center; gap: 14px; min-height: 56px"><span style="width: 32px; height: 32px; border-radius: 999px; display: flex; align-items: center; justify-content: center; font-weight: 600; {c}">{n}</span><span style="flex: 1"><b style="display: block; font-size: 16px">{t}</b><span style="font-size: 13px; color: {MUTE}">{sub}</span></span></div>'
def rd(m,v,p):
    return f'<div style="padding: 10px 0; border-top: 1px solid {LINE}"><div style="display: flex; font-size: 15px"><b style="flex: 1">{m}</b><b>{v}</b></div><div style="margin-top: 6px">{bar(p,60,6)}</div></div>'
F['Heute-v3-Desktop-MF.dc.html']=('Heute v3, Desktop',1440,900,wrap('heute',f'''<div style="display: flex; align-items: flex-end"><div style="flex: 1">{h1("Guten Abend, Jahid.","Zuletzt: Lesen Teil 2 · 3 von 6 · 3 Tage in Folge")}</div>{pill("24 Tage bis zur Prüfung")}</div>
<div style="display: grid; grid-template-columns: 3fr 2fr; gap: 20px">
<section style="border-radius: 20px; border: 2px solid {INK}; padding: 20px 24px"><div style="display: flex; align-items: baseline"><h2 style="flex: 1; margin: 0; font-size: 20px">Dein Plan für heute</h2><span style="font-size: 14px; color: {MUTE}">ca. 15 Min.</span></div>
{step(1,"10 Wörter · B1 Alltag","ca. 5 Min. · Karten, dann kurzer Test",True)}{step(2,"Lesen Teil 2 · Zeitungstexte","ca. 10 Min. · Satz 3",False)}
<a href="Woerter-Willkommen-MF.dc.html" style="margin-top: 8px; min-height: 52px; border-radius: 14px; background: {INK}; color: #FFFFFF; font-weight: 600; display: flex; align-items: center; justify-content: center">Starten</a></section>
<section style="border-radius: 20px; border: 1px solid {LINE}; padding: 20px 24px"><h2 style="margin: 0 0 4px; font-size: 20px">Bereit für die Prüfung?</h2>{rd("Lesen","64 %",64)}{rd("Hören","48 %",48)}<div style="padding: 10px 0; border-top: 1px solid {LINE}; display: flex; font-size: 15px"><b style="flex: 1">Schreiben</b><span>3 von 12 geübt</span></div></section></div>
<section style="border-radius: 20px; border: 1px solid {LINE}; padding: 20px 24px; display: flex; flex-direction: column; gap: 10px"><div style="display: flex; align-items: baseline"><h2 style="flex: 1; margin: 0; font-size: 20px">Prüfungsformat · jeder Teil ist offen</h2><span style="font-size: 13px; color: {MUTE}">schwarz: geschafft · gelb: angefangen · gestrichelt: noch offen</span></div>{grid}</section>'''))
# 2 Welcome modal
F['Woerter-Willkommen-MF.dc.html']=('Willkommen, 10 Wörter',390,844,f'''<div style="flex: 1; background: rgba(17,17,17,.55); display: flex; align-items: flex-end">
<section style="width: 100%; border-radius: 24px 24px 0 0; background: #FFFFFF; padding: 20px 20px 24px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: center"><div style="flex: 1"><div style="font-size: 13px; color: {MUTE}">Heute · ca. 5 Min.</div><h2 style="margin: 2px 0 0; font-family: {SERIF}; font-size: 26px; font-weight: 600">10 Wörter für heute</h2></div>{iconbtn("close","Schließen","Heute-v3-Desktop-MF.dc.html")}</div>
<a href="Woerter-Detail-MF.dc.html" style="min-height: 280px; border-radius: 20px; background: {MK}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; color: {INK}"><span style="font-size: 13px">Deutsch · B1</span><span style="font-family: {SERIF}; font-size: 36px; font-weight: 600">die Scheidung</span><span style="font-size: 16px; color: {INK2}">Plural: die Scheidungen</span><span style="width: 48px; height: 48px; border-radius: 999px; background: #FFFFFF; display: flex; align-items: center; justify-content: center; margin-top: 6px">{ico("speaker",18)}</span><span style="font-size: 13px; margin-top: 4px">Tippen zum Umdrehen</span></a>
<div style="display: flex; align-items: center; gap: 10px">{iconbtn("back","Vorheriges Wort")}<span style="flex: 1; text-align: center; font-size: 14px; color: {INK2}">Wort 1 von 10</span>{iconbtn("chev","Nächstes Wort")}</div>
<div style="display: flex; gap: 10px">{sbtn("Details","Woerter-Detail-MF.dc.html",52)}<a href="Woerter-Test-MF.dc.html" style="flex: 1; min-height: 52px; border-radius: 14px; background: {INK}; color: #FFFFFF; font-weight: 600; display: flex; align-items: center; justify-content: center">Test starten</a></div>
<a href="Heute-v3-Desktop-MF.dc.html" style="min-height: 44px; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 600; text-decoration: underline">Später</a>
</section></div>''')
# 3 Detail
def chip(t): return f'<span style="border-radius: 999px; background: {FOG}; padding: 6px 12px; font-size: 14px">{t}</span>'
F['Woerter-Detail-MF.dc.html']=('Wort-Details',390,844,f'''{top("die Scheidung","Wort 1 von 10","Woerter-Willkommen-MF.dc.html",iconbtn("speaker","Anhören"))}
<main style="flex: 1; min-height: 0; padding: 16px 20px; display: flex; flex-direction: column; gap: 14px; overflow: hidden">
<div style="display: flex; gap: 8px; flex-wrap: wrap">{chip("Nomen")}{chip("B1")}{chip("Plural: die Scheidungen")}</div>
<section><div style="font-size: 13px; color: {MUTE}">Bedeutung</div><ol style="margin: 4px 0 0; padding-left: 20px; font-size: 17px; line-height: 1.5"><li>divorce</li><li>separation</li></ol></section>
<section style="border-top: 1px solid {LINE}; padding-top: 12px"><div style="font-size: 13px; color: {MUTE}">Beispiele</div>
<p style="margin: 6px 0 0; font-size: 16px">Nach langen Überlegungen reichten sie die <mark style="background: {MK}">Scheidung</mark> ein.</p>{en("After long deliberation they filed for divorce.")}
<p style="margin: 10px 0 0; font-size: 16px">Die <mark style="background: {MK}">Scheidung</mark> war für die Kinder schwer.</p>{en("The divorce was hard for the children.")}</section>
<section style="border-top: 1px solid {LINE}; padding-top: 12px"><div style="font-size: 13px; color: {MUTE}">Synonyme</div><div style="display: flex; gap: 8px; flex-wrap: wrap; margin-top: 6px">{chip("die Ehescheidung · divorce")}{chip("die Trennung · separation")}</div></section>
<div style="margin-top: auto">{pbtn("Zurück zur Karte","Woerter-Willkommen-MF.dc.html",52)}</div></main>''')
# 4 Test
def to(t,state=''):
    s={'':f'border: 1.5px solid {LINE}','sel':f'border: 2px solid {INK}; background: {FOG}'}[state]
    return f'<a href="Woerter-Test-MF.dc.html" style="min-height: 56px; border-radius: 14px; padding: 0 16px; display: flex; align-items: center; font-size: 17px; {s}">{t}</a>'
F['Woerter-Test-MF.dc.html']=('Wörter-Test',390,844,f'''{top("Wörter-Test","Frage 3 von 10 · 2 richtig","Woerter-Willkommen-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 16px 20px; display: flex; flex-direction: column; gap: 14px; overflow: hidden">{bar(30,None,6)}
<div style="font-size: 14px; color: {MUTE}">Welches deutsche Wort passt?</div><h2 style="margin: 0; font-family: {SERIF}; font-size: 28px; font-weight: 600; line-height: 1.15">to skip class, to play truant</h2>
<div style="display: flex; flex-direction: column; gap: 10px">{to("schwänzen","sel")}{to("anerkennen")}{to("anstrengen")}{to("benennen")}</div>
<p style="margin: 0; font-size: 14px; color: {INK2}">Falsche Wörter kommen morgen wieder, richtige erst später.</p>
<div style="margin-top: auto">{pbtn("Prüfen","Woerter-Test-MF.dc.html",52)}</div></main>''')
# 5 Module page Lesen
def ex(n,title,sub,state):
    badge={'new':f'<span style="font-size: 13px; color: {MUTE}">Neu</span>','done':f'<span style="border-radius: 999px; background: {INK}; color: #FFFFFF; padding: 3px 10px; font-size: 13px; font-weight: 600">5/6</span>','try':f'<span style="border-radius: 999px; background: {MK}; padding: 3px 10px; font-size: 13px; font-weight: 600">3/6</span>','plus':f'<span style="display: inline-flex; gap: 4px; align-items: center; font-size: 13px; color: {MUTE}">{ico("lock",14)}Plus</span>'}[state]
    return f'<a href="Modul-Lesen-Desktop-MF.dc.html" style="border-radius: 18px; border: 1px solid {LINE}; padding: 18px 20px; display: flex; flex-direction: column; gap: 10px; min-height: 172px"><div style="display: flex; align-items: center"><span style="font-family: {SERIF}; font-size: 40px; font-weight: 600; line-height: 1; flex: 1">{n:02d}</span>{badge}</div><b style="font-size: 18px; line-height: 1.25">{title}</b><span style="font-size: 14px; color: {INK2}">{sub}</span><span style="margin-top: auto; font-size: 15px; font-weight: 600; text-decoration: underline">{"Nochmal" if state in ("done","try") else "Starten"}</span></a>'
tabs=''.join(f'<a href="Modul-Lesen-Desktop-MF.dc.html" style="min-height: 44px; padding: 0 16px; border-radius: 999px; display: inline-flex; align-items: center; font-size: 15px; {"background: "+INK+"; color: #FFFFFF; font-weight: 600" if a else "border: 1px solid "+LINE}">{t}</a>' for t,a in [("Teil 1",1),("Teil 2",0),("Teil 3",0),("Teil 4",0),("Teil 5",0),("Ganzes Lesen",0)])
F['Modul-Lesen-Desktop-MF.dc.html']=('Modul Lesen, Desktop',1440,900,wrap('pruef',f'''{h1("Lesen","Blog, Zeitungstexte, Anzeigen, Meinungen und Regeln · 65 Minuten in der Prüfung")}
<nav style="display: flex; gap: 8px">{tabs}</nav>
<div style="border-radius: 16px; background: {MK}; padding: 14px 18px; display: flex; align-items: center; gap: 16px"><span style="flex: 1"><b>Teil 1 · Blog · Richtig/Falsch</b><span style="display: block; font-size: 14px">6 Aufgaben · ca. 10 Min. · Lies zuerst die Aussagen.</span></span><a href="Strategie-MF.dc.html" style="min-height: 44px; display: flex; align-items: center; font-weight: 600; text-decoration: underline">Strategie ansehen</a></div>
<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px">{ex(2,"Wohnungssuche in Wien","Blog · 6 Aufgaben · Richtig/Falsch","done")}{ex(3,"Mein erstes Ehrenamt","Blog · 6 Aufgaben · Richtig/Falsch","try")}{ex(4,"Leben ohne Auto","Blog · 6 Aufgaben · Richtig/Falsch","new")}{ex(5,"Zwei Wochen ohne Handy","Blog · 6 Aufgaben · Richtig/Falsch","new")}{ex(6,"Umzug aufs Land","Blog · 6 Aufgaben · Richtig/Falsch","new")}{ex(7,"Sprachtandem","Blog · 6 Aufgaben · Richtig/Falsch","new")}</div>'''))
# 6 Hilfe
def q(t): return f'<a href="Hilfe-MF.dc.html" style="min-height: 48px; border-radius: 14px; border: 1.5px solid {LINE}; padding: 0 14px; display: flex; align-items: center; font-size: 15px">{t}</a>'
F['Hilfe-MF.dc.html']=('Hilfe',390,844,f'''<div style="flex: 1; background: rgba(17,17,17,.35); display: flex; align-items: flex-end">
<section style="width: 100%; height: 640px; border-radius: 24px 24px 0 0; background: #FFFFFF; display: flex; flex-direction: column">
<header style="display: flex; align-items: center; gap: 12px; padding: 16px 20px; border-bottom: 1px solid {LINE}"><span style="width: 40px; height: 40px; border-radius: 12px; background: {MK}; display: flex; align-items: center; justify-content: center; font-family: {SERIF}; font-weight: 600; font-size: 20px">?</span><span style="flex: 1"><b style="display: block">Hilfe</b><span style="font-size: 13px; color: {MUTE}">Wege durch die App und Wörter nachschlagen</span></span>{iconbtn("close","Schließen","Heute-v3-Desktop-MF.dc.html")}</header>
<div style="flex: 1; padding: 16px 20px; display: flex; flex-direction: column; gap: 10px; overflow: hidden">
<div style="align-self: flex-end; max-width: 80%; border-radius: 16px 16px 4px 16px; background: {INK}; color: #FFFFFF; padding: 10px 14px">Was heißt „Scheidung“?</div>
<div style="max-width: 88%; border-radius: 16px 16px 16px 4px; background: {FOG}; padding: 12px 14px; font-size: 15px"><b>die Scheidung</b> · B1<br>divorce, separation<br><span style="font-size: 14px; color: {INK2}">Nach langen Überlegungen reichten sie die Scheidung ein.</span></div>
<div style="font-size: 13px; color: {MUTE}; margin-top: 6px">Häufige Fragen</div>{q("Wo übe ich Lesen Teil 3?")}{q("Wie funktioniert der Prüfungsmodus?")}{q("Wo sehe ich meine Fehler?")}</div>
<div style="display: flex; gap: 10px; padding: 12px 20px 20px; border-top: 1px solid {LINE}"><span style="flex: 1; min-height: 48px; border-radius: 14px; border: 1.5px solid {LINE}; display: flex; align-items: center; padding: 0 14px; color: {MUTE}">Wort oder Frage eingeben</span><a href="Hilfe-MF.dc.html" aria-label="Senden" style="width: 48px; height: 48px; border-radius: 14px; background: {INK}; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ico("chev",18)}</a></div>
</section></div>''')
for f,(t,w,h,b) in F.items(): open(f'{OUT}/{f}','w').write(mdoc(t,w,h,b))
c=json.load(open(f'{OUT}/canvas.json'))
y=19476; x=0
for f,(t,w,h,b) in F.items():
    c['boards'][f]={'x':x,'y':y,'w':w,'h':h,'title':t}; x+=w+80
    if f not in c['order']: c['order'].append(f)
c['notes']['row15']={'x':0,'y':y-300,'text':'Every Teil open, plan for today, 10 Wörter, module pages, Hilfe','kind':'title1','maxW':5200}
c['notes']['ux15']={'x':x,'y':y,'text':'Ideas taken from Viobean and Zertifly, in our own look\n\n• From Viobean: "Dein Plan für heute" with steps and one Start button; the exam-format grid (module × Teil) as the way into any Teil. Ours uses ink, highlighter yellow and dashed outlines instead of pastel module colours, and shows the score on the tile.\n\n• From Zertifly: the daily 10-word flow (card, details, short test) and module pages with Teil tabs and exercise cards. Ours: no illustrations, big serif set numbers, a yellow strategy strip per Teil.\n\n• Every Teil is open. The Lernpfad keeps a recommended order but locks nothing. A "Plus" lock badge exists for later premium content and is off today.\n\n• Hilfe: a floating help panel. No AI server: it answers app questions with links and looks words up in the app dictionary. Honest about that.','kind':'note','maxW':560}
json.dump(c,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
print('ok')
