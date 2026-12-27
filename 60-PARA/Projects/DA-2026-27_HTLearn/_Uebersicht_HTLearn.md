---
type: project
status: active
deadline: 2027-03-26
tags:
  - informatik/ki
  - informatik/softwarearchitektur
  - geisteswissenschaften/bildung/digitalisierung
  - meta/project
  - u/diplomarbeit
summary: Interne Betreuungs- und Steuerungsakte für die HTL-Diplomarbeit HTLearn (5BHWII, WII, Abgabe 26.03.2027).
Rel_AI: 1
Rel_User:
links:
  related:
    - "[[RAG vs. LLM-Wiki]]"
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[60-PARA/Areas/Vault-Ausbau/Vault-Ausbau]]"
created: 2026-12-09 12:52:00
updated: 2026-12-09 15:00:00
---

# Diplomarbeit HTLearn — Interne Betreuungs- & Steuerungsakte

> [!CAUTION] Vertrauliche interne Betreuungsakte (Vault-only)
> Diese Datei sowie alle Unterordner (`Berichte/`, `Protokolle/`) dienen ausschließlich der internen Betreuungssteuerung im Vault `LLMWiki_V4`. Interne Bewertungen, offene Forderungen, Fristprüfungen und Diskussionsnotizen dürfen niemals ungeprüft nach außen oder an Schülergruppen weitergeleitet werden.

---

## 1. Stammdaten

| Merkmal | Wert |
| :--- | :--- |
| **Thema** | HTLearn |
| **Projektordner** | `60-PARA/Projects/DA-2026-27_HTLearn/` |
| **Klasse / Abteilung** | `5BHWII` · Abteilung `WII` (`Schuljahr 2026/27`) |
| **Antragsgenehmigung** | **Akzeptiert am `09.10.2026`** (Martin Huber, Andrea Reiter, AV Andreas Reimair, Direktion Helmut Stecher) — siehe [[60-PARA/Projects/DA-2026-27_HTLearn/Berichte/2026-10-09_Antrag_HTLearn|2026-10-09 Antrag HTLearn]] |
| **Verordneter spätester Abgabetermin** | `26.03.2027` |
| **Arbeitsumfang** | `180 h / Person` (540 h gesamt) |
| **Hauptbetreuung** | Martin Huber |
| **Mitbetreuung** | Andrea Reiter |

---

## 2. Beteiligte, Teilthemen & Wirtschaftsanteile

| Name | Rolle | Technisches Teilthema | Wirtschaftlicher Teil |
| :--- | :--- | :--- | :--- |
| **Raphael Grafenstätter** | **Verantwortlich** (Projektleitung) | KI-gestützte Aufbereitung von Unterrichtsmaterialien & Lehrplänen (inkl. Bildern/handschriftlichen Notizen) in eine vernetzte Wissensbasis ([[LLM-Wiki (Karpathy-Architektur)]] vs. [[RAG vs. LLM-Wiki]]) als Grundlage für Lernaufgaben | Produktnutzen & USP (vs. Anki, Quizlet, Chatbots) |
| **Lukas Eberhardt** | Teammitglied | Modulare Web-App-Architektur (`Vue.js` / `Python`) mit Plugin-Schnittstelle für Lernmodule, austauschbare KI-Anbindung, KI-Coach, Benutzerverwaltung & Lernstandverfolgung/Ränge | Marktanalyse & Kostenmodell (Betrieb/Vertrieb) |
| **Florian Kainz** | Teammitglied | Interaktive Lernmodule (sokratischer Dialog, Karteikarten) entlang Bloom'scher Taxonomie (*Erinnern, Verstehen, Anwenden*) & Prüfungsmuster (alte Tests); Oberfläche, Lernstandanzeige & Usability | Marketingkonzept & Zielgruppenprofil (Schulen) |

---

## 3. Meilenstein-, Forderungs- & Ausrichtungstabelle

