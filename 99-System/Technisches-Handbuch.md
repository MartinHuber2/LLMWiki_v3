---
type: meta
tags:
  - meta/system
created: 2026-12-05 13:05:00
updated: 2027-01-01 08:35:00
---

# Technisches Handbuch — Systemarchitektur & Maschinenraum (`LLMWiki_V4`)

> **Geltungsbereich:** Technische System-, Skript-, Automatisierungs- und Konfigurationsdokumentation für `99-System/` und `.obsidian/`. Die anwendungsorientierte Alltagsperspektive beschreibt das [[70-Meta/Benutzerhandbuch-Workflows|Benutzerhandbuch Workflows]]; den KI-Chat-zu-Antigravity-Steuerungsfluss dokumentieren [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Architektur|KI-Workflow Architektur]] und [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Benutzeranleitung|KI-Workflow Benutzeranleitung]]; die Grundkonventionen stehen im [[70-Meta/Vault Guide|Vault Guide]], die laufende Ausbau-Historie in [[60-PARA/Areas/Vault-Ausbau/Vault-Ausbau|Vault-Ausbau]].

---

## 1. Systemarchitektur & End-to-End-Datenfluss

```mermaid
flowchart TD
    YT["YouTube-Playlist (unlisted)"] -->|"07:30 Uhr Scheduler"| GEM["Geplanter Gemini-Task\n(YouTube-Playlist-Staging.md)"]
    GEM -->|"erzeugt Google Doc via Drive"| GD_WAIT["Wissens-Eingangskanal\n10-Raw/Waiting_For_Ingestion/"]
    GAS["Google Apps Script\nconvertGDocsToMarkdown\n(nur Wissens-Staging)"] -->|"Drive REST-Export (text/markdown)\n+ Encoding-Bereinigung"| GD_WAIT

    WC["Chrome Web Clipper"] -->|"direktes .md-Clipping"| GD_WAIT
    PDF["PDF / Scan / NotebookLM"] -->|"manuell oder Tablet-Gemini"| GD_WAIT
    LC["Gemini Lerncoach\n(llmwiki-lerncoach)"] -->|"Lernstand / Paket"| GD_WAIT

    CHAT["KI-Chat (Gemini / Web-KI)"] -->|"Übergabe-Doc (.gdoc / .md)\nYAML START / END"| AQ["Operationspipeline\n99-System/Agent-Queue/"]
    AQ -->|"Direkte Aufnahme & YAML-Sanitizing\n(Antigravity, ohne Apps Script)"| TRIAGE{"Modell-Triage\n(Stufe A / B / C)"}
    TRIAGE -->|"Stufe A / B"| AQ_EXEC["Sequenzielle Vault-Ausführung\n-> log.md & Agent-Queue/Done/"]
    TRIAGE -->|"Stufe C / Stufe-A-Konflikt"| CQ["99-System/Konsolidierung_Queue.md\n(+ Agent-Queue/Conflict/)"]
    CQ -->|"Human Approval"| AQ_EXEC

    GD_WAIT -->|"Google Drive Sync auf Windows-PC"| ROUTE{"Dateityp-Weiche\n(ZK-ingest 1.1)"}
    ROUTE -->|"type: system-update /\nlearning-session"| EXEC["Direkte Vault-Ausführung\n& Archivierung"]
    EXEC --> ARCH["90-Archive/System-Updates/"]

    ROUTE -->|"Primärquelle (.md)"| DUP{"SHA-256 & Bestands-\nDuplikat-Check"}
    ROUTE -->|"Primärquelle (.pdf)"| PYPDF["pdf_to_markdown.py / pdf-ocr.py\n(.venv)"]
    PYPDF --> DUP

    DUP -->|"Identischer SHA-256-Hash"| DEL["_DELETE_ME_-Präfix\n(cleanup_temp.py)"]
    DUP -->|"Neue Quelle (sequenziell)"| DISTILL["ZK-ingest (Antigravity)\n20-Lit / 30-Nar / 40-Perm / 50-MOC"]
    DISTILL --> RAW["10-Raw/ Archiv (ggf. Quelle-Suffix)"]
    DISTILL --> REG[".manifest.json, index.md,\nlog.md, hot.md"]

    DISTILL --> OBS["Obsidian + Extended Graph\n(.obsidian/graph.json & data.json)"]
    AQ_EXEC --> OBS
    OBS -->|"PC-Wechsel"| HO["/handoff -> Handoff_Aktuell.md\n/resume auf Ziel-PC"]
```

