---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
summary: Praktische Nutzung über Notebook-Seitenleiste oder @Gemini Notebook im regulären Chat sowie Gruppierung hochgeladener Skills in Kategorien wie Marketing, Sales und Operations.
tier: core
Rel_AI: 4
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Gemini Notebook als skalierbare Skill-Bibliothek]]"
    - "[[Adaption des SKILL.md-Formats für Gemini Notebook]]"
  related:
    - "[[Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)]]"
created: 2026-12-05 08:51:00
updated: 2026-12-05 08:51:00
status: auto
---

# Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat

In der Gemini App stehen zwei gleichwertige Aufrufwege für Skills bereit, die in [[Gemini Notebook als skalierbare Skill-Bibliothek|Gemini Notebook]] abgelegt wurden:

1. **Über die Notebook-Seitenleiste:** In der linken Seitenleiste unter *Notebooks* das gewünschte Notebook auswählen und den Skill direkt per `@<Skill-Name>` anstoßen — konsistente Namensgebung vorausgesetzt, lassen sich auch mehrschrittige Skills (z. B. `Sales Skill 1`: Ausgabe + motivierendes Zitat) zuverlässig abrufen ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Call a Skill stored in Gemini Notebook from the Gemini app|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=219s" title="00:03:39">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=247s" title="00:04:07">(V)</a>).
2. **Aus jedem regulären Chat via `@Gemini Notebook`:** In einem beliebigen normalen Gemini-Chat `@Gemini Notebook` tippen oder auswählen und anschließend denselben `@<Skill-Name>`-Aufruf absetzen — inklusive Verkettung separater `.txt`-Dateien wie im `Ops Skill 1`-Test ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Connect Gemini Notebook from a regular chat|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=372s" title="00:06:12">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=406s" title="00:06:46">(V)</a>).

**Kategorisierung & UI-Hinweis:** Über das Kategorie-Symbol oben links in Gemini Notebook lassen sich Skills — im Gegensatz zur flachen Gemini-App-Liste — sauber in Gruppen wie *Marketing*, *Sales* oder *Operations* einordnen und bei Bedarf manuell verschieben ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Organize Skills into categories in Gemini Notebook|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=450s" title="00:07:30">(V)</a>). Ein rein optisches Detail: Beim Anklicken einer Markdown-Datei in Gemini Notebook wird das YAML-Frontmatter im UI-Viewer verzerrt gerendert; die Funktionsfähigkeit beim Ausführen bleibt davon völlig unberührt ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=186s" title="00:03:06">(V)</a>).
