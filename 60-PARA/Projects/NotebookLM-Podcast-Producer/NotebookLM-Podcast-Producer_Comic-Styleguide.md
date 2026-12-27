---
type: project-doc
project: notebooklm-podcast-producer
doc_role: styleguide
status: auto
created: 2026-12-25 04:50:00
updated: 2026-12-25 12:35:00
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
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur]]"
    - "[[99-System/Config/KI-Anweisungen]]"
---

# Comic-Styleguide: Automatisierte Comic-Erstellung aus Podcast-Skripts

> **Zweck:** Editierbare Single Source of Truth für die didaktische und dramaturgische Gestaltung von 10- bis 14-seitigen Sachcomics (40–70 Panels) in **Ausbaustufe A** (NotebookLM Type 12 + vorgeschalteter 3-Stufen-Pipeline in `D:\NotebookLM-Podcast-Producer\comic_compiler.py`).
> **Aktivierung & Einbindung:** Über `comic_instructions_file` und `comic_use_narrative_compiler` (`true | false`) in `config.json` bzw. pro Buch in `Zusatzanweisungen.txt`. Änderungen an dieser Datei werden per SHA-256 automatisch erkannt und als isolierte Regelquelle `[STYLEGUIDE]_COMIC_REGELN` in jedes NotebookLM-Notebook synchronisiert.
> **Zugehörige Projektakten:** KI-Steuerung: [[60-PARA/Projects/NotebookLM-Podcast-Producer|NotebookLM-Podcast-Producer.md]] · Benutzeranleitung: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung|Benutzeranleitung]] · Architektur: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur|Architekturerklärung]]

**Version:** 1.2  
**Status:** Aktiv / Single Source of Truth  
**Zielformat:** 10- bis 14-seitige Sachcomics (40–70 Panels) für beliebige Disziplinen (Geschichte, Geologie, Biologie, Evolution, Technik etc.)  
**Zielrolle:** Didaktisches Einstiegs- und Ankerartefakt mit maximalem Gedächtniseffekt bei gleichzeitig hohem Unterhaltungswert (kein Volltext-Ersatz für das Audio-Skript).

---

## 1. Architektur-Entscheidungen (ADRs)