---

## 2. Cloud-Komponenten & Automatisierung

### 2.1 Geplante Gemini-Tasks (Scheduler)
- **Trigger-Entkopplung:** Der geplante Gemini-Task enthält bewusst nur den knappen Verweis auf die im Vault versionierte Spezifikation [[99-System/Config/YouTube-Playlist-Staging|YouTube-Playlist-Staging.md]] sowie die Ziel-Playlist-URL. Logikänderungen erfolgen zentral im Repository ohne Neukonfiguration des Schedulers.
- **Dreistufiger `<VIDEO_ID>`-Duplikat-Check (Pflicht vor Dateierstellung):** Vor dem Anlegen einer Datei extrahiert der Agent die 11-stellige YouTube-`<VIDEO_ID>` und prüft `10-Raw/Waiting_For_Ingestion/`, `10-Raw/` und `20-Literature/` auf Treffer im Dateinamen sowie in den YAML-Feldern `source:` bzw. `source-ref:`.
- **Halluzinationsschutz:** Ohne abrufbares Transkript darf **keine** Datei angelegt und kein Inhalt aus dem Videotitel rekonstruiert werden; betroffene Videos erscheinen ausschließlich im Abschnitt „Mangels Transkript übersprungene Videos“ des Abschlussberichts.
- **Chrome-Clipper-Kompatibilitätsformat:** Ausgaben folgen exakt der Chrome-Clipper-Struktur (`title`, `source`, `author`, `published`, `created`, `description`, `tags: ["clippings"]`, Video-Embed, vollständige Beschreibung, `## Transcript`, `### <Kapitel>`, Zeitstempel-Prefix `**M:SS** · <Absatz>`).

### 2.2 Kanalgrenzen, Google Apps Script (`convertGDocsToMarkdown`) & direkte Antigravity-Aufnahme
- **Verbindliche Trennung der Eingangskanäle:**
  - **`10-Raw/Waiting_For_Ingestion/`:** Ausschließlich für **passive, rohe Wissensquellen** (externe Notizen, YouTube-Transkripte, Web-Clippings, PDFs, Recherchematerial). Keine operativen Ausführungsbefehle.
  - **`99-System/Agent-Queue/`:** Einziger verbindlicher Ablageort (Single Source of Truth, kein paralleler `AgentQ`-Ordner) für **aktive Steuerungsaufträge** (`type: agent-task`), inkl. Unterordner `Done/` und `Conflict/`.
- **Ablösung des Apps Scripts für Steuerungsaufträge:** Für die `99-System/Agent-Queue/` ist **kein** vorgeschaltetes Google Apps Script mehr erforderlich. Antigravity übernimmt Google-Doc-Übergabeaufträge (`.gdoc`) über [[99-System/Skills/agent-queue|agent-queue.md]] direkt (Export via `gdrive readonly export`), erkennt markierte Blöcke (`--- YAML START ---` / `--- YAML END ---`) nativ und führt vor dem Schreiben ein deterministisches YAML-Sanitizing aus (typografische Quotes → `"`, Gedankenstriche an Listenanfängen → `-`, Bereinigung redundanter Header-Leerzeilen, 2-Space-Einrückung). Details siehe [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Architektur|KI-Workflow Architektur]].
- **Verbleibender Einsatzbereich von `convertGDocsToMarkdown` (nur Wissens-Staging):** Lediglich für passive Google-Docs-Wissensquellen in `10-Raw/Waiting_For_Ingestion/` (z. B. tägliches YouTube-Playlist-Staging über die Drive-Anbindung von Gemini) bleibt der optionale Drive-v3-Export (`mimeType=text/markdown` mit OAuth-Token via `ScriptApp.getOAuthToken()`) samt Encoding-/Escape-Bereinigung (`Â·` → `·`, `\[`, `\]`, `\.`, `\-` → `[`, `]`, `.`, `-`) als Komfort-Konverter dokumentiert:

```javascript
// Referenz-Platzhalter (ausschließlich für passives Wissens-Staging in 10-Raw/Waiting_For_Ingestion/):
// NICHT für Steuerungsaufträge in 99-System/Agent-Queue/ (dort direkte Antigravity-Aufnahme + YAML-Sanitizing).
function convertGDocsToMarkdown() {
  // 1. Zielordner `10-Raw/Waiting_For_Ingestion/` nach Google Docs durchsuchen
  // 2. REST-Export: UrlFetchApp.fetch(
  //      "https://www.googleapis.com/drive/v3/files/" + fileId + "/export?mimeType=text/markdown",
  //      { headers: { Authorization: "Bearer " + ScriptApp.getOAuthToken() } }
  //    )
  // 3. Bereinigung von "Â·", "\[", "\]", "\.", "\-"
  // 4. .md-Datei anlegen & Google Doc entfernen/archivieren
}
```

---

## 3. Lokale Python-Skripte, Templater-Brücken & `.venv`-Umgebung

Die lokale Skriptausführung erfolgt unter Windows über die virtuelle Umgebung `.venv\Scripts\python.exe` (in `.venv/Lib/site-packages` aktuell vorhanden: `pip`, `pypdf`). Externe Zusatzabhängigkeiten (`pdfplumber`, `pillow`, Tesseract OCR mit `deu.traineddata` für `pdf-ocr.py`; `PyYAML` für `migrate_tags.py`) müssen bei Bedarf nachinstalliert werden.

### 3.1 Aktive Produktiv-Skripte (`99-System/Skripte/`)

| Skript | Zweck & Workflow-Phase | Aufruf & CLI-Parameter | Ein- & Ausgabe |
| :--- | :--- | :--- | :--- |
| `pdf_to_markdown.py` | Extrahiert Text aus digitalen PDFs seitenweise (`## Seite N`) für präzise `Q`-Anker (`#Seite N`); verwaltet das Staging von PDF & Markdown | `python pdf_to_markdown.py <input> [--out PFAD] [--raw-root PFAD] [--archive-pdf] [--finalize]` | **Ein:** PDF in `10-Raw/Waiting_For_Ingestion/`<br>**Aus:** `.md` mit Seiten-Ankern; `--archive-pdf` / `--finalize` verschiebt nach `10-Raw/` |
| `pdf-ocr.py` | Rendert gescannte PDFs ohne Textebene (Standard `300` DPI) und führt deutsche Tesseract-OCR (`deu.traineddata`) aus (erfordert `pdfplumber`, `pillow`, Tesseract/`TESSDATA_PREFIX`) | `python pdf-ocr.py <input> [--out PFAD] [--dpi 300]` | **Ein:** Gescannte PDF-Datei<br>**Aus:** Durchsuchbare `.md`-Rohdatei (`## Seite N`) |
| `update_index.py` | Generiert `index.md` im Vault-Root deterministisch & UTF-8-sicher aus allen relevanten Bereichen (`20-Literature/` bis `99-System/` inkl. `60-PARA/`, ohne Sync-Duplikate/Altkopien) | `python update_index.py [--vault PFAD] [--out PFAD] [--check]` | **Ein:** `20-Literature/`..`99-System/`<br>**Aus:** [[index|index.md]] (Vault-Root) |
| `vault-inventar.py` | Erzeugt das kompakte Gesamtverzeichnis aller Inhalts-, PARA- und Meta-Notizen für NotebookLM | `python vault-inventar.py [--vault PFAD] [--out PFAD]` | **Ein:** `20-Literature/`, `30-Narrative/`, `40-Permanent/`, `50-MOC/`, `60-PARA/`, `70-Meta/`, `Home.md`<br>**Aus:** [[60-PARA/Resources/Vault-Inventar]] |
| `vault-fulltext.py` | Exportiert den Volltext aller Wissensnotizen (ohne `10-Raw/`, `90-Archive/`, `99-System/`) für NotebookLM-Kontextsessions | `python vault-fulltext.py [--vault PFAD] [--out PFAD]` | **Ein:** `20-Literature/`..`50-MOC/` (plus Kurzinfos `60-PARA/`, `70-Meta/`)<br>**Aus:** `60-PARA/Resources/Vault-Fulltext.md` |
| `cleanup_temp.py` | Entfernt temporäre Dateien/Ordner mit Präfix `_DELETE_ME_` unter Beachtung einer Cloud-Sync-Schutzfrist (Standard: `5.0` Min.) | `python cleanup_temp.py [--dry-run] [--force] [--min-age MINUTEN]` | **Ein:** Rekursiver Vault-Scan (ohne `.git`, `.venv`)<br>**Aus:** Gelöschte `_DELETE_ME_*`-Objekte |
| `wiki-zip.py` | Erstellt ein portables Markdown-Gesamtbackup unter Beibehaltung der Ordnerstruktur | `python wiki-zip.py [--vault PFAD] [--out PFAD]` | **Ein:** Alle `*.md` im Vault<br>**Aus:** `LLMWiki_v4.zip` im Vault-Root |

