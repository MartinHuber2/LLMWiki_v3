---
type: project-doc
project: notebooklm-podcast-producer
doc_role: user-guide
status: auto
created: 2026-12-19 19:00:00
updated: 2026-12-27 14:39:00
tags:
  - meta/project
  - informatik/softwarearchitektur
  - informatik/ki
  - informatik/wissensmanagement
  - u/notebooklm-podcast-producer
links:
  related:
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur]]"
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Audio-Styleguide]]"
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Anki-Styleguide]]"
---

# Benutzeranleitung: NotebookLM Podcast Producer

> **Zweck:** Schritt-für-Schritt-Anleitung für den täglichen Workflow, vollständige Referenz aller Parameter in `config.json` und schnelle Fehlersuche.
> **Zugehörige Projektakten:** KI-Steuerung: [[60-PARA/Projects/NotebookLM-Podcast-Producer|NotebookLM-Podcast-Producer.md]] · Architektur: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur|Architekturerklärung]] · Comic-Styleguide: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide|Comic-Styleguide]] · Audio-Styleguide: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Audio-Styleguide|Audio-Styleguide]] · Anki-Styleguide: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Anki-Styleguide|Anki-Styleguide]]

---

## 1. 30-Sekunden-Schnellstart

**Neues Buch als Podcast-Serie in 3 Schritten:**
1. Unter `G:\Meine Ablage\NotebookLM_Podcasts\` einen neuen Ordner mit kurzem Serien-Präfix anlegen (z. B. `Griechen\Quellen\`).
2. Die Buch-PDF-Datei (und optional eine buchspezifische Zusatzanweisung) in diesen `Quellen\`-Ordner kopieren.
3. Beim nächsten Lauf legt die Pipeline automatisch `<PRÄFIX>\Zusatzanweisungen.txt` mit **`book_enabled = false`** an (das Buch startet **noch nicht**). In dieser Datei `book_enabled = true` setzen, bei Bedarf `comic_enabled` / `video_enabled` anpassen und dann den nächsten automatischen Lauf abwarten oder `Start_Einmalig.bat` starten.

### Übersicht aller Batch-Dateien (`D:\NotebookLM-Podcast-Producer\`)

| Datei | Wann verwenden? | Verhalten |
| :--- | :--- | :--- |
| `Start_Einmalig.bat` | Sofortiger manueller Durchlauf für offene Folgen | Zeigt Hinweisbanner zu `Zusatzanweisungen.txt`, ruft `scripts\Refresh_Login_Auto.bat`, führt `--once` aus, lässt Fenster offen (`pause`) |
| `Login_NotebookLM.bat` | Manuelle Neuanmeldung bei Google/NotebookLM | Öffnet Chrome für interaktiven Login (ohne `pause`) |
| `Login_GoogleDocs.bat` | Einmaliger OAuth-Login für das 3-Tab-Google-Doc | Öffnet Browser-Login für Google Docs/Drive API und pusht sofort alle vorhandenen Begleitdokumente (`gdoc_sync.py --auth --sync-all`) |
| `scripts\Start_Nachtlauf.bat` | Automatisch durch Windows-Aufgabenplanung (03:05 Uhr) | Erneuert Login, hält PC mind. 150 Min. wach, loggt nach `logs\run_*.log` (Drive-Wartezeit 60 s läuft direkt in Python) |
| `scripts\Start_QuotaResume.bat` | Automatisch durch dynamischen Einmal-Task `NotebookLM_Podcast_Producer_QuotaResume` | Erneuert Login, führt `--once` ohne 150-Min.-Leerlauf aus, loggt nach `logs\resume_*.log` |
| `scripts\Refresh_Login_Auto.bat` | Nur intern durch die Startskripte | Prüft/erneuert Cookie headless; öffnet bei Bedarf Chrome (ohne `pause`) |

---

## 2. Schritt-für-Schritt-Workflow

### Schritt 1: Buchordner & Quellen vorbereiten
- Speicherort: `G:\Meine Ablage\NotebookLM_Podcasts\<PRÄFIX>\Quellen\` (PDFs direkt im Buchordner `<PRÄFIX>\` werden ebenfalls erkannt, `Quellen\` sorgt aber für Ordnung).
- **Wahl des `<PRÄFIX>`:** Kurz, eindeutig, ohne Leerzeichen oder Sonderzeichen (z. B. `KarlIV`, `Griechen`, `WerWirWaren`). Der Ordnername wird automatisch als Präfix für alle Skripte, MP3s und das NotebookLM-Notebook (`[PodcastProducer] <PRÄFIX>`) verwendet.

### Schritt 2: Produktionsregeln steuern (global & buchspezifisch)
- **Globale Basisregeln (Audio & Video):** `G:\Meine Ablage\NotebookLM_Podcasts\NotebookLM Podcasts.md` (Single Source of Truth für akademisches Niveau, Monolog-Verbot, mindestens 3 Leitfragen zu Beginn, mindestens 3 Takeaway-Schlüsselmessages am Ende, Ort-/Zeitangaben, keine Quellenerwähnung, zweistellige Nummerierung `SS-FF`).
- **Audio-Styleguide (nur Phase 3 Audio, direkt im Vault editierbar):** [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Audio-Styleguide|NotebookLM-Podcast-Producer_Audio-Styleguide.md]] (`audio_instructions_file` in `config.json`). Ergänzt den Hauptteil um Format-Rotation (6 Leitformate), 2–4 Audio-Werkzeuge und das automatische Format-Logbuch (`audio_format_log.json` / `<PRÄFIX>_Audio_Formatlogbuch.md`). **Vorrangregeln:** Die 3 bestehenden Kernregeln (`≥ 3 Leitfragen` & `≥ 3 Takeaway-Schlüsselmessages`, strikte historische Immersion ohne Gegenwartsbezug, volles post-graduales Fachvokabular) behalten bei Konflikten stets Vorrang.
- **Comic-Styleguide (nur Comics, direkt im Vault editierbar):** [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide|NotebookLM-Podcast-Producer_Comic-Styleguide.md]] (`comic_instructions_file` in `config.json`). Änderungen werden per SHA-256 automatisch erkannt und isoliert als `[STYLEGUIDE]_COMIC_REGELN` synchronisiert (ohne die 3-Leitfragen-Regel aus `NotebookLM Podcasts.md`).
- **Anki-Styleguide (nur Anki-Fragen, direkt im Vault editierbar):** [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Anki-Styleguide|NotebookLM-Podcast-Producer_Anki-Styleguide.md]] (`anki_instructions_file` in `config.json`). Standard: primär **Bloom-Stufe 2 (Verstehen)**, Bloom-Stufe 1 nur für unverzichtbare Kernfakten, **Jahreszahlen max. 1–2× pro Folge** nur für Schlüsselereignisse, Tag-Stufung `level::ueberblick` / `level::detail`.
  - Bei Änderungen an einer dieser Dateien erkennt die Pipeline den veränderten SHA-256-Hash automatisch und aktualisiert die jeweilige Regelquelle beim nächsten Lauf in jedem NotebookLM-Notebook.
- **Buchspezifische Steuer- & Zusatzanweisungsdatei (`Zusatzanweisungen.txt`):**
  - Jeder neue (und bestehende) Buchordner erhält beim ersten Lauf automatisch die normale Textdatei `G:\Meine Ablage\NotebookLM_Podcasts\<PRÄFIX>\Zusatzanweisungen.txt` (kein Markdown, damit weder `#`-Überschriften verwechselt noch Unterstriche als `\_` maskiert werden).
  - **Sektion `[EINSTELLUNGEN]` (übersichtlich in 6 Gruppen gegliedert):** `# --- Allgemein & Kontingent ---`, `# --- Audio ---`, `# --- Comic ---` (inkl. Slide-Deck-Optionen), `# --- Video ---`, `# --- Begleitdokument & YouTube ---` und `# --- Anki ---`. Erste Zeile ist **`book_enabled = false`** — neue Bücher werden immer pausiert angelegt, bis du sie auf `book_enabled = true` umstellst (oder `--force` per CLI nutzt). Hinter `=` den gewünschten Wert eintragen; rechts daneben stehen die verfügbaren Optionen als `#`-Kommentar. **Leer lassen = globaler Standard aus `config.json` gilt weiter.**
  - **Sektion `[ZUSATZANWEISUNGEN]` (inhaltlicher Freitext):** Alles unterhalb dieser Überschrift hat **höhere Priorität** als `NotebookLM Podcasts.md`, wird per SHA-256 überwacht und automatisch als `ZUSATZANWEISUNGEN_HOEHERE_PRIORITAET` nach NotebookLM synchronisiert. Bleibt der Bereich leer, wird nichts hochgeladen. *(Alternativ werden auch `.gdoc`, `.docx` oder weitere `.md`/`.txt`-Dateien mit Schlüsselwörtern wie `anweisung`/`zusatz`/`override`/`instruktion` erkannt.)*
  - **Sektion `[ANKI-ANWEISUNGEN]` (nur für Anki-Karten dieses Buches):** Optionaler Freitext, der den globalen Anki-Styleguide **ausschließlich** für die Anki-Kartenerzeugung dieses Buches übersteuert oder ergänzt (fließt nicht in Podcast-, Comic- oder Video-Prompts ein).

