---
type: project
status: active
deadline: 2027-04-02
tags:
  - informatik/ki/agenten
  - informatik/softwarearchitektur
  - geisteswissenschaften/bildung/digitalisierung
  - meta/project
  - u/diplomarbeit
summary: Interne Betreuungs- und Steuerungsakte für die HTL-Diplomarbeit Feynman - KI-Agent für personalisiertes Lernen (5BHWII, WII, Abgabe 02.04.2027).
Rel_AI: 1
Rel_User:
links:
  related:
    - "[[60-PARA/Areas/Vault-Ausbau/Vault-Ausbau]]"
created: 2026-12-09 12:52:00
updated: 2026-12-09 15:00:00
---

# Diplomarbeit Feynman — Interne Betreuungs- & Steuerungsakte

> [!CAUTION] Vertrauliche interne Betreuungsakte (Vault-only)
> Diese Datei sowie alle Unterordner (`Berichte/`, `Protokolle/`) dienen ausschließlich der internen Betreuungssteuerung im Vault `LLMWiki_V4`. Interne Bewertungen, offene Forderungen, Fristprüfungen und Diskussionsnotizen dürfen niemals ungeprüft nach außen oder an Schülergruppen weitergeleitet werden.

---

## 1. Stammdaten

| Merkmal | Wert |
| :--- | :--- |
| **Thema** | Feynman - KI-Agent für personalisiertes Lernen |
| **Projektordner** | `60-PARA/Projects/DA-2026-27_Feynman/` |
| **Klasse / Abteilung** | `5BHWII` · Abteilung `WII` (`Schuljahr 2026/27`) |
| **Antragsgenehmigung** | **Akzeptiert am `21.10.2026`** (Martin Huber, AV Andreas Reimair, Direktion Helmut Stecher; nach Rückweisung am `15.10.2026`) — siehe [[60-PARA/Projects/DA-2026-27_Feynman/Berichte/2026-10-21_Antrag_Feynman|2026-10-21 Antrag Feynman]] |
| **Verordneter spätester Abgabetermin** | `02.04.2027` |
| **Arbeitsumfang** | `180 h / Person` (360 h gesamt) |
| **Hauptbetreuung** | Martin Huber *(Andrea Reiter am `12.10.2026` aus Betreuung entfernt)* |

---

## 2. Beteiligte & Teilthemen

| Name | Rolle | Technisches & dokumentarisches Teilthema |
| :--- | :--- | :--- |
| **Rojat Camgöz** | **Verantwortlich** (Projektleitung) | Backend- & KI-Architektur, LLM-Anbindung, Agenten-Memory, Lerntyp-Erkennung, Steuerung nach Bloom'scher Taxonomie (*Verstehen* bis *Erschaffen*), Schwierigkeitsgradregler, Pausenerkennung, Chat-Verwaltung/Datenbank & Entwickler-Logbuch |
| **Enes Bardakçi** | Teammitglied | UI/UX-Frontend, Login/Registrierung, Kalender/Wochenplan, Lerntyp-Test, Split-Screen-PDF mit visueller Referenzierung, Bildschirmsperre für 5-Minuten-Pausen, Chatübersicht/Bloom-Visualisierung, Landing Page & Entwickler-Logbuch |

---

## 3. Meilenstein-, Forderungs- & Ausrichtungstabelle

