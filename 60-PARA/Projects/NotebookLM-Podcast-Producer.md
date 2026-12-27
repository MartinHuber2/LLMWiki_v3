---
type: project
project: notebooklm-podcast-producer
doc_role: ai-control
status: auto
project_status: active
local_repo: "D:\\NotebookLM-Podcast-Producer"
data_dir: "G:\\Meine Ablage\\NotebookLM_Podcasts"
created: 2026-12-18 08:30:00
updated: 2026-12-27 15:08:00
tags:
  - meta/project
  - informatik/softwarearchitektur
  - informatik/ki
  - informatik/wissensmanagement
  - u/notebooklm-podcast-producer
links:
  related:
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Audio-Styleguide]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Anki-Styleguide]]"
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[Home]]"
---

# Projekt: NotebookLM Podcast Producer

> **Zweck:** Vollautomatisierte lokale Produktionspipeline zur schrittweisen Transformation von Sachbüchern (PDFs) in mehrstaffelige, tiefgehende akademische Podcast-Serien auf Deutsch via **NotebookLM** (`notebooklm-py`), `ffmpeg` und Google Drive. Geführt nach dem **Hybrid-3-Dateien-Standard für Softwareprojekte** gemäß [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]].
> **Lokaler Code-Ordner (außerhalb von Google Drive, bewusst auf `D:\`):** `D:\NotebookLM-Podcast-Producer` (inkl. lokalem `.venv`, `_tmp\` und `logs\`).
> **Daten- und Output-Ablage (Google Drive Sync):** `G:\Meine Ablage\NotebookLM_Podcasts` (Drive-Ordner-ID: `10db31frq19uNKJ8tu7AX-uGRosZX-wCX`).
> **Begleitdokumentation für den Benutzer:** [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung|Benutzeranleitung (Workflow & Parameter)]] · [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur|Architekturerklärung (Skripte, Drive & Datenfluss)]] · [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide|Comic-Styleguide (3-Stufen-Pipeline)]] · [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Audio-Styleguide|Audio-Styleguide (Phase-3-Werkzeugkasten)]] · [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Anki-Styleguide|Anki-Styleguide (Bloom-L2 & Tags)]]

---

## 1. Ist-Stand (Implementierte Architektur & Features)

### Architektur & Laufzeitumgebung
- **Lokale Python-Umgebung:** Python 3.14 mit eigenem `.venv` unter `D:\NotebookLM-Podcast-Producer\.venv` (`notebooklm-py[browser]` 0.8.7, `edge-tts`, `imageio-ffmpeg`, `mutagen`, `python-docx`, `pydantic`, `Pillow 13.0`, `genanki`, `yt-dlp`, `google-api-python-client`).
- **Speicherplatz- & Temp-Isolation:** Code, `.venv`, temporäre Audio-Zwischendateien (`_tmp\`), Logs (`logs\`) **und seit 27.12.2026 auch der lokale Cache von Google Drive für Desktop** liegen auf `D:\` (~98 GB frei); `ffmpeg` wird direkt über `imageio-ffmpeg` eingebunden (ohne `pydub` / `ffprobe`).
- **Brücke zum Vault:** Lokale `AGENTS.md` in `D:\NotebookLM-Podcast-Producer` verweist KI-Sessions verbindlich auf alle 3 Vault-Dateien, den Scope-Lock und die Change-Trigger-Matrix.

### Datenstruktur & IDs auf Google Drive (`G:\Meine Ablage\NotebookLM_Podcasts`)
- **Drive-Ordner-ID:** `10db31frq19uNKJ8tu7AX-uGRosZX-wCX`
- **Zentrale Systemanweisung:** `NotebookLM Podcasts.md` (Single Source of Truth für alle Produktionsregeln; Drive-Datei-ID `14AF-r0ZB9zOwD2uA3bOBKGpgMk5B4KCC`, Verknüpfungs-ID `13LhpNTv52Dg7_TQ8tE22WYly5bwzA64p`; über SHA-256-Hash in `.notebooklm_state.json` automatisch mit jedem NotebookLM-Notebook synchronisiert).
- **Pro Buch ein Serien-Ordner** (`<PRÄFIX>\`, z. B. `KarlIV\`, `Griechen\`, `UrsprungLeben\`, `WerWirWaren\`):
  - `Zusatzanweisungen.txt` (Auto-Vorlage in jedem Buchordner via `ensure_book_override_template()`): Klartextdatei mit `[EINSTELLUNGEN]` (`key =   # Optionen`, leer = Standard aus `config.json`) für lokale Produktions-Schalter (`load_book_config_overrides()` → `book_cfg`), `[ZUSATZANWEISUNGEN]` für höherpriorisierten Freitext (per SHA-256 in `state["override_hashes"]` synchronisiert) und `[ANKI-ANWEISUNGEN]` für buchspezifische Anki-Regeln. Erste Zeile ist **`book_enabled = false`** — neue Bücher werden automatisch pausiert angelegt und starten erst nach manueller Freigabe auf `true` (oder CLI-Flag `--force`). Leere Freitext-Vorlagen werden nicht nach NotebookLM hochgeladen.
  - `Quellen\` (Buch-PDFs sowie optionale weitere Zusatzanweisungen `.gdoc`/`.docx`/`*anweisung*.md/.txt` mit **höherer Priorität** als `NotebookLM Podcasts.md`; lose PDFs im Buchordner werden automatisch hierher verschoben).
  - `Audio\`: fertige MP3s (`192 kbps`, `44.1 kHz`, EBU-R128-`loudnorm`, `EasyID3`-Tags via `mutagen`) nach dem Schema `<PRÄFIX> SS-FF <Titel>.mp3`.
  - `Comics\`: lange native Sachcomics (`<PRÄFIX> SS-FF <Titel>.pdf`, NotebookLM Type 12 per Chat-Prompt mit automatischem Slide-Deck-Fallback).
  - `Videos\`: lange Erklärvideos (`<PRÄFIX> SS-FF <Titel>.mp4`, NotebookLM `generate_video`, `EXPLAINER`, `AUTO_SELECT`, `de`).
  - `Anki\`: deterministisches Anki-Paket pro Buch (`<PRÄFIX>_Anki.apkg`, Hauptdeck `NotebookLM::<PRÄFIX>` mit **Unterdecks je Episode** `NotebookLM::<PRÄFIX>::<SS-FF> <Titel>`, stabile Note-GUIDs; Add-Only Live-Sync via AnkiConnect inkl. verlustfreier `changeDeck`-Einsortierung).
  - `<PRÄFIX>_Uebersicht.md`: laufend aktualisierte Status-Matrix aller Folgen (Spalten `Audio`, `Comic`, `Video`, `Begleitdoc`, `Anki`).
  - `System\` (automatisch via `migrate_book_system_layout()` angelegt & gepflegt): alle internen Workflow-Dateien & Zwischenartefakte — `.notebooklm_state.json`, `pending_jobs.json` (Job-Tracking & Cloud-Recovery), `plan.json` & `<PRÄFIX>_Plan.md`, `Skripte\`, `Comics_Storyboards\`, `Begleitdokumente_MD\` (lesbare Markdown-Backups der 4 Begleitdokument-Tabs), `visual_bible.json`, `episode_signatures.json`, `comic_format_log.json` & `<PRÄFIX>_Comic_Formatlogbuch.md`, `audio_format_log.json` & `<PRÄFIX>_Audio_Formatlogbuch.md`, `learning_materials.json` und `gdoc_state.json`.

### Produktions-Pipeline (`podcast_producer.py` & `config.json`)
- **Zweistellige Nummerierung (`SS-FF`):** Zentrale Hilfsfunktion `format_episode_id()` + `@field_validator("episode_id", mode="before")` in `EpisodePlan` normalisieren alle Episoden-IDs deterministisch auf zweistelliges Format (`00-00`, `01-01`, `01-10`, `10-01`, `12-01`).
- **Phase 1 & 2 (Planung & Skripterstellung via NotebookLM):**
  - Erstellt/verknüpft je Buch ein Notebook (`[PodcastProducer] <PRÄFIX>`), lädt PDF(s), `NotebookLM Podcasts.md` sowie eventuelle Zusatzanweisungen hoch und erzeugt `plan.json` (Pydantic-validiert).
  - Generiert je Folge ein 2.500–3.000-Wörter-Streitgespräch (inkl. bis zu 2 automatischen Fortsetzungen bei Kürzung) mit strikten Regeln: **Monolog-Verbot & Frage-Antwort-Stil** (max. 1–3 kurze Sätze pro Turn, 60–100 dichte Sprecherwechsel), direkte Anrede, freundliches & humorvolles Gesprächsklima mit kritischen Gegenfragen und plausiblen Alternativhypothesen, **keine Quellenerwähnung**, **Ort & Zeit** (Jahreszahlen/Epochen), **>= 3 Leitfragen am Beginn** und **>= 3 Takeaway-Schlüsselmessages am Ende**.
  - **Kompaktes Anti-Redundanz-Prompting (`_build_script_prompt`):** Begrenzt bereits behandelte Folgen auf kompakte `ID + Titel`-Einträge (max. 700 Zeichen) plus automatischen Kompakt-Retry bei `ChatError (status 3)`.
- **Phase 3 & 4 (Zeitgleiche Audio-, Comic- & Video-Batches & Resume):**
  - Verzahnte Verarbeitung in **rollenden 3er-Batches (`max_parallel_scripts: 3`, `max_parallel_audios: 3`)**: fehlende Skripte **parallel** mit 2-s-Versatz über `asyncio.Semaphore` + `asyncio.gather` erzeugen → temporäre Skript-Quelle (`SKRIPT_AKTUELL_*`) je Folge **einmalig** hochladen → in `run_media_batch_notebooklm()` auf derselben Quellenbasis (Buch-PDF + Skript) **zeitgleich** starten:
    - **Audio (Phase 3 — Immersive + Audio-Werkzeugkasten via `audio_director.py`):** Neuer globaler Standard `audio_format: "immersive"` (**Wire-Code `6`**, direkter Aufruf über `NormalizedAudio` in `_generate_audio_dispatch()`, mit automatischem `DEFAULT`-Längen-Retry und `DEEP_DIVE`-Fallback, Timeout `audio_immersive_timeout_seconds: 3600 s` / 60 Min. Immersive, `900 s` Standard). Greift **ausschließlich in Phase 3** (`Skripte/*.md` bleiben unveränderter Fact-Layer). Bei `audio_use_director: true` plant `plan_audio_direction()` per 1 kompaktem Chat-Call Leitformat (`!= Vorfolge`), 2–4 Audio-Werkzeuge, 1–3 Schlüsselbegriffe, Einstiegs-Hook, Übergänge, Ein-Satz-Anker, Serien-Brücke sowie **8 Anti-Monotonie-Achsen** (17-Punkte-Linter inkl. 2 Retries & Rotations-Fallback; `audio_format_log.json` + `<PRÄFIX>_Audio_Formatlogbuch.md`).
    - **Video:** `generate_video` (`EXPLAINER`, `AUTO_SELECT`, `de`, ausführliches Episoden-Skript + Kernregeln via `_build_video_instructions()`, Timeout `1200 s`).
    - **Comic (Ausbaustufe A — 3-Stufen-Pipeline via `comic_compiler.py`):** 3 kompakte Akt-Calls + `lint_storyboard()` (**10-Achsen Anti-Monotonie, Themen-zuerst Soft-Rotation**), `Comics_Storyboards\`, `visual_bible.json`, `episode_signatures.json`, `comic_format_log.json` + `<PRÄFIX>_Comic_Formatlogbuch.md`. Standard `comic_mode: "chat_prompt"` → **nativer NotebookLM-Comic (Artifact Type 12)** mit Slide-Deck-Fallback (Timeout `1800 s`).
  - Dreifach entkoppelte Tageslimits & Quota-Status (`audio_counter`, `comic_counter`, `video_counter`, alle aktuell `0` = unbegrenzt). Exakte Reset-Erkennung via `client.settings.get_usage()` mit einheitlichen Mindest-Restkontingenten (`min_five_hour_quota_remaining_percent`, `min_weekly_quota_remaining_percent`) und automatischer Planung des Windows-Tasks `NotebookLM_Podcast_Producer_QuotaResume` (`WakeToRun = True`).
  - Lückenloses **Resume & Cloud-Job-Recovery (`System\pending_jobs.json`):** Jeder gestartete NotebookLM-Job wird sofort atomar in `System\pending_jobs.json` persistiert. Vor jedem Neustart (und auch bei erschöpftem Kontingent) prüft die Pipeline offene IDs gegen NotebookLM: `COMPLETED` → sofort herunterladen (0 Kontingentverbrauch), `IN_PROGRESS` → weiter abwarten, erst bei `FAILED`/`missing` neu erzeugen.
  - **Standby-Drive-Wächter direkt in Python:** `scan_all_books()` wartet beim Start automatisch bis zu `60 s` auf `G:\` (`ensure_drive_available_async`).
- **Lernmaterialien (4-Tab-Begleitdokument Option A, YouTube 10+10 visuell, Fachartikel 10+10 & Anki — `learning_materials.py` & `gdoc_sync.py`):**
  - Pro Buch ein gemeinsames **4-Tab-Google-Doc** (`<PRÄFIX> - Begleitdokument`, **Option A**: **Tab 1** `Schnell-Wiederholung`, **Tab 2** `YouTube-Vertiefung`, **Tab 3** `Fachartikel`, **Tab 4** `Anki-Fragen`), chronologisch gegliedert mit `H2`-Überschrift je Folge (`SS-FF Titel`) und **ohne `HEADING_3`** (thematische Untergruppen `topic_group` als fett-kursive, schieferblaue Normaltext-Zeilen). Kanonisch lokal in `System\learning_materials.json` + 4 Tab-Markdowns unter `System\Begleitdokumente_MD\` gespeichert. Sync via Google Docs API v1 + Drive API v3 (`gdoc_sync.py`, semantisches Titel-Matching, erzwungene Tab-Reihenfolge, UTF-16-sichere Indizes, 1-s-Pause zwischen `batchUpdate`-Chunks).
  - **YouTube-Kuratierung (10 Kern + 10 Vertiefung & Blind Spots, 2-stufiger Visuell-Filter):** Primär YouTube Data API v3 (`youtube_api_key`), automatischer Fallback/Ergänzung via `yt-dlp`. **Stufe 1:** Metadaten-Filter (`is_audio_only_youtube_metadata`: schließt Podcasts, Hörbücher, Hörgeschichten, Gute-Nacht-Geschichten, Radio/DLF/WDR 5, `- Topic`, *for sleep* sowie fremde Schriftsysteme aus). **Stufe 2:** paralleler 3-Frame-Standbild-Detektor (`Pillow 13.0`, `i.ytimg.com/vi/{id}/1..3.jpg`, `max_mad < 8.5` / `avg_mad < 5.5`, Fail-Open). Zwei kompakte Kuratierungs-Calls (`<= 2.300` Zeichen) wählen bis zu `10` Kern- + `10` Vertiefungs-/Blind-Spot-Videos inkl. `topic_group`.
  - **Fachartikel-Kuratierung (10 Kern + 10 Vertiefung & Blind Spots via OpenAlex API):** Kostenlos und ohne API-Key; schließt Wikipedia/Wikidata, Paratext, Errata und Datasets hart aus. **Priorität:** Open-Access-PDFs (`oa_pdf`) und OA-Web bevorzugt (**ohne Sonder-Kennzeichnung**), innerhalb jeder Zugangsstufe **Übersichtsartikel (`is_review` / `PDF/REV`, Pass 0 `type:review`)** vor engen Einzelstudien; Paywall-Artikel (`is_paywalled: true`, DOI/Verlagslink) nur als Fallback und klar mit **`[Paywall]`** markiert. Zwei kompakte Kuratierungs-Calls (`<= 2.300` Zeichen) wählen ausschließlich reale OpenAlex-IDs inkl. `topic_group`, deutscher Kurzzusammenfassung und Relevanz-/Blind-Spot-Bezug.
  - **Anki-Karten (`.apkg` + AnkiConnect Add-Only + Episoden-Unterdecks):** Globaler Styleguide (`NotebookLM-Podcast-Producer_Anki-Styleguide.md`, primär Bloom-Stufe 2, max. 1–2 Jahreszahl-Fragen nur für Schlüsselereignisse) + buchspezifischer Override-Abschnitt `[ANKI-ANWEISUNGEN]` in `Zusatzanweisungen.txt`. Deterministischer Linter prüft Anzahl, Bloom-2-Quote (`>= 65 %`), Jahreszahlen-Limit und Quellen-Verbot. Ausgabe in **Episoden-Unterdecks** `NotebookLM::<PRÄFIX>::<SS-FF> <Titel>` mit stabilen Note-GUIDs (AnkiConnect überschreibt niemals bestehende Notizinhalte/Tags/Lernstände; schneller Nachzug via `sync_existing_anki_connect_if_open()` am Ende jedes Buchlaufs). Lernmaterialien entstehen **direkt nach jedem abgeschlossenen 3er-Batch** (plus Backfill am Buchende). Gezieltes Nachrüsten einzelner/aller Bestandsfolgen (ohne Anki/Schnell-Wiederholung anzutasten): `--upgrade-learning` (resumable; neue Folgen erhalten inkl. Anki).
- **Modularisierte Codebasis (`D:\NotebookLM-Podcast-Producer\`):** `common.py` (gemeinsame Helfer), `book_config.py` (gruppierte `Zusatzanweisungen.txt` inkl. `Fachartikel`-Gruppe, Migration, Skript-Parser), `nlm_runtime.py` (Auth, Quota, `QuotaResume`, `RunOptions`, `MediaBudget`), `media_batch.py` (Phase 3 Audio/Comic/Video + `System\pending_jobs.json` Cloud-Recovery), `learning_materials.py` (4-Tab-Daten, YouTube-Visuell-Filter, OpenAlex inkl. Review-Priorität, Anki), `gdoc_sync.py` (4-Tab Option A), `podcast_producer.py` (schlanker Orchestrator), plus `tests\test_pipeline.py` (18 Offline-Unit-Tests) und `scripts\` für interne `.bat`-Automationsstarter (`Refresh_Login_Auto.bat`, `Start_Nachtlauf.bat`, `Start_QuotaResume.bat`; `Start_WatchMode.bat` entfernt).
- **CLI-Parameter (`podcast_producer.py`):** `--once`, `--audio-only`, `--comic-only`, `--video-only`, `--learning-only`, `--upgrade-learning` (resumable Nachzug für YouTube 10+10 visuell & Fachartikel 10+10 mit Review-Priorität; ohne Anki/Schnell-Wiederholung anzutasten, neue Folgen erhalten inkl. Anki), `--no-comic`, `--no-video`, `--no-learning`, `--book <PRÄFIX>`, `--episode <SS-FF>`, `--min-awake-minutes <N>`, `--force` (ignoriert `book_enabled = false`).

### Betrieb, Authentifizierung & Windows-Automatisierung
- **Aktives NotebookLM-Profil:** **`HuberM22-Literatur`** (`huberm22literatur@gmail.com`, Google Family Pro); Google Drive `G:\` bleibt auf `huberm22@gmail.com`. `Refresh_Login_Auto.bat` + automatischer Mid-Run-Session-Refresh (`refresh_notebooklm_auth_async()` mit Lock & Chrome-Fallback).
- **Windows-Aufgabenplanung:** `NotebookLM_Podcast_Producer_Daily` (täglich **03:05 Uhr**, `WakeToRun = True`) plus dynamischer Einmal-Task `NotebookLM_Podcast_Producer_QuotaResume` (`WakeToRun = True`, `resets_at + 10 Min.`).

---

## 2. Invariants & Bekannte Fallstricke (Gotchas)

- **Kein `pydub` / `ffprobe` verwenden:** `imageio-ffmpeg` liefert ausschließlich `ffmpeg.exe`, kein `ffprobe`. Audio-Normalisierung läuft direkt über `_FFMPEG_EXE` (`loudnorm=I=-16:TP=-1.5:LRA=11`), Dauer über `mutagen.mp3.MP3`.
- **Google-Drive-Cache auf `D:\` (früherer Engpass `C:\` / `Errno 28`):** Der lokale Cache von Google Drive für Desktop wurde am `27.12.2026` von `C:\` nach `D:\` verschoben (Streaming-Modus `G:\` bleibt aktiv; `G:\` meldet nun ~93,5 GB frei). Damit entfällt der frühere `C:\`-Speicherengpass für große PDF-/Comic-/Video-Syncs; `.venv\` und `_tmp\` liegen weiterhin auf `D:\`. Leere/defekte `.notebooklm_state.json` bleibt dennoch abgefangen.
- **`notebooklm-py 0.8.7` — kein `idempotent=True` bei `add_text`:** Wirft `NonIdempotentRetryError`. Deduplizierung erfolgt clientseitig über `existing_titles`.
- **NotebookLM Server-Promptlimit (`ChatError status 3`):** `_build_script_prompt()` deckelt `already_covered_block` auf 700 Zeichen; ebenso deckeln `_build_call_b_youtube_prompt()` und `_build_call_c_papers_prompt()` in `learning_materials.py` ihre Kandidaten-Shortlists (`<= 20` Einträge, Gesamtprompt `<= 2.300` Zeichen).
- **Google Docs API v1 Indizes & Drive-Desktop:** `.gdoc`-Dateien auf `G:\` können keine nativen Tabs anlegen; echte 4-Tab-Dokumente werden über `gdoc_sync.py` (OAuth Desktop Client + `Login_GoogleDocs.bat`) synchronisiert. Alle Ranges/Hyperlinks exakt in UTF-16-Code-Units (`utf16_len()`).
- **Session-Kontext (`from_storage`):** Immer `async with NotebookLMClient.from_storage() as client:` nutzen.
- **Zweistellige Episoden-IDs (`SS-FF`):** Alle Dateinamen, Plan-Einträge und Resume-Checks laufen über `format_episode_id()`.
- **`notebooklm-py 0.8.7` — Native Comics sind `ArtifactTypeCode` 12:** Auslösung per `client.chat.ask()`-Trigger (`_start_native_comic_via_chat()`), Polling via `_list_raw()`, PDF-URL aus `item[38][3]`. Fallback: `generate_slide_deck()`.
- **Lange Renderzeiten & `pending_jobs.json`-Schutz:** Native Comics `timeout = 1800 s`, Erklärvideos `1200 s`, parallele Immersive-Audios (`max_parallel_audios = 3`) `audio_immersive_timeout_seconds: 3600 s` / 60 Min. (`900 s` Standard). `System\pending_jobs.json` verhindert Doppel-Generierungen nach Timeouts.
- **Cross-Drive-Speicherung (`D:\` → `G:\`):** Downloads unter `D:\NotebookLM-Podcast-Producer\_tmp\`; Übertragung nach `G:\` immer über `shutil.copyfile` + atomares `.replace()`.
- **Laufwerks-Wächter (`DriveUnavailableError`):** `ensure_drive_available_async()` wartet bis zu `60 s` auf `base_dir` und bricht danach sauber ab.
- **`Zusatzanweisungen.txt` statt `.md`:** Klartext verhindert `#`-Überschriften-Fehlinterpretationen und `\_`-Maskierung.
- **Sequenzielle Vault-Schreibdisziplin:** Schreibvorgänge auf `G:\Meine Ablage\Hidden\Synch\Obsidian\LLMWiki_V4\` immer strikt eine Datei nach der anderen ausführen.

---

## 3. Aktive Arbeitsschritte (Current Scope)

> Scope-Lock: Neue Aufgaben werden als atomare `type: task`-Notizen in `60-PARA/Tasks/` mit `project: "NotebookLM-Podcast-Producer"` angelegt (Vorlage: [[99-System/Templates/Template_Task|Template_Task.md]]) und hier live über [[99-System/Views/Tasks.base|Tasks.base]] eingeblendet.

![[99-System/Views/Tasks.base#NotebookLM-Podcast-Producer]]

- **Laufender Nachzug `UrsprungLeben`:** 29 offene Folgen (`00-00`..`05-03` Media-Upgrade inkl. Review-Priorität + `04-06` komplett inkl. Anki; `05-04` bereits fertig). `KarlIV` und `Griechen` bleiben vorerst auf `book_enabled = false`.

---

## 4. Feature-Backlog (Geplante Ideen & Architektur-Horizont)

- **Versionsverwaltung (Git / GitHub):** Lokales Git-Repository in `D:\NotebookLM-Podcast-Producer` (mit `.gitignore` für `.venv/`, `_tmp/`, `logs/`).
- **Privater Podcast-RSS-Feed-Generator:** Automatische Erzeugung einer `feed.xml` pro Buch-Ordner.
- **Automatisierter Skript-Qualitätsvalidator vor Phase 3:** Deterministischer Pre-Check auf Turn-Länge, Quellenerwähnungen, Leitfragen und Takeaways.
- **Optionaler Gemini-3.8-Multi-Speaker-TTS-Adapter:** Ergänzung als dritte Engine bei längeren NotebookLM-Quota-Sperren.

---

## 5. Dokumentations- & Change-Trigger-Matrix

*Pflicht-Check vor Abschluss jeder Änderung (Anti-Drift-Regel gemäß [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]]):*

| Änderungstyp | Pflicht-Update in Vault-Dateien |
| :--- | :--- |
| Neues Feature / Bugfix / abgeschlossener Schritt | `60-PARA/Projects/NotebookLM-Podcast-Producer.md` (Abschnitt 1 & ggf. 3) + `updated` |
| Änderung an `config.json`, CLI-Flags oder Alltags-Workflow | [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung\|Benutzeranleitung]] + `NotebookLM-Podcast-Producer.md` |
| Änderung an `.py`/`.bat`-Skripten, Google-Drive-Struktur, Drive-IDs, Scheduler oder Datenfluss | [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur\|Architekturerklärung]] + `NotebookLM-Podcast-Producer.md` |
| Neuer bekannter Bug / Systemlimit / Invariant | `NotebookLM-Podcast-Producer.md` (Abschnitt 2 *Invariants & Bekannte Fallstricke*) |
| Änderung am Projekt-Verweis oder Einstieg auf Cockpit-Ebene | [[Home]] |
