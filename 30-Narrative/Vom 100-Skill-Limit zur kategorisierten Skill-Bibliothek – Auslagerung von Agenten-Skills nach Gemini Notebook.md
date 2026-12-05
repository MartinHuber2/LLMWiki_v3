---
type: narrative
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - meta/skill
sources:
  - "[[20-Literature/Can Gemini Run Skills Stored in Gemini Notebook]]"
summary: Wie sich durch Format-Adaption und Dateiuploads in Gemini Notebook das 100-Skill-Limit sowie die fehlende Ordnerstruktur der Gemini App umgehen lassen.
Rel_AI: 2
Rel_User:
links:
  uses:
    - "[[20-Literature/Can Gemini Run Skills Stored in Gemini Notebook]]"
  related:
    - "[[Gemini Notebook als skalierbare Skill-Bibliothek]]"
    - "[[Adaption des SKILL.md-Formats für Gemini Notebook]]"
    - "[[Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)]]"
    - "[[Entscheidungskriterien für eine Notebook-Skill-Bibliothek]]"
created: 2026-12-05 08:51:00
updated: 2026-12-05 08:51:00
status: auto
---

# Vom 100-Skill-Limit zur kategorisierten Skill-Bibliothek – Auslagerung von Agenten-Skills nach Gemini Notebook

In der Gemini App stößt die Verwaltung wachsender Skill-Sammlungen (Stand Ende November 2026) schnell an zwei Grenzen: Maximal **100 Skills** und das Fehlen jeglicher Kategorisierung ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Why use Gemini Notebook as a Skill library?|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Organize Skills into categories in Gemini Notebook|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=4s" title="00:00:04">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=450s" title="00:07:30">(V)</a>). Die Auslagerung in [[Gemini Notebook als skalierbare Skill-Bibliothek|Gemini Notebook]] (`notebook.google.com`) löst beide Probleme durch bis zu 50 (Free) bzw. 300 (Pro) Quellen je Notebook, beliebige Multi-Notebook-Skalierung und automatische Quersuche über alle Notebooks ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=632s" title="00:10:32">(V)</a>).

Damit die Ausführung in der Praxis funktioniert, sind jedoch zwei technische Bedingungen zwingend: Erstens erfordert das flache Quellenmodell eine [[Adaption des SKILL.md-Formats für Gemini Notebook|Umbenennung von `Ordner/SKILL.md` auf `Skill: <Name>.md`]] inklusive Unterstützung für sekundäre `.txt`-Referenzdateien ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Adapt the SKILL.md format for Gemini Notebook Sources|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill in Gemini Notebook that references another file|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=133s" title="00:02:13">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=295s" title="00:04:55">(V)</a>). Zweitens greift die [[Quelltyp-Restriktion in Gemini Notebook (Dateiquellen vs. native Notizen)|Quelltyp-Restriktion]]: Native Notebook-Notizen werden beim `@`-Aufruf vollständig ignoriert, weshalb ausschließlich explizit hochgeladene `.md`- oder `.txt`-Dateien genutzt werden dürfen ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Test a Skill stored as a notebook note (Does Not Work)|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=504s" title="00:08:24">(V)</a>).

Sind beide Bedingungen erfüllt, lassen sich Skills sowohl aus der Seitenleiste als auch aus jedem regulären Chat per `@Gemini Notebook` ansteuern und übersichtlich nach Fachbereichen wie *Marketing*, *Sales* und *Operations* gruppieren ([[Aufruf und Kategorisierung von Notebook-Skills im Gemini-Chat]]) — eingeschränkt nur dort, wo eine harte Policy zwingend das klassische `folder/SKILL.md`-Layout verlangt ([[Entscheidungskriterien für eine Notebook-Skill-Bibliothek]]) ([[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#Connect Gemini Notebook from a regular chat|Q1]], [[10-Raw/Can Gemini Run Skills Stored in Gemini Notebook (Quelle).md#When a notebook skill library makes sense|Q1]], <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=372s" title="00:06:12">(V)</a>, <a href="https://www.youtube.com/watch?v=ZYu1Vfqk7lo&t=580s" title="00:09:40">(V)</a>).
