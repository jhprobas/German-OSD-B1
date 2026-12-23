import json, glob, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open('data.json', encoding='utf-8'))

FEM = set('frau moderatorin katrin mia lena aylin sophie mira ana lea mei sara anna nadia susanne petra claudia sabine julia laura maria eva nina lisa anja tanja sandra kerstin jana helga ursula martina carina leonie elena olga fatma emma clara paula marie hanna lara ines doris greta ida rosa vera irene monika birgit karin heike nicole silke verena carla selin amira yasmin anke jasmin katharina melanie miriam simone susi ute iris tina zoe luisa ella amelie lina lotte'.split())

def gender(name):
    n = name.lower().split()[0] if name else ''
    if n in FEM or n.endswith('in') and n not in ('martin', 'kevin', 'erwin', 'benjamin', 'stephin'):
        return 'f'
    return 'm'

def split_intro(s):
    m = re.match(r'^(Sie hören [^.]*\.)\s*(.*)$', s)
    return (m.group(1), m.group(2)) if m else ('', s)

def lines_tts(lines):
    out = []
    for l in lines:
        m = re.match(r'^([A-ZÄÖÜ][\wäöüß\.\- ]{0,30}):\s*(.*)$', l)
        if m:
            out.append([gender(m.group(1)), m.group(2), m.group(1)])
        else:
            out.append(['n', l, ''])
    return out

SCH_CHIPS = {
 1: ["Liebe …,", "Lieber …,", "wie geht es dir?", "vielen Dank für …", "Am besten gefällt mir …, weil …", "Hast du Lust, … ?", "Wie wäre es mit …?", "Ich freue mich auf deine Antwort.", "Liebe Grüße\nJahid"],
 2: ["Hallo …,", "ich bin (nicht) deiner Meinung.", "Meiner Meinung nach …", "Einerseits …, andererseits …", "weil …", "Zum Beispiel …", "Bei mir ist es so: …", "Deshalb finde ich, dass …"],
 3: ["Sehr geehrte Frau …,", "Sehr geehrter Herr …,", "vielen Dank für Ihre Nachricht.", "Leider kann ich am … nicht kommen,", "weil ich …", "Es tut mir sehr leid.", "Könnten wir vielleicht einen anderen Termin finden?", "Mit freundlichen Grüßen\nJahid Hasan"]}
SCH_CHECKS = {
 1: [["Anrede (Liebe/Lieber …)", ["liebe ", "lieber ", "hallo "]], ["Begründung (weil, denn)", ["weil", "denn", "deshalb"]], ["Vorschlag (Lust, wäre, wollen wir)", ["lust", "wäre", "wollen wir", "können wir", "könnten wir"]], ["Gruß am Schluss", ["grüße", "bis bald", "tschüss"]]],
 2: D['schreiben'][1]['checks'],
 3: [["Höfliche Anrede (Sehr geehrte/r …)", ["sehr geehrte"]], ["Entschuldigung", ["leid", "entschuldig"]], ["Grund (weil, denn, da)", ["weil", "denn", "da ich"]], ["Gruß: Mit freundlichen Grüßen", ["freundlichen grüßen"]]]}