1. **Strikte 3-Stufen-Pipeline (Entkopplung):**  
   Ein Podcast-Skript darf bei aktiviertem `comic_use_narrative_compiler = true` **niemals** direkt in Panel- oder Bild-Prompts überführt werden:
   - **Stufe 1 – Narrative Compiler (`comic_compiler.py`):** Dramaturgische Verdichtung in 3 kompakten Akt-Calls (vermeidet Antwort-Abschneiden), Kausalitäts-Zwang, Werkzeug-Auswahl, automatischer Text-Lint inkl. bis zu 2 gezielten Korrektur-Retries.
   - **Stufe 2 – Visual Bible & Episoden-Signaturen:** Persistente Figuren-, Orts-, Farb- und Requisiten-Anker (`<PRÄFIX>\visual_bible.json`) sowie 3-Zeilen-Episoden-Signaturen für echte Cross-Callbacks (`<PRÄFIX>\episode_signatures.json`).
   - **Stufe 3 – Rendering (NotebookLM Type 12 / Slide-Deck-Fallback):** Erst nach erfolgreichem Text-Lint wird das gerenderte Storyboard (`COMIC_STORYBOARD_<PRÄFIX>_<SS-FF>`) als verbindliche Vorlage übergeben. Das gelintete JSON liegt dauerhaft unter `<PRÄFIX>\Comics_Storyboards\`.
2. **Kausalität statt Additivität:**  
   Das Podcast-Muster („Und dann auch noch …“ + Moderatoren-Überleitungen) wird durch eine strikte Kausalkette (**Auslöser → Aktion/Konflikt → Konsequenz**) und **diegetische Übergänge** (Handlung, Requisiten, Ortswechsel im Bild) ersetzt.
3. **Fragen- und Akt-Architektur (Anti-Arbeitsblatt-Regel):**  
   Das Audio-Muster „3 Leitfragen am Anfang, 3 Antworten am Ende“ bleibt **ausschließlich** in `NotebookLM Podcasts.md` für Audio & Video erhalten und gilt **nicht** für Comics.
   - **Standard (`main_question_with_locals`):** **1 Hauptfrage** (roter Faden für das gesamte Heft) + **1–2 lokale Teilfragen** (werden innerhalb von 2–3 Seiten direkt aufgelöst).
   - **Alternative (`three_act`):** **3-Akt-Struktur** (ca. 4–5 Seiten pro Akt), wobei jede Akt-Frage zwingend am Ende ihres eigenen Akts aufgelöst wird.
4. **Werkzeugkasten statt Pflichtprogramm (Anti-Überladungs-Budget):**  
   Gedächtnispsychologische Techniken bilden einen **optionalen Werkzeugkasten**, der pro Episode situativ dosiert wird.
5. **Strikte Trennung von Regelwerk und Inhalt (Kontaminationsschutz via `source_ids`):**  
   - `comic_compiler.py` entfernt beim Laden automatisch YAML-Frontmatter und `[[Wikilinks]]` und übergibt diese Datei als isolierte Regelquelle **`[STYLEGUIDE]_COMIC_REGELN`**.
   - Audio-Skripte, Audio und Video sehen **nur** `[Buch-PDF, SYSTEMANWEISUNG_NotebookLM_Podcasts, Overrides]` (niemals diesen Styleguide).
   - Der Comic-Compiler und das Comic-Rendering sehen **nur** `[Buch-PDF, Skript/Storyboard, [STYLEGUIDE]_COMIC_REGELN]` (niemals die 3-Leitfragen-Regel aus `SYSTEMANWEISUNG_NotebookLM_Podcasts`).
   - Alle veranschaulichenden Formulierungen in diesem Dokument sind mit `[BEISPIEL – NICHT ÜBERNEHMEN]` markiert, damit der Linter versehentliches Abschreiben erkennt.

---

## 2. Budget- und Anti-Überladungs-Regeln (pro 10–14 Seiten)

| Kategorie | Regel / Obergrenze | Zweck |
| :--- | :--- | :--- |
| **Feste Anker** | Immer: 1 Hauptfrage (oder Akt-Logik), Kausalkette, Karten/Zeitleisten bei Raum-/Zeitbezug, 1 ikonisches Takeaway-Bild. | Orientierung & roter Faden. |
| **Fakten-Dossiers** | Maximal **2–3** *3-Zonen-Übersichtsblätter* pro Heft, ausschließlich nach Wendepunkten. | Chunking ohne Lesefluss-Bruch. |
| **Optionale Gedächtnisanker** | Maximal **2–3** pro Heft auswählen (z. B. Fehlannahme-Blasen, Vorhersage-Panel, Split-Panel). | Hoher Unterhaltungswert statt Checklisten-Optik. |
| **Cross-Callbacks** | Maximal **1–2** echte Echos an Vorfolgen (nur wenn sie den aktuellen Konflikt verändern). | Serien-Vernetzung über 3-Zeilen-Signatur. |
| **End-Mechaniken** | **Entweder** *Cloze-Panel* **oder** *Silent Recap Strip* auf der letzten Seite – niemals beides zusammen (`none` ebenfalls erlaubt). | Verhindert Gimmick-Sättigung am Schluss. |

### 2b. Feste Buch-Guides & 10-Achsen-Anti-Monotonie (Themen-zuerst Soft-Rotation)

**Grundregel (Themen-zuerst vor starrer Rotation):** Auf jeder Achse wird zuerst die Variante gewählt, die **zum aktuellen Thema am besten passt**. Die Wahl der direkten Vorfolge (bzw. der letzten 2 Folgen bei `visual_device`) wird standardmäßig vermieden. Eine Wiederholung ist **nur dann zulässig**, wenn sie thematisch **deutlich besser als alle Alternativen** passt — und muss zwingend in `repeat_override_justifications[<achse>]` (**mind. 20 Zeichen**) begründet werden.

**Feste Meta-Guides pro Buch:** Die in `<PRÄFIX>\visual_bible.json` angelegten Buch-Guides (z. B. *Dr. Clara Stein* & *Prof. Lukas Brandt* bei `UrsprungLeben`) bleiben optisch und charakterlich für das gesamte Buch konstant. Um Monotonie zu vermeiden, variiert jedoch ihre Bildschirmzeit über `guide_presence` (bei historischen Büchern bevorzugt `rahmen_und_dossier` oder `reine_immersion`).

| # | Achse (`episode_meta`-Feld) | Erlaubte Keys / Regel | Standard-Rotation |
| :--- | :--- | :--- | :--- |
| **1** | Erzähl-Genre (`narrative_genre`) | `feld_expedition`, `indizien_spurensuche`, `krisen_chronik`, `experimentier_werkstatt`, `streitverhandlung`, `objekt_biografie` | `!= Vorfolge` (Soft) |
| **2** | POV-Modus (`pov_mode`) | `stamm_guides_im_feld`, `zeitgenoessischer_augenzeuge`, `objekt_stoff_pov`, `organismus_pov`, `system_vogelperspektive` | `!= Vorfolge` (Soft) |
| **3** | Guide-Präsenz (`guide_presence`) | `aktiv_in_handlung`, `rahmen_und_dossier`, `reine_immersion` | `!= Vorfolge` (Soft) |
| **4** | Bildstimmung (`visual_mood`) | `ligne_claire_tageslicht`, `noir_kontrast_spurensuche`, `feldforschung_skizzenbuch`, `technische_schnittzeichnung`, `dramatisches_chiaroscuro` | `!= Vorfolge` (Soft) |
| **5** | Panel-Rhythmus (`layout_rhythm`) | `klassisches_erzaehlraster`, `splash_anker_sequenz`, `splitscreen_vergleich`, `dynamische_kipppunkt_diagonalen` | `!= Vorfolge` (Soft) |
| **6** | Eröffnungs-Hook S. 1 (`opening_hook_type`) | `in_medias_res_krise`, `raetsel_fundstueck`, `provokante_fehlannahme`, `stiller_massstabs_schock` | `!= Vorfolge` (Soft) |
| **7** | Visuelles Wissens-Element (`visual_device`) | `schichten_stratigraphie`, `bewegungskarte_pfeile`, `energie_stofffluss_kreislauf`, `groessenvergleich_silhouette`, `explosions_schnittzeichnung` | **2-Folgen-Cooldown** (Soft) |
| **8** | Struktur & End-Mechanik (`structure_mode`, `ending_mechanic`) | `main_question_with_locals \| three_act` · `silent_recap_strip \| cloze_panel \| none` | `!= Vorfolge` (Soft) |
| **9** | Humor-Register & Werkzeuge (`humor_register`, `selected_optional_tools`) | `trockener_wortwechsel`, `visueller_hintergrund_gag`, `ironischer_bild_text_kontrast`, `ernst_pointiert` | `!= Vorfolge` / `<= 1` Überlappung (Soft) |
| **10** | Requisiten-Dramaturgie (`prop_evolution_note`) | Dramaturgische Weiterentwicklung/Nutzung eines Visual-Bible-Requisits statt statischer Deko | Pflichtfeld |

Die Auswahl jeder Folge wird pro Buch dauerhaft in `<PRÄFIX>\comic_format_log.json` und lesbar als `<PRÄFIX>\<PRÄFIX>_Comic_Formatlogbuch.md` (inkl. Spalte *Themen-Ausnahmen*) protokolliert.

---

## 3. Pflicht-Regeln für Zahlen, Fakten und Karten

### 3.1 Der 3-Fragen-Filter für „argumentative Zahlen“
Nackte Kennzahlen (z. B. isolierte Geldbeträge oder Jahreszahlen ohne Kontext) werden gestrichen oder in Bild-Infokästen mit Kontext eingebettet. Eine Kennzahl darf im Comic-Dialog bzw. in `argumentative_numbers` nur verbleiben, wenn sie alle drei Fragen mit **Ja** beantwortet:
1. Stützt sie eine konkrete **These**?
2. Wird ein sofort greifbarer **Maßstab / Vergleich** mitgeliefert?
3. Arbeitet der **nachfolgende Text** aktiv mit dieser Zahl?

### 3.2 Das 3-Zonen-Übersichtsblatt (Fakten-Dossier)
Nach wesentlichen Wendepunkten bündelt ein kompaktes Blatt die Kerninhalte als strukturiertes Objekt:
- **Zone 1 (`headline`):** Exakt 1 Satz als Kernmechanismus.
- **Zone 2 (`bullets`):** Maximal 3–5 harte Details mit Kontext-Kürzel (keine isolierten Schlagwörter).
- **Zone 3 (`contrast_pair`):** Prägnante Gegenüberstellung (z. B. `Anspruch ↔ Realität` oder `Ursache → Folge`).

### 3.3 Raum-Zeit-Verankerung (Standard)
- **Mini-Karten mit Bewegungspfeil:** Bei jedem relevanten Orts-, Territoriums- oder Ausbreitungswechsel derselbe vereinfachte Kartenausschnitt mit einem neuen Pfeil.
- **Standardisierte Zeitleisten:** Bei Epochen, geologischen Zeitaltern oder Prozessketten als begleitendes visuelles Band.

---

## 4. Daten-Schema (Narrative Compiler Output)

Jedes generierte Storyboard-JSON (`<PRÄFIX>\Comics_Storyboards\<PRÄFIX> SS-FF <Titel>.json`) wird gegen dieses erweiterte Pydantic-Schema validiert:

```yaml
episode_meta:
  episode_id: "string"
  topic_domain: "history | geology | biology | evolution | tech | other"
  structure_mode: "main_question_with_locals | three_act"
  main_question: "string"
  selected_optional_tools: ["string"] # max. 2-3 aus dem Werkzeugkasten
  ending_mechanic: "silent_recap_strip | cloze_panel | none"
  takeaway_image_concept: "string"
  narrative_genre: "feld_expedition | indizien_spurensuche | krisen_chronik | experimentier_werkstatt | streitverhandlung | objekt_biografie"
  pov_mode: "stamm_guides_im_feld | zeitgenoessischer_augenzeuge | objekt_stoff_pov | organismus_pov | system_vogelperspektive"
  guide_presence: "aktiv_in_handlung | rahmen_und_dossier | reine_immersion"
  visual_mood: "ligne_claire_tageslicht | noir_kontrast_spurensuche | feldforschung_skizzenbuch | technische_schnittzeichnung | dramatisches_chiaroscuro"
  layout_rhythm: "klassisches_erzaehlraster | splash_anker_sequenz | splitscreen_vergleich | dynamische_kipppunkt_diagonalen"
  opening_hook_type: "in_medias_res_krise | raetsel_fundstueck | provokante_fehlannahme | stiller_massstabs_schock"
  visual_device: "schichten_stratigraphie | bewegungskarte_pfeile | energie_stofffluss_kreislauf | groessenvergleich_silhouette | explosions_schnittzeichnung"
  humor_register: "trockener_wortwechsel | visueller_hintergrund_gag | ironischer_bild_text_kontrast | ernst_pointiert"
  prop_evolution_note: "string" # dramaturgische Weiterentwicklung eines Visual-Bible-Requisits
  repeat_override_justifications: {achse: "Begründung (>= 20 Zeichen), warum Wiederholung thematisch deutlich besser passt"}
  episode_signature: # 3-Zeilen-Signatur für Cross-Callbacks in Folge-Episoden
    core_thesis: "string"
    open_thread_or_prop: "string"
    key_figure_conflict: "string"

