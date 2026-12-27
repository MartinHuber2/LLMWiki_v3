---
type: project-doc
project: notebooklm-podcast-producer
doc_role: styleguide
status: auto
created: 2026-12-25 05:38:00
updated: 2026-12-26 04:55:00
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
    - "[[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide]]"
    - "[[99-System/Config/KI-Anweisungen]]"
---

# Audio-Styleguide: Audio-Erstellung aus Sachbuch-Skripts (NotebookLM Werkzeugkasten)

> **Zweck:** Editierbarer didaktischer Gestaltungs- und Regie-Leitfaden für **Phase 3 (Audio-Overview)** in NotebookLM (`D:\NotebookLM-Podcast-Producer\audio_director.py`).
> **Aktivierung & Einbindung:** Über `audio_instructions_file` und `audio_use_director` (`true | false`) in `config.json` bzw. pro Buch in `Zusatzanweisungen.txt`. Änderungen werden per SHA-256 automatisch erkannt und isoliert als `[STYLEGUIDE]_AUDIO_REGELN` nach NotebookLM synchronisiert.
> **Zugehörige Projektakten:** KI-Steuerung: [[60-PARA/Projects/NotebookLM-Podcast-Producer|NotebookLM-Podcast-Producer.md]] · Benutzeranleitung: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Benutzeranleitung|Benutzeranleitung]] · Architektur: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Architektur|Architekturerklärung]] · Comic-Styleguide: [[60-PARA/Projects/NotebookLM-Podcast-Producer/NotebookLM-Podcast-Producer_Comic-Styleguide|Comic-Styleguide]]

---

## 0. Vorrangregeln (verbindliche Harmonisierung mit `NotebookLM Podcasts.md`)

Dieser Werkzeugkasten greift **ausschließlich in Phase 3 (Audio-Overview)**; die Skripte aus Phase 1 & 2 (`Skripte/*.md`) bleiben der unveränderte Fact- & Argument-Layer für Audio, Comic und Video. Bei allen drei Überschneidungen mit `NotebookLM Podcasts.md` haben die **bisherigen Kernregeln zwingend Vorrang**:

1. **Intro & Outro (Vorrang Altregel):** Keine Begrüßungs- oder Verabschiedungsfloskeln. **Zu Beginn** jeder Audio-Folge stehen weiterhin ein knapper Überblick und **mindestens drei konkrete fachliche Fragestellungen**. **Am Ende** steht weiterhin ein prägnantes Takeaway aus **mindestens drei Schlüsselmessages**, die diese Fragestellungen direkt beantworten. Der *Ein-Satz-Anker* aus Abschnitt 4 dient als zugespitzte Merksatz-Formel *innerhalb bzw. als Schlusspunkt* dieses Takeaways — er ersetzt die drei Schlüsselmessages nicht.
2. **Historische / Fachliche Immersion (Vorrang Altregel):** Es dürfen **keinerlei Bezüge zur Gegenwart**, zu modernen Alltags-Technologien oder zur heutigen Relevanz hergestellt werden (außer bei explizit zeitgenössischen Themen). Leitformat 2 wird daher als **Rückwärts-Rekonstruktion (ohne Gegenwartsbezug)** eingesetzt: Ausgangspunkt ist ein greifbares historisches bzw. fachliches Ergebnis, Artefakt oder Messbefund derselben Epoche/Disziplin. Vergleichsmaßstäbe für Zahlen stammen ebenfalls aus der jeweiligen Epoche bzw. Fachdisziplin.
3. **Akademische Terminologie (Vorrang Altregel):** Das **post-graduale Forschungsniveau** mit durchgehend präziser Fachterminologie bleibt uneingeschränkt erhalten. Anstelle einer harten Obergrenze von 2–3 Begriffen wird die Technik als **Schlüsselbegriff-Schärfung** genutzt: Pro Folge werden **1–3 zentrale Ankerbegriffe** besonders pointiert hervorgehoben und geschärft, ohne das übrige Fachvokabular zu verknappen.

---

## 1. Zielsetzung, Trennung von Inhalt & Regie

