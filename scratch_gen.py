import pathlib, json, re

def create_md(rel_path, text):
    p = pathlib.Path(rel_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.strip().encode("utf-8") + b"\n")
    print(f"Written: {p.as_posix()}")

# 1. MOCs & Narratives
create_md("50-MOC/Alpentektonik und Geodynamik.md", """---
type: moc
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
- meta/moc
summary: "Maps of Content zur Alpentektonik: Kollisionsgebirge, Tethys-Ozeane, Deckenstapel und geodynamische Evolution der Alpen."
Rel_AI: 1
Rel_User:
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
---

# Alpentektonik und Geodynamik

Navigations-Hub f?r die tektonische und geodynamische Evolution der Alpen basierend auf der Vorlesung von N. Froitzheim.

## ?bergeordnete Konzepte & Orogenese
- [[40-Permanent/Alpine Orogenese|Alpine Orogenese]] ? Gesamt?berblick vom Jura bis Rezent ([[10-Raw/Alpen.pdf#page=2|Q1]])
- [[40-Permanent/Kollisionsgebirge|Kollisionsgebirge]] ? Kontinent-Kontinent-Kollision Adria vs. Europa ([[10-Raw/Alpen.pdf#page=2|Q1]])
- [[40-Permanent/Deckengebirge|Deckengebirge]] ? Prinzip des gro?r?umigen Deckenbaus ([[10-Raw/Alpen.pdf#page=2|Q1]])
- [[40-Permanent/Eo-Alpine Orogenese|Eo-Alpine Orogenese]] ? Kretazische Gebirgsbildungsphase ([[10-Raw/Alpen.pdf#page=10|Q1]])

## Pal?ogeographie & Ozeanbecken
- [[40-Permanent/Meliata-Ozean|Meliata-Ozean]] ? Triassisch-jurassischer Tethysarm im Osten ([[10-Raw/Alpen.pdf#page=9|Q1]])
- [[40-Permanent/Piemont-Ligurischer Ozean|Piemont-Ligurischer Ozean]] ? S?dpenninischer Ozean ([[10-Raw/Alpen.pdf#page=10|Q1]])
- [[40-Permanent/Valais-Ozean|Valais-Ozean]] ? Nordpenninischer Ozean ([[10-Raw/Alpen.pdf#page=11|Q1]])
- [[40-Permanent/Brian?onnais-Mikrokontinent|Brian?onnais-Mikrokontinent]] ? Mittelpenninische Schwelle ([[10-Raw/Alpen.pdf#page=11|Q1]])
- [[40-Permanent/Adriatische Platte|Adriatische Platte]] ? Der s?dliche Kollisionspartner ([[10-Raw/Alpen.pdf#page=2|Q1]])
- [[40-Permanent/Ophiolith|Ophiolith]] ? Ozeanboden-Relikte und Suturen ([[10-Raw/Alpen.pdf#page=2|Q1]])

## Hauptstrukturen & Grenzzonen
- [[40-Permanent/Periadriatische Naht|Periadriatische Naht]] ? Die Hauptnahtstelle zwischen Ost- und S?dalpen ([[10-Raw/Alpen.pdf#page=7|Q1]])
- [[40-Permanent/S?dalpen|S?dalpen]] ? S?dvergentes Orogen s?dlich der Periadriatischen Naht ([[10-Raw/Alpen.pdf#page=7|Q1]])
- [[40-Permanent/Molassebecken|Molassebecken]] ? N?rdliches Vorlandbecken ([[10-Raw/Alpen.pdf#page=3|Q1]])
- [[40-Permanent/Po-Becken|Po-Becken]] ? S?dliches Vorlandbecken ([[10-Raw/Alpen.pdf#page=2|Q1]])
- [[40-Permanent/Pannonisches Beckensystem|Pannonisches Beckensystem]] ? Mioz?nes Backarc-Dehnungsbecken ([[10-Raw/Alpen.pdf#page=2|Q1]])
- [[40-Permanent/Lateral Extrusion|Lateral Extrusion]] ? Mioz?ne Ostdrift der Ostalpen ([[10-Raw/Alpen.pdf#page=7|Q1]])

## Argumentationsstr?nge & Synthesen
- [[30-Narrative/Die Alpine Orogenese und die tektonische Deckenstruktur der Ostalpen]]
- [[30-Narrative/Der pal?ogeographische Zerfall und Schluss der Tethys im alpinen Raum]]
- [[30-Narrative/Die mioz?ne Ost-Extrusion und die Entstehung der alpinen L?ngst?ler]]
""")

