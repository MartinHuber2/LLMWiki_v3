---
type: area
status: active
created: 2026-11-25 12:24:34
updated: 2026-12-09 15:00:00
tags:
  - meta/area
  - architektur
  - llm-wiki
  - chrome-extension
  - zettelkasten
---

# Area: Vault-Ausbau (LLMWiki_V4)

> **Zweck:** Laufende Weiterentwicklung, Architektur-Entscheidungen und Ergebnisprotokoll des `LLMWiki_V4` ohne Abschlussdatum (PARA-Area). Strukturiert nach dem **Single-File-Steuerungsmuster (Option B)**: Ist-Stand, aktive Arbeitsschritte (flexibel für parallele Teilbereiche) und Feature-Backlog. Integriert das vormalige Initial-Projekt `Zettelkasten Aufbau`. Wird im Hintergrund bei jeder neuen Erkenntnis oder Revision automatisch aktualisiert.

---

## 1. Ist-Stand (Implementierte Architektur & Vereinbarungen)

### Technische Infrastruktur & Dual-Engine-Prinzip
- **PC-Setup:** Windows-PC mit Google Drive App (lokales Laufwerk); Obsidian und Antigravity greifen direkt auf den Drive-Ordner `LLMWiki_V4` zu.
- **Android-Tablet-Setup:** Da Antigravity nicht auf Android läuft, übernimmt **Gemini** (mit direktem Google-Drive-Schreibzugriff) die mobilen Aufgaben:
  - Schnelles Ablegen von Quellen/Videos in `10-Raw/Waiting_For_Ingestion/`.
  - Ausführung des **KI-Lerncoachs** (Spaced Repetition, Sokratischer Dialog) inklusive direkter Fortschrittsprotokollierung in `99-System/Config/Lernprofil.md` bzw. `10-Raw/Waiting_For_Ingestion/`.
- **Aufgabenteilung:**
  - **Antigravity (PC):** Schwere Ingestion (PDF-Konvertierung, Python-Skripte, Massen-Atomisierung, Git-Commits, Refactoring, Linting/Bereinigung über System-Skills).
  - **Gemini (PC & Tablet):** System-Architektur, Lerntutor-Sessions, mobile Quellen-Erfassung und kontinuierliche Pflege dieser Area-Notiz.

### Zettelkasten-Basis & Grundstruktur (aus ehem. Projekt „Zettelkasten Aufbau“)
- **Ordnerstruktur:** Etabliert und gefüllt: `10-Raw/`, `20-Literature/`, `30-Narrative/`, `40-Permanent/`, `50-MOC/`, `60-PARA/`, `70-Meta/`, `80-Assets/`, `90-Archive/`, `99-System/`.
- **Dashboards & MOCs:** `Home.md` und `50-MOC/_Index MOC.md` aktiv als primäre Einstiegspunkte.
- **Templates:** Vollständiges Templateset in `70-Meta/Templates/` (Literature, Narrative, Permanent, MOC, Project).
- **Regelwerk & Nutzerprofil:**
  - Verbindliche `KI-Anweisungen.md` in `99-System/Config/` (mit kanonischem Relevanzfeld `Rel_AI: 1–5` und Belegpflicht per Q-/V-Referenzen).
  - Nutzerprofil als separate Datei `70-Meta/Nutzerprofil.md` ausgegliedert und fest im Regelwerk verankert.
