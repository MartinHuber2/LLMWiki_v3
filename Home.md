---
type: meta
tags:
  - meta
  - index
created: 2026-08-08 00:00:00
updated: 2026-12-19 19:00:00
---

# 🏠 LLMWiki_V4 — Cockpit

> Persönliches Wissens- und Lebenssystem — molekularer Zettelkasten + PARA + KI-Lerncoach

---

## 🎯 Aktive Projekte & Ausbau-Areas

- **[[60-PARA/Areas/Vault-Ausbau/Vault-Ausbau|Area: Vault-Ausbau]]** *(laufend)* — Architektur, Dual-Engine-Setup (Antigravity + Gemini), Strukturierung & Workflow-Optimierung (integriert *Zettelkasten Aufbau*)
- **[[60-PARA/Projects/Berge-3D|Projekt: Berge 3D]]** *(aktiv)* — Lokales 3D-Relief-Studio (`relief_studio`: DGM-Relief-STL, Lithophane-STL & 4-mm-Sperrholz-Lasercut-DXF)
- **[[60-PARA/Projects/NotebookLM-Podcast-Producer|Projekt: NotebookLM Podcast Producer]]** *(aktiv)* — Lokale Podcast-Produktionspipeline (NotebookLM-Skripte & parallele Audio-Overviews, Google-Drive-Sync, 02:00-Uhr-Nachtlauf) · [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung|Benutzeranleitung]] · [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur|Architektur]]
- *(In Vorbereitung)* **Chrome-Add-on & KI-Programmieren** (`60-PARA/Projects/Chrome-Addon.md`)

---

## 🎓 KI-Lerncoach — Fällige Themen & Einstieg

> Steuerungsdatei: [[99-System/Config/Lernprofil|Lernprofil.md]] · Startbar am **PC und Android-Tablet** direkt über Gemini.

| Thema / Wissensdomäne | Kernnotizen / MOCs | Bloom-Stufe | Empfohlene Methode | Status |
| :--- | :--- | :---: | :--- | :--- |
| **Alpine Geologie & Tektonik** | [[50-MOC/Alpentektonik und Geodynamik]], [[50-MOC/Ostalpiner Deckenstapel]] | 2 (Verstehen) | Sokratischer Dialog | Fällig |
| **Habsburger Macht- & Salzkammergut-Politik** | [[50-MOC/Kulturgeschichte Ausseerland]], [[20-Literature/Lernskript 1 Habsburger Machtpolitik in Salz und Stein]] | 2 (Verstehen) | Perspektivenwechsel / Rollenspiel | Fällig |
| **Ennstal: Kultur-, Natur- & Bergbaugeschichte** | [[20-Literature/Kultur- und Naturführer Ennstal (In Flussrichtung)]], [[40-Permanent/Schladminger Bergbrief]] | 1 (Erinnern) | Active Recall & Lückentext | Fällig |

**Schnellstart Lernsession (in Gemini aufrufen):**
- *"Starte eine Lernsession zu Alpine Geologie im Sokratischen Dialog."*
- *"Frage mich fällige Spaced-Repetition-Themen aus meinem Lernprofil ab."*

---

## ⚡ 3-Minuten-Wiedereinstieg (Die 3 wichtigsten Workflows)

### 1. Neue Quelle oder Video aufnehmen (PC & Tablet)
- **Am Tablet / unterwegs:** Link, Text oder Notiz an **Gemini** schicken → wird automatisch in `10-Raw/Waiting_For_Ingestion/` abgelegt.
- **Am PC:** Rohdatei (PDF, Markdown, Transkript) direkt in **`10-Raw/Waiting_For_Ingestion/`** speichern.
- **Verarbeitung in Antigravity:**
  > *"Führe `99-System/Skills/ZK-ingest.md` für alle neuen Dateien in `10-Raw/Waiting_For_Ingestion/` aus."*

### 2. Gezielt Lernen & Wiederholen (PC & Tablet)
- **In Gemini starten:** Thema aus der Tabelle oben wählen oder direkt `/wikitutor` nutzen.
- **Lernpfad im Vault nutzen:** Bei neuen Themen immer mit **`Rel_AI: 1`** (Überblick) starten, danach **`Rel_AI: 2`** (Zusammenhänge) und erst zuletzt **`3–5`** (Vertiefung & Details).
- **Fortschritt sichern:** Gemini aktualisiert [[99-System/Config/Lernprofil|Lernprofil.md]] nach der Session automatisch.

### 3. Projekt- oder Vault-Ausbau steuern
- **Areas & kleine Single-File-Projekte:** 1 Steuerungsdatei mit den 3 Sektionen *Ist-Stand*, *Aktive Arbeitsschritte (Scope-Lock)* und *Feature-Backlog*.
- **Softwareprojekte (Hybrid-3-Dateien-Standard):** `60-PARA/Projects/<Projekt>.md` (KI-Steuerung) + im Unterordner `<Projekt>_Benutzeranleitung.md` (Workflow & Parameter) und `<Projekt>_Architektur.md` (Mermaid-Diagramm, Skripte & Drive-Struktur). Details & Templates: [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]].

---

## 🗂️ Vault-Navigation

### Eingang & Rohquellen
- **`10-Raw/Waiting_For_Ingestion/`** — Warteschlange für unverarbeitete Quellen
- **`10-Raw/`** — Archiv verarbeiteter Rohquellen (Ziele der `Q`-Beleglinks)

### Zettelkasten (Weltwissen)
- **`20-Literature/`** — Experten-Exzerpte je Quelle
- **`30-Narrative/`** — Argumentationsstränge
- **`40-Permanent/`** — Atomare Wissenseinheiten *(Herzstück)*
- **[[50-MOC/_Index MOC|50-MOC/_Index MOC]]** — Themen-Hubs (Maps of Content)

### PARA (Lebensbereiche & Projekte)
- **`60-PARA/Projects/`** — Zeitgebundene Vorhaben
- **`60-PARA/Areas/`** — Dauerhafte Lebensbereiche ([[60-PARA/Areas/Vault-Ausbau|Vault-Ausbau]], ...)
- **`60-PARA/Resources/`** — Referenzmaterial & [[60-PARA/Resources/Vault-Inventar|Vault-Inventar]]
- **`60-PARA/Archive/`** — Abgeschlossene Projekte

### System & Regeln
- **[[70-Meta/Vault Guide|70-Meta/Vault Guide]]** — Struktur & Konventionen
- **[[99-System/Config/KI-Anweisungen|99-System/Config/KI-Anweisungen]]** — Verbindliche Regeln für alle KIs
- **[[99-System/Skills/ZK-ingest|99-System/Skills/ZK-ingest]]** — Ingest-Workflow
- **[[99-System/Skills/wiki-zip|99-System/Skills/wiki-zip]]** — Vault-Backup als ZIP
- **[[99-System/Skills/wiki-cleanup|wiki-cleanup]]** — Deterministische Temp-Bereinigung (`_DELETE_ME_*`)