new_visual_bible_entries: # optionale Ergänzungen für <PRÄFIX>\visual_bible.json
  characters: [{name: "string", visual_anchor: "string", role: "string"}]
  locations: [{name: "string", visual_anchor: "string"}]
  props: [{name: "string", visual_anchor: "string"}]
  color_palette: ["string"]

scenes: # mindestens 10 Szenen / Panels über 10-14 Seiten
  - scene_id: "string"
    page_number: 1 # 1..14 (ermöglicht Linter-Prüfung der 2-3-Seiten-Auflösung)
    act_number: 1  # 1..3 (Akt-Zuordnung für 3-Akt-Struktur)
    location_time_scale: "string"
    pov_anchor: "string" # Beobachterfigur, Akteur oder Fokusobjekt
    layer_code: "theorie_modell | empirischer_befund | makro_mikro | ereignis_ursache"
    map_or_timeline: "string | null"
    visual_action: "string"
    dialogue_bubbles: # max. 2 Blasen, je max. 25 Wörter
      - speaker: "string"
        text: "string"
    caption_box: "string | null"
    transition_to_next: "string" # diegetischer Übergang (Pflicht außer letzte Szene)
    callback_to_episode: "string | null" # über 3-Zeilen-Signatur der Vorfolge
    open_question: "string | null"
    contrast_pair: "string | null"
    key_prop: "string | null"
    argumentative_numbers: # leer, falls 3-Fragen-Filter nicht bestanden
      - value: "string"
        thesis: "string"
        scale_comparison: "string"
        consequence_in_next_scene: "string"
    dossier_entry: # null oder strukturiertes 3-Zonen-Fakten-Dossier
      headline: "string" # exakt 1 Satz
      bullets: ["string"] # 3..5 Einträge mit Kontext
      contrast_pair: "string"
    resolution_panel: false
