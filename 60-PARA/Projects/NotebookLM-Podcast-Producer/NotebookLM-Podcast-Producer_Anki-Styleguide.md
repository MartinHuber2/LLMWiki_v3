---
type: project-doc
project: notebooklm-podcast-producer
doc_role: styleguide
status: auto
created: 2026-12-26 11:45:00
updated: 2026-12-27 19:00:00
tags:
  - meta/reference
  - informatik/wissensmanagement
  - informatik/ki
  - u/notebooklm-podcast-producer
links:
  related:
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur]]"
    - "[[99-System/Config/KI-Anweisungen]]"
---

# Anki-Styleguide: Spaced-Repetition-Fragen aus Podcast-Skripts

> **Zweck:** Editierbarer didaktischer Leitfaden für die automatische Erzeugung von **Anki-Lernkarten** (`D:\NotebookLM-Podcast-Producer\learning_materials.py`).
> **Aktivierung & Überschreibung:** Global eingebunden über `anki_instructions_file` in `config.json`. Buchspezifische Vorgaben im Abschnitt `[ANKI-ANWEISUNGEN]` der jeweiligen `Zusatzanweisungen.txt` haben **immer Vorrang** vor diesen Standardregeln.
> **Zugehörige Projektakten:** KI-Steuerung: [[60-PARA/Projects/NotebookLM-Podcast-Producer|NotebookLM-Podcast-Producer.md]] · Benutzeranleitung: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung|Benutzeranleitung]] · Architektur: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur|Architekturerklärung]]

---

## 1. Didaktisches Leitprinzip (Bloom-Taxonomie)

Die Lernkarten prüfen primär **Verständnis und Vernetzung**, nicht stumpfes Auswendiglernen isolierter Details:

1. **Primär Bloom-Stufe 2 – Verstehen (mind. 70 % aller Karten einer Folge):**
   - Frage gezielt nach **kausalen Zusammenhängen**, **Mechanismen**, **Ursache-Wirkungs-Ketten**, **Vergleichen**, **Abgrenzungen** und dem **Gesamtverständnis**.
   - Bevorzugte Frageformen:
     - *„Warum führte X zu Y?“*
     - *„Welcher Mechanismus verbindet A und B?“*
     - *„Worin unterscheidet sich X grundlegend von Y?“*
     - *„Welche Folge hatte die Entwicklung Z für …?“*
     - *„Wie lässt sich Phänomen P aus den zugrundeliegenden Bedingungen erklären?“*
2. **Bloom-Stufe 1 – Wissen/Fakten (maximal 30 %):**
   - Nur für **unverzichtbare Basisfakten, Kernbegriffe oder Prinzipien**, ohne die das Gesamtverständnis der Folge zusammenbricht.
   - Keine Trivia, keine Nebennamen, keine reinen Aufzählungen ohne Erklärungsfunktion.
3. **Sonderregel Jahreszahlen & Zeitangaben:**
   - Jahreszahlen bzw. exakte Datierungen werden **nur für die allerwichtigsten historischen oder erdgeschichtlichen Schlüsselereignisse** einer Folge abgefragt.
   - Richtwert: **maximal 1 bis 2 Jahreszahl-Karten pro Folge** (nur Zäsuren, Epochen-Schwellen oder Wendepunkte).
   - Alle anderen Datierungen dürfen als Orientierungskontext in Antworten vorkommen, aber nicht als eigenständige Abfrage-Karte.

---

## 2. Zweistufige Kennzeichnung über Unterdecks, Lerntypen & Tags

Alle Karten eines Buches liegen unterhalb des Buch-Hauptstapels **`NotebookLM::<PRÄFIX>`**, sauber aufgeteilt in **ein Episoden-Unterdeck je Podcast-Folge** und (bei klassifizierten Folgen) in **zwei feste Lerntyp-Unterstapel**:

- `NotebookLM::<PRÄFIX>::<SS-FF> <Folgentitel>::Begriffe_Fakten` *(Typ A)*
- `NotebookLM::<PRÄFIX>::<SS-FF> <Folgentitel>::Konzepte` *(Typ B)*
- Doppelpunkte im Folgentitel werden automatisch durch ` – ` ersetzt, damit keine versehentlichen Extra-Ebenen entstehen.
- **Strikte Klassifikationsregel (KI-Output, Pflichtfeld `card_type`):**
  - **`begriffe_fakten` (Typ A):** Vokabeln, Fachbegriffe, Namen, Jahreszahlen, Daten, Formeln/Notation – alles, was sich nicht logisch wie ein Konzept herleiten lässt.
  - **`konzepte` (Typ B):** logisch vernetzte Zusammenhänge, Mechanismen, Ursache-Wirkung-Ketten.

### Presets & FSRS-Lernschemata (über `config.json` anpassbar)

