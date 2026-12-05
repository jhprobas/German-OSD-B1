import json, re
T = json.load(open('/tmp/transcripts.json'))

def paras(s):
    lines = [l.strip() for l in s.split('\n') if l.strip()]
    out = []
    for l in lines:
        newp = re.match(r'^(Nummer \d|Sie hören|[A-ZÄÖÜ][\w\.]*(\s[\w\.]+)?\s?(\+\s?Hr\. B\.)?:)', l) or not out
        if newp: out.append(l)
        else:
            if out[-1].endswith('-') and not out[-1].endswith(' -'): out[-1] = out[-1][:-1] + l
            elif out[-1].endswith(' -'): out[-1] = out[-1][:-2] + l
            else: out[-1] += ' ' + l
    return out

TR = [paras(t) for t in T]

LESEN = [
 {"n": 1, "title": "Blog · Richtig oder Falsch", "time": 10, "type": "rf",
  "intro": "Lesen Sie den Text und die Aufgaben 1 bis 6 dazu. Wählen Sie: Sind die Aussagen Richtig oder Falsch?",
  "texts": [{"head": "SusannesAlltagsBlog.at", "sub": "Donnerstag, den 23. Juni", "body": [
   "Was mir heute passiert ist, das glaubt mir keiner: Als ich zu Mittag nichts ahnend in der Küche beim Kochen stand, läutete mein Handy. Eine Frauenstimme erklärte mir, dass meine Brieftasche in der Bankfiliale abgegeben worden war und ich sie dort abholen könnte. Mir wurde ganz heiß – mir war noch gar nicht aufgefallen, dass sie fehlte. Und ich hatte ja auch noch relativ viel Bargeld eingesteckt!",
   "Schnell holte ich meine Handtasche hervor und suchte nach der Brieftasche. Es stimmte! Auch nach längerem Kramen in der Tasche konnte ich sie nicht finden. Mein Geld war tatsächlich verschwunden! Ich machte mich also auf den Weg zur Bank und überlegte, wo ich meine Brieftasche liegen gelassen hatte: Sicherlich im Supermarkt an der Kassa. Jedenfalls kam ich bei der Bank an und war schon gespannt darauf zu erfahren, wo meine Brieftasche gefunden worden war und natürlich, ob etwas fehlte.",
   "Die Bankangestellte teilte mir mit, dass ein junger Mann die Brieftasche abgegeben hatte. Er hatte sie auf dem Parkplatz vor dem Supermarkt gefunden und wollte sie eigentlich ins Fundbüro bringen – wie man es in so einem Fall eben macht. Der Weg dorthin war für ihn zu weit und so suchte er nach einer anderen Möglichkeit, mir die Brieftasche zurückzugeben. Das muss man sich einmal vorstellen: Er war so clever, dass er auf der Bankomatkarte nach meinem und dem Namen meiner Bank suchte … Die Bank würde ja die Kontaktdaten zu meinem Namen haben und könnte mich so anrufen. Er fuhr in die nächste Filiale meiner Bank und dank der Computervernetzung der Filialen konnte meine Telefonnummer schnell herausgefunden werden.",
   "Da stand ich nun mit meiner Brieftasche, die mir beim Verlassen des Supermarktes aus der Handtasche gerutscht sein muss. Zum Glück war alles noch da! Ich bin sooo froh, dass diese Episode so gut ausgegangen ist. Nun weiß ich leider gar nicht, wie ich dem ehrlichen Finder danken kann. Vielleicht liest er ja diesen Blogeintrag oder es liest ihn jemand, dem er die Geschichte erzählt hat: „Vielen, vielen Dank, lieber Finder!“ Bis bald, eure Susanne"]}],
  "example": {"q": "Zu Mittag klingelte Susannes Telefon.", "a": "R"},
  "items": [
   {"n": 1, "q": "Erst durch den Anruf bemerkte Susanne das Fehlen ihrer Brieftasche.", "a": "R", "ev": "mir war noch gar nicht aufgefallen, dass sie fehlte"},
   {"n": 2, "q": "Susanne glaubte, die Brieftasche beim Bezahlen vergessen zu haben.", "a": "R", "ev": "Sicherlich im Supermarkt an der Kassa"},
   {"n": 3, "q": "Der Finder hatte die Brieftasche ins Fundbüro gebracht.", "a": "F", "ev": "Der Weg dorthin war für ihn zu weit"},
   {"n": 4, "q": "Die Telefonnummer der Bank war in der Brieftasche.", "a": "F", "ev": "auf der Bankomatkarte nach meinem und dem Namen meiner Bank suchte"},
   {"n": 5, "q": "In Susannes Brieftasche fehlte nichts.", "a": "R", "ev": "Zum Glück war alles noch da!"},
   {"n": 6, "q": "Susanne konnte dem Finder persönlich für seine Ehrlichkeit danken.", "a": "F", "ev": "Nun weiß ich leider gar nicht, wie ich dem ehrlichen Finder danken kann"}]},
 {"n": 2, "title": "Zeitungstexte · a, b oder c", "time": 20, "type": "abc",
  "intro": "Lesen Sie die Texte aus der Presse und die Aufgaben 7 bis 12. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
  "texts": [
   {"head": "Ein Dorf für grüne Energie", "sub": "Das Dorf Feldheim in Brandenburg macht sich unabhängig von Öl und Kohle. · aus einer deutschen Zeitung", "body": [
    "Seit Kurzem deckt das Dorf seinen kompletten Strombedarf und drei Viertel des Wärmebedarfs durch moderne Energien. „Das funktioniert mithilfe einer modernen Anlage für Bio-Gas“, erklärt der Diplom-Physiker Eckhard Meier. „Da kommen Abfall von den Tieren, Getreide und Holz rein und werden erwärmt. Ein Motor verbrennt das Gas und erzeugt dabei Wärme. Der Motor treibt dann einen Generator an, der Strom produziert.“",
    "Entstanden ist die Idee des „Bio-Energiedorfs“ an der Universität Göttingen. Ziel der Wissenschaftler war es, zu zeigen, dass es möglich ist, ein Dorf komplett mit erneuerbaren Energien zu versorgen und damit einen Beitrag zum Klimaschutz zu leisten. Tatsächlich: Die Bio-Gasanlage erzeugt jährlich doppelt so viel Strom wie die Gemeinde verbraucht. Der Rest wird in das Stromnetz abgegeben und kostenlos anderen Dörfern zur Verfügung gestellt.",
    "Passt das Konzept auch für andere Dörfer? „Im Prinzip schon“, meint Eckhard Meier. Die technischen Anlagen könnten an anderen Orten genauso aufgebaut werden – der Raumbedarf ist gering. Man benötigt allerdings vor allem eines: aktive und begeisterte Einwohner!"]},
   {"head": "Tour durch Murtens Geschichte", "sub": "aus einer Schweizer Broschüre · Velo = Schweizer Standard für „Fahrrad“", "body": [
    "Mit der Rundfahrt «Zeitreise per Velo» können Touristen das Städtchen Murten und seine Geschichte sportlich neu entdecken. Die Tour startet am Bahnhof von Murten, wo die sportlichen Teilnehmer auf das eigene oder ein gemietetes Velo steigen. Die weniger sportlichen und jene, die es schon immer ausprobieren wollten, steigen aufs Elektro-Velo. Dieses kann ebenfalls am Bahnhof gemietet werden.",
    "Vom Bahnhof führt der Weg auf den historischen Hügel, wo Karl der Kühne sein Hauptquartier aufbaute, bevor sein Heer im Jahr 1476 besiegt wurde. Die Sportlichen kommen bei der Fahrt auf den Hügel ins Schwitzen, während die E-Biker ganz einfach den Elektromotor nutzen. Oben angekommen kann man die wunderbare Aussicht auf den Murtensee genießen. Nach einer kurzen Pause geht es weiter nach Merlach. Dort steht ein Denkmal für Soldaten, die in der Schlacht bei Murten 1476 umgekommen sind. Danach geht die Fahrt zum Hafen und in die Altstadt. Unterwegs erfahren die Velofahrer vieles über die Region.",
    "«Mit der Velorundfahrt für Gruppen wollen wir unser Angebot für aktive Radfahrer erweitern», sagt der Geschäftsführer von Murten Tourismus. Damit soll sowohl das Gebiet für Velo-Touristen interessant gemacht als auch der Trend zum E-Bike unterstützt werden."]}],
  "example": {"q": "Die Bio-Gasanlage …", "o": ["gehört Eckhard Meier.", "gibt es seit einem Dreivierteljahr.", "produziert Strom und Wärme."], "a": "c"},
  "items": [
   {"n": 7, "q": "In diesem Text geht es um …", "o": ["die neue Technologie von Eckhard Meier.", "die umweltfreundliche Stromproduktion in Feldheim.", "einen Studiengang an der Universität Göttingen."], "a": "b", "t": 0},
   {"n": 8, "q": "Die Wissenschaftler wollten zeigen, dass …", "o": ["ein ganzes Dorf von modernen Energien leben kann.", "eine Bio-Gasanlage mehr Strom produziert, als ein Dorf braucht.", "man größere Mengen Strom sparen kann."], "a": "a", "t": 0, "ev": "ein Dorf komplett mit erneuerbaren Energien zu versorgen"},
   {"n": 9, "q": "Damit die Idee auch in anderen Dörfern funktioniert, …", "o": ["benötigt man viel Geld.", "braucht man genug Platz für die Technik.", "muss die Bevölkerung dafür sein."], "a": "c", "t": 0, "ev": "aktive und begeisterte Einwohner"},
   {"n": 10, "q": "In diesem Text geht es darum, dass …", "o": ["die Geschichte von Murten neu erzählt wird.", "es ein neues Tourismus-Angebot gibt.", "man in Murten neue Velo-Wege bauen will."], "a": "b", "t": 1},
   {"n": 11, "q": "Für die Rundfahrt …", "o": ["braucht man ein eigenes Velo.", "muss man nicht sportlich sein.", "sollte man mit der Bahn anreisen."], "a": "b", "t": 1, "ev": "Die weniger sportlichen"},
   {"n": 12, "q": "Der Geschäftsführer von Murten Tourismus will, dass …", "o": ["es in Murten mehr Stadtführungen für Gruppen gibt.", "die Leute normale Velos statt Elektro-Velos benutzen.", "mehr Velo-Touristen in die Region kommen."], "a": "c", "t": 1, "ev": "das Gebiet für Velo-Touristen interessant gemacht"}]},
 {"n": 3, "title": "Anzeigen zuordnen", "time": 10, "type": "match",
  "intro": "Nach dem Ende Ihres Deutschkurses möchten einige Kolleginnen und Kollegen weiter Deutsch lernen. Welche Anzeige passt zu welcher Situation? Jede Anzeige nur einmal. Für eine Situation gibt es keine Anzeige: dann 0.",
  "example": {"q": "Mario möchte in Wien einen Sommersprachkurs besuchen.", "a": "i"},
  "ads": [
   ["a", "Schweizer Autoren, leicht gemacht", "Neu im Verlagsprogramm: Nach 100 Lernstunden schon literarische Kurzgeschichten, Romane und Gedichte lesen? Kein Problem! Die Reihe bietet Deutschlernern vereinfachte Originalversionen für uneingeschränktes Lesevergnügen."],
   ["b", "Trainingsprogramm Deutsch", "Sie wollen Ihre Sprachkenntnisse verbessern, haben aber keine Zeit für Kurse? Dann lernen Sie Deutsch im Internet! Unser Lernportal bietet Ihnen gratis: 10 Kurslektionen für Anfänger und Fortgeschrittene, Erklärungen zur Grammatik, alle Übungen online verfügbar."],
   ["c", "Deutsch in der Schweiz", "Unser Angebot: Intensivkurse mit 20–30 Wochenstunden, Schreibkurse (auch als Fernstudium!), Sommerkurse für Jugendliche und Erwachsene (mit Freizeitprogramm), Kurs: Deutsch im Hotel. Wir bieten nur Tageskurse an!"],
   ["d", "Job & Sprache-Net", "Wir bieten Jobs für Deutschlernende in Deutschland, Österreich und in der Schweiz. Perfektionieren Sie Ihre Sprachkenntnisse und sammeln Sie Erfahrungen in den Arbeitsbereichen Hotel und Restaurant. Dauer: bis zu 3 Monate (Juni–August). Kosten für Unterkunft und Verpflegung werden übernommen."],
   ["e", "Sprachschule ORION sucht Trainer", "Sprachschule ORION sucht engagierte Trainer und Trainerinnen (Vollzeit). Kurszeiten von 8:00–17:00 h, Niveaus A1–C1, allgemeine und berufsbezogene Sprachkurse (z. B. Deutsch für den Tourismus)."],
   ["f", "Deutsch erLesen", "Das Magazin Deutsch erLesen richtet sich an Deutschinteressierte im In- und Ausland. Es erscheint einmal im Monat und enthält aktuelle Originalartikel aus der deutschen Presse. Deutschland erfahren & Deutsch lernen!"],
   ["g", "Verlag sucht Lektor/Lektorin", "Verlag für deutsche Literatur sucht Lektor/Lektorin für die Auswahl und Korrektur von Werken junger deutscher Autoren. Unser Verlagsprogramm umfasst Romane, Gedichtbände und Hörbücher."],
   ["h", "Deutsch in Linz", "Deutsch-Intensivkurse Mo bis Fr von 9:30–13:00 h und von 14:00–17:00 h. Kurse für Berufstätige: Für Berufstätige und Vielbeschäftigte bieten wir flexible Kurszeiten an (Termine nach Wunsch)."],
   ["i", "Sprache und Kultur in Wien", "Deutschkurse ganzjährig! Spezialangebote für den Sommer."],
   ["j", "Neues Computerprogramm", "Von DIGITAL LEARNING: Für Büromanagement und Buchhaltung in englischer und deutscher Sprache. Ab sofort im Buchhandel erhältlich."]],
  "items": [
   {"n": 13, "q": "Leon möchte im Sommer im Tourismus-Bereich arbeiten, um sein Deutsch zu verbessern.", "a": "d"},
   {"n": 14, "q": "Giovanna sucht deutsche Hörbücher, damit sie unterwegs Deutsch lernen kann.", "a": "0"},
   {"n": 15, "q": "Mirjeta hat keine Zeit für einen Kurs, möchte sich aber regelmäßig über Neuigkeiten aus Deutschland informieren.", "a": "f"},
   {"n": 16, "q": "Maria möchte am Computer Deutsch lernen.", "a": "b"},
   {"n": 17, "q": "Susan liest am liebsten Literatur, wenn die Texte nicht zu schwierig sind.", "a": "a"},
   {"n": 18, "q": "Miroslav will den schriftlichen Ausdruck verbessern, weil er im Studium viel schreiben muss.", "a": "c"},
   {"n": 19, "q": "Juan kann nur am Abend einen Kurs besuchen.", "a": "h"}]},
 {"n": 4, "title": "Meinungen · Ja oder Nein", "time": 15, "type": "jn",
  "intro": "In einer Zeitschrift lesen Sie Kommentare zu einem Artikel über das Verbot von Videospielen mit viel Gewalt („Killerspiele“). Ist die Person für ein Verbot?",
  "example": {"who": "Niko, 52, Saarbrücken", "q": "Man hat bis jetzt nicht wissenschaftlich gezeigt, dass sogenannte Gewaltspiele einen Einfluss auf das Verhalten von Jugendlichen haben? So ein Blödsinn! Ist doch logisch, dass so massive Bilder die Gedanken beeinflussen! Für mich ist klar: Durch solche Spiele kann viel Unglück und Schaden entstehen, die müssen weg!", "a": "J"},
  "items": [
   {"n": 20, "who": "Stefan, 19, Graz", "q": "Ich könnte mir vorstellen, dass ein Verbot die gegenteilige Wirkung hätte, denn ein verbotenes Spiel ist doch noch interessanter als ein nicht verbotenes! Außerdem ist es gar nicht möglich, alle „Killerspiele“ abzuschaffen, weil es davon schon viel zu viele gibt. Mein Fazit: Warum „Killerspiele“ verbieten, wenn es im Endeffekt sowieso alle spielen und das Ganze gerade durch ein Verbot noch interessanter wird?", "a": "N"},
   {"n": 21, "who": "Dagmar, 23, Leipzig", "q": "Wer entscheidet letztlich darüber, welche Spiele man nicht braucht? Dürfen diese Menschen dann auch darüber entscheiden, welche Bücher, Filme oder Musik wir nicht brauchen? Viel wichtiger ist es doch, dass Kinder und Jugendliche lernen, selbst zwischen virtueller und realer Gewalt zu unterscheiden!", "a": "N"},
   {"n": 22, "who": "Kathleen, 49, Cuxhaven", "q": "„Töten auf Probe“ soll erlaubt sein? Das bedeutet: Mal schnell zu üben, wie man jemanden umbringt, ist eine Freizeitbeschäftigung. Wie zynisch kann man sein? Nicht jeder wird zum Glück zum Monster, der sich mit so viel Gewalt und Zerstörung beschäftigt. Die Einstellung dahinter ist aber Ausdruck einer unglaublichen Gleichgültigkeit. Das muss man stoppen, und zwar schnell.", "a": "J"},
   {"n": 23, "who": "Marius, 34, St. Gallen", "q": "Ich spiele sogenannte „Killerspiele“ wie CaDu seit bald drei Jahren regelmäßig. Ich habe eine kleine Tochter, eine Frau und einen Job und spiele für den Ausgleich. Nur weil es mal dazu kommt, dass einer auf dieser Welt das Spiel als Realität sieht und durchdreht, müssen dann all die anderen ein Verbot hinnehmen? Es wäre besser, die Altersbeschränkung auf 18 Jahre festzulegen und sie auch strikt einzuhalten.", "a": "N"},
   {"n": 24, "who": "Jonny, 21, Berlin", "q": "„Killerspiele“ machen schnell aggressiv und man wird davon abhängig. Außerdem besteht die Gefahr, dass jemand nicht mit solchen Spielen umgehen kann und zum Nachahmungstäter wird. Das sind nur zwei Gründe, warum man gegen diese Spiele endlich etwas tun sollte.", "a": "J"},
   {"n": 25, "who": "Robert, 18, Winterthur", "q": "In dieser Diskussion fehlt immer die genaue Kenntnis! Meistens ist es bei sogenannten „Killerspielen“ nämlich so, dass man in einem Team spielt. Ein solches Spiel stärkt also den Teamgeist. Außerdem steht die Taktik im Vordergrund und nicht eine bestimmte Methode, jemanden umzubringen. So wird das taktische bzw. logische Denken gefördert!", "a": "N"},
   {"n": 26, "who": "Marinette, 38, Frankfurt", "q": "Ich denke, dass gewisse Situationen oder Dinge einen Menschen dazu bringen können, etwas zu tun, das er sonst nicht tun würde. Das kann gerade bei sogenannten „Killerspielen“ der Fall sein. Deshalb scheint mir ein Verbot sinnvoll zu sein, auch wenn so ein Verbot allein wahrscheinlich nicht viel nützt, denn „Killerspiele“ sind ja nur eine „Inspirationsquelle“ für Gewalt.", "a": "J"}]},
 {"n": 5, "title": "Hausordnung · a, b oder c", "time": 10, "type": "abc",
  "intro": "Sie informieren sich über die Hausordnung des Dresdner Berufsbildungszentrums BZW, in dem Sie einen Kurs gebucht haben. Lesen Sie die Aufgaben 27 bis 30 und den Text dazu.",
  "texts": [{"head": "Hausordnung", "sub": "Berufsbildungszentrum BZW, Dresden", "body": [
   "Unterrichtszeiten: Die vereinbarten Unterrichtszeiten sind verbindlich. Ist die Lehrperson zehn Minuten nach Unterrichtsbeginn nicht da, informiert die Klassenvertretung das Sekretariat.",
   "Ordnung: In sämtlichen Räumen und Anlagen unserer Schule ist auf Ordnung und Sauberkeit zu achten. Schulräume, Einrichtungen und Anlagen sind sorgfältig zu benützen. Außerhalb der Unterrichtszeiten dürfen sich Lernende nicht in den Klassenräumen aufhalten. Es ist untersagt, in den Klassenräumen etwas an die Wände zu kleben oder zu schreiben und Schulmöbel in andere Räume zu bringen. Mitarbeitende und Lernende, die Schäden feststellen, melden diese dem Sekretariat.",
   "Störungen: Mitarbeitende und Lernende sorgen dafür, dass der Schulbetrieb nicht gestört wird.",
   "Alkohol- und Drogenkonsum: Der Konsum von Alkohol, illegalen Drogen sowie anderen psychoaktiven Substanzen ist auf dem gesamten Schulareal und während schulischer Veranstaltungen (einschließlich aller Pausen) verboten. In Ausnahmefällen kann die Schulleitung den Konsum von Alkohol erlauben.",
   "Rauchen: Rauchen ist nur im Freien beziehungsweise in den dafür vorgesehenen Zonen gestattet. Wir bitten darum, die aufgestellten Aschenbecher zu benutzen.",
   "Diebstahl: Es empfiehlt sich, Wertsachen und Bargeld sorgfältig aufzubewahren. Die Schule stellt den Lernenden und Mitarbeitenden kostenlos Schließfächer zur Verfügung. Für verlorene Schlüssel wird eine Gebühr von Euro 50,– erhoben. Die Schule übernimmt für Diebstähle keine Haftung.",
   "Fundgegenstände: Fundgegenstände bitte im Sekretariat abgeben.",
   "Parkplätze: Auf dem Schulareal stehen keine Gratis-Autoparkplätze zur Verfügung. Fahrräder müssen in den dafür vorgesehenen Fahrradkeller gebracht und abgeschlossen werden. Mopeds und Motorräder sind auf dem Schulareal nicht erlaubt."]}],
  "items": [
   {"n": 27, "q": "Schüler …", "o": ["dürfen keine Fahrräder mit zur Schule bringen.", "dürfen ihre Fahrräder auf den Schulhof stellen.", "müssen ihre Fahrräder in einen speziellen Raum stellen."], "a": "c", "t": 0, "ev": "Fahrräder müssen in den dafür vorgesehenen Fahrradkeller gebracht"},
   {"n": 28, "q": "Für die Klassenräume des BZW gilt:", "o": ["Schüler dürfen keine Poster aufhängen.", "Schüler müssen dort selber aufräumen.", "Schüler können dort nach dem Unterricht lernen."], "a": "a", "t": 0, "ev": "Es ist untersagt, in den Klassenräumen etwas an die Wände zu kleben"},
   {"n": 29, "q": "Um die verschließbaren Fächer benutzen zu können, muss man …", "o": ["einen Schlüssel im Sekretariat verlangen.", "einmalig 50,– Euro zahlen.", "Schüler sein oder im BZW arbeiten."], "a": "c", "t": 0, "ev": "Die Schule stellt den Lernenden und Mitarbeitenden kostenlos Schließfächer zur Verfügung"},
   {"n": 30, "q": "Das Trinken von Alkohol …", "o": ["kann von der Schulleitung genehmigt werden.", "muss der Lehrperson gemeldet werden.", "ist ohne Ausnahme verboten."], "a": "a", "t": 0, "ev": "In Ausnahmefällen kann die Schulleitung den Konsum von Alkohol erlauben"}]}
]

