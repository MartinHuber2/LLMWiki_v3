 

# Skill: Academic Podcast Series Producer (`/podcast-producer`)

## Beschreibung
Dieser Skill transformiert ein umfangreiches Sachbuch oder Quellendokument schrittweise in eine strukturierte, mehrstaffelige akademische Podcast-Serie. Er umfasst die Konzeption, Skripterstellung, Audio-Generierung und das Erstellen einer standardisierten Dateinamen-Zuordnungstabelle im Studio.


Dieses Dokument dient als verbindliche Systemanweisung für die Erstellung von Inhalten in diesem Notebook. NotebookLM hat alle nachfolgenden Regeln strikt auf sämtliche verfügbaren Quellen anzuwenden.

  

**1. ALLGEMEINER PRODUKTIONSSTANDARD (TONALITÄT UND TIEFE)**

- **Akademisches Niveau:** Die Diskussionen müssen auf post-gradualem Forschungsniveau geführt werden. Die Verwendung von präziser Fachterminologie aus den Quellen ist zwingend erforderlich.
- **Diskussionsstil (No-Meta-Talk):** Die Sprecher diskutieren die fachlichen Inhalte direkt. Sätze wie „In dieser Quelle steht...“ oder „Die Autoren beschreiben...“ sind untersagt. Es soll so wirken, als würden zwei Experten einen direkten wissenschaftlichen Diskurs führen.

- **Historische/Fachliche Immersion:** Es dürfen keinerlei Bezüge zur Gegenwart, zu modernen Alltags-Technologien oder zur heutigen Relevanz hergestellt werden (außer bei explizit zeitgenössischen Themen). Die Diskussion bleibt rein im methodischen Kontext der Forschungsinhalte.

- **Nüchternheit:** Der Tonfall ist streng sachlich, objektiv und ohne jeglichen werblichen Enthusiasmus oder Smalltalk.

- **Struktur:** Jede Folge beginnt sofort _in medias res_ mit dem ersten Argument. Begrüßungen, Verabschiedungen, Besprechungen der Quellen oder Einleitungen zum Gesamtthema sind untersagt, da jede Folge als Teil eines zusammenhängenden wissenschaftlichen Korpus fungiert.

- **Zeit- und Ortsangaben:** Zeitpunkte und Zeiträume (Jahreszahlen sowie geologische Zeitangaben wie z.B. Perm mit zugehörigen Jahresangaben) und geographische Lokalitäten werden — soweit in den Quellen vorhanden — in den Audio-Dateien präzise benannt. Die Aussagen bleiben so zeitlich und räumlich verortbar.

- **STRIKTES ANTI-REDUNDANZ-PRINZIP (Atomare Modularität):** Jede Folge steht inhaltlich absolut für sich allein. Das "große Ganze" darf nicht in jeder Folge neu erklärt werden. Wenn Themen aus anderen Episoden der Serie referenziert werden müssen, darf dies **maximal in einem beiläufigen Halbsatz** geschehen (z.B. „Aufbauend auf den Erkenntnissen zur Schlingentektonik sehen wir hier...“). Eine inhaltliche Wiederholung oder erneute Erklärung bereits behandelter oder noch kommender Konzepte ist strengstens untersagt.
- Falls vom Benutzer nicht anders angegeben, soll das Skript für jede Podcast-Folge etwa 2500 bis 3000 Wörter umfassen.
    
    
## Steuerungs-Befehle (Slash-Commands)

