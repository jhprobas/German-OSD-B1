import json,re
exec(open('/home/claude/wf/midfi5.py').read().split('\nF={}\n')[0])
F={}

def qo(t,state):
    st={"ok":f"border: 1.5px solid {OK}; background: #E8F5EC","":f"border: 1.5px solid {LINE}"}[state]
    return f'<a href="Strategie-MF.dc.html" style="min-height: 52px; border-radius: 14px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; {st}">{t}{ico("check",18) if state=="ok" else ""}</a>'
def sect(t,sub,href=None): return ''
# --- Generalprobe
def gstep(n,t,sub,state,res,href):
    bg={'done':INK,'next':MK,'todo':FOG}[state]; fg='#FFFFFF' if state=='done' else INK
    badge=ico('check',18) if state=='done' else n
    btn='Nochmal' if state=='done' else 'Öffnen'
    return f'<div style="display: flex; align-items: center; gap: 12px; border: 1px solid {LINE}; border-radius: 16px; padding: 12px"><span style="width: 40px; height: 40px; flex: none; border-radius: 10px; background: {bg}; color: {fg}; display: flex; align-items: center; justify-content: center; font-family: {SERIF}; font-size: 20px; font-weight: 600">{badge}</span><span style="flex: 1; min-width: 0"><b style="display: block; font-size: 17px">{t}</b><span style="font-size: 13px; color: {MUTE}">{sub}{" · "+res if res else ""}</span></span><a href="{href}" style="min-height: 44px; min-width: 64px; display: inline-flex; align-items: center; justify-content: center; padding: 0 14px; border: 1.5px solid {INK}; border-radius: 12px; font-size: 14px; font-weight: 600">{btn}</a></div>'
F['Generalprobe-MF.dc.html']=('Generalprobe',390,844,f'''<main style="flex: 1; min-height: 0; padding: 16px 20px 0; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<a href="Pruefungen-MF.dc.html" style="display: inline-flex; align-items: center; gap: 6px; min-height: 44px; font-size: 14px; font-weight: 600; color: {INK2}">{ico("back",16)} Prüfungen</a>
<div><h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 34px; line-height: 1.05">Generalprobe</h1><div style="font-size: 14px; color: {MUTE}; margin-top: 4px">Offizieller Modellsatz in der Reihenfolge der echten Prüfung.{en("Official model set in the order of the real exam.",12)}</div></div>
{gstep("1","Lesen","65 Min. · 5 Teile","done","24 Punkte… 73 Punkte","Hoeren-Start-MF.dc.html").replace("24 Punkte… ","")}
{gstep("2","Hören","ca. 40 Min. · Originalton","done","67 Punkte","Hoeren-Start-MF.dc.html")}
{gstep("3","Schreiben","60 Min. · 3 Texte","next","1/3 Texte","Schreiben-Schreiben-MF.dc.html")}
{gstep("4","Sprechen","ca. 15 Min. · mit Partner","todo","","Sprechen-Plan-MF.dc.html")}
<section style="border-radius: 16px; background: {FOG}; padding: 14px"><div style="font-size: 15px; font-weight: 600">Dein Ergebnis</div><div style="display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 8px"><div><div style="font-size: 13px; color: {MUTE}">Lesen</div><div style="font-family: {SERIF}; font-size: 38px; font-weight: 600; line-height: 1">73</div>{bar(73,60,6)}</div><div><div style="font-size: 13px; color: {MUTE}">Hören</div><div style="font-family: {SERIF}; font-size: 38px; font-weight: 600; line-height: 1">67</div>{bar(67,60,6)}</div></div><p style="margin: 10px 0 0; font-size: 14px">Beide Module liegen über der Linie.{en("Both modules are above the line.",12)}</p></section></main>
<div style="padding: 12px 16px 16px; border-top: 1px solid {LINE}">{pbtn("Weiter mit Schreiben","Schreiben-Schreiben-MF.dc.html",54)}</div>''')
# --- Strategy card
F['Strategie-MF.dc.html']=('Strategiekarte Lesen Teil 2',390,844,f'''{top("Strategie · Lesen Teil 2","Karte 2 von 4","Lernpfad-Mobil-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 16px 20px 16px; display: flex; flex-direction: column; gap: 14px; overflow: hidden">
<div>{bar(50,None,6)}</div>
<h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 30px; line-height: 1.1">Zuerst die Fragen lesen</h1>
<p style="margin: 0; font-size: 17px; line-height: 1.5">Lies die Aufgaben vor dem Text. Unterstreiche die Schlüsselwörter. Dann suchst du im Text nur noch diese Stellen.{en("Read the questions before the text. Underline the key words. Then look only for those places in the text.",13)}</p>
<div style="border-radius: 16px; background: {FOG}; padding: 14px"><div style="font-size: 13px; color: {MUTE}">Beispiel</div><p style="margin: 4px 0 0; font-size: 16px; line-height: 1.5">Frage: Wann öffnet das Café am <span style="background: {MK}; padding: 0 3px">Wochenende</span>?<br>Im Text suchst du: Samstag, Sonntag, Uhr.</p></div>
<div style="border-radius: 16px; border: 1px solid {LINE}; padding: 14px"><div style="font-size: 15px; font-weight: 600">Kurz testen</div><div style="display: flex; flex-direction: column; gap: 8px; margin-top: 8px">{qo("Fragen zuerst lesen","ok")}{qo("Den ganzen Text zweimal lesen","")}</div></div>
<div style="margin-top: auto; display: flex; gap: 10px"><a href="Strategie-MF.dc.html" style="min-height: 54px; min-width: 54px; border-radius: 16px; border: 1.5px solid {LINE}; display: flex; align-items: center; justify-content: center" aria-label="Zurück">{ico("back",20)}</a><div style="flex: 1">{pbtn("Weiter","Strategie-MF.dc.html",54)}</div></div></main>''')
# --- Karteikarten
def rate(t,sub,solid=False):
    st=f'background: {INK}; color: #FFFFFF; border: 1.5px solid {INK}' if solid else f'border: 1.5px solid {INK}'
    return f'<a href="Karteikarten-MF.dc.html" style="flex: 1; min-height: 56px; border-radius: 14px; {st}; display: flex; flex-direction: column; align-items: center; justify-content: center; font-size: 15px; font-weight: 600">{t}<span style="font-size: 12px; font-weight: 400; opacity: .85">{sub}</span></a>'
