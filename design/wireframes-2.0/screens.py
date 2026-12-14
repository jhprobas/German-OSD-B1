exec(open('/home/claude/wf/gen.py').read())
S={}
# ---------- HEUTE (B Today-first, recommended) mobile
hero=card(f'''<div style="display: flex; align-items: center; gap: 8px; color: {MUTE}; font-size: 13px">{ico("pruef",16)} Heute · 18 Min. · Stufe 2</div>
{t("Lesen Teil 2",22,700)}{t("Zeitungstexte · 6 Aufgaben a/b/c, danach 5 Min. Wörter",14,400,MUTE)}
{btn("Starten",True,True,"Ueben-Lesen-Mobil.dc.html",52)}''',20,10,FILL,False)
ready=''.join(f'<div style="display: grid; grid-template-columns: 80px minmax(0,1fr) 40px; align-items: center; gap: 10px"><span style="font-size: 14px">{m}</span>{bar(p,60)}<span style="font-size: 13px; color: {MUTE}; text-align: right">{p} %</span></div>' for m,p in [('Lesen',64),('Hören',48),('Schreiben',55),('Sprechen',40)])
S['Heute.dc.html']=phone('Heute (Richtung B)',f'''{t("Guten Morgen, Jahid",26,700)}
{hero}
{card(f'<div style="display: flex; justify-content: space-between; align-items: baseline">{t("Bereitschaft",16,600)}<span style="font-size: 12px; color: {MUTE}">Linie = 60 % bestanden</span></div>{ready}',16,12)}
{card(f'<div style="display: flex; align-items: center; gap: 12px"><div style="flex: 1">{t("24 Wörter fällig",16,600)}{t("ca. 5 Min. · 6 Tage am Stück",13,400,MUTE)}</div>{btn("Wiederholen",False,False,"Bibliothek.dc.html",44)}</div>',16)}''','heute',ptop(f'<span style="font-size: 14px; color: {MUTE}">Mo, 14. Dez.</span>',countdown()+avatar()))
# Heute A path-first mobile
tracks=''
for m,st,nxt in [('Lesen','Stufe 2 · Teil für Teil','Teil 4: Meinungen'),('Hören','Stufe 2 · Teil für Teil','Teil 3: Gespräch'),('Schreiben','Stufe 1 · Grundlagen','Formelle E-Mail'),('Sprechen','Stufe 1 · Grundlagen','Etwas planen')]:
    dots=''.join(f'<span style="width: 22px; height: 22px; border-radius: 999px; border: 1.5px solid {INK}; background: {INK if i< (2 if "2" in st else 1) else "#FFFFFF"}"></span>' + (f'<span style="flex: 1; height: 2px; background: {LINE}"></span>' if i<3 else '') for i in range(4))
    tracks+=card(f'<div style="display: flex; justify-content: space-between">{t(m,16,600)}<span style="font-size: 12px; color: {MUTE}">{st}</span></div><div style="display: flex; align-items: center; gap: 4px">{dots}</div><div style="display: flex; justify-content: space-between; align-items: center"><span style="font-size: 13px; color: {MUTE}">Weiter: {nxt}</span>{ico("chev",18)}</div>',14,10)
