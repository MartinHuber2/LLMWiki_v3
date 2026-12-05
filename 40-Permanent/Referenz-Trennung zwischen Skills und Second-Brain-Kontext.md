---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/softwarearchitektur
  - meta/skill
summary: Abgrenzung von ausführbaren Skills (im Account/Runtime belassen) gegenüber geteilten Referenzdokumenten (zentral im Second Brain gespeichert) zur Vermeidung redundanter Skill-Updates.
tier: core
Rel_AI: 4
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Single Source of Truth für Zahlen und Regeln im Wiki]]"
  contradicts:
    - "[[Gemini Notebook als skalierbare Skill-Bibliothek]]"
created: 2026-12-05 09:04:00
updated: 2026-12-05 09:09:00
status: auto
---

# Referenz-Trennung zwischen Skills und Second-Brain-Kontext

Wenn viele Agenten-Skills dieselben Hintergrunddokumente benötigen (z. B. Unternehmensstrategie, *Brand Voice*, Angebots- und Preislisten für LinkedIn-, Newsletter-, E-Mail- und Call-Prep-Skills), führt das direkte Einbetten von Dateien innerhalb der einzelnen Skills zu massiver Redundanz: Bei zehn Skills existieren zehn Kopien der Strategie, und bei Änderungen arbeitet ein Großteil der Skills unbemerkt mit veralteten Ständen ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #12|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1150s" title="00:19:10">(V)</a>).

**Architektonische Trennung nach Ben AI (Tip #12):**
- **Referenzdokumente ins Second Brain:** Alle geteilten und veränderlichen Wissensdokumente liegen an exakt einer Stelle im Second Brain; jeder Skill wird angewiesen, beim Lauf direkt auf diese Pfad-Referenz zuzugreifen (*Single Source of Truth*) ([[Single Source of Truth für Zahlen und Regeln im Wiki]]) ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #12|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1178s" title="00:19:38">(V)</a>).
- **Skills selbst *nicht* im Second Brain speichern:** Umgekehrt rät Ben AI ausdrücklich davon ab, die ausführbaren Skill-Dateien im Second Brain abzulegen, da dies dort schnell zu Unordnung führt und die Skill-Wartung erschwert — Skills verbleiben im jeweiligen Claude-/Anbieter-Account ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #12|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1207s" title="00:20:07">(V)</a>). *(Kontrast: Wenn allerdings das 100-Skill-Limit einer Plattform erreicht wird, wählt der Workaround [[Gemini Notebook als skalierbare Skill-Bibliothek]] bewusst den gegenteiligen Weg der Auslagerung in ein externes Repository.)*^[inferred]

Julian Ivanov bestätigt exakt diesen Vorteil anhand von `SKILL.md`-Prozessen für LinkedIn-Posts und Kunden-E-Mails: Verweisen beide Skills auf dieselbe Schreibstil-Datei im `Kontext/`-Ordner des Second Brains, überträgt sich eine dort ergänzte Regel (wie der Verzicht auf Gedankenstriche) sofort und konsistent auf alle Skills ohne Duplikate pflegen zu müssen ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q2]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=424s" title="00:07:04">(V)</a>, <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=502s" title="00:08:22">(V)</a>).
