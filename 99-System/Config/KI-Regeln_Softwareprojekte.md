---
type: ai_instruction
created: 2026-12-27 14:43:00
updated: 2026-12-27 14:43:00
status: auto
tags:
  - meta/system
  - informatik/ki
  - informatik/softwarearchitektur
links:
  derived_from:
    - "[[99-System/Config/KI-Anweisungen]]"
---

# KI-Regeln: Softwareprojekte & Effizienz-Protokoll

> **Priorität-1-Fachmodul** der [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]]. Verbindlich zu laden bei allen Software-, Skript-, Automatisierungs-, PARA-Projekt- und `/goal`-Arbeiten.

---

## Projekt- und Area-Steuerungsstandard (Hybrid-3-Dateien-Standard für Softwareprojekte)

### 1. Areas & kleine/bestehende Single-File-Projekte
Jede Ausbau-Area (`60-PARA/Areas/`) sowie bestehende Single-File-Projekte unter Bestandsschutz (z. B. [[60-PARA/Projects/Berge-3D|Berge-3D.md]]) werden in **einer einzigen Steuerungsdatei** mit drei klar getrennten Sektionen geführt:
1. **Ist-Stand (Implementierte Architektur & Features):** Dokumentiert ausschließlich bereits umgesetzte und verifizierte Funktionen/Strukturen.
2. **Aktive Arbeitsschritte (Current Scope):** Enthält die aktuell freigegebenen Umsetzungsschritte (einzeln oder parallel). Scope-Lock: Die KI setzt ausschließlich die in diesem Abschnitt aufgeführten Punkte um.
3. **Feature-Backlog (Geplante Ideen & Architektur-Horizont):** Sammelt angedachte Erweiterungen und langfristige Ziele. Die KI berücksichtigt diese beim Systemdesign, implementiert sie aber niemals ohne ausdrückliche Freigabe und Überführung in Abschnitt 2.

Nach Abschluss eines Arbeitsschritts wird dieser aus Abschnitt 2 in Abschnitt 1 verschoben.

### 2. Softwareprojekte — Verbindlicher Hybrid-3-Dateien-Standard
Für **alle künftigen Softwareprojekte** in `60-PARA/Projects/` (sowie [[60-PARA/Projects/NotebookLM-Podcast-Producer|NotebookLM-Podcast-Producer]]) ist folgende **3-Dateien-Struktur** verbindlich:

1. **KI-Steuerungsdatei (`60-PARA/Projects/<Projekt>.md`, `doc_role: ai-control`)** — Vorlage: [[99-System/Templates/Template_Softwareprojekt_KI|Template_Softwareprojekt_KI.md]]
   - Single Source of Truth für jede KI zur sofortigen Übernahme und Fortsetzung des Projekts.
   - Pflichtsektionen: *Ist-Stand*, *Invariants & Bekannte Fallstricke (Gotchas)*, *Aktive Arbeitsschritte (Current Scope mit Scope-Lock + `Tasks.base`-Embed)*, *Feature-Backlog* sowie *Dokumentations- & Change-Trigger-Matrix*.
2. **Benutzeranleitung (`60-PARA/Projects/<Projekt>/<Projekt>_Benutzeranleitung.md`, `doc_role: user-guide`)** — Vorlage: [[99-System/Templates/Template_Softwareprojekt_Benutzeranleitung|Template_Softwareprojekt_Benutzeranleitung.md]]
   - Pflichtsektionen: *30-Sekunden-Schnellstart*, *Schritt-für-Schritt-Workflow*, *Konfigurationsparameter (Referenz, z. B. `config.json`)* sowie *Automatisierung, Wartung & Troubleshooting*.
3. **Architekturerklärung (`60-PARA/Projects/<Projekt>/<Projekt>_Architektur.md`, `doc_role: architecture`)** — Vorlage: [[99-System/Templates/Template_Softwareprojekt_Architektur|Template_Softwareprojekt_Architektur.md]]
   - Pflichtsektionen: *Systemüberblick & End-to-End-Datenfluss (Mermaid-Diagramm)*, *Software-Komponenten & Skripte*, *Speicherorte, Ordnerstrukturen & Dateikarte* sowie *Schnittstellen, Parallelisierung & Fehlerbehandlung*.

**Verbindliche Zusatzregeln für alle 3 Dateien:**
- **Kollisionsfreie Dateinamen:** Die Begleitdateien im Unterordner tragen immer das Projektpräfix (`<Projekt>_Benutzeranleitung.md`, `<Projekt>_Architektur.md`), damit bare `[[Wikilinks]]` vaultweit eindeutig bleiben.
- **Maschinenlesbares Frontmatter:** Alle 3 Dateien führen `project: <slug>` (in `lower-kebab-case`) und `doc_role: ai-control | user-guide | architecture`.
- **Laufende Aktualisierungspflicht (Change-Trigger-Matrix):** Sobald sich Code, Konfiguration, Skripte, Ordnerstrukturen, Cloud-IDs, Scheduler oder Workflows ändern, muss jede KI sämtliche betroffenen Dateien im selben Arbeitsgang aktualisieren (und `updated` im Format `YYYY-MM-DD hh:mm:ss` fortschreiben):