### Schritt 3: Produktion starten (Automatik, Batch oder gezielte CLI)
1. **Vollautomatisch (Standard):** Der Windows-Task `NotebookLM_Podcast_Producer_Daily` weckt den PC täglich um **03:05 Uhr** (Voraussetzungen: **Netzteil angeschlossen**, PC im Standby/Energie sparen statt vollständig heruntergefahren).
   - **Bearbeitungsreihenfolge & mehrere Bücher:** Die Pipeline scannt **alle Buchordner** (außer Ordnern mit `_` oder `.` am Anfang) in **alphabetischer Reihenfolge** und arbeitet sie **nacheinander im selben Durchlauf** ab, bis alle offenen Folgen fertig sind oder das konfigurierte Tageslimit bzw. ein NotebookLM-Limit greift. Mit `only_book_folder` in `config.json` oder `--book <PRÄFIX>` lässt sich der Lauf auf ein Buch begrenzen; die Reihenfolge steuerst du über Ordnerpräfixe (z. B. `01_...`, `02_...`).
   - **Transparenz im Log:** Jeder `--once`-Lauf listet die Buch-Reihenfolge, warnt bei losen `.pdf`-Dateien direkt im Basis-Ordner (müssen in `<PRÄFIX>\Quellen\` liegen) und gibt pro Buch den exakten Stand aus (`Audio`, `Comic`, `Video`).
2. **Manuell einmalig:** Doppelklick auf `D:\NotebookLM-Podcast-Producer\Start_Einmalig.bat`.
3. **Gezielte Befehle in PowerShell** (im Ordner `D:\NotebookLM-Podcast-Producer\`):
   ```powershell
   # Nur ein bestimmtes Buch abarbeiten
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV

   # Genau eine Folge gezielt verarbeiten oder testen (zweistellig!)
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV --episode 00-00

   # Nur fehlende Audios zu bereits vorhandenen Skripten erzeugen (ohne Comics)
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV --audio-only

   # Nur fehlende Comics zu bereits vorhandenen Skripten erzeugen
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV --comic-only

   # Nur fehlende Videos zu bereits vorhandenen Skripten erzeugen
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV --video-only

   # Nur Begleitdokument (4 Tabs), YouTube-Videos, Fachartikel und Anki-Karten nachziehen
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book UrsprungLeben --learning-only

   # Bestehende Folge gezielt auf YouTube 10+10 (visuell) & Fachartikel 10+10 aufrüsten (Anki/Review unverändert!)
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --learning-only --upgrade-learning --book UrsprungLeben --episode 05-04

   # Einmallauf ohne Comic-, Video- oder Lernmaterial-Erzeugung
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV --no-comic
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV --no-video
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book KarlIV --no-learning

   # Einmallauf mit definierter Mindest-Wachzeit (in Minuten)
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --min-awake-minutes 150

   # Einmallauf, der book_enabled = false einmalig ignoriert
   .\.venv\Scripts\python.exe .\podcast_producer.py --once --book Griechen --force
   ```

### Schritt 4: Ergebnisse & Fortschritt prüfen
Im Buchordner `G:\Meine Ablage\NotebookLM_Podcasts\<PRÄFIX>\` liegen auf oberster Ebene nur noch die für dich relevanten Dateien und Ausgabe-Ordner:
- `Quellen\` — Buch-PDF(s) (lose PDFs im Buchordner werden automatisch hierher verschoben).
- `Audio\<PRÄFIX> SS-FF <Titel>.mp3` — fertige Podcast-Episoden (192 kbps MP3, lautheitsnormalisiert, ID3-Tags gesetzt).
- `Comics\<PRÄFIX> SS-FF <Titel>.pdf` — lange, mehrseitige native Sachcomics (Standard: `comic_mode: "chat_prompt"` per Chat-Prompt als NotebookLM Type 12, ca. 14 Seiten / ~80–90 MB, mit automatischem Slide-Deck-Fallback).
- `Videos\<PRÄFIX> SS-FF <Titel>.mp4` — lange Erklärvideos (`EXPLAINER`, `AUTO_SELECT`, ca. 70–100 MB), zeitgleich mit Audio & Comic erzeugt.
- `Anki\<PRÄFIX>_Anki.apkg` — deterministisches Anki-Paket (Hauptstapel `NotebookLM::<PRÄFIX>` mit **Unterstapeln je Episode** `NotebookLM::<PRÄFIX>::<SS-FF> <Titel>`, stabile Karten-IDs erhalten den Lernstand beim Re-Import — beim manuellen Import *„Notizinhalt aktualisieren: Nie“* wählen!). Ist Anki Desktop mit **AnkiConnect** (Add-on-Code `2055492159`) geöffnet, erfolgt der Add-Only-Live-Sync (inkl. Nachzug am Ende jedes Laufs) automatisch, ohne jemals bestehende Karten zu überschreiben.
- `<PRÄFIX>_Uebersicht.md` — tabellarischer Status (`Fertig` / `Offen`) getrennt für **Audio**, **Comic**, **Video**, **Begleitdoc** und **Anki** aller Folgen.
- `Zusatzanweisungen.txt` — übersichtlich gruppierte Buch-Einstellungen & Freitext-Overrides.
- `System\` — automatisch gepflegter Technik-Ordner mit allen internen Workflow-Dateien (`.notebooklm_state.json`, `pending_jobs.json`, `plan.json`, `<PRÄFIX>_Plan.md`, `Skripte\`, `Comics_Storyboards\`, `Begleitdokumente_MD\` mit den 3 Markdown-Backups, `visual_bible.json`, `episode_signatures.json`, `*_format_log.json`, `*_Formatlogbuch.md`, `learning_materials.json`, `gdoc_state.json`).
- Nachtlauf-Protokolle: `D:\NotebookLM-Podcast-Producer\logs\run_YYYY-MM-DD_HHMM.log`.

**Zweistellige Nummerierung (`SS-FF`):** Staffel- und Folgennummer tragen stets führende Nullen (`00-00`, `00-01`, `01-01`, `01-10`, `10-01`). Dadurch entspricht die alphabetische Dateisortierung in Explorer, Google Drive und Podcast-Playern auch über 9 Staffeln bzw. 9 Folgen pro Staffel exakt der richtigen Reihenfolge.

### Schritt 5: Authentifizierung pflegen
- Vor jedem Lauf führt `Refresh_Login_Auto.bat` automatisch eine headless Cookie-Verifikation/Erneuerung durch.
- Läuft die Session mitten in einem mehrstündigen Lauf ab (`unauthenticated` / `SNlM0e` / `CSRF`), erneuert `podcast_producer.py` sie automatisch headless (inkl. Chrome-Fallback) und setzt laufendes Polling, Downloads und das Buch ohne Abbruch fort.
- Nur wenn Google die Session vollständig invalidiert hat und auch der Chrome-Fallback nicht abschließt, `D:\NotebookLM-Podcast-Producer\Login_NotebookLM.bat` per Doppelklick starten und im Chrome-Fenster anmelden.

---

## 3. Konfigurationsparameter (`D:\NotebookLM-Podcast-Producer\config.json`)

**Bearbeitungshinweise:**
- Datei mit Notepad / VS Code als **UTF-8** bearbeiten.
- Gültiges JSON beachten: doppelte Anführungszeichen, **kein** Komma nach dem letzten Eintrag, **doppelte Backslashes (`\\`)** in Windows-Pfaden.
- Änderungen werden beim **nächsten Programmstart** wirksam (kein Umbau von Code oder Batch-Dateien nötig).

| Parameter | Aktueller Wert | Bedeutung / Wirkung | Wann anpassen? |
| :--- | :--- | :--- | :--- |
| `base_dir` | `"G:\\Meine Ablage\\NotebookLM_Podcasts"` | Wurzelordner, in dem alle Buch-Unterordner gesucht und Ergebnisse gespeichert werden | Nur bei Umzug des Google-Drive-Datenordners |
| `instructions_file` | `"G:\\Meine Ablage\\NotebookLM_Podcasts\\NotebookLM Podcasts.md"` | Pfad zur zentralen globalen Anweisungsdatei | Nur wenn die zentrale Regeldatei verschoben oder umbenannt wird |
| `audio_language` | `"de"` | Sprache des erzeugten Audio-Overviews (ISO-Code) | Bei fremdsprachigen Serien (z. B. `"en"`) |
| `audio_format` | `"immersive"` | NotebookLM-Audio-Format (`immersive` = Wire-Code `6` mit funktionalen Soundscapes & bis zu 3 Stimmen, automatischem `DEFAULT`-Längen-Retry & `DEEP_DIVE`-Fallback; alternativ `deep_dive`, `debate`, `critique`, `brief`) | Pro Buch in `Zusatzanweisungen.txt` auf `deep_dive` umstellen, falls ein reiner Zwei-Host-Dialog gewünscht ist |
| `audio_length` | `"long"` | Ziel-Länge des NotebookLM-Audios (`short`, `default`, `long`) | Für kürzere Überblicksfolgen (`default` / `short`) |
| `quota_cooldown_minutes` | `30` | Wartezeit in Minuten nach erkanntem Quota-/Rate-Limit-Fehler (im Watch-Mode) | Erhöhen, falls Google längere Sperrfenster setzt |
| `audio_cooldown_seconds` | `15` | Kurze Pause in Sekunden zwischen abgeschlossenen Audio-Batches | Erhöhen (z. B. `30`–`60`), falls Drosselungen zunehmen |
| `max_audios_per_run` | `0` | Maximale Anzahl neu erzeugter MP3s pro Durchlauf (`0` = unbegrenzt) | An dein aktuelles NotebookLM-Tageskontingent anpassen |
| `max_parallel_scripts` | `3` | Gleichzeitig generierte Dialog-Skripte pro Mini-Batch | Senken auf `1`–`2` bei Chat-Timeouts oder Rate-Limits |
| `max_parallel_audios` | `3` | Gleichzeitig gestartete NotebookLM-Audio-Renderings (bestimmt auch die Batch-Größe) | Senken auf `1`–`2` bei stabilitätskritischer Leitung oder Konto-Limit |
| `target_words_min` | `2500` | Mindest-Wortanzahl je Skript (darunter fordert die Pipeline bis zu 2× Fortsetzungen an) | Für kürzere oder tiefere Skripte |
| `target_words_max` | `3000` | Ziel-Obergrenze für die Wortanzahl je Skript | Zusammen mit `target_words_min` anpassen |
| `poll_interval_seconds` | `30` | Scan-Intervall in Sekunden im `--watch`-Modus | Höher setzen (z. B. `120`), um Laufwerk-Checks zu reduzieren |
| `notebook_prefix` | `"[PodcastProducer] "` | Namenspräfix für automatisch angelegte NotebookLM-Notebooks | Nur ändern, wenn du die Notebooks anders gruppieren willst (beeinflusst bestehende Zuordnungen nicht, solange `.notebooklm_state.json` existiert) |
| `only_book_folder` | `""` | Leer = alle Buchordner; sonst Name genau eines Ordners (z. B. `"KarlIV"`) | Um den automatischen Nachtlauf vorübergehend auf ein Buch zu begrenzen |
| `chat_cooldown_seconds` | `5` | Kurze Pause in Sekunden zwischen Chat-Aufrufen | Erhöhen bei häufigen Chat-Rate-Limits |
| `comic_enabled` | `false` | Aktiviert die zeitgleiche Comic-Erzeugung zu jeder Folge (global standardmäßig deaktiviert) | Global auf `true` setzen oder gezielt pro Buch in `Zusatzanweisungen.txt` aktivieren |
| `comic_mode` | `"chat_prompt"` | `"chat_prompt"` (nativer Type-12-Comic per Chat-Prompt, automatischer Slide-Deck-Fallback) oder `"slide_deck"` (direktes Slide Deck) | Auf `"slide_deck"` nur, falls das Slide-Deck-Format bevorzugt wird |
| `comic_format` | `"detailed"` | NotebookLM-Slide-Deck-Format (nur für `slide_deck`/Fallback: `"detailed"` oder `"presenter"`) | Nur bei Nutzung des Slide-Deck-Modus |
| `comic_length` | `"default"` | Seitenumfang im Slide-Deck-Modus (`"default"` oder `"short"`) | Auf `"short"` für kompaktere Fallbacks |
| `comic_output_format` | `"pdf"` | Exportformat des Comics (`"pdf"` oder `"pptx"`; nativer Type-12-Comic exportiert immer `pdf`) | `"pptx"` nur zusammen mit `comic_mode: "slide_deck"` |
| `max_comics_per_run` | `0` | Maximale Anzahl neu erzeugter Comics pro Durchlauf (`0` = unbegrenzt); getrennt von Audio & Video | An das eigene Kontingent anpassen (für 1:1 mit Audio gleichsetzen) |
| `video_enabled` | `false` | Aktiviert die zeitgleiche Erklärvideo-Erzeugung (`MP4`) zu jeder Folge (global standardmäßig deaktiviert) | Global auf `true` setzen oder gezielt pro Buch in `Zusatzanweisungen.txt` aktivieren |
| `video_format` | `"explainer"` | Video-Format (`"explainer"` = langes Erklärvideo, `"brief"`, `"cinematic"`, `"short"`) | Bei Bedarf für kürzere Videos auf `"brief"` wechseln |
| `video_style` | `"auto_select"` | Visueller Stil (`"auto_select"`, `"classic"`, `"whiteboard"`, `"watercolor"`, `"anime"`, `"kawaii"`, `"retro_print"`, `"heritage"`, `"paper_craft"`, `"custom"`) | Für festen visuellen Serien-Look |
| `max_videos_per_run` | `0` | Maximale Anzahl neu erzeugter Videos pro Durchlauf (`0` = unbegrenzt); getrennt von Audio & Comic | Senken (z. B. `3`–`5`), falls NotebookLM Videos strenger limitiert oder `C:\` knapp ist |
| `quota_reset_buffer_minutes` | `10` | Sicherheits-Puffer in Minuten nach der von NotebookLM gemeldeten Reset-Uhrzeit (`resets_at`) | Erhöhen, falls die API unmittelbar nach dem Reset noch drosselt |
| `auto_schedule_quota_resume` | `true` | Legt bei erschöpftem 5h-Kontingent im `--once`-Modus automatisch den einmaligen Windows-Task `NotebookLM_Podcast_Producer_QuotaResume` für `resets_at + Puffer` an (nicht bei erschöpftem Wochenlimit oder > 24 h) | Auf `false` setzen, wenn kein automatisches Aufwecken nach Limits gewünscht ist |
| `min_weekly_quota_remaining_percent` | `0` | Mindest-Restkontingent des Wochenlimits in `%` (0–100); die Artefakterzeugung startet nur, wenn mindestens so viel frei ist (pro Buch in `Zusatzanweisungen.txt` überschreibbar) | Da NotebookLM über `HuberM22-Literatur` läuft, steht der Standard auf `0` (Wochenlimit voll nutzbar); bei Bedarf wieder erhöhen (z. B. `20`) |
| `min_five_hour_quota_remaining_percent` | `0` | Mindest-Restkontingent des 5h-Limits in `%` (0–100); einheitliche Logik wie beim Wochenlimit — sobald weniger frei ist, stoppt die Medienproduktion und plant `QuotaResume` für `resets_at + 10 Min.` (pro Buch in `Zusatzanweisungen.txt` überschreibbar; Legacy-Alias `max_five_hour_quota_used_percent` bleibt abwärtskompatibel) | Da NotebookLM über `HuberM22-Literatur` läuft, steht der Standard auf `0` (5h-Fenster voll nutzbar); bei Bedarf erhöhen (z. B. `30` für 30 % Puffer) |
| `comic_instructions_file` | `"G:\\Meine Ablage\\Hidden\\Synch\\Obsidian\\LLMWiki_V4\\60-PARA\\Projects\\NotebookLM-Podcast-Producer\\NotebookLM-Podcast-Producer_Comic-Styleguide.md"` | Pfad zur editierbaren Comic-Styleguide-Datei im Vault (per SHA-256 als `[STYLEGUIDE]_COMIC_REGELN` isoliert synchronisiert) | Nur bei Umbenennung oder Verschiebung der Styleguide-Datei |
| `comic_use_narrative_compiler` | `true` | `true`: 3-Stufen-Pipeline (3 Akt-Calls + Linter + `Comics_Storyboards\` + `visual_bible.json` + `episode_signatures.json`) vor dem Comic-Rendering; `false`: überspringt Compiler/Linter und erzeugt Comics im Direkt-Modus aus `SKRIPT_AKTUELL_*` + `[STYLEGUIDE]_COMIC_REGELN` | Auf `false` setzen, falls weniger Chat-Calls bzw. schnellerer Direkt-Modus gewünscht sind |
| `audio_instructions_file` | `"G:\\Meine Ablage\\Hidden\\Synch\\Obsidian\\LLMWiki_V4\\60-PARA\\Projects\\NotebookLM-Podcast-Producer\\NotebookLM-Podcast-Producer_Audio-Styleguide.md"` | Pfad zur editierbaren Phase-3-Audio-Styleguide-Datei im Vault (per SHA-256 als `[STYLEGUIDE]_AUDIO_REGELN` isoliert synchronisiert) | Nur bei Umbenennung oder Verschiebung der Styleguide-Datei |
| `audio_use_director` | `true` | `true`: 1-Call-Regie-Briefing + 7-Punkte-Linter (bei `immersive` inkl. Stimmen-/Soundscape-Prüfung) + Format-Rotation + `<PRÄFIX>_Audio_Formatlogbuch.md` vor `generate_audio()`; `false`: überspringt Regie-Call und Format-Logbuch (nur Kernregeln + Immersive-Guardrails + isolierte `[STYLEGUIDE]_AUDIO_REGELN`-Quelle) | Auf `false` setzen, falls kein zusätzlicher Chat-Call pro Audio gewünscht ist |
| `audio_immersive_intensity` | `"auto"` | Soundscape-Intensität bei `audio_format: "immersive"` (`auto` = `subtle` für abstrakte / `balanced` für schauplatzstarke Folgen; alternativ fest `subtle` oder `balanced`) | Auf `subtle` setzen, wenn noch weniger Geräusche gewünscht sind |
| `audio_immersive_max_speakers` | `3` | Maximale Stimmenzahl bei `immersive` (`2` oder `3`; 3 Stimmen sind nur bei `vergleichs_duell`, `gerichts_quellen_verhoer` und `mikro_szene_sezierung` erlaubt) | Auf `2` setzen, wenn stets genau zwei Hosts gewünscht sind |
| `audio_immersive_timeout_seconds` | `3600` | Maximale Wartezeit in Sekunden für lange Immersive-Audios (Standard `3600` = 60 Min.; bei Timeout bleibt der Job in `System\pending_jobs.json` und wird beim nächsten Lauf automatisch abgeholt, ohne neu zu generieren) | Bei Bedarf weiter erhöhen, falls parallele Immersive-Jobs noch länger rendern |
| `companion_doc_enabled` | `true` | Aktiviert das **4-Tab-Begleitdokument (Option A)** pro Buch (`Schnell-Wiederholung`, `YouTube-Vertiefung`, `Fachartikel`, `Anki-Fragen`) | Auf `false`, falls kein Begleitdokument erzeugt werden soll |
| `youtube_enabled` | `true` | Aktiviert die reale YouTube-Suche + Kuratierung für Tab 2 | Pro Buch in `Zusatzanweisungen.txt` abschaltbar |
| `youtube_videos_per_episode` | `10` | Zielanzahl Kerninhalts-YouTube-Videos je Folge | Bei Bedarf reduzieren oder erhöhen |
| `youtube_deepening_videos_per_episode` | `10` | Zielanzahl zusätzlicher Vertiefungs- & Blind-Spot-Videos je Folge | Auf `0` setzen, falls nur Kerninhalts-Videos gewünscht sind |
| `youtube_exclude_audio_only` | `true` | 2-stufiger Filter gegen Audio-Podcasts/Hörbücher/Radio & Standbild-Videos (3-Frame-Detektor via `Pillow`) | Nur bei Bedarf auf `false` setzen |
| `youtube_min_minutes` | `10` | Gewünschte Mindestvideolänge in Minuten (Tier 1; automatische Aufweichung bei zu wenigen Treffern) | Pro Buch anpassbar (z. B. `8`) |
| `youtube_max_minutes` | `15` | Gewünschte Höchstvideolänge in Minuten (Tier 1; automatische Kaskade bis beliebige Länge) | Pro Buch anpassbar (z. B. `25`) |
| `youtube_languages` | `"de,en"` | Erlaubte Videosprachen (kommagetrennt, z. B. `"de,en"` oder `"de"`) | Pro Buch einschränken oder erweitern |
| `youtube_api_key` | `""` | Optionaler kostenloser YouTube-Data-API-v3-Key; leer = automatischer `yt-dlp`-Fallback | Eintragen, falls API v3 als Primärsuche gewünscht |
| `papers_enabled` | `true` | Aktiviert Tab 3 `Fachartikel` via OpenAlex API (kostenlos, ohne API-Key; OA-PDF bevorzugt ohne Tag, Paywall markiert als `[Paywall]`) | Pro Buch in `Zusatzanweisungen.txt` abschaltbar |
| `papers_core_per_episode` | `10` | Zielanzahl Kerninhalts-Fachartikel je Folge | Bei Bedarf reduzieren oder erhöhen |
| `papers_deepening_per_episode` | `10` | Zielanzahl zusätzlicher Vertiefungs- & Blind-Spot-Fachartikel je Folge | Auf `0` setzen, falls nur Kerninhalts-Artikel gewünscht sind |
| `papers_languages` | `"de,en"` | Bevorzugte Sprachen für Fachartikel | Pro Buch anpassbar (z. B. `"en"` oder `"de,en"`) |
| `anki_enabled` | `true` | Erzeugt Anki-Karten, `.apkg`-Paket und Tab-3-Übersicht | Pro Buch in `Zusatzanweisungen.txt` abschaltbar |
| `anki_core_questions` | `10` | Anzahl Kernfragen mit Tag `level::ueberblick` je Folge | Pro Buch anpassbar |
| `anki_detail_questions` | `10` | Anzahl Detailfragen mit Tag `level::detail` je Folge | Pro Buch anpassbar |
| `anki_instructions_file` | `..._Anki-Styleguide.md` | Globaler Anki-Styleguide im Vault (Bloom L2 + Jahreszahlen-Regel) | Nur bei Verschieben der Datei |
| `anki_connect_url` | `"http://127.0.0.1:8765"` | Lokaler AnkiConnect-Endpoint (Add-on `2055492159`) | Nur bei geändertem Port |
| `anki_connect_sync` | `true` | Führt automatischen Live-Sync durch, sobald Anki Desktop offen ist | Auf `false`, wenn nur `.apkg` genutzt wird |
| `google_docs_sync_enabled` | `true` | Synchronisiert das 4-Tab-Google-Doc (Option A) über `gdoc_sync.py` (überspringt sauber, solange OAuth fehlt) | Auf `false`, falls nur lokale `.md`-Dateien gewünscht |
| `google_oauth_credentials_file` | `D:\...\google_credentials.json` | OAuth-Desktop-Client-Datei aus der Google Cloud Console | Nur bei anderem Dateipfad |
| `google_oauth_token_file` | `D:\...\google_token.json` | Automatisch durch `Login_GoogleDocs.bat` erzeugtes Token | Nicht manuell bearbeiten |
| `drive_root_folder_id` | `"10db31frq19uNKJ8tu7AX-uGRosZX-wCX"` | Google-Drive-Basisordner-ID zum Einordnen neuer Buch-Google-Docs | Nur bei Ordner-Umzug |
| `max_parallel_learning` | `2` | Parallele Folgen bei `--learning-only` / Nachproduktion | Auf `1` bei Chat-Rate-Limits |

### Einmalige Einrichtung Google-Docs-API (echte 3-Tab-Google-Docs)
1. In der kostenlosen [Google Cloud Console](https://console.cloud.google.com/) ein Projekt anlegen (oder vorhandenes nutzen) und **Google Docs API** + **Google Drive API** (optional auch **YouTube Data API v3** für `youtube_api_key`) aktivieren.
2. Unter *APIs & Dienste → Anmeldedaten → OAuth-Client-ID* einen **Desktop-App**-Client erstellen, das JSON herunterladen und als **`D:\NotebookLM-Podcast-Producer\google_credentials.json`** speichern.
3. Einmalig `D:\NotebookLM-Podcast-Producer\Login_GoogleDocs.bat` starten — im Browser anmelden; danach werden alle vorhandenen `Begleitdokumente\learning_materials.json` automatisch als 3-Tab-Google-Doc auf Google Drive angelegt und bei jedem künftigen Lauf synchronisiert.

---

## 4. Automatisierung, Wartung & Troubleshooting

| Symptom | Wahrscheinliche Ursache | Sofortmaßnahme |
| :--- | :--- | :--- |
| `ArtifactInProgressTimeoutError` / Timeout bei Audio | Paralleles Rendering in NotebookLM dauert länger als das konfigurierte Timeout (`audio_immersive_timeout_seconds: 3600`) | Kein Daten- oder Kontingentverlust: Der Job bleibt in `System\pending_jobs.json` gespeichert und wird beim nächsten Lauf automatisch abgeholt (auch bei erschöpftem Kontingent), ohne neu generiert zu werden |
| `AuthError` / `run notebooklm login` | Abgelaufene Google-/NotebookLM-Cookies | `D:\NotebookLM-Podcast-Producer\Login_NotebookLM.bat` starten und im Chrome-Fenster anmelden |
| `OSError [Errno 28]` / Drive-Sync stockt | `C:\` hat zu wenig freien Speicher (Google-Drive-Cache liegt auf `C:\`) | Speicherplatz auf `C:\` freigeben (Ziel: mindestens ~1 GB frei); `.venv\` und `_tmp\` bleiben auf `D:\` |
| `Tageslimit erreicht` / `AudioQuotaExceededError` | NotebookLM-Kontingent (5h- oder Wochenfenster) erreicht | Keine Aktion nötig: die Pipeline liest das exakte `resets_at` über `client.settings.get_usage()`. Im `--watch`-Modus pausiert sie bis `resets_at + 10 Min.`; im `--once`-Modus legt sie (bei 5h-Limit) automatisch den Einmal-Task `NotebookLM_Podcast_Producer_QuotaResume` (`WakeToRun`) an und setzt dort fort |
| `[Comic-Limit]` / `[Video-Limit]` erreicht, andere Medien laufen weiter | NotebookLM begrenzt `AUDIO_OVERVIEW`, Comics (`Type 12`/`SLIDES`) und `VIDEO_OVERVIEW` getrennt | Gewünschtes Verhalten: übrige Medien laufen unabhängig weiter; fehlende Artefakte werden beim nächsten Lauf automatisch nachproduziert (`--comic-only` / `--video-only`) |
| `C:\` läuft bei großen Comic-/Video-Batches voll | 1 Folge = ~25 MB MP3 + ~88 MB Comic-PDF + ~73 MB Video-MP4 ≈ **186 MB** (~6 GB pro 32-Folgen-Buch; Drive-Cache liegt auf `C:\`) | **Empfohlene Dauerlösung:** In Google Drive für Desktop den **Streaming-Modus (`G:\`) beibehalten** und unter *Einstellungen → Zahnrad rechts oben → Verzeichnis für lokalen Cache* den Cache nach `D:\GoogleDriveCache` verschieben (alle `G:\`-Pfade bleiben unverändert!). |
| `Basis-Ordner während des Laufs nicht mehr erreichbar` (`DriveUnavailableError`) | Google Drive für Desktop hat `G:\` mitten im Lauf ausgehängt (z. B. Auto-Update) | Laufwerks-Wächter hat 60 s gewartet und den Lauf sauber abgebrochen, damit keine vorhandenen Skripte fälschlich neu erzeugt werden. Google Drive prüfen/neu starten und Lauf fortsetzen |
| Einzelne Folge soll komplett neu erzeugt werden | Unbefriedigendes Ergebnis oder geänderte Regeln | Betreffende `.mp3` (und falls nötig das `.md`-Skript) löschen, danach `podcast_producer.py --once --book <PRÄFIX> --episode SS-FF` ausführen |
| Nachtlauf um 03:05 Uhr startet nicht | PC war komplett heruntergefahren, nicht im Standby, oder lief auf Akku (`RTCWAKE` nur auf Netzbetrieb aktiv) | PC abends am Netzteil in den Standby setzen; Status in der Windows-Aufgabenplanung (`taskschd.msc` → `NotebookLM_Podcast_Producer_Daily`) und in `D:\NotebookLM-Podcast-Producer\logs\` prüfen |
| Skript hat unerwartete Pause oder bricht ab | Temporärer NotebookLM-Serverfehler (`status 3` o. Ä.) | Neueste Datei unter `D:\NotebookLM-Podcast-Producer\logs\` prüfen; bei `Start_Einmalig.bat` bleibt das Fenster mit vollständigem Traceback offen |
