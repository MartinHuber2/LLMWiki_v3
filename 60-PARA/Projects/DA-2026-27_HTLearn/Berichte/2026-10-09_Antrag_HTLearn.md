---
type: project
status: auto
tags:
  - informatik/ki
  - informatik/softwarearchitektur
  - geisteswissenschaften/bildung/digitalisierung
  - meta/project
  - u/diplomarbeit
summary: Genehmigter offizieller ABA-Diplomarbeit-Antrag für HTLearn (Raphael Grafenstätter, Lukas Eberhardt, Florian Kainz, 5BHWII, genehmigt 09.10.2026, Abgabe 26.03.2027).
Rel_AI: 2
Rel_User:
links:
  derived_from:
    - "[[10-Raw/DA2.md]]"
  related:
    - "[[60-PARA/Projects/DA-2026-27_HTLearn/_Uebersicht_HTLearn]]"
    - "[[RAG vs. LLM-Wiki]]"
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
created: 2026-12-09 13:45:00
updated: 2026-12-09 13:45:00
---

# Genehmigter Diplomarbeit-Antrag — HTLearn (`09.10.2026`)

> **Quelle:** Offizielle ABA-Portal-Detailansicht ([[10-Raw/DA2.md#Seite 1|Q1]], `10-Raw/DA2.pdf`, 5 Seiten). Interne Ablage zu [[60-PARA/Projects/DA-2026-27_HTLearn/_Uebersicht_HTLearn|DA HTLearn]].

---

## 1. Stammdaten & Genehmigungsstatus

- **Thema:** *HTLearn* (Diplomarbeit, Schuljahr `2026/27`, Klasse `5BHWII`, Abteilung `WII`) ([[10-Raw/DA2.md#Seite 1|Q1]], [[10-Raw/DA2.md#Seite 3|Q1]]).
- **Verordneter spätester Abgabetermin:** `26.03.2027` · **Aufwand:** `180 h` (verantwortlicher Schüler) ([[10-Raw/DA2.md#Seite 1|Q1]]).
- **Kandidaten:** **Raphael Grafenstätter** *(verantwortlich)*, **Lukas Eberhardt**, **Florian Kainz** ([[10-Raw/DA2.md#Seite 2|Q1]]).
- **Betreuung & Freigaben:** Hauptverantwortlicher Betreuer **Martin Huber** (*Akzeptiert*), Mitbetreuerin **Andrea Reiter** (*Akzeptiert*), Abteilungsvorstand **Andreas Reimair** (*Akzeptiert*), Direktion **Helmut Stecher** (*Akzeptiert*); Anhang `ABA_Rechtliche_Erklärung.pdf` ([[10-Raw/DA2.md#Seite 2|Q1]], [[10-Raw/DA2.md#Seite 5|Q1]]).

### Genehmigungsverlauf
- `01.10.2026`: Thema *HTLearn* durch Martin Huber angelegt; Andrea Reiter als Betreuerin hinzugefügt ([[10-Raw/DA2.md#Seite 5|Q1]]).
- `08.10.2026`: Thema eingereicht; akzeptiert von Andrea Reiter und Martin Huber ([[10-Raw/DA2.md#Seite 5|Q1]]).
- `09.10.2026`: Final akzeptiert durch Abteilungsvorstand Andreas Reimair und Direktion Helmut Stecher ([[10-Raw/DA2.md#Seite 5|Q1]]).

---

## 2. Ausgangslage & Gesamtzielsetzung

- **Ausgangslage:** Schülerinnen und Schüler nutzen KI-Tools wie ChatGPT punktuell und unsystematisch; es fehlt eine Lösung, die Lehrplan, eigene Unterrichtsunterlagen und Anforderungen der Lehrpersonen verknüpft, Wissenslücken erkennt und über mehrere Ausbildungsjahre begleitet ([[10-Raw/DA2.md#Seite 3|Q1]]).
- **Zielsetzung:** Entwicklung der Web-App **HTLearn** als KI-Lerncoach für HTL-Schülerinnen und -Schüler auf Basis von Lehrplan und Unterrichtsunterlagen als Prototyp mit konkreten Lernmethoden und individueller Anpassung ([[10-Raw/DA2.md#Seite 3|Q1]]).

---

## 3. Individuelle Themenstellungen, Untersuchungsanliegen & Geplante Ergebnisse

### Raphael Grafenstätter *(Wissensbasis & Produktnutzen — verantwortlich)*
- **Themenstellung:** KI-gestützte Aufbereitung von Unterrichtsmaterialien und Lehrplänen zu einer vernetzten Wissensbasis als Grundlage für Lernaufgaben; *Wirtschaftlicher Teil:* Produktnutzen und USP ([[10-Raw/DA2.md#Seite 1|Q1]], [[10-Raw/DA2.md#Seite 2|Q1]]).
- **Untersuchungsanliegen:** Aufbereitung unstrukturierter Unterrichtsmaterialien (Skripten, Mitschriften, Lehrpläne, Bilder, handschriftliche Notizen) in gegliedertes, verknüpftes Markdown; direkter Methodenvergleich zwischen Retrieval-Augmented Generation ([[RAG vs. LLM-Wiki|RAG]]) und einem vernetzten [[LLM-Wiki (Karpathy-Architektur)|Markdown-Wiki]]; wirtschaftliche Analyse von Grund- und Zusatznutzen sowie USP gegenüber Anki, Quizlet und allgemeinen Chatbots ([[10-Raw/DA2.md#Seite 3|Q1]]).
- **Geplantes Ergebnis:** Funktionsfähiger Ablauf zur Überführung von Unterrichtsmaterialien und Lehrplan in eine vernetzte Markdown-Wissensbasis mit KI-Coach-Zugriff sowie Analyse von Produktnutzen und USP ([[10-Raw/DA2.md#Seite 4|Q1]]).

### Lukas Eberhardt *(Web-App-Architektur & Marktanalyse/Kostenmodell)*
- **Themenstellung:** Konzeption einer modularen Web-App-Architektur (`Vue.js`/`Python`) mit Plugin-Schnittstelle für Lernmodule und langfristiger Lernstandverfolgung; *Wirtschaftlicher Teil:* Marktanalyse und Kostenmodell ([[10-Raw/DA2.md#Seite 2|Q1]]).
- **Untersuchungsanliegen:** Web-App-Architektur zur Abbildung von Fachlehrplänen, Lernmethoden und geräteübergreifender Speicherung; Plugin-Schnittstelle zwischen Grundsystem und Lernmodulen, Anbindung austauschbarer KI-Modelle, KI-Coach zur Ableitung von Stärken/Schwächen aus Lernsitzungen; Usability verständlicher Lernstanddarstellung (z. B. Ränge je Themenbereich); wirtschaftliche Marktanalyse und Kostenmodell für Betrieb und Vertrieb ([[10-Raw/DA2.md#Seite 3|Q1]]).
- **Geplantes Ergebnis:** Lauffähige Web-App (`Vue.js`-Oberfläche, `Python`-Backend) mit Lernmodul-Schnittstelle, austauschbarer KI-Anbindung, Benutzerverwaltung und langfristiger Lernstandspeicherung sowie Marktanalyse und Kostenmodell ([[10-Raw/DA2.md#Seite 4|Q1]]).

### Florian Kainz *(Interaktive Lernmodule & Marketing/Zielgruppe)*
- **Themenstellung:** Entwicklung interaktiver Lernmodule (z. B. sokratischer Dialog, Karteikarten) auf Basis der Bloom'schen Taxonomie und Usability der Oberfläche; *Wirtschaftlicher Teil:* Marketingkonzept und Zielgruppe ([[10-Raw/DA2.md#Seite 2|Q1]]).
- **Untersuchungsanliegen:** Untersuchung, welche digitalen Lernmethoden das Verständnis technischer Zusammenhänge auf den Bloom-Stufen *Erinnern, Verstehen und Anwenden* fördern und wie Prüfungsmuster von Lehrpersonen (z. B. aus alten Tests) in Methoden wie den sokratischen Dialog einfließen; wirtschaftliche Untersuchung zur Vermarktung und Zielgruppe an Schulen ([[10-Raw/DA2.md#Seite 3|Q1]]).
- **Geplantes Ergebnis:** Mehrere einsatzbereite Lernmodule (sokratischer Dialog, Karteikarten) mit Reaktion auf individuellen Prüfungsstoff, eine Oberfläche mit verständlicher Lernstandanzeige sowie Marketingkonzept mit Zielgruppenprofil ([[10-Raw/DA2.md#Seite 4|Q1]]).

---

## 4. Verbindlicher Meilensteinplan laut Antrag

| Datum | Verantwortlich | Meilenstein laut Antrag | Quelle |
| :--- | :--- | :--- | :--- |
| `07.09.2026` | Raphael Grafenstätter | Strukturierung des Backend, Research RAG, Schreiben einzelner Funktionalitäten | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `07.09.2026` | Lukas Eberhardt | Implementierung der UI-Komponenten zur Visualisierung der Funktionalitäten | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `07.09.2026` | Florian Kainz | Research zu KI-Modellen (Gemini, Claude) und Lernstrategien sowie Obsidian-Vaults | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `30.11.2026` | Florian Kainz | Erweiterung der Lernstrategien und Vernetzung mit Backend und UI | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `30.11.2026` | Raphael Grafenstätter | Erweiterung der Funktionalitäten und Berücksichtigung der Nutzeranforderungen | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `30.11.2026` | Lukas Eberhardt | Erweiterung der UI-Funktionen mit ansprechendem Design und Usability-Tests durchführen | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `23.12.2026` | Florian Kainz | Abschluss der Analyse von Marketingstrategien und Erstellung des Zielgruppenprofils | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `23.12.2026` | Raphael Grafenstätter | Finalisierung der Analyse von Grund- und Zusatznutzen sowie Fixierung eines USPs | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `23.12.2026` | Lukas Eberhardt | Abschluss der Marktanalyse und Erarbeitung eines vermarktbaren Kostenmodells | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `23.12.2026` | Alle | Fertigstellung des Prototyps | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `19.03.2027` | Alle | Fertigstellung der schriftlichen Arbeit | [[10-Raw/DA2.md#Seite 4|Q1]] |
| `26.03.2027` | Alle | Abgabe der schriftlichen Arbeit und Ausarbeitung der Präsentation | [[10-Raw/DA2.md#Seite 5|Q1]] |