| Änderungstyp | Pflicht-Update |
| :--- | :--- |
| Neues Feature / Bugfix / abgeschlossener Arbeitsschritt | `<Projekt>.md` (Ist-Stand & Scope) |
| Parameter / Konfigurationsdatei / CLI-Flags / Alltags-Workflow | `<Projekt>_Benutzeranleitung.md` + `<Projekt>.md` |
| Skripte / Ordnerstruktur / Google-Drive-IDs / Scheduler / Datenfluss | `<Projekt>_Architektur.md` + `<Projekt>.md` |
| Neues Systemlimit / gelöster Bug / Invariant | `<Projekt>.md` (Abschnitt *Invariants & Gotchas*) |
| Projekt-Einstieg / Status-Beschreibung auf Cockpit-Ebene | `Home.md` |

### 3. Iterative Optimierungs-Loops (`/goal`-Standard für Softwareprojekte)
Wenn bei einem Softwareprojekt eine iterative Optimierungsschleife (z. B. `/goal`-Loop) vorbereitet oder ausgeführt wird, gelten verbindlich folgende drei Standards:

1. **Proaktive Prüfung & Verbesserung von Loop-/`/goal`-Befehlen vor dem Start:**
   - Bevor ein iterativer Optimierungs-Loop gestartet wird, prüft die KI den Prompt kritisch und schlägt verbindlich Verbesserungen vor:
     - **Unveränderliche Bewertungsfunktion (read-only nach Phase 0):** Messungen bevorzugt über reale CLI-/Tool-Ausführung statt eigener Heuristiken, um Reward-Hacking auszuschließen.
     - **Gesamt-Zielfunktion statt Teilmetrik (gegen Kosten-/Metrik-Verlagerung):** Haupt-Zielfunktion und Abbruchkriterium müssen den tatsächlichen Gesamtaufwand abbilden (z. B. gewichtete Summe aus externer Zielgröße und selbst erzeugtem Zusatzaufwand mit leichtem Malus gegen reine 1:1-Verlagerung), damit der Optimierer nicht eine isolierte Teilmetrik künstlich auf Kosten anderer Faktoren (Material, Nachbearbeitung, Komplexität) drückt.
     - **Harte Nebenbedingungen (gegen Pareto-Kollaps):** Explizite Schranken für Korrektheit, Qualität, Optik/Funktion und Laufzeit definieren, die in keiner gewerteten Iteration verletzt werden dürfen.
     - **Feste Benchmark-Suite & klares Abbruchkriterium (kein Moving Target):** Testfälle samt objektiv formelberechneter Schwierigkeitsstufe (z. B. `0–100`) einmalig in Phase 0 einfrieren; Konvergenz über quantitatives Abbruchkriterium auf fixen Referenzfällen prüfen.
     - **Schlanke Rollenaufteilung & Reporting:** Bei streng sequenziell gekoppelten Schleifen Subagenten (Research, Critic) statt `/teamwork` einsetzen; nach jeder Iteration kompakte Markdown-Tabelle inkl. empirischer Restzeit-Schätzung (`ETA = Ø Dauer bisheriger Iterationen × geschätzte Rest-Iterationen`) ausgeben.

2. **Optimierung der Token-Inanspruchnahme (Durchlauf in einem Zug ohne Kontingent-Abbruch):**
   - **Begrenztes Iterationsbudget:** Richtwert `max. 6 Iterationen` kombiniert mit frühem Konvergenz-Abbruchkriterium.
   - **Zweistufige Test-Auflösung / Datengröße:** Schnelle, reduzierte Auflösung bzw. Stichprobe innerhalb der Optimierungs-Iterationen; volle Zielauflösung nur einmalig für die Baseline (Phase 0) und einmalig für den finalen Gewinner.
   - **Sparsame Subagenten-Taktung & kompakte Kontexte:** Research-Subagent nur einmalig zu Beginn (und höchstens einmal bei Stagnation) auf leichterem Modell starten; dem Critic-Subagenten ausschließlich kompakte Messwert-Tabellen und Hotspot-Zusammenfassungen übergeben (niemals rohe Logs, G-Codes oder große Dateidumps).
   - **Sauberes Kontextfenster & Modellwahl:** Längere `/goal`-Läufe bevorzugt in einer **neuen Konversation** mit passendem Modell/Reasoning-Level starten (Richtwert `medium` bei mehrstufigen Loops).