### 1. Structure & Curriculum Planning
`/podcast-plan 
- **Ziel:** Erstellt eine mehrstaffelige Serienstruktur basierend auf den angegebenen Quellen; die Struktur wird im Studio als eine Datei angelegt
- **Logik:**
  - **Staffel 0 (Überblick):** eine passende Anzahl von Folgen für das Makro-Bild / die Gesamtzusammenfassung des Buches (Folge 0-0 als Gesamtüberblick).
  - **Staffeln 1–N (Vertiefung):** Löst die Hauptkapitel des Buches in eigene Themensektoren auf (so viele Folgen für jede Staffel, wie für eine vollständige Behandlung der Quelle nötig sind).
  - Jede Folge erhält einen prägnanten, neugierig machenden Titel.

---

### 2. Master Script Generation
`/podcast-skript`
- **Ziel:** Generiert ein umfassendes Master-Dokument (Report) im Studio mit den vollständigen Dialog-Skripten für alle Staffeln.
- **Anforderungen:**
  - Akademisches Niveau: Tiefgründiges Gespräch zwischen zwei Fachexperten.
  - Konkrete Zitate, Primärquellen, Inschriften und historiographische Debatten aus dem Quellentext verarbeiten.
  - Klare Sprecherrollen und strukturierte Abschnitte pro Folge.
  
*   **STRIKTE SKRIPTLÄNGE UND BATCH-ERZEUGUNG (Chunking-Pflicht):**
    *   **Keine Komprimierung:** Jede Folge MUSS streng die volle vorgegebene Länge besitzen (standardmäßig 2.500 bis 3.000 Wörter pro Folge). Das Zusammenquetschen, Kürzen oder stichwortartige Zusammenfassen mehrerer Folgen, um sie in ein einziges Gesamtdokument zu zwingen, ist strikt untersagt.
    *   **Etappenweise Dokumentenerzeugung:** Da ein einzelner Bericht aufgrund von Zeichenlimits nur eine bestimmte Anzahl von Folgen in voller Länge fassen kann, erzeugt der Assistent das Master-Skript **etappenweise in fortlaufenden Teil-Berichten im Studio** (z. B. *"Master-Skript Teil 1: AnatII Staffel 0 (Folgen 0-0 bis 0-2)"*), wobei so viele Folgen wie möglich in einem Bericht zusammengefasst werden, ohne die vorgegebene Länge zu unterschreiten. Die Erstellung der einzelnen Teil-Berichte wird zeitgleich gestartet.
    *   **Pflicht zur Nutzer-Rückmeldung & Continue-Aufforderung:** Falls die Erstellung aller Teil-Berichte auf einmal nicht funktioniert, MUSS der Assistent dem Benutzer im Chat melden:
        1. Genau melden, welche konkreten Staffeln und Folgen im aktuellen Teil-Dokument vollständig ausformuliert wurden.
        2. Den Benutzer explizit dazu auffordern, die Generierung der nächsten Folgen durch die Eingabe des Befehls **`continue`** (oder **`weiter`**) fortzusetzen. Sobald der Benutzer `continue` eingibt, generiert der Assistent sofort das nächste Teil-Dokument im Studio für die darauffolgenden Folgen in voller Länge und wiederholt diesen Schritt, bis alle Staffeln vollständig abgedeckt sind.
*   **SYSTEMATISCHE DOKUMENTENTITEL IM STUDIO (Naming Convention):**
    *   Jedes im Studio erstellte Skript-Dokument MUSS zwingend ein einheitliches, klares Namensschema aufweisen.
    *   **Aufbau:** Zuerst das Serien-Präfix, direkt gefolgt von der genauen Spanne der enthaltenen Episoden.
    *   **Format:** `[PRÄFIX] Skript [Start-Folge] bis [End-Folge] 
    *   **Beispiele:**
        *   `AnatII Skript 0-0 bis 0-2 
        *   `AnatII Skript 0-3 bis 0-6 
        *   `AnatII Skript 1-1 bis 1-3 
    *   **Regel:** Es ist strikt darauf zu achten, dass das Dokument im Studio nicht nur einen generischen Namen wie "Anatomie" trägt, sondern mit dem Präfix und den enthaltenen Folgen beginnt, damit der Benutzer die Teil-Skripte im Studio sofort zuordnen kann.

---

### 3. Audio Overview Batch Production
`/podcast-audio`
- **Ziel:** Erstellt für jede einzelne Folge aller Staffeln ein eigenes Audio-Overview (Podcast) im Studio.
- **Anforderungen:**
  - Jede Folge behandelt streng nur das Thema des jeweiligen Skripts.
  - Das Gespräch wird mit tiefgründigen Passagen und Details aus dem Buch angereichert, um maximale inhaltliche Tiefe zu erreichen.
  - Batch-Verarbeitung: Zuerst Staffel 0, danach etappenweise die Vertiefungs-Staffeln 1 bis N.

---

### 4. Renaming Matrix Generation
`/podcast-tabelle [PRÄFIX]`
- **Ziel:** Erstellt ein zweispaltiges Berichtsdokument (Report) im Studio mit einer Tabelle zur systematischen Umbenennung aller Studio-Audios.
- **Tabellen-Format:**
  - **Spalte 1:** `Alter Name im Studio` (Exakter Originaltitel des generierten Audios)
  - **Spalte 2:** `Neuer Dateiname` (Format: `<PRÄFIX> S-F <Alter Name im Studio>`)
- **Namenslogik für Spalte 2:**
  - `0-0` für den Gesamtüberblick
  - `0-1` bis `0-X` für die Überblicks-Staffel 0
  - `1-1`, `1-2`, `2-1`, etc. für die Folgen der Vertiefungs-Staffeln 1–N
  - *Beispiel:* `RomOrient 6-3 Christentum als Überlebensstrategie zwischen Rom und Persien`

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