S['Heute-A-Pfad.dc.html']=phone('Heute (Richtung A: Pfad zuerst)',f'{t("Dein Weg",26,700)}{t("Jedes Modul hat 4 Stufen. Tippe auf das nächste Ziel.",14,400,MUTE)}{tracks}','heute',ptop(f'<span style="font-size: 14px; color: {MUTE}">Richtung A</span>',countdown()+avatar()),20,12)
# Heute C cockpit
panels=''.join(card(f'<div style="display: flex; justify-content: space-between; align-items: baseline">{t(m,16,600)}<span style="font-size: 20px; font-weight: 700">{p}</span></div>{bar(p,60)}<div style="font-size: 12px; color: {MUTE}">Schwach: {w}</div>{btn("Üben",False,True,None,40)}',14,8) for m,p,w in [('Lesen',64,'Teil 4'),('Hören',48,'Teil 3'),('Schreiben',55,'Aufgabe 3'),('Sprechen',40,'Teil 2')])
S['Heute-C-Cockpit.dc.html']=phone('Heute (Richtung C: Modul-Cockpit)',f'{t("Deine Module",26,700)}{t("Punkte von 100 · bestanden ab 60",14,400,MUTE)}<div style="display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 12px">{panels}</div>{card(t("Letzte Probeprüfung: Satz 3 · 58 / 100 · Auswertung ansehen",14,500),14,6,FILL,False)}','heute',ptop(f'<span style="font-size: 14px; color: {MUTE}">Richtung C</span>',countdown()+avatar()),20,12)
# Heute desktop (B)
readyD=''.join(f'<div style="display: grid; grid-template-columns: 100px minmax(0,1fr) 48px; align-items: center; gap: 12px"><span style="font-size: 15px">{m}</span>{bar(p,60,8)}<span style="font-size: 14px; color: {MUTE}; text-align: right">{p} %</span></div>' for m,p in [('Lesen',64),('Hören',48),('Schreiben',55),('Sprechen',40)])
strip=''.join(f'<div style="flex: 1; display: flex; flex-direction: column; gap: 6px"><span style="font-size: 14px; font-weight: 600">{m}</span><span style="font-size: 13px; color: {MUTE}">Stufe {s} von 4</span>{bar(s*25)}</div>' for m,s in [('Lesen',2),('Hören',2),('Schreiben',1),('Sprechen',1)])
S['Main.dc.html']=desktop('Heute (Desktop, Richtung B)',f'''<div style="display: flex; align-items: center; justify-content: space-between">{t("Guten Morgen, Jahid",34,700)}{countdown()}</div>
{card(f'<div style="display: flex; align-items: center; gap: 24px"><div style="width: 64px; height: 64px; border-radius: 16px; background: #FFFFFF; display: flex; align-items: center; justify-content: center">{ico("pruef",30)}</div><div style="flex: 1">{t("Heute · 18 Min. · Stufe 2",14,500,MUTE)}{t("Lesen Teil 2 · Zeitungstexte",26,700)}{t("6 Aufgaben a/b/c, danach 5 Min. Wörter",15,400,MUTE)}</div>{btn("Starten",True,False,"Ueben-Lesen-Desktop.dc.html",56)}</div>',28,10,FILL,False)}
<div style="display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 20px">
{card(f'<div style="display: flex; justify-content: space-between">{t("Bereitschaft",18,600)}<span style="font-size: 13px; color: {MUTE}">Linie = 60 % bestanden</span></div>{readyD}',24,16)}
{card(f'{t("24 Wörter fällig",18,600)}{t("ca. 5 Minuten · Wiederholung nach Plan",14,400,MUTE)}<div style="display: flex; align-items: center; gap: 8px; font-size: 14px">{ico("flame",18)} 6 Tage am Stück</div><div style="margin-top: auto">{btn("Wiederholen",False,False,"Bibliothek.dc.html")}</div>',24,12)}
</div>
{card(f'<div style="display: flex; justify-content: space-between; align-items: center">{t("Dein Weg",18,600)}<a href="Lernpfad-Desktop.dc.html" style="font-size: 14px; font-weight: 600">Lernpfad öffnen</a></div><div style="display: flex; gap: 24px">{strip}</div>',24,16)}
<div style="display: flex; align-items: center; justify-content: space-between; padding: 4px 4px; font-size: 14px; color: {MUTE}"><span>Letzte Probeprüfung: Satz 3 · Lesen 58 / 100</span><a href="Ergebnis.dc.html" style="font-weight: 600; color: {INK}">Auswertung ansehen</a></div>''','heute')
# ---------- ONBOARDING (German with a small English line under each text)
def en(s,size=13,extra=''):
    return f'<div lang="en" style="font-size: {size}px; font-weight: 400; color: {MUTE}; line-height: 1.35; margin-top: 2px{extra}">{s}</div>'
def bi(de,e):
    return f'<span style="display: flex; flex-direction: column; align-items: center; line-height: 1.2">{de}<span lang="en" style="font-size: 12px; font-weight: 400; opacity: .8">{e}</span></span>'
