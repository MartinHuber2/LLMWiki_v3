---
type: meta
tags:
  - meta/index
  - automatisierung/gemini-chatbot
  - projekt/news-and-events
created: 2026-12-15
updated: 2026-12-15
---

# Index — News and Events (Gemini-Chatbot Automatisierung)

> **Zweck dieses Ordners:** Persistentes KI-Gedächtnis und nahtlose Session-Übergabe für das automatisierte News- & Veranstaltungs-System im Obsidian Vault `LLMWiki_V4` (`60-PARA/Projects/Automatisierungen/Gemini-Chatbot/News and Events/`).

## Dateistruktur & Zuständigkeiten (KI-Einstiegspunkt)

| Datei | Rolle & Inhalt | Wann lesen / aktualisieren? |
| :--- | :--- | :--- |
| **[[_Index]]** (`_Index.md`) | Einstiegspunkt und Übersicht für die KI bei jedem Chat-Start. | Zu Beginn jeder neuen Session prüfen. |
| **[[01_Systembeschreibung_und_Auftrag]]** (`01_Systembeschreibung_und_Auftrag.md`) | Gesamter Systemauftrag, Workflow, Themenfokus, Fakten-/Einschätzungs-Trennung, Kalender-Dublettenregel (identischer Startzeitpunkt) und Output-Pflichten. | Bei jedem Chat-Start lesen; nur bei Workflow-Änderungen anpassen. |
| **[[02_Formularvorgaben_und_UI]]** (`02_Formularvorgaben_und_UI.md`) | Exakter Aufbau der interaktiven HTML-Web-App (3 Hauptreiter, beschreibende Sub-Tabs, Bewertungsfelder, Weblinks, Live-Chat-Export). | Vor jeder Generierung eines interaktiven Bewertungsformulars lesen. |
| **[[03_Interessenprofil_und_Bewertungen]]** (`03_Interessenprofil_und_Bewertungen.md`) | Verdichtetes Interessenprofil, gelernte Gewichtungen, bisherige Nutzer-Bewertungen und Ausschlussliste bereits behandelter Themen/Termine. | Vor jeder Themenauswahl lesen und nach jedem `[FEEDBACK-EXPORT]` sofort aktualisieren. |

## Schnellstart für einen neuen Chat (Nahtlose Fortsetzung)

1. **Kontext laden:** Lese zuerst `01_Systembeschreibung_und_Auftrag.md`, `02_Formularvorgaben_und_UI.md` und `03_Interessenprofil_und_Bewertungen.md`.
2. **Aktuellen Stand prüfen:** Beachte die Ausschlussliste in `03_Interessenprofil_und_Bewertungen.md`, damit keine bereits bewerteten oder kommentierten Meldungen/Dauerangebote erneut vorgeschlagen werden.
3. **Ausgabe erzeugen:** Erstelle die streng getrennten Blöcke (**1. Meldungen** und **2. Veranstaltungen** ab dem jeweiligen Tagesdatum im Großraum Innsbruck–Wipptal) sowie das kompakte interaktive Formular inklusive **Live-Chat-Export** und abschließendem **Kompakt-Status**.
4. **Feedback einarbeiten:** Sobald ein `[FEEDBACK-EXPORT]` zurückkommt, aktualisiere `03_Interessenprofil_und_Bewertungen.md` (und bei Regeländerungen `01_Systembeschreibung_und_Auftrag.md`).