| Termin | Verantwortlich | Meilenstein / Liefergegenstand (laut Antrag) | Status | Ist-Stand | Offene Forderungen an die Schüler | Diskussionspunkte zur Ausrichtung |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `20.10.2026` | Camgöz & Bardakçi | Festlegung des technischen Konzepts und der Architektur | Klärung offen (Nachweis prüfen) | Antrag genehmigt (`21.10.2026`); noch kein technischer Nachweis eingespielt | Architekturdiagramm, API-Kontrakt & erste Logbuch-Einträge einfordern | Abgrenzung Backend vs. Frontend und Datenschutz bei Schülerdaten |
| `30.10.2026` | Rojat Camgöz | Backend Grundstruktur | Klärung offen (Nachweis prüfen) | Noch kein Bericht/Code-Stand erfasst | Repo-Stand, Datenbankschema (Chat-Verwaltung) & Endpunkt-Übersicht einfordern | Trennung von Agenten-Memory und Lerntyp-Metadaten |
| `08.11.2026` | Enes Bardakçi | Kalender und Wochenplan | Klärung offen (Nachweis prüfen) | Noch kein Nachweis erfasst | Live-Demo Kalender/Wochenplan inkl. Login/Registrierung einfordern | Verknüpfung des Wochenplans mit Lernzielen / Fälligkeiten |
| `15.11.2026` | Rojat Camgöz | LLM Auswahl und Agenten Memory | Klärung offen (Nachweis prüfen) | Noch kein Nachweis erfasst | Kriterienkatalog zur LLM-Auswahl + Nachweis funktionierender Memory-Persistenz | Token-/API-Kostenkontrolle und Fehler-Fallback bei LLM-Ausfall |
| `15.11.2026` | Enes Bardakçi | PDF-Integration mit geteilter Chat-Ansicht | Klärung offen (Nachweis prüfen) | Noch kein Nachweis erfasst | Funktionierende Split-Screen-Demo mit realen Schul-PDFs einfordern | Performance bei großen/gescannten PDF-Skripten |
| `29.11.2026` | Enes Bardakçi | Visuelle Referenzierung im PDF und Chatübersicht | Klärung offen (Nachweis prüfen) | Noch kein Nachweis erfasst | Nachweis der visuellen Hervorhebung von KI-Antwortstellen im PDF & Chatübersicht | Zuverlässigkeit der Seiten-/Abschnitts-Referenzierung (Halluzinationsschutz) |
| `29.11.2026` | Rojat Camgöz | Lerntyp Erkennung im Backend | Klärung offen (Nachweis prüfen) | Noch kein Nachweis erfasst | Abgleich Lerntyp-Test (`Bardakçi`) mit Backend-Erkennung (`Camgöz`) & Bloom-Steuerung | Wissenschaftliche Fundierung (adaptives Feedback statt starrer Lerntyp-Mythen) |
| `08.12.2026` | Rojat Camgöz | Schwierigkeitsregler und Pausenerkennung | Klärung offen (Stichtag `08.12.` verstrichen) | Kein Bericht zum Stichtag `08.12.2026` eingegangen | Umgehend Statusmeldung + Demo von Schwierigkeitsregler, Pausenerkennung & Entwickler-Logbuch einfordern | Wie greifen Bloom-Stufe und Schwierigkeitsregler widerspruchsfrei ineinander? |
| `20.12.2026` | Enes Bardakçi | Pausensperre und Landing Page | Offen (Frist bevorstehend) | In Vorbereitung | Demo der 5-Min.-Bildschirmsperre + Landing Page sowie aktuelles Entwickler-Logbuch bis `20.12.2026` | Usability-/Akzeptanzrisiko einer harten Bildschirmsperre im Lernfluss |
| `07.02.2027` | Rojat Camgöz | Releases für macOS und Windows | Geplant | – | Installierbare Builds für macOS und Windows inkl. Installations- & Konfigurationsanleitung | Abhängigkeits- & API-Key-Handling in verteilten Desktop-Builds |
| `15.03.2027` | Beide | Systemtest, Endabgabe der Diplomarbeit und Präsentationsvorbereitung | Geplant | – | Vollständiges Testprotokoll, Endfassung Diplomarbeit, finale Logbücher & Probelauf | Puffer bis zum gesetzlichen Endtermin für Feinschliff nutzen |
| `02.04.2027` | Beide | Verordneter, spätester Abgabetermin | Geplant (Fixtermin) | – | Verbindliche Schlussabgabe gemäß Schulvorgabe | – |

---

## 4. Offene Aufgaben & Betreuungs-Impulse

![[99-System/Views/Tasks.base#Feynman]]

- *(Stand `2026-12-09` nach Einarbeitung `DA1.pdf`)* 9 von 12 Teil-Meilensteinen lagen zeitlich bis `08.12.2026`. Vor dem nächsten Stichtag `20.12.2026` (Pausensperre & Landing Page) dringend einen konsolidierten Zwischenbericht samt Live-Demo, Git-Stand und beiden Entwickler-Logbüchern (`Camgöz` & `Bardakçi`) einfordern (als `type: task`-Notizen in `60-PARA/Tasks/` erfasst).

---

## 5. Chronologisches Log (`Berichte/` & `Protokolle/`)

| Datum | Typ | Datei | Zusammenfassung |
| :--- | :--- | :--- | :--- |
| `2026-12-09` | Aktenanlage | `_Uebersicht_Feynman.md` | Initiale Struktur (`Berichte/`, `Protokolle/`) und Meilensteinplan angelegt. |
| `2026-12-09` | Genehmigter Antrag | [[60-PARA/Projects/DA-2026-27_Feynman/Berichte/2026-10-21_Antrag_Feynman|2026-10-21_Antrag_Feynman.md]] | Offiziellen ABA-Antrag (`10-Raw/DA1.pdf`, genehmigt `21.10.2026`) eingearbeitet; 12 personengenaue Meilensteine übernommen. |
