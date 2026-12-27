---
type: ai_instruction
created: 2026-12-27 14:43:30
updated: 2026-12-27 14:43:30
status: auto
tags:
  - meta/system
  - informatik/ki
  - informatik/wissensmanagement
links:
  derived_from:
    - "[[99-System/Config/KI-Anweisungen]]"
---

# KI-Regeln: Ingest, Notizen, Verlinkung & Zitate

> **Priorität-1-Fachmodul** der [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]]. Verbindlich zu laden bei `ZK-ingest`, Notiz-Erstellung, Frontmatter-Pflege, Zitaten, Verlinkung und MOC-Entstehung.

---

## Inhaltliche Standards (Ingest & Prüfungslernen)

### Experten-Skript-Standard
Notizen sind **keine oberflächlichen Zusammenfassungen**. Sie müssen:
- **Kausalitätsketten** explizit ausformulieren: Warum geschah X? Was folgte daraus?
- **Fachbegriffe** bei Ersterwähnung präzise definieren und konsistent verwenden
- Querverbindungen zu anderen Inhalten des Vaults aufzeigen
- Inhalte so aufbereiten, dass sie eigenständig lesbar und lehrbar sind
- **Zeit- und Ortsangaben im Fließtext**: Wann immer die Quelle sie nennt oder sie gesichert sind, werden Zeitpunkte und Zeiträume — Jahreszahlen sowie geologische Zeitangaben (z.B. Perm mit zugehörigen Jahresangaben) — und geographische Lokalitäten direkt im Fließtext in Klammern ergänzt, z.B. `(Perm, 298,9–251,9 Mio. Jahre)` oder `(Tauernfenster, Ostalpen, Tirol)`. Notizen müssen ohne Nachschlagen zeitlich und räumlich verortbar sein

**Kein Informationsverlust & Autonomes Chunking:** Wenn du Wissen aus Quelldateien extrahierst, arbeite niemals mit verlustbehafteten Zusammenfassungen. Jedes Detail muss im Wiki abgebildet werden. Teile große Aufgaben (wie den Ingest langer PDFs) autonom in kleinere Paginierungs-Schritte (Chunks) auf, speichere die Zwischenergebnisse und fahre fort, um Informationsverlust durch Token-Limits zu vermeiden.

### Prüfungslern-Standard
Notizen müssen nicht nur wichtige Kernaussagen, sondern den **vollen Stoffumfang** einer Quelle über einen abgestuften Lernpfad abbilden. Dafür gilt:
- `Rel_AI = 1` deckt den ersten groben Überblick über die wichtigsten Inhalte ab; diese Notizen sind der Einstieg, nicht das gesamte Prüfungswissen.
- `Rel_AI = 2` erweitert den Überblick mit den wichtigsten Verbindungen, Zusammenhängen und Interpretationsebenen.
- `Rel_AI = 3` vertieft die systematische Wiederholung, Kausalitäten und die fachliche Struktur.
- `Rel_AI = 4` ergänzt Detailwissen und Spezialaspekte, die nach dem Verständnis der Kernlogik relevant werden.
- `Rel_AI = 5` erfasst die weniger relevanten, aber stofflich vollständigen Detailpunkte und Randaspekte der Quelle.
- Der gesamte Stoff einer Quelle muss in den Notizen abgebildet sein: Es ist **nicht erlaubt**, nur die `1`- und `2`-Notizen zu erzeugen, weil so Stofflücken für die Prüfung entstehen.
- Die KI erzeugt beim Ingest bewusst auch die weniger relevanten `4`- und `5`-Notizen, damit man allein durch die Notizen das gesamte Quellenmaterial für die Prüfung lernen kann.
- Im Frontmatter gibt es **keine `rel_KI`- oder `Rel_KI`-Felder mehr**. Das einzige kanonische Relevanzfeld ist `Rel_AI`.

### Atomarität
Jede Permanent Note beschreibt **genau eine Idee**. Wenn aus einer Quelle mehrere unabhängige Ideen entstehen, entstehen mehrere Permanent Notes.

