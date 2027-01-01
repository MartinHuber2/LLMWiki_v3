---
type: meta
tags:
  - meta/guide
created: 2026-12-05 13:05:00
updated: 2027-01-01 08:25:00
---

# Benutzerhandbuch — Tägliche Workflows in `LLMWiki_V4`

> **Zielgruppe:** Praxisorientierter Leitfaden für die tägliche Arbeit mit dem Vault ohne Code-Ballast. Den kompakten Alltags-Workflow für KI-Chat-Aufträge über `99-System/Agent-Queue/` beschreiben [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Benutzeranleitung|KI-Workflow Benutzeranleitung]] und [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Architektur|KI-Workflow Architektur]]; alle technischen Hintergründe, Skript-Parameter, Cloud-Trigger und Graph-Konfigurationsdateien stehen im [[99-System/Technisches-Handbuch|Technischen Handbuch]]; die Ordner- und Notiztyp-Grundlagen fasst der [[70-Meta/Vault Guide|Vault Guide]] zusammen.

---

## 1. Überblick der Arbeitsumgebungen (Dual-Engine & Cloud)

`LLMWiki_V4` verbindet lokale Markdown-Dateien mit mobiler Erfassung und automatisierten Cloud-Abläufen über **Google Drive**:

| Umgebung | Eingesetzte Werkzeuge | Hauptaufgaben im Alltag |
| :--- | :--- | :--- |
| **Windows-PCs** | **Obsidian** + **Antigravity** + lokale Python-Umgebung (`.venv`) | Wissens-Ingest (`ZK-ingest`), PDF-/OCR-Konvertierung, Refactoring, Graph-Navigation, Git-Commits, Backup & Cleanup |
| **Android-Tablet / Smartphone** | **Obsidian Mobile** + **Gemini-App** (Google-Drive-Zugriff) | Unterwegs YouTube-Videos vormerken, Notizen lesen, interaktive Lernsessions mit dem Lerncoach (PC-Skripte über Templater sind automatisch gesperrt) |
| **Cloud (Google Workspace)** | **Google Drive Sync** + **Geplanter Gemini-Task** + **Google Apps Script** | Tägliche Synchronisation zwischen den Geräten, morgendliches Einsammeln neuer Playlist-Videos und Konvertierung in sauberes Markdown |

Die zentrale Startseite im Alltag bleibt [[Home]], das Themenverzeichnis liegt in [[50-MOC/_Index MOC|_Index MOC]], und das verbindliche Regelwerk für alle KI-Assistenten steht in [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]].

---

## 2. Workflow 1 — YouTube-Videos sammeln & automatisiert vorbereiten

Dieser vierteilige Ablauf trennt das schnelle Sammeln unterwegs sauber von der tiefen Auswertung am PC:

1. **Schritt 1 — Video in der Playlist speichern (unterwegs oder am PC):**
   Füge interessante Videos einfach in deine hinterlegte, nicht gelistete YouTube-Playlist ein. Du musst am Smartphone oder Tablet keine Dateien anlegen und kein Transkript kopieren.
2. **Schritt 2 — Automatischer Morgenlauf (07:30 Uhr via Gemini Scheduler):**
   Ein geplanter Gemini-Task liest die Playlist gemäß [[99-System/Config/YouTube-Playlist-Staging|YouTube-Playlist-Staging.md]] Video für Video aus. Für jede 11-stellige `<VIDEO_ID>` prüft er zuerst, ob die Quelle schon in `10-Raw/Waiting_For_Ingestion/`, `10-Raw/` oder `20-Literature/` vorhanden ist, überspringt Duplikate sowie Videos ohne Transkript und legt neue Treffer über seine Drive-Anbindung im Eingangsordner `10-Raw/Waiting_For_Ingestion/` ab.
3. **Schritt 3 — Google-Docs-Aufbereitung im Wissens-Eingang vs. direkte Agent-Queue-Aufnahme:**
   Für **passive Wissensquellen** in `10-Raw/Waiting_For_Ingestion/` (wie die über Gemini gestagten YouTube-Transkripte) kann `convertGDocsToMarkdown` Google Docs weiterhin in reine `.md`-Dateien im Chrome-Clipper-Format umwandeln. **Operative Steuerungs- und Wartungsaufträge** an Antigravity gehören dagegen strikt getrennt nach `99-System/Agent-Queue/` — dort liest Antigravity Google Docs (`.gdoc`) direkt inkl. deterministischem YAML-Sanitizing ein, ganz ohne vorgeschaltetes Google Apps Script (siehe [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Benutzeranleitung|KI-Workflow Benutzeranleitung]]).
