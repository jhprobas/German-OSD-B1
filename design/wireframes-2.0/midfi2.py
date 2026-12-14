import json,re
src=open('/home/claude/wf/midfi.py').read()
src=src[:src.index('# MOBILE')]
exec(src)
OUT='/home/claude/wf/project'
def mtab(active):
    items=''.join(f'<a href="{h}" style="display: flex; flex-direction: column; align-items: center; gap: 3px; padding: 6px 0; font-size: 11px; font-weight: {600 if k==active else 500}; color: {INK if k==active else MUTE}">{ico(k,22)}{l}</a>' for k,l,h in [("heute","Heute","Heute-B-Mobil-MF.dc.html"),("pfad","Lernpfad","Lernpfad-Mobil-MF.dc.html"),("pruef","Prüfungen","Pruefungen.dc.html"),("bib","Bibliothek","Bibliothek.dc.html")])
    return f'<nav aria-label="Hauptmenü" style="margin-top: auto; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border-top: 1px solid {LINE}; padding: 6px 8px 22px; background: #FFFFFF">{items}</nav>'
def dside(active):
    nav=''.join(f'<a href="{h}" style="display: flex; align-items: center; gap: 12px; height: 44px; padding: 0 12px; border-radius: 10px; background: {FOG if k==active else "transparent"}; font-size: 15px; font-weight: {600 if k==active else 500}; color: {INK if k==active else INK2}">{ico(k)}{l}</a>' for k,l,h in [("heute","Heute","Heute-B-Desktop-MF.dc.html"),("pfad","Lernpfad","Lernpfad-Desktop-MF.dc.html"),("pruef","Prüfungen","Pruefungen.dc.html"),("bib","Bibliothek","Bibliothek.dc.html")])
    return f'''<aside style="width: 240px; flex: none; border-right: 1px solid {LINE}; padding: 24px 16px; display: flex; flex-direction: column; gap: 4px; box-sizing: border-box">
<div style="font-family: {SERIF}; font-size: 24px; font-weight: 600; padding: 0 12px 22px">B1 Praxis</div>
<nav aria-label="Hauptmenü" style="display: flex; flex-direction: column; gap: 4px">{nav}</nav>
<a href="Profil.dc.html" style="margin-top: auto; display: flex; align-items: center; gap: 10px; padding: 12px; border-top: 1px solid {LINE}"><span style="width: 32px; height: 32px; border-radius: 999px; background: {FOG}; display: flex; align-items: center; justify-content: center">{ico("user",16)}</span><span style="font-size: 14px; font-weight: 500">Jahid · Profil</span></a></aside>'''
# ---- Lernpfad mobile
def step(title,sub,state,last=False):
    circ={'done':f'background: {INK}; color: #FFFFFF; border: 2px solid {INK}','now':f'background: {MK}; color: {INK}; border: 2px solid {INK}','lock':f'background: #FFFFFF; color: {MUTE}; border: 1.5px solid {LINE}'}[state]
    ic={'done':ico('check',15),'now':ico('play',13),'lock':ico('lock',13)}[state]
    line='' if last else f'<span style="flex: 1; width: 2px; background: {INK if state=="done" else LINE}; margin-top: 4px"></span>'
    body=f'<div style="font-size: 15px; font-weight: {700 if state=="now" else 500}; color: {INK if state!="lock" else MUTE}">{title}</div><div style="font-size: 13px; color: {MUTE}; margin-top: 2px">{sub}</div>'
    if state=='now':
        PH=''.join('<span style="flex: 1; padding: 6px 0; text-align: center; border-radius: 8px; font-size: 12px; font-weight: 600; background: '+(INK if i==0 else FOG)+'; color: '+('#FFFFFF' if i==0 else INK)+'">'+x+'</span>' for i,x in enumerate(['Strategie','Geführt','Echt']))
        body=f'<div style="border: 1.5px solid {INK}; border-radius: 16px; padding: 14px; display: flex; flex-direction: column; gap: 10px"><div><div style="font-size: 12px; color: {MUTE}">Jetzt dran · ca. 18 Min.</div><div style="font-family: {SERIF}; font-size: 22px; font-weight: 600; line-height: 1.15">{title}</div><div style="font-size: 13px; color: {INK2}; margin-top: 4px">{sub}</div></div><div style="display: flex; gap: 6px">{PH}</div>{pbtn("Weiter üben","Ueben-Lesen-Desktop-MF.dc.html",48)}</div>'
    return f'<div style="display: flex; gap: 14px"><div style="display: flex; flex-direction: column; align-items: center; width: 32px; flex: none"><span style="width: 32px; height: 32px; border-radius: 999px; {circ}; display: flex; align-items: center; justify-content: center; box-sizing: border-box; flex: none">{ic}</span>{line}</div><div style="flex: 1; min-width: 0; padding-bottom: 16px">{body}</div></div>'
