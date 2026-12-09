---
type: project
status: auto
tags:
  - informatik/ki/agenten
  - informatik/softwarearchitektur
  - geisteswissenschaften/bildung/digitalisierung
  - meta/project
  - u/diplomarbeit
summary: Genehmigter offizieller ABA-Diplomarbeit-Antrag für Feynman - KI-Agent für personalisiertes Lernen (Rojat Camgöz & Enes Bardakçi, 5BHWII, genehmigt 21.10.2026, Abgabe 02.04.2027).
Rel_AI: 2
Rel_User:
links:
  derived_from:
    - "[[10-Raw/DA1.md]]"
  related:
    - "[[60-PARA/Projects/DA-2026-27_Feynman/_Uebersicht_Feynman]]"
created: 2026-12-09 13:45:00
updated: 2026-12-09 13:45:00
---

# Genehmigter Diplomarbeit-Antrag — Feynman (`21.10.2026`)

> **Quelle:** Offizielle ABA-Portal-Detailansicht ([[10-Raw/DA1.md#Seite 1|Q1]], `10-Raw/DA1.pdf`, 5 Seiten). Interne Ablage zu [[60-PARA/Projects/DA-2026-27_Feynman/_Uebersicht_Feynman|DA Feynman]].

---

## 1. Stammdaten & Genehmigungsstatus

- **Thema:** *Feynman - KI-Agent für personalisiertes Lernen* (Diplomarbeit, Schuljahr `2026/27`, Klasse `5BHWII`, Abteilung `WII`) ([[10-Raw/DA1.md#Seite 1|Q1]], [[10-Raw/DA1.md#Seite 2|Q1]]).
- **Verordneter spätester Abgabetermin:** `02.04.2027` · **Aufwand:** `180 h` (verantwortlicher Schüler) ([[10-Raw/DA1.md#Seite 1|Q1]]).
- **Kandidaten:** **Rojat Camgöz** *(verantwortlich)* und **Enes Bardakçi** ([[10-Raw/DA1.md#Seite 2|Q1]]).
- **Betreuung & Freigaben:** Hauptverantwortlicher Betreuer **Martin Huber** (*Akzeptiert*), Abteilungsvorstand **Andreas Reimair** (*Akzeptiert*), Direktion **Helmut Stecher** (*Akzeptiert*); Anhang `ABA_Rechtliche_Erklärung1.pdf` ([[10-Raw/DA1.md#Seite 2|Q1]], [[10-Raw/DA1.md#Seite 5|Q1]]).

### Genehmigungsverlauf
- `28.09.2026`: Thema angelegt durch Martin Huber; Andrea Reiter initial als Betreuerin hinzugefügt ([[10-Raw/DA1.md#Seite 4|Q1]]).
- `12.10.2026`: Andrea Reiter als Betreuerin entfernt ([[10-Raw/DA1.md#Seite 5|Q1]]).
- `13.–14.10.2026`: Ersteinreichung; akzeptiert durch Martin Huber und Andreas Reimair ([[10-Raw/DA1.md#Seite 5|Q1]]).
- `15.10.2026`: Zurückgewiesen von Direktion Helmut Stecher wegen Platzhaltertext (`a, abc`) in der rechtlichen Erklärung sowie Abgabetermin in den Osterferien (Korrekturvorgabe: `02.04.2027`) ([[10-Raw/DA1.md#Seite 5|Q1]]).
- `20.–21.10.2026`: Korrigierte Wiedereinreichung; final akzeptiert durch Martin Huber (`20.10.`), Andreas Reimair (`21.10.`) und Helmut Stecher (`21.10.`) ([[10-Raw/DA1.md#Seite 5|Q1]]).

---

## 2. Ausgangslage & Gesamtzielsetzung

- **Ausgangslage:** Beim selbstständigen Lernen fehlt vielen Schülerinnen und Schülern eine individuelle, auf Lerntyp und Lerntempo abgestimmte Unterstützung auf Basis eigener Lernunterlagen; daraus entstand die Idee der KI-gestützten Lernplattform *„Feynman“* ([[10-Raw/DA1.md#Seite 2|Q1]]).
- **Zielsetzung:** Entwicklung einer funktionsfähigen KI-Lernplattform mit intuitiver UI (PDF-Anbindung, Kalender, Pausensperre), einem Backend-KI-Agenten zur adaptiven Steuerung nach Bloom'scher Taxonomie und individuellem Lerntyp sowie durchgängiger Dokumentation aller Entwicklungsschritte und Fehler in einem Entwickler-Logbuch ([[10-Raw/DA1.md#Seite 3|Q1]]).

---

## 3. Individuelle Themenstellungen, Untersuchungsanliegen & Geplante Ergebnisse

### Rojat Camgöz *(Backend & KI-Logik — verantwortlich)*
- **Themenstellung:** Backend- & KI-Architektur einer Lernplattform mit LLM-Anbindung, Lerntyp-Erkennung, Anpassung nach der Bloom'schen Taxonomie, Pausenerkennung und Chat-Verwaltung ([[10-Raw/DA1.md#Seite 1|Q1]], [[10-Raw/DA1.md#Seite 2|Q1]]).
- **Untersuchungsanliegen:** Gestaltung einer Server- und Agentenarchitektur zur effizienten LLM-Einbindung und Strukturierung über Agenten-Memory zur Lerntyp-Erkennung; Steuerung der KI-Interaktionslogik entlang der Bloom'schen Taxonomie (*Verstehen* bis *Erschaffen*); Algorithmen zur dynamischen Niveauanpassung (*Schwierigkeitsgradregler*) und Pausenerkennung; systematisches Entwickler-Logbuch für Fehler- und Prozessabläufe zur laufenden Optimierung von Systemleistung und Antwortqualität ([[10-Raw/DA1.md#Seite 3|Q1]]).
- **Geplantes Ergebnis:** Voll funktionsfähiges Server-Backend inkl. Agenten-Architektur, LLM-Einbindung, Lerntyp-Erkennung, Bloom-Interaktionssteuerung, dynamischem Schwierigkeitsgradregler, Pausenerkennung sowie Datenbank-/Chat-Verwaltung und Entwickler-Logbuch ([[10-Raw/DA1.md#Seite 3|Q1]]).

### Enes Bardakçi *(Frontend & UI/UX)*
- **Themenstellung:** UI/UX-Frontend-Entwicklung einer Lernplattform mit PDF-Split-Screen, visueller Referenzierung, Kalender, Bildschirmsperre für Pausen, Lerntyp-Test und Landing Page ([[10-Raw/DA1.md#Seite 2|Q1]]).
- **Untersuchungsanliegen:** Konzeption einer benutzerfreundlichen, ergonomischen Oberfläche für strukturiertes, fokussiertes und interaktives Lernen; nahtloses Zusammenspiel aus interaktivem Kalender/Wochenplan, Split-Screen-PDF mit visueller Referenzierung von KI-Antworten und automatischer Bildschirmsperre zur Pausensteuerung; anschauliche Visualisierung der Bloom-Lernstufen und des Fortschritts; systematische Erfassung von Usability-Feedback und Layout-Bugs im Entwickler-Logbuch ([[10-Raw/DA1.md#Seite 3|Q1]]).
- **Geplantes Ergebnis:** Vollständig umgesetztes UI/UX-Frontend inkl. Login/Registrierung, Kalender/Wochenplan, Lerntyp-Erkennungstest, Split-Screen-PDF mit visueller Referenzierung, automatischer Bildschirmsperre für 5-Minuten-Lernpausen, Chatübersicht/Bloom-Visualisierung, repräsentativer Landing Page sowie dokumentiertem Entwickler-Logbuch über Entwicklungsverlauf, Usability-Tests, UI-Bugs und Optimierungen ([[10-Raw/DA1.md#Seite 4|Q1]]).

---

## 4. Verbindlicher Meilensteinplan laut Antrag

| Datum | Verantwortlich | Meilenstein laut Antrag | Quelle |
| :--- | :--- | :--- | :--- |
| `20.10.2026` | Rojat Camgöz | Festlegen des technischen Konzepts und der Architektur | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `20.10.2026` | Enes Bardakçi | Festlegung des technischen Konzepts und der Architektur | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `30.10.2026` | Rojat Camgöz | Backend Grundstruktur | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `08.11.2026` | Enes Bardakçi | Kalender und Wochenplan | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `15.11.2026` | Rojat Camgöz | LLM Auswahl und Agenten Memory | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `15.11.2026` | Enes Bardakçi | PDF-Integration mit geteilter Chat-Ansicht | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `29.11.2026` | Enes Bardakçi | Visuelle Referenzierung im PDF und Chatübersicht | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `29.11.2026` | Rojat Camgöz | Lerntyp Erkennung im Backend | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `08.12.2026` | Rojat Camgöz | Schwierigkeitsregler und Pausenerkennung | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `20.12.2026` | Enes Bardakçi | Pausensperre und Landing Page | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `07.02.2027` | Rojat Camgöz | Releases für macOS und Windows *(Antrag: „Realeses für macOs“)* | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `15.03.2027` | Beide | Systemtest, Endabgabe der Diplomarbeit und Präsentationsvorbereitung | [[10-Raw/DA1.md#Seite 4|Q1]] |
| `02.04.2027` | Beide | Verordneter, spätester Abgabetermin | [[10-Raw/DA1.md#Seite 1|Q1]] |