4. **Schritt 4 — Kontrollierter Wissens-Ingest in Antigravity (`ZK-ingest`):**
   Am PC startest du in Antigravity den Ingest für `10-Raw/Waiting_For_Ingestion/` (Befehl `/zk-ingest` gemäß [[99-System/Skills/ZK-ingest|ZK-ingest.md]]):
   - Die KI prüft vorab auf bereits ingestierte Duplikate (`.manifest.json`, `10-Raw/`, `20-Literature/`, [[index]]). Bei exakt gleichem SHA-256-Hash wird die überflüssige Eingangsdatei mit `_DELETE_ME_` markiert statt doppelt verarbeitet.
   - Neue Quellen werden strikt **nacheinander** vollständig ausgewertet nach `20-Literature/`, `30-Narrative/`, `40-Permanent/` (vollständiger Lernpfad `Rel_AI: 1–5`) und `50-MOC/` — inklusive `Q`-Quellankern und `<a ...>(V)</a>`-Videozeitstempeln.
   - Abschließend wandert die Rohdatei nach `10-Raw/` (bei Namensgleichheit mit Suffix ` (Quelle)`), und `.manifest.json`, [[index]], [[log]] sowie [[hot]] werden aktualisiert.

> [!IMPORTANT] API-Grenze bei nicht gelisteten Playlists & manueller Fallback
> Über öffentliche oder automatisierte Schnittstellen können bei **nicht gelisteten** (*unlisted*) YouTube-Playlists je nach Sichtbarkeits- und Konto-Freigabe einzelne Videos oder Transkripte blockiert bleiben. Taucht ein Video im Morgen-Bericht nicht auf oder scheitert der Abruf, öffne das Video einfach im Chrome-Browser am PC und sichere die Seite manuell per **Obsidian Web Clipper** (Chrome-Erweiterung) direkt in `10-Raw/Waiting_For_Ingestion/`.

---

## 3. Workflow 2 — Sonstige Quellen einarbeiten (PDFs, Clippings, NotebookLM, System-Updates)

Alle weiteren Eingangsquellen laufen gebündelt über denselben Eingangsordner `10-Raw/Waiting_For_Ingestion/`:

- **Web-Clippings & Markdown-Notizen (Chrome-Erweiterung / Copy-Paste):** Direkt in `10-Raw/Waiting_For_Ingestion/` ablegen und per `/zk-ingest` einarbeiten lassen.
- **Digitale PDFs (Text extrahierbar):** In `10-Raw/Waiting_For_Ingestion/` speichern. Antigravity wandelt das PDF vor dem Ingest mit dem Skript `pdf_to_markdown.py` in eine seitenstrukturierte `.md`-Datei (`## Seite N`) um, damit alle `Q`-Anker exakt auf Seitenzahlen zeigen, archiviert PDF und Markdown nach Abschluss automatisch nach `10-Raw/`.
- **Gescannte PDFs ohne Textebene:** Am PC vorab per OCR (`pdf-ocr.py`) in eine durchsuchbare Markdown-Rohquelle umwandeln und in `10-Raw/Waiting_For_Ingestion/` ablegen.
- **NotebookLM-Exzerpte (`source-type: ai-chat`):** Den über [[60-PARA/Resources/Vault-Inventar|Vault-Inventar]] und [[60-PARA/Resources/NotebookLM Ingester|NotebookLM Ingester]] mit `/produce` erzeugten Markdown-Output in `10-Raw/Waiting_For_Ingestion/` speichern; die Zitier-Marker `($"...")` / `(&"...")` werden beim Ingest automatisch zu Fußnoten.
- **Operative KI-Aufträge (`99-System/Agent-Queue/`) vs. Lern-Rückflüsse (`10-Raw/Waiting_For_Ingestion/`):** Neue Arbeits- und Wartungsaufträge aus KI-Chats (`type: agent-task`) werden strikt getrennt in `99-System/Agent-Queue/` abgelegt und dort direkt durch Antigravity (inkl. YAML-Sanitizing und 3-Stufen-Triage) verarbeitet. Lediglich bestehende mobile Lern-Rückflüsse (`type: learning-session` / `system-update`) im Wissens-Eingangsordner laufen weiterhin über die Dateityp-Weiche von `ZK-ingest` nach `90-Archive/System-Updates/`.