F['Karteikarten-MF.dc.html']=('Karteikarten',390,844,f'''{top("Karteikarten","Karte 7 von 24 fällig","Bibliothek-MF.dc.html")}
<main style="flex: 1; min-height: 0; padding: 16px 20px 16px; display: flex; flex-direction: column; gap: 14px; overflow: hidden">
{bar(29,None,6)}
<section style="flex: 1; border-radius: 20px; border: 1.5px solid {LINE}; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 8px; padding: 20px"><div style="font-size: 13px; color: {MUTE}">der Termin · Nomen</div><div style="font-family: {SERIF}; font-size: 44px; font-weight: 600; line-height: 1.1">verschieben</div><a href="Karteikarten-MF.dc.html" style="min-height: 44px; display: inline-flex; align-items: center; gap: 8px; padding: 0 16px; border-radius: 999px; border: 1px solid {LINE}; font-size: 14px; font-weight: 600">{ico("speaker",16)} Anhören</a><div style="border-top: 1px solid {LINE}; width: 100%; margin-top: 12px; padding-top: 12px"><div lang="en" style="font-size: 18px">to postpone, to move</div><div style="font-size: 15px; color: {INK2}; margin-top: 6px">Wir müssen den Termin auf Montag verschieben.</div></div></section>
<div style="display: flex; gap: 10px">{rate("Nochmal","in 1 Min.")}{rate("Schwer","morgen")}{rate("Gewusst","in 3 Tagen",True)}</div></main>''')
# --- states
def state(t,h,p,btn,href,ic):
    return f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 10px; padding: 0 12px"><span style="width: 64px; height: 64px; border-radius: 999px; background: {FOG}; display: flex; align-items: center; justify-content: center">{ico(ic,28)}</span><h2 style="margin: 0; font-family: {SERIF}; font-size: 24px; font-weight: 600">{h}</h2><p style="margin: 0; font-size: 15px; line-height: 1.45; color: {INK2}">{p}</p><div style="width: 100%; margin-top: 8px">{pbtn(btn,href,52)}</div></div>'