### Zweck und Anwendungsbereich
Dieses Dokument fungiert als standardisierter Gestaltungs- und Didaktik-Werkzeugkasten (`[STYLEGUIDE]_AUDIO_REGELN`) für die Audio-Erzeugung in Phase 3 mittels NotebookLM. Es stellt **keine inhaltliche Quelle** dar. Begriffe, hypothetische Szenarien oder Schemata aus diesem Text dienen ausschließlich der Methodenvermittlung und dürfen nicht als thematischer Inhalt in die generierten Audios einfließen.

### Grundproblem: Formale Ermüdung
Audioformate scheitern selten an den zugrundeliegenden Sachinformationen, sondern an struktureller Monotonie. Wenn jede Episode im Hauptteil demselben starren Schema folgt — etwa einer linearen Abzählung (`[BEISPIEL – NICHT ÜBERNEHMEN]` „Erstens, Zweitens, Drittens“) und repetitiven Moderationsfloskeln —, setzt beim Hörer eine kognitive Desensibilisierung ein.

### Didaktisches Ziel
Synthese aus hoher didaktischer Dichte und dramaturgischer Lebendigkeit:
- **Strukturierte Kausalität:** Nachvollziehbare Wirkungsketten statt isolierter Faktenmengen.
- **Prägnante Ankerdetails:** Gezielte Merkelemente anstelle monotoner Aufzählung.
- **Format-Pluralismus im Hauptteil:** Variation des dramaturgischen Aufbaus zwischen aufeinanderfolgenden Folgen (unter Wahrung der Vorrangregeln aus Abschnitt 0).

---

## 2. Das Schichtenmodell

### Der kanonische Wissens-Kern (Fact- & Argument-Layer — Phase 1 & 2)
Ausschließlich definiert durch das Buch-PDF und `Skripte/*.md` (`SYSTEMANWEISUNG_NotebookLM_Podcasts`):
- Verifizierte Fakten, Primärdaten und Mechanismen.
- Systemische Kausalzusammenhänge und Wirkungsgefüge.
- Fachliche Kontroversen, Widersprüche und methodische Grenzen.
- Belastbare Zahlenwerte, Ort- und Zeitangaben sowie definierte Größenordnungen.

### Die medium-spezifische Regie-Schicht (Execution-Layer — Phase 3 Audio)
Dieser **Audio-Werkzeugkasten** steuert Tonalität, Dramaturgie, Dialogdynamik und Pacing in `generate_audio()`. Er bleibt via `source_ids`-Isolation operativ vollständig getrennt von Phase 1/2 sowie vom Comic-Styleguide (`[STYLEGUIDE]_COMIC_REGELN`).

---

## 3. Der Format-Werkzeugkasten (Anti-Schema-Rotation)

Für jede Audio-Folge wählt `audio_director.py` autonom genau **ein** Leitformat für den Hauptteil. Bei zusammenhängenden Serien darf eine Folge **niemals** dasselbe Leitformat verwenden wie die direkt vorangegangene Episode (über `audio_format_log.json` deterministisch erzwungen).

1. **Gerichts- / Quellen-Verhör (`gerichts_quellen_verhoer`):**
   - *Fokus:* Methodenkritik, Plausibilität, Quellenabgleich.
   - *Dramaturgie:* Eine Stimme prüft Belege, Messungen oder Zeugnisse auf Widersprüche; die zweite Stimme vertritt die Evidenz, verteidigt das Modell und grenzt Gesichertes von Spekulation ab.
2. **Rückwärts-Rekonstruktion ohne Gegenwartsbezug (`rueckwaerts_rekonstruktion`):**
   - *Fokus:* Retrospektive Kausalkette (streng innerhalb der jeweiligen Epoche/Disziplin gemäß Abschnitt 0).
   - *Dramaturgie:* Nach den einleitenden Leitfragen startet der Hauptteil bei einem markanten Ergebnis, Artefakt, Befund oder Messwert derselben Epoche/Disziplin und arbeitet sich schrittweise rückwärts zu den ursächlichen Mechanismen vor.