---

## 4. Workflow 3 — Arbeiten, Navigieren & Lernen mit dem Vault

### Navigation in Obsidian & Extended Graph
Für die tägliche Erkundung des Wissensnetzes ist neben dem Standard-Graph das Plugin **Extended Graph** eingerichtet:
- **Fokus & Nachbarschaft (`localJumps: 2`):** Ein Klick auf einen Knoten aktiviert die Fokus-Ansicht (`focus: true`) und blendet das direkte Beziehungsnetz bis zur 2. Verlinkungsstufe ein; nicht verbundene Knoten treten optisch zurück.
- **Wissensebenen-Farben:** Die Ordner des Vaults folgen festen Erkennungsfarben:
  - **Orange** (`50-MOC/`) — Themenkarten / Navigations-Hubs
  - **Grün** (`40-Permanent/`) — Atomare Wissensbausteine
  - **Blau** (`30-Narrative/`) — Zusammenhängende Argumentationsstränge
  - **Violett** (`20-Literature/`) — Quellen-Exzerpte
  - **Türkis** (`60-PARA/`) — Projekte, Areas & Resources
- **Ansichten (States) wechseln:** In der Graph-Steuerung lässt sich direkt zwischen **`Nur Inhalt`** (MOCs, Narrative, Permanent Notes — ohne Quellenrauschen), **`Inhalt mit Quellen`** (zusätzlich Literature Notes) und dem **`Default state`** umschalten. System- und Sammeldateien (`all_notes*`, `99-System/`) bleiben für klare Graphen automatisch ausgeblendet.

### Interaktive Lernsessions (`llmwiki-lerncoach` & Lernpfad `Rel_AI: 1–5`)
1. **Lernpfad im Thema:** Starte bei einem neuen Thema in `40-Permanent/` immer mit Notizen der Stufe **`Rel_AI: 1`** (Kernkonzepte), gefolgt von **`2`** (Zusammenhänge) und danach **`3–5`** (Vertiefung & Details). Sobald du eine Notiz vollständig durchdrungen hast, kannst du ihren `status` manuell von `auto` auf `confirmed` setzen (KI-Schreibschutz).
2. **Aktive Session (PC oder Tablet):** Starte in Gemini den Lerncoach-Skill (`llmwiki-lerncoach`) anhand der fälligen Themen aus [[Home]] oder [[99-System/Config/Lernprofil|Lernprofil.md]] (z. B. Sokratischer Dialog, Feynman-Erklärung, Rollenspiel oder Active Recall).
3. **Rückfluss der Lernstände:** Aktualisierungen des Lernstands schreibt Gemini direkt in [[99-System/Config/Lernprofil|Lernprofil.md]] oder legt am Tablet ein `type: system-update`-Paket in `10-Raw/Waiting_For_Ingestion/` ab, das Antigravity beim nächsten PC-Lauf sauber übernimmt.

### Multi-PC-Wechsel (`/handoff` & `/resume`) & PC-Wartung
- **Vor dem Rechnerwechsel:** Auf dem bisherigen PC `/handoff` ausführen — Antigravity schreibt den aktuellen Arbeitsstand, offene Punkte und Stolpersteine in `99-System/Handoff_Aktuell.md`, das sofort per Google Drive synchronisiert wird.
- **Am anderen PC:** Zuerst warten, bis Google Drive vollständig synchronisiert ist, dann `/resume` aufrufen. Antigravity liest automatisch `99-System/Handoff_Aktuell.md` und [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]], fasst den Stand kurz zusammen und macht genau beim nächsten offenen Schritt weiter.
- **Wartungsaktionen direkt in Obsidian (nur Windows-PC):** Über Templater lassen sich [[70-Meta/Templates/Action - Vault Cleanup|Action - Vault Cleanup]] (entfernt `_DELETE_ME_*`-Altlasten) und [[70-Meta/Templates/Action - Vault Backup (wiki-zip)|Action - Vault Backup (wiki-zip)]] (erstellt `LLMWiki_v4.zip`) auslösen. Auf Android werden diese Desktop-Skripte automatisch mit einem Hinweis blockiert.

---

*Technische Details zu den Python-Skripten, dem Google Apps Script, den Agenten-Configs und den exakten `.obsidian/`-Einstellungen findest du im [[99-System/Technisches-Handbuch|Technischen Handbuch]].*