- **NotebookLM-Ingest-Workflow:** Etabliert (`source-type: ai-chat`), Marker-Wandlung `($"..."`)`/`(&"..."`)` in Fußnoten, Q-Refs auf die Rohdatei in `10-Raw/`.

### Projekt- & Area-Steuerungsstandard (Option B – flexibel)
- Jedes Software-Projekt (`60-PARA/Projects/`) und jede Ausbau-Area (`60-PARA/Areas/`) wird in **einer einzigen Steuerungsdatei** mit drei klaren Sektionen geführt:
  1. **Ist-Stand:** Nur tatsächlich umgesetzte und verifizierte Architektur/Features.
  2. **Aktive Arbeitsschritte (Current Scope):** Ein oder mehrere abgegrenzte, ggf. parallel bearbeitete Teilbereiche/Umsetzungsschritte (Scope-Lock: die KI setzt nur diese freigegebenen Punkte um).
  3. **Feature-Backlog (Architektur-Horizont):** Geplante Ideen und langfristige Erweiterungen, die die KI beim Systemdesign berücksichtigt, aber nicht ungefragt implementiert.
- Regelwerk in `99-System/Config/KI-Anweisungen.md` entsprechend verankert.

### KI-Kommunikations- & Prompt-Übergabestandard
- **Modell- und Denkstufen-Vorgabe:** Bei jedem für eine andere KI (z. B. Antigravity) erstellten Prompt stehen **Modell-Empfehlung** und **Thinking Effort** (`Low` / `Medium` / `High`) direkt als Kopfzeile am Anfang des Prompts.
- Zentrales Regelwerk für alle KIs und Chats bleibt gebündelt in `99-System/Config/KI-Anweisungen.md` (kein separates Regel-Duplikat im Vault).

### Einstieg, Übersichtlichkeit & Navigation (Umgesetzte Punkte aus dem 12-Punkte-Katalog)
- **1.1 Aktives Dashboard (`Home.md`):** Im Root von `LLMWiki_V4` umgesetzt – zeigt aktive Projekte & Areas, fällige Lernthemen samt empfohlener Methode aus `99-System/Config/Lernprofil.md` sowie die strukturierte Ordner-Übersicht.
- **1.2 „3-Minuten-Wiedereinstieg“ (`Home.md`):** Kompakter Spickzettel für die 3 wichtigsten Workflows (Ingest, Lernen mit `Rel_AI: 1–5`, Single-File-Steuerung) direkt auf der Startseite.
- **3.11 Standardisierte Mini-Checkliste vor Pausen:** Laufende Fortschreibung von *Ist-Stand* und *Aktiven Arbeitsschritten* in dieser Area-Notiz durch Gemini.

### Cleanup- & Backup-Steuerung
- **Python-Cleanup-Skript (`99-System/Skripte/cleanup_temp.py`):** Durchsucht rekursiv alle Unterverzeichnisse (außer `.git`, `.venv`), entfernt deterministisch `_DELETE_ME_*`-Dateien und -Ordner mit 5-Minuten-Schutzfrist für Cloud-Sync (inkl. `--dry-run`, `--force`, `--min-age`). Begleitender Skill in `99-System/Skills/wiki-cleanup.md`.
- **Python-Backup-Skript (`99-System/Skripte/wiki-zip.py`):** Erstellt portable Markdown-ZIPs (`LLMWiki_v4.zip`) unter Beibehaltung der Verzeichnisstruktur. Begleitender Skill in `99-System/Skills/wiki-zip.md`.
- **Erkenntnis zu Google Drive (`Operation not permitted`):** Direktes Löschen über Python/Shell im Google-Drive-Mount kann durch Google-Drive-Sync/Lock oder Rechte-/Mount-Restriktionen blockiert sein (`Operation not permitted`).
- **Templater-Integration (PC-sicher):**
  - User-Scripts in `99-System/Templater-Skripte/` (`run_cleanup.js`, `run_wikizip.js`) mit eingebautem `Platform.isDesktopApp`-Schutz und Fehleranzeige bei `WARNUNG`/`FEHLER`.
  - Auslöser-Templates in `70-Meta/Templates/` (`Action - Vault Cleanup.md`, `Action - Vault Backup (wiki-zip).md`) für Obsidian-Hotkeys und Buttons.

### Zweistufiges YouTube-Playlist-Staging
- **Steuerungsdatei (`99-System/Config/YouTube-Playlist-Staging.md`):** Verbindliche Spezifikation für den geplanten Gemini-Task zur täglichen Übernahme neuer Videos aus einer nicht gelisteten YouTube-Playlist im Chrome-Clipper-Format nach `10-Raw/Waiting_For_Ingestion/` (strikt sequenziell, dreistufiger Duplikat-Check über die 11-stellige `<VIDEO_ID>`, Halluzinationsschutz ohne Rekonstruktion fehlender Transkripte; Kollisions-Suffix ` (Quelle)` bleibt erst dem nachgelagerten `ZK-ingest` vorbehalten) — verankert über [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]] und [[99-System/Config/YouTube-Playlist-Staging|YouTube-Playlist-Staging.md]].

