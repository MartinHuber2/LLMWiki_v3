---
type: permanent
tags:
  - informatik/ki/agenten
  - meta/skill
summary: Native Notizen (Notes) in Gemini Notebook werden beim @-Skill-Aufruf in Gemini nicht gefunden; ausschließlich explizit hochgeladene .md- oder .txt-Quellen funktionieren als ausführbare Skills.
tier: core
Rel_AI: 3
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Gemini Notebook als skalierbare Skill-Bibliothek]]"
  related:
    - "[[Adaption des SKILL.md-Formats für Gemini Notebook]]"
    - "[[Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat]]"
created: 2026-12-05 08:51:00
updated: 2026-12-05 08:51:00
status: auto
---

# Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)

Beim Aufbau einer Skill-Bibliothek in [[Gemini Notebook als skalierbare Skill-Bibliothek|Gemini Notebook]] entscheidet der technische Speichertyp darüber, ob ein Skill im Chat aufrufbar ist ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill stored as a notebook note (Does Not Work)|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=504s" title="00:08:24">(V)</a>):

- **Native Notebook-Notizen (`Note`-Quellen) funktionieren nicht:** Werden Frontmatter und Instruktionen identisch aufgebaut, aber als interne Notebook-Note angelegt (getestet u. a. mit `PM Skill 1` und weiteren Test-Notizen), findet Gemini den Skill beim Aufruf per `@PM Skill 1` nicht — stattdessen listet das Modell lediglich die übrigen sichtbaren Dateiskills auf ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill stored as a notebook note (Does Not Work)|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=534s" title="00:08:54">(V)</a>).
- **Hochgeladene Dateien (`.md` / `.txt`) funktionieren zuverlässig:** Erst das explizite Hochladen der [[Adaption des SKILL.md-Formats für Gemini Notebook|Markdown- oder Textdatei]] als externe Quelle macht den Inhalt für die Gemini-App über `@` ansprechbar und ausführbar ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill stored as a notebook note (Does Not Work)|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=540s" title="00:09:00">(V)</a>).