3. **Lagebesprechung / System-Analyse (`lagebesprechung_systemanalyse`):**
   - *Fokus:* Wechselwirkungen, Restriktionen und Kipppunkte.
   - *Dramaturgie:* Operative Bestandsaufnahme mit Fokus auf Zielkonflikte, Engpässe, Rückkopplungsschleifen und Systemdynamiken statt bloßer Chronologie.
4. **Mikro-Szene + Sezierung (`mikro_szene_sezierung`):**
   - *Fokus:* Vom Konkreten zum Abstrakten.
   - *Dramaturgie:* Ein einzelner zugespitzter Moment, ein kritisches Experiment oder ein historischer Scheideweg wird kurz narrativ skizziert (max. 60–90 Sekunden) und unmittelbar anschließend strukturell seziert.
5. **Vergleichs-Duell (`vergleichs_duell`):**
   - *Fokus:* Strukturelle Gegenüberstellung zweier Modelle, Systeme, Arten oder Akteure.
   - *Dramaturgie:* Zwei Lösungswege, biologische Strategien oder Denkschulen treten über den gesamten Hauptteil in einen direkten Leistungs- und Effizienzvergleich.
6. **Mythos vs. Befund (`mythos_vs_befund`):**
   - *Fokus:* Dekonstruktion von Scheinkorrelationen und etablierten Irrtümern.
   - *Dramaturgie:* Eine verbreitete (fachliche oder historische) Annahme wird Schritt für Schritt mit empirischen Befunden konfrontiert und durch den realen Wirkmechanismus ersetzt.

---

## 4. Didaktische Audio-Werkzeuge (Gedächtnisanker)

Aus dem folgenden Katalog werden pro Folge **2 bis 4 Werkzeuge** ausgewählt und dosiert kombiniert (nie alle gleichzeitig):

- **Akustische Kontrastpaare (`akustische_kontrastpaare`):** Annahme unmittelbar neben nüchternem Befund.
- **Argumentative Zahlen & Orientierungsmarken (`argumentative_zahlen`):** Zahlen als Thesenstütze, Rhythmusmarke oder epochen-/fachinterner Maßstab (keine nackten Datenketten; `[BEISPIEL – NICHT ÜBERNEHMEN]` „vor rund 300 Jahren“).
- **Anker-Metaphern mit Grenzmarke (`anker_metapher_mit_grenzmarke`):** Bildhafter Vergleich (innerhalb der Fach-/Epochenimmersion) inkl. explizitem Satz, wo die Analogie bricht.
- **Aktive „Mental Sandbox“ (`mental_sandbox`):** Dynamische Entscheidungsfrage, plausible Hypothese kurz durchgespielt, dann am Befund korrigiert (ohne künstliche Schweigepausen).
- **Fehlannahme-zu-Aha-Schleife (`fehlannahme_aha_schleife`):** Intuitiven Denkfehler ungeschönt formulieren und präzise zeigen, an welcher Abzweigung die Intuition abweicht.
- **Audio-Signatur / Leitmotiv-Satz (`sonic_anchor`):** Knapper, markanter Satz als rhetorische Klammer bei wiederkehrenden Wirkmechanismen.
- **Ein-Satz-Anker (`ein_satz_anker`):** Verdichtete Merksatz-Formel als Schlusspunkt innerhalb des ≥ 3-Schlüsselmessages-Takeaways (ersetzt das Takeaway nicht).
- **„Lautes Scheitern“ / Denk-Sackgasse (`lautes_scheitern`):** Eine scheinbar schlüssige Hypothese laut bis zum Widerspruch weiterdenken.
- **Gezielte Redundanz / Spiral-Wiederholung (`spaced_re_entry`):** Zentrales Prinzip nach 6–10 Minuten auf höherer Abstraktionsebene erneut herleiten.
- **Schlüsselbegriff-Schärfung (`schluesselbegriff_schaerfung`):** 1–3 zentrale Ankerbegriffe besonders präzise herausschälen (volle post-graduale Fachterminologie bleibt gemäß Abschnitt 0 erhalten).
- **Kontrafaktische Probe (`kontrafaktische_probe`):** 60-Sek.-„Was wäre ohne…?“-Einschub mit eigenem akustischem Trenner („Was kippt im Gesamtsystem ohne diesen Faktor?“).
- **Schätz- & Größenordnungs-Mini-Quiz (`schaetz_miniquiz`):** 2–3× pro Folge auf zentrale Schlüsselfakten (Kennzahl/Zeitspanne/Maßstab schätzen lassen und überraschend auflösen).
- **„Irrtum der Forschung“-Mini-Exkurs (`irrtum_der_forschung`):** Eine frühere, heute widerlegte Lehrmeinung augenzwinkernd aufgreifen und zeigen, wie Erkenntnis entsteht.