```

---

## 5. Automatische Qualitäts-Gates (Text-Lint vor dem Rendering)

Bevor das Storyboard an NotebookLM übergeben wird, prüft `lint_storyboard()` in `comic_compiler.py` deterministisch:
- Keine Moderatoren-Metasprache oder Quellenerwähnungen im Comic-Text.
  - `[BEISPIEL – NICHT ÜBERNEHMEN]` `"Kommen wir zur nächsten Leitfrage"`
  - `[BEISPIEL – NICHT ÜBERNEHMEN]` `"laut unserem Podcast-Skript"`
  - `[BEISPIEL – NICHT ÜBERNEHMEN]` `"wie das Buch zeigt"`
  - `[BEISPIEL – NICHT ÜBERNEHMEN]` `"Und dann auch noch"`
  - `[BEISPIEL – NICHT ÜBERNEHMEN]` `"Herzlich willkommen zur heutigen Folge"`
- Maximal **2 Sprechblasen** pro Szene; Wortlimit **≤ 25 Wörter** pro Blase.
- Jede Szene (außer der letzten) besitzt ein nicht-leeres `transition_to_next`.
- Jede Zahl in `argumentative_numbers` besitzt `value`, `thesis`, `scale_comparison` und `consequence_in_next_scene`.
- Jedes `dossier_entry` erfüllt die 3-Zonen-Regel (ein Satz `headline`, `3..5` `bullets`, `contrast_pair`).
- Budget-Grenzen aus Abschnitt 2: max. 3 optionale Werkzeuge, max. 3 Dossiers, max. 2 Cross-Callbacks, gültiges `ending_mechanic` (nie *Cloze* + *Silent Recap* kombiniert), mind. 10 Szenen.
- Fragen-/Akt-Logik: nicht-leeres `main_question`, bei `main_question_with_locals` max. 2 lokale `open_question`-Einträge und mind. 1 `resolution_panel`, bei `three_act` alle 3 Akte belegt mit Auflösungen.
- Kontaminationsschutz: keine wortgleiche Übernahme eines mit `[BEISPIEL – NICHT ÜBERNEHMEN]` markierten Mustersatzes.
- **10-Achsen Anti-Monotonie (Themen-zuerst Soft-Rotation):** Alle Enum-Felder gültig und `prop_evolution_note` gesetzt; Wiederholungen gegenüber der Vorfolge (bzw. letzten 2 Folgen bei `visual_device` sowie `> 1` Überlappung bei `selected_optional_tools`) nur mit gültiger Begründung (`>= 20 Zeichen`) in `repeat_override_justifications[<achse>]`.
- Null-Toleranz im Parser: JSON-`null`-Werte in LLM-Antworten (z. B. `transition_to_next: null` auf der letzten Szene) werden per `@field_validator(..., mode="before")` auf sichere Defaults abgebildet.

---

## 6. Betriebsschalter: `comic_use_narrative_compiler`

- **`true` (Standard):** Aktiviert die vollständige 3-Stufen-Pipeline (3 Akt-Calls → Text-Lint mit bis zu 2 Korrektur-Retries → `Comics_Storyboards\`, `visual_bible.json`, `episode_signatures.json` → Rendering auf Basis von `COMIC_STORYBOARD_*` + `[STYLEGUIDE]_COMIC_REGELN`).
- **`false` (Direkt-Modus):** Überspringt `narrative_compiler`, `storyboard_linter`, `Comics_Storyboards\`, `visual_bible.json` und `episode_signatures.json`. NotebookLM startet den Comic direkt auf Basis von `SKRIPT_AKTUELL_*` + Buch-PDF + `[STYLEGUIDE]_COMIC_REGELN` mit den aktualisierten ADR-3-Promptregeln (schneller und weniger Chat-Calls pro Folge, aber ohne deterministischen Text-Lint und ohne persistente Visual Bible).
