---
type: literature
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - meta/skill
source-type: video
source-ref: "https://www.youtube.com/watch?v=ZYu1Vfqk7lo"
author: "Thoughts Brewing / LLC"
year: "2026"
summary: Praxistest zur Nutzung von Gemini Notebook (ehemals NotebookLM) als kategorisierbare Skill-Bibliothek zur Umgehung des 100-Skill-Limits der Gemini App inklusive Abgrenzung zu nativen Notes.
tier: supporting
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[Vom 100-Skill-Limit zur kategorisierten Skill-Bibliothek – Auslagerung von Agenten-Skills nach Gemini Notebook]]"
    - "[[Gemini Notebook als skalierbare Skill-Bibliothek]]"
    - "[[Adaption des SKILL.md-Formats für Gemini Notebook]]"
    - "[[KI-Wissensmanagement und LLM-Wikis]]"
created: 2026-12-05 08:51:00
updated: 2026-12-05 08:51:00
status: auto
---

# Can Gemini Run Skills Stored in Gemini Notebook

## Zusammenfassung & Kernaussagen

Thoughts Brewing (2026) testen systematisch, ob **Gemini Notebook** (`notebook.google.com`, ehemals NotebookLM) als externe, kategorisierbare Skill-Bibliothek für die Gemini App dienen kann, da die Gemini App (Stand Ende November 2026) auf **100 Skills** begrenzt ist und außer „installiert/nicht installiert“ keine Kategorisierung bietet ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Why use Gemini Notebook as a Skill library?|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Organize Skills into categories in Gemini Notebook|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=4s" title="00:00:04">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=450s" title="00:07:30">(V)</a>).

### 1. Format-Adaption & Datei-Verkettung
Weil Gemini Notebook keine Verzeichnisse anlegt und jede Quelle eindeutig unterscheidbar sein muss, wird das klassische Schema `Ordner/SKILL.md` (mit `name` und `description` im Frontmatter) in flache Dateinamen nach dem Muster `Skill: <Name>.md` umgebaut ([[Adaption des SKILL.md-Formats für Gemini Notebook]]) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=99s" title="00:01:39">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=133s" title="00:02:13">(V)</a>). Im Viewer des Notebooks erscheint das YAML-Frontmatter zwar visuell verzerrt, funktioniert in der Ausführung aber fehlerfrei; zudem lassen sich weitere hochgeladene Dateien verketten (getestet an `Ops Skill 1` → `Ops_test.txt` mit mehrstufiger Ausführungsanweisung) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill in Gemini Notebook that references another file|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=186s" title="00:03:06">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=295s" title="00:04:55">(V)</a>).

### 2. Aufruf, Kategorisierung & Quelltyp-Falle
- **Zwei Aufrufwege:** Entweder über die Notebooks-Seitenleiste direkt per `@<Skill-Name>` (ohne Präfix `Skill:`) oder aus jedem beliebigen Chat via `@Gemini Notebook` + `@<Skill-Name>` ([[Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat]]) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Call a Skill stored in Gemini Notebook from the Gemini app|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Connect Gemini Notebook from a regular chat|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=219s" title="00:03:39">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=372s" title="00:06:12">(V)</a>).
- **Kategorien & Quersuche:** Innerhalb des Notebooks können Quellen in Kategorien (*Marketing*, *Sales*, *Operations*) sortiert werden; beim Chat-Aufruf scannt Gemini automatisch alle angelegten Notebooks (Free: 50 Quellen/Notebook; Pro: 300 Quellen/Notebook) ([[Gemini Notebook als skalierbare Skill-Bibliothek]]) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Organize Skills into categories in Gemini Notebook|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=450s" title="00:07:30">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=632s" title="00:10:32">(V)</a>).
- **Wichtige Einschränkung (Notes vs. Uploads):** Als native Notebook-„Note“ gespeicherte Skills (Test mit `PM Skill 1`) werden von Gemini beim `@`-Aufruf **nicht gefunden**; es funktionieren ausschließlich hochgeladene `.md`- oder `.txt`-Dateiquellen ([[Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)]]) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill stored as a notebook note (Does Not Work)|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=504s" title="00:08:24">(V)</a>).

### 3. Einsatzgrenzen
Ideal nahe am 100-Skill-Limit und für saubere Kategorisierung; ausgeschlossen, falls eine harte Policy zwingend das klassische `Ordner/SKILL.md`-Schema fordert ([[Entscheidungskriterien für eine Notebook-Skill-Bibliothek]]) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=580s" title="00:09:40">(V)</a>).

## Aus dieser Quelle hervorgegangene Notizen

- [[30-Narrative/Vom 100-Skill-Limit zur kategorisierten Skill-Bibliothek – Auslagerung von Agenten-Skills nach Gemini Notebook|Vom 100-Skill-Limit zur kategorisierten Skill-Bibliothek – Auslagerung von Agenten-Skills nach Gemini Notebook]]
- [[40-Permanent/Gemini Notebook als skalierbare Skill-Bibliothek|Gemini Notebook als skalierbare Skill-Bibliothek]]
- [[40-Permanent/Adaption des SKILL.md-Formats für Gemini Notebook|Adaption des SKILL.md-Formats für Gemini Notebook]]
- [[40-Permanent/Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)|Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)]]
- [[40-Permanent/Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat|Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat]]
- [[40-Permanent/Entscheidungskriterien für eine Notebook-Skill-Bibliothek|Entscheidungskriterien für eine Notebook-Skill-Bibliothek]]
