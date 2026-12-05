---
type: permanent
tags:
  - informatik/softwarearchitektur
  - informatik/ki
  - informatik/wissensmanagement
summary: Die fünfteilige Architektur lokaler Second Brains nach Patrick Tlauka (Workspace, deterministischer Indexer, qmd, Claude + CLAUDE.md/Wiki, optionale Web-App) samt empirischem 5-Fragen-Benchmark (~50 % weniger Token, ~40 % weniger Zeit) und Begründung, wann eine eigene App den Obsidian-Graph schlägt.
tier: core
Rel_AI: 3
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung]]"
    - "[[qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)]]"
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
  related:
    - "[[Custom-Frontends und Action-Dashboards auf Obsidian-Basis]]"
    - "[[Widerspruchserkennung ohne Überschreiben im KI-Wiki (52-Konflikte-Test)]]"
    - "[[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]"
created: 2026-12-05 09:15:00
updated: 2026-12-05 09:15:00
status: auto
---

# Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark

Um einen Bestand von fast 2.000 Notizen (über 4.000 Dateien) vom unübersichtlichen „Haarball“ in ein verlässliches Arbeitssystem zu verwandeln, gliedert Patrick Tlauka (2026) sein System in genau **fünf Bausteine** ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Intro: Mein Second Brain — 2.000 Notizen als interaktive Karte|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Architektur: fünf Bausteine|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=60s" title="00:01:00">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=935s" title="00:15:35">(V)</a>):

| Baustein | Schicht / Typ | Kernfunktion |
| :--- | :--- | :--- |
| 1. **Workspace (Vault + `09 Wiki`)** | Daten (einzige Wahrheit) | Flache Themencluster im Klartext-Markdown ohne Datenbank oder Formatgefängnis (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=984s" title="00:16:24">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1014s" title="00:16:54">(V)</a>) |
| 2. **Indexer** | Deterministischer Code | Erzeugt Katalog `INDEX.md` und Graphen-Landkarte in Sekunden ohne KI (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1039s" title="00:17:19">(V)</a>) |
| 3. **`qmd`-Hybridsuche** | Lokale Spezial-KI (< 3 GB) | Stichwort + Vektor-Bedeutungskarte + Reranking lokal auf der Festplatte (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1261s" title="00:21:01">(V)</a>) |
| 4. **Claude + `CLAUDE.md`** | Cloud-Sprachmodell | Kuratiert `09 Wiki` und antwortet über die [[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung|Brain-First-Leiter]] (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1338s" title="00:22:18">(V)</a>) |
| 5. **Web-App (Wissens-Graph)** | Austauschbare Lese-UI | Ganz am Rand: zeigt Karte, öffnet Notizen und trägt die lokale `qmd`-Suchbox (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1435s" title="00:23:55">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1458s" title="00:24:18">(V)</a>) |

Entscheidend für Privatsphäre ist dabei die **Datenflussgrenze**: Alle Notizen (Projekte, Finanzen, Privates) bleiben lokal — einzig wenn Claude konkret analysiert oder das Wiki pflegt, gehen gezielt ausgewählte Ausschnitte ans Sprachmodell ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das Second Brain können soll — die vier Fähigkeiten|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=339s" title="00:05:39">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=343s" title="00:05:43">(V)</a>).

## Praxis-Benchmark: 50 % weniger Token durch verkürzte Suchschleifen

Im direkten Praxisvergleich derselben **fünf realen Alltagsfragen** (einmal Claude Code im Rohzustand ohne System, einmal am Folgetag mit installiertem `qmd` und Brain-First-Regelwerk) lieferte die Brain-Variante bei **5/5 korrekten Antworten in beiden Läufen** rund **50 % weniger Token** und rund **40 % kürzere Antwortzeit** ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Benchmark: 50 Prozent weniger Token|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1949s" title="00:32:29">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1970s" title="00:32:50">(V)</a>).

**Mechanismus der Ersparnis:** Der hohe Token-Verbrauch entsteht nicht durch die Frage selbst, sondern durch iteratives Suchen, weil jeder neue Tool-Schritt den gesamten bisherigen Gesprächsverlauf erneut mitliest und jede Runde dadurch progressiv teurer wird ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Benchmark: 50 Prozent weniger Token|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2000s" title="00:33:20">(V)</a>). Ein einzelner Fix-Lookup kostete ohne Brain über **500.000 Token**, während mit Brain die Suche nach **zwei Schritten** abgeschlossen war und die Frage auf rund **ein Drittel der Kosten** drückte (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1970s" title="00:32:50">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2000s" title="00:33:20">(V)</a>). Bei trivialen Fragen innerhalb des bereits geladenen Kontexts gibt es keine Ersparnis; der Hebel greift gezielt bei tief vergrabenem und dateiübergreifendem Wissen (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2030s" title="00:33:50">(V)</a>).

## Wozu eine eigene Lese-Web-App statt nur Obsidian?

Obwohl Indexer, `qmd` und Wiki auch rein mit [[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|Obsidian]] und Terminal funktionieren („wenn Obsidian dir reicht, spar dir die App“), nennt Tlauka drei funktionale Gründe für seine [[Custom-Frontends und Action-Dashboards auf Obsidian-Basis|eigene Read-Only-Web-App]] — bewusst als austauschbares „Fenster“ ganz am Rand der Architektur ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2296s" title="00:38:16">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2457s" title="00:40:57">(V)</a>):
1. **Systemweite Sicht über Vault-Grenzen hinaus:** Obsidian zeigt nur Notizen, während die Web-App das gesamte KI-Ökosystem (Claude-Projekte, `CLAUDE.md`, Memories, aktive Skills, Plugins, MCP/Connectors) im Zusammenhang abbildet (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2180s" title="00:36:20">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2296s" title="00:38:16">(V)</a>).
2. **Gesundheitsblick statt Haarball:** Räumlich getrennte, nach Datenvolumen skalierte Themencluster plus Sichtbarkeit verwaister Notizen erlauben eine sofortige Strukturdiagnose (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2154s" title="00:35:54">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2327s" title="00:38:47">(V)</a>).
3. **Interaktives Werkzeug statt Poster:** Jede angeklickte Datei (auch außerhalb des Vaults) öffnet sich im ruhigen Detailfenster zum Lesen, verbunden mit direkter semantischer `qmd`-Flugsuche durch den Graphen (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2327s" title="00:38:47">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2357s" title="00:39:17">(V)</a>).
