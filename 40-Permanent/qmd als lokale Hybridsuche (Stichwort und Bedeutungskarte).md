---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
summary: Das Open-Source-Tool qmd von Tobi Lütke kombiniert exakte Stichwortsuche mit lokaler Vektor-Bedeutungssuche und Reranking über drei kleine Lokalmodelle unter 3 GB — komplett offline und ohne API-Token.
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung]]"
    - "[[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark]]"
    - "[[Superpowers-Entwicklungsprozess und Referenz-Trias (Baustein, Muster, Messlatte)]]"
    - "[[RAG vs. LLM-Wiki]]"
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
created: 2026-12-05 09:15:00
updated: 2026-12-05 09:15:00
status: auto
---

# qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)

**`qmd`** (veröffentlicht von Shopify-CEO Tobi Lütke unter `github.com/tobi/qmd`) ist ein lokales Hybrid-Suchwerkzeug für Markdown-Sammlungen, das Patrick Tlauka (2026) in seiner [[Superpowers-Entwicklungsprozess und Referenz-Trias (Baustein, Muster, Messlatte)|Referenz-Trias]] als fertigen **„Baustein“** übernimmt, statt eine eigene Suche neu zu erfinden ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=741s" title="00:12:21">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=771s" title="00:12:51">(V)</a>).

## Stichwortsuche plus Vektor-Bedeutungskarte

`qmd` verbindet zwei komplementäre Suchverfahren ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#qmd: lokale Hybridsuche — Stichwort plus Bedeutung|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1188s" title="00:19:48">(V)</a>):
- **Klassische Stichwortsuche:** Schnell und exakt für alle Wörter, die buchstäblich im Text vorkommen.
- **Semantische Bedeutungssuche („Bedeutungskarte“):** Alle Notizen werden anhand ihres Inhalts als Koordinaten in einen hochdimensionalen Vektorraum („Bedeutungskarte“) projiziert, ebenso die Suchanfrage ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#qmd: lokale Hybridsuche — Stichwort plus Bedeutung|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1206s" title="00:20:06">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1238s" title="00:20:38">(V)</a>). Treffer entstehen über nächste Nachbarn, sodass etwa die Suche nach *„Untertitel“* unmittelbar eine Notiz findet, in der nur *„Captions“* steht — ganz ohne gemeinsames Stichwort (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1261s" title="00:21:01">(V)</a>).

## Drei lokale Spezialisten unter 3 GB

Zur Berechnung lädt `qmd` bei der Einrichtung automatisch **drei kleine Spezialmodelle (zusammen unter 3 GB)** herunter, die vollständig lokal auf der eigenen Hardware (etwa einem Mac) laufen ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#qmd: lokale Hybridsuche — Stichwort plus Bedeutung|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1261s" title="00:21:01">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1279s" title="00:21:19">(V)</a>):
1. **Frageversteher (Query-Expansion):** Ergänzt die Suchanfrage um verwandte Begriffe.
2. **Embedding-Modell („Einsortierer“):** Positioniert Notizen und Anfragen auf der Bedeutungskarte.
3. **Reranker („Feinsortierer“):** Prüft die gefundenen Kandidaten abschließend und schiebt die treffendsten Ergebnisse nach vorn.

## Drei Einsatzpfade und API-Kostenfreiheit

Tlauka nutzt `qmd` an drei Stellen im System ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#qmd: lokale Hybridsuche — Stichwort plus Bedeutung|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1310s" title="00:21:50">(V)</a>):
- direkt im **Terminal**,
- automatisiert durch Claude Code auf **Stufe 3 der [[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung|Brain-First-Leiter]]** (vollständige Hybridsuche inklusive Reranker),
- direkt über die **Suchbox der [[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark|Graph-Web-App]]**, die gezielt die schnelle Variante aus den ersten **zwei der drei Lokalmodelle** (ohne Reranker) ansteuert ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2387s" title="00:39:47">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2402s" title="00:40:02">(V)</a>).

Entscheidend für Datenschutz und Kosten: Diese lokale KI-Suche sendet keine Daten an Cloud-Anbieter, verbraucht **null API-Token**, funktioniert offline und benötigt pro Suche lediglich rund **zwei Sekunden lokale Rechenzeit** — Cloud-Token fallen im gesamten System erst dann an, wenn Claude Code im Anschluss tatsächlich inhaltlich denkt ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2426s" title="00:40:26">(V)</a>).