| Termin | Verantwortlich | Meilenstein / Liefergegenstand (laut Antrag) | Status | Ist-Stand | Offene Forderungen an die Schüler | Diskussionspunkte zur Ausrichtung |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `07.09.2026` | Raphael Grafenstätter | Strukturierung des Backend, Research RAG, Schreiben einzelner Funktionalitäten | Klärung offen (Nachweis prüfen) | Noch kein Arbeitsbericht in `Berichte/` erfasst | RAG-vs.-Wiki-Evaluationsnotizen und erste Konvertierungs-Pipeline (inkl. Bilder/Handschrift) nachweisen | Klare Abgrenzung Backend-Anteil (`Grafenstätter` vs. `Eberhardt`) |
| `07.09.2026` | Lukas Eberhardt | Implementierung der UI-Komponenten zur Visualisierung der Funktionalitäten | Klärung offen (Nachweis prüfen) | Noch kein Nachweis erfasst | Git-Commit-/UI-Stand der Basis-Komponenten (`Vue.js`) einfordern | Schnittstellen-Vertrag zur Plugin-Lernmodul-Architektur |
| `07.09.2026` | Florian Kainz | Research zu KI-Modellen (Gemini, Claude) und Lernstrategien sowie Obsidian-Vaults | Klärung offen (Nachweis prüfen) | Noch kein Nachweis erfasst | Research-Ergebnisse (Gemini/Claude-Vergleich, Obsidian-Vault-Analyse, Lernstrategien) einfordern | Übertragbarkeit von Obsidian-Wiki-Mustern auf HTLearn-Lernmodule |
| `30.11.2026` | Florian Kainz | Erweiterung der Lernstrategien und Vernetzung mit Backend und UI | Klärung offen (Stichtag `30.11.` verstrichen) | Kein Zwischenbericht erfasst | Nachweis der funktionierenden Anbindung von sokratischem Dialog & Karteikarten an Backend/UI | Einbindung realer alter HTL-Tests / Prüfungsmuster |
| `30.11.2026` | Raphael Grafenstätter | Erweiterung der Funktionalitäten und Berücksichtigung der Nutzeranforderungen | Klärung offen (Stichtag `30.11.` verstrichen) | Kein Zwischenbericht erfasst | Nachweis zur Material-Aufbereitung (Lehrplan + Skripten) und dokumentierte Nutzeranforderungen | Qualitätskriterien gegen Halluzinationen bei Unterrichtsmaterial |
| `30.11.2026` | Lukas Eberhardt | Erweiterung der UI-Funktionen mit ansprechendem Design und Usability-Tests durchführen | Klärung offen (Stichtag `30.11.` verstrichen) | Kein Zwischenbericht erfasst | Dokumentierte **Usability-Test-Protokolle** + aktuellen UI-/Rang-Stand einfordern | Aussagekraft der Usability-Tests (Stichprobe, konkrete Ableitungen) |
| `23.12.2026` | Kainz / Grafenstätter / Eberhardt | Abschluss der Wirtschaftsteile (Marketing/Zielgruppe, Nutzen/USP, Marktanalyse/Kostenmodell) | Offen (Frist bevorstehend) | In Umsetzung | Alle drei ausgearbeiteten Wirtschaftsteile rechtzeitig vor Weihnachten zur Abstimmung mit Mitbetreuung Andrea Reiter einfordern | Konsistenz zwischen API-Kostenmodell (`Eberhardt`), USP (`Grafenstätter`) und Schul-Marketing (`Kainz`) |
| `23.12.2026` | Alle | Fertigstellung des Prototyps | Offen (Frist bevorstehend) | In Umsetzung | End-to-End-Live-Demo (Material-Ingest → Lernmodul → Lernstand/Ränge) samt Stundennachweisen bis `23.12.2026` | Realistische Abgrenzung MVP-Prototyp vs. Nachbesserung im Jänner/Februar |
| `19.03.2027` | Alle | Fertigstellung der schriftlichen Arbeit | Geplant | – | Vollständige Review-Fassung inkl. Eigenleistungsabgrenzung und Quellenverzeichnis | Einheitliche Terminologie zwischen Technik- und Wirtschaftsteil |
| `26.03.2027` | Alle | Abgabe der schriftlichen Arbeit und Ausarbeitung der Präsentation | Geplant (Fixtermin) | – | Verbindliche Endabgabe & ausfallsichere Live-Demo | Präsentations-Dramaturgie (System-Demo + wirtschaftliche Einordnung) |

---

## 4. Offene Aufgaben & Betreuungs-Impulse

![[99-System/Views/Tasks.base#HTLearn]]

- *(Stand `2026-12-09` nach Einarbeitung `DA2.pdf`)* Die 6 Meilensteine vom `07.09.2026` und `30.11.2026` liegen vor dem heutigen Datum; bis zum **Prototyp- und Wirtschaftsteil-Stichtag `23.12.2026`** bleiben nur noch 2 Wochen. Umgehend Statusberichte, Usability-Test-Nachweise (`Eberhardt`), Backend-UI-Integration (`Kainz`) und RAG-vs.-Wiki-Ergebnisse (`Grafenstätter`) einfordern sowie Wirtschaftsteile mit Andrea Reiter abstimmen (als `type: task`-Notizen in `60-PARA/Tasks/` erfasst).

---

## 5. Chronologisches Log (`Berichte/` & `Protokolle/`)

| Datum | Typ | Datei | Zusammenfassung |
| :--- | :--- | :--- | :--- |
| `2026-12-09` | Aktenanlage | `_Uebersicht_HTLearn.md` | Initiale Struktur (`Berichte/`, `Protokolle/`) und Meilensteinplan angelegt. |
| `2026-12-09` | Genehmigter Antrag | [[60-PARA/Projects/DA-2026-27_HTLearn/Berichte/2026-10-09_Antrag_HTLearn|2026-10-09_Antrag_HTLearn.md]] | Offiziellen ABA-Antrag (`10-Raw/DA2.pdf`, genehmigt `09.10.2026`) eingearbeitet; 12 personengenaue Meilensteine übernommen. |