create_md("50-MOC/Ostalpiner Deckenstapel.md", """---
type: moc
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
- meta/moc
summary: "Maps of Content zum ostalpinen Deckenstapel: N?rdliche Kalkalpen, Zentralostalpin, Unterostalpin und penninische Fenster."
Rel_AI: 1
Rel_User:
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
---

# Ostalpiner Deckenstapel

Navigations-Hub f?r die Einheiten, Stratigraphie und Tektonik des Ostalpins.

## Gliederung des Ostalpins
- [[40-Permanent/N?rdliche Kalkalpen|N?rdliche Kalkalpen]] ? Oberostalpiner Sedimentdeckenstapel ([[10-Raw/Alpen.pdf#page=13|Q1]])
- [[40-Permanent/Zentralostalpin|Zentralostalpin]] ? Metamorphes Grundgebirgskristallin ([[10-Raw/Alpen.pdf#page=17|Q1]])
- [[40-Permanent/Unterostalpin|Unterostalpin]] ? ?bergangszone zum Penninikum ([[10-Raw/Alpen.pdf#page=18|Q1]])
- [[40-Permanent/Grauwackenzone|Grauwackenzone]] ? Pal?ozoisches Basisdach der Kalkalpen ([[10-Raw/Alpen.pdf#page=13|Q1]])

## N?rdliche Kalkalpen (NKA) ? Decken & Stratigraphie
- [[40-Permanent/Bajuvarikum|Bajuvarikum]] ? Tiefste NKA-Decke ([[10-Raw/Alpen.pdf#page=14|Q1]])
  - [[40-Permanent/Allg?u-Decke|Allg?u-Decke]] & [[40-Permanent/Lechtal-Decke|Lechtal-Decke]]
- [[40-Permanent/Tirolikum|Tirolikum]] ? Hauptdeckeneinheit der NKA ([[10-Raw/Alpen.pdf#page=14|Q1]])
  - [[40-Permanent/Staufen-H?llengebirgs-Decke|Staufen-H?llengebirgs-Decke]] & [[40-Permanent/Totengebirgs-Decke|Totengebirgs-Decke]]
- [[40-Permanent/Juvavikum|Juvavikum]] ? H?chster NKA-Deckenkomplex ([[10-Raw/Alpen.pdf#page=14|Q1]])
  - [[40-Permanent/Hallst?tter Decke|Hallst?tter Decke]] & [[40-Permanent/Dachstein-Decke|Dachstein-Decke]]
- [[40-Permanent/Haselgebirge (Oberostalpin)|Haselgebirge]] ? Evaporitischer Abscherhorizont an der Basis ([[10-Raw/Alpen.pdf#page=13|Q1]])
- Leitgesteine: [[40-Permanent/Hauptdolomit|Hauptdolomit]], [[40-Permanent/Dachsteinkalk|Dachsteinkalk]], [[40-Permanent/Wettersteinkalk|Wettersteinkalk]], [[40-Permanent/K?ssener Schichten|K?ssener Schichten]], [[40-Permanent/Partnach-Schichten|Partnach-Schichten]]
- [[40-Permanent/Gosau-Gruppe|Gosau-Gruppe]] ? Syn- bis post-orogene Sedimentation ([[10-Raw/Alpen.pdf#page=15|Q1]])

## Penninische Fenster & Relikte
- [[40-Permanent/Tauernfenster|Tauernfenster]] ? Penninisches/Unterostalpines Fenster ([[10-Raw/Alpen.pdf#page=7|Q1]])
- [[40-Permanent/Engadiner Fenster|Engadiner Fenster]] ? Unterengadiner Fenster ([[10-Raw/Alpen.pdf#page=7|Q1]])
- [[40-Permanent/Rechnitzer Fenster|Rechnitzer Fenster]] ? Fenster am Ostalpenrand ([[10-Raw/Alpen.pdf#page=7|Q1]])
- [[40-Permanent/Glockner-Decke|Glockner-Decke]] ? Ophiolithdecke des Tauernfensters ([[10-Raw/Alpen.pdf#page=10|Q1]])
- [[40-Permanent/Zentralgneis|Zentralgneis]] ? Variszische Plutonkerne im Tauernfenster ([[10-Raw/Alpen.pdf#page=17|Q1]])

## Synthesen
- [[30-Narrative/Die Schichtfolge und Deckentektonik der N?rdlichen Kalkalpen]]
- [[30-Narrative/Die tektonischen Fenster der Ostalpen ? Einblick in das Penninikum]]
""")

