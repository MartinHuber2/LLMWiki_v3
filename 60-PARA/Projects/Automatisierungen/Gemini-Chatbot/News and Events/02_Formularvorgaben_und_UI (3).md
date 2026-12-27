---
type: specification
tags:
  - automatisierung/gemini-chatbot
  - projekt/news-and-events
  - ui-formular
created: 2026-12-15
updated: 2026-12-15
---

# 02 — Formularvorgaben, Exakte Bauanleitung & Strukturvorlage

> **Verknüpfte Dateien:** [[_Index]] · [[01_Systembeschreibung_und_Auftrag]] · [[03_Interessenprofil_und_Bewertungen]] · `news_and_events_form_template.js`
> **Pflegehinweis:** Diese Datei und `news_and_events_form_template.js` werden bei jeder Änderung an Formularaufbau, Feldern, Reitern oder Exportformat sofort aktualisiert.

## 1. Wiederverwendbare Code-Strukturdatei (`news_and_events_form_template.js`)
Im Ordner liegt die JavaScript-Modulvorlage `news_and_events_form_template.js`. Sie kapselt:
- `FORM_STRUCTURE_SPEC`: Die verbindlichen Hauptreiter (`1. Meldungen`, `2. Veranstaltungen`, `3. Regeln`), Nachrichten-Unterreiter (`Weltpolitik`, `Wissenschaft (Großes Bild)`, `Politik Österreich`, `Blind Spots / Horizonterweiterung`), Veranstaltungs-Unterreiter (`Wissenschaft, Natur & Geschichte`, `Blind Spots / Horizonterweiterung`), Bewertungsstufen (`1–5`), Detailgrad-Optionen (`zu niedrig`, `genau passend`, `zu hoch`), Vormerk-Optionen und das Export-Präfix (`FEEDBACK-EXPORT`).
- `buildCompactFeedbackFormHTML(payload)`: Erzeugt aus einem tagesaktuellen `payload`-Objekt (`dateLabel`, `news[]`, `events[]`) direkt die vollständige, eigenständige HTML-Web-App mit Live-Update des **Live-Chat-Exports**.

## 2. Exakte Rekonstruktionsbeschreibung des Formulars
Wenn ein Formular neu erzeugt wird, muss es exakt nach folgender Bauart aufgebaut werden:
1. **Hauptebene:** Drei Reiter nebeneinander: `1. Meldungen`, `2. Veranstaltungen`, `3. Regeln`.
2. **Unterthemen-Ebene:**
   - In `1. Meldungen` wählen Unterreiter zwischen `Weltpolitik`, `Wissenschaft (Großes Bild)`, `Politik Österreich` und `Blind Spots / Horizonterweiterung`.
   - In `2. Veranstaltungen` wählen Unterreiter zwischen `Wissenschaft, Natur & Geschichte` und `Blind Spots / Horizonterweiterung`.
3. **Strikte Einzelbeitrags-Ebene (1 Eintrag = 1 eigener Reiter):**
   - **Keine Zusammenfassungen mehrerer Einträge:** Es dürfen **niemals** mehrere Veranstaltungen oder mehrere Meldungen in einem gemeinsamen Reiter-Eintrag zusammengefasst werden (auch nicht bei Blind Spots), damit jeder Beitrag und jeder Termin getrennt bewertet, kommentiert und in den Kalender übernommen werden kann.
   - Innerhalb jedes Unterthemas erhält ausnahmslos **jeder einzelne Eintrag** einen eigenen Unterreiter mit **kurzem beschreibendem Titel** (nicht bloß „1, 2, 3“), sodass immer nur ein einzelner Beitrag gleichzeitig sichtbar ist.
4. **Inhalt & Deep-Link:** Jeder Beitrag zeigt Titel, Rubrik/Quelle bzw. Institution/Ort, Datum/Uhrzeit, einen direkten klickbaren Link auf die konkrete Einzelveranstaltung bzw. Langform-Nachricht (`target="_blank" rel="noopener noreferrer"`) sowie die getrennte Darstellung von **Fakten** und **Einschätzung**.
5. **Vertikal gestapelte Steuerelemente (ohne Überlappung):**
   - `Relevanz / Gesamtwert (1–5)`
   - `Interesse (1–5)`
   - `Anspruch / Detailgrad` (`zu niedrig` – `genau passend` – `zu hoch`)
   - **Nur bei `2. Veranstaltungen`:** Eigene Checkbox zur Übernahme von Datum, Uhrzeit, Ort und Link in den Google Kalender.
   - `Kommentar / Notiz` als **4-zeiliges Textfeld**.
   - `Vormerken für` (`Tiefere Analyse`, `Vergleich / Kontrast`, `Notiz / Wiki-Übernahme`).
6. **Reiter `3. Regeln` & Live-Chat-Export:** Im Regel-Reiter liegt ein **4-zeiliges Textfeld** für Regel-Nachschärfungen; unterhalb der Hauptreiter steht dauerhaft der **Live-Chat-Export** inklusive **Kopier-Button**, der bei jeder Eingabe live aktualisiert wird.