steps=step('Teil 1 · Blog','Richtig/Falsch · 2 echte Aufgaben über 60 %','done')+step('Teil 2 · Zeitungstexte','Hauptaussage finden, Fragen a/b/c','now')+step('Teil 3 · Anzeigen','Öffnet sich nach Teil 2','lock')+step('Teil 4 · Meinungen','Öffnet sich nach Teil 3','lock')+step('Teil 5 · Hausordnung','Öffnet sich nach Teil 4','lock',True)
mt=''.join(f'<a href="#" style="padding: 10px 0; font-size: 15px; font-weight: {600 if i==0 else 500}; color: {INK if i==0 else MUTE}; border-bottom: 2px solid {INK if i==0 else "transparent"}">{m}</a>' for i,m in enumerate(['Lesen','Hören','Schreiben','Sprechen']))
stuf=''.join(f'<div style="flex: 1; display: flex; flex-direction: column; gap: 6px"><span style="height: 6px; border-radius: 999px; background: {INK if i<2 else FOG}"></span><span style="font-size: 11px; font-weight: {600 if i==1 else 500}; color: {INK if i<=1 else MUTE}">{n}</span></div>' for i,n in enumerate(['Grundlagen','Teil für Teil','Unter Zeit','Generalprobe']))
lp_m=f'''<header style="display: flex; align-items: center; gap: 10px; padding: 16px 20px 0"><h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 34px; line-height: 1.05">Lernpfad</h1><span style="margin-left: auto; display: inline-flex; align-items: center; gap: 6px; min-height: 32px; padding: 0 12px; border-radius: 999px; background: {MK}; font-size: 13px; font-weight: 600">{ico("clock",15)}33 Tage</span></header>
<main style="flex: 1; min-height: 0; padding: 10px 20px 0; display: flex; flex-direction: column; gap: 14px">
<nav aria-label="Module" style="display: flex; gap: 22px; border-bottom: 1px solid {LINE}">{mt}</nav>
<div style="display: flex; gap: 6px">{stuf}</div>
<div style="display: flex; align-items: baseline; justify-content: space-between"><h2 style="margin: 0; font-size: 17px; font-weight: 600">Stufe 2 · Teil für Teil</h2><span style="font-size: 13px; color: {MUTE}">1 von 5 Teilen</span></div>
<div>{steps}</div>
</main>{mtab("pfad")}'''
# ---- Lernpfad desktop
cols=''
for m,s,nx,sub,pct in [('Lesen',2,'Teil 2 · Zeitungstexte','Hauptaussage finden',20),('Hören',2,'Teil 3 · Gespräch','Richtig/Falsch, einmal hören',40),('Schreiben',1,'Formelle E-Mail','Anrede, Bitte, Gruß',60),('Sprechen',1,'Etwas planen','Vorschläge machen',20)]:
    st=''.join(f'<div style="display: flex; align-items: center; gap: 10px; padding: 9px 12px; border-radius: 10px; font-size: 14px; font-weight: {600 if i+1==s else 500}; background: {MK if i+1==s else ("#FFFFFF")}; border: 1px solid {INK if i+1==s else LINE}; color: {INK if i+1<=s else MUTE}">{ico("check",15) if i+1<s else (ico("play",13) if i+1==s else ico("lock",13))}{n}</div>' for i,n in enumerate(['Grundlagen','Teil für Teil','Unter Zeit','Generalprobe']))
    cols+=f'<section style="border: 1px solid {LINE}; border-radius: 20px; padding: 20px; display: flex; flex-direction: column; gap: 12px"><div style="display: flex; justify-content: space-between; align-items: baseline"><h2 style="margin: 0; font-family: {SERIF}; font-size: 24px; font-weight: 600">{m}</h2><span style="font-size: 13px; color: {MUTE}">Stufe {s} / 4</span></div><div style="display: flex; flex-direction: column; gap: 6px">{st}</div><div style="border-top: 1px solid {LINE}; padding-top: 12px"><div style="font-size: 12px; color: {MUTE}">Als Nächstes</div><div style="font-size: 16px; font-weight: 600; margin-top: 2px">{nx}</div><div style="font-size: 13px; color: {INK2}">{sub}</div></div><div style="display: flex; flex-direction: column; gap: 6px"><div style="height: 6px; border-radius: 999px; background: {FOG}"><div style="width: {pct}%; height: 6px; border-radius: 999px; background: {INK}"></div></div><span style="font-size: 12px; color: {MUTE}">{pct} % dieser Stufe</span></div>{pbtn("Weiter","Ueben-Lesen-Desktop-MF.dc.html",46)}</section>'