### Diplomarbeit-Betreuung & Inhaltsbasiertes DA-Routing
- **Vertrauliche Projektakten (`60-PARA/Projects/`):** Etabliert für [[60-PARA/Projects/DA-2026-27_HTLearn/_Uebersicht_HTLearn|DA HTLearn]] (`5BHWII`, Abgabe `26.03.2027`) und [[60-PARA/Projects/DA-2026-27_Feynman/_Uebersicht_Feynman|DA Feynman]] (`5BHWII`, Abgabe `02.04.2027`) mit getrennten Unterordnern `Berichte/` und `Protokolle/` sowie Meilenstein-, Forderungs- und Ausrichtungstabellen.
- **Inhaltsbasiertes Routing, Nachfragepflicht & Betreuungs-Impuls:** Rohdateien in `10-Raw/Waiting_For_Ingestion/` benötigen kein separates DA-Frontmatter; [[99-System/Skills/ZK-ingest|ZK-ingest.md]] (Abschnitte `1.1` & `1.2`) und [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]] erkennen Projektbezüge inhaltsbasiert, erzwingen bei Unklarheiten zu Zuordnung, Meilensteinstatus oder Widersprüchen aktives Nachfragen vor Festschreibung und liefern nach der internen Ablage unmittelbar einen kompakten Betreuungs-Impuls.

### Aufgaben-Notizen (`60-PARA/Tasks/`) & Obsidian-Bases-Kanban
- **Atomare Aufgaben-Notizen (`type: task`):** Zentraler Aufgabenordner [[60-PARA/Tasks/README|60-PARA/Tasks/]] mit Vorlage [[99-System/Templates/Template_Task|Template_Task.md]] (`project`, `status`, `priority`, `due`, `assignee`, `source_note`, `created`) statt verstreuter `- [ ]`-Checklisten.
- **Projektübergreifendes Kanban-Board (`99-System/Views/Tasks.base`):** Natives Obsidian-Bases-Board (Core-Plugin `bases: true`) mit Haupt-Kanban nach `status` sowie gefilterten Projektansichten (`HTLearn`, `Feynman`, `Vault-Ausbau`, `Unterricht`, `Erledigt`) für Live-Embeds in Projektakten.
- **Projektfarben & Graph-Hygiene:** CSS-Snippet `.obsidian/snippets/kanban-project-colors.css` (aktiviert in `.obsidian/appearance.json`, Desktop & Android-Tablet) färbt Karten/Zeilen je Projekt farblich ein; `-path:"60-PARA/Tasks"` ist in `.obsidian/graph.json` sowie den Extended-Graph-States (`Nur Inhalt`, `Inhalt mit Quellen`) als Ausschlussfilter hinterlegt.

---

## 2. Aktive Arbeitsschritte (Current Scope)

> *Migration `2026-12-09`:* Die offenen statischen `- [ ]`-Checklisten (Teilbereich A: [[60-PARA/Tasks/Vault-Ausbau - Bereinigung und Linting (Antigravity)|Vault-Bereinigung & Linting]], Teilbereich B: [[60-PARA/Tasks/Vault-Ausbau - Pilotprojekt Google Chrome Add-on konzipieren|Pilotprojekt Google Chrome Add-on]]) wurden als atomare `type: task`-Notizen nach `60-PARA/Tasks/` überführt und werden hier live aus [[99-System/Views/Tasks.base|Tasks.base]] eingeblendet.