---

## 5. Dramaturgie-, Pacing- und Freiheits-Leitplanken

- **Einstieg (harmonisiert mit Abschnitt 0):** Keine Begrüßungsfloskeln. Unmittelbar Überblick + **mind. 3 konkrete fachliche Leitfragen**, danach sofortiger Einstieg über das gewählte Leitformat in den Hauptteil.
- **Flexible Argumentationsfunktionen (statt starrer Rollen):** Fließender Wechsel zwischen *Prüfer / Skeptiker*, *Übersetzer / Modellbauer* und *Einwand-Geber / Kontextualisierer* — ohne Monologe (max. 2–4 Sätze pro Turn).
- **Anti-Monotonie-Regel für Übergänge:** Verbot leerer Überleitungen wie `[BEISPIEL – NICHT ÜBERNEHMEN]` „Kommen wir nun zum nächsten Punkt“, `[BEISPIEL – NICHT ÜBERNEHMEN]` „Ein sehr spannender Aspekt ist auch…“ oder `[BEISPIEL – NICHT ÜBERNEHMEN]` „Kommen wir nun zu…“. Übergänge entstehen organisch aus ungelösten Einwänden, Gegenbeispielen/Anomalien oder Maßstabswechseln.
- **Taktung und kognitive Entlastung:** Regelmäßiger Zoom-Wechsel (Detail ↔ Gesamtsystem); **Dreier-Regel** (mehr als drei Faktoren hierarchisieren oder in zwei Blöcke trennen).
- **Faktentreue:** Alle kreativen Freiheiten gelten nur für Anordnung, Dynamik und Rhetorik. Kausalitäten, Datensätze, Ort-/Zeitangaben und Vorbehalte bleiben streng an den Fact-Layer gebunden.

### 5b. Lebendiges Frage-Antwort-Design & reiche Klangkulissen (alle Podcast-Arten)
Gilt übergreifend für **alle** Podcast-Arten und Formate (`immersive`, `deep_dive`, `debate`, `critique`, `brief` sowie alle 6 Leitformate):
- **Frage-Antwort-Ping-Pong & atmendes Tempo-Profil (Pflicht in jeder Folge):** Schneller, lebendiger **Frage-Antwort-Stil (max. 1–3 kurze Sätze pro Turn — keinerlei lange Erklär-Monologe!)** in einem **sehr freundlichen, kollegialen, humorvollen Gesprächsklima** — mit freundlicher Diskussion widersprüchlicher Erklärungsansätze und plausibler Alternativhypothesen (kein künstlicher „Advocatus Diaboli“-Rollentausch). **Atmendes Tempo-Profil (Pflicht):** gezielter Wechsel zwischen schnellen 1–2-Satz-Salven und kurzen, staunenden Mini-Pausen / Klang-Atmern vor Aha-Pointen oder nach Abschnittstrennern.
- **Interaktive & Serien-Elemente (Pflicht in jeder Folge):**
  - **Schätz- & Größenordnungs-Mini-Quiz (2–3× pro Folge auf Schlüsselfakten).**
  - **Direkte Fragen an den Zuhörer (1–2× pro Folge)** mit **klar hörbarem akustischem Trenn-Signal + kurzer Denkpause (2–3 Sek.)** zwischen Frage und Antwort.
  - **Serien-Querverbindungen & Ein-Satz-Brücke:** gezielte kurze Rückbezüge (1–2 Sätze) zu vorherigen Folgen, Ausblicke auf kommende Episoden (aus `plan.json` via `load_series_context()`) sowie eine Ein-Satz-Ausblicksbrücke direkt am Schluss des Takeaways (ohne Abschiedsfloskel).