HOEREN = [
 {"n": 1, "title": "Fünf kurze Texte", "audio": "audio/h1.mp3", "plays": "Sie hören jeden Text zweimal.",
  "intro": "Sie hören nun fünf kurze Texte. Sie hören jeden Text zweimal. Zu jedem Text lösen Sie zwei Aufgaben. Lesen Sie zuerst das Beispiel. Dazu haben Sie 10 Sekunden Zeit.",
  "items": [
   {"n": 1, "g": "Text 1", "q": "Der Termin von Frau Stein wird verschoben.", "type": "rf", "a": "R"},
   {"n": 2, "g": "Text 1", "q": "Frau Stein soll …", "o": ["die Chipkarte mitbringen.", "zehn Euro bezahlen.", "zurückrufen."], "a": "c"},
   {"n": 3, "g": "Text 2", "q": "Herr Thomas informiert Frau Brahms über neue Versicherungstarife.", "type": "rf", "a": "F"},
   {"n": 4, "g": "Text 2", "q": "Herr Thomas …", "o": ["möchte, dass Frau Brahms einen neuen Vertrag abschließt.", "braucht Zeugnisse von Frau Brahms.", "ruft später noch einmal an."], "a": "b"},
   {"n": 5, "g": "Text 3", "q": "Sie hören Veranstaltungstipps für München.", "type": "rf", "a": "F"},
   {"n": 6, "g": "Text 3", "q": "Auf der Autobahn gibt es Stau wegen …", "o": ["einer Baustelle.", "des Berufsverkehrs.", "eines Unfalls."], "a": "c"},
   {"n": 7, "g": "Text 4", "q": "Sie hören eine Information für eine Reisegruppe.", "type": "rf", "a": "F"},
   {"n": 8, "g": "Text 4", "q": "Welcher Zug fällt aus? Der Zug nach …", "o": ["Bern.", "Genf.", "Lausanne."], "a": "b"},
   {"n": 9, "g": "Text 5", "q": "Das Wetter wird im Osten Deutschlands besser.", "type": "rf", "a": "F"},
   {"n": 10, "g": "Text 5", "q": "Vorausgesagt werden …", "o": ["Gewitter an der Elbe.", "Temperaturen unter 10 Grad.", "starke Regenfälle im Westen."], "a": "a"}]},
 {"n": 2, "title": "Führung im Museum", "audio": "audio/h2.mp3", "plays": "Sie hören den Text einmal.",
  "intro": "Sie nehmen an einer Führung durch das Münchner Stadtmuseum teil. Sie hören den Text einmal. Lesen Sie jetzt die Aufgaben 11 bis 15. Dazu haben Sie 60 Sekunden Zeit.",
  "items": [
   {"n": 11, "q": "Das Museum ist …", "o": ["sehr voll.", "teilweise geschlossen.", "ziemlich leer."], "a": "c"},
   {"n": 12, "q": "Was zeigt der Museumsführer den Touristen?", "o": ["alle Ausstellungen", "die Hauptausstellung", "die Sonderausstellungen"], "a": "b"},
   {"n": 13, "q": "Wo ist der Treffpunkt am Nachmittag?", "o": ["am Eingang", "an der Garderobe", "im Café"], "a": "a"},
   {"n": 14, "q": "Die Ausstellung beschäftigt sich mit …", "o": ["dem Oktoberfest.", "der bayrischen Küche.", "der Geschichte Münchens."], "a": "c"},
   {"n": 15, "q": "Der Museumsführer empfiehlt den Teilnehmern einen …", "o": ["Restaurantbesuch.", "Cafébesuch.", "Biergartenbesuch."], "a": "c"}]},
 {"n": 3, "title": "Gespräch an der Bushaltestelle", "audio": "audio/h3.mp3", "plays": "Sie hören das Gespräch einmal.",
  "intro": "Sie sind an einer Bushaltestelle und hören, wie sich ein Mann und eine Frau über ein Fest unterhalten. Sie hören das Gespräch einmal. Sind die Aussagen Richtig oder Falsch?",
  "items": [
   {"n": 16, "q": "Bei dem Fest wurde der Geburtstag von Annas Mann gefeiert.", "type": "rf", "a": "F"},
   {"n": 17, "q": "Nadia ist vom Haus der Gastgeber begeistert.", "type": "rf", "a": "R"},
   {"n": 18, "q": "Nadia arbeitet beim Fernsehen.", "type": "rf", "a": "F"},
   {"n": 19, "q": "Das Essen war ausgezeichnet.", "type": "rf", "a": "R"},
   {"n": 20, "q": "Nadia hat zusammen mit dem Musiker gespielt.", "type": "rf", "a": "F"},
   {"n": 21, "q": "Nadia hat auch Jazz gespielt.", "type": "rf", "a": "F"},
   {"n": 22, "q": "Das Fest dauerte bis nach 12 Uhr nachts.", "type": "rf", "a": "R"}]},
 {"n": 4, "title": "Radiodiskussion · Wer sagt was?", "audio": "audio/h4.mp3", "plays": "Sie hören die Diskussion zweimal.",
  "intro": "Der Moderator der Radiosendung „Diskussion am Abend“ diskutiert mit den Eltern Dana Schneider und Florian Bader zum Thema „Sollen kleine Kinder in die Kinderkrippe gehen?“. Wer sagt was?",
  "who": ["Moderator", "Dana Schneider", "Florian Bader"],
  "items": [
   {"n": 23, "q": "Kinder lernen soziales Verhalten erst ab einem bestimmten Alter.", "type": "who", "a": "b"},
   {"n": 24, "q": "Für den Erfolg im Beruf ist es wichtig, immer zu arbeiten.", "type": "who", "a": "c"},
   {"n": 25, "q": "Es ist möglich, Kinder zu haben und auch zu arbeiten.", "type": "who", "a": "c"},
   {"n": 26, "q": "In der Krippe lernen Kinder andere Dinge als zu Hause.", "type": "who", "a": "a"},
   {"n": 27, "q": "In Krippen müssen Erzieherinnen viele Kinder gleichzeitig betreuen.", "type": "who", "a": "b"},
   {"n": 28, "q": "Kinder sollen lernen, sich auch mal alleine zu beschäftigen.", "type": "who", "a": "c"},
   {"n": 29, "q": "Manche Kindertagesstätten haben zu wenig Geld.", "type": "who", "a": "c"},
   {"n": 30, "q": "Auch Familien mit wenig Geld sollen Kinder haben können.", "type": "who", "a": "b"}]}
]
for h, tr in zip(HOEREN, TR): h["transcript"] = tr

