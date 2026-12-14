import json
exec(open('/home/claude/wf/gen.py').read())
INK='#0D0D0D';INK2='#3D3D3B';MUTE='#6B6B68';LINE='#E3E3E0';FOG='#F4F4F2';MK='#FFF3B0';OK='#0A7D32'
SERIF="Newsreader, Georgia, serif"
def mdoc(title,w,h,body):
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Newsreader:opsz,wght@6..72,500;6..72,600&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:{INK};text-decoration:none}}a:hover{{color:#000}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; background: #FFFFFF; font-family: Inter, system-ui, sans-serif; color: {INK}; position: relative; overflow: hidden; display: flex; flex-direction: column">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
def pbtn(label,href,h=52,wide=True):
    return f'<a href="{href}" style="min-height: {h}px; border-radius: 14px; background: {INK}; color: #FFFFFF; font-size: 16px; font-weight: 600; display: flex; align-items: center; justify-content: center; gap: 10px; padding: 0 24px; box-sizing: border-box{"; width: 100%" if wide else ""}">{label}{ico("play",16)}</a>'
def sbtn(label,href,h=44):
    return f'<a href="{href}" style="min-height: {h}px; border-radius: 12px; border: 1px solid {INK}; background: #FFFFFF; font-size: 15px; font-weight: 600; display: inline-flex; align-items: center; justify-content: center; padding: 0 18px; box-sizing: border-box; flex: none">{label}</a>'
def rbar(p,h=8):
    col=INK if p>=60 else INK2
    return f'<div style="position: relative; height: {h}px; border-radius: 999px; background: {FOG}"><div style="width: {p}%; height: {h}px; border-radius: 999px; background: {col}"></div><div style="position: absolute; left: 60%; top: -4px; width: 2px; height: {h+8}px; background: {INK}"></div></div>'
MODS=[('Lesen',64),('Hören',48),('Schreiben',55),('Sprechen',40)]
def readiness(fs=14,label_w=84):
    rows=''.join(f'<div style="display: grid; grid-template-columns: {label_w}px minmax(0,1fr) 44px; align-items: center; gap: 12px"><span style="font-size: {fs}px; font-weight: 500">{m}</span>{rbar(p)}<span style="font-size: {fs}px; font-weight: 600; text-align: right; font-variant-numeric: tabular-nums">{p}</span></div>' for m,p in MODS)
    return rows
words=['die Ehrlichkeit','zelten','der Zeitpunkt','bereits','reklamieren']
wchips=''.join(f'<span style="padding: 5px 10px; border-radius: 999px; background: {FOG}; font-size: 13px">{w}</span>' for w in words[:4])
# MOBILE
mob=f'''<header style="display: flex; align-items: center; gap: 10px; padding: 16px 20px 0">
<span style="font-size: 14px; color: {MUTE}">Mo, 14. Dez.</span>
<span style="margin-left: auto; display: inline-flex; align-items: center; gap: 6px; min-height: 32px; padding: 0 12px; border-radius: 999px; background: {MK}; font-size: 13px; font-weight: 600">{ico("clock",15)}33 Tage</span>
<a href="Profil.dc.html" aria-label="Profil" style="width: 36px; height: 36px; border-radius: 999px; background: {FOG}; display: flex; align-items: center; justify-content: center">{ico("user",17)}</a></header>
<main style="flex: 1; min-height: 0; padding: 14px 20px 16px; display: flex; flex-direction: column; gap: 14px">
<h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 34px; line-height: 1.05">Guten Morgen, Jahid.</h1>
<section style="border-radius: 20px; background: {INK}; color: #FFFFFF; padding: 20px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; align-items: center; gap: 8px; font-size: 13px; opacity: .8">{ico("pruef",16)} Lesen · Stufe 2 · ca. 18 Min.</div>
<div style="font-family: {SERIF}; font-size: 28px; font-weight: 600; line-height: 1.1">Teil 2: Zeitungstexte</div>
<div style="font-size: 14px; line-height: 1.45; opacity: .85">Strategie in 30 Sekunden, dann 6 Fragen a/b/c. Danach 5 Minuten Wörter.</div>
<a href="Ueben-Lesen-Mobil.dc.html" style="margin-top: 4px; min-height: 52px; border-radius: 14px; background: #FFFFFF; color: {INK}; font-size: 16px; font-weight: 600; display: flex; align-items: center; justify-content: center; gap: 10px">Starten {ico("play",16)}</a>
</section>
<section style="border: 1px solid {LINE}; border-radius: 18px; padding: 16px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; align-items: baseline; justify-content: space-between"><h2 style="margin: 0; font-size: 16px; font-weight: 600">Bereitschaft</h2><span style="font-size: 12px; color: {MUTE}">Punkte · bestanden ab 60</span></div>
{readiness()}
<div style="font-size: 13px; color: {INK2}">Lesen liegt über der Linie. Hören braucht 12 Punkte.</div>
</section>
<section style="border: 1px solid {LINE}; border-radius: 18px; padding: 16px; display: flex; flex-direction: column; gap: 10px">
<div style="display: flex; align-items: center; gap: 12px"><div style="flex: 1"><h2 style="margin: 0; font-size: 16px; font-weight: 600">24 Wörter fällig</h2><div style="font-size: 13px; color: {MUTE}">ca. 5 Min. · {ico("flame",13)} 6 Tage am Stück</div></div>{sbtn("Wiederholen","Bibliothek.dc.html")}</div>
<div style="display: flex; flex-wrap: wrap; gap: 6px">{wchips}</div>
</section>
</main>
{tabbar("heute").replace(LINE if False else '#D6D6D6',LINE)}'''
DESK=f'''<div style="display: flex; flex: 1; min-height: 0">
<aside style="width: 240px; flex: none; border-right: 1px solid {LINE}; padding: 24px 16px; display: flex; flex-direction: column; gap: 4px; box-sizing: border-box">
<div style="font-family: {SERIF}; font-size: 24px; font-weight: 600; padding: 0 12px 22px">B1 Praxis</div>
<nav aria-label="Hauptmenü" style="display: flex; flex-direction: column; gap: 4px">{''.join(f'<a href="{h}" style="display: flex; align-items: center; gap: 12px; height: 44px; padding: 0 12px; border-radius: 10px; background: {FOG if k=="heute" else "transparent"}; font-size: 15px; font-weight: {600 if k=="heute" else 500}; color: {INK if k=="heute" else INK2}">{ico(k)}{l}</a>' for k,l,h in [("heute","Heute","Heute-B-Desktop-MF.dc.html"),("pfad","Lernpfad","Lernpfad-Desktop.dc.html"),("pruef","Prüfungen","Pruefungen.dc.html"),("bib","Bibliothek","Bibliothek.dc.html")])}</nav>
<a href="Profil.dc.html" style="margin-top: auto; display: flex; align-items: center; gap: 10px; padding: 12px; border-top: 1px solid {LINE}"><span style="width: 32px; height: 32px; border-radius: 999px; background: {FOG}; display: flex; align-items: center; justify-content: center">{ico("user",16)}</span><span style="font-size: 14px; font-weight: 500">Jahid · Profil</span></a>
</aside>
<main style="flex: 1; min-width: 0; padding: 36px 56px; display: flex; justify-content: center">
<div style="width: 100%; max-width: 1040px; display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 24px">
<div><div style="font-size: 14px; color: {MUTE}">Montag, 14. Dezember</div><h1 style="margin: 6px 0 0; font-family: {SERIF}; font-weight: 600; font-size: 46px; line-height: 1.05">Guten Morgen, Jahid.</h1></div>
<div style="display: flex; align-items: baseline; gap: 10px"><span style="font-family: {SERIF}; font-size: 60px; font-weight: 600; line-height: .9; background: {MK}; padding: 0 8px">33</span><span style="font-size: 15px; line-height: 1.3">Tage bis zur Prüfung<br><span style="color: {MUTE}">15. Januar · Jupiter, Dhaka</span></span></div>
</div>
<section style="border-radius: 24px; background: {INK}; color: #FFFFFF; padding: 28px 32px; display: flex; align-items: center; gap: 28px">
<div style="width: 72px; height: 72px; border-radius: 18px; background: rgba(255,255,255,.1); display: flex; align-items: center; justify-content: center; flex: none">{ico("pruef",32)}</div>
<div style="flex: 1; min-width: 0"><div style="font-size: 14px; opacity: .75">Heute · Lesen · Stufe 2 · ca. 18 Min.</div><div style="font-family: {SERIF}; font-size: 34px; font-weight: 600; line-height: 1.1; margin-top: 4px">Teil 2: Zeitungstexte</div><div style="font-size: 15px; opacity: .85; margin-top: 6px">Strategie in 30 Sekunden, dann 6 Fragen a/b/c. Danach 5 Minuten Wörter.</div></div>
<a href="Ueben-Lesen-Desktop.dc.html" style="min-height: 56px; padding: 0 30px; border-radius: 14px; background: #FFFFFF; color: {INK}; font-size: 17px; font-weight: 600; display: flex; align-items: center; gap: 10px; flex: none">Starten {ico("play",16)}</a>
</section>
<div style="display: grid; grid-template-columns: 3fr 2fr; gap: 22px">
<section style="border: 1px solid {LINE}; border-radius: 20px; padding: 24px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: baseline; justify-content: space-between"><h2 style="margin: 0; font-size: 18px; font-weight: 600">Bereitschaft</h2><span style="font-size: 13px; color: {MUTE}">Punkte · bestanden ab 60</span></div>
{readiness(15,100)}
<div style="font-size: 14px; color: {INK2}">Lesen liegt über der Linie. Hören braucht noch 12 Punkte.</div>
</section>
<section style="border: 1px solid {LINE}; border-radius: 20px; padding: 24px; display: flex; flex-direction: column; gap: 12px">
<h2 style="margin: 0; font-size: 18px; font-weight: 600">24 Wörter fällig</h2>
<div style="font-size: 14px; color: {MUTE}; display: flex; align-items: center; gap: 6px">ca. 5 Min. · {ico("flame",15)} 6 Tage am Stück</div>
<div style="display: flex; flex-wrap: wrap; gap: 6px">{wchips}</div>
<div style="margin-top: auto">{sbtn("Wiederholen","Bibliothek.dc.html",46)}</div>
</section>
</div>
<section style="border: 1px solid {LINE}; border-radius: 20px; padding: 22px 24px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; align-items: center; justify-content: space-between"><h2 style="margin: 0; font-size: 18px; font-weight: 600">Dein Weg</h2><a href="Lernpfad-Desktop.dc.html" style="font-size: 14px; font-weight: 600">Lernpfad öffnen</a></div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 20px">{''.join(f'<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 15px; font-weight: 600">{m}</span><div style="display: flex; gap: 4px">{"".join(f"<span style=\"flex: 1; height: 6px; border-radius: 999px; background: {INK if i<s else FOG}\"></span>" for i in range(4))}</div><span style="font-size: 13px; color: {MUTE}">Stufe {s} · {n}</span></div>' for m,s,n in [("Lesen",2,"Teil für Teil"),("Hören",2,"Teil für Teil"),("Schreiben",1,"Grundlagen"),("Sprechen",1,"Grundlagen")])}</div>
</section>
<div style="display: flex; align-items: center; justify-content: space-between; font-size: 14px; color: {MUTE}; padding: 0 4px"><span>Letzte Probeprüfung: Satz 3 · Lesen 63 von 100 · bestanden</span><a href="Ergebnis.dc.html" style="font-weight: 600; color: {INK}">Auswertung ansehen</a></div>
</div></main></div>'''
open(OUT+'/Heute-B-Mobil-MF.dc.html','w').write(mdoc('Heute B, mittlere Detailstufe (Mobil)',390,844,mob))
open(OUT+'/Heute-B-Desktop-MF.dc.html','w').write(mdoc('Heute B, mittlere Detailstufe (Desktop)',1440,900,DESK))
c=json.load(open('/home/claude/wf/project/canvas.json'))
y=6488
c['boards']['Heute-B-Mobil-MF.dc.html']={'x':0,'y':y,'w':390,'h':844,'title':'Heute B · Mobil'}
c['boards']['Heute-B-Desktop-MF.dc.html']={'x':470,'y':y,'w':1440,'h':900,'title':'Heute B · Desktop'}
for f in ['Heute-B-Mobil-MF.dc.html','Heute-B-Desktop-MF.dc.html']:
    if f not in c['order']:c['order'].append(f)
c['notes']['row5']={'x':0,'y':y-300,'text':'Heute B · mittlere Detailstufe (gewählt)','kind':'title1','maxW':1910}
c['notes']['ux5']={'x':1990,'y':y,'text':'Mid-fidelity, look of version 1.x\n\n• Type: Newsreader for headings and big numbers, Inter for text.\n\n• Colour: ink on white; yellow only for the countdown, so it stands out (Von Restorff).\n\n• The session card is the only dark block: one clear first action (Hick).\n\n• Readiness shows points against the 60 line plus one plain sentence on what to do (goal-gradient).\n\n• Words due show real words, so the task feels small (Zeigarnik, low effort).','w':380,'size':'m'}
json.dump(c,open('/home/claude/wf/project/canvas.json','w'),ensure_ascii=False,indent=1)