F['Zustaende-MF.dc.html']=('Leer, Fehler, Laden',390,844,f'''<main style="flex: 1; min-height: 0; padding: 20px; display: flex; flex-direction: column; gap: 12px; justify-content: space-between">
<section aria-label="Leer">{state("","Noch nichts geübt","Starte mit Teil 1. Danach siehst du hier deine Punkte.","Mit Teil 1 beginnen","Ueben-Lesen-Mobil-MF.dc.html","pruef")}</section>
<section aria-label="Fehler">{state("","Kein Ton","Dein Gerät spielt gerade nichts ab. Prüfe Lautstärke und Stumm-Schalter, dann teste den Ton noch einmal. Dein Fortschritt ist gespeichert.","Ton testen","Hoeren-Start-MF.dc.html","speaker")}</section>
<section aria-label="Laden"><div style="display: flex; flex-direction: column; gap: 10px">{"".join(f'<div style="height: {h}px; border-radius: 14px; background: {FOG}"></div>' for h in (24,48,48))}<div style="font-size: 13px; color: {MUTE}; text-align: center">Aufgaben werden geladen …{en("Loading tasks …",12)}</div></div></section></main>''')
# --- dark: derive from Heute-B-Mobil-MF
src=open(f'{OUT}/Heute-B-Mobil-MF.dc.html').read()
m={'#FFFFFF':'#161615','#F4F4F2':'#242422','#E6E6E6':'#3A3A37','#0D0D0D':'#F2F2EE','#1A1A1A':'#F2F2EE','#3D3D3A':'#CFCFC8','#3D3D3B':'#CFCFC8','#6B6B68':'#A3A39C'}
dark=src
for a,b in m.items(): dark=dark.replace(a,b).replace(a.lower(),b)
dark=re.sub(r'(style="[^"]*background: (?:#FFF3B0|#fff3b0)[^"]*?)(")',lambda m:m.group(1)+'; color: #0D0D0D'+m.group(2),dark)
open(f'{OUT}/Heute-Dunkel-MF.dc.html','w').write(dark.replace('Heute B · Mobil','Heute · Dunkel'))
for f,(t,w,h,b) in F.items(): open(f'{OUT}/{f}','w').write(mdoc(t,w,h,b))
c=json.load(open(f'{OUT}/canvas.json'))
y=15576
names=[('Generalprobe-MF.dc.html','Generalprobe'),('Strategie-MF.dc.html','Strategiekarte'),('Karteikarten-MF.dc.html','Karteikarten'),('Zustaende-MF.dc.html','Leer, Fehler, Laden'),('Heute-Dunkel-MF.dc.html','Heute · Dunkles Design')]
for i,(f,t) in enumerate(names):
    c['boards'][f]={'x':i*470,'y':y,'w':390,'h':844,'title':t}
    if f not in c['order']: c['order'].append(f)
c['notes']['row12']={'x':0,'y':y-300,'text':'Generalprobe, Strategie, Karteikarten, Zustände, Dunkel · mittlere Detailstufe','kind':'title1','maxW':2350}
c['notes']['ux12']={'x':2350,'y':y,'text':'Mid-fidelity notes\n\n• Generalprobe: the four exam parts as one ordered list; the next step is yellow, finished ones are dark with a check (Zeigarnik, goal-gradient). The result needs only Lesen and Hören, because only these have ÖSD points.\n\n• Strategiekarte: one idea per card, one example, one quick test (chunking). Progress bar on top.\n\n• Karteikarten: three honest ratings that say when the card comes back (Doherty, trust).\n\n• States: empty says what to do, error says what happened, what to check and that progress is safe, loading keeps the layout still (no jumping).\n\n• Dark mode: same layout, colours swapped from tokens; the pass-line and yellow keep their meaning.','w':380,'size':'m'}
json.dump(c,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
print('ok')
