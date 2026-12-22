import json
exec(open('/home/claude/wf/midfi7.py').read().split('\nF={}\n')[0])
F={}
K='Zeitformen-MF.dc.html'; KD='Zeitformen-Desktop-MF.dc.html'; KQ='Zeitformen-Quiz-MF.dc.html'
def m(t): return f'<mark style="background: {MK}; color: {INK}; border-radius: 4px; padding: 0 4px">{t}</mark>'
def cp(t,on=False,href=K): return f'<a href="{href}" style="flex: none; min-height: 44px; padding: 0 14px; border-radius: 999px; display: inline-flex; align-items: center; font-size: 14px; {"background: "+INK+"; color: #FFFFFF; font-weight: 600" if on else "border: 1px solid "+LINE}">{t}</a>'
def qc(t,s,href=KQ): return f'<a href="{href}" style="min-height: 48px; border-radius: 12px; border: 1px solid {INK}; background: #FFFFFF; padding: 4px 14px; display: flex; flex-direction: column; justify-content: center; font-size: 14px; font-weight: 600">{t}<span style="font-size: 12px; font-weight: 400; color: {MUTE}">{s}</span></a>'
def tabs(sz): return ''.join(f'<a href="{K}" style="flex: none; min-height: 44px; min-width: 44px; display: flex; align-items: center; font-size: {sz}px; {"font-weight: 600; border-bottom: 2px solid "+INK if a else "color: "+MUTE}">{t}</a>' for t,a in [("Regeln",0),("Zeitformen",1),("Regelmäßig",0),("Unregelmäßig",0)])
quiz=f'<section style="border-radius: 16px; background: {MK}; padding: 12px 14px"><div style="font-size: 16px; font-weight: 600">Quiz · 10 Fragen</div><div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px">{qc("haben oder sein?","zuletzt 7/10")}{qc("Partizip II","gefahren, gekauft")}{qc("Präteritum","fuhr, kaufte")}</div></section>'
person=f'<div style="display: inline-flex; border-radius: 12px; background: {FOG}; padding: 4px"><a href="{K}" style="min-height: 44px; min-width: 56px; border-radius: 9px; background: #FFFFFF; font-weight: 600; display: flex; align-items: center; justify-content: center">ich</a><a href="{K}" style="min-height: 44px; min-width: 88px; display: flex; align-items: center; justify-content: center; color: {INK2}">er/sie/es</a></div>'
def row(inf,forms): return f'<a href="{K}" style="display: flex; align-items: center; gap: 12px; min-height: 62px; border-top: 1px solid {LINE}"><span style="flex: 1"><b style="display: block; font-size: 17px">{inf}</b><span style="font-size: 14px; color: {INK2}">{forms}</span></span>{ico("down",18)}</a>'
F[K]=('Zeitformen, Handy',390,844,f'''<main style="flex: 1; min-height: 0; padding: 14px 20px 0; display: flex; flex-direction: column; gap: 12px; overflow: hidden">
<h1 style="margin: 0; font-family: {SERIF}; font-weight: 600; font-size: 32px; line-height: 1.05">Konjugation</h1>{quiz}
<nav style="display: flex; gap: 18px; border-bottom: 1px solid {LINE}; overflow: hidden">{tabs(15)}</nav>
<div style="display: flex; align-items: center; gap: 10px">{person}<span style="font-size: 13px; color: {MUTE}">Gelb: unregelmäßig oder mit „sein“</span></div>
<div style="display: flex; gap: 8px; overflow: hidden">{cp("Alle 71",True)}{cp("Unregelmäßig")}{cp("Mit sein")}{cp("Trennbar")}</div>
<div>{row("machen","mache · machte · habe gemacht")}
<div style="border-top: 1px solid {LINE}; padding: 10px 0"><b style="font-size: 17px">fahren</b><div style="margin-top: 8px; border-radius: 14px; background: {FOG}; padding: 6px 14px">{''.join(f'<div style="display: flex; align-items: center; min-height: 40px"><span style="width: 96px; font-size: 14px; color: {INK2}">{a}</span><span style="flex: 1; font-size: 17px">{b}</span>{ico("speaker",16)}</div>' for a,b in [("Präsens","ich fahre"),("Präteritum","ich "+m("fuhr")),("Perfekt","ich "+m("bin")+" "+m("gefahren"))])}<p style="margin: 6px 0 4px; font-size: 15px">Ich bin nach Wien gefahren.</p></div></div>
{row("verkaufen","verkaufe · verkaufte · habe verkauft")}</div></main>{mtab("bib")}''')
def tr(i,a,b,c,s): return f'<tr style="border-top: 1px solid {LINE}"><th style="text-align: left; padding: 11px 0; font-size: 16px">{i}</th><td>{a}</td><td>{b}</td><td>{c}<span style="display: block; font-size: 13px; color: {MUTE}">{s}</span></td><td>{ico("speaker",18)}</td></tr>'
F[KD]=('Zeitformen, Desktop',1440,900,wrap('bib',f'''{h1("Konjugation","71 Verben im Präsens, Präteritum und Perfekt")}{quiz}
<nav style="display: flex; gap: 24px; border-bottom: 1px solid {LINE}">{tabs(16)}</nav>
<div style="display: flex; align-items: center; gap: 10px">{person}{cp("Alle 71",True)}{cp("Regelmäßig")}{cp("Unregelmäßig")}{cp("Trennbar")}{cp("Mit sein")}{cp("Modalverben")}</div>
<table style="width: 100%; border-collapse: collapse; font-size: 16px"><thead><tr style="text-align: left; font-size: 14px; color: {MUTE}"><th style="font-weight: 500; padding-bottom: 8px">Infinitiv</th><th style="font-weight: 500">Präsens</th><th style="font-weight: 500">Präteritum</th><th style="font-weight: 500">Perfekt</th><th style="font-weight: 500">Hören</th></tr></thead><tbody>
{tr("machen","ich mache","ich machte","ich habe gemacht","Ich habe die Hausaufgaben gemacht.")}{tr("fahren","ich fahre","ich "+m("fuhr"),"ich "+m("bin")+" "+m("gefahren"),"Ich bin nach Wien gefahren.")}{tr("trinken","ich trinke","ich "+m("trank"),"ich habe "+m("getrunken"),"Ich habe zwei Tassen Kaffee getrunken.")}{tr("einkaufen","ich kaufe … ein","ich kaufte … ein","ich habe eingekauft","Ich habe im Supermarkt eingekauft.")}{tr("verkaufen","ich verkaufe","ich verkaufte","ich habe verkauft","Ich habe mein altes Fahrrad verkauft.")}</tbody></table>'''))
F[KQ]=('Quiz: haben oder sein?',390,844,f'''{top("haben oder sein?","Frage 4 von 10",K)}
<main style="flex: 1; min-height: 0; padding: 18px 20px 20px; display: flex; flex-direction: column; gap: 16px; overflow: hidden">
<div><div style="font-size: 14px; color: {MUTE}">bleiben · <span lang="en">to stay</span></div><p style="margin: 8px 0 0; font-family: {SERIF}; font-size: 30px; font-weight: 600; line-height: 1.25">Ich <span style="border-bottom: 2px solid {INK}; padding: 0 12px">bin</span> zu Hause geblieben.</p></div>
<div style="display: flex; flex-direction: column; gap: 10px"><a href="{KQ}" style="min-height: 56px; border-radius: 16px; border: 1.5px solid {LINE}; padding: 0 16px; display: flex; align-items: center; font-size: 18px">habe</a><a href="{KQ}" style="min-height: 56px; border-radius: 16px; border: 2px solid {INK}; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-size: 18px; font-weight: 600">bin{ico("check",18)}</a></div>
<div style="border-radius: 16px; background: {FOG}; padding: 14px 16px"><b style="font-size: 15px">Richtig.</b><p style="margin: 4px 0 0; font-size: 15px; line-height: 1.45">„bleiben“ und „sein“ bilden das Perfekt mit „sein“, obwohl es keine Bewegung gibt.</p>{en("bleiben and sein take sein, although nothing moves.",13)}</div>
<div style="margin-top: auto">{pbtn("Weiter",KQ,54)}</div></main>''')
for f,(t,w,h,b) in F.items(): open(f'{OUT}/{f}','w').write(mdoc(t,w,h,b))
c=json.load(open(f'{OUT}/canvas.json')); y=20776; x=0
for f,(t,w,h,b) in F.items():
    c['boards'][f]={'x':x,'y':y,'w':w,'h':h,'title':t}; x+=w+80
    if f not in c['order']: c['order'].append(f)
c['notes']['row16']={'x':0,'y':y-300,'text':'Zeitformen: Präsens, Präteritum, Perfekt','kind':'title1','maxW':3000}
c['notes']['ux16']={'x':x,'y':y,'text':'Zeitformen\n\n• All 71 verbs, not only 30. The three forms are visible in one line on a phone; a tap opens them with audio and an example sentence.\n\n• Yellow marks what must be learned: irregular forms and "sein". Regular forms stay plain.\n\n• Switch between ich and er/sie/es.\n\n• Three quizzes: haben oder sein, Partizip II, Präteritum. Mistakes go to the Fehlerheft.','kind':'note','maxW':560}
json.dump(c,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