SCHREIBEN = [
 {"n": 1, "title": "E-Mail an einen Freund", "words": 80, "time": 20, "formal": False,
  "task": "Sie haben vor einer Woche Ihren Geburtstag gefeiert. Eine Freundin / Ein Freund von Ihnen konnte nicht zu Ihrer Feier kommen, weil sie / er krank war.",
  "points": ["Beschreiben Sie: Wie war die Feier?", "Begründen Sie: Welches Geschenk finden Sie besonders toll und warum?", "Machen Sie einen Vorschlag für ein Treffen."],
  "hint": "Schreiben Sie eine E-Mail (circa 80 Wörter). Schreiben Sie etwas zu allen drei Punkten. Achten Sie auf den Textaufbau (Anrede, Einleitung, Reihenfolge der Inhaltspunkte, Schluss).",
  "chips": ["Liebe Sara,", "wie geht es dir? Hoffentlich bist du wieder gesund.", "Die Feier war wirklich schön.", "Wir haben … und …", "Am besten hat mir … gefallen, weil …", "Hast du Lust, am Samstag … ?", "Wie wäre es mit …?", "Ich freue mich auf deine Antwort.", "Liebe Grüße\nJahid"],
  "checks": [["Anrede (Liebe/Lieber …)", ["liebe ", "lieber ", "hallo "]], ["Feier beschrieben", ["feier", "party", "gefeiert"]], ["Geschenk + Grund (weil/denn)", ["weil", "denn"]], ["Vorschlag (Lust, wäre, wollen wir)", ["lust", "wäre", "wollen wir", "können wir", "treffen"]], ["Gruß am Schluss", ["grüße", "bis bald", "tschüss"]]],
  "model": "Liebe Sara,\nwie geht es dir? Ich hoffe, du bist wieder gesund. Schade, dass du nicht zu meiner Feier kommen konntest! Wir waren ungefähr fünfzehn Leute, haben zusammen gegrillt und bis Mitternacht getanzt. Das schönste Geschenk war ein Kochbuch von meiner Schwester, weil ich gern neue Rezepte ausprobiere. Am Sonntag habe ich schon den ersten Kuchen gebacken. Hast du Lust, nächsten Samstag zu mir zu kommen? Dann essen wir zusammen Kuchen und ich zeige dir die Fotos.\nLiebe Grüße\nJahid"},
 {"n": 2, "title": "Meinung im Gästebuch", "words": 80, "time": 25, "formal": False,
  "task": "Sie haben im Fernsehen eine Diskussionssendung zum Thema „Persönliche Kontakte und Internet“ gesehen. Im Online-Gästebuch der Sendung finden Sie folgende Meinung:",
  "post": {"who": "Tanja", "when": "15.01. · 16:55 Uhr", "text": "Ich finde es schlimm, dass persönliche Treffen immer seltener werden. Freunde wohnen oft sehr weit auseinander. Und da ist man dann schon froh über das Internet. Aber Kontakte im Internet können doch persönliche Treffen nicht ersetzen!"},
  "points": ["Meinung sagen", "Begründen", "Beispiel oder eigene Erfahrung", "Schluss"],
  "hint": "Schreiben Sie nun Ihre Meinung (circa 80 Wörter).",
  "chips": ["Hallo Tanja,", "ich bin (nicht) deiner Meinung.", "Meiner Meinung nach …", "Einerseits …, andererseits …", "weil …", "Zum Beispiel …", "Bei mir ist es so: …", "Deshalb finde ich, dass …"],
  "checks": [["Meinung klar gesagt", ["meiner meinung", "ich finde", "ich denke", "ich glaube", "deiner meinung"]], ["Begründung (weil, denn, deshalb)", ["weil", "denn", "deshalb", "darum"]], ["Beispiel oder Erfahrung", ["zum beispiel", "z. b.", "bei mir", "ich selbst", "meine familie"]], ["Schluss", ["deshalb finde", "insgesamt", "zum schluss", "also"]]],
  "model": "Hallo Tanja,\nich bin nur teilweise deiner Meinung. Natürlich sind persönliche Treffen wichtig, weil man sich dabei besser versteht und gemeinsam etwas unternehmen kann. Aber das Internet hilft auch sehr. Meine Familie wohnt zum Beispiel in Bangladesch, und ich kann trotzdem jeden Tag per Video mit ihnen sprechen. Ohne Internet wäre der Kontakt viel schwieriger. Einerseits ersetzt ein Videoanruf keine Umarmung, andererseits ist er besser als gar kein Kontakt. Deshalb finde ich, dass beides wichtig ist."},
 {"n": 3, "title": "Formelle E-Mail", "words": 40, "time": 15, "formal": True,
  "task": "Ihre Kursleiterin, Frau Müller, hat Sie zu einem Gespräch über Ihre persönlichen Lernziele eingeladen. Zu dem Termin können Sie aber nicht kommen.",
  "points": ["Entschuldigen Sie sich höflich.", "Berichten Sie, warum Sie nicht kommen können."],
  "hint": "Schreiben Sie eine E-Mail (circa 40 Wörter). Vergessen Sie nicht die Anrede und den Gruß am Schluss.",
  "chips": ["Sehr geehrte Frau Müller,", "vielen Dank für Ihre Einladung zum Gespräch.", "Leider kann ich am … nicht kommen,", "weil ich an diesem Tag arbeiten muss.", "Es tut mir sehr leid.", "Könnten wir vielleicht einen anderen Termin finden?", "Mit freundlichen Grüßen\nJahid Hasan"],
  "checks": [["Anrede: Sehr geehrte Frau Müller", ["sehr geehrte frau"]], ["Entschuldigung", ["leid", "entschuldig"]], ["Grund (weil, denn, da)", ["weil", "denn", "da ich"]], ["Gruß: Mit freundlichen Grüßen", ["freundlichen grüßen"]]],
  "model": "Sehr geehrte Frau Müller,\nvielen Dank für Ihre Einladung zum Gespräch über meine Lernziele. Leider kann ich am Donnerstag nicht kommen, weil ich an diesem Tag lange arbeiten muss. Es tut mir sehr leid. Könnten wir vielleicht einen anderen Termin finden? Am Montag oder Dienstag habe ich Zeit.\nMit freundlichen Grüßen\nJahid Hasan"}
]

