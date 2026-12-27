 

# Skill: Academic Podcast Series Producer (`/podcast-producer`)

## Beschreibung
Dieser Skill transformiert ein umfangreiches Sachbuch oder Quellendokument schrittweise in eine strukturierte, mehrstaffelige akademische Podcast-Serie. Er umfasst die Konzeption, Skripterstellung, Audio-Generierung und das Erstellen einer standardisierten Dateinamen-Zuordnungstabelle im Studio.


Dieses Dokument dient als verbindliche Systemanweisung für die Erstellung von Inhalten in diesem Notebook. NotebookLM hat alle nachfolgenden Regeln strikt auf sämtliche verfügbaren Quellen anzuwenden.

  

**1. ALLGEMEINER PRODUKTIONSSTANDARD (TONALITÄT UND TIEFE)**

- **Akademisches Niveau:** Die Diskussionen müssen auf post-gradualem Forschungsniveau geführt werden. Die Verwendung von präziser Fachterminologie aus den Quellen ist zwingend erforderlich.
- **Diskussionsstil (No-Meta-Talk & keine Quellenerwähnung):** Die Sprecher diskutieren die fachlichen Inhalte direkt. **Die zugrundeliegenden Quellen, Bücher, Dokumente oder Autoren als „Quelle“ dürfen an keiner Stelle erwähnt werden.** Formulierungen wie „In dieser Quelle steht...“, „Das Buch beschreibt...“, „Die Autoren legen dar...“ oder „Laut dem vorliegenden Text...“ sind strikt untersagt. Es soll so wirken, als würden zwei Experten einen direkten wissenschaftlichen Diskurs führen.

- **Historische/Fachliche Immersion:** Es dürfen keinerlei Bezüge zur Gegenwart, zu modernen Alltags-Technologien oder zur heutigen Relevanz hergestellt werden (außer bei explizit zeitgenössischen Themen). Die Diskussion bleibt rein im methodischen Kontext der Forschungsinhalte.

- **Tonalität & Gesprächsdynamik (Lebhaft, kontrovers & humorvoll — keine Monologe):** Kein werblicher Enthusiasmus und kein inhaltsleerer Smalltalk, aber ein **lebendiges, schlagfertiges und durchaus humorvolles** Streitgespräch auf hohem akademischem Niveau. **Striktes Monolog-Verbot:** Jeder Redebeitrag umfasst **höchstens 2 bis 4 Sätze** (ca. 25–65 Wörter). Die Sprecher reden sich direkt an, haken unmittelbar nach, stellen sich gegenseitig kritische Fragen, widersprechen sich sachlich und nehmen **unterschiedliche wissenschaftliche Standpunkte** ein, um das Wissen im echten Dialog zu vermitteln.

- **Struktur (Fragestellungen zu Beginn & Takeaway am Ende):**
  - **Keine Floskeln:** Begrüßungen, Verabschiedungen, Besprechungen der Quellen oder allgemeine Einleitungen zum Gesamtwerk sind untersagt.
  - **Beginn jeder Folge (Überblick & Leitfragen):** Jede Folge beginnt unmittelbar mit einem knappen, sachlichen Überblick und **mindestens drei konkreten fachlichen Fragestellungen**, die im Laufe der Folge beantwortet werden. Direkt im Anschluss steigen die Sprecher _in medias res_ in die vertiefte Argumentation ein.
  - **Ende jeder Folge (Takeaway & Schlüsselmessages):** Am Ende jeder Folge steht ein prägnantes **Takeaway aus mindestens drei Schlüsselmessages** (ohne Verabschiedungsfloskeln). Wo immer passend, sollen diese Schlüsselmessages **direkt die zu Beginn der Folge formulierten Fragestellungen beantworten**.

- **Zeit- und Ortsangaben (Historische & geographische Verortung):** Wann immer passend, müssen bei Ereignissen, Personen, Institutionen, Entwicklungen oder Funden **sowohl die geographischen als auch die historischen Angaben** präzise benannt werden — also **Ort** (konkrete geographische Lokalität, Stadt, Region oder Fundort) **und Zeit** (konkrete **Jahreszahl**, Zeitraum oder **Epochenangabe**, einschließlich historischer Epochen sowie geologischer Zeitangaben wie z. B. Perm mit zugehörigen Jahresangaben), soweit in den Inhalten vorhanden. Alle Aussagen bleiben so in Skripten und Audio-Dateien eindeutig zeitlich und räumlich verortbar.

