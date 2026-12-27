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
Das interaktive Bewertungsformular wird als **eigenständige, kompakte HTML-Web-App** ohne externe Abhängigkeiten erzeugt, sodass alle Beiträge und Steuerelemente sofort beim Laden sichtbar und bedienbar sind.

## 2. Aufbau der Haupt- und Unterreiter
- **Drei Hauptreiter:**
  1. `1. Meldungen`
  2. `2. Veranstaltungen`
  3. `3. Regeln` (inkl. Vormerk-/Vertiefungs- und Regel-Nachschärfungsbereich)
- **Untergeordnete Reiter (Sub-Tabs):**
  - Innerhalb von `1. Meldungen` und `2. Veranstaltungen` erhält jeder Einzelbeitrag einen eigenen Unterreiter, sodass immer nur ein Beitrag gleichzeitig angezeigt wird (maximale Kompaktheit).
  - Die Beschriftung der Unterreiter besteht aus einem **kurzen beschreibenden Titel** (nicht bloß „Meldung 1, 2, 3“).

## 3. Inhalt & Bewertungsfelder pro Einzelbeitrag
Jeder Beitrag zeigt im Formular:
1. **Metadaten & Text:** Titel, Rubrik/Quelle, Datum (bzw. Datum/Uhrzeit/Ort bei Veranstaltungen), klickbarer Original-Weblink (`target="_blank" rel="noopener noreferrer"`), vollständiger Einordnungstext mit klarer Trennung von **Fakten** und **Einschätzung**.
2. **Sauber untereinander angeordnete Bewertungsfelder (ohne Überlappung):**
   - **Relevanz / Gesamtwert:** Skala `1–5`
   - **Interesse:** Skala `1–5`
   - **Anspruch / Detailgrad:** `zu niedrig` – `genau passend` – `zu hoch`
   - **Kommentar-/Notizfeld:** **4-zeiliges Textfeld** (für Rückfragen, Widersprüche, Vergleiche mit bisherigen Themen oder Wiki-Notizen)
   - **Vormerk-Optionen:** Auswahl für tiefere Analyse, Vergleich/Kontrast zu bekannten Themen oder Notiz-/Wiki-Übernahme.

## 4. Reiter „3. Regeln“ & Live-Chat-Export
- **Reiter `3. Regeln`:** Enthält ein **4-zeiliges Textfeld** für Nachschärfungen zu Themen, Quellen, Detailtiefe oder Ausschlussfiltern sowie eine Vormerk-/Notizübersicht.
- **Live-Chat-Export (unterhalb der Hauptreiter):**
  - Ein fortlaufender Copy-&-Paste-Textblock inklusive **Kopier-Button**, der alle vorgenommenen Bewertungen, Vormerkungen, Kommentare und Regeländerungen live in einem kompakten `[FEEDBACK-EXPORT | DATUM]`-Format zusammenfasst, damit er direkt in den Chat zurückkopiert werden kann.