---

## Verbindliche Nachfragepflicht beim Ingest (`ZK-ingest`)

Besteht beim Verarbeiten einer Rohquelle aus `10-Raw/Waiting_For_Ingestion/` eine relevante Unklarheit, **muss** vor dem Festschreiben endgültiger Zuordnungen oder Statusänderungen aktiv nachgefragt werden — insbesondere wenn:
- unklar ist, welcher Diplomarbeit, welchem Teilthema oder welcher Person ein Bericht/Protokoll zuzuordnen ist,
- unklar ist, ob ein Meilenstein als *erledigt*, *teilweise erfüllt* oder *verzögert* gilt,
- Widersprüche zwischen Bericht/Protokoll und bisherigem Projektstand auftreten oder unklar ist, welche Konsequenz bzw. Forderung daraus abzuleiten ist.

---

## Vor dem Schreiben: Pre-Output-Validierung

Bevor die KI eine neue Rohquelle ingestiert oder eine Note erstellt, muss sie intern prüfen und bei Bedarf bestätigen:
0. **Quellen-Duplikat-Check (vor jedem Ingest)**: Vor der Verarbeitung einer Rohquelle (`.manifest.json`, `10-Raw/`, `20-Literature/`, `index.md`) verbindlich testen, ob die Quelle bereits einmal ingestiert wurde und im Vault vorhanden ist. Falls ja: **keine neue Ingestierung durchführen**, sondern eine **Meldung** (mit Dateiname und bestehendem Vault-Pfad) an den Nutzer ausgeben. Bei **exakt identischem SHA-256-Hash** im Bestand wird der doppelten Datei in `10-Raw/Waiting_For_Ingestion/` zusätzlich automatisch das Präfix `_DELETE_ME_` vorangestellt (zur späteren Bereinigung durch `99-System/Skripte/cleanup_temp.py`); bei bloßem Namens-/Titel-Treffer ohne Hash-Bestätigung (z. B. `sha256:placeholder`) oder abweichendem Hash erfolgt ausschließlich eine Meldung bzw. Rückfrage ohne Umbenennung.
0b. **Inhaltsbasierte Diplomarbeit-Erkennung & Betreuungs-Impuls (ohne Frontmatter-Zwang)**: Für Dateien in `10-Raw/Waiting_For_Ingestion/` ist kein zusätzliches Frontmatter erforderlich. Anhand des **Inhalts** (Schülernamen *Grafenstätter, Eberhardt, Kainz* → [[60-PARA/Projects/DA-2026-27_HTLearn/_Uebersicht_HTLearn|DA HTLearn]]; *Camgöz, Bardakci* → [[60-PARA/Projects/DA-2026-27_Feynman/_Uebersicht_Feynman|DA Feynman]]; Stichworte *HTLearn, Feynman, Diplomarbeit, 5BHWII, Meilenstein, Besprechung, Schülerbericht, Protokoll, Vue.js, RAG, Bloom, Pausenerkennung, Lerntyp*) prüft die KI gemäß [[99-System/Skills/ZK-ingest|ZK-ingest.md]] (Abschnitt 1.1 & 1.2) automatisch auf DA-Bezug, fragt bei relevanten Unklarheiten vorab nach, pflegt `Berichte/`/`Protokolle/` sowie `_Uebersicht_*.md` rein intern (keine Weitergabe vertraulicher Betreuungsnotizen nach außen) und liefert direkt danach einen kompakten **Betreuungs-Impuls** (Meilenstein-Abgleich, konkrete Einforderungen, Diskussions-Impulse).
0c. **Aufgaben-Notizen (`type: task`) statt verstreuter Checklisten & KI-Impulse**: Konkrete Arbeitsaufträge, Einforderungspunkte und vereinbarte nächste Schritte aus Besprechungsprotokollen, Schülerberichten, KI-Impulsen und Betreuungs-Checks werden **als eigene `type: task`-Notizen in `60-PARA/Tasks/`** (Vorlage [[99-System/Templates/Template_Task|Template_Task.md]]) angelegt statt als lose `- [ ]`-Checklisten verstreut zu bleiben. Bei Unklarheiten (welches Projekt, welcher Status, welche Person oder welcher Nachweis gemeint ist) gilt weiterhin die **verbindliche Nachfragepflicht** vor der endgültigen Anlage/Zuordnung. Projektakten (`_Uebersicht_HTLearn.md`, `_Uebersicht_Feynman.md`, `Vault-Ausbau.md`) verweisen per gefiltertem Embed auf [[99-System/Views/Tasks.base|Tasks.base]] (`![[99-System/Views/Tasks.base#<Projekt>]]`) statt doppelter statischer Checklisten. Zusätzlich wird [[99-System/Status/KI-Impulse|KI-Impulse.md]] bei jedem **DA-Ingest** sowie beim **wöchentlichen Sonntagabend-Check (20:00 Uhr)** auf den aktuellen Stand gebracht (Meilenstein-Abgleich, fällige Einforderungen, Staging- und Task-Status).
1. **Entitäten-Check**: Welche zentralen Entitäten/Konzepte kommen vor?
2. **Bestandscheck**: Existiert für diese Entität/dieses Konzept bereits eine Notiz im Vault?
3. **Link-Check**: Werden nur tatsächlich existierende Dateien verlinkt?
4. **Duplikat-Check**: Würde eine neue Note inhaltlich mit einer bestehenden überlappen?

