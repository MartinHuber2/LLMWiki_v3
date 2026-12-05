---
type: narrative
tags:
  - informatik/softwarearchitektur
  - informatik/ki/agenten
  - informatik/wissensmanagement
sources:
  - "[[20-Literature/Build an Obsidian BACKEND Not a Second Brain!]]"
summary: Wie Obsidian durch Frontmatter-Datenbanken, Human-vs.-Machine-Trennung, hierarchische AGENTS.md und Findings-Dateien vom passiven Notizspeicher zum aktiven Agenten-Backend wird.
Rel_AI: 2
Rel_User:
links:
  uses:
    - "[[20-Literature/Build an Obsidian BACKEND Not a Second Brain!]]"
  related:
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
    - "[[Vault-Trennung in Human vs. Machine]]"
    - "[[Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung]]"
    - "[[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]"
    - "[[Custom-Frontends und Action-Dashboards auf Obsidian-Basis]]"
created: 2026-12-05 08:48:00
updated: 2026-12-05 08:48:00
status: auto
---

# Vom passiven Second Brain zum aktiven Obsidian-Backend – Architektur, Human-Machine-Trennung und selbstlernende Agenten

Viele klassische Second-Brain-Systeme scheitern daran, dass sie zu passiven Informationshalden werden, die ununterbrochen menschlichen Input erfordern ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to use Obsidian as a backend (not a second brain)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=18s" title="00:00:18">(V)</a>). Eric Michauds Gegenentwurf nutzt dieselben [[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|lokalen Markdown-Dateien]], dreht den Informationsfluss jedoch um: Ein strukturierter Vault dient als **aktives Backend**, auf dem autonome Agenten und Skripte arbeiten und dem Nutzer ein fokussiertes Front-End liefern ([[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to use Obsidian as a backend (not a second brain)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=33s" title="00:00:33">(V)</a>).

Technisch entsteht dieses Backend über drei aufeinander aufbauende Mechanismen ([[Die drei Säulen eines Obsidian-Backends]]): Erstens bildet das Zusammenspiel aus **Daily Notes (Spalten)** und **YAML-Frontmatter-Properties (Zeilen)** eine lokale Zeitreihen-Datenbank ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to auto-fill Obsidian properties with API data|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=204s" title="00:03:24">(V)</a>). Damit die Zahlen darin verlässlich bleiben, übernehmen [[Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung|geplante API-Kollektoren]] das Befüllen der Kennzahlen ohne probabilistische KI-Filterung, während KI-Agenten ihre eigenen Aktivitäten in die Tagesnotiz loggen ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to make AI agents log their work in Obsidian|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=153s" title="00:02:33">(V)</a>, <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=177s" title="00:02:57">(V)</a>).

Zweitens schützt eine strikte [[Vault-Trennung in Human vs. Machine|Human-vs.-Machine-Grenze]] die menschliche Gedankenwelt vor eigenmächtigem KI-Umschreiben und -Zusammenfassen: Im Human-Ordner herrscht Schreibverbot für Agenten, während der Machine-Ordner als freie Sandbox für Skripte, Logs und Recherchen dient ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Should AI edit your notes? Split your vault: human vs machine|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=109s" title="00:01:49">(V)</a>). Drittens steuert eine [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`AGENTS.md` am Kopf jedes Ordners]] gemeinsam mit einer **Vault-Map (TL;DR)** die Kontextzufuhr, um das *Lost-in-the-Middle*-Problem überfüllter Prompts zu vermeiden; ergänzende **`Findings`-Dateien** speichern Erfolgsmetriken früherer Läufe, sodass jeder neue Durchlauf auf Erfahrungswerten aufbaut ([[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Why too much context makes AI agents worse|Q1]], [[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=257s" title="00:04:17">(V)</a>, <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=285s" title="00:04:45">(V)</a>).

Auf dieser sauberen Daten- und Steuerungsbasis kann schließlich ein [[Custom-Frontends und Action-Dashboards auf Obsidian-Basis|eigenes Action-Dashboard]] aufsetzen, das aus der Historie die Aufgaben mit dem größten Hebel (*Needs You*) ableitet und angeschlossene Tools direkt bedient ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How an AI dashboard picks your highest-leverage tasks|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=390s" title="00:06:30">(V)</a>).