create_md("30-Narrative/Der pal?ogeographische Zerfall und Schluss der Tethys im alpinen Raum.md", """---
type: narrative
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
sources: ["[[20-Literature/Alpen (Froitzheim)]]"]
summary: "Chronologische Rekonstruktion des Tethys-Zerfalls: Von der triassisch-jurassischen ?ffnung der Ozeane (Meliata, Piemont, Valais) zur sukzessiven Subduktion und Schlie?ung."
related:
- "[[40-Permanent/Meliata-Ozean]]"
- "[[40-Permanent/Piemont-Ligurischer Ozean]]"
- "[[40-Permanent/Valais-Ozean]]"
- "[[40-Permanent/Brian?onnais-Mikrokontinent]]"
- "[[40-Permanent/Adriatische Platte]]"
- "[[40-Permanent/Ophiolith]]"
relationships:
- {target: "[[30-Narrative/Die Alpine Orogenese und die tektonische Deckenstruktur der Ostalpen]]", type: extends}
Rel_AI: 1
Rel_User:
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Der pal?ogeographische Zerfall und Schluss der Tethys im alpinen Raum

Dieser Argumentationsstrang rekonstruiert die Abfolge der ozeanischen Becken, deren Rifting und Schlie?ung die Architektur der Alpen schuf ([[10-Raw/Alpen.pdf#page=8|Q1]]?[[10-Raw/Alpen.pdf#page=12|Q1]]).

## 1. Meliata-Ozean: Der altalpine Auftakt
Im sp?ten Perm und der Trias ?ffnete sich im Osten der [[40-Permanent/Meliata-Ozean|Meliata-Ozean]] ([[10-Raw/Alpen.pdf#page=9|Q1]]). An seinen R?ndern lagerte sich das [[40-Permanent/Haselgebirge (Oberostalpin)|Haselgebirge]] ab. Seine Subduktion im sp?ten Jura l?ste die [[40-Permanent/Eo-Alpine Orogenese|Eo-Alpine Orogenese]] aus und f?hrte zur ersten Deckenstapelung im Ostalpin ([[10-Raw/Alpen.pdf#page=9|Q1]]).

## 2. Piemont-Ligurischer Ozean: Das S?dpenninikum
Im mittleren Jura (ca. 170 Ma) riftete der [[40-Permanent/Piemont-Ligurischer Ozean|Piemont-Ligurische Ozean]] als westliche Verl?ngerung des Atlantiks ([[10-Raw/Alpen.pdf#page=10|Q1]]). Er separierte die [[40-Permanent/Adriatische Platte|Adriatische Platte]] vom europ?ischen Kontinent. Ab der Oberkreide wurde er unter die adriatische Platte subduziert; seine Reste bilden heute penninische [[40-Permanent/Ophiolith|Ophiolithe]] ([[10-Raw/Alpen.pdf#page=10|Q1]]).

## 3. Valais-Ozean & Brian?onnais-Mikrokontinent
In der Unterkreide l?ste sich der [[40-Permanent/Brian?onnais-Mikrokontinent|Brian?onnais-Mikrokontinent]] vom europ?ischen Schelf ab und ?ffnete den nordpenninischen [[40-Permanent/Valais-Ozean|Valais-Ozean]] ([[10-Raw/Alpen.pdf#page=11|Q1]]). Die Eoz?ne Subduktion des Valais-Ozeans und des Brian?onnais f?hrte schlie?lich zur direkten Kollision von Europa und Adria ([[10-Raw/Alpen.pdf#page=12|Q1]]).
""")