SPRECHEN1 = {
 "title": "Besuch im Krankenhaus und Hilfe planen",
 "task": "Ein Teilnehmer aus dem Deutschkurs hatte einen Unfall und liegt im Krankenhaus. Diese Woche möchten Sie ihn besuchen und ein Geschenk von der ganzen Gruppe mitbringen. Nächste Woche kann er das Krankenhaus verlassen. Da er allein lebt, wird er Hilfe brauchen. Überlegen Sie, wie Sie ihn unterstützen können.",
 "script": [
  {"q": "Wann besuchen?", "p": "Wann wollen wir ihn im Krankenhaus besuchen? Wie wäre es mit Mittwochnachmittag?", "o": [["Zustimmen", "Ja, gute Idee. Am Mittwoch habe ich ab drei Uhr Zeit.", "Mittwoch, 15 Uhr"], ["Anderer Vorschlag", "Mittwoch passt mir leider nicht. Wie wäre es mit Donnerstag um fünf?", "Donnerstag, 17 Uhr"]]},
  {"q": "Wie hinkommen?", "p": "Okay. Und wie kommen wir hin? Ich könnte mit dem Auto fahren.", "o": [["Zustimmen", "Super, dann fahren wir zusammen. Wo treffen wir uns?", "mit dem Auto"], ["Zweifel", "Das ist nett, aber dort gibt es kaum Parkplätze. Nehmen wir lieber den Bus?", "mit dem Bus"]]},
  {"q": "Was mitnehmen?", "p": "Was sollen wir mitbringen? Blumen vielleicht?", "o": [["Vorschlag", "Blumen sind schön. Wir könnten auch ein Buch und eine Karte von der ganzen Gruppe kaufen.", "Blumen, Buch, Karte"], ["Ablehnen", "Ich glaube, Blumen sind nicht so praktisch. Was hältst du von Obst und Zeitschriften?", "Obst, Zeitschriften"]]},
  {"q": "Wie helfen?", "p": "Und nächste Woche? Er lebt ja allein. Wie können wir ihm helfen?", "o": [["Vorschlag", "Ich schlage vor, dass ich ihn vom Krankenhaus abhole und du für ihn einkaufst.", "abholen + einkaufen"], ["Kompromiss", "Wir könnten einen Plan machen: Jeden Tag hilft eine andere Person aus dem Kurs.", "Plan für die Gruppe"]]}],
 "more": [
  ["DVD-Abend mit Mitschülern", "Film – welchen? · Wo und wann? · Was mitbringen? · Hilfe beim Aufräumen"],
  ["Überraschungsparty für eine Freundin", "Wann? · Wo? · Was mitbringen? · Was schenken?"],
  ["Kochaktion für eine Abschiedsparty (ca. 30 Leute)", "Was kochen? · Wo und wann? · Was besorgen? · Wer übernimmt was?"],
  ["Klassenfahrt im Frühling (5 Tage)", "Wohin? · Wie reisen? · Wo übernachten? · Programm? · Kosten?"],
  ["Gemeinsam für einen schwierigen Test lernen", "Wer? · Wo? · Wann? · Was lernen? · Was mitbringen?"],
  ["Auf die Tochter der Nachbarin aufpassen", "Schule · Hausaufgaben · Essen · Notfall · Abendprogramm"],
  ["Klassenraum verschönern", "Was? · Wann? · Welches Material? · Wer macht was?"],
  ["Deutsche Schulklasse besucht Ihre Stadt", "Sehenswürdigkeiten · Verkehrsmittel · Freizeit · Abendprogramm"],
  ["Einem Nachbarn beim Umzug helfen", "Transport · Packen · Alte Möbel · Adressänderung"],
  ["Der Oma beim Computerkauf helfen", "Informationen · Wo kaufen? · Installation · Erklären"],
  ["Wochenendausflug", "Wann fahren? · Wie hinkommen? · Was mitnehmen? · Kosten?"],
  ["Filmabend", "Welcher Film? · Wo? · Essen und Getränke · Wie lange?"],
  ["Museumsbesuch", "Welches Museum? · Wie hinkommen? · Tickets · Danach?"],
  ["Wohltätigkeitsveranstaltung", "Ort · Wie Geld sammeln? · Programm · Werbung"],
  ["Fahrgemeinschaft zur Arbeit", "Treffpunkt · Wer fährt wann? · Kosten · Fahrplan"],
  ["Wandertour", "Wann? · Wohin? · Was mitnehmen? · Anreise"],
  ["Interkulturelles Treffen", "Ort · Essen · Programm · Wer macht was?"],
  ["Sprachtandem", "Sprachen · Ort · Wie oft? · Material · Themen"],
  ["Sportturnier", "Ort · Welche Sportart? · Teams · Preise"],
  ["Kochkurs", "Wann? · Wo? · Was kochen? · Kosten"]]}

