---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/softwarearchitektur
summary: Architekturmuster aus kompakter Vault-Map (TL;DR), ordnerlokaler AGENTS.md und einer persistenten Findings-Datei, aus der Agenten vor jedem neuen Lauf Erfahrungen lesen.
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
    - "[[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]"
  related:
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
    - "[[Die drei Säulen eines Obsidian-Backends]]"
created: 2026-12-05 08:48:00
updated: 2026-12-05 08:48:00
status: auto
---

# Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien

Damit KI-Agenten in einem umfangreichen Vault nicht an [[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis|Kontext-Überladung (*Lost in the Middle*)]] scheitern und bei jedem Durchlauf besser statt statisch bleiben, kombiniert Eric Michaud (2026) gezieltes Context-Routing mit einem Erfahrungsgedächtnis ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=285s" title="00:04:45">(V)</a>):

1. **Vault-Map (TL;DR) + lokale `AGENTS.md`:** Zu Beginn liest der Agent ausschließlich die kompakte Vault-Map als Überblick, navigiert in den für die Aufgabe zuständigen Zielordner und lädt dort gezielt die lokale `AGENTS.md`, den benötigten Workflow und die aktuelle Daily Note — ohne den restlichen Vault einlesen zu müssen ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=285s" title="00:04:45">(V)</a>).
2. **`Findings`-Datei als lernendes Feedback-Gedächtnis:** Nach jedem Arbeitsdurchlauf (z. B. Produktion eines animierten Kurzvideos/Reels) protokolliert das System empirische Ergebnisse — Performance-Zahlen, welche Themen funktioniert haben und welche Gags ankamen — in einer dedizierten `Findings`-Datei innerhalb des Projektordners ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=316s" title="00:05:16">(V)</a>). Vor dem nächsten Run ist der Agent verpflichtet, diese `Findings`-Datei einzulesen. Dadurch verfügt er nicht nur über eine statische Arbeitsanweisung (*Workflow*), sondern auch über den aktuellen Stand (*Status*) und sämtliche bisherigen Erfahrungswerte — jeder Durchlauf übertrifft den vorherigen ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=328s" title="00:05:28">(V)</a>).