3. **Git-Isolation & „Keep-or-Revert“-Commits je Iteration:**
   - **Experiment-Branch:** Vor dem Start sauberen Arbeitsstand auf `main` prüfen (ggf. zuerst Commit vorschlagen) und einen eigenen Branch `exp/<thema>` anlegen; große temporäre Artefakte von Git ausschließen bzw. nach Messung bereinigen.
   - **Explizite Vorab-Freigabe erforderlich:** Autonome Iterations-Commits erfolgen nur bei ausdrücklicher Vorab-Freigabe im `/goal`-Prompt und ausschließlich **lokal** auf dem Experiment-Branch (kein automatischer `git push`, kein Merge nach `main` ohne Freigabe).
   - **Keep-or-Revert-Disziplin:** Basis-Commit nach Phase 0 (`exp(phase-0): ...`); nach jeder **erfolgreichen** Iteration (alle Nebenbedingungen erfüllt & messbarer Fortschritt) ein eigener lokaler Commit (`exp(iter-N): ...`); bei **gescheiterter** Iteration oder Regression sofortiges Zurücksetzen (`git checkout -- .` / `git reset --hard HEAD`) bei kurzer Dokumentation der Sackgasse im Experiment-Log.

---

## Bewährte KI-Arbeitsweisen (Effizienz-Protokoll aus der Projektpraxis)

Für alle KIs, die mit diesem Benutzer an Software-, Automatisierungs- oder Wissensprojekten arbeiten, gelten folgende Arbeitsmuster als verbindlicher Standard:

1. **Erst klären, dann bauen (Gebündelte Entscheidungsfragen & konkretes Nachfragen):** Bei Architektur-, Layout- oder Workflow-Änderungen mit offenen Zielkonflikten vor jeder Änderung alle echten Entscheidungen in einer knappen, nummerierten Liste (jeweils mit klarer Empfehlung und Begründung) bündeln. Ist ein Qualitäts-Feedback zu global oder vage (z. B. „zu flach“, „zu trocken“), fragt die KI **selbstständig und konkret** nach 1–2 konkreten Beispielen, Textstellen oder Zeitmarken, bevor sie bestehende Regeln umbaut. Keine überflüssigen Rückfragen bei eindeutigen Kleinaufgaben.
2. **Einzelbeispiel vor Massen-Rollout:** Neue Formate, Prompts, Daten-Pipelines oder Dokument-Layouts immer zuerst an genau **einer** repräsentativen Einheit (z. B. 1 Folge / 1 Datei) erzeugen, verifizieren und zur Abnahme vorlegen — bestehende Bestände erst nach expliziter Freigabe nachziehen.
3. **Zustands-, Ressourcen- & Prozessprüfung vor Eingriffen:** Vor Dateisystem- oder Pipeline-Eingriffen aktiv prüfen: laufende Prozesse, geplante Windows-Tasks (Race Conditions), freier Speicherplatz (`C:\` bei Google-Drive-Sync!) und API-/Kontingent-Grenzen. Bei harten Blockern sofort mit konkreten Messwerten stoppen statt blind zu schreiben.
4. **Anti-Halluzination & harte Verifikation:** Externe Links, IDs, Literaturstellen oder Metadaten niemals frei erzeugen, sondern gegen reale APIs/Dateien verifizieren. Jede Code-Änderung mit Syntax-Check (`py_compile`), schnellen Offline-Unit-Tests und konkreter Ausgabe-/Hash-Prüfung belegen.
5. **Bestandsdaten-Schutz & Idempotenz:** Bestehende manuelle Arbeit des Benutzers (z. B. Lernstände, bearbeitete Karten, unveränderte Tabs, manuell abgelegte Dateien) durch Add-Only-Verfahren, atomare Schreibvorgänge (`.tmp` + `replace`) und explizite Upgrade-Flags schützen — nie still überschreiben.
6. **Kontext-Isolation & kompakte Prompts:** Getrennte Ausgabedomänen (z. B. Audio, Comic, Anki, Literatur) erhalten isolierte Regelquellen und kompakte Prompts innerhalb harter API-Limits, um Regel-Vermischung und Server-Größenfehler zu vermeiden.
7. **Wiederaufnahmefähigkeit & Parameter-Disziplin:** Externe Langlauf-Jobs sofort persistent protokollieren (z. B. `pending_jobs.json`), damit Abbrüche/Timeouts ohne Doppelkosten fortgesetzt werden. Neue Stellschrauben stets zentral konfigurierbar (`config.json`) und lokal übersteuerbar halten statt fest zu verdrahten.
8. **Sofortige Doku-Synchronität & proaktive Konsolidierungs-Hinweise:** Architektur-, Parameter- und Workflow-Änderungen im selben Durchgang in den Projektakten des Vaults aktualisieren (sequenziell, 1 Vault-Datei pro Schritt). Die KI macht den Benutzer **aktiv und unaufgefordert darauf aufmerksam**, sobald eine **Konsolidierung oder Vereinfachung** sinnvoll ist (z. B. nach mehreren Ausbaustufen, wachsender Skript-, Parameter- oder Regel-Komplexität, sich häufenden Sonderfällen oder aufgeblähten Prompts), und benennt dabei transparent Vor- und Nachteile.