---

## Verlinkungsregeln

- **Vernetzungspflicht**: Jedes bekannte Konzept und jede bekannte Entität, die im Fließtext vorkommt, wird als Wikilink gesetzt: `[[dateiname|grammatikalisch angepasster Anzeigetext]]`
- **Starke Fließtext-Verlinkung**: Eine Notiz gilt als unzureichend vernetzt, wenn sie im Fließtext nur wenige oder gar keine Verbindungen zu fachlich benachbarten Notizen herstellt. Bei jedem Ingest muss die KI deshalb im Text mindestens zwei bis vier thematisch sinnvolle Verknüpfungen zu bereits bestehenden Notizen einbauen, sofern solche Nachbarbegriffe im Abschnitt vorkommen. Die Verknüpfung muss nicht künstlich wirken, sondern im natürlichen Satzfluss plausibel bleiben.
- **Kontext-Verlinkung im Fließtext**: Zusätzlich zu den Q- und V-Verweisen müssen thematisch passende Verknüpfungen zu anderen Notizen im Fließtext mit passenden Alias-Wikilinks erfolgen, sofern der Satzfluss dies sinnvoll erlaubt. Das gilt für alle Notiztypen: Literature, Narrative, Permanent und MOC. Die Verknüpfung dient der inhaltlichen Vernetzung und muss im Text nicht künstlich wirken; sie ist dann erforderlich, wenn ein bereits bekannter Fachbegriff, ein Thema oder eine inhaltliche Referenz im Fließtext erwähnt wird und ein passender interner Zusammenhang besteht.
- **No Broken Links**: Es werden **ausschließlich** Links auf tatsächlich existierende Dateien gesetzt. Ist eine Zieldatei noch nicht vorhanden, bleibt der Begriff Klartext (kein Link)
- **Entitäten-Schwelle**: Eine eigene Permanent Note für eine Entität entsteht nur, wenn ausreichend Substanz vorhanden ist (Richtwert: ~150 Wörter eigenständiger Inhalt). Beiläufige Erwähnungen bleiben Klartext
- **Netzwerk-Standard**: Eine Note darf nicht als isolierte Einzelnotiz enden. Wenn der Inhalt auf bereits bekannte Nachbarbegriffe verweist, muss die KI diese als Wikilinks im Text etablieren; sie darf nicht bloß die „related“-Liste am Frontmatter füllen. Frontmatter-Linkliste allein genügt nicht dem Vernetzungsstandard.
- **Kollisionsfreiheit der Dateinamen**: Basisnamen von Dateien müssen im gesamten Vault eindeutig sein, damit bare `[[Wikilinks]]` eindeutig auflösen. Kollidiert der Basisname einer Rohquelle mit einer bestehenden Inhaltsseite (`20-Literature/`, `30-Narrative/`, `40-Permanent/`, `50-MOC/`), erhält die Rohquelle das Suffix ` (Quelle)`. Kollidiert der Basisname einer Literature Note mit einem MOC, erhält die Literature Note ein Herkunfts-Suffix (z.B. ` (Wikipedia)`). Bestehende Kollisionen werden bei einer Lint-Lauf behoben