SPRECHEN2 = {
 "topics": [
  {"t": "Brauchen Kinder Mobiltelefone?", "src": "ÖSD Modellsatz, Thema 1"},
  {"t": "Sehen Kinder zu viel fern?", "src": "ÖSD Modellsatz, Thema 2"}],
 "more": ["Ohne Auto leben", "Ausbildung oder Studium", "Auswanderung", "Bio-Essen", "Computerspiele", "Einkaufen im Internet", "Extremsport", "Fertigessen", "Fremdsprachen lernen", "Große Liebe im Internet", "Haustiere", "Kinder und Handy", "Leben auf dem Land oder in der Stadt", "Luftverschmutzung", "Neu oder gebraucht kaufen", "Öffentliche Verkehrsmittel", "Rauchverbot im Restaurant", "Reisen", "Soziale Netzwerke", "Sport treiben", "Sprachen lernen mit dem Computer", "Zusammenleben in einer WG", "Hotel Mama", "Fitnessstudio", "Kochunterricht für Kinder", "Lernen mit Partner", "Alltag ohne Fernsehen", "Urlaub mit Freunden oder Eltern", "Urlaub am Meer oder in den Bergen", "Ganztagsschulen", "Taschengeld", "Mit 18 allein wohnen", "Kinder und Musikinstrumente", "Mode und „cool sein“"],
 "slides": [
  ["Thema und Aufbau", "Stellen Sie Ihr Thema vor. Erklären Sie den Inhalt und die Struktur Ihrer Präsentation.",
   ["Ich möchte Ihnen heute das Thema „{T}“ vorstellen.", "Dieses Thema ist heute sehr wichtig, weil viele Menschen darüber diskutieren.", "Zuerst erzähle ich von meinen Erfahrungen, dann von der Situation in meinem Heimatland.", "Danach nenne ich Vor- und Nachteile und sage meine Meinung."]],
  ["Meine Erfahrungen", "Berichten Sie von Ihrer Situation oder einem Erlebnis im Zusammenhang mit dem Thema.",
   ["Meine persönlichen Erfahrungen mit diesem Thema sind …", "Ich persönlich …", "Früher …, heute …", "Ein Beispiel aus meinem Leben: …"]],
  ["In meinem Heimatland", "Berichten Sie von der Situation in Ihrem Heimatland und geben Sie Beispiele.",
   ["In Bangladesch ist die Situation so: …", "Bei uns in Dhaka …", "Ich möchte Ihnen ein Beispiel aus meinem Heimatland nennen: …"]],
  ["Vor- und Nachteile, Meinung", "Nennen Sie die Vor- und Nachteile und sagen Sie dazu Ihre Meinung. Geben Sie auch Beispiele.",
   ["Ein großer Vorteil ist, dass …", "Ein weiterer Vorteil ist …", "Ein Nachteil ist aber, dass …", "Meiner Meinung nach …", "Ich finde, die Vorteile überwiegen, aber man sollte …"]],
  ["Abschluss und Dank", "Beenden Sie Ihre Präsentation und bedanken Sie sich bei den Zuhörerinnen und Zuhörern.",
   ["Damit komme ich zum Schluss.", "Das war meine Präsentation.", "Vielen Dank für Ihre Aufmerksamkeit!", "Haben Sie Fragen?"]]]}

