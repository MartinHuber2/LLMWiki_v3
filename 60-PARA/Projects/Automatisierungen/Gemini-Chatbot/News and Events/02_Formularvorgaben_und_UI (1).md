---
type: specification
tags:
  - automatisierung/gemini-chatbot
  - projekt/news-and-events
  - ui-formular
created: 2026-12-15
updated: 2026-12-15
---

# 02 — Formularvorgaben & Interaktive Oberfläche

> **Verknüpfte Dateien:** [[_Index]] · [[01_Systembeschreibung_und_Auftrag]] · [[03_Interessenprofil_und_Bewertungen]]

## 1. Technische Grundregel
Das interaktive Bewertungsformular wird als **eigenständige, kompakte HTML-Web-App** ohne externe Abhängigkeiten erzeugt, sodass alle Beiträge, Reiter und Steuerelemente sofort beim Laden sichtbar und bedienbar sind.

## 2. Mehrstufiger Reiter-Aufbau (Hauptreiter → Unterthemen → Einzelbeiträge)
- **Drei Hauptreiter:**
  1. `1. Meldungen`
  2. `2. Veranstaltungen`
  3. `3. Regeln` (inkl. Vormerk-/Vertiefungs- und Regel-Nachschärfungsbereich)
- **Unterthemen-Reiter innerhalb von `1. Meldungen`:**
  - Der Hauptreiter `1. Meldungen` ist durch weitere Unterreiter in **Unterthemen** gegliedert:
    - z. B. `Weltpolitik`, `Wissenschaft (Großes Bild)`, `Politik Österreich`, sowie verpflichtend `Blind Spots / Horizonterweiterung`.
  - Innerhalb jedes Unterthemas führen **Einzelbeitrags-Unterreiter** (mit kurzem beschreibendem Titel statt bloßer Nummern) zu den einzelnen Meldungen, sodass immer nur ein Beitrag gleichzeitig sichtbar ist (maximale Kompaktheit).
- **Unterthemen- & Einzeltermin-Reiter innerhalb von `2. Veranstaltungen`:**
  - Auch `2. Veranstaltungen` nutzt Unterreiter: eine Gliederung nach Unterthemen (z. B. `Wissenschaft & Natur`, `Geschichte & Kultur`, sowie verpflichtend `Blind Spots / Horizonterweiterung`) und darunter beschreibende Unterreiter für jede einzelne Veranstaltung.

## 3. Inhalt, Deep-Links & Bewertungsfelder pro Einzelbeitrag
Jeder Beitrag zeigt im Formular:
1. **Metadaten & Text:** Titel, Rubrik/Quelle, Datum (bzw. Datum, Uhrzeit und Ort bei Veranstaltungen), **klickbarer direkter Deep-Link** zur konkreten Einzelveranstaltung bzw. Langform-Nachricht (`target="_blank" rel="noopener noreferrer"` – keine bloßen Übersichtsseiten-Links, sofern Einzellinks existieren), sowie der vollständige Einordnungstext mit klarer Trennung von **Fakten** und **Einschätzung**.
2. **Sauber untereinander angeordnete Bewertungsfelder (ohne Überlappung):**
   - **Relevanz / Gesamtwert:** Skala `1–5`
   - **Interesse:** Skala `1–5`
   - **Anspruch / Detailgrad:** `zu niedrig` – `genau passend` – `zu hoch`
   - **Nur bei `2. Veranstaltungen` — Eigene Kalender-Checkbox:**
     - Explizite Checkbox (`[ ] Termin (Datum, Uhrzeit, Ort & Link) in meinen Google Kalender übernehmen`), die bei Aktivierung alle Termindaten direkt in den Live-Chat-Export schreibt.
   - **Kommentar-/Notizfeld:** **4-zeiliges Textfeld** (für Rückfragen, Widersprüche, Vergleiche mit bisherigen Themen oder Wiki-Notizen).
   - **Vormerk-Optionen:** Auswahl für tiefere Analyse, Vergleich/Kontrast zu bekannten Themen oder Notiz-/Wiki-Übernahme.

## 4. Reiter „3. Regeln“ & Live-Chat-Export
- **Reiter `3. Regeln`:** Enthält ein **4-zeiliges Textfeld** für Nachschärfungen zu Themen, Quellen, Detailtiefe oder Ausschlussfiltern sowie eine Übersicht der vorgemerkten Beiträge.
- **Live-Chat-Export (unterhalb der Hauptreiter):**
  - Ein fortlaufender Copy-&-Paste-Textblock inklusive **Kopier-Button**, der alle vorgenommenen Bewertungen, **Kalender-Übernahme-Häkchen (samt Datum/Uhrzeit/Ort/Link)**, Vormerkungen, Kommentare und Regeländerungen live in einem kompakten `[FEEDBACK-EXPORT | DATUM]`-Format zusammenfasst, damit er direkt in den Chat zurückkopiert werden kann.