- **Feste 3-Personen-Stammbesetzung (`audio_immersive_max_speakers`, Standard `3`, hart begrenzt auf 2–3):** Über alle Folgen hinweg dieselbe feste Besetzung im warmen, humorvollen deutschen Deep-Dive-Stil — **Stimme 1** (Hauptstimme A, Modellbauerin/Host: warm, begeisterungsfähig, humorvoll, hörbares Lächeln), **Stimme 2** (Hauptstimme B, Gesprächspartner/Fachexperte: sympathisch, witzig, schlagfertig, charmante kritische Gegenfragen & Alternativhypothesen mit Augenzwinkern — stets freundlich, niemals gereizt) und **Stimme 3** (**interdisziplinäre Gast-Stimme**: Fachexpertin/-experte aus einer ergänzenden Nachbardisziplin, z. B. Biologie in einer Geologie-Folge — ausdrücklich *nicht* bloß Gegenhypothesen-Stimme!). Bei 2 Stimmen stets Stimme 1 & 2, bei 3 Stimmen stets Stimme 1, 2 & 3; **3 Stimmen** sind erlaubt bei `vergleichs_duell`, `gerichts_quellen_verhoer`, `mikro_szene_sezierung`, `interview_zwei_experten` oder bei gesetzter Nachbardisziplin (`third_voice_discipline`).
- **Deutlich mehr Hintergrundgeräusche & 5–7 akustische Abschnittstrenner:** Reichhaltige, spürbare atmosphärische Hintergrundgeräusche (*Ambience*) mit **mehrfachem Kulissenwechsel** entlang der Folge (z. B. Natur-, Orts-, Kosmos-, Labor- oder Werkstattklänge) **sowie mindestens 5–7 klar hörbare akustische Trenn-Effekte zwischen den Gesprächsabschnitten** (nach den Leitfragen, bei jedem Themen-, Epochen-, Maßstabs- oder Hypothesenwechsel und vor dem Takeaway: kurze Szenen-SFX, Klang-Stinger, Übergangs-Swooshes oder kurz anschwellende Kulissen) — angenehm abgemischt, sodass die Stimmen jederzeit glasklar verständlich bleiben. Verboten sind nur übertönende/störend laute Effekte sowie moderne Alltags-Sound-Anachronismen (`Sirene`, `Handy`, `Klingelton`, `Techno`, `Automotor`, `Verkehrslärm`, `Smartphone`).
- **Show-Genre-Kopplung:** Jedes der 6 Leitformate ist fest an ein freundliches Frage-Antwort-Genre mit reicher Ambience und 5–7 Abschnittstrennern gekoppelt (*Kollegiale akademische Beweisprüfung*, *Packende Wissenschafts-Spurensuche ohne Gegenwartsbezug*, *Lebendiges Strategie-Briefing*, *Atmosphärisches Kurz-Hörbild + markanter Klang-Trenner*, *Spritziger Hypothesen-Vergleich*, *Pointierte Fakten-Entdeckungsreise*).
- **Intensitäts-Regler (`audio_immersive_intensity`):** `auto` (Standard) wählt `subtle` (klar hörbare Kulissen + mehrere Abschnittstrenner) für abstrakt-theoretische Folgen und `balanced` (reichhaltige mehrszenige Hintergrundgeräusche + 5–7 deutliche Abschnittstrenner) für schauplatz-/prozessstarke Folgen; alternativ fest auf `subtle` oder `balanced` einstellbar. Nach **2 Folgen `balanced` in Serie** erzwingt die Anti-Monotonie-Rotation im `auto`-Modus automatisch `subtle`.

