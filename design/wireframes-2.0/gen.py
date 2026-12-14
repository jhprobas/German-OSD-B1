import json, os, datetime
OUT='/home/claude/wf/project'
INK='#1A1A1A'; MUTE='#5E5E5E'; LINE='#D6D6D6'; FILL='#F1F1F1'; FILL2='#E6E6E6'; HL='#FFF3A3'
def ico(name,size=20):
    P={'heute':'<path d="M4 11l8-6 8 6v8H4z"/><path d="M10 19v-5h4v5"/>',
       'pfad':'<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h5a3 3 0 0 0 0-6h-2a3 3 0 0 1 0-6h5"/>',
       'pruef':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
       'bib':'<path d="M5 4h4v16H5zM10 4h4v16h-4z"/><path d="M15.5 4.5l3.5 1-3.5 14.5-3.5-1"/>',
       'close':'<path d="M6 6l12 12M18 6L6 18"/>','back':'<path d="M15 5l-7 7 7 7"/>',
       'play':'<path d="M8 5l11 7-11 7z"/>','search':'<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/>',
       'user':'<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
       'pen':'<path d="M4 20h6M14.5 4.5l5 5L10 19l-5 1 1-5z"/>','check':'<path d="M5 12l5 5 9-10"/>',
       'clock':'<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>','head':'<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6" rx="1"/><rect x="17" y="14" width="4" height="6" rx="1"/>',
       'lock':'<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>','chev':'<path d="M9 6l6 6-6 6"/>',
       'flame':'<path d="M12 3c1 4 5 5 5 10a5 5 0 0 1-10 0c0-3 2-4 2-6 1 1 2 2 3 2 0-2-1-4 0-6z"/>','speaker':'<path d="M4 10v4h4l5 4V6L8 10z"/><path d="M16 9a4 4 0 0 1 0 6"/>'}
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'
NAV=[('heute','Heute','Heute'),('pfad','Lernpfad','Lernpfad'),('pruef','Prüfungen','Pruefungen'),('bib','Bibliothek','Bibliothek')]
def doc(title,w,h,body,lang='de',interactive=False):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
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
def btn(label,pri=False,wide=False,href=None,h=48):
    st=f"min-height: {h}px; padding: 0 20px; border-radius: 12px; border: 1.5px solid {INK}; background: {INK if pri else '#FFFFFF'}; color: {'#FFFFFF' if pri else INK}; font-size: 15px; font-weight: 600; display: flex; align-items: center; justify-content: center; gap: 8px; box-sizing: border-box; font-family: inherit"+("; width: 100%" if wide else "")
    if href: return f'<a href="{href}" style="{st}">{label}</a>'
    return f'<button style="{st}">{label}</button>'
def bar(p,mark=None,h=6):
    m=f'<div style="position: absolute; left: {mark}%; top: -3px; width: 2px; height: {h+6}px; background: {INK}"></div>' if mark else ''
    return f'<div style="position: relative; height: {h}px; border-radius: 999px; background: {FILL2}"><div style="width: {p}%; height: {h}px; border-radius: 999px; background: {INK}"></div>{m}</div>'
def chip(t,on=False):
    return f'<span style="display: inline-flex; align-items: center; min-height: 32px; padding: 0 12px; border-radius: 999px; border: 1px solid {INK if on else LINE}; background: {INK if on else "#FFFFFF"}; color: {"#FFFFFF" if on else INK}; font-size: 13px; font-weight: 500">{t}</span>'
def ph(label,h,extra=''):
    return f'<div style="height: {h}px; border-radius: 10px; background: {FILL}; border: 1px dashed {LINE}; display: flex; align-items: center; justify-content: center; color: {MUTE}; font-size: 12px{extra}">{label}</div>'
def card(inner,pad=16,gap=10,bg='#FFFFFF',border=True,extra=''):
    b=f'border: 1px solid {LINE};' if border else ''
    return f'<div style="{b} background: {bg}; border-radius: 16px; padding: {pad}px; display: flex; flex-direction: column; gap: {gap}px{extra}">{inner}</div>'
def t(s,size=15,w=400,c=None,extra=''):
    return f'<div style="font-size: {size}px; font-weight: {w}; color: {c or INK}; line-height: 1.35{extra}">{s}</div>'
