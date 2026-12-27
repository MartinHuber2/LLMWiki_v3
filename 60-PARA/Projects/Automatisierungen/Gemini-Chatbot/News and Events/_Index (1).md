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

## Verpflichtende Aktualisierungsregel (Dauerhaftes KI-Gedächtnis)
- **Ständige Pflege:** Alle Dateien in diesem Ordner (`_Index.md`, `01_Systembeschreibung_und_Auftrag.md`, `02_Formularvorgaben_und_UI.md`, `03_Interessenprofil_und_Bewertungen.md`) **müssen kontinuierlich und unmittelbar aktuell gehalten werden**.
- **Wann aktualisieren?**
  1. Nach **jedem** erhaltenen `[FEEDBACK-EXPORT]` aus dem Bewertungsformular (neue Bewertungen, Notizen, Vormerkungen und Ausschlüsse in `03_Interessenprofil_und_Bewertungen.md` nachtragen).
  2. Nach **jeder** vom Nutzer geäußerten Regel-, Filter-, Themen- oder Formular-Änderung (unmittelbar in `01_Systembeschreibung_und_Auftrag.md` und/oder `02_Formularvorgaben_und_UI.md` eintragen).
  3. Nach **jeder** ausgelieferten News-/Veranstaltungsübersicht, damit bereits vorgeschlagene Themen und Termine in `03_Interessenprofil_und_Bewertungen.md` protokolliert sind und nicht doppelt erscheinen.

## Dateistruktur & Zuständigkeiten (KI-Einstiegspunkt)

| Datei | Rolle & Inhalt | Wann lesen / aktualisieren? |
| :--- | :--- | :--- |
| **[[_Index]]** (`_Index.md`) | Einstiegspunkt, Pflege-Pflichten und Übersicht für die KI bei jedem Chat-Start. | Zu Beginn jeder neuen Session lesen; bei Strukturänderungen aktualisieren. |
| **[[01_Systembeschreibung_und_Auftrag]]** (`01_Systembeschreibung_und_Auftrag.md`) | Gesamter Systemauftrag, Workflow, Themenfokus (inkl. Blind-Spot-Kategorie), Deep-Link-Pflicht, Kalender-Dublettenregel und Output-Pflichten. | Bei jedem Chat-Start lesen; bei Regeländerungen sofort aktualisieren. |
| **[[02_Formularvorgaben_und_UI]]** (`02_Formularvorgaben_und_UI.md`) | Exakter Aufbau der interaktiven HTML-Web-App (Hauptreiter, Unterthemen-Reiter, Einzelbeitrags-Reiter, Blind-Spot-Kategorie, Kalender-Checkbox bei Veranstaltungen, Deep-Links, Live-Chat-Export). | Vor jeder Generierung eines interaktiven Bewertungsformulars lesen; bei UI-Wünschen sofort aktualisieren. |
| **[[03_Interessenprofil_und_Bewertungen]]** (`03_Interessenprofil_und_Bewertungen.md`) | Verdichtetes Interessenprofil, gelernte Gewichtungen, bisherige Nutzer-Bewertungen und Ausschlussliste bereits behandelter Themen/Termine. | Vor jeder Themenauswahl lesen und nach jedem `[FEEDBACK-EXPORT]` bzw. Durchlauf sofort aktualisieren. |

## Schnellstart für einen neuen Chat (Nahtlose Fortsetzung)

1. **Kontext laden:** Lese zuerst `_Index.md`, `01_Systembeschreibung_und_Auftrag.md`, `02_Formularvorgaben_und_UI.md` und `03_Interessenprofil_und_Bewertungen.md`.
2. **Aktuellen Stand prüfen:** Beachte die Ausschlussliste in `03_Interessenprofil_und_Bewertungen.md`, damit keine bereits bewerteten oder kommentierten Meldungen/Dauerangebote erneut vorgeschlagen werden.
3. **Ausgabe erzeugen:** Erstelle die streng getrennten Blöcke (**1. Meldungen** mit Unterthemen inkl. Blind-Spot-Kategorie und **2. Veranstaltungen** ab dem jeweiligen Tagesdatum im Großraum Innsbruck–Wipptal inkl. Blind-Spot-Kategorie und Deep-Links) sowie das kompakte interaktive Formular (inkl. Kalender-Übernahme-Checkboxen bei Veranstaltungen und **Live-Chat-Export**) und den abschließenden **Kompakt-Status**.
4. **Dateien aktuell halten:** Aktualisiere die betreffenden Markdown-Dateien im Drive-Ordner `News and Events` laufend nach jeder Interaktion mit neuen Bewertungen, Regelanpassungen oder ausgelieferten Beiträgen.
