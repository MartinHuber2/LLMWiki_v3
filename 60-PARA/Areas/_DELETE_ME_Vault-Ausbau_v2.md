---
type: area
status: active
created: 2026-11-25
updated: 2026-11-25
tags:
  - meta/area
  - architektur
  - llm-wiki
  - chrome-extension
---

# Area: Vault-Ausbau (LLMWiki_V4)

> **Zweck:** Laufende Weiterentwicklung, Architektur-Entscheidungen und Ergebnisprotokoll des `LLMWiki_V4` ohne Abschlussdatum (PARA-Area). Wird bei jeder neuen Erkenntnis oder Revision automatisch aktualisiert.

---

## 1. Technische Infrastruktur & Synchronisation
- **PC-Setup:** Windows-PC mit Google Drive App (lokales Laufwerk); Obsidian und Antigravity greifen direkt auf den Drive-Ordner `LLMWiki_V4` zu.
- **Android-Tablet-Setup:** Da Antigravity nicht auf Android läuft, übernimmt **Gemini** (mit direktem Google-Drive-Schreibzugriff) die mobilen Aufgaben:
  - Schnelles Ablegen von Quellen/Videos in `10-Raw/Waiting_For_Ingestion/`.
  - Ausführung des **KI-Lerncoachs** (Spaced Repetition, Sokratischer Dialog) inklusive direkter Fortschrittsprotokollierung in `99-System/Config/Lernprofil.md` bzw. `10-Raw/Waiting_For_Ingestion/`.
- **Aufgabenteilung (Dual-Engine-Prinzip):**
  - **Antigravity (PC):** Schwere Ingestion (PDF-Konvertierung, Python-Skripte, Massen-Atomisierung, Git-Commits, Refactoring).
  - **Gemini (PC & Tablet):** System-Architektur, Lerntutor-Sessions, mobile Quellen-Erfassung und kontinuierliche Pflege dieser Area-Notiz.

## 2. Laufende Ausbau-Vorhaben im Vault
- **Übersichtlichkeit & Cockpit (`Home.md`):** Aufbau einer kompakten Startseite mit Schnellzugriff auf aktive Projekte, fällige Lernthemen und die 3 wichtigsten Workflows, damit der Einstieg nach Pausen sofort gelingt.
- **Lebensbereiche (`60-PARA/Areas/`):** Schrittweiser Ausbau des reinen Wissens-Wikis zu einem umfassenden Lebens-Vault.
- **KI-Lerncoach (`99-System/Config/Lernprofil.md`):** Plattformübergreifende Nutzung über Gemini (PC & Tablet) für Spaced Repetition und Sokratischen Dialog.

## 3. Verknüpfte Pilotprojekte
- **Google Chrome Add-on & KI-gesteuertes Programmieren:** Entwicklung eines einfachen Chrome-Add-ons ohne Vorkenntnisse als praktisches Lernfeld für KI-gestützte Programmierprinzipien (Spec-Driven Development, Context Engineering, kleine Iterationen). Verwaltung in einer schlanken Projekt-Notiz unter `60-PARA/Projects/`.

## 4. Offene / Nächste Schritte
1. **Konkretisierung des Chrome-Add-ons:** Welches konkrete Alltagsproblem soll das Add-on lösen (z. B. ein „1-Klick-Clipper“ für Webseiten/YouTube-Links direkt in den Vault-Eingang oder ein anderes Tool)?
2. **Schlanke Projekt-Notiz:** Aufsetzen von `60-PARA/Projects/Chrome-Addon.md` für Spezifikation, Lernmeilensteine und Antigravity-Prompts.
3. **Bereinigung & Cockpit (`Home.md`):** Überarbeitung der Startseite.
