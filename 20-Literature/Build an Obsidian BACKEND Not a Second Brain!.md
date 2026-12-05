---
type: literature
tags:
  - informatik/softwarearchitektur
  - informatik/ki/agenten
  - informatik/wissensmanagement
source-type: video
source-ref: "https://www.youtube.com/watch?v=4z2i6UsQG1k"
author: "Eric Michaud"
year: "2026"
summary: Architekturvorstellung von Eric Michaud zur Nutzung von Obsidian als lokalem Agenten-Backend mit Human/Machine-Trennung, Frontmatter-Datenbank, API-Kollektoren, Vault-Map, Findings und Custom-UI.
tier: supporting
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[Vom passiven Second Brain zum aktiven Obsidian-Backend – Architektur, Human-Machine-Trennung und selbstlernende Agenten]]"
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
    - "[[Vault-Trennung in Human vs. Machine]]"
    - "[[KI-Wissensmanagement und LLM-Wikis]]"
created: 2026-12-05 08:48:00
updated: 2026-12-05 08:48:00
status: auto
---

# Build an Obsidian BACKEND Not a Second Brain!

## Zusammenfassung & Kernaussagen

Eric Michaud (2026) beschreibt, wie sich ein lokaler Obsidian-Vault von einer passiven Notizsammlung zu einem aktiven **Agenten-Backend** und operativen Tages-Betriebssystem ausbauen lässt ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to use Obsidian as a backend (not a second brain)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=0s" title="00:00:00">(V)</a>). In der Videobeschreibung listet er dazu u. a. den Tech-Stack aus Codex, Claude Code, GitHub CLI, Google Workspace CLI, dem Obsidian Skills Repo (Kepano/Quipano), Superpowers, Browser Harness (Browser-Use), Huashu Design, FFmpeg und Supabase auf ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md|Q1]], Intro/Beschreibung).

### 1. Textdateien als souveränes Fundament
Dass Obsidian „nur Textdateien in einem Ordner“ ist, sieht Michaud als entscheidenden Vorteil: Voller Datenbesitz, kein Cloud-/Abo-Lock-in, kein Export von Chat-Verläufen und sofortige Interoperabilität mit Claude Code, Codex, Pi, Hermes oder künftigen Werkzeugen ([[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]], [[Anbieterunabhängigkeit durch lokales Second Brain]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Is Obsidian just text files? Yes, and that's the point|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=49s" title="00:00:49">(V)</a>).

### 2. Vault-Trennung (Human vs. Machine) & `AGENTS.md`
Weil KI-Agenten dazu neigen, Inhalte eigenmächtig zusammenzufassen und Absichten zu verfälschen, zieht Michaud eine harte Schreibgrenze ([[Vault-Trennung in Human vs. Machine]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Is Obsidian just text files? Yes, and that's the point|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=78s" title="00:01:18">(V)</a>):
- **`Human`:** Daily Notes, Aufgaben, Projekte, Personen, eigener Kontext (Agent darf kopieren/verschieben, aber nicht editieren).
- **`Machine`:** Skripte, Logs, Recherche, Workflows (volle Schreib-/Editierrechte).
An der Spitze des Vaults und **jedes Ordners** liegt eine [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`AGENTS.md`]] als lokale Bedienungsanleitung und Sandbox-Regelwerk ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Should AI edit your notes? Split your vault: human vs machine|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=132s" title="00:02:12">(V)</a>).

### 3. Frontmatter-Datenbank, Auto-Logging & API-Kollektoren
Agenten tragen jede Aktivität selbst in die heutige Daily Note ein ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to make AI agents log their work in Obsidian|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=153s" title="00:02:33">(V)</a>). Gleichzeitig laufen zeitgesteuerte [[Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung|Kollektor-Skripte]] (YouTube API, Skool, Instagram, TikTok), die Metriken reproduzierbar und ohne probabilistische KI-Filter in die YAML-Frontmatter-Properties schreiben; konzeptionell ergeben Daily Notes (Spalten) und Frontmatter-Properties (Zeilen) eine lokale Datenbank ([[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to auto-fill Obsidian properties with API data|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=177s" title="00:02:57">(V)</a>).

### 4. Kontext-Disziplin & selbstlernende `Findings`
Das Überschwemmen von Agenten mit komplettem Vault-Kontext verschlechtert Ergebnisse (*Anfang und Ende bleiben, die Mitte geht verloren*) ([[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Why too much context makes AI agents worse|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=257s" title="00:04:17">(V)</a>). Deshalb liest der Agent zuerst eine kompakte **Vault-Map (TL;DR)**, holt die ordnerspezifische `AGENTS.md` sowie die Projekt-**`Findings`-Datei** (historische Performance-Daten, erfolgreiche Themen/Gags) und verbessert dadurch jeden Folgelauf ([[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=285s" title="00:04:45">(V)</a>).

### 5. Custom-Frontend & 3-Säulen-Fazit
Über demselben Markdown-Bestand sitzt ein ergonomisches [[Custom-Frontends und Action-Dashboards auf Obsidian-Basis|Custom-Frontend]] (UX angelehnt an Apple Music, PS5, Steam OS), das historische Daten für *„Needs You“*-Vorschläge nutzt und Aktionen direkt ausführt (Gmail-Entwurf/-Versand, Shorts-Erstellung, YouTube-Kommentar-Scraping über 5–10 Videos) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Can you build a custom app on top of Obsidian?|Q1]], [[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to research YouTube comments with AI agents|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=344s" title="00:05:44">(V)</a>). Zusammengefasst ruht das Backend auf [[Die drei Säulen eines Obsidian-Backends|drei Säulen]]: Markdown + Properties, `AGENTS.md` pro Ordner und `Findings`-Tracking ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#The 3 things that make an Obsidian backend work|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=455s" title="00:07:35">(V)</a>).

## Aus dieser Quelle hervorgegangene Notizen

- [[30-Narrative/Vom passiven Second Brain zum aktiven Obsidian-Backend – Architektur, Human-Machine-Trennung und selbstlernende Agenten|Vom passiven Second Brain zum aktiven Obsidian-Backend – Architektur, Human-Machine-Trennung und selbstlernende Agenten]]
- [[40-Permanent/Obsidian als Agenten-Backend und Frontmatter-Datenbank|Obsidian als Agenten-Backend und Frontmatter-Datenbank]]
- [[40-Permanent/Vault-Trennung in Human vs. Machine|Vault-Trennung in Human vs. Machine]]
- [[40-Permanent/Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien|Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]
- [[40-Permanent/Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung|Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung]]
- [[40-Permanent/Custom-Frontends und Action-Dashboards auf Obsidian-Basis|Custom-Frontends und Action-Dashboards auf Obsidian-Basis]]
- [[40-Permanent/Die drei Säulen eines Obsidian-Backends|Die drei Säulen eines Obsidian-Backends]]
- Aktualisiert (Q3): [[40-Permanent/Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]
- Aktualisiert (Q3): [[40-Permanent/CLAUDE.md als Verhaltensschicht für KI-Agenten|CLAUDE.md als Verhaltensschicht für KI-Agenten]]
- Aktualisiert (Q2): [[40-Permanent/Anbieterunabhängigkeit durch lokales Second Brain|Anbieterunabhängigkeit durch lokales Second Brain]]
- Aktualisiert (Q2): [[40-Permanent/Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis|Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]