### 5c. 8-Achsen-Anti-Monotonie-Rotation (auch bei thematisch nahen Folgen)
Damit aufeinanderfolgende Episoden desselben Buchs selbst bei sehr ähnlicher Sachlage akustisch und dramaturgisch klar unterscheidbar bleiben, erzwingt `audio_director.py` über `get_recent_episode_history()` zusätzlich zur Leitformat-Rotation **acht unabhängige Anti-Monotonie-Achsen**:
1. **Perspektiv-Linse (`acoustic_lens`, `!= Vorfolge`):** `labor_werkstatt`, `entscheidungs_dilemma`, `stoff_energie_fluss`, `zeugen_akteur`, `groessenordnung_schock`.
2. **Moderations-Dynamik (`host_dynamic`, `!= Vorfolge`):** `ruhig_sezierend` (*fokussiert-analytisch im freundlichen Frage-Antwort-Stil*), `temporeich_kontrovers` (*temporeich-pointiert im Ping-Pong — niemals gereizt*), `detektivisch_aufdeckend` (*neugierig & spielerisch*), `ironisch_scharfsinnig` (*humorvoll-scharfsinnig ohne Zynismus*).
3. **Spannungskurve / Pacing (`pacing_curve`, `!= Vorfolge`):** `kontrast_tiefenanalyse_zuspitzung`, `aufbau_kipppunkt_wechselspiel`, `parallelstraenge_kollision_synthese`.
4. **Werkzeug-Überlappung (`<= 1` zur Vorfolge):** Von den 2–4 gewählten Audio-Werkzeugen darf höchstens **1** direkt aus der vorherigen Folge wiederholt werden.
5. **Akustisches Orts-/Element-Motiv (`sound_motif_tag`, 2-Folgen-Cooldown, Immersive):** Kurzes Motiv-Stichwort; darf in den letzten 2 Vorfolgen nicht vorgekommen sein (Fallback-Pool: `dezent_stinger_neutral`, `epochen_raumhall_kurz`, `natur_element_kurz`, `werkstatt_instrument_kurz`).
6. **Intensitäts-Kontrast (`force_subtle`, Immersive `auto`):** Waren die letzten beiden Vorfolgen beide `balanced`, erzwingt der Linter in der nächsten Folge automatisch `immersive_intensity = "subtle"`.
7. **Einstiegs-Typ (`opening_archetype`, `!= Vorfolge`):** `paradoxe_beobachtung`, `schaetzfrage_einstieg`, `mini_hoerszene`, `epochen_alltagsthese`.
8. **Gesprächs-Konstellation (`conversation_mode`, `!= Vorfolge`):** `fachkollegen_gespraech` (2 St. auf Augenhöhe), `interview_ein_experte` (Host + 1 Fachexperte, 2 St.), `interview_zwei_experten` (Host + 2 Fachexperten mit interdisziplinärer Ergänzung, 3 St.).

---

## 6. Qualitäts-Checkliste (17 Kriterien: 7 Basis + 2 Immersive + 8 Anti-Monotonie)

`audio_director.py` prüft vor `generate_audio()` deterministisch alle **17 Kriterien** (Basis 1–7 & Anti-Monotonie 10–13, 16–17 immer; Immersive 8–9 & 14–15 bei `audio_format: "immersive"`):