lp_d=f'''<div style="display: flex; flex: 1; min-height: 0">{dside("pfad")}
<main style="flex: 1; min-width: 0; padding: 36px 56px; display: flex; justify-content: center"><div style="width: 100%; max-width: 1040px; display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; align-items: flex-end; justify-content: space-between"><div><h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 46px; line-height: 1.05">Lernpfad</h1><p style="margin: 8px 0 0; font-size: 15px; color: {INK2}; max-width: 620px">Jedes Modul hat vier Stufen. Die nächste öffnet sich, wenn du in der aktuellen 60 % schaffst.</p></div><span style="display: inline-flex; align-items: center; gap: 6px; min-height: 34px; padding: 0 14px; border-radius: 999px; background: {MK}; font-size: 14px; font-weight: 600">{ico("clock",15)}33 Tage</span></div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 16px">{cols}</div>
<section style="border-radius: 20px; background: {FOG}; padding: 20px 24px; display: flex; align-items: center; gap: 20px"><div style="flex: 1"><h2 style="margin: 0; font-size: 18px; font-weight: 600">Fehlerheft · 12 Aufgaben</h2><p style="margin: 4px 0 0; font-size: 14px; color: {INK2}">Alles, was du falsch hattest, mit dem Beleg im Text. Wiederhole sie, bis sie sitzen.</p></div>{sbtn("Fehler üben","#",46)}</section>
</div></main></div>'''
# ---- Practice desktop
P=['Seit Kurzem deckt das Dorf Feldheim seinen Strombedarf fast ganz mit Wind und Sonne. Das Projekt hat vor zehn Jahren klein angefangen.',f'<mark style="background: {MK}; color: {INK}; padding: 1px 0">Viele Familien sagen, dass ihre Stromrechnung seitdem deutlich niedriger ist.</mark> Andere klagen über den Lärm der Windräder.','Die Gemeinde will deshalb neue Anlagen weiter weg vom Ort bauen. Ab dem Frühling gibt es außerdem eine Beratung für alle, die mitmachen wollen.']
passage=''.join(f'<p style="margin: 0 0 16px; font-size: 18px; line-height: 1.65">{x}</p>' for x in P)
opts=[('a','weil der Strom dort teurer geworden ist.',False),('b','weil sie jetzt weniger für Strom bezahlen.',True),('c','weil die Gemeinde sie dafür bezahlt.',False)]
def optrows(sz=16):
    return ''.join(f'<label style="display: flex; align-items: center; gap: 14px; min-height: 58px; padding: 10px 16px; box-sizing: border-box; border-radius: 14px; border: 1.5px solid {INK if on else LINE}; background: {FOG if on else "#FFFFFF"}; font-size: {sz}px; line-height: 1.35"><input type="radio" name="q" {"checked" if on else ""} style="width: 20px; height: 20px; flex: none; accent-color: {INK}"><span><b>{k}</b>&nbsp; {t}</span></label>' for k,t,on in opts)