def bil(de,e):
    return f'<span style="display: flex; flex-direction: column; line-height: 1.25">{de}<span lang="en" style="font-size: 12px; font-weight: 400; color: {MUTE}">{e}</span></span>'
S['Onboarding-1.dc.html']=phone('Onboarding: Willkommen',f'''<div style="flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 16px">
{ph("Illustration (Lernpfad)",200)}
<div>{t("Bestehe das ÖSD B1, Schritt für Schritt",28,700)}{en("Pass the ÖSD B1, step by step",15)}</div>
<div>{t("Jeden Tag eine kurze Einheit. Die App sagt dir, was als Nächstes kommt.",16,400,MUTE)}{en("A short session every day. The app tells you what comes next.")}</div></div>
{btn(bi("Los geht’s","Let’s start"),True,True,"Onboarding-2.dc.html",56)}
<a href="Heute.dc.html" style="display: flex; flex-direction: column; align-items: center; min-height: 44px; justify-content: center; font-size: 14px; color: {MUTE}; padding: 4px">Ich habe schon ein Konto · Anmelden<span lang="en" style="font-size: 12px">I already have an account · Sign in</span></a>''')
opts=''.join(f'<button style="min-height: 60px; border-radius: 14px; border: 1.5px solid {INK if on else LINE}; background: {FILL if on else "#FFFFFF"}; font: inherit; font-size: 16px; font-weight: {600 if on else 500}; text-align: left; padding: 6px 18px; display: flex; align-items: center; justify-content: space-between">{bil(l,e)}{ico("check",18) if on else ""}</button>' for l,e,on in [('15 Minuten am Tag','15 minutes a day',False),('30 Minuten am Tag','30 minutes a day',True),('45 Minuten am Tag','45 minutes a day',False)])
S['Onboarding-2.dc.html']=phone('Onboarding: Zeit und Termin',f'''<div style="display: flex; gap: 6px">{"".join(f'<span style="flex: 1; height: 4px; border-radius: 999px; background: {INK if i<2 else FILL2}"></span>' for i in range(4))}</div>
<div style="font-size: 13px; color: {MUTE}">Schritt 2 von 4 · <span lang="en">Step 2 of 4</span></div>
<div>{t("Wie viel Zeit hast du pro Tag?",24,700)}{en("How much time do you have each day?",14)}</div>
<div style="display: flex; flex-direction: column; gap: 10px">{opts}</div>
<div style="margin-top: 4px">{t("Prüfungstermin",16,600)}{en("Exam date")}</div>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; color: {MUTE}"><span>Datum · <span lang="en">Date</span></span><input value="15.01.2027" style="min-height: 48px; border-radius: 12px; border: 1px solid {LINE}; padding: 0 14px; font: inherit; font-size: 16px; color: {INK}"></label>
<div style="display: flex; gap: 8px; flex-wrap: wrap">{chip("Jupiter GSD, Dhaka",True)}{chip("Noch nicht gebucht · <span lang='en'>Not booked yet</span>")}</div>
<div style="margin-top: auto; display: flex; gap: 10px">{btn(bi("Zurück","Back"),False,False,"Onboarding-1.dc.html",56)}<div style="flex: 1">{btn(bi("Weiter","Next"),True,True,"Onboarding-3.dc.html",56)}</div></div>''')
res=''.join(f'<div style="display: flex; align-items: center; gap: 12px; padding: 10px 0; border-top: 1px solid {LINE}"><span style="flex: 1; font-size: 16px; font-weight: 500">{bil(m,e)}</span><span style="font-size: 14px; color: {MUTE}; text-align: right">{bil(f"Start: Stufe {s}",f"Start: level {s}")}</span></div>' for m,e,s in [('Lesen','Reading',2),('Hören','Listening',2),('Schreiben','Writing',1),('Sprechen','Speaking',1)])
S['Onboarding-3.dc.html']=phone('Onboarding: Einstufung',f'''<div style="display: flex; gap: 6px">{"".join(f'<span style="flex: 1; height: 4px; border-radius: 999px; background: {INK if i<4 else FILL2}"></span>' for i in range(4))}</div>
<div style="font-size: 13px; color: {MUTE}">Schritt 4 von 4 · Einstufung · <span lang="en">Step 4 of 4 · Placement</span></div>
<div>{t("Wo fängst du an?",24,700)}{en("Where do you start?",14)}</div>
{card(f'<div>{t("Kurzer Check · 12 Minuten",17,600)}{en("Quick check · 12 minutes")}</div><div>{t("6 Lese- und 6 Höraufgaben, ein kurzer Text, eine Antwort laut sprechen. Danach weiß die App, wo du in jedem Modul startest.",14,400,MUTE)}{en("6 reading and 6 listening tasks, one short text, one spoken answer. Then the app knows where you start in each module.",12)}</div>{btn(bi("Check starten","Start the check"),True,True,None,52)}',18,10,FILL,False)}
<div>{t("Ergebnis (Beispiel)",14,600,MUTE)}{en("Result (example)",12)}</div>
<div>{res}</div>
<a href="Heute.dc.html" style="margin-top: auto; display: flex; flex-direction: column; align-items: center; text-align: center; font-size: 15px; font-weight: 600; padding: 8px 12px; min-height: 52px; justify-content: center; box-sizing: border-box; border-radius: 12px; border: 1.5px solid {INK}">Überspringen, bei Stufe 1 starten<span lang="en" style="font-size: 12px; font-weight: 400; color: {MUTE}">Skip, start at level 1</span></a>''')
# ---------- LERNPFAD
def node(title,sub,state):
    bg={'done':INK,'now':'#FFFFFF','lock':FILL}[state];fg={'done':'#FFFFFF','now':INK,'lock':MUTE}[state]
    ic={'done':ico('check',16),'now':ico('play',14),'lock':ico('lock',14)}[state]
    bord=f'2px solid {INK}' if state!='lock' else f'1px solid {LINE}'
    return f'<div style="display: flex; gap: 14px; align-items: flex-start"><div style="display: flex; flex-direction: column; align-items: center"><span style="width: 32px; height: 32px; border-radius: 999px; background: {bg}; color: {fg}; border: {bord}; display: flex; align-items: center; justify-content: center; box-sizing: border-box">{ic}</span></div><div style="flex: 1; padding-top: 4px; padding-bottom: 14px; border-bottom: 1px solid {LINE}"><div style="font-size: 15px; font-weight: {700 if state=="now" else 500}; color: {INK if state!="lock" else MUTE}">{title}</div><div style="font-size: 13px; color: {MUTE}">{sub}</div></div></div>'
