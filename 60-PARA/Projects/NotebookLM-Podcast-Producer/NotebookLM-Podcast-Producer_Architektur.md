---
type: project-doc
project: notebooklm-podcast-producer
doc_role: architecture
status: auto
created: 2026-12-19 19:00:00
updated: 2026-12-27 15:08:30
tags:
  - meta/project
  - informatik/softwarearchitektur
  - informatik/ki
  - informatik/wissensmanagement
  - u/notebooklm-podcast-producer
links:
  related:
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung]]"
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Audio-Styleguide]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Anki-Styleguide]]"
---

# Architekturerklärung: NotebookLM Podcast Producer

> **Zweck:** Technische Übersicht über das Zusammenspiel von Windows-Aufgabenplanung, Batch-Startern, Python-Pipeline (`D:\`), NotebookLM-Cloud und Google-Drive-Datenstruktur (`G:\`).
> **Zugehörige Projektakten:** KI-Steuerung: [[60-PARA/Projects/NotebookLM-Podcast-Producer|NotebookLM-Podcast-Producer.md]] · Benutzeranleitung: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung|Benutzeranleitung]] · Comic-Styleguide: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide|Comic-Styleguide]] · Audio-Styleguide: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Audio-Styleguide|Audio-Styleguide]] · Anki-Styleguide: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Anki-Styleguide|Anki-Styleguide]]

---

## 1. Systemüberblick & End-to-End-Datenfluss

```mermaid
flowchart TD
    subgraph WIN["Windows 10 (Lokal, D:\\)"]
        SCHED["Aufgabenplanung\nNotebookLM_Podcast_Producer_Daily (03:05)\n+ QuotaResume (dynamisch +10 Min., WakeToRun)"]
        BAT["Batch-Starter\nStart_Nachtlauf.bat / Start_QuotaResume.bat /\nStart_Einmalig.bat / Start_WatchMode.bat"]
        AUTH["Refresh_Login_Auto.bat\n(headless auth refresh + Chrome-Fallback)"]
        PY["podcast_producer.py\n(.venv Python 3.14, asyncio)\n+ config.json"]
        FF["imageio-ffmpeg + mutagen\n(loudnorm, 192 kbps MP3, EasyID3)"]
        TMP["D:\\NotebookLM-Podcast-Producer\\_tmp\\\n& logs\\run_YYYY-MM-DD_HHMM.log"]
    end

    subgraph DRIVE["Google Drive Sync (G:\\Meine Ablage\\NotebookLM_Podcasts\\)"]
        RULES["NotebookLM Podcasts.md\n(Verknüpfung, globale Regeln)"]
        BOOK["Buch-Ordner <PRÄFIX>\\\nQuellen\\ (PDF + Zusatzanweisungen)"]
        STATE[".notebooklm_state.json\n(Notebook-ID & SHA-256-Hashes)"]
        PLAN["plan.json & <PRÄFIX>_Plan.md\n(SS-FF Episodenplan)"]
        SCRIPTS["Skripte\\\n<PRÄFIX> SS-FF <Titel>.md"]
        AUDIO["Audio\\\n<PRÄFIX> SS-FF <Titel>.mp3"]
        COMICS["Comics\\\n<PRÄFIX> SS-FF <Titel>.pdf"]
        VIDEOS["Videos\\\n<PRÄFIX> SS-FF <Titel>.mp4"]
        MATRIX["<PRÄFIX>_Uebersicht.md\n(Status-Matrix Audio + Comic + Video)"]
    end

    subgraph CLOUD["Google NotebookLM Cloud (Profil: HuberM22-Literatur)"]
        NB["Notebook [PodcastProducer] <PRÄFIX>\n(PDFs + Regeln + temp. Skript-Quellen)"]
        CHAT["Chat-API (client.chat.ask)\nPhase 1: Plan · Phase 2: 3er-Skript-Batch\nPhase 3: Trigger Native Comic"]
        AOV["Audio Overview API (generate_audio)\nPhase 3: DEEP_DIVE, LONG, de"]
        COM["Native Comic (Type 12 via Chat-Prompt)\noder Slide-Deck-Fallback, PDF"]
        VID["Video Overview API (generate_video)\nPhase 3: EXPLAINER, AUTO_SELECT, de"]
    end

    SCHED --> BAT
    BAT -->|"bis 60 s auf G:\\ warten"| AUTH
    AUTH -->|"Session-Cookies verifiziert"| PY
    RULES -.->|"SHA-256 Sync"| PY
    BOOK -->|"PDFs + Overrides"| PY
    STATE <--> PY
    PY -->|"Phase 0: Quellen & Regeln"| NB
    NB <--> CHAT
    CHAT -->|"Phase 1: JSON-Plan"| PLAN
    CHAT -->|"Phase 2: Dialog-Skripte"| SCRIPTS
    SCRIPTS -->|"temp. SKRIPT_AKTUELL_*"| NB
    NB --> AOV
    CHAT --> COM
    NB --> VID
    AOV -->|"Download .m4a"| TMP
    COM -->|"Download .pdf (item[38][3])"| TMP
    VID -->|"Download .mp4"| TMP
    TMP --> FF
    TMP -->|"copyfile + replace"| COMICS
    TMP -->|"copyfile + replace"| VIDEOS
    FF -->|"atomares Replace"| AUDIO
    PY --> MATRIX
    PY -->|"Logs & Temp"| TMP
```

### Bewusste Drei-Laufwerks-Trennung

| Laufwerk | Rolle im System | Grund |
| :--- | :--- | :--- |
| **`D:\`** (~98 GB frei) | Code, `.venv`, `_tmp\`, `logs\` **+ Google-Drive-Cache** | Entlastet `C:\` dauerhaft; seit 27.12.2026 liegt auch der lokale Google-Drive-Cache auf `D:\` (`G:\` meldet ~93,5 GB frei). |
| **`C:\`** (~0,3 GB frei) | Windows | Durch Verlegung des Drive-Caches nach `D:\` kein Sync-Engpass mehr. |
| **`G:\`** (Google Drive Sync) | Buchquellen, Regeln, Pläne, Skripte, MP3s, Obsidian-Vault | Automatische Cloud-Synchronisation; keine `.venv`-, `_tmp`- oder Code-Artefakte im Sync. |

---

## 2. Software-Komponenten (`D:\NotebookLM-Podcast-Producer\`)

| Datei / Ordner | Technologie | Aufgabe | Aufruf / Trigger |
| :--- | :--- | :--- | :--- |
| `podcast_producer.py` | Python 3.14 (~650 Zeilen, `asyncio`, `notebooklm-py 0.8.7`) | Schlanker Orchestrator & CLI: Phasen 0–2, rollende 3er-Batches (Skript → Audio/Comic/Video → **Lernmaterialien direkt je Batch** + AnkiConnect-Nachzug am Buchende) | Aufgerufen durch `.bat`-Starter oder direkt per PowerShell |
| `common.py` | Python 3.14 (~130 Zeilen) | Gemeinsame Basis-Helfer: Pfade (`System\`, `Skripte\`, `Begleitdokumente_MD\`), `SS-FF`-IDs, atomares Schreiben/Cross-Drive-Copy, JSON-Extraktion, Styleguide-Bereinigung | Importiert durch alle Projektmodule |
| `book_config.py` | Python 3.14 (~450 Zeilen, Pydantic, `python-docx`) | `config.json`, gruppierte `Zusatzanweisungen.txt` (6 Gruppen, `[ANKI-ANWEISUNGEN]`-Isolation, Roundtrip-Formatter), idempotente `migrate_book_system_layout()`, Skript-Parser & Status-Matrix | Importiert durch `podcast_producer.py` und `media_batch.py` |
| `nlm_runtime.py` | Python 3.14 (~380 Zeilen) | Auth-Refresh, Quota-Abfrage (`get_usage()`), `KeepSystemAwake`, `DriveUnavailableError` (60-s-Standby-Wait), `QuotaResume`-Task (`scripts\Start_QuotaResume.bat`) sowie einheitliche `RunOptions` & `MediaBudget` | Importiert durch `podcast_producer.py` und `media_batch.py` |
| `media_batch.py` | Python 3.14 (`imageio-ffmpeg`, `mutagen`) | Phase-3-Medien-Batch: Audio Immersive (Wire-Code `6`, `audio_immersive_timeout_seconds: 3600 s`), Comic Native Type 12 (+ Slide-Deck-Fallback), Video (`generate_video`), **Job-Tracking & Cloud-Recovery (`System\pending_jobs.json`)**, FFmpeg-MP3-Postprocessing & Cross-Drive-sichere Speicherung (Edge-TTS entfernt) | Importiert durch `podcast_producer.py` |
| `audio_director.py` | Python 3.14 (~1.180 Zeilen, Pydantic, `asyncio`) | Phase-3-Audio-Regie: Styleguide-Bereinigung (`[STYLEGUIDE]_AUDIO_REGELN`), Serien-Kontext aus `System\plan.json`, persistentes Format-Logbuch, Anti-Schema-Rotation (6 Leitformate + **8 Anti-Monotonie-Achsen**), 17-Punkte-Linter inkl. 2 Retries & Rotations-Fallback | Importiert durch `media_batch.py` bei `audio_use_director: true` |
| `comic_compiler.py` | Python 3.14 (~1.235 Zeilen, Pydantic, `asyncio`) | 3-Stufen-Comic-Pipeline: Styleguide-Bereinigung (`[STYLEGUIDE]_COMIC_REGELN`), Visual Bible & Episoden-Signaturen, Comic-Format-Logbuch, **10-Achsen Anti-Monotonie**, 3-Akt-Compiler, `lint_storyboard()` inkl. 2 Retries | Importiert durch `media_batch.py` bei `comic_use_narrative_compiler: true` |
| `learning_materials.py` | Python 3.14 (Pydantic v2, `Pillow 13.0`, `genanki`, `yt-dlp`, `google-api-python-client`) | 4-Tab-Lernmaterial-Pipeline (pro 3er-Batch, Backfill & resumables `--upgrade-learning` via `force_reupgrade`): Call A (`Schnell-Wiederholung` + Bloom-L2-Anki + 4 Query-Listen + Linter), **YouTube 10+10** (API v3 + `yt-dlp`-Fallback + 2-stufiger Visuell-Filter inkl. Hörgeschichte/Gute-Nacht/3-Frame-Detektor + Nicht-Latein-Filter), **OpenAlex-Fachartikel 10+10** (Pass 0 OA-Übersichtsartikel `is_review`/`PDF/REV` → Pass 1 OA → Pass 2 Paywall-Fallback, Paywall mit `[Paywall]`), 4 kompakte Kuratierungs-Calls (≤ 2.300 Zeichen), 4 Tab-Markdowns in `System\Begleitdokumente_MD\`, **Multi-Subdeck-`.apkg`** & **Add-Only AnkiConnect** | Importiert durch `podcast_producer.py` |
| `gdoc_sync.py` | Python 3.14 (Google Docs API v1 + Drive API v3, OAuth2) | Synchronisiert `System\learning_materials.json` pro Buch in **ein** natives **4-Tab-Google-Doc (Option A)**: `Schnell-Wiederholung`, `YouTube-Vertiefung`, `Fachartikel`, `Anki-Fragen` (semantisches Titel-Matching, erzwungene Tab-Reihenfolge, ohne `HEADING_3`, fett-kursive schieferblaue `topic_group`-Untergruppen, UTF-16-Index-Arithmetik, **1-s-Chunk-Throttling** gegen API-Write-Limits) | Aufgerufen durch `learning_materials.py` oder via `Login_GoogleDocs.bat` |
| `config.json` | JSON (61 Parameter) | Zentrale Konfiguration (Edge-TTS entfernt; **alle Slide-Deck-Comic-Parameter & Infrastruktur-Defaults beibehalten**; inkl. `audio_immersive_timeout_seconds: 3600`, YouTube-10+10-/Visuell-Filter- und OpenAlex-Fachartikel-Parametern) | Gelesen beim Programmstart durch `load_config()` |
| `Start_Einmalig.bat` | Windows Batch (UTF-8) | Manueller Einmallauf inkl. `scripts\Refresh_Login_Auto.bat` | Doppelklick durch Benutzer |
| `Login_NotebookLM.bat` | Windows Batch (ohne `pause`) | Manueller interaktiver Browser-Login (`notebooklm.exe login --browser chrome`) | Manuell bei abgelaufenen Cookies |
| `Login_GoogleDocs.bat` | Windows Batch (`pause` am Ende) | Einmaliger OAuth2-Login für Google Docs/Drive API und sofortiger Sync aller vorhandenen `learning_materials.json` | Einmalig nach Ablegen von `google_credentials.json` |
| `scripts\` | 3 interne Batch-Dateien | `Start_Nachtlauf.bat` (03:05 Uhr, 150 Min. wach), `Start_QuotaResume.bat` (dynamischer `QuotaResume`-Task), `Refresh_Login_Auto.bat` (`Start_WatchMode.bat` entfernt) | Windows-Aufgabenplanung / `Start_Einmalig.bat` |
| `tests\test_pipeline.py` | Python `unittest` (18 Tests, ~0,5 s) | Offline-Testsuite für `common`, `book_config`, `nlm_runtime`, `media_batch` (`pending_jobs.json`, Recovery-Status, Timeout/Config), YouTube-Visuell-Filter (`Pillow`), OpenAlex-Klassifikation, 4-Tab-Option-A-Builder, Linter, Multi-Subdeck-`.apkg` & `gdoc_sync` | `python -m unittest discover -s tests -v` |
| `AGENTS.md` | Markdown | Projektbrücke für KI-Sessions in `D:\NotebookLM-Podcast-Producer` (Vault-Links, Scope-Lock, Change-Trigger-Matrix) | Automatisch von KI-Agenten gelesen |
| `README.md` | Markdown | Kurze lokale Projektbeschreibung | Menschliche Erstorientierung |
| `.venv\` | Python Virtualenv | Isolierte Paketumgebung inkl. `notebooklm.exe` | Durch alle `.bat`-Dateien |
| `_tmp\` | Temporärordner | Ziel für `TMP` / `TEMP` / `tempfile.tempdir` (`.m4a`-Downloads, `ffmpeg`-Zwischen-MP3s) | Laufzeit von `podcast_producer.py` |
| `logs\` | Textlogs (UTF-8) | Zeitstempel-Protokolle (`run_YYYY-MM-DD_HHMM.log`) jedes Nachtlaufs | `Start_Nachtlauf.bat` |

---

## 3. Google-Drive-Struktur & Dateikarte (`G:\Meine Ablage\NotebookLM_Podcasts\`)

```text
G:\Meine Ablage\NotebookLM_Podcasts\          [Drive-Ordner-ID: 10db31frq19uNKJ8tu7AX-uGRosZX-wCX]
├── NotebookLM Podcasts.md                     [Verknüpfung -> Drive-Datei-ID: 14AF-r0ZB9zOwD2uA3bOBKGpgMk5B4KCC]
├── KarlIV\
│   ├── Zusatzanweisungen.txt                  [Auto-Vorlage: [EINSTELLUNGEN] + [ZUSATZANWEISUNGEN] + [ANKI-ANWEISUNGEN]]
│   ├── KarlIV - Begleitdokument.gdoc          [Echtes 4-Tab-Google-Doc auf Google Drive (Option A)]
│   ├── KarlIV_Uebersicht.md                   [Status-Matrix Audio + Comic + Video + Begleitdoc + Anki]
│   ├── Quellen\                               [PDF(s) + optionale weitere Zusatzanweisungen]
│   ├── Audio\
│   │   └── KarlIV SS-FF <Titel>.mp3           [Fertige MP3s, 192 kbps / 44.1 kHz / loudnorm]
│   ├── Comics\
│   │   └── KarlIV SS-FF <Titel>.pdf           [Native Type-12-Comics via Chat-Prompt]
│   ├── Videos\
│   │   └── KarlIV SS-FF <Titel>.mp4           [Erklärvideos via generate_video (EXPLAINER)]
│   ├── Anki\
│   │   └── KarlIV_Anki.apkg                   [Hauptdeck NotebookLM::KarlIV + Unterdecks je Episode]
│   └── System\                                [Interne Workflow-Dateien & Zwischenartefakte]
│       ├── .notebooklm_state.json             [Notebook-ID, Quellen- & Regel-SHA-256-Hashes]
│       ├── pending_jobs.json                  [Laufende/getimeoutete Cloud-Jobs zur Recovery]
│       ├── plan.json & KarlIV_Plan.md         [Serienplan, SS-FF]
│       ├── Skripte\                           [Dialog-Skripte, zweistellige Nummerierung]
│       ├── Comics_Storyboards\                [Gelintete JSON-Storyboards]
│       ├── Begleitdokumente_MD\               [Lesbare Markdown-Backups der 4 Tabs]
│       ├── visual_bible.json                  [Figuren-, Orts-, Farb- & Requisiten-Anker]
│       ├── episode_signatures.json            [3-Zeilen-Signaturen für Cross-Callbacks]
│       ├── comic_format_log.json & *_Comic_Formatlogbuch.md
│       ├── audio_format_log.json & *_Audio_Formatlogbuch.md
│       ├── learning_materials.json            [Kanonische Quelle für alle 4 Tabs + Anki]
│       └── gdoc_state.json                    [Document-ID, Tab-IDs & letzter Sync-Hash]
├── Griechen\
└── WerWirWaren\
```

| Datei / Artefakt | Format / Inhalt | Funktion | Erzeugt / Gepflegt durch |
| :--- | :--- | :--- | :--- |
| `NotebookLM Podcasts.md` | Markdown (Drive-Shortcut `13LhpNTv52Dg7_TQ8tE22WYly5bwzA64p`) | Globale Systemanweisung (Single Source of Truth für Tonalität, Monolog-Verbot, Leitfragen, Takeaways, Ort/Zeit, `SS-FF`-Schema) | Benutzer / KI; via SHA-256 automatisch synchronisiert |
| `<PRÄFIX>\Zusatzanweisungen.txt` | Klartext-Datei mit `[EINSTELLUNGEN]` (`book_enabled = false`, `key =   # Optionen`) + `[ZUSATZANWEISUNGEN]` | Wird automatisch je Buchordner angelegt (`ensure_book_override_template`). `book_enabled = false` pausiert neue Bücher bis zur manuellen Freigabe auf `true` (CLI-Override: `--force`). Leere Werte hinter `=` belassen den Standard aus `config.json`; eingetragene Werte überschreiben lokal (`load_book_config_overrides`). Freitext unter `[ZUSATZANWEISUNGEN]` wird per SHA-256 als `ZUSATZANWEISUNGEN_HOEHERE_PRIORITAET` synchronisiert (leerer Block wird nicht hochgeladen) | Auto-Anlage durch `podcast_producer.py` / Pflege durch Benutzer |
| Weitere Zusatzanweisungen | `.gdoc`, `.docx`, `*anweisung*/*.txt/*.md` | Alternative höherpriorisierte Zusatzregeln für genau ein Buch | Benutzer (optional) |
| `System\.notebooklm_state.json` | JSON | Speichert `notebook_id` sowie SHA-256-Hashes der hochgeladenen PDFs, globalen Regeln und Overrides (verhindert Doppel-Uploads) | `podcast_producer.py` |
| `System\pending_jobs.json` | JSON | Persistiert jede gestartete `(episode_id, slot, kind, task_id, nb_id, out_path)` sofort atomar; verhindert Doppel-Generierungen nach Timeouts/Abbrüchen und ermöglicht Download fertiger Cloud-Artefakte auch bei erschöpftem Kontingent | `media_batch.py` / `podcast_producer.py` |
| `System\plan.json` | Pydantic-validiertes JSON (`PodcastPlan`) | Kanonische Liste aller Folgen (`episode_id` durch `field_validator` via `format_episode_id()` auf `SS-FF` normiert) | Phase 1 (`run_phase1_notebooklm`) |
| `System\<PRÄFIX>_Plan.md` | Markdown | Menschenlesbare Übersicht von Titel und `focus_topics` je Folge | Phase 1 |
| `System\Skripte\<PRÄFIX> SS-FF <Titel>.md` | Markdown (`=== FOLGE: SS-FF | ... ===`, `SPRECHER_A:`/`B:`, `=== ENDE FOLGE ===`) | Ausformuliertes akademisches Streitgespräch (Ziel: 2.500–3.000 Wörter) | Phase 2 |
| `Audio\<PRÄFIX> SS-FF <Titel>.mp3` | MP3 (`192 kbps`, `44.1 kHz`, EBU R128, `EasyID3`) | Finales Audio-Overview mit gesetzten ID3-Tags (`title`, `album`, `artist`, `genre`) | Phase 3 |
| `Comics\<PRÄFIX> SS-FF <Titel>.pdf` | PDF (ca. 14 Seiten, ~80–90 MB) | Langer illustrierter Sachcomic (Native Type 12 per Chat-Prompt, Fallback: `generate_slide_deck`) auf derselben Quellenbasis wie Audio | Phase 3 (`run_media_batch_notebooklm`) |
| `Videos\<PRÄFIX> SS-FF <Titel>.mp4` | MP4 (~70–100 MB) | Langes Erklärvideo (`EXPLAINER`, `AUTO_SELECT`, `de`) zum Episoden-Skript + Buch-PDF | Phase 3 (`run_media_batch_notebooklm`) |
| `<PRÄFIX>_Uebersicht.md` | Markdown-Tabelle | Status-Übersicht (Folge, Titel, Wörter, Skript-Quelle, Audio-Dateiname, `Audio`, `Comic`, `Video`, `Begleitdoc`, `Anki`) | Phase 4 (`write_overview_matrix`) |
| `System\learning_materials.json` | Pydantic-validiertes JSON | Single Source of Truth für Schnell-Wiederholung, YouTube-Videos (10+10, `topic_group`), OpenAlex-Fachartikel (10+10, `access_type`, `is_paywalled`, `topic_group`) und Anki-Karten aller Folgen | `learning_materials.py` |
| `Anki\<PRÄFIX>_Anki.apkg` | Anki-Paket (`genanki`, SQLite/ZIP) | Deterministische Karten mit stabilen GUIDs (`prefix::ep_id::card_id`), Tags `level::ueberblick` / `level::detail`, `folge::SS-FF`, `bloom::l2`/`l1`, `thema::...`, optional `typ::jahreszahl` | `learning_materials.py` |

---

## 4. Pipeline-Phasen, Parallelisierung & Fehlerresilienz

### 4.1 Die 4 Phasen im rollenden Mini-Batch
Anstatt erst alle 30+ Skripte und dann alle Audios zu erstellen, verarbeitet `process_book_folder()` Folgen in **rollenden Batches** (Größe gesteuert durch `max_parallel_audios` = `3`):

1. **Phase 0 — Buch-Overrides, `book_enabled`-Gate, Quota-Vorabcheck & Regel-Sync (`ensure_book_override_template`, `load_book_config_overrides`, `query_notebooklm_quota_reset`, `ensure_notebook_and_sources`):**
   - Legt `Zusatzanweisungen.txt` automatisch mit `book_enabled = false` an, falls im Buchordner noch keine existiert (`newly_created=True` → Hinweis im Log, sofortiges Überspringen ohne NotebookLM-Upload). Bestehende Bücher mit `book_enabled = false` werden ebenfalls pausiert (außer bei `--force`).
   - Mischt gesetzte Werte aus `[EINSTELLUNGEN]` (bzw. abwärtskompatibel YAML-Frontmatter in Altdateien) über die globale `config.json` (`book_cfg = {**cfg, **book_overrides}`).
   - Prüft vor dem ersten NotebookLM-Upload via `client.settings.get_usage()` den aktuellen `FIVE_HOUR`- und `WEEKLY`-Kontingentstand (löst bei erschöpftem Limit sofort `AudioQuotaExceededError` aus).
   - Verknüpft oder erzeugt `[PodcastProducer] <PRÄFIX>` in NotebookLM.
   - Gleicht Buch-PDFs, `NotebookLM Podcasts.md` und inhaltlichen Freitext aus `[ZUSATZANWEISUNGEN]` (leere Vorlagen werden übersprungen) per SHA-256 gegen `.notebooklm_state.json` ab; geänderte Dateien werden automatisch ersetzt.
   - Konfiguriert den Notebook-Chat (`ChatGoal.CUSTOM`, `ChatResponseLength.LONGER`).
2. **Phase 1 — Serienplanung (`run_phase1_notebooklm`):**
   - Läuft nur, wenn `plan.json` fehlt.
   - Fordert ein reines JSON-Schema mit zweistelligen IDs (`00-00`, `00-01`, `01-01`, ..., `10-01`) an, validiert via Pydantic (`PodcastPlan` + `format_episode_id()`), speichert `plan.json` und `<PRÄFIX>_Plan.md`.
3. **Phase 2 — Parallele Skripterstellung (`generate_single_script_notebooklm`):**
   - Erzeugt alle fehlenden Skripte des aktuellen Mini-Batches **parallel** (`asyncio.Semaphore(max_parallel_scripts)`, `asyncio.gather`, `2,0 s` Startversatz).
   - **Kompaktes Anti-Redundanz-Prompting (`_build_script_prompt`):** Bereits behandelte Folgen werden kompakt als `ID + Titel` übergeben (gedeckelt auf max. 700 Zeichen), um `ChatError (status 3)` durch zu lange Chat-Anfragen zu vermeiden; zusätzlich greift ein automatischer Kompakt-Retry.
   - Unterschreitet ein Skript `target_words_min` (2.500), fordert die Pipeline bis zu **2× nahtlose Fortsetzungen** an.
4. **Phase 3 — Zeitgleiche Audio-, Comic- & Video-Produktion (`run_media_batch_notebooklm`):**
   - Unmittelbar nach Schritt A (Skripte) lädt der Batch für jede offene Folge **einmalig** eine temporäre Textquelle `SKRIPT_AKTUELL_<PRÄFIX>_<SS-FF>` nach NotebookLM hoch.
   - Startet auf **derselben Quellenbasis** (`[*book_pdf_source_ids, script_src_id]`) je Folge zeitgleich (mit `2 s` Versatz):
     - **Audio (`audio_director.py` + `_generate_audio_dispatch()` + `source_ids`-Isolation):** `audio_source_ids = [Buch-PDF, Skript, [STYLEGUIDE]_AUDIO_REGELN]` (ohne Comic-Styleguide). Bei `audio_use_director: true` plant `plan_audio_direction()` per 1 Chat-Call Leitformat (`!= Vorfolge`), 2–4 Audio-Werkzeuge (`tool_overlap <= 1`), 1–3 geschärfte Schlüsselbegriffe, Einstiegs-Hook, Übergänge, Ein-Satz-Anker, Serien-Brücke (mit `load_series_context()` aus `plan.json`) sowie die **8 Anti-Monotonie-Achsen** (`acoustic_lens`, `host_dynamic`, `pacing_curve`, `opening_archetype`, `conversation_mode`, jeweils `!= Vorfolge`, plus `sound_motif_tag`-Cooldown & `force_subtle`). Übergibt zudem für **alle** Podcast-Arten schnelles Frage-Antwort-Ping-Pong, **atmendes Tempo-Profil**, freundliches Abwägen von Alternativhypothesen, **2–3× Schätz-Mini-Quiz**, **1–2× Hörer-Fragen mit akustischem Trenn-Signal**, interdisziplinäre 3. Stimme (`third_voice_discipline`), reiche Ambience & 5–7 Abschnittstrenner. Prüft deterministisch alle **17 Kriterien** (7 Basis + 2 Immersive + 8 Anti-Monotonie; inkl. 2 Retries / 8-Achsen-Rotations-Fallback) und schreibt `audio_format_log.json` + `<PRÄFIX>_Audio_Formatlogbuch.md`. Bei `audio_use_director: false` ergänzt `format_immersive_guardrail_block()` die kompakten Schutzregeln. Alle 6 Kernregeln behalten stets Vorrang. **`_generate_audio_dispatch()`:** sendet `audio_format: "immersive"` via `NormalizedAudio(format_code=6)` (mit automatischem `DEFAULT`-Längen-Retry und `DEEP_DIVE`-Fallback, Timeout `audio_immersive_timeout_seconds: 3600 s` / 60 Min. Immersive, `900 s` Standard).
     - **Video:** `client.artifacts.generate_video` (`EXPLAINER`, `AUTO_SELECT`, `de`, benutzerdefiniertes Thema über `_build_video_instructions()`, Timeout `1200 s`).
     - **Comic (`comic_compiler.py` + `source_ids`-Isolation):** Bei `comic_use_narrative_compiler: true` kompiliert `compile_comic_storyboard()` in 3 kompakten Akt-Calls (isoliert auf `[Buch-PDF, Skript, [STYLEGUIDE]_COMIC_REGELN]`) das Storyboard-JSON inkl. **10-Achsen Anti-Monotonie (Themen-zuerst Soft-Rotation)**, führt `lint_storyboard()` (inkl. `repeat_override_justifications` ≥ 20 Zeichen für begründbare Themen-Wiederholungen und bis zu 2 Korrektur-Retries) aus, aktualisiert `visual_bible.json`, `episode_signatures.json` sowie `comic_format_log.json` / `<PRÄFIX>_Comic_Formatlogbuch.md`, lädt `COMIC_STORYBOARD_<PRÄFIX>_<SS-FF>` temporär hoch und startet `_start_native_comic_via_chat()` (bzw. Slide-Deck-Fallback) auf `[Buch-PDF, Storyboard, [STYLEGUIDE]_COMIC_REGELN]`. Bei `comic_use_narrative_compiler: false` werden Compiler, Linter, Storyboard-JSON, Visual Bible, Format-Logbuch und Signaturen übersprungen (Direkt-Modus auf `[Buch-PDF, Skript, [STYLEGUIDE]_COMIC_REGELN]`). PDF-Download aus `item[38][3]` (`Timeout 1800 s`).
   - Wartet alle gestarteten Jobs über ein gemeinsames `asyncio.gather` parallel ab.
   - **Audio-Postprocessing:** `.m4a` nach `_tmp\` laden → `ffmpeg` (`loudnorm=I=-16:TP=-1.5:LRA=11`, `44.1 kHz`, `192 kbps` MP3, ohne `pydub`/`ffprobe`) → `EasyID3`-Tags → atomares Replace nach `G:\...\Audio\`.
   - **Comic- & Video-Postprocessing:** Downloads nach `_tmp\` → Cross-Drive-sicheres `shutil.copyfile` in eine Temp-Datei unter `G:\...\Comics\` bzw. `G:\...\Videos\` → atomares `.replace()` auf den Zielnamen.
   - **Cleanup:** Temporäre `SKRIPT_AKTUELL_*`-Quellen werden im `finally:`-Block erst gelöscht, nachdem Audio, Comic und Video komplett heruntergeladen sind.
   - Alternativpfad: Bei `"audio_engine": "edge_tts"` erfolgt lokale Audio-Vertonung; Comics und Videos laufen weiterhin über NotebookLM.
5. **Phase 4 — Übersicht & Resume:**
   - Nach jedem abgeschlossenen Artefakt aktualisiert `write_overview_matrix()` die Datei `<PRÄFIX>_Uebersicht.md` (`Audio`, `Comic`, `Video`).
   - **Resume-Kriterien & Cloud-Recovery (`pending_jobs.json`):** Skripte `> 500 B`, MP3s `> 10 KB`, Comics `> 10 KB` und Videos `> 10 KB` werden übersprungen; fehlende Comics/Videos für Bestandsfolgen (z. B. `KarlIV`) werden automatisch nachproduziert. Jeder gestartete Cloud-Job wird sofort in `System\pending_jobs.json` gesichert. Vor jedem neuen Start (sowie bei erschöpftem Kontingent über `recover_completed_pending_jobs()`) werden offene Cloud-IDs geprüft: `completed (3)` → sofortiger Download ohne Kontingentverbrauch, `in_progress` → weiter abwarten, `failed (4)`/`missing` → Eintrag entfernen und regulär neu erzeugen. Timeouts behalten den Eintrag für den nächsten Lauf.

### 4.2 Automatisierung, Energieverwaltung & Fehlerbehandlung
- **Windows-Aufgabenplanung:** `NotebookLM_Podcast_Producer_Daily` startet täglich `03:05 Uhr` mit `WakeToRun = True`. Auf Netzbetrieb ist `RTCWAKE = 1` aktiviert (`0` im Akkubetrieb). Zusätzlich legt `schedule_quota_resume_task()` bei erschöpftem 5h-Kontingent dynamisch den Einmal-Task `NotebookLM_Podcast_Producer_QuotaResume` (`WakeToRun = True`, `PT4H`, Aktion `Start_QuotaResume.bat`) für `resets_at + quota_reset_buffer_minutes` (`10 Min.`) an; ein sauberer Abschluss entfernt ihn via `clear_quota_resume_task()`.
- **Wachhalten:** `KeepSystemAwake` nutzt Windows `SetThreadExecutionState`, damit der PC während des Laufs und mindestens `150 Min.` (`--min-awake-minutes 150`) nicht in den Standby zurückfällt. Ist ein `QuotaResume`-Task geplant, entfällt die restliche Leerlauf-Wachzeit, damit der PC bis zum Reset schlafen darf.
- **Dreifach entkoppelter Quota-Schutz, 5h-Obergrenze, Wochen-Schutzgrenze & Reset-Erkennung:** `audio_counter` (`max_audios_per_run: 0`), `comic_counter` (`max_comics_per_run: 0`) und `video_counter` (`max_videos_per_run: 0`) tracken Zähler, Limit und `quota_hit` unabhängig; `scan_all_books()` und `--once` prüfen Budget-Ende anhand der CLI-Erlaubnisflags (nicht bloß globaler `config.json`-Defaults), sodass per-Buch-Overrides (`comic_enabled = true` / `video_enabled = true`) stets berücksichtigt werden. `query_notebooklm_quota_reset()` liest `FIVE_HOUR`-/`WEEKLY`-Fenster samt exaktem `resets_at` aus `client.settings.get_usage()` und wertet beide Fenster einheitlich als **Mindest-Restkontingent** aus: **`min_five_hour_quota_remaining_percent`** (`0` % in `config.json`, pro Buch in `Zusatzanweisungen.txt` überschreibbar; Legacy-Alias `max_five_hour_quota_used_percent` wird abwärtskompatibel umgerechnet) sowie **`min_weekly_quota_remaining_percent`** (`0` % in `config.json`, pro Buch überschreibbar). Die Artefakterzeugung startet nur innerhalb beider Grenzen (vor Phase 0, vor jedem Batch in `run_media_batch_notebooklm()` und vor Slide-Deck-Fallbacks). Ist das 5h- oder Wochenkontingent erschöpft bzw. unter seiner Schutzgrenze (und der Reset `<= 8 Tage` entfernt), plant `--once` automatisch den einmaligen Task `NotebookLM_Podcast_Producer_QuotaResume` (`WakeToRun`, `StartWhenAvailable`) für `resets_at + 10 Min.`; bei `WEEKLY` wird zusätzlich `--min-awake-minutes` übersprungen.
- **Laufwerks-Wächter (`DriveUnavailableError` / `ensure_drive_available_async`):** Prüft vor jeder Existenzprüfung, jedem Batch und jedem Schreibvorgang auf `G:\`, ob `base_dir` erreichbar ist. Verschwindet `G:\` mitten im Lauf (z. B. durch ein Google-Drive-Auto-Update), wartet der Wächter bis zu `60 s` und bricht den Lauf danach sauber ab — so werden bestehende Skripte niemals fälschlich als fehlend erkannt und neu erzeugt.
- **Automatischer Mid-Run-Session-Refresh (`is_auth_error` / `refresh_notebooklm_auth_async`):** Erkennt abgelaufene Google-Sessions (`unauthenticated` / `SNlM0e` / `CSRF`) während langer Polling- oder Download-Phasen, erneuert `storage_state.json` serialisiert über `asyncio.Lock` (25-s-Cooldown, headless + Chrome-Fallback) und öffnet automatisch eine frische `NotebookLMClient`-Session in `_wait_and_download_native_comic()`, `_finish_one()` sowie auf Buchebene in `scan_all_books()`.
- **Crash-Lesbarkeit:** UTF-8-Konsole (`PYTHONUTF8=1`), vollständige Tracebacks im Log, Exit-Code `1` bei Fehlern im `--once`-Modus und `pause` in `Start_Einmalig.bat` sowie `Start_WatchMode.bat`.