### 3.2 Migrations-, Wartungs- & Altskripte (`99-System/Skripte/`)

| Skript | Zweck | Aufruf & Hinweise |
| :--- | :--- | :--- |
| `migrate_links.py` | Einmal-Migration veralteter Root-Felder (`related:` / `relationships:`) in das verschachtelte `links:`-Schema; überschreibt bestehende `links:`-Blöcke nicht | `python migrate_links.py [vault_path]` — **Schreibt direkt** ohne `--dry-run`; vorab Git-Commit anlegen |
| `migrate_tags.py` | Normalisiert Legacy-Tags anhand einer internen `MAPPING`-Tabelle über `["10-Raw", "20-Literature", "30-Narrative", "40-Permanent", "50-MOC", "70-Meta", "gemini-scribe"]` | `python migrate_tags.py` — **Erfordert `PyYAML`** (`yaml`), schreibt direkt |
| `fix_duplicate_links.py` | Bereinigt kaputte Inline-`links:`-Reste und führt doppelte `links:`-Blöcke im YAML-Frontmatter zusammen | `python fix_duplicate_links.py [vault_path]` — **Schreibt direkt** |
| `fix_floating_links.py` | Verschiebt verwaiste Frontmatter-Listeneinträge (`- '[[...]]'` ohne Schlüssel) unter `links: related:` | `python fix_floating_links.py [vault_path]` — **Schreibt direkt** |
| `scratch_gen.py` | Historisches Einmal-Skript (FROITZHEIM/Alpentektonik-Generierung) — **nicht produktiv nutzbar** | Enthält einen ungeschlossenen String-Syntaxfehler in Zeile 138; dient nur als Altbestand |

### 3.3 Templater-Desktop-Brücken (`99-System/Templater-Skripte/`)
- `run_cleanup.js`: Führt per `execFile` `.venv\Scripts\python.exe 99-System/Skripte/cleanup_temp.py --force` aus; ausgelöst über [[70-Meta/Templates/Action - Vault Cleanup|Action - Vault Cleanup]].
- `run_wikizip.js`: Führt `.venv\Scripts\python.exe 99-System/Skripte/wiki-zip.py` aus; ausgelöst über [[70-Meta/Templates/Action - Vault Backup (wiki-zip)|Action - Vault Backup (wiki-zip)]].
- **Android-Schutz:** Beide JS-Module prüfen `!tp.obsidian.Platform.isDesktopApp` und brechen auf mobilen Geräten kontrolliert mit einer Obsidian-`Notice` ab, bevor Node-`child_process` aufgerufen wird.

---

## 4. Agenten-Steuerung, Skills & State-Management

### 4.1 Prioritätshierarchie & Konfigurierung (`99-System/Config/`)
1. **Höchste Priorität:** [[99-System/Config/KI-Anweisungen|99-System/Config/KI-Anweisungen.md]] (Format, Zitierpflicht `Q`+`(V)`, `Rel_AI: 1–5`, leeres `Rel_User:`, verschachteltes `links:`, Zeitformat `YYYY-MM-DD hh:mm:ss`, Schutz von `status: confirmed` / `review`).
2. **Nutzerprofil:** [[70-Meta/Nutzerprofil|70-Meta/Nutzerprofil.md]] (fachlicher Hintergrund: Physik & Mathematik).
3. **Workflow- & System-Spezifikationen:** `99-System/Config/` (u. a. [[99-System/Config/YouTube-Playlist-Staging|YouTube-Playlist-Staging.md]], [[99-System/Config/Lernprofil|Lernprofil.md]], [[99-System/Config/System-Skills-Register|System-Skills-Register.md]]), `99-System/Skills/` und `60-PARA/Resources/`.
4. **Kontext aus bestehenden Notizen** (bei Widersprüchen entscheidet die KI nie selbst, sondern unterbreitet dem Nutzer drei Lösungsvorschläge).