units=node('Stufe 1 · Grundlagen','5 Einheiten · fertig','done')+node('Teil 1 · Blog, Richtig/Falsch','2 echte Aufgaben ≥ 60 % · fertig','done')+node('Teil 2 · Zeitungstexte','Jetzt: Strategie, geführte Aufgabe, echte Aufgabe','now')+node('Teil 3 · Anzeigen zuordnen','Noch gesperrt','lock')+node('Teil 4 · Meinungen Ja/Nein','Noch gesperrt','lock')
mtabs=''.join(f'<span style="padding: 10px 0; font-size: 15px; font-weight: {600 if i==0 else 500}; color: {INK if i==0 else MUTE}; border-bottom: 2px solid {INK if i==0 else "transparent"}">{m}</span>' for i,m in enumerate(['Lesen','Hören','Schreiben','Sprechen']))
stufen=''.join(f'<span style="flex: 1; text-align: center; padding: 8px 0; border-radius: 10px; font-size: 12px; font-weight: 600; background: {INK if i==1 else FILL}; color: {"#FFFFFF" if i==1 else INK}">{s}</span>' for i,s in enumerate(['1 Grundl.','2 Teil für Teil','3 Unter Zeit','4 Generalprobe']))
S['Lernpfad.dc.html']=phone('Lernpfad (Mobil)',f'''{t("Lernpfad",26,700)}
<div style="display: flex; gap: 20px; border-bottom: 1px solid {LINE}">{mtabs}</div>
<div style="display: flex; gap: 6px">{stufen}</div>
{t("Stufe 2 · Teil für Teil",17,600)}{t("2 von 5 Teilen geschafft",13,400,MUTE)}{bar(40)}
<div style="display: flex; flex-direction: column; gap: 14px">{units}</div>''','pfad',ptop('',countdown()+avatar()),20,12)
colsD=''
for m,s,nx in [('Lesen',2,'Teil 2 · Zeitungstexte'),('Hören',2,'Teil 3 · Gespräch'),('Schreiben',1,'Formelle E-Mail'),('Sprechen',1,'Etwas planen')]:
    st=''.join(f'<div style="display: flex; align-items: center; gap: 10px; padding: 10px 12px; border-radius: 10px; background: {INK if i+1==s else (FILL if i+1<s else "#FFFFFF")}; color: {"#FFFFFF" if i+1==s else (INK if i+1<s else MUTE)}; border: 1px solid {INK if i+1==s else LINE}; font-size: 14px; font-weight: {600 if i+1==s else 500}">{ico("check",16) if i+1<s else (ico("play",14) if i+1==s else ico("lock",14))}Stufe {i+1}</div>' for i in range(4))
    colsD+=card(f'{t(m,18,700)}<div style="display: flex; flex-direction: column; gap: 8px">{st}</div><div style="font-size: 13px; color: {MUTE}">Als Nächstes</div>{t(nx,15,600)}{btn("Weiter",True,True,"Ueben-Lesen-Desktop.dc.html",44)}',18,12)