dots=''.join(f'<span style="width: 30px; height: 30px; border-radius: 999px; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; border: 1.5px solid {INK if n<=9 else LINE}; background: {INK if n<9 else ("#FFFFFF")}; color: {"#FFFFFF" if n<9 else (INK if n==9 else MUTE)}">{n}</span>' for n in range(7,13))
fb=lambda mob: f'''<header style="height: 60px; flex: none; border-bottom: 1px solid {LINE}; display: flex; align-items: center; gap: 12px; padding: 0 {16 if mob else 24}px">
<a href="{"Heute-B-Mobil-MF.dc.html" if mob else "Heute-B-Desktop-MF.dc.html"}" aria-label="Beenden, Fortschritt wird gespeichert" style="width: 44px; height: 44px; border-radius: 999px; border: 1px solid {LINE}; display: flex; align-items: center; justify-content: center; flex: none">{ico("close",18)}</a>
<div style="flex: 1; min-width: 0"><div style="font-size: 15px; font-weight: 600">{"Teil 2 · Frage 3/6" if mob else "Lesen · Teil 2 · Zeitungstexte"}</div>{"" if mob else f'<div style="font-size: 12px; color: {MUTE}">Übung · Frage 3 von 6 · Antworten werden gespeichert</div>'}</div>
<span style="display: inline-flex; align-items: center; gap: 6px; font-family: {SERIF}; font-size: 22px; font-weight: 600; font-variant-numeric: tabular-nums">07:42</span>
{"" if mob else f'<button aria-label="Markieren" style="width: 44px; height: 44px; border-radius: 999px; border: 1px solid {LINE}; background: #FFFFFF; display: flex; align-items: center; justify-content: center">{ico("pen",18)}</button>'}</header>'''
fbk=f'<div style="border-radius: 14px; background: {FOG}; padding: 14px 16px; display: flex; flex-direction: column; gap: 4px"><div style="display: flex; align-items: center; gap: 8px; font-weight: 600; color: {OK}">{ico("check",18)} Richtig</div><div style="font-size: 14px; color: {INK2}">Der Beleg ist im Text gelb markiert.</div><a href="#" style="font-size: 14px; font-weight: 600; text-decoration: underline; text-underline-offset: 3px">Im Text zeigen</a></div>'
pr_d=f'''{fb(False)}<div style="flex: 1; min-height: 0; display: grid; grid-template-columns: 55fr 45fr">
<section style="padding: 44px 64px; border-right: 1px solid {LINE}; overflow: hidden"><div style="max-width: 620px"><div style="font-size: 13px; color: {MUTE}">Märkische Allgemeine · 12. Dezember</div><h1 style="margin: 6px 0 22px; font-family: {SERIF}; font-weight: 600; font-size: 32px; line-height: 1.15">Ein Dorf macht seinen Strom selbst</h1>{passage}</div></section>
<section style="padding: 44px 48px; display: flex; flex-direction: column; gap: 18px; background: #FCFCFB">
<div style="display: flex; gap: 8px">{dots}</div>
<h2 style="margin: 0; font-size: 21px; font-weight: 600; line-height: 1.35">9. Viele Familien in Feldheim sind zufrieden, …</h2>
<div style="display: flex; flex-direction: column; gap: 10px">{optrows()}</div>
{fbk}
<div style="margin-top: auto; display: flex; justify-content: space-between">{sbtn("Zurück","#",50)}<a href="#" style="min-height: 50px; padding: 0 28px; border-radius: 14px; background: {INK}; color: #FFFFFF; font-size: 16px; font-weight: 600; display: flex; align-items: center">Weiter</a></div>
</section></div>'''
seg=f'''<div role="tablist" style="display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); background: {FOG}; border-radius: 12px; padding: 4px; margin: 12px 16px 0"><a href="#" role="tab" style="min-height: 40px; border-radius: 9px; display: flex; align-items: center; justify-content: center; font-weight: 500; color: {MUTE}">Text</a><button role="tab" aria-selected="true" style="min-height: 40px; border: none; border-radius: 9px; background: #FFFFFF; font: inherit; font-weight: 600; box-shadow: 0 1px 2px rgba(0,0,0,.08)">Fragen</button></div>'''
pr_m=f'''{fb(True)}{seg}
<main style="flex: 1; min-height: 0; padding: 18px 20px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; gap: 6px">{dots}</div>
<h2 style="margin: 0; font-size: 19px; font-weight: 600; line-height: 1.35">9. Viele Familien in Feldheim sind zufrieden, …</h2>
<div style="display: flex; flex-direction: column; gap: 10px">{optrows(15)}</div>
{fbk}</main>
<div style="padding: 12px 16px 24px; border-top: 1px solid {LINE}; display: flex; gap: 10px">{sbtn("Zurück","#",52)}<a href="#" style="flex: 1; min-height: 52px; border-radius: 14px; background: {INK}; color: #FFFFFF; font-size: 16px; font-weight: 600; display: flex; align-items: center; justify-content: center">Weiter</a></div>'''
F={'Lernpfad-Mobil-MF.dc.html':('Lernpfad, mittlere Detailstufe (Mobil)',390,844,lp_m),'Lernpfad-Desktop-MF.dc.html':('Lernpfad, mittlere Detailstufe (Desktop)',1440,900,lp_d),
   'Ueben-Lesen-Desktop-MF.dc.html':('Üben Lesen Teil 2, mittlere Detailstufe (Desktop)',1440,900,pr_d),'Ueben-Lesen-Mobil-MF.dc.html':('Üben Lesen Teil 2, Fragen (Mobil)',390,844,pr_m)}