def conv(src, idx):
    L1, L2, L3, L4, L5 = src['L1'], src['L2'], src['L3'], src['L4'], src['L5']
    lesen = [
     {"n": 1, "title": "Blog · Richtig oder Falsch", "time": 10, "type": "rf",
      "intro": "Lesen Sie den Text und die Aufgaben 1 bis 6 dazu. Wählen Sie: Sind die Aussagen Richtig oder Falsch?",
      "texts": [{"head": L1['head'], "sub": L1['sub'], "body": L1['body']}],
      "example": {"q": L1['ex'][0], "a": L1['ex'][1]},
      "items": [{"n": i + 1, "q": q, "a": a} for i, (q, a, *r) in enumerate(L1['it'])]},
     {"n": 2, "title": "Zeitungstexte · a, b oder c", "time": 20, "type": "abc",
      "intro": "Lesen Sie die Texte aus der Presse und die Aufgaben 7 bis 12. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
      "texts": L2['texts'], "example": {"q": L2['ex'][0], "o": L2['ex'][1], "a": L2['ex'][2]},
      "items": [{"n": 7 + i, "q": q, "o": o, "a": a, "t": t} for i, (q, o, a, t) in enumerate(L2['it'])]},
     {"n": 3, "title": "Anzeigen zuordnen", "time": 10, "type": "match", "intro": L3['intro'],
      "example": {"q": L3['ex'][0], "a": L3['ex'][1]}, "ads": L3['ads'],
      "items": [{"n": 13 + i, "q": q, "a": a} for i, (q, a) in enumerate(L3['it'])]},
     {"n": 4, "title": "Meinungen · Ja oder Nein", "time": 15, "type": "jn", "intro": L4['intro'],
      "example": {"who": L4['ex'][0], "q": L4['ex'][1], "a": L4['ex'][2]},
      "items": [{"n": 20 + i, "who": w, "q": q, "a": a} for i, (w, q, a) in enumerate(L4['it'])]},
     {"n": 5, "title": L5['head'] + " · a, b oder c", "time": 10, "type": "abc", "intro": L5['intro'],
      "texts": [{"head": L5['head'], "sub": L5['sub'], "body": L5['body']}],
      "items": [{"n": 27 + i, "q": q, "o": o, "a": a, "t": 0} for i, (q, o, a) in enumerate(L5['it'])]}]
    # EV: number of the task -> the exact sentence in the text that proves the answer (parts 1, 2 and 5). Marked yellow after hand-in.
    ev = src.get('EV', {})
    for p in lesen:
        if p['type'] not in ('rf', 'abc'): continue
        for it in p['items']:
            q = ev.get(str(it['n']))
            assert q, ('EV missing', idx, it['n'])
            texts = p['texts'][it['t']:it['t'] + 1] if p['type'] == 'abc' else p['texts']
            assert any(q in b for t in texts for b in t['body']), ('EV not in text', idx, it['n'], q)
            it['ev'] = q
    for p in lesen:
        for it in p['items']:
            assert it['a'] in ('R', 'F', 'J', 'N', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', '0'), (idx, it)
    h1items, h1tts, h1tr = [], [], []
    for k, (tx, rf, mc) in enumerate(src['H1']):
        g = f"Text {k+1}"
        h1items.append({"n": 2 * k + 1, "g": g, "q": rf[0], "type": "rf", "a": rf[1]})
        h1items.append({"n": 2 * k + 2, "g": g, "q": mc[0], "o": mc[1], "a": mc[2]})
        a, b = split_intro(tx)
        seg = ([['n', f"Nummer {k+1}.", '']] + ([['n', a, '']] if a else []) + [['f' if k % 2 else 'm', b, '']])
        h1tts.append({"reps": 2, "lines": seg})
        h1tr += [f"Nummer {k+1}", tx]
    H2, H3, H4 = src['H2'], src['H3'], src['H4']
    hoeren = [
     {"n": 1, "title": "Fünf kurze Texte", "plays": "Sie hören jeden Text zweimal.",
      "intro": "Sie hören nun fünf kurze Texte. Sie hören jeden Text zweimal. Zu jedem Text lösen Sie zwei Aufgaben.",
      "items": h1items, "transcript": h1tr, "tts": h1tts},
     {"n": 2, "title": "Vortrag / Führung", "plays": "Sie hören den Text einmal.", "intro": H2['intro'],
      "items": [{"n": 11 + i, "q": q, "o": o, "a": a} for i, (q, o, a) in enumerate(H2['it'])],
      "transcript": [H2['t']], "tts": [{"reps": 1, "lines": [['m' if H2.get('g', 'm') == 'm' else 'f', H2['t'], '']]}]},
     {"n": 3, "title": "Gespräch · Richtig oder Falsch", "plays": "Sie hören das Gespräch einmal.", "intro": H3['intro'],
      "items": [{"n": 16 + i, "q": q, "type": "rf", "a": a} for i, (q, a) in enumerate(H3['it'])],
      "transcript": H3['t'], "tts": [{"reps": 1, "lines": lines_tts(H3['t'])}]},
     {"n": 4, "title": "Radiodiskussion · Wer sagt was?", "plays": "Sie hören die Diskussion zweimal.", "intro": H4['intro'],
      "who": H4['who'], "items": [{"n": 23 + i, "q": q, "type": "who", "a": a} for i, (q, a) in enumerate(H4['it'])],
      "transcript": H4['t'], "tts": [{"reps": 2, "lines": lines_tts(H4['t'])}]}]
    assert len(h1items) == 10 and len(hoeren[1]['items']) == 5 and len(hoeren[2]['items']) == 7 and len(hoeren[3]['items']) == 8, idx
    assert [len(p['items']) for p in lesen] == [6, 6, 7, 7, 4], (idx, [len(p['items']) for p in lesen])
    S1, S2, S3 = src['S1'], src['S2'], src['S3']
    schreiben = [
     {"n": 1, "title": "E-Mail an einen Freund", "words": 80, "time": 20, "formal": False, "task": S1['task'], "points": S1['points'],
      "hint": "Schreiben Sie eine E-Mail (circa 80 Wörter). Schreiben Sie etwas zu allen drei Punkten. Achten Sie auf den Textaufbau (Anrede, Einleitung, Reihenfolge der Inhaltspunkte, Schluss).",
      "chips": SCH_CHIPS[1], "checks": SCH_CHECKS[1], "model": S1['model']},
     {"n": 2, "title": "Meinung im Gästebuch", "words": 80, "time": 25, "formal": False, "task": S2['task'], "post": S2['post'],
      "points": ["Meinung sagen", "Begründen", "Beispiel oder eigene Erfahrung", "Schluss"], "hint": "Schreiben Sie nun Ihre Meinung (circa 80 Wörter).",
      "chips": [("Hallo " + S2['post']['who'] + ",") if c == "Hallo …," else c for c in SCH_CHIPS[2]], "checks": SCH_CHECKS[2], "model": S2['model']},
     {"n": 3, "title": "Formelle E-Mail", "words": 40, "time": 15, "formal": True, "task": S3['task'], "points": S3['points'],
      "hint": "Schreiben Sie eine E-Mail (circa 40 Wörter). Vergessen Sie nicht die Anrede und den Gruß am Schluss.",
      "chips": SCH_CHIPS[3], "checks": SCH_CHECKS[3], "model": S3['model']}]
    return {"name": src['name'], "src": "Übungssatz (neu geschrieben im ÖSD-Format)", "lesen": lesen, "hoeren": hoeren, "schreiben": schreiben}

import random
def balance(st, idx):
    k = 0
    for p in st['lesen'] + st['hoeren']:
        for it in p['items']:
            if 'o' in it and len(it['o']) == 3 and it['a'] in 'abc':
                rnd = random.Random(idx * 1000 + it['n'] + k)
                perm = rnd.sample(range(3), 3)
                old = it['o']; corr = 'abc'.index(it['a'])
                it['o'] = [old[j] for j in perm]
                it['a'] = 'abc'[perm.index(corr)]
                k += 1

sets = [{"name": "Offizieller Modellsatz", "src": "ÖSD/Goethe Modellsatz · Originalaudio", "official": True,
         "lesen": D['lesen'], "hoeren": D['hoeren'], "schreiben": D['schreiben']}]
for f in sorted(glob.glob('sets/s*.json')):
    raw = open(f, encoding='utf-8').read()
    try:
        src = json.loads(raw)
    except json.JSONDecodeError:
        raw = raw.replace('"]},\n"ex"', '"],\n"ex"').replace('"]},\n"it"', '"],\n"it"')
        src = json.loads(raw)
        open(f, 'w', encoding='utf-8').write(raw)
    st = conv(src, f)
    balance(st, len(sets))
    sets.append(st)
D['sets'] = sets
json.dump(D, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(sets), 'sets')

# ---- Sprechen Teil 1: official + 20 scripted tasks ----
D = json.load(open('data.json', encoding='utf-8'))
s1 = D['sprechen1']
tasks = [{"title": s1['title'], "task": s1['task'], "script": s1['script'], "src": "ÖSD Modellsatz"}]
cur = None
for line in open('sets/sprechen1_more.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('## '):
        cur = {"title": line[3:].strip(), "task": "", "script": [], "src": "Übungsaufgabe"}; tasks.append(cur)
    elif cur is not None and line and not cur['task']:
        cur['task'] = line
    elif cur is not None and '|' in line:
        q, p, *opts = line.split('|')
        labs = ['Zustimmen', 'Anderer Vorschlag', 'Ergänzen']
        cur['script'].append({"q": q, "p": p, "o": [[labs[i], o.split('>')[0], o.split('>')[1]] for i, o in enumerate(opts)]})
for t in tasks[1:]:
    assert len(t['script']) == 4 and all(len(x['o']) == 3 for x in t['script']), t['title']
s1['tasks'] = tasks
json.dump(D, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(tasks), 'Sprechen-1 tasks')