*Hinweis zu Altkopien in `70-Meta/`:* Die maßgeblichen, gepflegten Steuerungsdateien liegen ausschließlich in `99-System/Config/` bzw. `99-System/Skills/` (der zentrale Ingest-Skill liegt real unter `99-System/Skills/ZK-ingest.md`, nicht unter `99-System/Config/`).

### 4.2 Skills & Dateityp-Weiche (`99-System/Skills/` & `.opencode/`)
- **Vault-interne Skills:**
  - [[99-System/Skills/ZK-ingest|ZK-ingest.md]]: Sequenzielle Destillation von `10-Raw/Waiting_For_Ingestion/` mit verpflichtendem Duplikat-Gate vorab (`.manifest.json`, `10-Raw/`, `20-Literature/`, [[index]]). Bei exakt gleichem SHA-256-Hash im `.manifest.json` erhält die Warteschlangen-Datei das Präfix `_DELETE_ME_`; die drei Notiz-Templates erzwingen konsequent das verschachtelte `links:`-Schema.
  - [[99-System/Skills/agent-queue|agent-queue.md]]: Direkte Aufnahme von `.gdoc`- und `.md`-Aufträgen aus `99-System/Agent-Queue/` inkl. YAML-Sanitizing, 3-Stufen-Triage (A/B/C), `Konsolidierung_Queue.md`, `Done/`-Archivierung und `Conflict/`-Quarantäne.
  - [[99-System/Skills/wiki-cleanup|wiki-cleanup.md]] & [[99-System/Skills/wiki-zip|wiki-zip.md]] (plus Wrapper `.opencode/command/wiki-zip.md`).