- **STRIKTES ANTI-REDUNDANZ-PRINZIP (Atomare Modularität):** Jede Folge steht inhaltlich absolut für sich allein. Das "große Ganze" darf nicht in jeder Folge neu erklärt werden. Wenn Themen aus anderen Episoden der Serie referenziert werden müssen, darf dies **maximal in einem beiläufigen Halbsatz** geschehen (z.B. „Aufbauend auf den Erkenntnissen zur Schlingentektonik sehen wir hier...“). Eine inhaltliche Wiederholung oder erneute Erklärung bereits behandelter oder noch kommender Konzepte ist strengstens untersagt.
- Falls vom Benutzer nicht anders angegeben, soll das Skript für jede Podcast-Folge etwa 2500 bis 3000 Wörter umfassen.
    
    
## Steuerungs-Befehle (Slash-Commands)

### 1. Structure & Curriculum Planning
`/podcast-plan 
- **Ziel:** Erstellt eine mehrstaffelige Serienstruktur basierend auf den angegebenen Quellen; die Struktur wird im Studio als eine Datei angelegt
- **Logik:**
  - **Staffel 0 (Überblick):** eine passende Anzahl von Folgen für das Makro-Bild / die Gesamtzusammenfassung des Buches (Folge `00-00` als Gesamtüberblick, gefolgt von `00-01` bis `00-XX`).
  - **Staffeln 1–N (Vertiefung):** Löst die Hauptkapitel des Buches in eigene Themensektoren auf (so viele Folgen für jede Staffel, wie für eine vollständige Behandlung der Quelle nötig sind).
  - **Nummerierungsregel (`SS-FF`):** Staffel- und Folgennummer werden **immer zweistellig mit führenden Nullen** formatiert (z. B. `00-00`, `00-01`, `01-01`, `01-10`, `02-01`, `10-01`), damit die alphabetische Dateisortierung stets der tatsächlichen Episodenreihenfolge entspricht.
  - Jede Folge erhält einen prägnanten, neugierig machenden Titel.

---

### 2. Master Script Generation
`/podcast-skript`
- **Ziel:** Generiert ein umfassendes Master-Dokument (Report) im Studio mit den vollständigen Dialog-Skripten für alle Staffeln.
- **Anforderungen:**
  - Akademisches Niveau: Tiefgründiges Gespräch zwischen zwei Fachexperten.
  - Konkrete Zitate, Primärquellen, Inschriften und historiographische Debatten aus dem Quellentext verarbeiten.
  - Klare Sprecherrollen und strukturierte Abschnitte pro Folge.
  - **Format für nahtlose Colab-Audio-Übergabe:** Jede Folge wird mit eindeutigem Kopf, zwei Sprecherrollen (`SPRECHER_A:` und `SPRECHER_B:`) und Abschlussmarker formatiert:
    ```text
    === FOLGE: 00-00 | Titel der Folge ===
    SPRECHER_A: ...
    SPRECHER_B: ...
    === ENDE FOLGE ===
    ```
  
*   **STRIKTE SKRIPTLÄNGE UND BATCH-ERZEUGUNG (Chunking-Pflicht):**
    *   **Keine Komprimierung:** Jede Folge MUSS streng die volle vorgegebene Länge besitzen (standardmäßig 2.500 bis 3.000 Wörter pro Folge). Das Zusammenquetschen, Kürzen oder stichwortartige Zusammenfassen mehrerer Folgen, um sie in ein einziges Gesamtdokument zu zwingen, ist strikt untersagt.
    *   **Etappenweise Dokumentenerzeugung:** Da ein einzelner Bericht aufgrund von Zeichenlimits nur eine bestimmte Anzahl von Folgen in voller Länge fassen kann, erzeugt der Assistent das Master-Skript **etappenweise in fortlaufenden Teil-Berichten im Studio** (z. B. *"Master-Skript Teil 1: AnatII Staffel 0 (Folgen 00-00 bis 00-02)"*), wobei so viele Folgen wie möglich in einem Bericht zusammengefasst werden, ohne die vorgegebene Länge zu unterschreiten. Die Erstellung der einzelnen Teil-Berichte wird zeitgleich gestartet.
    *   **Pflicht zur Nutzer-Rückmeldung & Continue-Aufforderung:** Falls die Erstellung aller Teil-Berichte auf einmal nicht funktioniert, MUSS der Assistent dem Benutzer im Chat melden:
        1. Genau melden, welche konkreten Staffeln und Folgen im aktuellen Teil-Dokument vollständig ausformuliert wurden.
        2. Den Benutzer explizit dazu auffordern, die Generierung der nächsten Folgen durch die Eingabe des Befehls **`continue`** (oder **`weiter`**) fortzusetzen. Sobald der Benutzer `continue` eingibt, generiert der Assistent sofort das nächste Teil-Dokument im Studio für die darauffolgenden Folgen in voller Länge und wiederholt diesen Schritt, bis alle Staffeln vollständig abgedeckt sind.
*   **SYSTEMATISCHE DOKUMENTENTITEL IM STUDIO (Naming Convention):**
    *   Jedes im Studio erstellte Skript-Dokument MUSS zwingend ein einheitliches, klares Namensschema aufweisen.
    *   **Aufbau:** Zuerst das Serien-Präfix, direkt gefolgt von der genauen Spanne der enthaltenen Episoden.
    *   **Format:** `[PRÄFIX] Skript [Start-Folge] bis [End-Folge] 
    *   **Beispiele:**
        *   `AnatII Skript 00-00 bis 00-02 
        *   `AnatII Skript 00-03 bis 00-06 
        *   `AnatII Skript 01-01 bis 01-03 
    *   **Regel:** Es ist strikt darauf zu achten, dass das Dokument im Studio nicht nur einen generischen Namen wie "Anatomie" trägt, sondern mit dem Präfix und den enthaltenen Folgen beginnt, damit der Benutzer die Teil-Skripte im Studio sofort zuordnen kann.

---

### 3. Audio Overview Batch Production
`/podcast-audio`
- **Ziel:** Erstellt für jede einzelne Folge aller Staffeln ein eigenes Audio-Overview (Podcast) im Studio.
- **Anforderungen:**
  - Jede Folge behandelt streng nur das Thema des jeweiligen Skripts.
  - Das Gespräch wird mit tiefgründigen Passagen und Details aus dem Buch angereichert, um maximale inhaltliche Tiefe zu erreichen.
  - **Wiederholung der Produktions- & Strukturregeln in der Audio-Anweisung:** Alle Kernregeln aus Abschnitt 1 (keine Quellenerwähnung, Überblick mit mindestens drei Fragestellungen zu Beginn, kurze lebhafte, kontroverse und humorvolle Sprecherwechsel ohne Monologe, präzise Ort- und Zeitangaben, Takeaway aus mindestens drei Schlüsselmessages am Ende) müssen auch explizit als Anweisung an die Audio-Generierung übergeben werden.
  - Batch-Verarbeitung: Zuerst Staffel 0, danach etappenweise die Vertiefungs-Staffeln 1 bis N.

---

### 4. Renaming Matrix Generation
`/podcast-tabelle [PRÄFIX]`
- **Ziel:** Erstellt ein zweispaltiges Berichtsdokument (Report) im Studio mit einer Tabelle zur systematischen Umbenennung aller Studio-Audios.
- **Tabellen-Format:**
  - **Spalte 1:** `Alter Name im Studio` (Exakter Originaltitel des generierten Audios)
  - **Spalte 2:** `Neuer Dateiname` (Format: `<PRÄFIX> SS-FF <Alter Name im Studio>` — Staffel- und Folgennummer immer zweistellig mit führenden Nullen)
- **Namenslogik für Spalte 2:**
  - `00-00` für den Gesamtüberblick
  - `00-01` bis `00-XX` für die Überblicks-Staffel 0
  - `01-01`, `01-02`, ..., `01-10`, `02-01`, ..., `10-01` für die Folgen der Vertiefungs-Staffeln 1–N
  - *Beispiel:* `RomOrient 06-03 Christentum als Überlebensstrategie zwischen Rom und Persien`

### 5. Hilfe-Text
`/podcast-help 
- Gib dem Benutzer einen kurzen Überblick, wie er den Skill zu verwenden hat.

## Workflow-Reihenfolge für den Einsatz in neuen Notizbüchern

1. **Notizbuch vorbereiten:** Buch/Quellen hochladen.
2. **Phase 1 (Planung):** `/podcast-plan [MeinPräfix]` ausführen und Struktur vom Assistenten bestätigen lassen.
3. **Phase 2 (Skripte):** `/podcast-skript` ausführen, um das Master-Skript im Studio zu verankern.
4. **Phase 3 (Audio):** `/podcast-audio` ausführen, um die Audio-Dateien zu generieren.
5. **Phase 4 (Dokumentation):** `/podcast-tabelle [MeinPräfix]` ausführen, um die finale Zuordnungstabelle im Studio abzurufen.
```