create_md("30-Narrative/Die Schichtfolge und Deckentektonik der N?rdlichen Kalkalpen.md", """---
type: narrative
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
sources: ["[[20-Literature/Alpen (Froitzheim)]]"]
summary: "Detaillierte Analyse der N?rdlichen Kalkalpen: Dreigliedriger Deckenbau (Bajuvarikum, Tirolikum, Juvavikum) und mesozoische Sedimentationsgeschichte."
related:
- "[[40-Permanent/N?rdliche Kalkalpen]]"
- "[[40-Permanent/Bajuvarikum]]"
- "[[40-Permanent/Tirolikum]]"
- "[[40-Permanent/Juvavikum]]"
- "[[40-Permanent/Haselgebirge (Oberostalpin)]]"
- "[[40-Permanent/Hauptdolomit]]"
- "[[40-Permanent/Dachsteinkalk]]"
relationships:
- {target: "[[40-Permanent/N?rdliche Kalkalpen]]", type: exemplifies}
Rel_AI: 1
Rel_User:
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Die Schichtfolge und Deckentektonik der N?rdlichen Kalkalpen

Dieser Argumentationsstrang behandelt den internen Aufbau der [[40-Permanent/N?rdliche Kalkalpen|N?rdlichen Kalkalpen (NKA)]] als pr?chtiges Beispiel eines oberostalpinen Sedimentdeckenstapels ([[10-Raw/Alpen.pdf#page=13|Q1]]?[[10-Raw/Alpen.pdf#page=16|Q1]]).

## 1. Das Abscherfundament
Die gesamten Kalkalpen wurden w?hrend der Kreide- und Terti?rorogenese von ihrem urspr?nglichen kristallinen Untergrund abgetrennt und auf dem evaporitischen [[40-Permanent/Haselgebirge (Oberostalpin)|Haselgebirge]] als [[40-Permanent/Abscherhorizont|Abscherhorizont]] nach Norden ?berschoben ([[10-Raw/Alpen.pdf#page=13|Q1]]).

## 2. Die drei Hauptdeckeneinheiten
- **[[40-Permanent/Bajuvarikum|Bajuvarikum]]**: Die tiefste Einheit an der Nordfront (z. B. [[40-Permanent/Allg?u-Decke|Allg?u-Decke]], [[40-Permanent/Lechtal-Decke|Lechtal-Decke]]) ([[10-Raw/Alpen.pdf#page=14|Q1]]).
- **[[40-Permanent/Tirolikum|Tirolikum]]**: Die ma?enm??ig m?chtigste Hauptdecke im Zentrum (z. B. [[40-Permanent/Staufen-H?llengebirgs-Decke|Staufen-H?llengebirgs-Decke]], [[40-Permanent/Totengebirgs-Decke|Totengebirgs-Decke]]) ([[10-Raw/Alpen.pdf#page=14|Q1]]).
- **[[40-Permanent/Juvavikum|Juvavikum]]**: Der oberste, in Klippen aufgel?ste Deckenkomplex (Tiefjuvavikum mit der [[40-Permanent/Hallst?tter Decke|Hallst?tter Decke]] und Hochjuvavikum mit der [[40-Permanent/Dachstein-Decke|Dachstein-Decke]]) ([[10-Raw/Alpen.pdf#page=14|Q1]]).

## 3. Mesozoische Platform- und Beckensedimentation
Die Stratigraphie spiegelt die Entwicklung einer passiven Karbonatplattform wider: Flachwasserfazies wie [[40-Permanent/Wettersteinkalk|Wettersteinkalk]] (Ladinium), [[40-Permanent/Hauptdolomit|Hauptdolomit]] (Norium) und [[40-Permanent/Dachsteinkalk|Dachsteinkalk]] (Rhaetium) wechseln mit pelagischen Beckensedimenten (z. B. [[40-Permanent/Partnach-Schichten|Partnach-Schichten]], [[40-Permanent/K?ssener Schichten|K?ssener Schichten]]) und syn-orogenen [[40-Permanent/Gosau-Gruppe|Gosau-Sedimenten]] ([[10-Raw/Alpen.pdf#page=15|Q1]]).
"""

create_md("30-Narrative/Die tektonischen Fenster der Ostalpen ? Einblick in das Penninikum.md", """---
type: narrative
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
sources: ["[[20-Literature/Alpen (Froitzheim)]]"]
summary: "Erkl?rung der tektonischen Fenster (Tauernfenster, Engadiner Fenster, Rechnitzer Fenster): Erosionsfenster im ostalpinen Deckenstapel legen penninische Ophiolithe und Zentralgneise frei."
related:
- "[[40-Permanent/Tektonisches Fenster]]"
- "[[40-Permanent/Tauernfenster]]"
- "[[40-Permanent/Engadiner Fenster]]"
- "[[40-Permanent/Rechnitzer Fenster]]"
- "[[40-Permanent/Glockner-Decke]]"
- "[[40-Permanent/Zentralgneis]]"
relationships:
- {target: "[[40-Permanent/Tauernfenster]]", type: exemplifies}
Rel_AI: 1
Rel_User:
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Die tektonischen Fenster der Ostalpen ? Einblick in das Penninikum

Dieser Argumentationsstrang erkl?rt das Ph?nomen der tektonischen Fenster in den Ostalpen. Erosionsprozesse durchbrechen den ostalpinen Deckenstapel und legen die darunter liegenden Einheiten des Penninikums und Unterostalpins frei ([[10-Raw/Alpen.pdf#page=7|Q1]], [[10-Raw/Alpen.pdf#page=17|Q1]]).

## 1. Prinzip des Tektonischen Fensters
Ein [[40-Permanent/Tektonisches Fenster|tektonisches Fenster]] entsteht, wenn durch Domung und Erosion die obere tektonische Einheit (Ostalpin) abgetragen wird, sodass die tiefere Einheit (Penninikum) an der Erdoberfl?che zu Tage tritt ([[10-Raw/Alpen.pdf#page=4|Q1]], [[10-Raw/Alpen.pdf#page=7|Q1]]).

## 2. Die drei gro?en Fenster der Ostalpen
- **[[40-Permanent/Tauernfenster|Tauernfenster]]**: Das gr??te Fenster der Alpen. Es zeigt die variszischen [[40-Permanent/Zentralgneis|Zentralgneise]], metamorphe B?ndnerschiefer und die ozeanische [[40-Permanent/Glockner-Decke|Glockner-Ophiolithdecke]] umrahmt vom [[40-Permanent/Unterostalpin|Unterostalpin]] ([[10-Raw/Alpen.pdf#page=7|Q1]], [[10-Raw/Alpen.pdf#page=17|Q1]]).
- **[[40-Permanent/Engadiner Fenster|Engadiner Fenster]]**: Zeigt penninische B?ndnerschiefer und Ophiolithe im Unterengadin an der Grenze Schweiz/?sterreich ([[10-Raw/Alpen.pdf#page=7|Q1]]).
- **[[40-Permanent/Rechnitzer Fenster|Rechnitzer Fenster]]**: Liegt am ?stlichen Alpenrand im Burgenland und legt penninische Metamorphite frei ([[10-Raw/Alpen.pdf#page=7|Q1]]).
"""

create_md("30-Narrative/Die mioz?ne Ost-Extrusion und die Entstehung der alpinen L?ngst?ler.md", """---
type: narrative
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
sources: ["[[20-Literature/Alpen (Froitzheim)]]"]
summary: "Die tektonische Flucht der Ostalpen nach Osten (Lateral Extrusion) im Mioz?n und ihre pr?gende Rolle bei der Entstehung von SEMP-Linie, Insubrischer Linie und gro?en L?ngst?lern."
related:
- "[[40-Permanent/Lateral Extrusion]]"
- "[[40-Permanent/Periadriatische Naht]]"
- "[[40-Permanent/Pannonisches Beckensystem]]"
- "[[40-Permanent/Enns-Rinne (Geomorphologie)]]"
relationships:
- {target: "[[40-Permanent/Lateral Extrusion]]", type: exemplifies}
Rel_AI: 1
Rel_User:
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Die mioz?ne Ost-Extrusion und die Entstehung der alpinen L?ngst?ler

Dieser Argumentationsstrang erl?utert die mioz?ne Tektonik der Ostalpen, bei der Krustenbl?cke unter der E-W-Kompression nach Osten in den ehemals dehnenden Pannonischen Raum auswichen ([[10-Raw/Alpen.pdf#page=7|Q1]]).

## 1. Geodynamischer Ausl?ser
Im Oligoz?n und Mioz?n presste der adriatische Keil weiter nach Norden gegen Europa. Da der Raum im Osten durch das zeitgleiche Einsinken des [[40-Permanent/Pannonisches Beckensystem|Pannonischen Beckens]] weich war, wichen die ostalpinen Einheiten nach Osten aus ([[40-Permanent/Lateral Extrusion|Lateral Extrusion]]) ([[10-Raw/Alpen.pdf#page=7|Q1]]).

## 2. Ausbildung der L?ngsst?rungen
Die Extrusion erfolgte entlang gro?er Strike-Slip-St?rungszonen:
- **[[40-Permanent/SEMP-Stoerungszone|SEMP-St?rungszone]]** (Salzach-Ennstal-Mariazell-Puchberg-Linie) als sinistrale Nordgrenze des extrudierenden Keils ([[10-Raw/Alpen.pdf#page=7|Q1]]).
- **[[40-Permanent/Periadriatische Naht|Periadriatische Naht]]** (Gailtal-Linie) als dextrale S?dgrenze ([[10-Raw/Alpen.pdf#page=7|Q1]]).

## 3. Landschaftspr?gung
Diese St?rungszonen pr?gten die Geomorphologie der Ostalpen entscheidend: Sie schufen die tiefen O-W-L?ngst?ler der Inntal-, Salzach-, Ennstal- und Drauz?ge ([[40-Permanent/Enns-Rinne (Geomorphologie)|Enns-Rinne]]) ([[10-Raw/Alpen.pdf#page=7|Q1]]).
"""

# Permanent Notes
p_notes = {
"40-Permanent/Kollisionsgebirge.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
summary: "Kollisionsgebirge entstehen durch das Zusammensto?en kontinentaler Krustenbl?cke nach vollst?ndiger Subduktion der dazwischen liegenden Ozeanbecken."
tier: supporting
related:
- "[[40-Permanent/Alpine Orogenese]]"
- "[[40-Permanent/Deckengebirge]]"
- "[[40-Permanent/Ophiolith]]"
relationships:
- {target: "[[40-Permanent/Alpine Orogenese]]", type: part_of}
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Kollisionsgebirge

> **Kernidee**: Ein **Kollisionsgebirge** entsteht im Sinne der Plattentektonik, wenn nach der vollst?ndigen Subduktion der ozeanischen Lithosph?re zweier Kontinentalplatten deren kontinentale Krusten zusammensto?en ([[10-Raw/Alpen.pdf#page=2|Q1]]).

## Mechanismus

- Kontinentale Kruste besitzt eine zu geringe Dichte, um in den Erdmantel subduziert zu werden.
- Anstatt abzutauchen, kommt es zu exzessiver Verk?rzung, Verfaltung, Decken?berschiebung und Krustenverdickung ([[10-Raw/Alpen.pdf#page=2|Q1]]).
- Die ehemaligen Ozeanbecken werden vollst?ndig geschlossen; ihre ?berreste verbleiben als [[40-Permanent/Ophiolith|Ophiolithe]] in der Suturzone ([[10-Raw/Alpen.pdf#page=2|Q1]]).

## Beispiel
Die Alpen sind das klassische europ?ische Kollisionsgebirge der Terti?rzeit, entstanden durch die Kollision der [[40-Permanent/Adriatische Platte|Adriatischen Platte]] mit Europa ([[10-Raw/Alpen.pdf#page=2|Q1]]).
""",

"40-Permanent/Deckengebirge.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
summary: "Deckengebirge sind Gebirge, deren Architektur dominiert wird durch weitr?umig ?berschobene Gesteinsdecken (Nappes)."
tier: supporting
related:
- "[[40-Permanent/Alpine Orogenese]]"
- "[[40-Permanent/Decken?berschiebung]]"
- "[[40-Permanent/Kollisionsgebirge]]"
relationships:
- {target: "[[40-Permanent/Decken?berschiebung]]", type: uses}
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Deckengebirge

> **Kernidee**: Ein **Deckengebirge** ist ein Gebirge, dessen Hauptmasse aus tektonischen Decken (gro?r?umigen, oft zehntausende Meter m?chtigen Gesteinspaketen) besteht, die ?ber weite Entfernungen (zehn bis hunderte Kilometer) auf ihr Vorland ?berschoben wurden ([[10-Raw/Alpen.pdf#page=2|Q1]], [[10-Raw/Alpen.pdf#page=4|Q1]]).

## Bauelemente

- **Decken?berschiebung**: Horizontale Abscherung und Verfrachtung ([[40-Permanent/Decken?berschiebung]]).
- **Klippen**: Isoliert erhaltener Erosionsrest einer h?heren Decke ([[40-Permanent/Klippe (Geologie)]]).
- **Fenster**: Erosions?ffnung in einer oberen Decke, die tiefere Einheiten freilegt ([[40-Permanent/Tektonisches Fenster]]).

Die Alpen sind die Typlokalit?t eines Deckengebirges ([[10-Raw/Alpen.pdf#page=2|Q1]]).
""",

"40-Permanent/Periadriatische Naht.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
summary: "Die Periadriatische Naht ist die zentrale ost-west-verlaufende Nahtstelle der Alpen, die das nordvergente Ostalpin/Penninikum von den s?dvergenten S?dalpen trennt."
tier: core
related:
- "[[40-Permanent/S?dalpen]]"
- "[[40-Permanent/Zentralostalpin]]"
- "[[40-Permanent/Lateral Extrusion]]"
relationships:
- {target: "[[40-Permanent/S?dalpen]]", type: delimits}
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Periadriatische Naht

> **Kernidee**: Die **Periadriatische Naht** (auch Periadriatisches Lineament, Insubrische Linie, Gailtal-Linie) ist die bedeutendste tektonische Trennlinie der Alpen. Sie erstreckt sich ?ber nahezu 1.000 km in Ost-West-Richtung ([[10-Raw/Alpen.pdf#page=7|Q1]]).

## Funktion und Charakter

- **Vergenztrennung**: Trennt das nordvergente Orogen (Ostalpin, Penninikum, Helvetikum) im Norden von den s?dvergenten [[40-Permanent/S?dalpen|S?dalpen]] im S?den ([[10-Raw/Alpen.pdf#page=7|Q1]]).
- **Plattennaht**: Verl?uft entlang der tiefen Nahtstelle zwischen der [[40-Permanent/Adriatische Platte|Adriatischen Platte]] und dem subduzierten europ?ischen Kontinent ([[10-Raw/Alpen.pdf#page=7|Q1]]).
- **Strike-Slip-Tektonik**: Im Oligoz?n und Mioz?n diente sie als dextrale Bewegungsbahn bei der [[40-Permanent/Lateral Extrusion|Lateralen Extrusion]] der Ostalpen nach Osten ([[10-Raw/Alpen.pdf#page=7|Q1]]).
- **Magmatismus**: Entlang der Naht drangen im Oligoz?n periadriatische Tonalit- und Granodiorit-Plutone ein (z. B. Adamello, Rieserferner) ^[inferred].
""",

"40-Permanent/Adriatische Platte.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
summary: "Die Adriatische Platte (Adria / Apulia) ist der s?dliche kontinentale Kollisionspartner der Alpen, dessen Nordrand das Ostalpin und die S?dalpen aufbaut."
tier: core
related:
- "[[40-Permanent/Alpine Orogenese]]"
- "[[40-Permanent/Periadriatische Naht]]"
- "[[40-Permanent/S?dalpen]]"
relationships:
- {target: "[[40-Permanent/Alpine Orogenese]]", type: part_of}
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Adriatische Platte

> **Kernidee**: Die **Adriatische Platte** (auch *Adria* oder *Apulia*) ist ein kontinentaler Mikroplatten-Sporn, der sich im Mesozoikum von Afrika l?ste und als s?dlicher Kollisionspartner der [[40-Permanent/Alpine Orogenese|Alpinen Orogenese]] fungierte ([[10-Raw/Alpen.pdf#page=2|Q1]]).

## Rolle im Alpenbau

- **Oberplatte**: Bei der Subduktion der Tethys-Ozeane ([[40-Permanent/Piemont-Ligurischer Ozean]], [[40-Permanent/Valais-Ozean]]) bildete Adria die aktive Oberplatte, unter welche die ozeanischen Becken und der europ?ische Rand abtauchten ([[10-Raw/Alpen.pdf#page=2|Q1]], [[10-Raw/Alpen.pdf#page=10|Q1]]).
- **Muttergestein des Ostalpins**: Das [[40-Permanent/Zentralostalpin|Zentralostalpin]] und die [[40-Permanent/N?rdliche Kalkalpen|N?rdlichen Kalkalpen]] entstammen dem entkoppelten kontinentalen Schelf des Nordrandes von Adria ([[10-Raw/Alpen.pdf#page=7|Q1]]).
- **S?dalpen**: Die [[40-Permanent/S?dalpen]] bilden den kaum metamorphen Decken- und Faltenstapel des eigentlichen Adriak?rpers s?dlich der [[40-Permanent/Periadriatische Naht|Periadriatischen Naht]] ([[10-Raw/Alpen.pdf#page=7|Q1]]).
""",

"40-Permanent/S?dalpen.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
summary: "Die S?dalpen bilden den s?dvergenten Decken- und Faltenstapel der Alpen s?dlich der Periadriatischen Naht, gepr?gt durch fehlende Metamorphose."
tier: supporting
related:
- "[[40-Permanent/Periadriatische Naht]]"
- "[[40-Permanent/Adriatische Platte]]"
- "[[40-Permanent/Po-Becken]]"
relationships:
- {target: "[[40-Permanent/Periadriatische Naht]]", type: delimits}
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# S?dalpen

> **Kernidee**: Die **S?dalpen** bilden die tektonische Gro?einheit der Alpen s?dlich der [[40-Permanent/Periadriatische Naht|Periadriatischen Naht]]. Sie zeichnen sich durch eine nach S?den gerichtete ?berschiebungsvergenz (S?dvergenz) und eine weitgehend fehlende alpine Metamorphose aus ([[10-Raw/Alpen.pdf#page=2|Q1]], [[10-Raw/Alpen.pdf#page=7|Q1]]).

## Merkmale

- **S?dvergenz**: ?berschiebungen schieben nach S?den auf das [[40-Permanent/Po-Becken|Po-Becken]] ab ([[10-Raw/Alpen.pdf#page=2|Q1]]).
- **Dinariden-?bergang**: Gehen im S?dosten nahtlos in die Dinariden ?ber ([[10-Raw/Alpen.pdf#page=2|Q1]]).
- **Unverritzter Sedimentstapel**: Hervorragend erhaltene Mesozoikum-Karbonatplattformen (z. B. Dolomiten) ohne die starke alpine Metamorphose des Nordalpenbaus ([[10-Raw/Alpen.pdf#page=7|Q1]]).
""",

"40-Permanent/Molassebecken.md": """---
type: permanent
tags:
- geowissenschaften/geologie/geomorphologie
- geowissenschaften/regionen/alpen
summary: "Das Molassebecken ist das n?rdliche Cenozoische Vorlandbecken der Alpen, das die Verwitterungs- und Erosionsprodukte der alpinen Hebung aufnahm."
tier: supporting
related:
- "[[40-Permanent/Alpine Orogenese]]"
- "[[40-Permanent/N?rdliche Kalkalpen]]"
- "[[40-Permanent/Faltenjura]]"
relationships:
- {target: "[[40-Permanent/Alpine Orogenese]]", type: reacts_to}
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Molassebecken

> **Kernidee**: Das **Molassebecken** ist das n?rdliche Vorlandbecken der Alpen. Es erstreckt sich von Frankreich ?ber die Schweiz und S?ddeutschland bis nach ?sterreich (Wien) ([[10-Raw/Alpen.pdf#page=3|Q1]]).

## Entstehung und F?llung

- **Flexursenkung**: Entstand durch das Biegen der europ?ischen Lithosph?renplatte unter der Last der nach Norden ?berschobenen alpinen Decken ([[10-Raw/Alpen.pdf#page=3|Q1]]).
- **Sedimentf?llung**: Schichtenfolge aus marinen und limnisch-fluvialen Sedimenten (Untere Meeresmolasse, Meeresbrackwassermolasse, Obere S??wassermolasse) aus dem Abtrag des sich hebenden Gebirges ([[10-Raw/Alpen.pdf#page=3|Q1]]).
- **Subalpine Molasse**: Der alpine Deckenstapel schob sich an seiner Nordfront teilweise auf die Molasse auf und faltete sie an der Stirn steil (Subalpine Molasse) ([[10-Raw/Alpen.pdf#page=3|Q1]]).
""",

"40-Permanent/Faltenjura.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
summary: "Der Faltenjura ist das bogenf?rmig vorgelagerte Ausfaltsgebirge am Nordwestrand des Molassebeckens, kinematisch gekoppelt an die alpine Deckenf?rderung."
tier: peripheral
related:
- "[[40-Permanent/Molassebecken]]"
- "[[40-Permanent/Abscherhorizont]]"
relationships:
- {target: "[[40-Permanent/Molassebecken]]", type: delimits}
Rel_AI: 3
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Faltenjura

> **Kernidee**: Der **Faltenjura** (Franz?sischer und Schweizer Jura) ist ein bogenf?rmiges, vorgelagertes Gebirge am NW-Rand der Alpen, das sich im Sp?tmioz?n/Plioz?n durch Abscherung ?ber triassischen Evaporiten bildet ([[10-Raw/Alpen.pdf#page=3|Q1]]).

## Kinematik

- **Fernschub der Alpen**: Der Schub der Alpendekken wurde durch den Untergrund des Molassebeckens nach Nordwesten ?bertragen ([[10-Raw/Alpen.pdf#page=3|Q1]]).
- **Fernabscherung**: Auf den triassischen Keuper- und Muschelkalk-Salzen fand Fernabscherung statt, die zur Auffaltung des Juras vor dem Molassebecken f?hrte ([[10-Raw/Alpen.pdf#page=3|Q1]]).
- Geologisch wird der Jura daher als fern-verschobener Teil des alpinen Vorland-Verformungssystems gewertet ([[10-Raw/Alpen.pdf#page=3|Q1]]).
""",

"40-Permanent/Po-Becken.md": """---
type: permanent
tags:
- geowissenschaften/geologie/geomorphologie
- geowissenschaften/regionen/alpen
summary: "Das Po-Becken ist das aktive s?dliche Vorlandbecken der Alpen und zugleich das n?rdliche Vorlandbecken der Apenninen."
tier: supporting
related:
- "[[40-Permanent/S?dalpen]]"
- "[[40-Permanent/Sestri-Voltaggio-Linie]]"
relationships:
- {target: "[[40-Permanent/S?dalpen]]", type: delimits}
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Po-Becken

> **Kernidee**: Das **Po-Becken** (Po-Ebene) ist das aktive k?nozoische Vorlandbecken der S?dalpen im S?den und zugleich das n?rdliche Vorlandbecken der Apenninen im Westen ([[10-Raw/Alpen.pdf#page=2|Q1]]).

## Geodynamik

- **Aktive Subsidenz**: Das Becken senkt sich bis heute aktiv (z. B. 0,7?1 mm/a im Raum Venedig) und nimmt m?chtige Sedimentfrachten der Alpenfl?sse auf ([[10-Raw/Alpen.pdf#page=2|Q1]]).
- **Doppel-Vorlandbecken**: Wird im Nordabschnitt von den nach S?den ?berschobenen S?dalpen ?berfahren und im S?dabschnitt von den nach Nordosten ?berschobenen Apenninen ([[10-Raw/Alpen.pdf#page=2|Q1]], [[10-Raw/Alpen.pdf#page=3|Q1]]).
""",

"40-Permanent/Pannonisches Beckensystem.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
- geowissenschaften/regionen/alpen
summary: "Das Pannonisches Beckensystem ist ein mioz?nes Backarc-Dehnungsbecken ?stlich der Alpen, das als Senke die Lateral Extrusion der Ostalpen erm?glichte."
tier: supporting
related:
- "[[40-Permanent/Lateral Extrusion]]"
- "[[40-Permanent/SEMP-Stoerungszone]]"
relationships:
- {target: "[[40-Permanent/Lateral Extrusion]]", type: triggers}
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Pannonisches Beckensystem

> **Kernidee**: Das **Pannonische Beckensystem** (einschlie?lich Wiener Becken und Steirischem Becken) ist eine mioz?ne Dehnungsstruktur ?stlich der Alpen ([[10-Raw/Alpen.pdf#page=2|Q1]]).

## Rolle bei der Ost-Extrusion

- **Krustenausd?nnung**: Entstand durch lithosph?rische Dehnung im Hinterland des Karpatenbogens (Backarc-Extension) ^[inferred].
- **Erleichterter Freiraum**: Durch das Einsinken des Pannonischen Raums entstand eine topographische und spannungsm??ige Senke, in welche die ostalpinen Krustenbl?cke im Mioz?n nach Osten ausweichen konnten ([[40-Permanent/Lateral Extrusion]]) ([[10-Raw/Alpen.pdf#page=2|Q1]], [[10-Raw/Alpen.pdf#page=7|Q1]]).
- **Ostalpen-Abbruch**: Entlang einer N-S-Linie von Wien nach S?den versinken die ostalpinen Einheiten unter den Sedimenten des Beckens ([[10-Raw/Alpen.pdf#page=2|Q1]]).
""",

"40-Permanent/Sestri-Voltaggio-Linie.md": """---
type: permanent
tags:
- geowissenschaften/geologie/tektonik
summary: "Die Sestri-Voltaggio-Linie ist die N-S-verlaufende komplexe St?rungszone am S?dende des Westalpenbogens, die die geologische Grenze zwischen Alpen und Apennin bildet."
tier: peripheral
related:
- "[[40-Permanent/Po-Becken]]"
- "[[40-Permanent/Periadriatische Naht]]"
relationships:
- {target: "[[40-Permanent/Po-Becken]]", type: delimits}
Rel_AI: 4
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
created: 2026-10-10 21:55:00
updated: 2026-10-10 21:55:00
status: auto
---

# Sestri-Voltaggio-Linie

> **Kernidee**: Die **Sestri-Voltaggio-Linie** ist eine komplexe N-S-streichende St?rungszone in Ligurien (Italien), die als strukturelle Grenze zwischen den Westalpen und den Apenninen definiert ist ([[10-Raw/Alpen.pdf#page=2|Q1]]).

## Bedeutung

An dieser Linie ?ndert sich die prim?re ?berschiebungsrichtung drastisch:
- Auf der **Alpenseite** (im Westen) sind die Haupt?berschiebungen nach S?dwesten gerichtet ([[10-Raw/Alpen.pdf#page=2|Q1]]).
- Auf der **Apennin-Seite** (im Osten) sind die j?ngeren ?berschiebungen (ab dem Mitteleoz?n) nach Nordosten ins [[40-Permanent/Po-Becken|Po-Becken]] gerichtet ([[10-Raw/Alpen.pdf#page=2|Q1]], [[10-Raw/Alpen.pdf#page=3|Q1]]).
"""
}

notes.update(p_notes)

for path, code in notes.items():
    create_note(path, code)

print("Batch 1+2 erfolgreich geschrieben!")
