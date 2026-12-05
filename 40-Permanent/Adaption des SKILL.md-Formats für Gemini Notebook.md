---
type: permanent
tags:
  - informatik/ki/agenten
  - meta/skill
summary: Anpassung des regulären folder/SKILL.md-Standards auf flache Dateinamen (Skill: [Name].md) sowie Unterstützung sekundärer .txt-Referenzdateien in Gemini Notebook.
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Gemini Notebook als skalierbare Skill-Bibliothek]]"
  related:
    - "[[Entscheidungskriterien für eine Notebook-Skill-Bibliothek]]"
    - "[[Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat]]"
created: 2026-12-05 08:51:00
updated: 2026-12-05 08:51:00
status: auto
---

# Adaption des SKILL.md-Formats für Gemini Notebook

Da [[Gemini Notebook als skalierbare Skill-Bibliothek|Gemini Notebook]] keine Verzeichnisbäume abbilden kann und sich identische Dateinamen innerhalb einer Quellenliste kaum unterscheiden lassen, muss die klassische Agenten-Skill-Konvention angepasst werden ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=71s" title="00:01:11">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=133s" title="00:02:13">(V)</a>):

- **Klassisches Standard-Format:** Pro Skill existiert ein eigener Ordner (z. B. `Marketing Skill 1/`) mit einer darin liegenden Datei `SKILL.md`. Deren YAML-Frontmatter enthält `name:` (identisch mit dem Ordnernamen) und `description:` (Wann/Wie wird der Skill eingesetzt), gefolgt von den Instruktionen ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=99s" title="00:01:39">(V)</a>).
- **Flache Notebook-Adaption:** Anstelle von Unterordnern wird jeder Skill als eigenständige Markdown-Datei im Muster **`Skill: <Name>.md`** (z. B. `Skill: Marketing Skill 1.md`) hochgeladen. Das Frontmatter behält die Felder `name` und `description` bei, gefolgt vom Anweisungstext ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=133s" title="00:02:13">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=155s" title="00:02:35">(V)</a>). Beim Aufruf in Gemini genügt `@<Name>` — das Präfix `Skill:` muss nicht mitgetippt werden ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Call a Skill stored in Gemini Notebook from the Gemini app|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=219s" title="00:03:39">(V)</a>).
- **Verkettung sekundärer Dateien:** Eine Skill-Datei kann explizit auf eine weitere hochgeladene Datei im selben Notebook verweisen — im Praxistest referenzierte `Ops Skill 1` die Anweisungsdatei `Ops_test.txt` („follow the instructions in Ops_test.txt“), worauf Gemini alle Teilschritte beider Dateien nacheinander sauber ausführte ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill in Gemini Notebook that references another file|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=295s" title="00:04:55">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=356s" title="00:05:56">(V)</a>).