| Preset | Ziel-Unterstapel | Learning Steps | Relearning Steps | FSRS Desired Retention | Leech Threshold |
|---|---|---|---|---|---|
| **`Preset_Begriffe_Fakten`** | `*::Begriffe_Fakten` | `30s 2m 5m 10m` | `1m 5m 10m` | `0.91` (`0.90–0.93`) | `7` (`tag_only`) |
| **`Preset_Konzepte`** | `*::Konzepte` | `1h` | `1h` | `0.87` (`0.85–0.88`) | `5` (`tag_only`) |

> **Technischer Hinweis zu `Preset_Konzepte`:** `1h` steuert die Kurzzeit-Wiederholung bei „Nochmal“. Bei aktiviertem FSRS lassen sich `1d / 3d / 5d` (Hard/Good/Easy) nicht als starre Festwerte pro Rating erzwingen — FSRS nähert sie über `desiredRetention` (~`0.87`, separat optimierbar) dynamisch an.

### Dual-Import-Logik (AnkiConnect + parallele `.apkg`)

1. **Primärpfad (AnkiConnect `http://127.0.0.1:8765`, v6):** Prüft vorab, ob Anki Desktop läuft, startet `anki.exe` bei Bedarf automatisch (`anki_auto_launch: true`), legt/aktualisiert `Preset_Begriffe_Fakten` und `Preset_Konzepte`, sortiert Karten verlustfrei in die Ziel-Unterstapel (`changeDeck` + `addTags`, Add-Only) und löst danach `sync` zu AnkiWeb aus (`anki_connect_auto_sync: true`). Full-Sync-/One-Way-Konflikte werden sauber abgefangen und **niemals blind überschrieben**.
2. **Parallelpfad (`.apkg`):** Wird in jedem Lauf unabhängig von AnkiConnect erzeugt (`<Buch>/Anki/<PRÄFIX>_Anki.apkg`), inkl. Setup-/Check-Hinweis für die einmalige Preset-Zuordnung im Desktop-Client.

Die inhaltliche Stufung zwischen Überblick und Vertiefung sowie der Lerntyp werden zusätzlich als **hierarchische Tags** abgelegt:

- `level::ueberblick` (**Standard: 10 Karten pro Folge**, konfigurierbar über `anki_core_questions`):
  - Die **10 wichtigsten Kernfragen**, die das gesamte Folgenverständnis tragen. Wer diese 10 Karten sicher beherrscht, hat den roten Faden und die zentralen Mechanismen der Folge verstanden.
- `level::detail` (**Standard: 10 Karten pro Folge**, konfigurierbar über `anki_detail_questions`):
  - Vertiefende Fragen zu spezifischen Mechanismen, Fallbeispielen, strittigen Hypothesen, Gegenargumenten und feineren Unterscheidungen.
- **Zusätzliche Pflicht-Tags:**
  - `buch::<prefix-slug>` (z. B. `buch::ursprungleben`)
  - `folge::<SS-FF>` (z. B. `folge::01-02`)
  - `lerntyp::begriffe_fakten` oder `lerntyp::konzepte`
  - `bloom::l2` oder `bloom::l1`
  - `thema::<lower-kebab-case>` (kurzes Themen-Etikett für späteres Clustering)
  - optional `typ::jahreszahl` (wenn es sich um eine Schlüssel-Datierungsfrage handelt)

---

## 3. Qualitätsregeln für Frage & Antwort

1. **Atomarität:** Eine Karte prüft genau **einen klaren Gedanken** bzw. einen engen Zusammenhang. Keine Doppelfragen aus völlig getrennten Themen.
2. **Präzise, lernbare Antworten:** Maximal **1–3 klare Sätze** oder **2–4 knappe Stichpunkte**. Keine Textwände.
3. **Selbstständig verständlich:** Jede Frage muss ohne Hören der Podcast-Folge eindeutig beantwortbar sein (Ort/Epoche/Kontext direkt in die Frage einbauen, wo nötig).
4. **Striktes Quellen-Erwähnungsverbot:** Niemals *„laut Buch“*, *„im Skript“*, *„die Sprecher sagen“*, *„in dieser Podcast-Folge“* verwenden. Immer direkt über den Fachgegenstand fragen.
5. **Präzise Fachsprache:** Fachbegriffe korrekt verwenden und in der Antwort bei Bedarf knapp verankern.
6. **Abgleich von Vorder- und Rückseite:** Die Antwort darf die Frage nicht wörtlich wiederholen, und die Frage darf die Antwort nicht bereits vorwegnehmen.

---

## 4. Buchspezifische Anpassungen

In jeder `Zusatzanweisungen.txt` gibt es den Abschnitt `[ANKI-ANWEISUNGEN]`. Regeln, die dort eingetragen werden (z. B. *„Fokus auf ökonomische Zusammenhänge“*, *„keine Jahreszahlen“* oder *„12 Überblicksfragen“*), ergänzen oder überschreiben diesen Styleguide ausschließlich für die Anki-Generierung des jeweiligen Buches — ohne die Podcast- oder Comic-Erzeugung zu beeinflussen.