| Prüfpunkt | Kriterium | Status |
| :--- | :--- | :--- |
| **1. Format-Rotation** | Weicht das Leitformat eindeutig von der direkten Vorfolge ab? | Automatisch via `audio_format_log.json` |
| **2. Werkzeug-Dosierung** | Genau 2 bis 4 Audio-Werkzeuge gezielt gewählt (ohne Duplikate)? | Automatisch via `lint_audio_brief()` |
| **3. Schlüsselbegriff-Schärfung** | 1 bis 3 zentrale Ankerbegriffe benannt (ohne Fachbegriffe zu kappen)? | Automatisch via `lint_audio_brief()` |
| **4. Immersion & No-Meta** | Keine Quellenerwähnung, keine Begrüßung/Verabschiedung, keine Gegenwarts-Anachronismen? | Automatisch via `lint_audio_brief()` |
| **5. Organische Übergänge** | Übergangsplan aus Einwänden/Anomalien/Maßstabswechseln, keine Floskeln? | Automatisch via `lint_audio_brief()` |
| **6. Anker-Formel** | Prägnante Ein-Satz-Anker-Formel für den Schluss des Takeaways vorhanden? | Automatisch via `lint_audio_brief()` |
| **7. Kontaminationsschutz** | Keine wörtliche Übernahme von `[BEISPIEL – NICHT ÜBERNEHMEN]`-Sätzen? | Automatisch via `lint_audio_brief()` |
| **8. Immersive-Stimmenlimit** | 2 St. bei `fachkollegen_gespraech`/`interview_ein_experte`; 3 St. bei `interview_zwei_experten`, `vergleichs_duell`, `gerichts_quellen_verhoer`, `mikro_szene_sezierung` oder gesetzter `third_voice_discipline` (nie > `audio_immersive_max_speakers`, max. 3)? | Automatisch bei `immersive` |
| **9. Immersive-Sounddesign** | Reichhaltige Ambience & 5–7 Abschnittstrenner; keine übertönenden Effekte und keine modernen Alltags-Sound-Anachronismen (`Sirene`, `Handy`, `Verkehrslärm` etc.)? | Automatisch bei `immersive` |
| **10. Perspektiv-Linse** | Gültige `acoustic_lens` gewählt und `!=` direkter Vorfolge? | Automatisch via `lint_audio_brief()` |
| **11. Moderations-Dynamik** | Gültige `host_dynamic` gewählt und `!=` direkter Vorfolge? | Automatisch via `lint_audio_brief()` |
| **12. Spannungskurve / Pacing** | Gültige `pacing_curve` gewählt und `!=` direkter Vorfolge? | Automatisch via `lint_audio_brief()` |
| **13. Werkzeug-Überlappung** | Höchstens 1 Werkzeug (`tool_overlap <= 1`) aus der direkten Vorfolge wiederholt? | Automatisch via `lint_audio_brief()` |
| **14. Sound-Motiv-Cooldown** | `sound_motif_tag` nicht leer (≥ 3 Zeichen) und nicht in den letzten 2 Vorfolgen genutzt? | Automatisch bei `immersive` |
| **15. Intensitäts-Kontrast** | Nach 2 Folgen `balanced` in Serie erzwingt `auto`-Modus `immersive_intensity = "subtle"`? | Automatisch bei `immersive` (`auto`) |
| **16. Einstiegs-Typ** | Gültiger `opening_archetype` gewählt und `!=` direkter Vorfolge? | Automatisch via `lint_audio_brief()` |
| **17. Gesprächs-Konstellation** | Gültiger `conversation_mode` gewählt und `!=` direkter Vorfolge (`interview_zwei_experten` erfordert `max_speakers >= 3`)? | Automatisch via `lint_audio_brief()` |

Das automatische **Format-Logbuch** wird pro Buch unter `<PRÄFIX>\audio_format_log.json` sowie lesbar als `<PRÄFIX>\<PRÄFIX>_Audio_Formatlogbuch.md` (inkl. Spalten `Konstellation & Einstieg`, `Linse & Dynamik`, `Pacing`, `Motiv`) fortgeschrieben.

---

## 7. Harmonisierter Steuerungs-Prompt (Phase 3) & Betriebsschalter

- **`audio_use_director = true` (Standard):** `audio_director.py` plant per 1 kompaktem NotebookLM-Chat-Call das JSON-Regie-Briefing (isoliert auf `[Buch-PDF, SKRIPT_AKTUELL_*, [STYLEGUIDE]_AUDIO_REGELN]` inkl. Nachbarfolgen aus `plan.json`), lintet alle 17 Kriterien (inkl. bis zu 2 Retries bzw. deterministischem 8-Achsen-Rotations-Fallback), speichert das Format-Logbuch und übergibt den Regie-Block an `generate_audio()` — **stets unter Vorrang der 6 Kernregeln** (≥ 3 Leitfragen, ≥ 3 Takeaway-Schlüsselmessages, historische Immersion, post-graduale Fachterminologie, Ort & Zeit, keine Quellenerwähnung).
- **`audio_use_director = false` (Direkt-Modus):** Überspringt den Extra-Chat-Call, den 17-Punkte-Linter und das Format-Logbuch; `[STYLEGUIDE]_AUDIO_REGELN` wird dennoch isoliert als Quelle übergeben, und die 6 Kernregeln greifen direkt in `generate_audio()`.
