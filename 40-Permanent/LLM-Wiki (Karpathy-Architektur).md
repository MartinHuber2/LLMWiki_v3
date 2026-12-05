---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - meta/zettelkasten
summary: Dreischichtige Architektur (raw/, wiki/ mit index.md und log.md, CLAUDE.md) nach Andrej Karpathy, bei der KI-Agenten Quellen einmalig in ein persistentes, wachsendes Markdown-Wiki kompilieren.
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
    - "[[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)]]"
  extends:
    - "[[RAG vs. LLM-Wiki]]"
  related:
    - "[[Open Knowledge Format (OKF)]]"
    - "[[Halluzinationsverfestigung in LLM-Wikis]]"
    - "[[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]"
    - "[[Widerspruchserkennung ohne Überschreiben im KI-Wiki (52-Konflikte-Test)]]"
    - "[[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 09:15:00
status: auto
---

# LLM-Wiki (Karpathy-Architektur)

Das **LLM-Wiki** ist ein von Andrej Karpathy (2026) auf GitHub als High-Level-Gist vorgestelltes Architekturkonzept für KI-gestütztes Wissensmanagement ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=47s" title="00:00:47">(V)</a>). Seine Kernidee besteht darin, die kognitive Extraktions- und Verknüpfungsarbeit („Denkarbeit“) **einmalig beim Einlesen** neuer Quellen zu leisten, statt sie bei jeder Nutzeranfrage neu zu berechnen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=135s" title="00:02:15">(V)</a>). Das abstrahierte Wissen wird dauerhaft im [[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|lokalen Markdown-Vault]] abgelegt, mit bestehenden Seiten verknüpft und wächst mit der Zeit kumulativ an — ein direkter Gegenentwurf zu [[RAG vs. LLM-Wiki|zustandslosem RAG]] ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=145s" title="00:02:25">(V)</a>).

Karpathys System trennt drei Schichten ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=179s" title="00:02:59">(V)</a>):

1. **`raw/` (Unveränderliche Quellschicht):** Enthält alle Originaldokumente wie Transkripte, PDFs und Web-Quellen. Der KI-Agent darf diesen Ordner ausschließlich lesen, niemals jedoch verändern; `raw/` bleibt damit die unverfälschte Referenzwahrheit ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=191s" title="00:03:11">(V)</a>).
2. **`wiki/` (KI-gepflegte Wissensschicht):** Umfasst die vom Agenten erzeugten und verlinkten Inhaltsseiten sowie eine **`index.md`** (strukturierter Gesamtkatalog) und eine **`log.md`** (chronologisches Änderungsprotokoll) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=204s" title="00:03:24">(V)</a>).
3. **`CLAUDE.md` (Regel- und Verhaltensschicht):** Steuert Aufbau, Lese-/Schreibregeln und den Ingest-Prozess; siehe [[CLAUDE.md als Verhaltensschicht für KI-Agenten]] ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=215s" title="00:03:35">(V)</a>).

Da Karpathy bewusst keine konkrete Ordner- oder Dateiformat-Konvention vorschreibt, entstehen bei individueller Implementierung schnell Inkompatibilitäten und strukturelles Chaos ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=236s" title="00:03:56">(V)</a>). Diese Lücke schließt das [[Open Knowledge Format (OKF)]]; zu den praktischen Risiken gehören [[Halluzinationsverfestigung in LLM-Wikis]] sowie [[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]] ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=564s" title="00:09:24">(V)</a>).

Operativ präzisiert Karpathys im April 2026 veröffentlichter Entwurf neben den drei Schichten (bei ChatGPT Codex heißt die Regeldatei statt `CLAUDE.md` entsprechend `AGENTS.md`) auch **[[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)|drei feste Grundfunktionen]]**: *Ingest* (sequentielles Einlesen, bei dem eine einzige Quelle schnell 10 bis 15 Wiki-Seiten berührt), *Query* (Abfrage samt Rückspeicherung neuer Synthesen) und *Lint* (regelmäßiges Prüfen auf Widersprüche und Lücken) ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q2]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=105s" title="00:01:45">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=237s" title="00:03:57">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=341s" title="00:05:41">(V)</a>). Dass `raw/` dabei strikt schreibgeschützt bleibt, verhindert explizit, dass sich die KI eigene Quellen erfindet oder umschreibt, um eigene Annahmen zu belegen ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q2]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=178s" title="00:02:58">(V)</a>).

Patrick Tlauka (2026) übernimmt Karpathys Entwurf als Architektur-**Muster** („die KI pflegt das Wissen selbst nach festen Regeln“) in einen eigenen Ordner **`09 Wiki`** samt lokaler **`schema.md`** und gespiegelter Schreibdisziplin: Während seine Originalnotizen menschlich bleiben, unterliegt `09 Wiki` einem **strikten menschlichen Schreibverbot** — ausschließlich der Agent legt Seiten an, vernetzt quer über alle Claude-Sitzungen hinweg, führt ein vollständiges Änderungsprotokoll und setzt die [[Widerspruchserkennung ohne Überschreiben im KI-Wiki (52-Konflikte-Test)|nicht-überschreibende Konfliktmarkierung]] durch ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q3]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q3]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=791s" title="00:13:11">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1558s" title="00:25:58">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1619s" title="00:26:59">(V)</a>). In seiner [[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark|Fünf-Bausteine-Architektur]] bildet das Wiki zugleich Stufe 2 der [[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung|Brain-First-Leiter]] (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1364s" title="00:22:44">(V)</a>).