def tabbar(active):
    items=''.join(f'<a href="{f}.dc.html" style="display: flex; flex-direction: column; align-items: center; gap: 3px; padding: 6px 0; font-size: 12px; font-weight: {600 if k==active else 500}; color: {INK if k==active else MUTE}">{ico(k,22)}{l}</a>' for k,l,f in NAV)
    return f'<nav aria-label="Hauptmenü" style="margin-top: auto; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border-top: 1px solid {LINE}; padding: 6px 8px 22px; background: #FFFFFF">{items}</nav>'
def phone(title,body,active=None,top=None,pad=20,gap=16):
    tb=tabbar(active) if active else ''
    tp=top or ''
    return doc(title,390,844,f'{tp}<main style="flex: 1; min-height: 0; overflow: hidden; padding: {pad}px; display: flex; flex-direction: column; gap: {gap}px">{body}</main>{tb}')
def ptop(left,right=''):
    return f'<header style="display: flex; align-items: center; gap: 12px; padding: 14px 20px 0">{left}<div style="margin-left: auto; display: flex; align-items: center; gap: 8px">{right}</div></header>'
def avatar(): return f'<a href="Profil.dc.html" aria-label="Profil" style="width: 40px; height: 40px; border-radius: 999px; background: {FILL2}; display: flex; align-items: center; justify-content: center; color: {INK}">{ico("user",18)}</a>'
def countdown(n=33): return f'<span style="display: inline-flex; align-items: center; gap: 6px; min-height: 32px; padding: 0 12px; border-radius: 999px; background: {FILL}; font-size: 13px; font-weight: 600">{ico("clock",15)}{n} Tage</span>'
def side(active):
    DM={'Heute':'Main','Lernpfad':'Lernpfad-Desktop'}
    items=''.join(f'<a href="{DM.get(f,f)}.dc.html" style="display: flex; align-items: center; gap: 12px; height: 44px; padding: 0 12px; border-radius: 10px; background: {FILL if k==active else "transparent"}; font-size: 15px; font-weight: {600 if k==active else 500}; color: {INK if k==active else MUTE}">{ico(k)}{l}</a>' for k,l,f in NAV)
    return f'''<aside style="width: 240px; flex: none; border-right: 1px solid {LINE}; padding: 24px 16px; display: flex; flex-direction: column; gap: 4px; box-sizing: border-box">
<div style="font-size: 20px; font-weight: 700; padding: 0 12px 20px">B1 Praxis</div>
<nav aria-label="Hauptmenü" style="display: flex; flex-direction: column; gap: 4px">{items}</nav>
<a href="Profil.dc.html" style="margin-top: auto; display: flex; align-items: center; gap: 10px; padding: 10px 12px; border-top: 1px solid {LINE}"><span style="width: 32px; height: 32px; border-radius: 999px; background: {FILL2}; display: flex; align-items: center; justify-content: center">{ico("user",16)}</span><span style="font-size: 14px; font-weight: 500">Jahid · Profil</span></a>
</aside>'''
def desktop(title,body,active,h=900):
    return doc(title,1440,h,f'<div style="display: flex; flex: 1; min-height: 0">{side(active)}<main style="flex: 1; min-width: 0; padding: 32px 48px; display: flex; justify-content: center"><div style="width: 100%; max-width: 1040px; display: flex; flex-direction: column; gap: 20px">{body}</div></main></div>')
def focusbar(left,mid,right):
    return f'<header style="height: 56px; flex: none; border-bottom: 1px solid {LINE}; display: flex; align-items: center; gap: 12px; padding: 0 16px">{left}<div style="flex: 1; min-width: 0">{mid}</div>{right}</header>'
def iconbtn(name,label,href=None):
    st=f"width: 44px; height: 44px; border-radius: 999px; border: 1px solid {LINE}; background: #FFFFFF; display: flex; align-items: center; justify-content: center; color: {INK}; flex: none"
    return f'<a href="{href}" aria-label="{label}" style="{st}">{ico(name,18)}</a>' if href else f'<button aria-label="{label}" style="{st}">{ico(name,18)}</button>'
FILES={}