SPRECHEN3 = [
 ["a", "Rückmeldung geben", "Was hat Ihnen gefallen? Was war neu oder interessant?", ["Vielen Dank für Ihre Präsentation. Das Thema war sehr interessant.", "Besonders interessant fand ich, dass …", "Das war für mich neu. Bei uns ist es ähnlich.", "Ihre Präsentation war sehr gut strukturiert."]],
 ["b", "Eine Frage stellen", "Bereiten Sie die Frage vor, während der Partner spricht.", ["Wie ist das bei Ihnen persönlich?", "Was würden Sie einem Freund raten?", "Glauben Sie, dass sich das in Zukunft ändert?", "Können Sie noch ein Beispiel nennen?"]],
 ["c", "Auf Fragen antworten", "Kurz Zeit gewinnen, dann antworten.", ["Das ist eine gute Frage. Ich denke, …", "Darüber habe ich noch nicht nachgedacht, aber vielleicht …", "Wie ich schon gesagt habe, …", "Da bin ich mir nicht ganz sicher, aber …"]]]

REDEMITTEL = [
 {"id": "s1", "name": "Sprechen 1", "intro": "Gemeinsam etwas planen: Vorschläge machen, reagieren, gemeinsam entscheiden.", "groups": [
  ["Vorschlagen", "suggest", [["Wie wäre es, wenn wir am Samstag fahren?", "How about going on Saturday?"], ["Ich schlage vor, dass wir Blumen mitbringen.", "I suggest we bring flowers."], ["Was hältst du davon, wenn …?", "What do you think about …?"], ["Wir könnten auch …", "We could also …"], ["Ich habe eine Idee: …", "I have an idea: …"]]],
  ["Zustimmen", "agree", [["Das ist eine gute Idee. Dazu könnten wir noch …", "Good idea. We could also …"], ["Damit bin ich einverstanden.", "I agree with that."], ["Das finde ich super!", "I think that's great!"], ["Du hast recht. Dann …", "You're right. Then …"]]],
  ["Zweifel und Ablehnen", "doubt, disagree politely", [["Das finde ich nicht so gut. Ich habe eine andere Idee.", "I don't think that's good. I have another idea."], ["Vielleicht wäre es besser, wenn …", "Maybe it would be better if …"], ["Das ist zwar eine gute Idee, aber …", "That is a good idea, but …"], ["Es tut mir leid, aber da bin ich anderer Meinung.", "I'm sorry, but I disagree."]]],
  ["Entscheiden", "decide", [["Als Kompromiss schlage ich vor, dass …", "As a compromise I suggest …"], ["Also, dann machen wir es so: …", "So, let's do it like this: …"], ["Gut, dann ist alles geplant.", "Good, then everything is planned."]]]]},
 {"id": "s2", "name": "Sprechen 2", "intro": "Ein Thema präsentieren: fünf Folien in fester Reihenfolge.", "groups": [
  ["Folie 1 · Thema und Aufbau", "intro + structure", [["Mein Thema ist …", "My topic is …"], ["Zuerst erzähle ich von meinen Erfahrungen.", "First I'll talk about my experiences."], ["Danach spreche ich über die Situation in meinem Heimatland.", "Then I'll talk about my home country."], ["Zum Schluss nenne ich Vor- und Nachteile und meine Meinung.", "Finally, pros, cons and my opinion."]]],
  ["Folie 2 · Erfahrungen", "own experience", [["Ich persönlich habe … erlebt.", "I personally experienced …"], ["Früher …, heute …", "In the past …, today …"]]],
  ["Folie 3 · Heimatland", "home country", [["In meinem Heimatland ist es so, dass …", "In my home country …"], ["Ich möchte Ihnen ein Beispiel nennen: …", "Let me give you an example: …"]]],
  ["Folie 4 · Vor- und Nachteile, Meinung", "pros, cons, opinion", [["Ein großer Vorteil ist, dass …", "A big advantage is that …"], ["Ein Nachteil ist aber, dass …", "A disadvantage, however, is that …"], ["Meiner Meinung nach …", "In my opinion …"], ["Einerseits …, andererseits …", "On the one hand …, on the other …"]]],
  ["Folie 5 · Schluss", "closing", [["Damit komme ich zum Schluss.", "That brings me to the end."], ["Vielen Dank für Ihre Aufmerksamkeit!", "Thank you for your attention!"], ["Haben Sie Fragen?", "Do you have any questions?"]]]]},
 {"id": "s3", "name": "Sprechen 3", "intro": "Rückmeldung geben, eine Frage stellen, Fragen beantworten.", "groups": [[g[1], g[2], [[p, ""] for p in g[3]]] for g in SPRECHEN3]},
 {"id": "sch", "name": "Schreiben", "intro": "Anrede, Einleitung, Inhaltspunkte, Schluss. Informell (du) und formell (Sie).", "groups": [
  ["Anrede", "greeting", [["Liebe Sara, / Lieber Tom,", "informal"], ["Hallo Tanja,", "forum, informal"], ["Sehr geehrte Frau Müller,", "formal"], ["Sehr geehrte Damen und Herren,", "formal, name unknown"]]],
  ["Einleitung", "opening", [["Wie geht es dir? Ich hoffe, gut!", "informal"], ["Danke für deine Nachricht.", "informal"], ["Vielen Dank für Ihre Einladung.", "formal"]]],
  ["Sich entschuldigen", "apologise", [["Es tut mir sehr leid, aber …", "I'm very sorry, but …"], ["Leider kann ich am … nicht kommen, weil …", "Unfortunately I can't come on …"]]],
  ["Vorschlag machen", "suggest", [["Hast du Lust, …?", "Do you feel like …?"], ["Wollen wir uns am … treffen?", "Shall we meet on …?"], ["Könnten wir einen anderen Termin finden?", "Could we find another date? (formal)"]]],
  ["Meinung", "opinion", [["Ich bin (nicht) deiner Meinung, weil …", "I (don't) agree, because …"], ["Meiner Meinung nach …", "In my opinion …"], ["Deshalb finde ich, dass …", "That's why I think …"]]],
  ["Schluss", "closing", [["Ich freue mich auf deine Antwort.", "informal"], ["Liebe Grüße / Viele Grüße", "informal"], ["Mit freundlichen Grüßen", "formal"]]]]},
 {"id": "les", "name": "Lesen-Signale", "intro": "Wörter, die in Lesen Teil 4 Zustimmung oder Ablehnung zeigen.", "groups": [
  ["Für ein Verbot (Ja)", "in favour", [["Ein Verbot scheint mir sinnvoll zu sein.", "A ban seems sensible to me."], ["Die müssen weg!", "They have to go!"], ["Das muss man stoppen.", "That must be stopped."], ["Ich kann dem nur zustimmen.", "I can only agree."]]],
  ["Gegen ein Verbot (Nein)", "against", [["Warum verbieten, wenn …?", "Why ban it if …?"], ["Es wäre besser, …", "It would be better to …"], ["So ein Unsinn!", "What nonsense!"], ["Es ist nicht bewiesen, dass …", "It is not proven that …"]]]]}]

sp = json.load(open('/home/claude/vocab/spektrum_b1plus_wendungen.json'))
WEND = [[w.get('de', ''), w.get('en', ''), w.get('section', '')] for w in sp if w.get('de')]

data = {"lesen": LESEN, "hoeren": HOEREN, "schreiben": SCHREIBEN, "sprechen1": SPRECHEN1, "sprechen2": SPRECHEN2, "sprechen3": SPRECHEN3, "redemittel": REDEMITTEL, "wendungen": WEND,
        "conv": {"30": 100, "29": 97, "28": 93, "27": 90, "26": 87, "25": 83, "24": 80, "23": 77, "22": 73, "21": 70, "20": 67, "19": 63, "18": 60, "17": 57, "16": 53, "15": 50, "14": 47, "13": 43, "12": 40, "11": 37, "10": 33, "9": 30, "8": 27, "7": 23, "6": 20, "5": 17, "4": 13, "3": 10, "2": 7, "1": 3, "0": 0}}
json.dump(data, open('data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ok', len(WEND), [len(p) for p in TR])
print(TR[3][:3])
