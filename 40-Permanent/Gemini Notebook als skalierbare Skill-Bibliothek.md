---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - meta/skill
summary: Workaround gegen das 100-Skill-Limit und fehlende Ordner in der Gemini App durch Auslagerung von Markdown-Skills in kategorisierbare, global durchsuchbare Gemini Notebooks (50 Free / 300 Pro Quellen je Notebook).
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Adaption des SKILL.md-Formats für Gemini Notebook]]"
    - "[[Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)]]"
  related:
    - "[[Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat]]"
    - "[[Entscheidungskriterien für eine Notebook-Skill-Bibliothek]]"
created: 2026-12-05 08:51:00
updated: 2026-12-05 08:51:00
status: auto
---

# Gemini Notebook als skalierbare Skill-Bibliothek

Die Gemini App besitzt (Stand Ende November 2026) zwei strukturelle Beschränkungen für Power-User: ein hartes Maximum von **100 Skills** sowie das Fehlen jeglicher Kategorisierung oder Ordnerstruktur (lediglich eine Filterung nach „installiert“ und „nicht installiert“) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Why use Gemini Notebook as a Skill library?|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Organize Skills into categories in Gemini Notebook|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=4s" title="00:00:04">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=450s" title="00:07:30">(V)</a>).

**Architektonischer Workaround:** **Gemini Notebook** (`notebook.google.com`, ehemals NotebookLM) lässt sich als externes, durchsuchbares und kategorisierbares Skill-Repository nutzen ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Why use Gemini Notebook as a Skill library?|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=28s" title="00:00:28">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=706s" title="00:11:46">(V)</a>):
- **Skalierbare Kapazität:** Ein einzelnes Notebook fasst bis zu **50 Quellen im Free-Plan** bzw. **300 Quellen im Pro-Plan**; bei Bedarf lassen sich beliebig viele weitere Notebooks anlegen (`Skill Vault 2`, `Skill Vault 3` usw.), ohne dass ein festes Gesamtlimit bekannt ist ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=632s" title="00:10:32">(V)</a>).
- **Globale Quersuche:** Verbindet man einen Chat mit `@Gemini Notebook`, durchsucht Gemini automatisch **alle** vorhandenen Notebooks nach dem per `@<Skill-Name>` angeforderten Skill — das konkrete Ziel-Notebook muss beim Aufruf nicht explizit genannt werden ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=651s" title="00:10:51">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=676s" title="00:11:16">(V)</a>).

Voraussetzung für die Funktionsfähigkeit sind die [[Adaption des SKILL.md-Formats für Gemini Notebook|Flachstruktur-Adaption des Skill-Formats]] sowie die strikte Beachtung der [[Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)|Quelltyp-Restriktion (Dateiupload statt nativer Notizen)]] ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill stored as a notebook note (Does Not Work)|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=133s" title="00:02:13">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=504s" title="00:08:24">(V)</a>).