for f,(t,w,h,b) in F.items(): open(f'{OUT}/{f}','w').write(mdoc(t,w,h,b))
# fix links in Heute MF to point to MF screens
for f in ['Heute-B-Mobil-MF.dc.html','Heute-B-Desktop-MF.dc.html']:
    s=open(f'{OUT}/{f}').read().replace('href="Ueben-Lesen-Mobil.dc.html"','href="Ueben-Lesen-Mobil-MF.dc.html"').replace('href="Ueben-Lesen-Desktop.dc.html"','href="Ueben-Lesen-Desktop-MF.dc.html"').replace('href="Lernpfad-Desktop.dc.html"','href="Lernpfad-Desktop-MF.dc.html"').replace('href="Lernpfad.dc.html"','href="Lernpfad-Mobil-MF.dc.html"')
    open(f'{OUT}/{f}','w').write(s)
c=json.load(open(f'{OUT}/canvas.json'))
y1=7808;y2=y1+900+420
c['boards'].update({'Lernpfad-Mobil-MF.dc.html':{'x':0,'y':y1,'w':390,'h':844,'title':'Lernpfad · Mobil'},'Lernpfad-Desktop-MF.dc.html':{'x':470,'y':y1,'w':1440,'h':900,'title':'Lernpfad · Desktop'},
 'Ueben-Lesen-Desktop-MF.dc.html':{'x':0,'y':y2,'w':1440,'h':900,'title':'Üben Lesen Teil 2 · Desktop'},'Ueben-Lesen-Mobil-MF.dc.html':{'x':1520,'y':y2,'w':390,'h':844,'title':'Üben · Mobil, Fragen'}})
for f in ['Lernpfad-Mobil-MF.dc.html','Lernpfad-Desktop-MF.dc.html','Ueben-Lesen-Desktop-MF.dc.html','Ueben-Lesen-Mobil-MF.dc.html']:
    if f not in c['order']: c['order'].append(f)
c['notes']['row6']={'x':0,'y':y1-300,'text':'Lernpfad · mittlere Detailstufe','kind':'title1','maxW':1910}
c['notes']['ux6']={'x':1990,'y':y1,'text':'Mid-fidelity notes\n\n• The current step is the only yellow item and the only card with a button (Von Restorff, Hick).\n\n• Each step shows its three phases: Strategie, Geführt, Echt (chunking).\n\n• Locked steps say when they open, so no dead ends.\n\n• Desktop: four module columns side by side, each with one Weiter button (common region).','w':380,'size':'m'}
c['notes']['row7']={'x':0,'y':y2-300,'text':'Üben im Fokusmodus · mittlere Detailstufe','kind':'title1','maxW':1910}
c['notes']['ux7']={'x':1990,'y':y2,'text':'Mid-fidelity notes\n\n• No menu, only close, title, timer and highlighter (cognitive load).\n\n• Text in 18 px at about 65 characters per line on desktop.\n\n• Options are 58 px tall rows, the whole row is the target (Fitts).\n\n• Feedback appears at once with the evidence marked in yellow (Doherty, Von Restorff).\n\n• Phone: Weiter is fixed at the bottom, in thumb reach.','w':380,'size':'m'}
json.dump(c,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
print('ok')