S['Lernpfad-Desktop.dc.html']=desktop('Lernpfad (Desktop)',f'''<div style="display: flex; align-items: center; justify-content: space-between">{t("Lernpfad",34,700)}{countdown()}</div>
{t("Jedes Modul geht seinen eigenen Weg: Grundlagen, Teil für Teil, unter Zeit, Generalprobe. Die nächste Stufe öffnet sich, wenn du 60 % schaffst.",15,400,MUTE," ; max-width: 680px")}
<div style="display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 16px">{colsD}</div>
{card(f'<div style="display: flex; justify-content: space-between; align-items: center"><div>{t("Fehlerheft",17,600)}{t("12 Aufgaben, die du falsch hattest. Wiederhole sie, bis sie sitzen.",14,400,MUTE)}</div>{btn("Fehler üben",False)}</div>',20,8)}''','pfad')
# ---------- FOCUS PRACTICE
passage=''.join(f'<p style="margin: 0 0 14px; font-size: 18px; line-height: 1.6">{p}</p>' for p in ['Immer mehr Menschen in Wien fahren mit dem Rad zur Arbeit. Die Stadt hat im letzten Jahr 30 Kilometer neue Radwege gebaut.',f'<mark style="background: {HL}; color: {INK}">Viele Pendler sagen, dass sie so schneller sind als mit dem Bus.</mark> Andere finden die Straßen im Winter zu gefährlich.','Die Stadt plant deshalb, die Radwege im Winter besser zu räumen. Ab Januar gibt es außerdem mehr Abstellplätze an den Bahnhöfen.'])
qopts=''.join(f'<label style="display: flex; align-items: center; gap: 12px; min-height: 56px; padding: 0 16px; border-radius: 12px; border: 1.5px solid {INK if i==1 else LINE}; background: {FILL if i==1 else "#FFFFFF"}; font-size: 16px"><input type="radio" name="q9" {"checked" if i==1 else ""} style="width: 20px; height: 20px; accent-color: {INK}">{l}</label>' for i,l in enumerate(['a) weil Busse im Winter nicht fahren.','b) weil sie schneller ans Ziel kommen.','c) weil die Stadt es so verlangt.']))
dots=''.join(f'<span style="width: 28px; height: 28px; border-radius: 999px; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; border: 1px solid {INK if n<=9 else LINE}; background: {INK if n<9 else ("#FFFFFF")}; color: {"#FFFFFF" if n<9 else INK}">{n}</span>' for n in range(7,13))
fb=focusbar(iconbtn('close','Beenden, Fortschritt wird gespeichert','Heute.dc.html'),f'<div style="font-size: 15px; font-weight: 600">Lesen · Teil 2 · Zeitungstexte</div><div style="font-size: 12px; color: {MUTE}">Übung · Frage 3 von 6</div>',f'<span style="display: flex; align-items: center; gap: 6px; font-size: 15px; font-weight: 600">{ico("clock",16)} 07:42</span>{iconbtn("pen","Markieren")}')
S['Ueben-Lesen-Desktop.dc.html']=doc('Üben: Lesen Teil 2 (Desktop)',1440,900,f'''{fb}
<div style="flex: 1; min-height: 0; display: grid; grid-template-columns: 55fr 45fr">
<section style="padding: 40px 56px; border-right: 1px solid {LINE}; overflow: hidden"><div style="max-width: 640px">{t("Wien: Mit dem Rad durch den Winter?",26,700)}{t("Der Standard · 12. Dezember",13,400,MUTE," ; margin: 6px 0 22px")}{passage}</div></section>
<section style="padding: 40px 48px; display: flex; flex-direction: column; gap: 18px; background: #FAFAFA">
<div style="display: flex; gap: 8px">{dots}</div>
{t("9. Viele Pendler fahren mit dem Rad, …",20,600)}
<div style="display: flex; flex-direction: column; gap: 10px">{qopts}</div>
{card(f'<div style="display: flex; align-items: center; gap: 8px; font-weight: 600">{ico("check",18)} Richtig</div>{t("Beleg im Text ist gelb markiert. Im Text zeigen",14,400,MUTE)}',14,6,'#FFFFFF')}
<div style="margin-top: auto; display: flex; justify-content: space-between">{btn("Zurück")}{btn("Weiter",True)}</div>
</section></div>''')
seg=f'<div role="tablist" style="display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); background: {FILL}; border-radius: 12px; padding: 4px; margin: 12px 16px 0">'
fbm=lambda: focusbar(iconbtn('close','Beenden','Heute.dc.html'),f'<div style="font-size: 15px; font-weight: 600">Teil 2 · 3/6</div>',f'<span style="display: flex; align-items: center; gap: 6px; font-size: 15px; font-weight: 600">{ico("clock",16)} 07:42</span>')
segT=seg+f'<button role="tab" aria-selected="true" style="min-height: 40px; border: none; border-radius: 9px; background: #FFFFFF; font: inherit; font-weight: 600">Text</button><a href="Ueben-Lesen-Mobil-Fragen.dc.html" role="tab" style="min-height: 40px; border-radius: 9px; display: flex; align-items: center; justify-content: center; font-weight: 500; color: {MUTE}">Fragen</a></div>'
segF=seg+f'<a href="Ueben-Lesen-Mobil.dc.html" role="tab" style="min-height: 40px; border-radius: 9px; display: flex; align-items: center; justify-content: center; font-weight: 500; color: {MUTE}">Text</a><button role="tab" aria-selected="true" style="min-height: 40px; border: none; border-radius: 9px; background: #FFFFFF; font: inherit; font-weight: 600">Fragen</button></div>'
S['Ueben-Lesen-Mobil.dc.html']=doc('Üben: Lesen Teil 2 (Mobil, Text)',390,844,f'''{fbm()}{segT}
<main style="flex: 1; min-height: 0; overflow: hidden; padding: 18px 20px">{t("Wien: Mit dem Rad durch den Winter?",22,700)}{t("Der Standard · 12. Dezember",13,400,MUTE," ; margin: 4px 0 16px")}{passage}</main>
<div style="padding: 12px 16px 24px; border-top: 1px solid {LINE}; display: flex; gap: 10px; align-items: center"><span style="flex: 1; font-size: 13px; color: {MUTE}">Lange drücken zum Markieren</span>{btn("Zu den Fragen",True,False,"Ueben-Lesen-Mobil-Fragen.dc.html",48)}</div>''')
S['Ueben-Lesen-Mobil-Fragen.dc.html']=doc('Üben: Lesen Teil 2 (Mobil, Fragen)',390,844,f'''{fbm()}{segF}
<main style="flex: 1; min-height: 0; padding: 20px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; gap: 6px">{dots}</div>
{t("9. Viele Pendler fahren mit dem Rad, …",20,600)}
<div style="display: flex; flex-direction: column; gap: 10px">{qopts}</div>
{card(f'<div style="display: flex; align-items: center; gap: 8px; font-weight: 600">{ico("check",18)} Richtig</div><a href="Ueben-Lesen-Mobil.dc.html" style="font-size: 14px; color: {MUTE}; text-decoration: underline">Im Text zeigen</a>',14,6,FILL,False)}
</main>
<div style="padding: 12px 16px 24px; border-top: 1px solid {LINE}; display: flex; gap: 10px">{btn("Zurück",False,False,None,52)}<div style="flex: 1">{btn("Weiter",True,True,None,52)}</div></div>''')
# Hören pre-check
checks=''.join(f'<div style="display: flex; gap: 12px; align-items: flex-start; padding: 14px 0; border-top: 1px solid {LINE}"><span style="width: 28px; height: 28px; border-radius: 999px; background: {FILL}; display: flex; align-items: center; justify-content: center; flex: none">{ico(i,16)}</span><div>{t(a,15,600)}{t(b,13,400,MUTE)}</div></div>' for i,a,b in [('head','Kopfhörer aufsetzen','Am besten mit Kabel'),('speaker','Lautstärke testen','Du hörst einen kurzen Satz'),('play','Wie in der Prüfung','Teil 1 und 4 zweimal, Teil 2 und 3 einmal. Kein Zurückspulen.'),('clock','Ca. 40 Minuten','Antworten werden laufend gespeichert')])
S['Hoeren-Start.dc.html']=doc('Prüfung: Hören starten',390,844,f'''{focusbar(iconbtn('back','Zurück','Pruefungen.dc.html'),f'<div style="font-size: 15px; font-weight: 600">Satz 3 · Hören</div>','')}
<main style="flex: 1; padding: 20px; display: flex; flex-direction: column; gap: 12px">{t("Bereit für Hören?",26,700)}{t("Prüfungsmodus: 30 Aufgaben, 4 Teile",15,400,MUTE)}
<div>{checks}</div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px">{btn("Ton testen",False,True,None,48)}{btn("Prüfung starten",True,True,None,52)}</div></main>''')
# Ergebnis
parts=''.join(f'<div style="display: grid; grid-template-columns: minmax(0,1fr) 60px 120px; align-items: center; gap: 12px; padding: 10px 0; border-top: 1px solid {LINE}"><span style="font-size: 15px">Teil {n}</span><span style="font-size: 15px; font-weight: 600">{c}/{m}</span>{bar(round(c/m*100))}</div>' for n,c,m in [(1,5,6),(2,4,6),(3,4,7),(4,3,7),(5,3,4)])
S['Ergebnis.dc.html']=phone('Ergebnis Lesen',f'''{t("Lesen · Satz 3",15,500,MUTE)}
<div style="display: flex; align-items: baseline; gap: 10px"><span style="font-size: 56px; font-weight: 700; line-height: 1">63</span><span style="font-size: 18px; color: {MUTE}">/ 100 Punkte</span></div>
{bar(63,60,10)}
{t("Bestanden. 3 Punkte über der Linie.",16,600)}
<div>{parts}</div>
{card(f'{t("Am meisten verloren: Teil 4",16,600)}{t("4 Fehler sind im Fehlerheft. Ein kurzes Training dazu liegt bereit.",14,400,MUTE)}<div style="display: flex; gap: 10px">{btn("Fehler ansehen")}{btn("Teil 4 üben",True)}</div>',16,10,FILL,False)}''','pruef',ptop(iconbtn('close','Schließen','Pruefungen.dc.html'),''))
# Prüfungen
sets=''.join(f'<a href="Hoeren-Start.dc.html" style="display: flex; align-items: center; gap: 14px; padding: 14px 0; border-top: 1px solid {LINE}"><span style="width: 40px; height: 40px; border-radius: 10px; background: {FILL}; display: flex; align-items: center; justify-content: center; font-weight: 700">{n}</span><span style="flex: 1"><span style="display: block; font-size: 15px; font-weight: 600">{name}</span><span style="display: block; font-size: 13px; color: {MUTE}">{st}</span></span>{ico("chev",18)}</a>' for n,name,st in [(1,'Offizieller Modellsatz','Lesen 72 · Hören 61'),(2,'Neu in der Stadt','Lesen 58 · Hören offen'),(3,'Arbeit und Praktikum','Noch offen'),(4,'Gesundheit','Noch offen'),(5,'Wohnen','Noch offen')])
S['Pruefungen.dc.html']=phone('Prüfungen',f'''{t("Prüfungen",26,700)}
{card(f'{t("Generalprobe",17,600)}{t("Ganze Prüfung wie am 15. Januar: Lesen, Hören, Schreiben, Sprechen · ca. 3 Std.",14,400,MUTE)}{btn("Probeprüfung starten",True,True,None,48)}',18,10,FILL,False)}
<div style="display: flex; gap: 8px">{chip("Alle Sätze",True)}{chip("Offen")}{chip("Unter 60")}</div>
<div>{sets}</div>''','pruef',ptop('',countdown()+avatar()),20,12)
# Bibliothek
lv=''.join(card(f'{t(l,22,700)}{t(s,12,400,MUTE)}{bar(p)}',12,6) for l,s,p in [('A1','54 Lektionen',100),('A2','60 Lektionen',35),('B1','72 Lektionen',4)])
libs=''.join(f'<a href="#" style="display: flex; align-items: center; gap: 14px; padding: 14px 0; border-top: 1px solid {LINE}"><span style="flex: 1"><span style="display: block; font-size: 15px; font-weight: 600">{a}</span><span style="display: block; font-size: 13px; color: {MUTE}">{b}</span></span>{ico("chev",18)}</a>' for a,b in [('Karteikarten','24 fällig · ca. 5 Min.'),('Redemittel','Sätze für Sprechen und Schreiben'),('Wendungen','743 feste Ausdrücke'),('Grammatik','Kurze Erklärungen mit Beispielen')])
S['Bibliothek.dc.html']=phone('Bibliothek',f'''{t("Bibliothek",26,700)}
<label style="display: flex; align-items: center; gap: 10px; min-height: 48px; padding: 0 14px; border-radius: 12px; background: {FILL}; color: {MUTE}">{ico("search",18)}<input placeholder="Wort suchen, Deutsch oder Englisch" style="flex: 1; border: none; background: transparent; font: inherit; font-size: 15px"></label>
{t("Wortschatz",17,600)}
<div style="display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 10px">{lv}</div>
<div>{libs}</div>''','bib',ptop('',countdown()+avatar()),20,14)
# Profil
rows=''.join(f'<div style="display: flex; align-items: center; gap: 12px; padding: 14px 0; border-top: 1px solid {LINE}"><div style="flex: 1">{t(a,15,600)}{t(b,13,400,MUTE)}</div>{c}</div>' for a,b,c in [('Prüfung','15.–25. Jan. 2027 · Jupiter GSD, Dhaka',ico('chev',18)),('Zeit pro Tag','30 Minuten',ico('chev',18)),('Stimme','Männlich · Tempo 0,95',ico('chev',18)),('Englisch unter Texten','An',f'<span style="width: 46px; height: 28px; border-radius: 999px; background: {INK}"></span>'),('Dunkles Design','Aus',f'<span style="width: 46px; height: 28px; border-radius: 999px; background: {FILL2}"></span>'),('Konto','Fortschritt auf allen Geräten',ico('chev',18))])
S['Profil.dc.html']=phone('Profil und Einstellungen',f'''<div style="display: flex; align-items: center; gap: 14px"><span style="width: 56px; height: 56px; border-radius: 999px; background: {FILL2}; display: flex; align-items: center; justify-content: center">{ico("user",26)}</span><div>{t("Jahid",22,700)}{t("33 Tage bis zur Prüfung",14,400,MUTE)}</div></div>
<div>{rows}</div>
<button style="margin-top: auto; min-height: 48px; border-radius: 12px; border: 1px solid {LINE}; background: #FFFFFF; font: inherit; font-weight: 600">Abmelden</button>''',None,ptop(iconbtn('back','Zurück','Heute.dc.html'),''))
for k,v in S.items(): open(os.path.join(OUT,k),'w',encoding='utf-8').write(v)
print(len(S),[ (k,len(v)) for k,v in S.items()])
