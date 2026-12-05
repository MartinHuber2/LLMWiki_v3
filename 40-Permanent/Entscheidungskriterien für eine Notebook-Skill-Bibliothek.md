---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/softwarearchitektur
summary: Wann eine Auslagerung von Skills in Gemini Notebook sinnvoll ist (Nähe zum 100-Skill-Limit, Ordnungsbedarf) vs. harte Ausschlusskriterien (zwingende folder/SKILL.md-Richtlinien, Plattformrisiko).
tier: core
Rel_AI: 5
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Gemini Notebook als skalierbare Skill-Bibliothek]]"
    - "[[Adaption des SKILL.md-Formats für Gemini Notebook]]"
created: 2026-12-05 08:51:00
updated: 2026-12-05 08:51:00
status: auto
---

# Entscheidungskriterien für eine Notebook-Skill-Bibliothek

Ob der Einsatz von [[Gemini Notebook als skalierbare Skill-Bibliothek|Gemini Notebook]] als Skill-Bibliothek sinnvoll ist, hängt von zwei klaren Kriterien ab ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=563s" title="00:09:23">(V)</a>):

- **Wann es sich lohnt:** Wenn ein Nutzer am oder nahe am **100-Skill-Limit** der Gemini App arbeitet oder seine zahlreichen Skills sauber in **Kategorien** strukturieren möchte und dabei bereit ist, auf eine [[Adaption des SKILL.md-Formats für Gemini Notebook|flache Dateibenennung]] auszuweichen ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=580s" title="00:09:40">(V)</a>).
- **Wann es ausscheidet:** Sobald Unternehmens- oder persönliche Richtlinien zwingend die klassische Verzeichnisstruktur `Ordner/SKILL.md` vorschreiben, ist dieser Ansatz ungeeignet, da Gemini Notebook keine Ordner unterstützt ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=602s" title="00:10:02">(V)</a>). Zudem bleibt der Workaround von künftigen Produktänderungen durch Google abhängig ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=685s" title="00:11:25">(V)</a>).