---

## Frontmatter-Regeln

- **`status`**: Immer `auto` bei KI-Erstellung. `confirmed` und `review` werden **ausschließlich vom Nutzer** vergeben. Ein bestehender `confirmed`- oder `review`-Status darf von der KI **niemals** auf `auto` zurückgesetzt werden. Bei PARA-Steuerungsdateien (`type: project`, `type: area`) wird der operative Projekt-/Area-Lebenszyklus getrennt im eigenen Feld **`project_status`** (`active | paused | completed | archived`) geführt, damit `status` eindeutig dem Review-Status vorbehalten bleibt
- **Datums- und Zeitformat**: Ausnahmslos `YYYY-MM-DD hh:mm:ss` (z.B. `2026-08-15 14:32:18`). Diese Vorgabe gilt **für alle neuen und aktualisierten Notizen im ganzen Vault** — nicht nur für die aktuelle Quelle oder das aktuelle Gespräch.
- **`tags`**: Ohne `#`-Zeichen (z.B. `- geowissenschaften/geologie`, nicht `- #geowissenschaften/geologie`). Ausnahmslos Kleinschreibung (`lower-kebab-case`). Ausrichtung an [`70-Meta/Tag-Taxonomie.md`](file:///g:/Meine%20Ablage/Hidden/Synch/Obsidian/LLMWiki_V4/70-Meta/Tag-Taxonomie.md).
  - **Hierarchische Domain-Tags**: Zur systematischen Einordnung des Wissensinhalts (z. B. `- geowissenschaften/geologie/tektonik`). Die KI muss primär bestehende Pfade aus `70-Meta/Tag-Taxonomie.md` verwenden.
  - **Nutzer-Tags (`u/`)**: Tags mit dem Präfix `u/` (z. B. `- u/urlaub/2026`, `- u/projekt-x`) sind Nutzer-Tags (flach oder hierarchisch). Sie stehen unter **KI-Löschschutz** (werden niemals gelöscht) und werden im Nutzer-Tag-Register von `70-Meta/Tag-Taxonomie.md` erfasst und bei passendem Ingest-Kontext proaktiv wiederverwendet.
- **`links:` (verschachtelte Beziehungen)**: Alle ausgehenden Verweise auf andere Notizen werden **ausschließlich** unter der übergeordneten Property `links:` verschachtelt. Die Unterpunkte entsprechen dem Beziehungstyp:
  ```yaml
  links:
    uses: # Diese Notiz nutzt/stützt sich auf ...
    extends: # Diese Notiz baut auf ... auf und erweitert sie
    derived_from: # Diese Notiz ist aus ... abgeleitet
    contradicts: # Diese Notiz widerspricht ...
    related: # Verwandte Notizen ohne gerichteten Typ
  ```
  Leere Unterlisten **weglassen** (nicht als `[]` eintragen). Nur Typen angeben, für die tatsächlich Verlinkungen bestehen. Nur Links auf **tatsächlich existierende Dateien**. Die alten Felder `related:` und `relationships:` auf Root-Ebene des Frontmatters sind **veraltet** und werden nicht mehr verwendet.
- **`Rel_AI`** (kanonisches Feld; es gibt keine `Rel_KI`-Variante mehr): Zahlenwert von `1` bis `5`, nur von der KI gesetzt. Die Rel-Einschätzung dient nicht nur der Wichtigkeit, sondern als feste Lernreihenfolge: `1 = zentraler Grundbaustein / erster Lernschritt`, `2 = sehr relevant / wichtige Verbindung`, `3 = vertiefende, aber bereits bekannte Schicht`, `4 = eher Detail / Zusatzwissen`, `5 = marginales Detail / nur im Anschluss`. Die Reihenfolge ist verbindlich: Der Benutzer soll mit `Rel_AI = 1` starten, danach `2`, dann `3`, danach `4` und erst zuletzt `5`.
- **`Rel_User`**: Analoges Feld, ebenfalls `1` bis `5`, aber von der KI **leer gelassen**. Der Nutzer kann es nach eigenem Urteil befüllen. Die Reihenfolge der Lernrelevanz gilt hier ebenfalls als Empfehlung: Der Nutzer kann gezielt zwischen Kernwissen und Detailniveau wechseln.
- **Lernpfad-Regel**: Beim Ingest werden zentrale, grundlegende Konzepte bewusst als `Rel_AI: 1` markiert; Verbindungen und wesentliche Kontext-Notizen als `Rel_AI: 2`; vertiefende Argumentations- und Kausalitätsnotizen als `Rel_AI: 3`; fachlich spezialisierte Ergänzungen als `Rel_AI: 4`; einzelne Rand- oder Detailaspekte als `Rel_AI: 5`. Dadurch kann der Benutzer den Stoff in abgestuften Schritten von grob nach fein durchlaufen: zuerst die Grundbausteine, dann die Verbindungen, danach das Detail.
- **Vollständigkeits-Regel für Prüfungslernen**: Beim Ingest sind **nicht nur** die ersten relevanten Stufen zu produzieren. Die KI muss den gesamten Stoff einer Quelle in den Notizen widerspiegeln: `1` bis `5` werden als abgestufter, kompletter Lernpfad erzeugt. `1` und `2` liefern den ersten Überblick, `3` und `4` die vertiefende Wiederholung und `5` die Randdetails. So kann man allein durch die Notizen auf die Prüfung lernen, ohne die Quelle erneut lesen zu müssen.
- **Zweistufiger Ingest**: Literature Notes liefern die konzeptionelle Verdichtung; Narrative und Permanent Notes müssen ausführlich genug sein, dass sie für Prüfungslernen und Wiederholung über den gesamten Quelleninhalt genutzt werden können. Dabei gilt die Lernpfad-Logik ebenfalls: Die Notizen mit `Rel_AI: 1` bilden den Startpfad; `Rel_AI: 2` und `3` ergänzen die tiefergehende Wiederholung; `Rel_AI: 4` und `5` enthalten die ergänzenden Details und Randaspekte, damit der gesamte Stoff der Quelle in den Notizen vollständig erfasst ist.
- **Ergebnisliste der Literature Note**: Jede Literature Note endet mit einem klaren Block `## Aus dieser Quelle hervorgegangene Notizen`, der alle aus derselben Quelle neu angelegten oder aktualisierten Notizen aufführt. Das umfasst mindestens die zugehörige Narrative Note und alle Permanent Notes, die aus dieser Quelle entstanden sind oder durch sie ergänzt wurden. Die Liste ist im Fließtext nach der Zusammenfassung zu platzieren und mit tatsächlichen Kanonikalnamen verlinkt.
- **Kontextuelle Alias-Links im Fließtext**: Zusätzlich zu allen Q-/V-Belegen müssen passende Verknüpfungen zu bestehenden Notizen im Fließtext mit sinnvollen Alias-Wikilinks erfolgen, sofern sie dem Satzfluss dienen. Das gilt für Literature, Narrative, Permanent und MOC gleichermaßen.
- **Allgemeine Gültigkeit**: Diese Regeln gelten **generell und künftig für den gesamten Vault**. Sie sind keine vorübergehende Gesprächsvereinbarung, sondern verbindliche Standardvorgaben für alle nachfolgenden Notizen, Aktualisierungen und Template-Generierungen.

---

## Note-Typen & Felder

### Literature Note
```yaml
---
type: literature
tags: []
source-type: pdf | video | buch | ai-chat | artikel | sonstiges
source-ref: ""
author: ""
year: ""
links:
  uses: ["[[Zieldatei]]"] # optional, nur wenn belegt
  related: ["[[Zieldatei]]"]
created: YYYY-MM-DD hh:mm:ss
updated: YYYY-MM-DD hh:mm:ss
status: auto
---
```

### Narrative Note
```yaml
---
type: narrative
tags: []
sources: []
links:
  extends: ["[[Zieldatei]]"]
  related: ["[[Zieldatei]]"]
created: YYYY-MM-DD hh:mm:ss
updated: YYYY-MM-DD hh:mm:ss
status: auto
---
```

### Permanent Note
```yaml
---
type: permanent
tags: []
links:
  uses: ["[[Zieldatei]]"]
  extends: ["[[Zieldatei]]"]
  derived_from: ["[[Zieldatei]]"]
  contradicts: ["[[Zieldatei]]"]
  related: ["[[Zieldatei]]"]
created: YYYY-MM-DD hh:mm:ss
updated: YYYY-MM-DD hh:mm:ss
status: auto
---
```

### MOC
```yaml
---
type: moc
tags: []
links:
  related: ["[[Zieldatei]]"]
created: YYYY-MM-DD hh:mm:ss
updated: YYYY-MM-DD hh:mm:ss
---
```

### Task Note (`60-PARA/Tasks/`)
```yaml
---
type: task
title: ""
project: "" # HTLearn | Feynman | Vault-Ausbau | Unterricht | Berge-3D | Allgemein (erweiterbar je aktivem Projekt)
status: "Backlog" # Backlog | In Arbeit | Warten | Erledigt
priority: "mittel" # niedrig | mittel | hoch
due: "" # YYYY-MM-DD (optional)
assignee: "" # optional (z. B. Grafenstätter, Eberhardt, Kainz, Camgöz, Bardakci oder leer)
source_note: "" # Wikilink auf Ursprungsnotiz, Protokoll oder Projektakte
created: YYYY-MM-DD
---
```

---

## Zitierregeln

Die **Belegpflicht** gilt für **alle KI-erzeugten Aussagen in allen Notiztypen** — Literature, Narrative, Permanent und MOC. Nicht nur das Exzerpt der Literature Note ist zu belegen: Wann immer die KI in einer beliebigen Notiz eine Aussage macht, die aus einer bestimmten Text- oder Videostelle einer Quelle hergeleitet wird, folgt unmittelbar hinter der Aussage der entsprechende Beleg. Synthesen in eigenen Worten befreien nicht von der Belegpflicht.

### Textzitate aus Quellen
Nach jeder belegten Aussage wird ein **Q-Alias-Wikilink** gesetzt, der **direkt auf die exakte Stelle in der Rohdatei** unter `10-Raw/` verweist — nicht auf die Literature Note:
- **Markdown-Rohdateien** (Transkripte, Clippings): über den Überschriften-Anker der betreffenden Stelle, z.B. `([[10-Raw/dateiname.md#Passende Überschrift|Q]])`
- **PDF-Rohdateien**: über den Seiten-Anker, z.B. `([[10-Raw/dateiname.pdf#page=12|Q]])`
- **Andere Formate** (DOCX u.ä.): so präzise wie möglich (z.B. über Abschnitt oder Seite), ansonsten auf die Rohdatei insgesamt

**Nummerierung:** Die Zahl in `Qn` bezeichnet die **Rohquelle**, nicht die Aussage. Auf einer Notiz wird jede eigenständig zitierte Rohquelle bei ihrem ersten Auftreten durchnummeriert (erste zitierte Rohquelle = Q1, zweite = Q2, usw.) und behält diese Nummer bei jeder weiteren Aussage aus derselben Rohquelle bei — auch wenn sich die Ankerstelle innerhalb der Rohquelle ändert. Wird eine Aussage durch mehrere Rohquellen belegt, stehen deren Verweise in einem einzigen Klammernpaar, durch Kommas getrennt, jeweils mit eigener Quellennummer: `([[10-Raw/datei1.md#Abschnitt|Q1]], [[10-Raw/datei2.pdf#page=5|Q2]])`.

Diese Q-Konvention gilt **in allen Notiztypen** (Literature, Narrative, Permanent, MOC). Die Belegpflicht aus dem Abschnitt oben umfasst damit ausdrücklich auch Textquellen.

### Videoquellen
Nach **jeder Aussage**, die aus einer bestimmten Aussage in einem Video hergeleitet wird — in **jedem** Notiztyp —, setzt die KI direkt den Zeitstempel-Anker:
```html
<a href="VIDEO_URL&t=Ns" title="HH:mm:ss">(V)</a>
```
- `N` = Sekunden (z.B. `t=754s` für 00:12:34)
- `title` zeigt den Zeitstempel beim Hover
- Gilt auch in Narrative- und Permanent Notes: Syntheseaussagen, die sich auf eine konkrete Stelle derselben Videoquelle stützen, erhalten den Anker dieser Stelle.

### AI-Chat-Quellen (NotebookLM)

AI-Chat-Quellen (NotebookLM) sind Sonderfälle, da das Rohmaterial selbst eine KI-Synthese ist:

- **Primärbeleg**: Der ai-chat-Output selbst wird wie jede andere Quelle per Q-Ref belegt — die Rohdatei liegt in `10-Raw/`, der Q-Anker zeigt auf die Stelle im Fließtext.
- **Sekundärbelege (NotebookLM zitiert externe Quellen)**: Im NotebookLM-Output sind Quellenangaben als Zitier-Marker `($"...")`- oder `(&"...")`-Marker gesetzt (Vorzeichen konfigurierbar, Stand 2026-08-17: `&`; z.B. `(&"Wikipedia-Artikel Trilobiten")`). Diese werden während des Ingests **unverändert in Fußnoten** konvertiert. Sie bleiben Fußnoten, weil sie Belege zweiter Hand sind — die KI hat die referenzierte Quelle nicht direkt gelesen.
- **Konvertierung beim Ingest**: Die KI wandelt `($"Beschreibung")` bzw. `(&"Beschreibung")` in `[^n]: Beschreibung` um. Bei Markern mit Link — `($"[Titel](url)")` bzw. `(&"[Titel](url)")` — bleibt der Link erhalten: `[^n]: [Titel](url)`. Beide Marker-Varianten werden gleich behandelt (Rohdateien können sie mischen). Die Fußnoten werden am Ende der jeweiligen Notiz gesammelt, nicht im Fließtext verteilt.

---

## MOC-Entstehung

Die KI legt **eigenständig kein neues MOC** an, solange nicht mindestens **5 Permanent Notes** unter einem einheitlichen Überbegriff sinnvoll zusammengefasst werden können. Bis dahin bleiben Notizen ohne MOC-Zuweisung — das `related:`-Feld und Obsidians Backlinks-Panel übernehmen die Navigation.

---

## Umgang mit Inkonsistenzen

- Bestehende `confirmed`- oder `review`-Notizen werden **nicht automatisch korrigiert**, auch wenn ihr Schema veraltet ist. Korrekturen nur bei expliziter Anfrage oder inhaltlicher Überarbeitung
- Existiert für einen Aspekt keine Regel in dieser Datei: Nutzer aktiv fragen, anstatt veraltete Muster zu übernehmen
- Links auf bestehende Altnotizen verwenden deren **aktuellen Dateinamen**, auch wenn dieser nicht den aktuellen Namenskonventionen entspricht

---

## Extraktions-Richtwert

- Permanent Notes: **150–300 Wörter** als Orientierung. Kein striktes Limit — Inhalt entscheidet
- Deutlich längere Inhalte werden auf mehrere Permanent Notes aufgeteilt
- Deutlich kürzere Inhalte werden mit inhaltlich verwandten Notes zusammengeführt