- **Externe System-Skills:** [[99-System/Config/System-Skills-Register|System-Skills-Register.md]] (40 registrierte Agent-Skills unter `C:\Users\Martin Huber\.agents\skills\`, indexiert in `99-System/Config/scratch_skills.json`), u. a. `wiki-lint`, `cross-linker`, `wiki-dedup`, `llm-wiki`, `llmwiki-lerncoach` / Lern-Workflows.
- **Dateityp-Weiche (`ZK-ingest` Abschnitt 1.1):** Enthält eine Datei im Waiting-Ordner `type: system-update` oder `learning-session`, wird sie **nicht** destilliert, sondern direkt als System-/Lernstands-Auftrag im Vault ausgeführt und nach `90-Archive/System-Updates/` verschoben.

### 4.3 Multi-PC-Synchronisation (`/handoff` & `/resume`)
- `.opencode/command/handoff.md` (`/handoff`): Sichert den Sitzungszustand in `99-System/Handoff_Aktuell.md` (`type: session-handoff`, `date`, `source_pc`, `status: open`) mit den vier Pflichtsektionen *Ziel & Kontext*, *Bereits erledigt & verifiziert*, *Offene Punkte & nächster unmittelbarer Schritt* und *Wichtige Hinweise / Stolpersteine*.
- `.opencode/command/resume.md` (`/resume`): Liest auf dem Ziel-PC `99-System/Handoff_Aktuell.md` und [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]], fasst in max. 3 Sätzen zusammen, arbeitet Punkt 3 sofort ab und setzt abschließend `status: done`.

### 4.4 Modell-Triage (`Hydrogen`, `Helium`, `Neon`, `Carbon`, Orchestrator & Denkstufen)
Entsprechend [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]] werden Modellklasse, Orchestrator-Modus (`Neon` / `Carbon`) und Denkstufe (`Low` / `Medium` / `High` / `Extra High`) am Aufgabenprofil ausgerichtet (das frühere `Argon` ist entfallen):

| Modellklasse (Antigravity) | Denkstufe | Geeignete Aufgaben im Vault |
| :--- | :--- | :--- |
| **Helium** *(Fallback: Hydrogen)* | `Low`–`Medium` | Rein mechanische Routineaufgaben (Stufe A), `/handoff`, `/resume`, Dateiverschiebungen, JSON-/Syntax-Checks |
| **Neon** *(Standard; bevorzugt **Orchestrator auf Neon**)* | `Medium`–`High` | Standard-Ingests (`/zk-ingest`), Stufe-B-Patches, kleinere `system-update`-Pakete, Handbuch- & Dokumentationspflege |
| **Carbon** *(bevorzugt **Orchestrator auf Carbon**)* | `High`–`Extra High` | Komplexe Multi-File-Refactorings, Architekturdesign, verlustfreier `ZK-ingest` langer Quellen, tiefes Debugging & Regelkonflikte |

---

## 5. Obsidian & Extended Graph Konfiguration (`.obsidian/`)

Das visuelle Verhalten basiert auf dem Zusammenspiel aus Obsidians Kern-Konfiguration (`.obsidian/graph.json`) und den Plugin-Einstellungen in `.obsidian/plugins/extended-graph/data.json` sowie den ausgelagerten Konfigurationsdateien unter `.obsidian/plugins/extended-graph/configs/` (`Nur Inhalt.json`, `Inhalt mit Quellen.json`):

| Komponente / Key | Verifizierter Ist-Stand | Wirkung |
| :--- | :--- | :--- |
| **Basisfilter (`graph.json`)** | `"search": "-file:/^all_notes/"`, `hideUnresolved: true`, `showTags: false`, `showAttachments: false`, `showOrphans: true` | Blendet `all_notes*`-Dateien und unaufgelöste Links im Standard-Graph aus |
| **State `Default state`** (`id: default-vault`) | `search: "-file:/^all_notes/"`, `localJumps: 2` | Ausgangsansicht (`startingStateID: "default-vault"`) |
| **State `Nur Inhalt`** (`configs/Nur Inhalt.json`) | `search: "(path:50-MOC OR path:40-Permanent OR path:30-Narrative) -file:/^all_notes/"`, `localJumps: 2` | Zeigt ausschließlich verdichtete Wissensebenen ohne Quellen- und Systemordner |
| **State `Inhalt mit Quellen`** (`configs/Inhalt mit Quellen.json`) | `search: "(path:50-MOC OR path:40-Permanent OR path:30-Narrative OR path:20-Literature) -file:/^all_notes/"`, `localJumps: 2` | Nimmt `20-Literature/` als Quellschicht hinzu |
| **Fokus & Nachbarschaft** | `enableFeatures.graph.focus: true`, `enableFeatures.localgraph.focus: true`, `localJumps: 2`, `maxNodes: 2000` | Klick auf einen Knoten hebt die 2-Hop-Nachbarschaft hervor |
| **Farbgruppen (`colorGroups`)** | `path:50-MOC` `#ffa500` · `path:40-Permanent` `#2ecc71` · `path:30-Narrative` `#3498db` · `path:20-Literature` `#9b59b6` · `path:60-PARA` `#1abc9c` | Einheitliche Farbgebung über Kern-Graph und alle 3 Extended-Graph-States |
| **Tiefen-Einfärbung (`colorBasedOnDepth`)** | **Ist-Wert aktuell `true`** (in `data.json` sowie `Nur Inhalt.json` / `Inhalt mit Quellen.json`) | Überschreibt/moduliert Knotenfarben je nach Pfadtiefe; für reine Ordnerfarben muss `colorBasedOnDepth: false` gesetzt werden |

### Sync-Hygiene (Google Drive PC vs. Android)
- `.gitignore` hält maschinenspezifische UI-Zustände und Sync-Artefakte aus dem Git-Repository heraus (`.obsidian/workspace.json`, `.obsidian/workspace-mobile.json`, `.tmp.driveupload/`, `.ttxfolder`, `.DS_Store`, `Thumbs.db`).
- **Dateisperren auf Google Drive:** Unmittelbare Löschungen im gemounteten Drive-Verzeichnis können während laufender Cloud-Synchronisation zu `Operation not permitted`-Fehlern führen (dokumentiert in [[60-PARA/Areas/Vault-Ausbau/Vault-Ausbau|Vault-Ausbau]]). `cleanup_temp.py` erzwingt daher standardmäßig eine 5-Minuten-Schutzfrist (`--min-age 5.0`), und veraltete `.git/index.lock`-Reste werden vor Git-Commits geprüft.