![[99-System/Views/Tasks.base#Vault-Ausbau]]

---

## 3. Feature-Backlog (Geplante Ideen & Architektur-Horizont)

### A) Zettelkasten-Ausbau & Automatisierungs-Pipelines (aus ehem. Projekt „Zettelkasten Aufbau“)
- **Täglicher Wartungszyklus (Windows-Adaption):** Einrichten eines automatisierten täglichen Wartungslaufs (Prüfung auf Quellen-Frische, Index-Aktualisierung, `hot.md`-Regeneration), adaptiert für Windows (z. B. Windows-Aufgabenplanung / PowerShell-Runner statt macOS-launchd).
- **PDF-Extraktions-Skript (Bildextraktion & OCR):** Skript zur Extraktion von Text und Abbildungen aus PDFs mit Fallback auf OCR (`pdf-ocr.py`). Extrahierte Grafiken werden in `80-Assets/` abgelegt und erhalten automatisierte Kurzbeschreibungen für die KI, um Bildinhalte beim Ingest gezielt in permanente Notizen einzubinden.
- **Buch-Ingestion über Kapitel-Splitter:** Pipeline zur strukturierten Verarbeitung vollständiger Bücher über einen Kapitel-Splitter (Buch -> modulare `10-Raw`-Kapiteldateien), um Token-Limits zu umgehen und verlustfreie, abschnittsweise Ingests mit vollständiger Belegpflicht sicherzustellen (NotebookLM wird dabei nicht als Primärquelle genutzt, um Informationsverlust durch doppelte Destillation zu vermeiden).
- **Multi-Vault-Architektur (Master- und Kinder-Vaults):** Umsetzung der entkoppelten Synchronisation zwischen dem Master-Vault (`LLMWiki_V4`) und spezialisierten Fach-/Kinder-Vaults (Plugins, Skills, Templates synchronisieren, Notizinhalte isoliert halten; Spezifikation siehe `Master-Kinder-Vault-Architektur.md`).

### B) Offene Punkte aus dem 12-Punkte-Katalog (Übersichtlichkeit & Workflow-Ergonomie)
- **Einstieg & Navigation:**
  - **1.3 Themen-Einstiege über `50-MOC/_Index MOC.md` bündeln:** Sortierten Themenkatalog pflegen, um gezielt über MOCs statt über den Datei-Explorer einzusteigen.
  - **1.4 Obsidian-Startlayout & Bookmarks:** `Home.md` als Standard-Startdatei festlegen und die 5–7 wichtigsten Steuerungsdateien (`Home`, `Vault-Ausbau`, `Lernprofil`, `_Index MOC`, aktuelle Projektdatei) in den Obsidian-Bookmarks anpinnen.
- **Ordner- & Lebensbereichs-Struktur (`60-PARA` & Zettelkasten):**
  - **2.5 Trennung von Weltwissen und Lebensalltag (`60-PARA/Areas/`):** Schrittweiser Ausbau dauerhafter Lebensbereiche (z. B. HTL-Unterricht & Technik, Studium Geologie/Botanik/Anatomie, Bergrettung & Touren, Privat/Verwaltung) als kompakte Area-Notizen mit Links auf relevante MOCs und Projekte.
  - **2.6 Sichtbare Reduktion von „Rauschen“ im Datei-Explorer:** Technische Ordner (`.obsidian`, `.git`, `.venv`, `80-Assets`, `99-System`) in Obsidian über *Files -> Excluded files* ausblenden.
  - **2.7 Saubere Trennung Roh-Eingang vs. Archiv (`10-Raw/Waiting_For_Ingestion/`):** Neue Quellen konsequent nur im Waiting-Ordner ablegen und nach Ingest nach `10-Raw/` verschieben.
  - **2.8 Einheitliche Benennung von Steuerungs- vs. Wissensnotizen:** Klare Typisierung (`type: area`, `type: project`) und konsistente Benennung zur schnellen Unterscheidung in der Suche.
- **Workflow- & Lern-Ergonomie (PC + Tablet):**
  - **3.9 Lern-Cockpit-Synchronität (`Lernprofil.md` <-> `Home.md`):** Fällige Themen und empfohlene Methoden aktuell halten, ohne Sync-Konflikte zwischen PC und Tablet zu erzeugen.
  - **3.10 Feste Trennung von Ingest-Läufen und Lern-Sessions:** Ingest- und Lerntutor-Sessions strikt trennen, um Kontextvermischung zu vermeiden.
  - **3.12 Konsequente Nutzung der Lernpfad-Stufen (`Rel_AI: 1` bis `5`):** Bei neuen Themen gezielt mit `Rel_AI: 1` und `2` starten, bevor `3` bis `5` vertieft werden.

### C) Weitere System- & Integrations-Vorhaben
- **Bidirektionale Zusammenarbeit zwischen Vault (`LLMWiki_V4`) und NotebookLM:**
  - *Vault -> NotebookLM:* Automatisierter/kuratierter Export relevanter Vault-Notizen (aufbauend auf `99-System/Skripte/vault-inventar.py`, `Vault-Fulltext.md` oder thematischen `wiki-zip`-Paketen), damit NotebookLM mit dem aktuellen Wissensstand des Vaults arbeiten und korrekt verlinken kann.
  - *NotebookLM -> Vault:* Strukturierte Übernahme von NotebookLM-Ergebnissen (Synthesen, Audio-/Podcast-Skripte, Deep-Research-Outputs inklusive `(&"...")`-Sekundärbeleg-Markern) in `10-Raw/Waiting_For_Ingestion/` für den standardisierten Zettelkasten-Ingest (`ZK-ingest`).
- **Automatisches Dashboard-Update per Skript:** Optionales Python-Skript in Antigravity, das `Home.md` bei `daily-update` automatisch mit der aktuellen Anzahl wartender Dateien in `10-Raw/Waiting_For_Ingestion/` und den fälligen Themen aus `Lernprofil.md` aktualisiert.
